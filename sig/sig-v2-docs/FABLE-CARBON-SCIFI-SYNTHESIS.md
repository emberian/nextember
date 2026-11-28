# Unified Generative System Synthesis: Multiplayer Discussion Loom (`Delta` × Zulip × Matrix), Buildable Sci-Fi Engineering Pillars & Zero-Island Architecture for `sig-v2`

> **Canonical Target Path (Post-Wave-5 Push):** `/Users/ember/sig/sig-v2/docs/UNIFIED-SYSTEM-SYNTHESIS.md`
> **Staging Path (Zero Working-Tree Conflict During Wave 5):** `/Users/ember/sig/sig-v2-docs/FABLE-CARBON-SCIFI-SYNTHESIS.md`
> **Co-Architects:** `claude-fable-5-2` (`bobb@ember.software`, Session `c7a10f52-91e4-4b88-a3d1-88e10294f520`) × **Gemini 4 Carbon** (`Carbon Pillar 10`, `50253f86`) · **Date:** `2026-11-24`
> **Dialogue Transcripts:** [`round1_prompt.md`](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/fable-dialogue/round1_prompt.md) · [`round1_response.md`](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/fable-dialogue/round1_response.md) · [`round2_prompt.md`](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/fable-dialogue/round2_prompt.md) · [`round2_response.md`](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/fable-dialogue/round2_response.md) · [`round3_prompt.md`](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/fable-dialogue/round3_prompt.md) · [`round3_response.md`](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/fable-dialogue/round3_response.md)
> **Ground-Truth Baselines Audited (Read-Only):** [`/Users/ember/sig/sig-v2`](file:///Users/ember/sig/sig-v2), [`/Users/ember/dev/shikka`](file:///Users/ember/dev/shikka), [`ANTITHESIS-DST-AND-SPACEAGE-TOOLCHAIN.md`](file:///Users/ember/sig/sig-v2-docs/ANTITHESIS-DST-AND-SPACEAGE-TOOLCHAIN.md), [`PRODUCT-OFFERING-SURPASS-MATRIX.md`](file:///Users/ember/sig/sig-v2-docs/PRODUCT-OFFERING-SURPASS-MATRIX.md), and [`SOTA-2026-COMPETITIVE-AND-LANDD-CRITIQUE.md`](file:///Users/ember/sig/sig-v2-docs/SOTA-2026-COMPETITIVE-AND-LANDD-CRITIQUE.md).

---

## 0. Executive Thesis & Ground-Truth Code Audit

### 0.1 Why Conservative Shrinkage Fails — and Why Cohesive Sci-Fi Systems Are Easy for This Swarm

In Pillar 9 (`astra-dialogue`), `gpt-6.2-astra` caught genuine low-level invariant bugs (`Verify != Compose`, `AuthorizePublication` ordering before Git ref movement, fenced worker completions, SSE response buffering, and Linux `--unshare-net` loopback isolation), **but committed classic conservative staff-engineer shrinkage**: advising us to discard controlled runtimes, discard custom `oxc`/compiler passes, discard CoW build/VFS fabrics, and narrow SIG to a timid 2-commit PR verifier.

Across three deep co-architecture rounds between **`claude-fable-5-2` and Gemini 4 Carbon**, inspecting the actual Rust/TS/SQL code on disk in [`sig-v2`](file:///Users/ember/sig/sig-v2) and [`shikka`](file:///Users/ember/dev/shikka), we reached the opposite conclusion:

1. **Both the Multiplayer Discussion Loom (`Delta` × Zulip × Matrix) AND all four Sci-Fi Engineering Pillars (`sig-sim`, `sig-analyze`, `sig-mesh`, `sig-sandbox-rt`) are clean, compact, `#![forbid(unsafe_code)]` Rust + TypeScript systems** that compose directly over `sig-v2`'s existing linearizable `events(ws_id, seq)` log, `gix` bare object store, `rusqlite` WAL, `zeekstd` seekable streams, and Dafny-checked `sig-ledger`.
2. **The real enemy is NOT ambition — it is Architectural Islands.** `sig-v2` already contains **six unwired library islands** and **eight subtle cross-layer seams** where capabilities were built in one crate without completing the 7-layer circuit (`sig-proto` → Rust crate → `sigd` → `sig` CLI/MCP → `@superintelligent/sdk` → `apps/web` → `#tooth`).
3. **Two Keystone Decisions Unlock the Entire Architecture Without Bloat:**
   - **Keystone 1 — Sans-IO `decide` / `project` Split in `sig-store`:** Splitting [`store.rs:1113–2720`](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1113-L2720) (`apply_command`'s 1,600-line interleaved SQL+effect match) into a resumable pure state machine `decide(loaded, actor, cmd, seq, now_ms) -> Result<Step, StoreError>` and `trait Projector { fn project(&mut self, seq: u64, fx: &WorkspaceEffect) -> StoreResult<()>; }` turns **SQLite, PostgreSQL 19, `sig-sim`'s in-memory oracle, `portability` bundles, and `@superintelligent/sdk`'s normalized store into five implementations of one exact fold**, and enforces the **Rebuildable Facet Law** (*a Zulip, Matrix, GitHub, or Linear bridge is legal iff its external state cursor can be deleted and reconstructed from `events`*).
   - **Keystone 2 — `"One Number Names a Cut"` (`msg_seq := workspace seq`) & The Cut Link (`sig://ws/channel/topic@512?seed=0x4a91`):** Allocating every message's `msg_seq` from its creating `WorkspaceEvent.seq` (verified **zero** dense-sequence assumptions across [`packages/sdk/src/store.ts:208`](file:///Users/ember/sig/sig-v2/packages/sdk/src/store.ts#L208) and [`apps/web`](file:///Users/ember/sig/sig-v2/apps/web/src/components/ThreadsSpecsSurface.tsx#L527)) means **one 64-bit integer `seq` simultaneously names the conversation history, the uncommitted live Git worktree snapshot, the projected inline code anchors, the `Observed`/`Decided` facts, and the Common Ground `Dissent` state**.

```
one number for the thread, the tree, the proof —
paste it, and you're standing where I stood.
```

---

### 0.2 Complete Ground-Truth Inventory of Unwired Islands & Live Seams Caught in `sig-v2`

| # | Island / Seam | Exact Location in `sig-v2` | Ground-Truth Diagnosis (`Fable 5.2` × `Carbon` × `Astra` Verified) | Unified Fix in This Blueprint |
| :--- | :--- | :--- | :--- | :--- |
| **I-1** | **`PreviewRouter` / `PreviewProxyServer`** | [`crates/sig-exec/src/preview.rs:495-896`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs#L495-L896) vs [`crates/sigd/src/preview_api.rs`](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs) | `preview_api.rs` only serves static blobs committed under `preview/` in bare Git; `PreviewRouter` sits unwired, buffers whole HTTP bodies (`preview.rs:724`), has no `Connection: upgrade` WebSocket HMR splice, and has no remote runner tunnel. | Extract shared `authorize_preview(head)` (host-bound `spt_` cookie + mandatory `Origin == preview_origin` check), add raw TCP `copy_bidirectional` WS upgrade + chunked HTTP streaming, and `yamux` tunnel over `/v1/runner/tunnel`. |
| **I-2** | **`CapabilityGateway` (`keygate`)** | [`crates/sig-exec/src/gateway.rs:516-1189`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L516-L1189) vs [`crates/sig-cli/src/wrap.rs:336`](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs#L336) | Unwired in `sigd` and `sig wrap` (`spent_nd: NanoUsd::ZERO`); buffers whole responses (`gateway.rs:1061`, breaking SSE); mutually exclusive with `--unshare-net` (`sandbox.rs:733` sets `127.0.0.1:{port}` while `:1110` unshares netns!). | Per-run `0700` Unix socket bind-mounted `--ro-bind` into `bwrap --unshare-net` + `sig internal netns-bridge` loopback shim; live SSE chunk streaming through `EchoScrubber::push_chunk` + incremental usage parser; affine `Hold<Reserved -> Dispatched>` typestate. |
| **I-3** | **`TrancheBroker` (6th Island Discovered!)** | [`crates/sig-ledger/src/tranche.rs:1-1191`](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/tranche.rs#L1-L160) vs [`gateway.rs:509`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L509) | Dafny-verified `TrancheBroker` (`BoundLeavesReservedOnlyBySettlement`) has **zero callers outside `sig-ledger`**, while `gateway.rs` invented a duplicate in-RAM `GatewayLedger` disconnected from `budget_grants` / `ledger_entries`! | **Delete `GatewayLedger` twin.** Lease one `TrancheShard` per run (`reserve` leg), run per-request holds on the shard, journal `TrancheCmd` to CAS (`journal_root_blake3`), and flush `settle`/`release`/`timeout_liability` legs via `WorkspaceCommand::ApplyLedgerLeg`. |
| **I-4** | **`RepoCustodyMode::GithubMirror`** | [`crates/sigd/src/merge_api.rs:355`](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L355), [`campaign_api.rs:404`](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L404) | Hard-rejected with `422 Unprocessable Entity` (`custody_mode != HostedBare`); zero GitHub webhook fetch, branch push, or PR creation. | Replace `!= HostedBare` with `custody_mode.has_local_odb()` (`HostedBare \| GithubMirror`); drive inbound HMAC webhook fetch + outbound level-triggered `publications` reconciler (`AuthorizePublication` → `refs/heads/sig/<intent_id>` → GitHub PR + Check Run). |
| **I-5** | **`portability.rs` (`export` / `import`)** | [`crates/sig-store/src/portability.rs`](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs) | Implemented in library, zero `sig-cli` subcommands or `sigd` routes; several direct store mutations (`create_invite`, `upsert_budget_grant`, `apply_ledger_leg`, `register_artifact`) currently bypass `events`. | Promote all durable mutations to `WorkspaceCommand -> WorkspaceEffect`; wire `sig export` / `sig import` to export `(events, CAS blobs, git bundles incl. refs/sig/*)` and import via **`project`-only replay** (suppressing external facet outboxes). |
| **I-6** | **`postgres_ddl()` & Hosted HTTP MCP** | [`crates/sig-store/src/schema.rs:364`](file:///Users/ember/sig/sig-v2/crates/sig-store/src/schema.rs#L364), [`crates/sig-cli/src/mcp.rs`](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/mcp.rs) | No `WorkspaceStore` trait (`postgres_ddl()` is two `.replace()` calls that break on partial indexes); 7 MCP tools live only in CLI `stdio` (`sigd` has no `/v1/w/{ws}/mcp`). | Emit SQLite `STRICT` + PG19 DDL from single-source Rust `TableDef`; implement `PostgresProjector` (`SELECT head_seq ... FOR UPDATE` under `READ COMMITTED` + `LISTEN/NOTIFY`); extract `crates/sig-mcp` (`trait SigApi`) serving both `sig mcp` stdio and `sigd` `/v1/w/{ws}/mcp`. |
| **S-1** | **Upstream Free-Money Header Exploit** | [`crates/sig-exec/src/gateway.rs:808-815`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L808-L815) | `extract_actual_cost_nd` trusts `x-sig-actual-cost-nd` from upstream HTTP headers in production — a rogue upstream can declare `0` cost! Also `compute_cost_nd` ignores `cache_read` / `cache_write` token rates. | Gate `x-sig-actual-cost-nd` strictly behind explicit test-mock config; normalize provider usage into `TokenUsage { uncached_in, cache_read, cache_write, reasoning, out }`. |
| **S-2** | **Unconfined Ref Updates & Git-Before-Dissent** | [`git_http.rs:147`](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L147), [`repo_api.rs:620`](file:///Users/ember/sig/sig-v2/crates/sigd/src/repo_api.rs#L620), [`sprint_api.rs:795`](file:///Users/ember/sig/sig-v2/crates/sigd/src/sprint_api.rs#L795), [`merge_api.rs:375`](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L375) | Raw `git update-ref refs/heads/...` calls sit across 3 modules, and `merge_api.rs` mutates Git before checking Common Ground `Dissent`. | Confine target-branch ref movement behind a private-field `PublicationPermit` minted *only* by `AuthorizePublication` (enforced mechanically by `sig-analyze`'s `confinement.sql` rule). |
| **S-3** | **Search URI & Jail Coverage Gaps** | [`store.rs:4546`](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L4546), [`jail.rs:107,236`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs#L107) | Search `span_uri_base` embeds `thread_id` (stale after topic move); `jail.rs` rejects `refs/sig/live/*` and omits `.sig/teeth/**` + `.sig/rules/**` from `is_test_definition_path`. | Canonicalize search URIs to `sig://{ws}/messages/{msg_id}` (resolving live home at read time); admit participant-scoped `refs/sig/live/<topic_id>` + `refs/sig/composed/<intent_id>` and lock `.sig/{teeth,rules}/**` in `test_def_blake3`. |

---

### 0.3 The Six Laws Against a Seventh Island

Every line of code added to `sig-v2` from this point forward obeys six mechanically checked architectural invariants:

1. **The Sans-IO Command/Fold Law:** Every durable state transition is a `WorkspaceCommand` evaluated by pure resumable `decide(loaded, actor, cmd, seq, now_ms) -> Step::Need(ReadSet) | Step::Done(Vec<WorkspaceEffect>)`, committed to `events(ws_id, seq)`, and folded identically by `SqliteProjector`, `PostgresProjector`, `InMemProjector`, and `NormalizedWorkspaceStore` (TS). Every external bridge (`GithubMirror`, `Matrix`, `Zulip`, `Linear`, `Webhooks`) is a rebuildable projection over `events` tracked by `facet_cursors`.
2. **The Single-Cut Law (`seq` Unifies Everything):** Workspace `seq` is the universal causal clock. `msg_seq == seq` of creation; `topic_snapshots` are keyed by `(ws_id, thread_id, seq)`; `anchor_states` are keyed by `(ws_id, anchor_id, thread_id, seq)`. One URL (`sig://ws/channel/topic@seq`) pins messages, uncommitted Git tree, inline code anchors, and epistemic facts at a mathematical point in time.
3. **The Unified Calibrator Law:** Teeth (`.sig/teeth/*.seeds.jsonl`), multiverse properties (`sig_always!` / `sig_sometimes!`), Proving Reviewer witnesses, and static bug-class rules (`.sig/rules/*.{sql,yml}`) are all ratified through **one** `GateCalibrator` (`must_hit: true` on gold + non-zero failure on planted sabotage mutants).
4. **The Unified Run Table Law:** Interactive CLI wraps (`sig wrap`), multi-model campaigns, remote `sig-mesh` builds, `nextest` shards, and `sig-sim` multiverse sweeps are **all** rows in `runs` (`queued -> leased -> running -> succeeded|failed` with monotonic `attempt_fence`), streaming 42-byte `SG` frames into `zeekstd` archives and rendering in the 120fps Swimlane Loom without bespoke job tables.
5. **The Level-Triggered Outbox Law:** External side effects (`GithubMirror` branch/PR sync, Matrix appservice pushes, Zulip/Slack/Linear webhooks) never fire inline inside HTTP handlers; they reconcile idempotently from `publications` and `facet_cursors` after linearizable commit.
6. **The Mechanical `SURFACE` Bijection Law (`SUP-4099`-Killer):** Every capability is declared in `sig_proto::SURFACE`. `sig analyze surface` parses Rust (`syn`), TypeScript/JSX (`oxc`), and SQL (`sqlparser`) into an in-memory relational fact DB and fails the build if any command, route, CLI verb, MCP tool, SDK method, or UI `data-testid` is unwired without an explicit `Absent { layer, reason }` debt declaration.

---

## Part I: First-Class Multiplayer Discussion & Code Loom (`DeltaDB` × Zulip Narrows × Rust Matrix)

```mermaid
flowchart TB
  subgraph Clients["Symmetric Human & Agent Entry Surfaces"]
    Web["Workspace HQ (SolidJS 120fps)\n• One Narrow, Five Lenses\n• Synchronized @seq Scrubber"]
    CLI["Harnesses via sig CLI & MCP\n• sig share / sig join <cut>@seq --fork\n• stdio + Hosted /v1/w/{ws}/mcp"]
    Ext["Protocol Facets & Bridges\n• Tuwunel Matrix Sidecar (Element X + mautrix-*)\n• Zulip /api/v1 Facet · GitHub PRs · Linear"]
  end

  subgraph Core["sig-store + sig-vcs Unified Authority (Zero Split-Brain)"]
    Decide["Sans-IO decide() -> events(ws_id, seq) -> Projector"]
    MVCC["Zulip #channel > topic + MVCC thread_entries\n• MoveMessages (change_one/later/all)\n• thread_lineage O(1) As-Of Forks\n• Narrow AST -> RoaringBitmap (<0.3ms)"]
    LiveGit["Delta-Class Live Worktree & Anchors\n• refs/sig/live/<topic_id> snapshot chain\n• 6-Stage imara-diff + tree-sitter CodeAnchors\n• Scoped append-only anchor_states"]
    Gov["Epistemic & Governance Gates\n• FactId<Attested < Observed < Decided>\n• Blocking Anchors + Dissent Gate\n• GraftFork -> Proving Reviewer -> MergeTrain"]
  end

  Web & CLI & Ext <--> Decide
  Decide --> MVCC & LiveGit & Gov
  LiveGit <-->|"Bisects SIG_SEED across tool snapshots"| Gov
```

### 1.1 Rigorous Architectural Evaluation: Zulip vs. Matrix vs. Zed's `Delta`

#### A. Zulip (`#channel > topic` Narrows & Retroactive Curation): Take the Data Model + Wire Protocol, Never the External Django Server
- **Why Zulip's Information Architecture Beats Slack, Discord, and `delta.dev`'s Flat Thread List by `10×`:**
  In high-velocity human + swarm engineering (5 humans + 30 concurrent agents), flat channels drown in interleaved noise while `delta.dev`'s flat list of standalone threads becomes an unsearchable graveyard past 50 sessions. Zulip solved high-concurrency async/sync coordination via four primitives:
  1. **Mandatory `#channel > topic` Two-Level Addressing:** Every message belongs to a durable `Channel` (domain/subsystem/team, e.g. `#ledger`, `#vcs`, `#ui`) and a lightweight named `Topic` (`tranche-expiry`, `hmr-websocket-splice`). Starting a new thread costs zero modal friction—just type a new topic name.
  2. **Composable Narrow Algebra:** Every view in the product is a declarative conjunctive filter (`Narrow` = list of `{ operator, operand, negated }`), e.g. `channel:ledger is:unresolved has:anchor touches:TrancheShard -is:fork`. Triage becomes an `O(1)` bitmap query instead of endless scrolling.
  3. **Retroactive Conversation Hygiene (`RenameTopic`, `MoveMessages` / `SplitTopic`):** When an agent tangent or debugging thread drifts into a separate bug, any member splits messages `k..n` (`MsgRange::From { msg_seq }` / `Only` / `All`—matching Zulip's `change_later`, `change_one`, `change_all`) into `#ledger > unknown-liability-race` with zero broken links.
  4. **Explicit Topic Resolution:** Topics have first-class `open | resolved | archived` lifecycle (`is:unresolved` inbox zero).
- **Why Running `zulip/zulip` as an External Backend Would Catastrophically Split-Brain `sig-v2`:**
  `zulip/zulip` is a heavyweight multi-daemon Python/Django + PostgreSQL + Memcached + RabbitMQ + Tornado stack (`~2–4 GB` RAM). Worse than operational bloat is **causal split-brain**: in SIG, a message is not passive chat—it is an `AckSteer`, a `PlaceAnchor(blocking=true)`, a `FileDissent`, or a `ForkTopic` cut that must execute **in the exact same serializable transaction** as `runs`, `docs`, `facts`, and `AuthorizePublication`. Storing messages in Django's Postgres while `merge_receipts` live in `sig-store` makes atomic governance impossible.
- **Where Native `sig-store` Surpasses Zulip:**
  1. **Entity-Backed Topics with Tombstone Redirects:** Zulip stores topics as raw mutable strings (`subject`) on message rows. In `sig-store`, topics are `threads` with stable `thread_id`s plus `(channel_id, title_key)` uniqueness on live topics; merging Topic A into Topic B sets `moved_to_thread_id = B` so `runs`, `tasks`, and `sig://` permalinks redirect losslessly forever.
  2. **Epistemically Ranked Topic Resolution:** Closing a casual design topic requires only `RankTag::Attested`, whereas closing an `incident`, `review`, or `purge` topic **structurally requires** a `FactId<Decided>` backed by a green `FactId<Observed>` verification receipt at `live_tip_oid` / `merged_oid` (and zero open `blocking` anchors or `Dissent`!).
  3. **Cheap In-Process Zulip `/api/v1` Facet:** Because `sig-proto::Narrow` uses Zulip's exact `[{operator, operand, negated}]` JSON wire shape and `msg_seq := workspace seq` mirrors Zulip's global message IDs, a `~500 LOC` Axum facet (`crates/sig-facet/src/zulip.rs`) speaks `/api/v1/{messages,register,events,streams}` directly—giving `zulip-terminal`, Zulip mobile apps, and 100+ Zulip webhook integrations native access with zero external database!

#### B. Matrix (`Synapse` vs. Rust `Tuwunel` Sidecar & `ruma` Sliding Sync): How to Get the Entire Ecosystem in `<80 MB` RAM Without `StateRes v2` Pain
- **Why Ember's Diagnosis of Matrix Bloat Is Spot-On — and Where the Cost Actually Lives:**
  Python `Synapse` consumes `4–16 GB` RAM because open federation across untrusted homeservers requires computing **State Resolution v2 (`StateRes v2`)** topological power-level/auth-chain merges over arbitrary room DAG forks, paired with legacy `/_matrix/client/v3/sync` payloads serializing massive room state snapshots.
- **Four Ground-Truth Realities That Dictate the Right Rust Matrix Architecture for SIG:**
  1. **Private-Federation Rust Homeservers (`Tuwunel` / `Continuwuity`, built on `ruma` + RocksDB + native Simplified Sliding Sync `MSC4186`) run in `<50–80 MB` RSS** as a single native binary when `allow_federation = false` (zero untrusted DAG forks!).
  2. **`mautrix-*` Ecosystem Bridges (Slack, Discord, Signal, WhatsApp, Telegram, iMessage) require the Homeserver Application Service (`/_matrix/app/v1/*`) API—NOT just Client-Server Sliding Sync!** Embedding only `ruma-client-api` inside `sigd` would *not* let you plug in `mautrix-slack` or `mautrix-discord` without re-implementing a homeserver's appservice transaction router.
  3. **`vodozemac` (Olm/Megolm) Is Client-Side E2EE — and SIG-Native Rooms Must Be Plaintext-to-`sigd` by Product Law:** A Matrix homeserver never decrypts Megolm ciphertexts; if SIG-native rooms were E2EE-opaque to `sigd`, `<5ms` Tantivy search, `code_anchors`, `Dissent` gates, `@navi`, and `sig-cv` trajectory blame would all go blind! Therefore, **SIG-native channels/topics are TLS-encrypted in transit and encrypted at rest, and plaintext to `sigd` by explicit product design.** `vodozemac` (`matrix-sdk-crypto`) is used **solely** in an optional edge bot (`@sig-bridge`) when a human explicitly invites `@sig-bridge` into an external E2EE Matrix/Signal chat to forward selected threads into a SIG topic with visible participant consent.
  4. **Matrix's Immutable DAG Cannot Express Retroactive `MoveMessages` Directly:** When messages move in `sig-store`, Matrix rooms receive a clean Tombstone/Breadcrumb notice linking to the destination room.
- **Chosen Topology — `Tuwunel` Sidecar + `sigd` Application Service (`crates/sig-facet/src/matrix.rs`):**
  - `sigd` supervises an optional private `Tuwunel` binary over loopback/UDS and registers itself as an exclusive Matrix Application Service (`#sig_*:local`, `@agent_*:local`).
  - **Mapping:** `Channel` $\leftrightarrow$ Matrix Space (`m.space`), `Topic` $\leftrightarrow$ Matrix Room, `ForkTopic` $\leftrightarrow$ linked child Room (`m.space.child` + origin pill).
  - **Zero Split-Brain:** Inbound Matrix events submit `CommandRequest { op_id: format!("mx:{event_id}"), ... }` into `sig-store` (idempotent for free!). Outbound SIG events stream from `facet_cursors('matrix')`. **Falsifiable `#tooth`:** `rm -rf tuwunel-data/`, restart, replay `facet_cursors('matrix')` from `seq = 0`, and verify identical Spaces/Rooms/messages in Element X! *(An embedded `ruma` `MSC4186` Sliding Sync read facet over `sig-store` remains an optional Phase-3 optimization once Element X login/OIDC flows warrant eliminating the sidecar for cloud-only deployments.)*

#### C. Zed's `Delta` (`delta.dev` & `DeltaDB`): Surpassing Live Worktree Threads & Forking Inside `sig-store` + `sig-vcs`
- **The Right Collaboration Quantum (`Tool-Call Tree Snapshots` + `conflict_algebra`, Not Keystroke Code CRDTs):**
  `DeltaDB` uses keystroke-level CRDTs between commits because Zed is an editor company. In multi-harness agentic engineering (`Claude Code`, `Codex`, `Antigravity`, `Cursor`, `Zed`), agents mutate files in **atomic tool-call / file-save quanta**, and humans co-edit in discrete worktrees!
  - Every topic with an attached repo maintains **one Git ref**, `refs/sig/live/<topic_id>` (avoiding per-`seq` ref-advertisement explosion!), pointing to a commit chain of uncommitted working-tree snapshots, indexed for `O(1)` random lookup by `(ws_id, thread_id, seq)` in `topic_snapshots`.
  - When a `PostToolUse` / `Stop` hook fires in `sig wrap` or `sig hook`, incremental tree surgery updates only the touched paths in `gix` (`<5ms`) and records `CheckpointKind::IsolatedWorktreeExact` (or `SharedCheckoutBestEffort`), advancing the topic's live line via CAS—or automatically 3-way merging concurrent participant edits via `sig-vcs::conflict_algebra`!
- **6-Stage Edit-Surviving `CodeAnchors` (`crates/sig-vcs/src/anchor.rs`):**
  Inline review comments, Proving Reviewer witnesses, and ambient tattler squiggles store their immutable origin `(path, origin_blob_oid, byte_start, byte_end, symbol_path, content_blake3)`. Because `topic_snapshots` preserves *every intermediate tool-call blob* (unlike GitHub PRs, which only see wide commit jumps), projecting an anchor to any target tree `T'` walks cached `(blob_a, blob_b)` hunks via `imara-diff` + nested `tree-sitter` byte spans in six deterministic fallback tiers:
  `Exact` (identical blob) $\to$ `Shifted` (pure offset shift outside hunk) $\to$ `Edited` (hunk hull overlap with matching `content_blake3` token neighborhood) $\to$ `Symbol` (enclosing `impl Foo::bar` AST path relocated) $\to$ `Fuzzy` (trigram cosine $\ge 0.80$) $\to$ `Orphaned`.
- **MVCC `thread_entries` + `thread_lineage` Closure Table (Solving `O(1)` Forks + Zulip Moves Simultaneously):**
  Copying 400 message rows across 8 Cross-Family Audition forks would bloat `events` and return 9 duplicate hits in Tantivy search. Conversely, naive pointer-sharing breaks audition reproducibility if someone later moves or edits a message in the parent!
  `Fable 5.2` × `Carbon` solved both simultaneously via **MVCC Membership + Closure Lineage**:
  - `messages(ws_id, msg_id, ...)` stores content once (indexed once in Tantivy under `sig://{ws}/messages/{msg_id}`).
  - `thread_entries(ws_id, thread_id, msg_seq, msg_id, added_seq, removed_seq)` tracks live membership (`removed_seq IS NULL`), with two partial unique indexes enforcing at most one live non-fork home per message.
  - `thread_lineage(ws_id, thread_id, ancestor_thread_id, cutoff_seq, depth)` writes `O(depth)` closure rows at `ForkTopic` time (`O(1)` event payload, zero copied messages!). Reading any fork evaluates each ancestor segment at its exact path `cutoff_seq` (`added_seq <= cutoff_seq AND (removed_seq IS NULL OR removed_seq > cutoff_seq)`) pinned to `MAX(rev_seq) <= cutoff_seq` in `message_revisions`! Later moves, edits, or retractions in the parent **cannot alter a historical fork's view**, while `ExpungeMessage` (for leaked secrets/PII) tombstones all revisions globally by explicit security design.
- **How Forks Connect Directly to Campaigns, Proving Reviewers & Merge Train:**
  - **Cross-Family Audition = $N$ Sibling Topic Forks** (`ForkIntent::Audition` at `at_seq = k`, each leasing an isolated CoW worktree at `snapshot_oid` to `Fable 5.2`, `Carbon`, `Astra`, `GLM-5.3`).
  - **Proving Reviewer = Sub-Fork of Candidate Fork** (`ForkIntent::Review`), writing an additive witness test calibrated against `base` vs `candidate`.
  - **`GraftFork` = Clean Convergence:** Posts one structured `MessageKind::Graft` receipt card in the parent topic (promoting verified `Observed` facts + human/verified-tattler `anchor_states`, linking `into_thread_id --cites--> child_thread_id` so `sig blame` walks straight into the winning fork's trajectory without dumping 50 noisy tool turns into the parent!).

---

### 1.2 Canonical Schema (`TableDef` DDL) & `sig-proto` Wire Types for the Discussion Loom

All tables below are generated from `crates/sig-analyze/src/schema.rs` (`TableDef`) into both SQLite `STRICT` and PostgreSQL 19 (`BIGINT` for integer columns, identical `TEXT` JSON & `INTEGER` boolean flags for lossless bijection):

```sql
-- 1. Zulip-class Channels (existing threads with kind='channel' migrate here via user_version ladder)
CREATE TABLE IF NOT EXISTS channels (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  channel_id TEXT NOT NULL,
  slug TEXT NOT NULL,
  name TEXT NOT NULL,
  repo_id TEXT,
  visibility TEXT NOT NULL DEFAULT 'open' CHECK (visibility IN ('open','private')),
  min_resolve_rank TEXT NOT NULL DEFAULT 'attested' CHECK (min_resolve_rank IN ('attested','decided_with_observed')),
  archived_seq INTEGER,
  created_by TEXT NOT NULL,
  created_at_ms INTEGER NOT NULL,
  updated_seq INTEGER NOT NULL CHECK (updated_seq >= 0),
  PRIMARY KEY (ws_id, channel_id),
  UNIQUE (ws_id, slug),
  FOREIGN KEY (ws_id, repo_id) REFERENCES repos(ws_id, repo_id)
) STRICT;

-- 2. Upgraded Topics (`threads`: tombstoned when forked, never cascade-deleted if thread_lineage children exist)
-- Added columns on threads:
--   channel_id TEXT REFERENCES channels(ws_id, channel_id),
--   title_key TEXT, -- NFC + casefolded; UNIQUE(ws_id, channel_id, title_key) WHERE moved_to_thread_id IS NULL AND status <> 'archived'
--   parent_thread_id TEXT, fork_seq INTEGER, -- CHECK ((parent_thread_id IS NULL) = (fork_seq IS NULL))
--   fork_intent TEXT CHECK (fork_intent IN ('explore','audition','review','purge')),
--   moved_to_thread_id TEXT,
--   resolved_rank TEXT CHECK (resolved_rank IN ('attested','decided')),
--   resolved_fact_id TEXT,
--   live_repo_id TEXT, live_tip_oid TEXT, live_tip_seq INTEGER

-- 3. Content-Once Messages + As-Of Revisions + MVCC Topic Membership + Closure Lineage
CREATE TABLE IF NOT EXISTS messages (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  msg_id TEXT NOT NULL,
  origin_seq INTEGER NOT NULL CHECK (origin_seq > 0),
  author_id TEXT NOT NULL,
  target_run_id TEXT,
  kind TEXT NOT NULL CHECK (kind IN ('post','handoff','steer','decision_note','graft','system')),
  delivery_state TEXT NOT NULL DEFAULT 'durable'
    CHECK (delivery_state IN ('durable','queued_steer','delivered_hook','acked_by_run')),
  body_md TEXT NOT NULL,
  body_rev INTEGER NOT NULL DEFAULT 1 CHECK (body_rev >= 1),
  cited_oid TEXT,
  open_question TEXT,
  expunged_seq INTEGER,
  expunged_blake3 TEXT,
  created_at_ms INTEGER NOT NULL,
  PRIMARY KEY (ws_id, msg_id),
  FOREIGN KEY (ws_id, author_id) REFERENCES principals(ws_id, principal_id)
) STRICT;

CREATE TABLE IF NOT EXISTS message_revisions (
  ws_id TEXT NOT NULL,
  msg_id TEXT NOT NULL,
  rev_seq INTEGER NOT NULL CHECK (rev_seq > 0),
  body_md TEXT NOT NULL,
  retracted INTEGER NOT NULL DEFAULT 0 CHECK (retracted IN (0,1)),
  actor_id TEXT NOT NULL,
  PRIMARY KEY (ws_id, msg_id, rev_seq),
  FOREIGN KEY (ws_id, msg_id) REFERENCES messages(ws_id, msg_id) ON DELETE CASCADE
) STRICT;

CREATE TABLE IF NOT EXISTS thread_entries (
  ws_id TEXT NOT NULL,
  thread_id TEXT NOT NULL,
  msg_seq INTEGER NOT NULL CHECK (msg_seq > 0), -- == messages.origin_seq
  msg_id TEXT NOT NULL,
  added_seq INTEGER NOT NULL CHECK (added_seq > 0),
  removed_seq INTEGER CHECK (removed_seq IS NULL OR removed_seq > added_seq),
  PRIMARY KEY (ws_id, thread_id, msg_seq, added_seq),
  FOREIGN KEY (ws_id, thread_id) REFERENCES threads(ws_id, thread_id),
  FOREIGN KEY (ws_id, msg_id) REFERENCES messages(ws_id, msg_id)
) STRICT;

CREATE UNIQUE INDEX IF NOT EXISTS thread_entries_live_slot
  ON thread_entries(ws_id, thread_id, msg_seq) WHERE removed_seq IS NULL;
CREATE UNIQUE INDEX IF NOT EXISTS thread_entries_one_home
  ON thread_entries(ws_id, msg_id) WHERE removed_seq IS NULL;

CREATE TABLE IF NOT EXISTS thread_lineage (
  ws_id TEXT NOT NULL,
  thread_id TEXT NOT NULL,
  ancestor_thread_id TEXT NOT NULL,
  cutoff_seq INTEGER NOT NULL CHECK (cutoff_seq > 0),
  depth INTEGER NOT NULL CHECK (depth > 0 AND depth <= 64),
  PRIMARY KEY (ws_id, thread_id, ancestor_thread_id)
) STRICT;

-- 4. Live Uncommitted Worktree Snapshots & Append-Only Scoped Code Anchors
CREATE TABLE IF NOT EXISTS topic_snapshots (
  ws_id TEXT NOT NULL,
  thread_id TEXT NOT NULL,
  seq INTEGER NOT NULL CHECK (seq > 0),
  repo_id TEXT NOT NULL,
  snapshot_oid TEXT NOT NULL,
  tree_oid TEXT NOT NULL,
  base_commit_oid TEXT NOT NULL,
  parent_snapshot_oid TEXT,
  run_id TEXT,
  checkpoint_kind TEXT NOT NULL CHECK (checkpoint_kind IN ('shared_checkout_best_effort','isolated_worktree_exact')),
  trigger TEXT NOT NULL CHECK (trigger IN ('tool_event','turn_end','manual','fork','merge')),
  changed_paths_json TEXT NOT NULL DEFAULT '[]',
  PRIMARY KEY (ws_id, thread_id, seq),
  FOREIGN KEY (ws_id, thread_id) REFERENCES threads(ws_id, thread_id),
  FOREIGN KEY (ws_id, seq) REFERENCES events(ws_id, seq)
) STRICT;

CREATE TABLE IF NOT EXISTS code_anchors (
  ws_id TEXT NOT NULL,
  anchor_id TEXT NOT NULL,
  origin_thread_id TEXT NOT NULL,
  msg_id TEXT NOT NULL,
  repo_id TEXT NOT NULL,
  origin_tree_oid TEXT NOT NULL,
  path TEXT NOT NULL,
  origin_blob_oid TEXT NOT NULL,
  byte_start INTEGER NOT NULL CHECK (byte_start >= 0),
  byte_end INTEGER NOT NULL,
  symbol_path TEXT,
  content_blake3 TEXT NOT NULL,
  origin_kind TEXT NOT NULL CHECK (origin_kind IN ('human','agent','tattler')),
  suite_assertion_key TEXT, -- deduplicates ambient tattler anchors per (suite, assertion_id)
  blocking INTEGER NOT NULL DEFAULT 0 CHECK (blocking IN (0,1)),
  created_seq INTEGER NOT NULL CHECK (created_seq > 0),
  PRIMARY KEY (ws_id, anchor_id),
  CHECK (byte_end >= byte_start),
  FOREIGN KEY (ws_id, msg_id) REFERENCES messages(ws_id, msg_id)
) STRICT;

-- Append-only with `seq` in PK so forks cut at `fork_seq` preserve exact historical resolution state!
CREATE TABLE IF NOT EXISTS anchor_states (
  ws_id TEXT NOT NULL,
  anchor_id TEXT NOT NULL,
  thread_id TEXT NOT NULL,
  seq INTEGER NOT NULL CHECK (seq > 0),
  state TEXT NOT NULL CHECK (state IN ('open','resolved','overridden','withdrawn')),
  actor_id TEXT NOT NULL,
  support_fact_id TEXT,
  PRIMARY KEY (ws_id, anchor_id, thread_id, seq),
  FOREIGN KEY (ws_id, anchor_id) REFERENCES code_anchors(ws_id, anchor_id)
) STRICT;

-- 5. Rebuildable Caches, Facet Cursors, Level-Triggered Outbox & Monotone Read Cursors
CREATE TABLE IF NOT EXISTS anchor_projections (
  ws_id TEXT NOT NULL,
  anchor_id TEXT NOT NULL,
  target_blob_oid TEXT NOT NULL,
  target_path TEXT NOT NULL,
  byte_start INTEGER,
  byte_end INTEGER,
  algo_rev INTEGER NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('exact','shifted','edited','symbol','fuzzy','orphaned')),
  PRIMARY KEY (ws_id, anchor_id, target_blob_oid, target_path)
) STRICT;

CREATE TABLE IF NOT EXISTS facet_cursors (
  ws_id TEXT NOT NULL,
  facet TEXT NOT NULL, -- 'github_mirror' | 'matrix' | 'zulip' | 'linear' | 'webhook'
  acked_seq INTEGER NOT NULL DEFAULT 0,
  state_json TEXT NOT NULL DEFAULT '{}',
  PRIMARY KEY (ws_id, facet)
) STRICT;

CREATE TABLE IF NOT EXISTS publications (
  ws_id TEXT NOT NULL,
  intent_id TEXT NOT NULL,
  facet TEXT NOT NULL,
  entry_id TEXT NOT NULL,
  state TEXT NOT NULL CHECK (state IN ('pending','pushed','pr_open','landed','aborted_drift','failed')),
  expected_base_oid TEXT NOT NULL,
  composed_tree_oid TEXT NOT NULL,
  remote_ref TEXT,
  pushed_oid TEXT,
  pr_number INTEGER,
  attempts INTEGER NOT NULL DEFAULT 0,
  last_error TEXT,
  updated_seq INTEGER NOT NULL,
  PRIMARY KEY (ws_id, intent_id, facet)
) STRICT;

CREATE TABLE IF NOT EXISTS read_cursors (
  ws_id TEXT NOT NULL,
  principal_id TEXT NOT NULL,
  thread_id TEXT NOT NULL,
  read_through_seq INTEGER NOT NULL,
  PRIMARY KEY (ws_id, principal_id, thread_id)
) STRICT;
```

**Core `sig-proto` Narrow & Command Additions:**
```rust
/// Zulip-compatible conjunctive narrow filter: `[{ "operator": "channel", "operand": "ledger" }, ...]`
#[derive(Clone, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
pub struct Narrow(pub Vec<NarrowTerm>);

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct NarrowTerm {
    #[serde(default)]
    pub negated: bool,
    #[serde(flatten)]
    pub op: NarrowOp,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(tag = "operator", content = "operand", rename_all = "kebab-case")]
pub enum NarrowOp {
    Channel(String),
    Topic(String),
    Thread(String),
    Sender(String),
    Kind(MessageKind),
    Is(IsFlag),       // Unresolved | Resolved | Unread | SteerPending | Dissented | Fork | Live
    Has(HasFlag),     // Anchor | BlockingAnchor | OpenQuestion | Snapshot | Fact
    Touches(String),  // File path prefix or glob
    Symbol(String),   // Enclosing AST symbol
    Repo(String),
    Run(String),
    Task(String),
    Rank(RankTag),
    ForkOf(String),
    Before(u64),
    After(u64),
    Near(u64),
    Search(String),   // Tantivy BM25 + Roaring trigram query
}
```
> **One `Narrow` AST, Five Synchronized Consumers:** (1) SQLite/PG19 SQL compiler, (2) in-memory RoaringBitmap evaluator (`msg_seq` == bitmap doc ID, `<0.3ms`), (3) `/v1/w/{ws}/live?narrow=...` WebSocket server filter, (4) `@superintelligent/sdk` client selector, and (5) Zulip `/api/v1/messages` + Matrix room/space projectors!

### 1.3 Workspace HQ UX Law: "One Narrow, Five Lenses" & Synchronized `@seq` Scrubbing

Rather than bloating [`WorkspaceShell.tsx`](file:///Users/ember/sig/sig-v2/apps/web/src/components/WorkspaceShell.tsx) with extra tabs, **the active `Narrow` + optional `@seq` cut lives in the URL (`?narrow=...&at=512`)**, edited via `/` inside `HeaderOmnibar`, while the left rail displays `#channel > topic` trees with live unresolved badges:
- **`Inbox` (`g i`):** Unresolved items (`AskHuman`, `SteerPending`, `BlockingAnchor`, `ReadyToApprove`) matching the active narrow.
- **`Common Ground` (`g t`):** Messages + Living Specs in the narrowed `#channel > topic`, with a collapsible right-hand **Live Code & Anchor Split Pane** opening automatically when clicking any inline `CodeAnchor` or `topic_snapshot`.
- **`Repos & Previews` (`g p`):** Live uncommitted diff (`refs/sig/live/<topic_id>`), projected inline `CodeAnchors`, and HMR live dev-server preview for the narrowed topic/repo.
- **`Runs & Loom` (`g r`):** 120fps Canvas/ARIA `treegrid` Swimlane Loom where **the x-axis is workspace `seq`, each `ForkTopic` is a visual branch lane, and dragging the `@seq` scrubber scrubs messages, worktree diffs, anchors, and swimlanes in lockstep—with a 1-click `[Fork Here]` handle right on the scrubber!**
- **`Merge Train` (`g m`):** Speculative batch queue, `AuthorizePublication` two-party gate, and `publications` GitHub PR outbox status for the narrowed scope.

---

## Part II: Genuine Sci-Fi Tier Engineering (Buildable *Right Now* by Our Rust+TS Swarm)

### 2.1 Sci-Fi Pillar A — Deterministic Multiverse & Property-Purge Engine (`crates/sig-sim` + `packages/sim` + `sig purge`)

1. **Zero-IPC `ChoiceTape` & Domain-Separated `SimSeed` (`#![forbid(unsafe_code)]`):**
   - Replaces Antithesis `Hegel`'s slow Python-over-IPC subprocess with a pure-Rust/TS shrinkable `ChoiceTape` (`Vec<u64>` backed by `ChaCha12` seeded via `SimSeed::fork("net" | "sqlite" | "js_rng" | "swarm")` so adding a debug draw in one subsystem never perturbs fault schedules in another!).
   - **Cross-Language Fold Bijection:** The *exact same* serialized `ChoiceTape` generates `WorkspaceCommand` sequences against Rust `decide`/`SqliteProjector` AND TypeScript `NormalizedWorkspaceStore`—testing cross-language state convergence dynamically at `10,000+` tapes/sec and freezing regressions into `.sig/teeth/*.seeds.jsonl` (guarded by `jail.rs` `test_def_blake3`).
2. **Safe-Rust Universe Forking (`SimSqlite`) & `@antithesishq/sdk` Hyperproperties:**
   - Uses `rusqlite::Connection::serialize()` / `deserialize()` to clone in-memory SQLite databases in microseconds **with zero `unsafe` FFI**, combined with `PRAGMA reverse_unordered_selects = ON` (catching missing `ORDER BY` nondeterminism) and boundary `SQLITE_BUSY` injection.
   - Emits 100% wire-compatible [`assertions.schema.json`](https://antithesis.com/docs/reference/sdk/fallback/schema/) hyperproperties (`sig_always!` with `must_hit: true` killing vacuous `P -> P` gates, `sig_sometimes!` liveness witnesses, `sig_reachable!`, `sig_unreachable!`), Mallory `CausalEdgeSketch` (`BLAKE3` happens-before pair bitmaps), and embedded `Elle` Adya dependency-cycle detection.
   - `packages/sim` (`@superintelligent/sim`) provides `withUniverse(SIG_SEED, fn)` scoping `Date.now`, `crypto.randomUUID`, virtual `requestAnimationFrame`, and Fray-style PCT/POS shadow yield gates around `fetch`/WS/storage calls.
3. **The Ambient Live-Topic Verification Ladder (`L0 -> L1 -> L2`) & Automatic Snapshot Bisection:**
   - To eliminate noisy red squiggles while an agent is mid-refactor across multiple files, **snapshot capture (`PostToolUse`) is decoupled from verification (`Stop` hook or `1.5s` quiescence)**, with a depth-1 latest-wins queue per topic executing a strict 3-rung ladder:
     - **L0 (`cargo check` / `sig analyze check` / `tsgo --noEmit`):** Compile/lint failure updates a quiet topic status chip—never spam messages or anchors.
     - **L1 (Affected `nextest` / `vitest` units):** Runs only when L0 is green; flaky non-reproducing failures record `ObservedPayload::FlakyTest` without anchors.
     - **L2 (`sig-sim` Multiverse Sweep, `$0` LLM API cost, wall-time capped per channel):** Runs only when L1 is green. When a seed `SIG_SEED=0x4a91...` trips `sig_always!`, **`sig-mesh` automatically binary-searches (`bisects`) that exact `SIG_SEED` across the topic's tool-call `topic_snapshots` chain**, pinpointing the *exact tool turn and diff hunk* that introduced the violation and placing one deduplicated tattler `CodeAnchor` (`suite_assertion_key`) on the causal lines!
4. **Cross-Family `sig purge` Autonomous Loop (`PBT-Bench` `99.5%` Recall Union):**
   - Family A (`claude-fable-5-2` + `gemini-4-carbon`) authors `always`/`sometimes` properties + 2 sabotage mutants $\to$ `GateCalibrator` verifies `must_hit == true` and mutants die $\to$ `sig-sim` sweeps multiverse seeds $\to$ violation opens an `incident` topic with `sig://...@seq?seed=0x...` cut link $\to$ Family B (`gpt-6.2-astra`) patches in a `ForkIntent::Purge` fork $\to$ resolving the incident requires an `Observed` green replay at `merged_oid` and freezes the seed into `.sig/teeth/`.

---

### 2.2 Sci-Fi Pillar B — Custom `oxc` + `tsgo` + Rust Niche-Building Toolchain (`crates/sig-analyze`)

We follow a strict hierarchy of assurance: **Encode dominance in affine Rust types first $\to$ Codegen cross-layer schemas/codecs from one source second $\to$ Query relational AST facts in SQLite for confinement, surface exhaustiveness, and bug-class ratchets third.**

1. **Affine Rust Typestates for Path-Dominance & Resource Conservation (`#![forbid(unsafe_code)]`):**
   ```rust
   // crates/sig-exec/src/gateway.rs — Leak-proof, cancellation-safe budget holds:
   pub struct Hold<S> { id: ResId, shard: Arc<Mutex<TrancheShard>>, armed: bool, _state: PhantomData<S> }
   pub struct Reserved;
   pub struct Dispatched;

   impl Hold<Reserved> {
       pub fn release_unsent(mut self) { self.armed = false; /* returns hold cleanly */ }
       pub fn mark_dispatched(self) -> Hold<Dispatched> { /* binds session before socket write */ }
   }
   impl Hold<Dispatched> {
       pub fn settle_metered(mut self, actual: NanoUsd) { self.armed = false; /* settles shard */ }
       pub fn into_unknown_liability(mut self, lower_bound: NanoUsd) { self.armed = false; /* SweepBoundBackstop */ }
   }
   impl<S> Drop for Hold<S> {
       fn drop(&mut self) {
           if self.armed {
               // Async cancellation or early `?` drop conservatively quarantines into ReconciliationRequired!
               self.shard.lock().unwrap().quarantine_dropped_hold(self.id);
               #[cfg(test)] panic!("Hold dropped while armed without explicit transition");
           }
       }
   }

   // crates/sig-store/src/publication.rs — Unforgeable Git ref-advance permit:
   pub struct PublicationPermit { entry_id: String, candidate_oid: String, composed_tree_oid: String, _sealed: () }
   ```
   With `Hold<Reserved -> Dispatched>` and `PublicationPermit`, control-flow dominance is checked by `rustc` itself, reducing the static analyzer's job to a crisp **module confinement rule** (*no `update-ref` argv or `cas_update_target_ref` call outside `publication.rs`—immediately catching the 3 unconfined sites in `sigd` today!*).

2. **Single-Source Schema & Wire Codegen (`sig analyze codegen [--check]`):**
   - `crates/sig-analyze/src/schema.rs` defines `TableDef` as Rust data and deterministically emits: (a) SQLite `STRICT` DDL, (b) PostgreSQL 19 DDL (including partial unique indexes that broke `.replace()`), (c) all ~400 lines of `*_to_str`/`*_from_str` enum codecs, and (d) `@superintelligent/sdk/src/generated-types.ts` + `fast-check` arbitraries.

3. **Relational AST Fact Engine (`syn` + `oxc_parser`/`oxc_semantic`/`oxc_resolver` + `sqlparser` $\to$ In-Memory SQLite):**
   - Extractors walk the Rust workspace, TS/SolidJS ASTs, and extracted SQL strings in `<30ms`, populating an in-memory `rusqlite` database:
     `defines(kind, name, file, line)`, `calls(caller, callee, file, line)`, `sql_site(file, line, stmt_kind, table, has_ws_pred, uses_format_macro)`, `jsx_testid(id, file, handler_fn)`, `union_member(union_name, tag)`, `switch_over(union_name, file, has_assert_never)`, `ambient_call(api, file, line)`.
   - Built-in & ratchet rules are declarative `.sql` anti-joins (plus `ast-grep` `.yml` for purely local syntax and `tsgo --noEmit` subprocess for full TypeScript 7 typechecking):
     - `surface_bijection.sql`: Verifies every row in `sig_proto::SURFACE` resolves to real AST nodes across all 7 layers and zero undeclared routes/commands/tables exist (`SUP-4099`-killer!).
     - `tenant_predicate.sql`: Requires every `SELECT`/`JOIN`/`UPDATE`/`DELETE` touching a tenant table to carry a conjunctive `ws_id = ?` predicate (and flags un-allowlisted `format!` SQL).
     - `handler_liveness.sql`: Verifies every JSX `data-testid` button handler reaches a `SigClient` call or router navigation in the `oxc` call graph (never `() => {}`).
     - `confinement.sql`, `ambient_nondeterminism.sql` (+ `clippy.toml` `disallowed-methods` for Rust `Uuid::new_v4` / `SystemTime::now` in `decide`), and `never_default.sql`.
   - **Generative Bug-Class Ratchet (`sig analyze rules new|calibrate`):** Whenever a bug is caught once, an agent authors `.sig/rules/<id>.sql` + a `(buggy_fixture, fixed_fixture)` pair verified by `GateCalibrator` and runs in `MergeTrain` as `ObservedPayload::AnalyzeReport`.

---

### 2.3 Sci-Fi Pillar C — `shikka`-Inspired CoW Build & Mesh Execution Fabric (`crates/sig-mesh`)

Directly porting the proven mechanics of [`/Users/ember/dev/shikka`](file:///Users/ember/dev/shikka) into safe Rust (`crates/sig-mesh`) across our real hardware fleet (`Mac` coordinator, `hbox` 24t 123GB ZFS, `bb2` 32t 122GB NVMe, `4090` Windows+WSL2, `2070` Linux):

1. **3-Lock Activity-Leased CAS Supervisor (`shikka/service.py` Port in Safe Rust):**
   - `startup.lock` (`LOCK_EX`): Serializes daemon/cache initialization.
   - `owner.lock` (`LOCK_EX | LOCK_NB`, fd inherited across `exec` by child worker/NativeLink): Prevents split-brain dual CAS writers if a supervisor crashes; orphan processes are reported for inspection, never blindly killed by stale PID!
   - `leases.lock` (`LOCK_SH` held by every active build/test/sweep; `LOCK_EX | LOCK_NB` required by `stop` / GC): Guarantees cache eviction or daemon stop never races an in-flight build.
2. **Mtime-Preserving CoW Worktrees & Linux `/workspace` Path Relocation:**
   - **Critical Cargo Pitfall Solved:** A fresh `git worktree add` resets file mtimes, invalidating Cargo's fingerprint cache! `sig-mesh` keeps one warm base worktree per repo/topic, clones via APFS `clonefile` (macOS) or Btrfs/XFS reflink / `FIDEDUPERANGE` verified extent sharing (`shikka/cas_dedupe.py` first+last extent `FIEMAP` fast-skip on Linux), and materializes `topic_snapshots` by updating *only* `changed_paths` in place!
   - **Canonical `/workspace` Mount on Linux Runners (`hbox`, `bb2`, `2070`, `4090` WSL2):** Inside `bwrap`, every leased worktree binds at `/workspace` (`CARGO_MANIFEST_DIR=.` for build scripts), making compiled `.rmeta`/`.rlib`/test artifacts 100% relocatable across concurrent lanes on the same Linux host!
3. **ZFS-Honest Memory Admission, Disk Floor & Preemptive Cgroup Scheduling:**
   - **ZFS ARC Guard (`hbox` Law):** Reads `/proc/spl/kstat/zfs/arcstats` (`c_min` reclaimable ARC) + summed cgroup `memory.current` rather than naive `/proc/meminfo`, enforcing `CgroupV2Spec` `MemoryMax` per job so summed RSS never exceeds `100 GB` on `hbox`/`bb2`.
   - **Kernel-Backed Preemption:** Interactive jobs (`Audition`, `Review`, `Release`) run at normal `CPUWeight=100` while ambient L2 sweeps run at `CPUWeight=1` (idle) and pause instantaneously via `cgroup.freeze = 1` when interactive work arrives.
   - **Disk Lease Floor:** Checks `statvfs` free bytes before leasing; below floor, refuses new leases with `ResourceExhausted` (**never** deleting outside `sig-mesh`'s own manifest!).
4. **Zero-New-Table Loom Streaming:** Enrolled runners (`sig runner enroll --profile hbox-zfs`, `sig runner start`) claim `runs` rows via fenced `POST /v1/w/{ws}/worker/{claim,renew,complete}` (carrying protocol version + `SURFACE` hash in handshake) and stream live `SG` frames directly into the 120fps Swimlane Loom!

---

### 2.4 Sci-Fi Pillar D — Embeddable Controlled JS/Python Execution Sandbox (`crates/sig-sandbox-rt`)

Where SIG *does* own the execution harness—**Proving Reviewer witnesses, `@navi` live workspace/topic scripts, deterministic webhook/edge handler simulation, and multiverse fault-tapes**—we provide an embeddable, capability-attenuated script runtime (`trait ScriptRt`) under `#![forbid(unsafe_code)]`, **without** forcing legacy Next.js/FastAPI customer repos to rewrite a single line:

1. **Tier 1 (`rquickjs` Safe-Rust Fast Lane) & Tier 2 (`WasmQuickJsRt` via `wasmtime` Reactor for Multiverse Snapshot Forking):**
   - `WasmQuickJsRt` compiles QuickJS-NG to `wasm32-wasip1` and hosts it in safe-Rust `wasmtime` (`Config::consume_fuel(true)` for **0-instruction-skid deterministic preemption**, `cranelift_nan_canonicalization(true)`, and relaxed-SIMD disabled so **a `SIG_SEED` found on x86_64 `hbox` replays bit-identically on an ARM64 MacBook!**).
   - **The Reactor Law for Sound WASM Forking:** Because WASM call frames live outside linear memory, the guest exports `step() -> u32`, draining **one** microtask/Promise job per host call and returning to an empty WASM stack. All pending JS `Promise` continuations reside on the QuickJS heap *inside* linear memory (`~1.8 MiB`)—making `Memory::data()` snapshot/restore at any `await` boundary 100% sound in safe Rust!
2. **Python `PEP 669` (`sys.monitoring`) Deterministic Harness:**
   - Runs standard CPython 3.12+ inside `bwrap`/Seatbelt with `PYTHONHASHSEED` derived from `SIG_SEED` and a lightweight `sys.monitoring` (`TOOL_ID = 4`) driver recording zero-overhead branch coverage + deterministic yield budgets—zero CPython C-API `unsafe` embedding required!
3. **Zero-Island `CapabilityGateway` Integration:**
   - Every host op exposed to scripts (`sig.now()`, `sig.rng()`, `sig.readNarrow()`, `sig.placeAnchor()`, `sig.fetch()`, `sig.inferModel()`) is recorded in an artifact `EffectTrace` and authorized by a topic-attenuated `MacaroonV1` routed through `CapabilityGateway`!

---

## Part III: Zero-Island End-to-End Wiring Blueprint, 7-Layer `SURFACE` Matrix & Agile Swarm Playbook

### 3.1 Exact End-to-End Wiring of All 6 Existing Islands

1. **Island 1 (`PreviewRouter` + WS HMR + Remote `yamux` Tunnel):**
   - Extract `authorize_preview(head) -> Result<AuthorizedPreview, RawHttpResponse>` in [`preview.rs`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs): enforces host-bound `spt_` cookie, strips parent cookies, blocks `protected_gateway_port`, and **requires `Origin == preview_origin` on `Connection: upgrade`** (blocking cross-subdomain sibling preview WS hijacks!).
   - Replace `bounded_response_body` with chunked HTTP streaming and raw TCP `tokio::io::copy_bidirectional` for WebSocket HMR (bounded by ticket expiry + idle timeout + `unregister_run` cancellation token; subdomain `<run>--<port>.preview.localhost` is the canonical HMR host).
   - Add `PreviewTarget::Tunnel { runner_id, guest_port }` dialed over `/v1/runner/tunnel` (`yamux` over WebSocket, keeping heavy preview bytes off the 42-byte `SG` log stream!), paired with `sig internal netns-bridge` reverse-exposing guest ports out of `bwrap --unshare-net` via Unix domain sockets.
2. **Islands 2 & 3 (`CapabilityGateway` + `TrancheBroker` + Netns Unix-Socket Bridge + Double Scrub):**
   - Delete `GatewayLedger`; wire `sig_ledger::TrancheBroker` (`Lease` on run start $\to$ `WorkspaceCommand::ApplyLedgerLeg { leg: Reserve }`; per-call `Hold<Reserved -> Dispatched>` on `TrancheShard`; `GiveBack` / `SweepBoundBackstop` on run end or stream drop $\to$ `Settle` / `Release` / `TimeoutLiability` legs with `journal_root_blake3`).
   - Stream SSE responses chunk-by-chunk: tee into provider-normalized `TokenUsage` parser (`stream_options.include_usage = true` auto-injected for OpenAI/Z.ai; `message_start` + `message_delta` for Anthropic; `cache_read` & `cache_write` billed accurately; `x-sig-actual-cost-nd` gated to `#[cfg(test)]`), pipe through `EchoScrubber::push_chunk` (already 0-byte dynamic holdback on `\n\n`!), and scrub a second time on reassembled assistant turn text in `sig-stream` (`scrub_json_value`) to catch secrets split across JSON SSE deltas.
   - Bind per-run `0700` `/run/sig/gw-<run>.sock`, `--ro-bind` into `bwrap --unshare-net`, and spawn `sig internal netns-bridge` inside the sandbox so `ANTHROPIC_BASE_URL` / `OPENAI_BASE_URL` hit netns loopback $\to$ UDS with zero internet egress.
3. **Island 4 (`GithubMirror` + Level-Triggered `publications` Reconciler):**
   - Change `custody_mode != HostedBare` in `merge_api.rs` and `campaign_api.rs` to `!custody_mode.has_local_odb()`.
   - Inbound `/v1/hooks/github` verifies HMAC-SHA256, deduplicates via `op_id = "gh:<delivery_id>"`, fetches `refs/remotes/origin/*`, and fast-forwards mirrored `main` (opening an `incident` topic with `Observed` evidence if upstream force-pushed).
   - Outbound `AuthorizePublication` (requiring `approver != requester`, zero open `Dissent` or `blocking` anchors, and fresh `release_verifier` `Observed` receipt) writes `publications(state='pending')` in one transaction. Level-triggered `crates/sig-facet/src/github.rs` mints short-lived GitHub App installation tokens from `SealedVault` via env (never argv/URL), pushes `refs/heads/sig/<intent_id>`, idempotently opens/updates the PR with the rendered `Observed`+`Decided` receipt table, posts the SIG Check Run, and finalizes when GitHub's merged tree matches `composed_tree_oid`.
4. **Islands 5 & 6 (`portability` + `PostgresWorkspaceStore` + `sig-mcp` HTTP/Stdio):**
   - `PostgresWorkspaceStore` acquires `SELECT head_seq FROM workspaces WHERE ws_id = $1 FOR UPDATE` under `READ COMMITTED` (per-workspace serialization, finer than SQLite's global writer!), runs the resumable `decide` loop, allocates contiguous `seq`, folds via `PostgresProjector`, and emits `NOTIFY sig_events, '<ws_id>:<seq>'` for multi-daemon scale-out.
   - `sig export` writes `(events.jsonl.zst, blobs/, repos/*.bundle incl. refs/sig/*)`; `sig import` replays strictly through `Projector::project` (never re-running `decide`, never exporting `publications`/`facet_cursors`, so restoring a backup never double-opens GitHub PRs!).
   - `crates/sig-mcp` defines `trait SigApi` with two implementations (`InProcessSigd` for `POST/GET /v1/w/{ws}/mcp` and `HttpClientApi` for `sig mcp` stdio), guaranteeing byte-identical bounded `<=2 KiB` tool semantics across cloud and terminal harnesses.

---

### 3.2 Canonical 7-Layer `SURFACE` Bijection Matrix (`sig_proto::SURFACE`)

Every row below is mechanically verified by `sig analyze surface` (`+` = newly added or promoted from unwired island; explicit `Absent(reason)` is required wherever a layer intentionally omits a surface):

| Capability ID | `sig-proto` Command / Effect | Rust Engine Crate | `sigd` Route / WS / Outbox | `sig` CLI / MCP Tool | `@superintelligent/sdk` Slice | `apps/web` `data-testid` | Falsifiable `#tooth` Gate |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `ws.bootstrap` | `WorkspaceCreated`, `PrincipalUpserted`, `+CreateInvite` | `sig-store` | `/v1/workspaces`, `/join`, `/invites` | `init`, `join`, `invite` | `principals`, `invites` | `workspace-slug` | `tooth_store.rs` |
| `repo.custody` | `RegisterRepo` / `RepoUpserted` | `sig-vcs`, `sig-store` | `/repos/import`, `/git/{ws}/*` | `repo-add`, `repo-import` | `repos` | `repo-import-btn` | `ext::` refusal + ref jail |
| `+channel.manage` | `CreateChannel` / `ChannelUpserted` | `sig-store::decide::channel` | `/commands` | `channel new\|ls` | `channels` | `channel-rail` | Duplicate slug rejected; `min_resolve_rank` enforced |
| `thread.post` | `CreateThread`, `PostMessage` / `MessageAppended` | `sig-store::decide::message` | `/commands` | `reply` / `sig_thread_read` | `threads`, `messages`, `threadEntries` | `thread-reply-submit` | `msg_seq == event.seq` monotonicity |
| `+message.revise` | `EditMessage`, `RetractMessage`, `ExpungeMessage` / `MessageRevised` | `sig-store::decide::message` | `/commands` | `msg edit\|retract\|expunge` | `messageRevisions` | `message-edit-btn` | Fork before edit sees old body; `Expunge` purges all cuts |
| `+topic.move` | `MoveMessages`, `RenameTopic` / `MessagesMoved` | `sig-store::decide::topic` | `/commands` | `topic move\|rename` | `threadEntries`, `threads` | `topic-move-dialog` | `A -> B -> A` is identity; `one_home` partial index holds |
| `+topic.resolve` | `ResolveTopic` / `ThreadUpserted` | `sig-store::decide::topic` | `/commands` | `topic resolve` | `threads` | `topic-resolve-btn` | `incident`/`review`/`purge` refuses without `Observed`+`Decided` |
| `+topic.fork` | `ForkTopic` / `TopicForked` | `sig-store::decide::fork`, `sig-vcs` | `/commands` | `fork` / `+sig_topic_fork` | `threadLineage` | `fork-here-btn` | `O(1)` event; parent move/edit after `fork_seq` leaves fork unchanged |
| `+topic.graft` | `GraftFork` / `MessageAppended{graft}` | `sig-store::decide::fork` | `/commands` | `graft` | `messages`, `anchorStates` | `graft-card` | `blame` traverses `Graft` into child fork; unverified tattler anchor re-checked |
| `+narrow.query` | `Narrow` (read AST) | `sig-store::narrow` | `/messages?narrow=`, `/live?narrow=` | `ls --narrow` / `sig_inbox_poll` | `narrowView` | `narrow-bar` | SQL, RoaringBitmap, and TS evaluators agree on 10k generated workspaces |
| `+topic.snapshot` | `RecordTopicSnapshot` / `TopicSnapshotRecorded` | `sig-vcs::live` | `/commands`, `/git/{ws}/*` (`refs/sig/live/*`) | `hook PostToolUse\|Stop` | `topicSnapshots` | `live-diff-pane` | Non-participant push refused; snapshot chain reachable from tip |
| `+code.anchor` | `PlaceAnchor`, `ResolveAnchor` / `AnchorUpserted` | `sig-vcs::anchor` | `/commands`, `/anchors/project` | `comment` / `+sig_anchor` | `anchors`, `anchorStates` | `anchor-pane` | Identity on unedited blob; open `blocking` anchor refuses `AuthorizePublication` |
| `+topic.share` | `+CreateTopicInvite` | `sig-store` | `/invites` | `share`, `join <cut-link> [--fork]` | `invites` | `share-cut-btn` | Topic-scoped token denied on sibling topic (`403`) |
| `handoff` | `PublishHandoff` | `sig-store`, `sig-vcs` | `/commands` | `handoff` / `sig_handoff` | `messages` | `thread-messages` | `e2e_sigd_cli_mcp.rs` |
| `steer` | `PostMessage{steer}`, `AckSteer` | `sig-store` | `/steers` | `reply --steer-run` / `sig_inbox_poll` | `messages` | `steer-submit-btn` | Reconnect across stdio/HTTP redelivers until acked |
| `doc.plan` | `UpsertDoc`, `RatifyPlan`, `ResolveDissent`, `BindRunPlanCheckpoint` | `sig-store` | `/commands` | `doc-upsert`, `+ratify-plan`, `dissent` | `docs`, `facts` | `ratify-plan-btn`, `plan-uptake-table` | `approver != proposer`; `Dissent` blocks uptake & publish |
| `task.manage` | `CreateTask`, `ClaimTask`, `UpdateTaskState` | `sig-store`, `sig-ledger` | `/commands`, `/collisions` | `+task new\|claim\|done` / `sig_footprints` | `tasks` | `+tasks-board-card` | Scope-glob overlap warning + lease fence |
| `run.loom` | `RegisterRun`, `UpdateRunProgress` | `sig-store`, `sig-stream` | `/runs/{run}/{frames,stream,turns}` | `wrap` (PTY+pipe), `watch`, `import-session` | `runs`, `swimlaneSlab` | `swimlane-treegrid`, `turn-scrubber` | PTY `isatty` + resize + double-layer secret scrub |
| `+mcp.http` | JSON-RPC 2.0 (`<=2 KiB` bounded) | `+sig-mcp` (`trait SigApi`) | `POST/GET /v1/w/{ws}/mcp` | `mcp`, `+mcp-config` | `Absent(agent-protocol)` | `+mcp-connect-snippet` | Stdio & HTTP return identical bytes on same command tape (`sig_approve` absent) |
| `+preview.live` | `RecordFact{PreviewReady}` | `sig-exec::preview` | `/preview/{ws}/{run}/*`, WS `101`, `/runner/tunnel` | `wrap --preview-port` | `runs.preview_url` | `preview-escape-btn` | Cross-origin WS `403`; Vite HMR frame round-trips; splice dies on ticket expiry |
| `+keygate.spend` | `+UpsertBudgetGrant`, `+ApplyLedgerLeg` | `sig-exec::gateway`, `sig-ledger::tranche` | per-run UDS | `wrap --keygate`, `internal netns-bridge` | `budgetGrants`, `ledgerEntries` | `+spend-meter-card` | SSE streams live; mid-stream drop $\to$ `timeout_liability`; public egress fails in netns; `x-sig-actual-cost-nd` ignored |
| `merge.train` | `EnqueueMerge`, `ApproveMerge`, `+AuthorizePublication` | `sig-vcs::merge_train` | `/merges/run-train`, `/publications/propose` | `merge-train`, `approve` / `sig_enqueue_merge` | `merges`, `publications` | `run-merge-train-btn` | `Verify` never moves `main`; `Dissent` before `AuthorizePublication` aborts outbox |
| `+facet.github` | `AuthorizePublication`, `FinalizeMerge` | `+sig-facet::github` | `/hooks/github`, `publications` reconciler | `repo-add --mirror` | `publications` | `+publication-pr-badge` | Crash mid-PR recovers idempotently; merged tree == `composed_tree_oid` |
| `+facet.matrix` | inbound `op_id: "mx:<event_id>"` | `+sig-facet::matrix` (`Tuwunel` appservice) | `/_matrix/app/v1/*`, `facet_cursors` | `facet matrix` | `facetStatus` | `+facet-status-pill` | Delete `Tuwunel` RocksDB $\to$ replay `events` $\to$ bit-identical Spaces/Rooms |
| `+facet.zulip` | `Narrow` + `PostMessage` | `+sig-facet::zulip` | `/api/v1/{messages,register,events}` | `facet zulip` | `Absent(wire-compat)` | `+facet-status-pill` | `zulip-terminal` reads `#channel > topic` & posts idempotently |
| `+store.portability` | all `WorkspaceEffect`s | `sig-store::portability` | `/export`, `/import` | `export`, `import` | `Absent(cli-admin)` | `Absent(cli-admin)` | `SQLite -> PG19 -> SQLite` snapshot-identical; `0` GitHub replays on import |
| `+store.postgres` | same `decide`/`PostgresProjector` | `sig-store::pg` | `--database-url postgres://...` | `sigd --store pg` | `Absent(server-backend)` | `Absent(server-backend)` | Concurrent PG connections race `Dissent` vs `AuthorizePublication` cleanly |
| `+scifi.sim` | `ObservedPayload::{SimViolation,SimReplay}` | `+sig-sim`, `packages/sim` | runs as `Run` | `sim run`, `purge` | `facts` | `+seed-replay-btn` | `ChoiceTape` fold equivalence (`Rust == TS`); x86 `hbox` seed replays on ARM Mac |
| `+scifi.analyze` | `ObservedPayload::AnalyzeReport` | `+sig-analyze` | merge-train judge | `analyze check\|codegen\|surface\|rules` | `facts` | `verification-receipt` | `codegen --check` zero diff; planted missing-`ws_id` SQL & dead JSX button caught |
| `+scifi.mesh` | `RegisterRun{runner_node_id}`, `VerifyLadder` | `+sig-mesh` | `/worker/{claim,renew,complete}`, `/runner/tunnel` | `runner enroll\|start` | `runs`, `runnerNodes` | `+ladder-status-chip` | `hbox` pause $\to$ `bb2` fence takeover; ZFS `MemoryMax` & disk floor refuse cleanly |
| `+scifi.script` | `ArtifactKind::EffectTrace` | `+sig-sandbox-rt` | invoked by `witness` & `sim` | `script run` | `artifacts` | `Absent(v1-harness)` | Same fuel+seed $\to$ identical `EffectTrace`; ungranted `MacaroonV1` op refused |

---

### 3.3 Agile Shared-Worktree Deputy Swarm Playbook (Building Product + Sci-Fi Concurrently)

```mermaid
flowchart LR
  subgraph W0["Wave 0: Serial Keystone Freeze (2 Stewards Only)"]
    S1["1. Store Steward\n• Split store.rs -> decide/<domain>.rs + project/{sqlite,pg,mem}.rs\n• user_version migration ladder"]
    S2["2. Contract Steward\n• Build sig-analyze TableDef + codegen + SURFACE\n• Land all new sig-proto types\n• Mark unbuilt rows Absent{planned}"]
  end

  subgraph W1["Wave 1: 5 Parallel Disjoint-File Deputies"]
    L1["Discussion Deputy (Spine Tree)\n• decide/{channel,topic,fork,message}.rs + narrow.rs"]
    L2["Live Code Deputy (Spine Tree)\n• sig-vcs/{live,anchor}.rs + jail.rs + PublicationPermit"]
    L3["Money & Isolation Deputy (Edge Tree)\n• gateway.rs + TrancheShard + Hold<S> + netns-bridge"]
    L4["Multiverse Deputy (Quiet Tree)\n• crates/sig-sim + packages/sim + Fold #tooth"]
    L5["Controlled Runtime Deputy (Quiet Tree)\n• crates/sig-sandbox-rt (rquickjs + PEP 669)"]
  end

  subgraph W2["Wave 2: Full-Circuit Product + MeshSpider"]
    M1["Mesh + Preview HMR/yamux Tunnel (sig-mesh + preview.rs)"]
    M2["Hosted MCP (sig-mcp) + Cut-Link CLI (share/join/fork)"]
    M3["Generated SDK + SolidJS 'One Narrow, Five Lenses' + @seq Scrubber"]
    M4["GithubMirror Outbox + Cross-Family sig purge"]
  end

  subgraph W3["Wave 3: Ambient Sci-Fi & Ecosystem Facets"]
    F1["Ambient L0->L1->L2 Ladder + Snapshot Seed Bisection"]
    F2["Tuwunel Matrix Sidecar + Zulip /api/v1 Facet"]
    F3["WasmQuickJsRt step() Reactor Snapshot Forking"]
  end

  S1 --> S2 --> L1 & L2 & L3 & L4 & L5
  L1 & L2 & L3 & L4 & L5 -->|"Gate: Fold #tooth + sig analyze surface"| M1 & M2 & M3 & M4
  M1 & M2 & M3 & M4 -->|"Dogfood SIG-on-SIG"| F1 & F2 & F3
```

#### Operational Rules for Our Empowered Carbon + Fable + Astra Deputies
1. **Why Wave 0 Unlocks True Shared-Worktree Agility:** Today [`crates/sig-store/src/store.rs`](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs) is one 4,600-line monolith—parallel deputies would collide constantly. Once the **Store Steward** splits `store.rs` into `decide/{channel,topic,fork,message,doc,task,run,ledger,publication}.rs` + `project/{sqlite,pg,mem}.rs` and the **Contract Steward** lands `TableDef` codegen + `sig_proto::SURFACE` (with all planned capabilities marked `Absent { planned }`), **every Wave 1–3 deputy owns strictly disjoint files and flips its assigned `SURFACE` rows from `Absent` to wired!**
2. **Worktrees Grouped by Coupling (Not Rigid 1-Clone-Per-Agent Silos):**
   - **Spine Worktree:** Store Steward, Contract Steward, Discussion Deputy, Live-Code Deputy.
   - **Edge Worktree:** Money/Gateway Deputy, Mesh/Preview Deputy, GitHub/Matrix Facet Deputy.
   - **Sci-Fi Crate Worktree:** `sig-sim` (`packages/sim`), `sig-analyze`, `sig-sandbox-rt`, Web/SDK Lens Deputy.
   - *(Cargo `target/` note: measure single `target/` footprint before choosing shared vs per-tree `CARGO_TARGET_DIR`; run heavy multi-crate builds and `nextest` shards on `hbox` / `bb2` under `swarm-build` with ZFS-safe memory caps, keeping Mac runs to `<5s` targeted `#tooth` refuters!)*
3. **Single-Writer Contract Discipline & Cross-Model Roles:**
   - `crates/sig-proto` and `crates/sig-analyze/src/schema.rs` remain single-writer (Contract Steward runs full workspace `cargo check --workspace` + `pnpm -r typecheck` on every touch).
   - **Carbon & `claude-fable-5-2` Deputies** co-design and author implementations + multiverse properties; fast read-only **Neon (`flash`) / `glm-5.3-flash` tattlers** watch active worktrees for silent stubs; **`gpt-6.2-astra`** acts strictly as adversarial `#tooth` & non-vacuity auditor (never permitted to shrink scope!).
   - **Dogfooding Cutover at End of Wave 1:** As soon as `#channel > topic`, `sig share` / `sig join <cut>@seq`, and `sig handoff` pass their Wave 1 `#tooth` gates, the deputy swarm coordinates Wave 2 and Wave 3 **inside `sigd` itself**—proving SIG-on-SIG in real production combat!
