# Where authority belongs in the SIG Rust workspace

**Architectural study 02 · 25 November 2026 · for Ember**

Start with merge enqueue, put its release-gate update behind one capability-checked operation, then migrate the peer bus to an event-backed projection. Enqueue has three implementations of the same custody transition. The bus exposes the difference between a linearizable row update and a change a subscriber can recover at a workspace cut. After both work, move the sprint lifecycle into its existing TypeSwarm program.

SIG already has a decision kernel. `sig_store::decider::decide` receives selected state, actor, command, sequence, time and envelope evidence. Its caller serializes and signs the result. The missing service owns the work *around* that decision. Use A for authority, B for durable truth and C for policies whose effects A can express. Keep Git, HTTP and QuickJS out of the store. The combined design case is **16,100 net authored lines**. 40,000 requires a much stronger assumption about replaceable code. [Decider](../../sig-v2/crates/sig-store/src/decider.rs) · [Commit path](../../sig-v2/crates/sig-store/src/store/commands.rs)

## The working tree measured

The shared checkout had active edits at intake, with HEAD `2c97f866e9f7fd306b7b3f6729cde4302a2313f8`. I captured the files before counting. Rust source manifest SHA-256 is `28800d5ff720df1e8ed7269edeb42a9e96481be85670a8bf6d2c4f993174576f`. Reproduce it by hashing the concatenation of each sorted repository-relative path, a NUL and the binary SHA-256 of that file.

* **Physical Rust** under `crates/*/src` totals **474 files / 263,995 lines**, including blank lines, comments, platform branches and embedded tests. Adding crate integration tests gives **555 / 329,905**. Neither definition reproduces 486 / 267,579.
* **Production LOC** below removes named test files/modules (`tests`, `tests_*`, `*_tests`) and the Rust item ranges attached to simple `#[cfg(test)]` or test attributes. All 474 sources parsed with tree-sitter. The result is **434 files / 233,237 physical lines**. Macro expansion, binary reachability and packaged TS/JS are outside this measure.
* **Record references** reproduce **365 matching source lines across 81 daemon files** (369 substring occurrences). Counting production dot-method calls containing `workspace_record` yields **291 in 74 files**, comprising 100 get, 74 upsert, 57 list, 47 update, 11 delete and 2 quarantine. The latter excludes free helpers, triples returned from transaction callbacks and bundle field accesses.

### Cargo graph

Out/in count direct internal normal dependencies and reverse dependents, including target-specific edges and excluding dev-dependencies. In the last column `sig-` is implicit. `vcs → exec` is Windows-only. [Workspace manifest](../../sig-v2/Cargo.toml)

| Crate | Files | Physical LOC | Production LOC | Out / in | Internal dependencies |
|---|---:|---:|---:|---:|---|
| `sigd` | 183 | 106,554 | 96,582 | 12 / 0 | analyze, cv, exec, facet, ledger, pg, programs, proto, sim, store, stream, vcs |
| `sig-cli` | 55 | 27,334 | 23,678 | 8 / 0 | analyze, cv, exec, proto, sim, store, stream, vcs |
| `sig-store` | 50 | 25,704 | 23,635 | 3 / 4 | ledger, proto, schema |
| `sig-analyze` | 41 | 20,058 | 17,534 | 2 / 2 | proto, vcs |
| `sig-exec` | 34 | 19,876 | 17,039 | 2 / 3 | ledger, proto |
| `sig-cv` | 22 | 15,192 | 12,263 | 3 / 2 | proto, stream, vcs |
| `sig-programs` | 20 | 12,237 | 10,425 | 1 / 1 | proto |
| `sig-vcs` | 17 | 10,468 | 8,884 | 3 / 4 | exec, proto, stream |
| `sig-sim` | 13 | 7,108 | 6,278 | 4 / 2 | ledger, proto, store, stream |
| `sig-facet` | 10 | 5,963 | 4,830 | 1 / 1 | proto |
| `sig-proto` | 13 | 4,702 | 4,196 | 0 / 12 | — |
| `sig-ledger` | 7 | 3,759 | 3,108 | 1 / 4 | proto |
| `sig-stream` | 4 | 3,019 | 2,764 | 1 / 5 | proto |
| `sig-schema` | 3 | 1,891 | 1,891 | 0 / 2 | — |
| `sig-pg` | 2 | 130 | 130 | 2 / 1 | schema, store |

The daemon owns 41.4% of production Rust. Its twelve dependencies are reasonable for the composition root. `sig-programs` only depends internally on `sig-proto`. The daemon supplies its host implementation. `sig-store::database::Connection` already runs shared statements and row decoders across SQLite and PG. `sig-pg` is a 130-line listener and re-export layer with substantial differential tests outside `src`. Preserve that direction. [Database abstraction](../../sig-v2/crates/sig-store/src/database.rs) · [PG library](../../sig-v2/crates/sig-pg/src/lib.rs)

### Daemon subsystems

Each file and its same-stem directory form one group. **Peers** counts distinct other groups named by `crate::group` paths, mapping `programs_api` to `programs`. **Auth** counts `.authenticate*()` calls and **Store** counts `.store.` chains across whitespace. **Record** is the method count above. These lexical coupling measures exclude comments and test items. They miss grouped imports, aliases, `super` and indirect calls. Columns overlap.

| Subsystem | Files | Production LOC | Peers | Auth | Store | Record |
|---|---:|---:|---:|---:|---:|---:|
| `programs` | 14 | 9,516 | 30 | 8 | 89 | 31 |
| `discussions` | 8 | 6,048 | 5 | 17 | 67 | 12 |
| `forge` | 7 | 5,241 | 10 | 10 | 50 | 29 |
| `witness` | 5 | 4,947 | 7 | 11 | 7 | 8 |
| `mcp_http` | 14 | 4,765 | 24 | 3 | 60 | 2 |
| `stream_api` | 6 | 4,029 | 13 | 9 | 29 | 4 |
| `identity_api` | 9 | 3,671 | 8 | 11 | 29 | 15 |
| `step_runner` | 7 | 3,501 | 6 | 0 | 21 | 2 |
| `core_api` | 6 | 3,439 | 14 | 21 | 61 | 0 |
| `merge_api` | 6 | 3,010 | 9 | 3 | 27 | 9 |
| `verify_ladder` | 9 | 2,866 | 9 | 1 | 11 | 6 |
| `outbox` | 4 | 2,818 | 7 | 2 | 18 | 8 |
| `veteran_api` | 6 | 2,756 | 4 | 6 | 12 | 3 |
| `cloud_dispatch` | 5 | 2,682 | 7 | 9 | 45 | 25 |
| `publish_keygate_api` | 9 | 2,617 | 10 | 8 | 15 | 7 |
| `cap_auth` | 4 | 2,603 | 5 | 3 | 21 | 4 |
| `mesh_analyze_api` | 6 | 2,088 | 5 | 13 | 4 | 3 |
| `preview_api` | 5 | 1,851 | 3 | 6 | 6 | 0 |
| `state` | 4 | 1,813 | 9 | 5 | 19 | 1 |
| `stripe_billing` | 5 | 1,800 | 4 | 5 | 20 | 16 |
| `views_api` | 2 | 1,756 | 7 | 4 | 10 | 5 |
| `prompt_completion` | 2 | 1,704 | 6 | 0 | 8 | 8 |
| `governance_and_tattler_api` | 3 | 1,454 | 10 | 14 | 61 | 6 |
| `main` | 1 | 1,365 | 0 | 1 | 4 | 0 |
| `bus_api` | 1 | 1,261 | 3 | 5 | 22 | 7 |
| `repo_api` | 1 | 1,109 | 4 | 3 | 4 | 0 |
| `scope_claims` | 1 | 1,069 | 6 | 0 | 20 | 2 |
| `secrets_vault` | 1 | 1,020 | 2 | 0 | 9 | 8 |
| `code_graph_api` | 3 | 995 | 3 | 6 | 16 | 11 |
| `sprint_api` | 1 | 928 | 5 | 2 | 9 | 2 |
| `facets_api` | 3 | 922 | 6 | 14 | 60 | 29 |
| `git_http` | 1 | 902 | 4 | 1 | 0 | 0 |
| `public_edge` | 3 | 899 | 1 | 0 | 0 | 0 |
| `custody_sign` | 1 | 874 | 1 | 2 | 7 | 4 |
| `handoff_api` | 1 | 833 | 10 | 5 | 19 | 7 |
| `campaign_api` | 1 | 785 | 5 | 6 | 25 | 9 |
| `sandbox` | 1 | 756 | 2 | 0 | 0 | 0 |
| `pricing` | 1 | 746 | 0 | 0 | 0 | 0 |
| `review_firewall_api` | 1 | 719 | 3 | 3 | 5 | 1 |
| `preview_tunnel` | 2 | 673 | 3 | 1 | 5 | 0 |
| `oracle_api` | 1 | 645 | 5 | 1 | 10 | 3 |
| `policy_stages` | 1 | 578 | 5 | 2 | 4 | 0 |
| `onboarding_api` | 1 | 525 | 2 | 1 | 3 | 0 |
| `navi_api` | 1 | 520 | 3 | 1 | 8 | 1 |
| `gate_api` | 1 | 277 | 2 | 2 | 2 | 2 |
| `links_and_impact_api` | 1 | 272 | 2 | 2 | 3 | 0 |
| `keygate_pool_api` | 1 | 231 | 2 | 3 | 0 | 0 |
| `git_truth` | 1 | 230 | 2 | 0 | 3 | 0 |
| `doc_merge` | 1 | 184 | 1 | 0 | 6 | 0 |
| `error_envelope` | 1 | 87 | 0 | 0 | 0 | 0 |
| `async_db` | 1 | 84 | 2 | 0 | 0 | 0 |
| `git_source` | 1 | 61 | 0 | 0 | 0 | 1 |
| `database_events` | 1 | 57 | 1 | 0 | 0 | 0 |

The daemon totals **183 files / 106,554 physical / 96,582 production LOC**, with **230 auth calls and 934 store chains**. Of 53 groups, **43 are mutually reachable** even on the explicit-reference graph, which includes type dependencies. `state` has 47 incoming peers and nine outgoing. `programs` reaches 30 peers and `mcp_http` reaches 24. Of 264 textual `.route(` registrations, 170 live in `main.rs`. Splitting those files again would barely change these relationships.

`AppState` exposes **41 public fields** and appears in 142 production files. One handle reaches the store, repo/exec paths, sandbox, Keygate, preview signer, spend locks, stewards, runners, trigger listeners and live presence. A data reader can be passed both a lookup facility and the means to act as a different principal. Split the process composition root from authorized workspace services, host resources and connection-local transport state. [AppState](../../sig-v2/crates/sigd/src/state.rs) · [Router](../../sig-v2/crates/sigd/src/main.rs)

### Three causes of coupling

**1. The reusable function lives at the wrong level.**

| Operation | Evidence in the live paths | Factoring consequence |
|---|---|---|
| Merge enqueue | REST accepts a `CommandRequest` and optional expected receipt sequence. MCP checks a run fence, classifies changed tests and builds an envelope. ProgramHost resolves the hosted base, infers the task and stores an envelope as runner. All three clone a release gate, fold `MergeUpserted` into it, stage the JSON, install it after commit and observe the enqueue. [REST, 399 LOC](../../sig-v2/crates/sigd/src/core_api/commands.rs) · [MCP, 251](../../sig-v2/crates/sigd/src/mcp_http/merge_tools.rs) · [Host, 1,197](../../sig-v2/crates/sigd/src/programs/host_impl.rs) | Preserve each input and actor contract. Unify evidence validation, commit, replay and observation. |
| Scope claim | REST (825 LOC) and MCP (707) already reach `scope_claims::acquire`. ProgramHost encodes typed arguments as JSON, calls `mcp_claim_scope` and writes a `"null"` recovery marker on conflict. [REST claims](../../sig-v2/crates/sigd/src/core_api/claims.rs) · [MCP leases](../../sig-v2/crates/sigd/src/mcp_http/leases.rs) · [Shared authority](../../sig-v2/crates/sigd/src/scope_claims.rs) | Keep overlap and fencing. Give conflict/wait/retry a typed result and revalidate a lease on resume. |
| Graph and bus | `repo_map` already serves HTTP and the program. MCP reuses `hosted_repo_at_revision`. `sig_bus` delegates to bus functions. Other program calls use `body_of`, decoding an Axum response through MCP. [Graph](../../sig-v2/crates/sigd/src/code_graph_api.rs) · [Program operations](../../sig-v2/crates/sigd/src/programs/workspace_ops.rs) | Remove transport types from the shared function. Retain bounded pages and scoped reads. |
| CLI | `sig mcp` forwards stdio to hosted MCP, reinitializes sessions and bounds output. Ordinary commands use the HTTP client. Hooks, PTYs and local Git operate on the user’s machine. [Proxy](../../sig-v2/crates/sig-cli/src/mcp.rs) · [Client](../../sig-v2/crates/sig-cli/src/api.rs) | Generate repeated request bindings. Counting the 23,678-line CLI as another server would inflate savings. |

Stage middleware identifies POSTs by URL, buffers the body, re-authenticates and interprets commands or MCP action names. Run-token caveats also interpret command and MCP arguments. Internal callers can enter below HTTP middleware. Put mutation-dependent checks on the operation. Keep origin, framing and request limits at ingress. A scan of `sigd/src` for DB driver names and common uppercase DML found no direct SQL. Routes couple to storage by selecting queries and sequencing store calls. [Stage middleware](../../sig-v2/crates/sigd/src/policy_stages.rs) · [Caveats](../../sig-v2/crates/sigd/src/cap_auth/caveats.rs)

**2. Records solved atomic persistence while leaving replay to each caller.** Legacy campaign and cursor files needed atomic updates and portable export. `workspace_records` supplied a workspace key, collection, ID, text payload and timestamp, deliberately tolerating rows predating a workspace. I compiled the captured schema emitter outside the checkout and executed its DDL on SQLite 3.54.1 with foreign keys enabled. It produced **21 STRICT tables / 26 declared indexes**. A plain-text record for an absent workspace committed, leaving **one record, zero workspaces, zero events**. This tests DDL. Runtime admission is separate. The 18 inline tables are supplemented by `cut_keys`, `cut_versions` and `blob_refs`. [Schema](../../sig-v2/crates/sig-schema/src/tables.rs) · [History tables](../../sig-v2/crates/sig-schema/src/history.rs)

A standalone record upsert takes a workspace transaction without advancing `head_seq`. A command callback can write records *inside* its event transaction without recording them in the effects. `record_discussion_change` implements a third path with its own replay, projection and broadcast. A bus send commits a post before its metadata and board updates. Death between those writes leaves a message at a real sequence with incomplete board state. Its live sidecar delta helps current subscribers. It cannot supply missing durable metadata to replay. By comparison, bus touches expire in 20 minutes and per-reader cursors only acknowledge delivery. The storage API hides precisely these differences. [Record operations](../../sig-v2/crates/sig-store/src/store/queries.rs) · [Discussion commit](../../sig-v2/crates/sig-store/src/store/discussion_records.rs) · [Bus writes](../../sig-v2/crates/sigd/src/bus_api.rs)

**3. Rust and TS split workflows halfway through their lifecycle.** The campaign route creates tasks, drives/resumes a program, projects rounds/steers and finalizes state. A TS program already implements the builder/reviewer loop. The sprint route prepares tasks and compensations, launches TS and interprets receipts. TS claims, forks, checks and enqueues. Auditions combine Rust slot sealing with Rust interpretation of an existing TS panel. Each scenario acquires bespoke launch, receipt and recovery code. Reviewer ordering and escalation can vary by workspace. Git truth, actual spend, a consumed discharge and a measured exit status need one meaning across all of them. [Campaign](../../sig-v2/crates/sigd/src/campaign_api.rs) · [Sprint](../../sig-v2/crates/sigd/src/sprint_api.rs) · [Audition](../../sig-v2/crates/sigd/src/witness/audition.rs)

## A · One capability-authenticated WorkspaceKernel

A keeps today’s stores and workflow ownership. Its unit of reuse is a typed query, command or request for fenced actuation. The public `WorkspaceCommand` (25 variants), `WorkspaceEffect` (16) and `sig_programs::WorkspaceOp` (24) have different consumers. Map their existing spellings onto the decision owner. [Commands](../../sig-v2/crates/sig-proto/src/commands.rs) · [Effects](../../sig-v2/crates/sig-proto/src/events.rs) · [Host ops](../../sig-v2/crates/sig-programs/src/host_ext.rs)

```mermaid
flowchart LR
    CLI[CLI or stdio proxy] --> HTTP[REST or hosted MCP]
    HTTP --> Auth[Authenticate]
    Q[QuickJS host] --> Grant[Attenuate pinned grant]
    Auth --> K[WorkspaceKernel.execute]
    Grant --> K
    K --> Read[Scoped query]
    K --> Tx[Decide and commit]
    K --> Act[Frozen intent and fenced actuator]
```

Proposed private `sigd` interface, using the existing `WorkspaceStore`. Keep shared wire DTOs in `sig-proto`. The sealed operation supplies its result type. Only the authority module can mint a context or admit an operation.

```rust
pub(crate) struct OpContext {
    principal: AuthenticatedPrincipal,
    cap_chain: VerifiedAuthority,
    ws_id: WorkspaceId,
    trace_id: TraceId,
}
pub(crate) struct WorkspaceKernel {
    store: Arc<WorkspaceStore>,
    custody: Arc<CustodyServices>,
    actors: Arc<WorkspaceAuthority>,
}
pub(crate) struct Admitted<'a, O> {
    ctx: &'a OpContext,
    rights: EffectiveRights,
    _op: std::marker::PhantomData<fn(O)>,
}
pub(crate) trait KernelOp: sealed::Sealed + Send + Sized {
    type Reply: Send;
    fn requirement(&self) -> Requirement;
    fn run<'a>(self, k: &'a WorkspaceKernel, grant: Admitted<'a, Self>)
        -> impl Future<Output = Result<Self::Reply, OpError>> + Send + 'a
    where Self: 'a;
}
impl WorkspaceKernel {
    pub(crate) async fn execute<O: KernelOp>(
        &self, ctx: &OpContext, op: O,
    ) -> Result<O::Reply, OpError> {
        let rights = self.actors.admit(ctx, op.requirement()).await?;
        let grant = Admitted { ctx, rights, _op: std::marker::PhantomData };
        op.run(self, grant).await
    }
}
pub(crate) struct EnqueueMerge {
    id: OperationIdentity,
    candidate: PreparedCandidateInput,
    expected_receipt_seq: Option<u64>,
}
impl sealed::Sealed for EnqueueMerge {}
impl KernelOp for EnqueueMerge {
    type Reply = EnqueueReply;
    fn requirement(&self) -> Requirement {
        Requirement::enqueue(self.candidate.scope())
    }
    async fn run<'a>(self, k: &'a WorkspaceKernel, grant: Admitted<'a, Self>)
        -> Result<EnqueueReply, OpError>
    where Self: 'a {
        k.custody.enqueue(&k.store, grant, self).await
    }
}
```

`VerifiedAuthority` distinguishes a session, caveated `SigCapV1`, pinned invocation and host measurement. Preserve initiator and effective actor. Intersect live frustum, entry surface, run/repo/ref/path caveats, manifest, taint and spend scope. Approvals require a human-interactive grant and lack MCP/program registrations. Runner observations cannot mint human decisions. Bind a discharge to the exact request. Recheck revocation, dissent and receipt version at commit, consuming the discharge with the authorized effect for store-local writes. Use the durable intent boundary for external I/O. Transport code receives neither raw store nor signer. [Token verifier](../../sig-v2/crates/sigd/src/cap_auth/mod.rs)

`EnqueueReply` contains the ack, envelope and test-change detail. Normalize an existing envelope, unresolved candidate or pinned program input separately. Verify required evidence against immutable OIDs. Preserve v1 op IDs, original request hashes and replay ordering before recomputing mutable defaults. Under the workspace lock, reload the actor, check the review fence, decide, sign, project and persist the gate delta. Install the cache after commit. Recover observations by `(ws,seq,observer)` if the caller loses its reply. Landing retains its independent expected-ref CAS. [Gate owner](../../sig-v2/crates/sigd/src/custody_sign.rs) · [Landing](../../sig-v2/crates/sigd/src/merge_api/landing.rs)

HTTP maps `OpError` to current status/code/headers. MCP preserves RPC IDs, sessions, aliases, `isError` and output budgets. ProgramHost passes a typed request with its journal key and attenuated actor. CLI uses its existing wire client. Generate codecs and tool definitions from a closed descriptor with explicit per-surface admission. Keep bounded blocking lanes and carry discharge scope across them. A kernel that returns `Arc<AppState>` would preserve the original coupling. Start with enqueue, claims and checkpoint spend. Leave connection management, Git CGI, range streaming and local PTYs at their protocol boundaries. [Blocking lanes](../../sig-v2/crates/sigd/src/async_db.rs) · [Tool definitions](../../sig-v2/crates/sig-proto/src/mcp.rs)

## B · Retire the generic record table

Tier one is ordered workspace history. Tier two is typed SQL state, both rebuildable projections and private operational authorities with explicit recovery/export contracts. CAS, Git and archives hold bytes. The endpoint is zero live generic record CRUD and zero `workspace_records` tables. A v1 archive decoder still recognizes the old field.

```mermaid
flowchart LR
    Cmd[Authorized command] --> TX[Workspace transaction]
    TX --> E[(Events)]
    TX --> R[(Current rows and cut indexes)]
    TX --> D[(Private fences and outbox intents)]
    E --> F[Visibility and version filter]
    F --> SDK[SDK fold]
    E --> B[Portable cut]
    D --> P[Explicit export policy] --> B
    CAS[Verified blobs and manifests] --> B
```

| Existing state | Destination and recovery law |
|---|---|
| `bus_messages`, `bus_board`, `message_moves`, `topic_redirects`, `topic_grafts`, `code_anchors`, `world_obligations` | Commit the address, move, redirect, anchor or obligation alongside its originating event. Index open asks and target IDs. Use immutable Git references and the conversation/repo audience. |
| `campaigns`, `sprints`, `auditions`, `witnesses`, `publications`, program installs and ratified pins | Event milestones, actors, exact policy/version, outcome and spend receipt. Project status at a cut. Keep blinded evidence in a protected relation until authorized reveal. |
| `fenced_claims` and parts, `release_gate` and parts, mesh leases, `run_claim_waits` | Persist holder, monotone generation, FIFO position and expiry on indexed rows. Event consequential acquisitions, releases, approvals and outcomes. Coalesce renewable deadlines. Preserve fences across expiry/restart and gate changes with the signed receipt. |
| `program_journals`, `program_effect_receipts`, `program_llm_steps`, dispatch holds, landing intents, webhook/Stripe deliveries | Private recovery tables keyed by run/step or provider/nullifier. Enforce unique request digests and journal versions. Freeze inputs before I/O. Preserve ambiguous liability until reconciled. Publish a redacted outcome once. |
| MCP/bus/facet cursors, `bus_touches`, presence, preview tunnels and heartbeats | Durable per-reader monotone offsets where promised. Shared TTL rows for cross-daemon touches or leases. Process-local sockets, tunnel handles and transient progress. |
| Passkeys, challenges, recovery codes, `issued_credentials`, `cap_key_epoch`, OAuth and webhook settings | Private ownership/counter/revocation tables, conditional single-use consumption and vault-slot references. Only authorized lifecycle notices belong in history. A public archive cannot reconstitute a usable credential. |
| `turn_capsules`, transcript packs, revisions, tool output, proposed sources | Immutable bytes in CAS or the stream archive. Typed (tenant, run, turn) and revision indexes with digest, length, scope and retention links. Preserve redaction at historical reads, search and export. |

A lease needs exclusion without one workspace sequence per heartbeat. A digest needs a tenant reachability check even when known to the reader. A historical fact must retain its rank and identity. [Custody generations](../../sig-v2/crates/sig-store/src/store/custody_records.rs) · [Mesh leasing](../../sig-v2/crates/sigd/src/mesh_analyze_api/jobs.rs) · [Blob visibility](../../sig-v2/crates/sig-store/src/frustum.rs)

**Projection contract.** Extend `sig-schema`’s `TableDef`/`IndexDef` with a closed rule language. Its generator checks event-field paths, column types/nullability, keys and workspace scope. `sig-store` interprets the rule over a typed ordinal. Emit the TS public fold from the same portable subset. An arbitrary Rust closure would require a second handwritten implementation.

```rust
// sig-schema. KeyMap and FieldMap are checked at generation time.
pub enum FoldRule {
    Upsert { table: TableId, key: KeyMap, fields: FieldMap },
    Delete { table: TableId, key: KeyMap },
    Max { table: TableId, key: KeyMap, column: ColumnId, value: EventField },
    PointToEffect { kind: EntityTag, key: EventField },
}
pub struct ProjectionDef {
    pub tag: EventTag,
    pub version: u16,
    pub tables: &'static [TableDef],
    pub indexes: &'static [IndexDef],
    pub rules: &'static [FoldRule],
    pub audience: Audience,
}

// sig-store. CutEvent binds sequence, ordinal, event version and data.
pub(crate) trait DomainProjection {
    const DEF: &'static ProjectionDef;
    type Event: DecodeVersioned;
    fn apply(tx: &ScopedTx<'_>, ev: CutEvent<'_, Self::Event>)
        -> StoreResult<()>;
}
```

Generate `apply` through `RowWriter`/`Connection`. Bind `ws_id` from `ScopedTx`. SQLite uses `BEGIN IMMEDIATE`. PG19 uses the workspace lock and `sig_tenant_app` with `sig.ws_id` under forced RLS. Insert the event before FK-dependent facts and fold rows/cut indexes before commit. Keep CAS validation, cryptography and redaction in explicit native hooks. Resume a projection by `(ws,seq,ordinal)`. Define last-ordinal-wins when two effects touch the same cut-index key. [Existing projector](../../sig-v2/crates/sig-store/src/projector.rs) · [Cut history](../../sig-v2/crates/sig-store/src/store/history.rs)

**Worked slice.** Add `BusAddressed` beside `MessageAppended` in one sequence. Define `bus_address(ws_id,msg_id,channel,to_principal_id,reply_to,kind,seq)`, PK `(ws_id,msg_id)` and indexes `(ws_id,to_principal_id,seq)` / `(ws_id,channel,seq)`. Validate and conditionally close the prior ask within that commit. Derive board pages ordered by sequence and message ID. Emit the extension only to viewers of the underlying message. For existing clients keep their message effect, cursor semantics and sidecar frame, now derived from the committed event. Reconnect recovers the same open asks. [Bus](../../sig-v2/crates/sigd/src/bus_api.rs)

**Compatibility.** Preserve v1 `WorkspaceEvent` tags and request hashes. Add schema IDs and upcasters. Fence old server readers before enabling incompatible stored effects. Negotiate new client effects or serve the existing projected snapshot. Test SQL at cut N against an independent fold, then the authorized SDK fold under duplicate delivery, pending dependencies and revocation. Keep SDK notification batching and local indexes. Use checked integer conversion at the JS boundary and a negotiated lossless representation above the safe-number range. [SDK fold](../../sig-v2/packages/sdk/src/store.ts) · [Rust oracle](../../sig-v2/crates/sig-sim/src/fold_bijection/vector_check.rs) · [TS parity](../../sig-v2/packages/sim/test/fold-bijection.test.ts)

**Migration to zero.** Inventory actual `(ws_id,collection)` groups, including dynamic names and detached rows. Assign each a decoder, owner, audience, retention, archive rule and migration watermark. Under a writer fence adopt each row once with stable op ID and payload digest. Retain a historic sequence only where evidenced. Otherwise emit a present-day adoption with a known-since cut. Tattles and fork points already validate/adopt old rows. Compare rebuilt state before switching readers, with a single write owner throughout. [Tattle adoption](../../sig-v2/crates/sig-store/src/store/tattles.rs) · [Fork adoption](../../sig-v2/crates/sig-store/src/store/fork_points.rs)

Bundle import preserves duplicate-field agreement between HTTP and store envelopes, plain run-ID exceptions, size limits, signature/digest checks, clone rebinding and outbox demotion. Export a consistent cut, reachable verified blobs and explicitly portable private state. Synthesize v1 rows for old readers where representable. Unknown legacy data can round-trip as restricted, inert archive attachments. Unrepresentable downgrades get a compatibility error. Drop the table after the last old writer is fenced and a restore accounts for every row. B exchanges schema and migration work for recoverable state at named cuts. [Portable format](../../sig-v2/crates/sig-store/src/portability.rs) · [HTTP bundle validation](../../sig-v2/crates/sigd/src/publish_keygate_api/bundles.rs)

## C · Six trusted organs and a ratified TypeSwarm control plane

C moves policy lifecycles into versioned programs. The existing HTTP sprint, campaign, audition and review routes resolve a pinned operation and invoke it with an attenuated grant. Rust bootstraps a known recovery program and a human route for replacing a broken pin.

```mermaid
flowchart TB
    P[Ratified workflows and facet policies] --> H[QuickJS and worker host]
    H --> A[Auth, passkeys, SigCapV1]
    H --> S[Store and custody ledger]
    H --> G[BareHost and VCS]
    H --> X[Sandbox and Keygate]
    H --> V[CodeGraph and VerifyLadder]
    V --> G
    V --> X
```

| Organ | Rust authority | Decisions delegated to TS |
|---|---|---|
| Store | `sig-store` decision, commit, receipt signing, frustum, CAS and `sig-ledger` holds, fences and two-party release | Campaign/sprint progression, reviewer assignment, escalation |
| BareHost / VCS | `sig-vcs` ODB, push jail, three-way composition, closure digest, expected-ref CAS and interrupted landing reconciliation | Eligible batch order and retry policy |
| Sandbox / Keygate | `sig-exec` vault, pinned egress, OS isolation, metering and unknown liability. `step_runner` supervises, reaps and reconciles children | Harness choice, fanout, subdivision of a real hold and response to failure |
| CodeGraph / VerifyLadder | `sig-analyze` tree-indexed analysis, `sig-vcs` footprints, `sig-cv` attribution and bounded workers for measurements | Which checks to request and what unresolved obligations mean to a review |
| Auth / Passkey / SigCapV1 | Binding, passkey verification, counters, discharges, revocation, actual human presence and non-proposer checks | Approval routing, reminders and timeouts |
| QuickJS / Worker Host | Pinned module loading, capability/taint checks, resource limits, journal fencing and cancellation. `sig-stream` framing, scrubbing and archive delivery | Installed campaigns, sprints, panel procedure, facet rules, merge policy and review routing |

These are six logical authorities in one deployment. An in-process Rust module boundary limits accidental authority. A VM/runtime fault still shares the address space. For stronger isolation, move QuickJS and expensive graph/check workers into restricted processes with bounded messages, immutable input digests and no inherited signer/store. If parser output authorizes a write, either verify its evidence separately or count the parser in that operation’s trusted base. [Sandbox](../../sig-v2/crates/sig-exec/src/sandbox/mod.rs) · [Ref CAS](../../sig-v2/crates/sig-vcs/src/bare_host/refs.rs) · [Graph cache](../../sig-v2/crates/sig-analyze/src/repo_map_and_scip/persistent.rs)

```rust
struct PinnedInvocation {
    ws: WorkspaceId,
    program: VerifiedClosure,
    run: ProgramRunId,
    grant: ProgramGrant,
}
trait WorkerPort {
    fn dispatch<'a>(&'a self, call: &'a PinnedInvocation,
        step: StepKey, effect: HostEffect)
        -> HostFuture<'a, EffectReceipt>;
}
```

`HostEffect` is a closed sum. Bind each receipt to input digest, program version, step/op ID, outputs and settled `NanoUsd`. Resume the original pinned closure or explicitly migrate step keys. Use `DurableStepJournal`’s revision CAS, pending-op reconciliation and completed-spend recovery. An ambiguous billed step goes to reconciliation. A workflow can park for human input. Only the authenticated human surface supplies the decision. [Journal](../../sig-v2/crates/sig-programs/src/journal.rs) · [Repo pins](../../sig-v2/crates/sig-vcs/src/repo_program_pin.rs)

**What moves.** Extend `workspace-sprint.ts` (409 LOC) with preparation, compensation policy and final summaries. Native code retains atomic overlap checks and cleanup when a VM exits. `builder-reviewer-loop.ts` (718) owns rounds, steers and budget-exhaustion routing. `blinded-audition.ts` (288) owns the panel. Rust seals the slot map, authorizes reveal and measures probes. `merge-check-selector.ts` (343) chooses checks. Rust enforces minimum approvals, exact head and dissent. Move all facet routing and mapping to ratified programs while keeping webhook authentication, secret use, wire codecs, quotas and durable outbox delivery native. The same split applies to review assignment versus permission to land. [Stdlib](../../sig-v2/crates/sig-programs/stdlib) · [Facet bridge](../../sig-v2/crates/sigd/src/facets_api.rs)

**Cost of the boundary.** `@sig/typeswarm` is a built-in virtual module backed by embedded JS. The SDK’s Effect bridge uses a caller-supplied runtime. An installed program cannot assume Node or arbitrary npm imports. Lower bounded Effect operations to the existing host ABI, pin transitive imports and record the runtime/compiler ABI in the invocation. Default workflow limits include 16 simultaneous host steps, 32 MiB heap, 250 ms CPU and 600 s wall time. Async effects cross a JSON string bridge, start a Tokio task and may persist a journal revision. [VM dispatch](../../sig-v2/crates/sig-programs/src/runtime/mod.rs) · [Virtual module](../../sig-v2/crates/sig-programs/src/compiler/typeswarm_module.rs) · [SDK Effect bridge](../../sig-v2/packages/sdk/src/effect/typeswarm-effect.ts)

An arm64 macOS release probe against `rquickjs 0.14.0` measured fresh `Runtime::new + Context::full + eval("1+1")` at **57 / 72 µs p50/p95** (200 samples, teardown excluded). A warm Rust string → JS `JSON.parse`/`stringify` → Rust string took **2.0 / 2.0 µs at 267 B, 19 / 24 µs at 4,107 B, 283 / 315 µs at 65,547 B** (500 samples each, one ASCII field). Auth, Tokio, Rust serde, journal I/O and worker IPC are additional. Send one bounded `symbolContext` per decision, or a digest/range handle. Keep frame processing, AST walks, row folds and branch CAS native. A VM round trip suits a minute-long agent turn. Serial calls copying full graph pages can dominate an interactive read.

Before entrusting review delivery to TS, fix the scheduler contract. `programs/triggers.rs` currently continues after broadcast lag and keeps its window in memory. Atomically enqueue a unique `(ws,pin,event-seq,trigger)` invocation and advance its authorized cursor. Catch up from committed events on restart. Keep backpressure, retries, quarantine and public-host spend limits in the host. [Trigger listener](../../sig-v2/crates/sigd/src/programs/triggers.rs)

## In-place regeneration and deletion budget

| Decision | A · operation kernel | B · event/projection algebra | C · TS control plane |
|---|---|---|---|
| First win | Same enqueue authority and replay across clients | Message and board visible at one cut | Change reviewer policy by ratifying a program |
| Compatibility risk | Existing op IDs, defaults, receipts | Old archives and mixed-version readers | In-flight runs pinned to earlier code |
| New trusted code | Context minting and requirement mapping | Rule compiler, import and projection | Host ABI, scheduler, pin and journal |
| Rework the design if | Adapters still need raw store/runner | Replay still needs live JSON records | Programs duplicate retries or issue chatty I/O |
| Can ship independently? | Yes, over current storage | Yes, under current routes | Needs durable scheduling and stable host effects |

**Economics.** The disjoint pools below are areas to inspect. “Retired” means authored source deleted. “Added” includes kernel, schemas, compatibility, generators and new TS/JS. Moved code counts at its destination. Track generated output and tests separately. The design case retires 44%, 37% and 40% of its respective pools before paying replacement costs. These are planning assumptions.

| Mechanism | Pool LOC | Conservative retired / added | Design retired / added | Stretch retired / added |
|---|---:|---:|---:|---:|
| A · shared authority, request codecs, custody commit | 27,280 | 8,200 / 3,600 | 12,000 / 4,000 | 17,500 / 4,800 |
| B · typed persistence, generated projection and portable mappings | 21,511 | 5,400 / 3,700 | 7,900 / 4,100 | 11,800 / 5,000 |
| C · remove Rust orchestration and bespoke recovery | 23,615 | 5,300 / 3,250 | 9,500 / 5,200 | 14,500 / 6,600 |
| **Net reduction** | **72,406** | **8,350** | **16,100** | **27,400** |

Pool definitions use `src` stems including submodules unless a file is named. Each file earns credit once.

* **A** — `sigd` core_api, mcp_http, scope_claims, bus_api, code_graph_api, governance_and_tattler_api, cap_auth, policy_stages and `programs/{host_impl,host_context,workspace_ops,effects,repo_context,routes}.rs` (21,198), `sig-programs/{host,host_ext,runtime/ext_dispatch}` (2,378), `sig-proto/mcp` (841), `sig-cli/{api,bus_cmd,audition_cmd,handoff_cmd,sprint_cmd,programs_cmd}` (2,863).
* **B** — `sig-store` schema, projector, portability and `store/{rows,queries,hot_queries,projections,history,custody_records,discussion_records,tattles,fork_points,commands}` (7,403), `sigd` discussions, identity_api, publish_keygate_api/bundles, stripe_billing, secrets_vault and custody_sign (14,108).
* **C** — `sigd` campaign_api, sprint_api, witness, facets_api, forge, views_api, navi_api, veteran_api, handoff_api, review_firewall_api, oracle_api, `programs/{triggers,execution,modules,alerts}` and merge_api/policy (22,084), `sig-facet/{notify,zulip_outbound}` (1,531).

A-only net 20,000 at the design replacement cost requires deleting 24,000 of 27,280 lines. Combined net 40,000 at stretch replacement cost requires deleting **56,400, or 78%** of the entire pool, including security, transport and recovery code. The evidence justifies pursuing 15–17K over a portfolio. Re-estimate from the first two completed slices.

1. **Unify the enqueue transaction.** Extract the gate commit from `core_api/commands.rs` (399 LOC), `mcp_http/merge_tools.rs` (251) and `programs/host_impl.rs` (1,197). Delete the replaced bodies in the same change. Replay the same candidate through REST, MCP, stdio and a pinned program. Under equal constrained authority require equivalent decisions, one event per operation identity, hash-conflict rejection, no second gate advance and stale-review refusal. Test different principals separately. Extend `e2e_authz_and_git_truth` and `e2e_signed_receipts_and_fenced_release`. Forecast the pilot in hundreds of lines. Measure its diff before extrapolating.
2. **Convert bus metadata at one cut.** Start in `bus_api.rs` (1,261), using the patterns in `store/discussion_records.rs` (108) and `store/history.rs` (353). Extend `e2e_peer_bus` and `e2e_sidecar_bundle_and_repo_multiverse` with death between insert and projection, duplicate retry, filtered replay and v1 restore. Extend `differential_pg19_lockstep` across two PG connections/daemons. Verify no cross-tenant rows on pool reuse and indexed bounded pages at a large cut. Keep rollback to an old reader possible while one writer is authoritative.
3. **Extend the successful primitives.** Move claims and checkpoints next. Exercise stale lease, revocation, one-shot discharge and spend replay at commit through each exposed facet. Replace writable custody JSON with typed, generation-checked rows. Migrate each remaining family with B’s cut protocol. Shrink `AppState` consumers operation by operation. Keep host-affine Git, stream and metered execution on their owning host until distributed fencing replaces process-local locks. Verify a restore before dropping the generic table.
4. **Move a whole sprint.** Keep the existing launch/list contract, cleanup and receipt fields. Exercise `e2e_zero_to_one_sprint_and_bundle` and `e2e_typeswarm_park_resume`. Kill after dispatch and before journal completion, ratify a new program, and resume the old invocation. Require one charge, one branch outcome, reconciled hold and one visible milestone. Extend to campaigns, auditions and facets only as their Rust lifecycles disappear.
5. **Check refinement at the authority boundary.** Extend `sig-analyze`’s semantic/surface passes to flag raw store/signer use in migrated adapters and check the MCP allowlist. Differentially compare an independent authority/fence/spend model, ack, SQL at cut N, permitted SDK view and restored bundle. Crash on both sides of each irreversible dispatch. Require a frozen intent and either an idempotent receipt or a reconcilable unknown. Track handler p95, query count, journal writes and bytes per host step alongside net LOC.

Keep these changes in their existing crates and under the existing wire protocols. The seL4-style gain is a smaller set of privileged transitions with explicit refinement obligations. A formal implementation proof remains separate work. The first review should follow one enqueue from MCP and ProgramHost to the same receipt mutation and identify the exact refusal point. The second should recover a bus cut’s open questions from a bundle.
