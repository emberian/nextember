Read-only inspection done; nothing was written, built or run in `sig-v2` or `shikka`. Short version: adopt Zulip's model natively, bolt Matrix on as a sidecar, and beat Delta by making the workspace `seq` the fork point. One refactor has to come first.

## 0. What the code says (corrections to the brief)

| Claim | What I found |
|---|---|
| `GithubMirror` → 422 | Confirmed: `merge_api.rs:355`, `campaign_api.rs:404`. |
| `CapabilityGateway` unwired | Confirmed: no reference in `sigd` or `sig-cli`; only `SandboxSpec::with_gateway` exists. |
| `PreviewRouter` unwired | Half true: `preview_api.rs` uses `PreviewHost` and `PreviewTicketSigner`, but never `PreviewRouter` or `PreviewProxyServer`. |
| `portability.rs` unwired | Confirmed: zero callers. |
| No `PostgresWorkspaceStore` | Worse: there is no store trait at all. `postgres_ddl()` is two `.replace()` calls. `apply_command` is one ~1,600-line match (`store.rs:1113–2720`) that validates, writes SQL and builds effects in the same arm. |
| `threads` flat | Confirmed. Also `allocate_msg_seq` is `MAX(msg_seq)+1` per thread (`store.rs:3638`), and `CreateThread` hardcodes `msg_seq: 1`. |
| SDK types | `packages/sdk/src/types.ts` is hand-written; no generator. The 18 verbs match the 18 commands today by hand. |
| Hosted MCP `/v1/w/{ws}/mcp` | No such route in `sigd`; the 7 tools live only in `sig-cli/src/mcp.rs`. |
| Migrations | `init_schema` probes `pragma_table_info` and `ALTER`s; there is no `user_version` ladder. |
| Determinism | `apply_command` already takes `now_ms`. `store.rs` has 6 ambient `Uuid::new_v4` sites; 26 files have some ambient clock or randomness call. |

## 1. The keystone: split `apply_command` before adding commands

Each arm currently interleaves SQL writes with `effects.push`, so nothing proves the effects are sufficient to rebuild the tables. Split it:

```rust
// sig-store (pure, no rusqlite)
pub trait StateView { fn thread(&self, id:&str)->Option<Thread>; fn run(..); fn doc(..); /* ~10 lookups */ }
pub fn decide(view:&impl StateView, actor:&Principal, cmd:WorkspaceCommand, seq:u64, now_ms:i64)
    -> Result<Vec<WorkspaceEffect>, StoreError>;
pub trait Projector { fn project(&mut self, seq:u64, fx:&WorkspaceEffect) -> StoreResult<()>; }
```

Four projectors then implement one fold: SQLite, Postgres, an in-memory model, and the TS SDK store. This one change:

- **Postgres (island 5):** becomes a second projector, not a rewrite.
- **Portability (island 4):** export is events plus blobs; import is replay.
- **`sig-sim`:** gets its reference model for free.
- **Facets:** a Zulip, Matrix or GitHub facet is legal only if it can be deleted and rebuilt from `events` alone. That is the anti-split-brain law, and it is testable.

Adding the twelve commands below to the existing match first would make this split much harder later.

## 2. Part I verdicts

### One number names a cut

Change `msg_seq` allocation from `MAX+1` to the workspace `seq` of the creating event. The primary key stays `(ws_id, thread_id, msg_seq)`, with a one-time backfill from `events`.

- **Topic move:** a moved message keeps its number and interleaves correctly in the destination, as Zulip's global message IDs do. Dense per-thread numbering cannot do this.
- **Fork:** `ForkTopic at msg_seq = k` becomes "fork at workspace seq k". That one number pins the messages, the worktree snapshot, anchors, facts and dissent state together.
- **Search:** `msg_seq` doubles as the Roaring doc ID for narrow evaluation.
- **Check first:** I did not audit the SDK or web for places that assume `msg_seq` is dense.

### Zulip: take the model, not the server

- **Why not as backend:** Zulip keeps truth in its own Postgres and delivers through per-client Tornado queues. A `Dissent` gate would then read message state that is not in the same transaction as `merge_receipts`.
- **Why the model wins:** topics are cheap, movable, and resolvable, so triage is a query instead of a scroll.
- **Where SIG can beat it:**
  - Topics are entities with IDs (tasks, runs and artifacts already reference `thread_id`). Merging leaves a `moved_to_thread_id` redirect, so links never break.
  - Resolution carries an epistemic rank. A topic can be closed by prose (`Attested`) or by a `Decided` fact supported by `Observed` evidence. Incident topics should require the latter.
- **API facet:** cheap in-process, because our model is their model. Zulip's narrow wire shape matches a serde-tagged enum directly. I would build it third; it buys zulip-terminal and the bot ecosystem.

### Matrix: sidecar with SIG as an appservice; embedded facet later, if ever

- **Matrix cannot be the backend.** Beyond resource use, its immutable event graph cannot express topic move. The projection is append-only; a move shows up as a notice.
- **`vodozemac` is client-side.** A homeserver never touches Olm or Megolm; it only stores keys and to-device messages. SIG needs it only if agents join as encrypted devices.
- **E2EE contradicts the product.** Encrypted rooms are opaque to the server, so there are no anchors, no search, no Dissent gate and no agent readers. SIG-native rooms should be unencrypted by design.
- **An embedded `ruma` facet does not unlock `mautrix-*`.** Bridges need the homeserver side of the appservice API. The sidecar gives that on day one.
- **Ship:** Tuwunel or Continuwuity as a sidecar, with SIG registered as an appservice.
  - Channel maps to a Space, topic to a room, fork to a new room.
  - Inbound events become `CommandRequest { op_id: "mx:<event_id>" }`, so they are idempotent for free.
  - Outbound is an outbox cursor over `events_after`. Its RocksDB is a rebuildable projection.
- **The same outbox** (`facet_cursors`, below) drives `GithubMirror`, Zulip and webhooks. That is how island 3 gets wired.
- **Embedded Sliding Sync:** elegant, since the `pos` token is the workspace seq and no state resolution is needed on a single linearized server. It is also a large compatibility surface chasing a moving client. Sequence it second; do not do both at once.
- **Unverified:** the under-80 MB figure, current MSC4186 status, and Element X's login requirements. Check these before committing a lane.

### Delta: the right quantum is the tool call

I have not verified DeltaDB's internals; I am taking the brief's description as given.

**Live worktree**
- Use one ref per topic, `refs/sig/live/<topic_id>`, as a chain of snapshot commits. A ref per `<seq>` would bloat ref advertisement.
- A table gives random access by seq; reachability from the tip keeps the objects alive.
- Capture is incremental: hooks already know the touched paths for edits, so edit the prior tree. Fall back to the existing `capture_shared_checkout_checkpoint_receipt` walk after shell commands.
- Label each snapshot honestly with the existing `CheckpointKind`.
- `verify_ref_jail` needs to admit `refs/sig/live/*` for topic participants.

**Multiplayer**
- Each participant keeps their own worktree. Snapshots advance the topic line by compare-and-swap; on failure, run a three-way merge through the existing `conflict_algebra`.
- A topic's live line is then a small merge train, not a shared mutable directory.
- I would not build a keystroke-level code CRDT now: agents edit in tool-call quanta.

**Anchors**
- An anchor stores its immutable origin: path, blob OID, byte span, symbol path and a hash of the anchored bytes.
- Projection is a pure function from origin blob, span and target blob to a new span, cached by blob pair.
- Walk it along the snapshot chain. We have every intermediate state; commit-level review tools do not.
- Fallback order: exact, shifted, edited hull, symbol path, fuzzy, orphaned.
- `footprint.rs` only yields top-level symbols with line ranges; it needs nested paths and byte ranges.
- A `blocking` anchor that is still open on a candidate tree gates the merge the same way `Dissent` does.

**Share and join**
- Scope the existing `invites` table to a topic.
- `sig join <link>` redeems the invite, registers a run on the topic, and fetches the live ref into a worktree.
- For hosted MCP, move tool dispatch out of `sig-cli` behind a `trait SigApi` with two implementations: the HTTP client and in-process state. Otherwise the `/mcp` route becomes a second copy.

**Fork**
- Messages: copy rows up to `at_seq`, with deterministic IDs `{child}:{msg_seq}` and an `origin_msg_id`.
- I chose copy over ancestry pointers because a later move out of the parent would silently change what a fork sees. That breaks audition reproducibility.
- Worktree: create the child ref at the snapshot commit. Git's object store is the copy-on-write store.
- Audition is N forks with different models. The Proving Reviewer works in a fork of the fork. The winner's tip becomes `EnqueueMerge.candidate_oid`; losers are archived with `supersedes` links.

## 3. Schema and wire

```sql
CREATE TABLE IF NOT EXISTS channels (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  channel_id TEXT NOT NULL, slug TEXT NOT NULL, name TEXT NOT NULL,
  repo_id TEXT, visibility TEXT NOT NULL DEFAULT 'open' CHECK (visibility IN ('open','private')),
  archived_seq INTEGER, created_by TEXT NOT NULL, created_at_ms INTEGER NOT NULL,
  updated_seq INTEGER NOT NULL CHECK (updated_seq >= 0),
  PRIMARY KEY (ws_id, channel_id), UNIQUE (ws_id, slug),
  FOREIGN KEY (ws_id, repo_id) REFERENCES repos(ws_id, repo_id)
) STRICT;

-- threads: add columns (existing kind='channel' rows migrate into channels)
--   channel_id TEXT, title_key TEXT,            -- casefolded; UNIQUE (ws_id, channel_id, title_key) WHERE live
--   parent_thread_id TEXT, fork_seq INTEGER,    -- both NULL or both set
--   fork_intent TEXT CHECK (fork_intent IN ('explore','audition','review','purge')),
--   moved_to_thread_id TEXT,                    -- tombstone redirect after merge
--   resolved_rank TEXT CHECK (resolved_rank IN ('attested','decided')), resolved_fact_id TEXT,
--   live_repo_id TEXT, live_tip_oid TEXT, live_tip_seq INTEGER
-- messages: msg_seq := workspace seq; add origin_msg_id TEXT, body_rev INTEGER DEFAULT 1,
--   edited_seq INTEGER, retracted_seq INTEGER; kind CHECK gains 'system'

CREATE TABLE IF NOT EXISTS topic_snapshots (
  ws_id TEXT NOT NULL, thread_id TEXT NOT NULL, seq INTEGER NOT NULL CHECK (seq > 0),
  repo_id TEXT NOT NULL, snapshot_oid TEXT NOT NULL, tree_oid TEXT NOT NULL,
  base_commit_oid TEXT NOT NULL, parent_snapshot_oid TEXT, run_id TEXT,
  checkpoint_kind TEXT NOT NULL CHECK (checkpoint_kind IN ('shared_checkout_best_effort','isolated_worktree_exact')),
  trigger TEXT NOT NULL CHECK (trigger IN ('tool_event','turn_end','manual','fork','merge')),
  changed_paths_json TEXT NOT NULL DEFAULT '[]',
  PRIMARY KEY (ws_id, thread_id, seq),
  FOREIGN KEY (ws_id, thread_id) REFERENCES threads(ws_id, thread_id) ON DELETE CASCADE,
  FOREIGN KEY (ws_id, seq) REFERENCES events(ws_id, seq)
) STRICT;

CREATE TABLE IF NOT EXISTS code_anchors (
  ws_id TEXT NOT NULL, anchor_id TEXT NOT NULL, repo_id TEXT NOT NULL,
  thread_id TEXT NOT NULL, msg_id TEXT NOT NULL,
  origin_tree_oid TEXT NOT NULL, path TEXT NOT NULL, origin_blob_oid TEXT NOT NULL,
  byte_start INTEGER NOT NULL CHECK (byte_start >= 0), byte_end INTEGER NOT NULL,
  symbol_path TEXT, content_blake3 TEXT NOT NULL,
  blocking INTEGER NOT NULL DEFAULT 0 CHECK (blocking IN (0,1)),
  state TEXT NOT NULL DEFAULT 'open' CHECK (state IN ('open','resolved','withdrawn')),
  created_seq INTEGER NOT NULL, updated_seq INTEGER NOT NULL,
  PRIMARY KEY (ws_id, anchor_id), CHECK (byte_end >= byte_start),
  FOREIGN KEY (ws_id, msg_id) REFERENCES messages(ws_id, msg_id)
) STRICT;

-- Derived caches and cursors: NOT in events, droppable, rebuildable
CREATE TABLE IF NOT EXISTS anchor_projections (
  ws_id TEXT NOT NULL, anchor_id TEXT NOT NULL, target_blob_oid TEXT NOT NULL, target_path TEXT NOT NULL,
  byte_start INTEGER, byte_end INTEGER, algo_rev INTEGER NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('exact','shifted','edited','symbol','fuzzy','orphaned')),
  PRIMARY KEY (ws_id, anchor_id, target_blob_oid, target_path)
) STRICT;
CREATE TABLE IF NOT EXISTS facet_cursors (   -- github_mirror | matrix | zulip | webhook outbox
  ws_id TEXT NOT NULL, facet TEXT NOT NULL, acked_seq INTEGER NOT NULL DEFAULT 0,
  state_json TEXT NOT NULL DEFAULT '{}', PRIMARY KEY (ws_id, facet)
) STRICT;
CREATE TABLE IF NOT EXISTS read_cursors (    -- monotone max register; deliberately outside the log
  ws_id TEXT NOT NULL, principal_id TEXT NOT NULL, thread_id TEXT NOT NULL,
  read_through_seq INTEGER NOT NULL, PRIMARY KEY (ws_id, principal_id, thread_id)
) STRICT;
```

`read_cursors` is the one exception to "everything goes through the log". My rule: state goes in the log if another principal's decision can depend on it.

```rust
// sig-proto: the wire shape is Zulip's [{operator, operand, negated}]
pub struct Narrow(pub Vec<NarrowTerm>);                       // conjunction
pub struct NarrowTerm { #[serde(default)] pub negated: bool, #[serde(flatten)] pub op: NarrowOp }
#[serde(tag = "operator", content = "operand", rename_all = "kebab-case")]
pub enum NarrowOp {
    Channel(String), Topic(String), Thread(String), Sender(String), Kind(MessageKind),
    Is(IsFlag),      // unresolved | resolved | unread | steer-pending | dissented | fork | live
    Has(HasFlag),    // anchor | open-question | snapshot | fact
    Touches(String), Symbol(String), Repo(String), Run(String), Task(String),
    Rank(RankTag), ForkOf(String), Before(u64), After(u64), Near(u64), Search(String),
}

// WorkspaceCommand additions
CreateChannel { channel_id, slug, name, repo_id: Option<String>, visibility }
MoveMessages  { from_thread_id, to: MoveTarget /* Existing{thread_id} | New{thread_id,channel_id,title} */,
                range: MsgRange /* All | From{msg_seq} | Only{msg_seqs} */, if_from_updated_seq: Option<u64> }
RenameTopic   { thread_id, title, if_updated_seq: Option<u64> }
ResolveTopic  { thread_id, status: ThreadStatus, support_fact_id: Option<String> }
EditMessage   { msg_id, if_rev: u64, body_md }      RetractMessage { msg_id }
ForkTopic     { parent_thread_id, child_thread_id, at_seq: u64, title,
                worktree: ForkWorktree /* None | AtSnapshot | Fresh{base_oid} */, intent: ForkIntent }
GraftFork     { child_thread_id, into_thread_id, summary_msg_id, summary_md, candidate_oid: Option<String> }
RecordTopicSnapshot { thread_id, repo_id, run_id: Option<String>, snapshot_oid, tree_oid, base_commit_oid,
                expected_parent_snapshot_oid: Option<String>, checkpoint_kind, trigger, changed_paths }
PlaceAnchor   { anchor_id, msg_id, repo_id, origin_tree_oid, path, origin_blob_oid,
                byte_start, byte_end, symbol_path: Option<String>, content_blake3, blocking: bool }
ResolveAnchor { anchor_id, state }

// WorkspaceEffect additions
ChannelUpserted(Channel), MessageRevised(Message), AnchorUpserted(CodeAnchor), TopicSnapshotRecorded(TopicSnapshot),
MessagesMoved { from_thread_id, to_thread_id, msg_ids: Vec<String>, deduped: Vec<String> },
TopicForked   { parent_thread_id, child: Thread, at_seq: u64, copied: u32, snapshot: Option<TopicSnapshot> },
```

- **`MoveMessages.range`** is Zulip's `change_all`, `change_later` and `change_one`.
- **One AST, five consumers:** the SQL compiler, the server-side live filter (`/live?narrow=`), the TS evaluator, `sig_inbox_poll`, and the Zulip and Matrix list views.
- **Teeth to write with it:**
  - Moving a set A→B then B→A is the identity.
  - A fork followed by a graft with no child posts is a no-op.
  - The three narrow evaluators agree on generated workspaces.
  - Projection is the identity on an unedited blob.

## 4. Part II

### A. `sig-sim`

- **First target:** a model-based test of `decide`/`project`. Generate command tapes and check idempotent replay, seq contiguity, and that folding the effects equals the tables.
- **Then run the same tape through the TS store.** That is the Rust↔TS bijection tested dynamically, and it is the reason to own a `ChoiceTape` instead of using `proptest` alone. One tape format replays in both languages and lives in `.sig/teeth/*.seeds.jsonl`.
- **Universe fork without unsafe:** a custom SQLite VFS needs FFI, which conflicts with `forbid(unsafe_code)`. Use `Connection::serialize`/`deserialize` to fork an in-memory database. Torn-write faults need the VFS; defer them.
- **JS scheduling limit:** PCT only controls code that passes through the universe's gates. Ambient microtasks stay uncontrolled.
- **Topic wiring:**
  - A violation opens an `incident` topic (the kind already exists) with the shrunk tape as an artifact and a new `ObservedPayload::SimViolation`.
  - The fix happens in a fork pinned to the failing snapshot.
  - Resolving the topic requires an `Observed` green replay at the merged commit.
  - A witness proposal is a message with an anchor on the code it constrains, calibrated by the existing `GateCalibrator`.
- **Check:** whether `is_test_definition_path` in `jail.rs` already covers `.sig/teeth/`. I did not confirm it.
- **Unverified numbers:** 10,000 seeds per second and 99.5% PBT-Bench recall are claims from the docs. Measure them.

### B. `sig-analyze`

The order of preference is: generate where you can, lint where you must, differential-test the rest.

- **Generate:**
  - TS types from `sig-proto`, replacing the hand-written `types.ts`.
  - The roughly 400 lines of `*_to_str`/`*_from_str` codecs in `schema.rs`.
  - The SQL `CHECK` lists, from the same enums.
- **Schema:** parse the DDL into a model and emit both dialects. The string-replace Postgres DDL will break on the partial unique index proposed above.
- **Anti-island check:** a declared `SURFACE` table in `sig-proto`. Each capability names its command, route, MCP tool, CLI subcommand, SDK method, UI test ID and tooth.
  - `sig-analyze` verifies each name resolves to a real AST node (`syn` for Rust, `oxc_parser` for TS) and that nothing exists outside the table.
  - Holes must be declared as `Absent { layer, reason }`. `GithubMirror` becomes a visible debt entry instead of a silent 422.
- **Tenant isolation:** extract SQL string literals from `sig-store` and require a `ws_id` predicate on every tenant table.
- **Ambient nondeterminism:** for Rust, this is `disallowed-methods` in the existing `clippy.toml`, not new code. Custom oxc rules cover TS only.
- **Bug-class ratchet:** rules are data (ast-grep patterns in `.sig/rules/`). Each needs a fixture where the original bug matches and the fix does not, calibrated by the same `GateCalibrator`.
- **`tsgo`:** I am not confident it exposes an embedding API. Treat it as a subprocess type-checker and check the current docs.

### C. `sig-mesh`

- **shikka's lock protocol** is 265 lines of Python. The owner lock's file descriptor is passed to the child, so a dead supervisor cannot spawn a second writer. Stop takes the leases lock exclusively and refuses while builds hold it shared. That ports to safe Rust directly.
- **Relocation is Linux-only.** shikka's `DEVELOPERS.md` says Darwin still scopes actions to the checkout root. Binding every worktree at `/workspace` inside `bwrap` makes Cargo fingerprints valid across clones, but macOS has no equivalent. The Mac orchestrates and the Linux boxes execute.
- **Mtime pitfall:** a fresh `git worktree` checkout resets mtimes and invalidates Cargo's cache. Clone a warm worktree with `clone_dir_cow`, then check out only the changed files.
- **No new job table.** `runs` already has `leased`, `attempt_fence`, `heartbeat_at_ms` and `runner_node_id`. Builds, test shards and sim sweeps are runs, and their output reaches the Loom through the existing stream hub.
- **Containment is structural.** Every mesh job runs in a cgroup with `MemoryMax` (`CgroupV2Spec` exists), with admission summed against a per-box budget.
- **Disk is a lease too.** Check free space at admission, set a per-topic quota, refuse instead of deleting, and garbage-collect only paths in the mesh's own manifest.
- **Unverified machine facts:** I did not read `~/swarm/MACHINES.md`. The brief says hbox has 24 threads; your `swarm-build` pins cores 0–15. Reconcile that before sizing semaphores.

### D. `sig-sandbox-rt`

- **Start with `rquickjs`.** It has a safe API, a small build, an interrupt handler for step limits, and a memory cap. Override `Date` and `Math.random`.
- **Not `deno_core` in-process.** Its op macros expand to unsafe code inside your crate, and V8 is a heavy build.
- **For Node compatibility,** run real `node` or `deno` as a subprocess inside the existing OS sandbox, with `packages/sim` preloaded.
- **Python:** write the `sys.monitoring` harness in Python and run it under the sandbox with a pinned hash seed. Do not embed CPython.
- **Capabilities:** every host function (`sig.post`, `sig.fetch`, `sig.now`) is an explicit op recorded in an effect trace and authorized by a macaroon attenuated to the topic. That gives island 2 its first real caller.
- **If scripts need snapshot and fork,** host QuickJS in `wasmtime`. Fuel gives deterministic preemption points, and linear memory is the snapshot. Put it behind a `trait ScriptRt` and add it when needed.
- **Unverified:** the 0.5 ms figure. Benchmark it.

## 5. Six laws against a sixth island

1. Every mutation is a command, then an event, then effects. Every facet is rebuildable from events.
2. One cut: `seq` names messages, worktree, anchors and facts together.
3. One calibrator for teeth, properties and lint rules.
4. One job table (`runs`) for agents, builds and sweeps.
5. One outbox (`facet_cursors`) for GitHub, Matrix, Zulip and webhooks.
6. One `SURFACE` table, mechanically enforced.

**Proposed order:**
1. The `decide`/`project` split and a migration ladder.
2. `msg_seq` as workspace seq, channels, move and narrow.
3. Snapshots, anchors and fork.
4. The outbox, then `GithubMirror` and the Matrix sidecar.

`sig-sim`'s fold test rides along with step 1; `sig-analyze`'s generators ride along with step 2.

## Questions for Round 2

1. Do you accept fork-by-copy, or do you want ancestry with as-of reads? Which do you want when a message moves out of the parent after a fork?
2. Should `ResolveTopic` on an `incident` topic hard-require `Observed` support, or should that be policy per channel?
3. For `ReferenceOnly` repos the server has no blobs, so anchor projection must run client-side. Is a capability bit acceptable, or do live topics require `HostedBare`?
4. Is unencrypted-by-design for SIG-native Matrix rooms acceptable to Ember and Alif as a product statement?
