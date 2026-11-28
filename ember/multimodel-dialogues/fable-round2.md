Read-only again; nothing was written or run in `sig-v2` or `shikka`. The MVCC design beats my fork-by-copy and I concede it, with six amendments. Checking the code for Challenge 4 also turned up five things that change the wiring.

## What I verified this round

| Brief says | Code says |
|---|---|
| `gateway.rs:40` uses `u64` USD per million | Stale. `ModelTariff` is already `Pico` per token (`from_pico_per_token` is line 40), and `compute_cost_nd` multiplies in `i128` and rounds up once. The real gaps are different (see Island 2c). |
| `bounded_response_body` buffers SSE | Confirmed (`gateway.rs:1061`). The gateway server is hand-rolled raw HTTP, so the response writer needs streaming too. |
| `--unshare-net` bridge needed | Confirmed, and worse: `sandbox.rs:733` sets `http://127.0.0.1:{port}`, `:1110` adds `--unshare-net`, and there is no Unix socket anywhere in `sig-exec` or `sigd`. Gateway and network isolation are mutually exclusive today. |
| Preview needs `hyper::upgrade::on` | `PreviewProxyServer` is hand-rolled on `TcpStream` with `reqwest` forwarding and whole-body buffering (`preview.rs:724–728`). No hyper is involved, and ordinary streaming responses are buffered too. |
| "`sigd`'s multiplexed runner WebSocket" | Does not exist. There is no runner endpoint in `sigd` at all. |
| (new) | `extract_actual_cost_nd` trusts an `x-sig-actual-cost-nd` header from the upstream in the production path. Any upstream can declare its own cost as zero. |
| (new) | The search `span_uri_base` embeds `thread_id` (`store.rs:4546`), so it goes stale on any move. |
| (new) | Raw `git update-ref refs/heads/…` calls live in `git_http.rs:147`, `repo_api.rs:620` and `sprint_api.rs:795`. Ref mutation is not confined to one module. |

## Challenge 1: adopt MVCC `thread_entries`, with six amendments

Your design gives O(1) forks, single indexing, lossless moves and as-of reads. It also makes the client simpler: a fork's inherited prefix is immutable, so the SDK caches it forever and subscribes only to the child's own events.

**1. Lineage as a closure table, not a recursive read.** Write O(depth) rows at fork time:

```sql
CREATE TABLE IF NOT EXISTS thread_lineage (
  ws_id TEXT NOT NULL, thread_id TEXT NOT NULL, ancestor_thread_id TEXT NOT NULL,
  cutoff_seq INTEGER NOT NULL CHECK (cutoff_seq > 0), depth INTEGER NOT NULL CHECK (depth > 0),
  PRIMARY KEY (ws_id, thread_id, ancestor_thread_id)
) STRICT;
```

- The cutoff for each ancestor is the `fork_seq` of its child on the path, not the leaf's. A grandparent forked at 100 is read as-of 100 even if the leaf forked at 140.
- No depth bound is needed for correctness. I would still cap at 64 as a sanity check.

**2. Inherited entries are immutable in the child.** A fork has no row for an inherited message, so there is nothing to set `removed_seq` on.
- `MoveMessages` out of a fork applies to its own entries only. I would not add negative "mask" rows.
- `decide` rejects moving a message into a fork whose inherited view already contains that `msg_id`.

**3. Two partial unique indexes carry the invariants.**
```sql
CREATE UNIQUE INDEX thread_entries_live_slot ON thread_entries(ws_id, thread_id, msg_seq) WHERE removed_seq IS NULL;
CREATE UNIQUE INDEX thread_entries_one_home  ON thread_entries(ws_id, msg_id)             WHERE removed_seq IS NULL;
```
The second states that every message has exactly one live home. It holds because forks own no rows for inherited messages.

**4. Split retract from expunge.** As-of reads resurrect anything edited or retracted after the cut. That is right for reproducibility and wrong for a leaked credential.
- `RetractMessage` is a normal revision, visible in older cuts.
- `ExpungeMessage` deletes the body from every revision, leaves a tombstone with the content hash, and is the one operation that deliberately breaks as-of reproducibility.

**5. No cascade delete for threads with descendants.** `messages` currently has `ON DELETE CASCADE` from `threads`. A parent with forks can only be tombstoned.

**6. Search and narrow.**
- Change the search URI to `sig://{ws}/messages/{msg_id}` and resolve the thread at read time.
- Keep a live bitmap per thread, updated incrementally.
- A fork's inherited bitmap is keyed by `(ancestor, cutoff)` and never changes once computed, so cache it without invalidation.
- `channel:X` excludes forks unless the narrow says `is:fork`. Otherwise inherited messages count once per fork.
- Search indexes head revisions only. A pinned fork can match text its cut does not contain, so as-of views must post-filter hits against the revision.

**Three things this does not settle:**
- **`messages` needs a rebuild.** Its primary key becomes `(ws_id, msg_id)`, which SQLite cannot `ALTER`. This is the first real use of the migration ladder.
- **Steer delivery state stays unversioned.** That is safe: `pending_steers_for_run` keys on `target_run_id`, so a fork's run never re-receives an inherited steer.
- **Anchor resolution scope is open.** A single global `state` column means a reviewer fork resolving an anchor closes it for the parent before any graft. I lean toward scoping resolution to the thread where it was issued plus later descendants, and letting `GraftFork` carry it up. I would like your view in Round 3.

**On Q2:** agreed, with one sharpening. Open blocking anchors or unresolved `Dissent` should refuse `ResolveTopic` outright, not merely raise the required rank. The escape hatch is a `Decided` fact that names each overridden anchor, from someone other than the anchor's author.

## Challenge 2: `sig-analyze` — types for dominance, lints for confinement

My position: do not check control-flow dominance in Rust with `syn`. It has no types and cannot see through macros; doing it soundly means MIR and a nightly toolchain. Make the property a type, and reduce the lint to "who may name this function".

**The two bugs, as types**

```rust
// sig-exec: the hold is a token, not a Uuid passed to seven call sites
pub struct Hold<S> { id: Uuid, ledger: Arc<Mutex<GatewayLedger>>, armed: bool, _s: PhantomData<S> }
pub struct Reserved; pub struct Dispatched;
impl Hold<Reserved>   { pub fn release(self);            pub fn dispatch(self) -> Hold<Dispatched>; }
impl Hold<Dispatched> { pub fn settle(self, actual: NanoUsd); pub fn into_liability(self, lower_bound: NanoUsd); }
impl<S> Drop for Hold<S> { /* armed => move to unknown_liability; debug_assert in tests */ }

// sig-vcs: ref advance requires a permit only `authorize` can mint
pub struct PublicationPermit { entry_id: String, candidate_oid: String, _private: () }
pub fn authorize(view: &impl StateView, entry: &MergeReceipt) -> Result<PublicationPermit, StoreError>;
pub fn cas_update_target_ref(permit: PublicationPermit, target_ref: &str, expected_old: &str) -> Result<(), VcsError>;
```

- **Drop makes a leak safe, not just detected.** Rust is affine, and `#[must_use]` does not catch a later drop. A dropped hold becomes unknown liability, which is the conservative outcome. This also covers async cancellation when a client disconnects.
- **The typestate encodes your rule exactly.** Only `Reserved` can release at zero; only `Dispatched` can settle or become liability.
- **One site to review.** `gateway.rs:1169` settles at zero after the dispatch point. I did not trace whether that path is provably unsent. With the typestate it must become an explicit constructor that takes proof.
- **The lint that remains is confinement.** No `update-ref` argument and no `cas_update_target_ref` call outside the publication module. That rule has three real violations today.

**Architecture: extractors emit facts, rules are queries**

```
crates/sig-analyze/src/
  facts.rs      in-memory SQLite: defines(kind,name,file,line), calls(caller,callee),
                sql_site(file,line,stmt_kind,table,has_ws_pred), jsx_testid(id,file,handler_fn),
                union_member(union,tag), switch_over(union,file,has_never_default), ambient_call(api,file)
  extract/rust.rs   syn: enum variants, axum routes, clap subcommands, MCP tool names, SQL literals, call sites
  extract/ts.rs     oxc_parser + oxc_semantic + oxc_resolver: unions, JSX test ids, handlers, call graph
  extract/sql.rs    sqlparser over extracted query strings
  schema.rs         TableDef as Rust data: the single schema source
  codegen/          sqlite_ddl, pg_ddl, enum_codecs, ts_types
  rules/builtin/*.sql   surface_bijection, tenant_predicate, confinement, ambient, never_default, handler_liveness
  rules/ratchet.rs      loads .sig/rules/*.{sql,yml} with fixtures; calibrates via GateCalibrator
  report.rs         diagnostics, SARIF, ObservedPayload::AnalyzeReport
```

- **Rules are SQL over the fact tables.** A surface bijection is an anti-join. This lets ratchet rules be data and still reach beyond syntax, because a generated rule can join `calls` to `sql_site`. `rusqlite` is already a dependency. `ast-grep` YAML stays for purely syntactic rules.
- **The schema is emitted, not parsed.** `TableDef` in Rust generates both dialects, the codecs and the TS row types. Dialect equivalence then holds by construction, partial indexes included. `sqlparser` is only needed for queries.
- **Tenant rule.** Every tenant table in a `FROM`, `JOIN`, `UPDATE` or `DELETE` needs a conjunctive `ws_id = ?` or a join equating it to a constrained alias. Inserts must name the column. SQL built with `format!` is flagged unless allow-listed; `init_schema` has one such site.
- **TS rules.**
  - *Exhaustiveness* belongs to `tsc`. The lint only requires an `assertNever` default on switches over generated unions.
  - *Handler liveness* is call-graph reachability from the JSX handler to an SDK method or a navigation. It is an approximation, so it needs an allow annotation.
  - *`oxc_cfg`* I would leave out of v1. It earns its place when we want TS-side typestate, such as "optimistic update is followed by commit or rollback on every path".
- **Commands.**
  - `check [--changed base..head]`
  - `codegen [--check]`
  - `surface` (prints the matrix and the `Absent` debt list)
  - `rules new|calibrate|list`
- **Not an island.** It runs as a merge-train judge and its report is an `Observed` fact, so it has its own `SURFACE` row.
- **Unverified.** I have not confirmed the current `oxc_cfg` API, the `sqlparser` version, or that the 15 ms figure holds. Pin versions and measure.

## Challenge 3: the ambient verification loop

**`wasmtime` corrections first**
- **You cannot snapshot mid-call.** The WebAssembly value stack is not in linear memory. Forking works only at points where no guest frames are live.
  - So the guest must be a reactor: a `step()` export runs one pending QuickJS job and returns.
  - Promise continuations live on the QuickJS heap, which is in linear memory, so forking "at an await" works under that condition.
- **The safe API has no dirty-page tracking.** A fork is a full copy of memory plus globals into a fresh instance. For about 1.8 MiB that is likely fine, but the 80 µs figure is unverified.
- **Cross-architecture replay needs configuration.** A seed found on x86 `hbox` must replay on the ARM Mac.
  - Enable NaN canonicalization and disable relaxed SIMD.
  - Record the engine version and config hash in the tape header.

**Stress-testing the loop**

| Failure mode | Design response |
|---|---|
| Red noise mid-refactor | Separate snapshot quanta from verification quanta. Snapshots happen on every tool event. Verification triggers on quiescence: the `Stop` hook (already handled in `hooks.rs`) or an idle gap. |
| Compile errors posted as findings | A ladder: L0 check, L1 affected tests, L2 sim sweep. Each level runs only if the one below is green. An L0 failure is a status chip on the topic, never a message or an anchor. |
| Stale results | Every job is keyed to a snapshot seq. A newer snapshot cancels the older job through `attempt_fence`. A violation is surfaced only after its seed replays red on the current tip. |
| Anchor on the wrong line | A violation gives the assertion site, not the cause. Bisect the failing seed over the topic's snapshot chain, which has tool-call granularity. Anchor the hunks of the first bad snapshot and attribute them to that run and turn. |
| Flapping and spam | One anchor per `(suite, assertion_id)` per topic, and one status message per topic that is revised in place. Auto-resolve on a green replay with the supporting fact; reopen on red. |
| Flaky tests | Post only deterministic failures. A test failure that does not reproduce on rerun becomes a `Flaky` fact with no anchor. |
| Machine-set `blocking = 1` | I would not let the tattler set it. The `Observed` violation already gates the merge. Give tattler anchors a distinct origin and an automatic lifecycle. |
| Agent thrash | Deliver findings to agents only at turn boundaries, and only once confirmed on a quiescent tip. |
| Queue build-up | Depth-one, latest-wins queue per topic per level. |
| Preemption | Let the kernel do it: background jobs in a cgroup with idle CPU weight, and `cgroup.freeze` when an interactive job needs the cores. Memory is the real limit, so admission is by `memory.max` budget, read as you describe on ZFS. |
| Disk growth | One warm worktree per topic, updated in place by checking out changed paths. Disk is then proportional to topics, not snapshots. Refuse below a free-space floor. |

New payloads: `ObservedPayload::VerifyLadder { snapshot_seq, tree_oid, level_reached, status }`, plus `SimViolation` and `SimReplay`. Seeds enter `.sig/teeth/` only when the fix merges.

## Challenge 4: the five islands

### Island 1: `PreviewRouter`

- **One authorization function.** Extract `authorize_preview(head) -> Result<AuthorizedPreview, RawHttpResponse>` from `handle_request` and use it for both HTTP and upgrade. Ticket checks, cookie stripping and port protection then cannot diverge.
- **Upgrade path.** On `Connection: upgrade`, dial the registered target, write the sanitized head, and run `copy_bidirectional`. The server is raw TCP already, so no hyper is needed.
- **Origin check is mandatory.** Sibling preview subdomains are same-site, so run A's page can open a WebSocket to run B's host and the browser will attach B's cookie. Require `Origin` to equal the preview origin.
- **Lifetime.**
  - A splice lives no longer than its ticket.
  - It has an idle timeout and a per-run connection cap.
  - `unregister_run` cancels live splices.
- **Streaming.** Replace `bounded_response_body` with chunked pass-through for ordinary responses.
- **Path-prefix mode.** HMR clients connect to the dev server's configured base, so `/preview/{ws}/{run}/` breaks them unless the server is configured for it. Subdomain mode is the supported path for HMR.
- **Remote tunnel.** This is new work.
  - The runner dials out to `sigd` on a dedicated WebSocket and runs `yamux` over it.
  - I would not overload the 42-byte `ExecFrameHeader`: it has no stream ID, and a large download would block log frames.
  - `PreviewRouter`'s target becomes `enum PreviewTarget { Local(SocketAddr), Tunnel { runner_id, guest_port } }` behind a dial trait.

### Island 2: `CapabilityGateway`

**(a) Streaming**
- **Pipeline.** For each upstream chunk: tee into an incremental usage parser, push through `EchoScrubber::push_chunk` (the streaming API exists), then write a chunk.
- **Usage sources.**
  - Anthropic: `message_start` and cumulative `message_delta`.
  - OpenAI-style: the gateway must inject `stream_options.include_usage`, or every stream is charged the full hold.
- **Holdback latency.** If the scrubber holds a fixed 127 bytes, each event's terminator is delayed until the next chunk, so the client runs one event behind during pauses. Holdback should equal the current partial-match depth, which is usually zero. I did not check which behaviour `push_chunk` implements.
- **Settlement.**
  - Clean end with usage: `settle(actual)`.
  - Upstream drop or client disconnect: `into_liability(lower_bound)`, using the tokens seen so far.
- **Timeouts.** Replace the single whole-body timeout with an inter-chunk idle timeout plus a total cap.

**(b) Network isolation**
- **Host side.** The gateway binds a Unix listener in a per-run 0700 directory. A socket per run identifies the run independently of the macaroon.
- **Mount.** `--ro-bind` is sufficient. Connecting to a socket is not blocked by a read-only mount; a read-only Docker socket mount is still fully usable for the same reason.
- **Guest side.** Harnesses want a TCP base URL, so a shim listens on netns loopback and forwards to the socket. Make it a mode of the `sig` binary that then spawns the real command, so there is no second artifact.
- **Same shim, reversed.** It exposes guest preview ports outward through sockets in a writable bound directory. That is how the Island 1 tunnel reaches a dev server inside the netns.
- **Tooth.** Inside the sandbox, an outbound connection to a public address fails and the gateway health check succeeds.

**(c) Tariffs and ledger**
- **Cache rates are missing.** `compute_cost_nd` takes two token counts.
  - Anthropic reports cache reads and writes separately from `input_tokens`, so they are currently not billed.
  - OpenAI includes cached tokens in `prompt_tokens`, so they are billed at the full rate.
  - Normalize per provider into `Usage { uncached_in, cache_read, cache_write, out }`.
- **Remove the cost header from production.** Gate `x-sig-actual-cost-nd` behind test configuration.
- **Flush by tranche, not per request.**
  - `sigd` writes one durable `reserve` leg per run.
  - The gateway does in-memory holds inside that tranche.
  - It writes `settle`, `release` and `timeout_liability` legs at exhaustion or run end.
  - A crashed gateway leaves the tranche reserved, which is conservative.
  - This matches the `(ws_id, grant_id, tranche_id, leg)` key. I have not read `tranche.rs` closely enough to confirm it was built for this.
- **Make ledger legs commands.** `apply_ledger_leg` is a direct store method today.

### Island 3: `GithubMirror`

- **Authority.** In this mode GitHub owns the default branch, which matches the `refs/heads/sig/*` jail in the `RepoCustodyMode` doc comment. SIG's `main` is a fast-forward-only mirror.
- **Inbound.**
  - The webhook is HMAC-verified and deduplicated with `op_id = "gh:<delivery_id>"`.
  - It is only a hint that triggers a fetch into `refs/remotes/origin/*`.
  - A non-fast-forward upstream rewrite is followed, with an `Observed` fact and an incident topic.
- **Outbound.**
  - `AuthorizePublication` produces an effect.
  - The reconciler pushes `refs/heads/sig/<intent_id>`.
  - It creates or updates the pull request, found by head branch.
  - It renders the receipt table in the body and sets a check.
- **Landing.** GitHub merges under branch protection that requires the SIG check. The webhook and fetch then drive `FinalizeMerge`. The merged tree must equal the composed tree; a squash changes the commit but must not change the tree.
- **State.** The reconciler is level-triggered: it derives desired state from the store and compares with GitHub, so a crash at any point is safe. Per-intent state needs its own table; `facet_cursors` only holds the scan position.

```sql
CREATE TABLE IF NOT EXISTS publications (
  ws_id TEXT NOT NULL, intent_id TEXT NOT NULL, facet TEXT NOT NULL, entry_id TEXT NOT NULL,
  state TEXT NOT NULL CHECK (state IN ('pending','pushed','pr_open','landed','failed')),
  remote_ref TEXT, pushed_oid TEXT, pr_number INTEGER, attempts INTEGER NOT NULL DEFAULT 0,
  last_error TEXT, updated_seq INTEGER NOT NULL, PRIMARY KEY (ws_id, intent_id, facet)
) STRICT;
```

- **The 422s** become a `custody.has_objects()` check that admits `HostedBare` and `GithubMirror`.
- **Credentials.** Installation tokens are minted per operation from the app key in the vault and passed by environment, never in argv or URLs.

### Islands 4 and 5: portability and Postgres

**Postgres locking**
- Use `SELECT head_seq FROM workspaces WHERE ws_id = $1 FOR UPDATE` under READ COMMITTED.
  - After the lock is granted, each statement sees all prior commits.
  - Under REPEATABLE READ the same statement raises a serialization failure instead.
- Do the idempotency lookup after taking the lock. Also map a unique violation on `(ws_id, actor_id, op_id)` to the replay path.
- `seq` is allocated under the lock, not from a sequence, so commit order equals seq order and `events_after` never sees a gap.
- This serializes per workspace, which is finer than SQLite's single writer.
- With more than one `sigd` process, the in-process broadcast needs `LISTEN/NOTIFY` carrying the seq.
- Keep JSON columns as `TEXT` and flags as integers, or the schema bijection breaks.

**`decide` and reads**

A synchronous `StateView` does not suit async Postgres or the TS port. Make `decide` a resumable pure function:

```rust
pub enum Step { Need(ReadSet), Done(Vec<WorkspaceEffect>) }
pub fn decide(loaded: &Loaded, actor: &Principal, cmd: &WorkspaceCommand, seq: u64, now_ms: i64)
    -> Result<Step, StoreError>;
```

The host fulfils keyed and bounded-range reads and calls again. The same loop works for SQLite, Postgres, the sim model and TypeScript.

**Portability**
- **Export** is the ordered events, reachable blobs, and git bundles including `refs/sig/*`.
- **Import** replays through `project` only. Re-running `decide` under newer code could reject old commands.
- **Side tables.** `read_cursors` is optional. `facet_cursors` and `publications` are not exported, because facets rebuild. Credentials are re-issued, not carried.
- **Unverified.** I have not confirmed that every table write has an effect today. Several mutations are direct store methods: `create_invite`, `upsert_budget_grant`, `apply_ledger_leg` and `register_artifact`. The fold test from Round 1 finds any gaps mechanically.
- **Tooth.** A SQLite → Postgres → SQLite round trip is snapshot-equal, which is also the differential test between projectors.

## For Round 3

1. Anchor resolution scope across forks and grafts (Challenge 1, last point).
2. Whether `GraftFork` moves the child's own entries into the parent or posts a summary only. Moving interleaves them with parent posts made since the fork.
3. Whether the runner tunnel and the gateway shim belong in one `sig-runnerd` binary or stay as modes of `sig`.
4. Whether the ladder's L2 sweep size is fixed or budgeted per channel in nanodollars.
