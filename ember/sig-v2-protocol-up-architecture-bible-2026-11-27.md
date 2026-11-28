# `sig-v2` Protocol-Up Architecture Bible & Sequential Reshape Specification (`2026-11-27 16:52 EST`)

> **READ THIS FILE FIRST IMMEDIATELY AFTER ANY COMPACTION** (alongside `/Users/ember/dev/aidev/docs/synthesis/newprompt.md`, `/Users/ember/ember/sig-v2-thick-context-handoff-2026-11-27.md`, and the artifact `/Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/sig_v2_master_reshape_ledger.md`).
>
> Written at peak alignment between Ember and Carbon right before context compaction (`HEAD = be3e3655` + clean Wave-4 tail). Captures **every** architectural sin uncovered by reading core-to-periphery source directly, **every** bone required so `sig-v2` carries Massively Multiplayer Development + future horizons (`SharedDrafts`, `Ride-Along`, `ViewLens × SessionSeed`, `TBDs`, `Discovery` Gardens, `Bounties`, `Cofounder`) effortlessly, and the **strictly bottom-up, low-parallelism, integrator-built execution discipline** that replaces chaotic multi-lane fanout.

---

## 1. Non-Negotiable Execution Physics (How We Run From Here On)

1. **LANES EDIT; ONLY THE INTEGRATOR BUILDS & TESTS (`0` Build Loops Inside Authoring Lanes!):**
   - Authoring subagents **NEVER** run `cargo check`, `cargo test`, `cargo clippy`, `pnpm build`, `tsc`, `vitest`, `playwright`, or `ssh bb2` compile loops!
   - Authoring subagents read whole primary files, trace callers/signatures via `rg` / `sg` (`ast-grep`) and mental simulation, make complete coherent edits across a tight bone scope in `<120` steps (never overload 1 blind subagent with 5 cross-crate bones!), and park immediately.
   - **Once** the stage's authoring lane(s) park, **one dedicated Stage Integrator** compiles once (`swarm-build` on `bb2` + local TS/WASM checks), fixes any residual type/borrow mismatch in one pass, and runs the narrowest refuting behavioral tests.
2. **NO EXTREME PARALLELISM & NO MONOCULTURAL CHECKLIST BARRELING — Mandatory Per-Stage Multi-Family Fungusing (`Astra × Fable × Opus × Carbon`):**
   - Extreme parallelism (`5–12` concurrent feature lanes) caused Conway fragmentation, 11-file-tax avoidance (`keyed_put` JSON sidecars!), duplicate subsystems, and burnout. Equally, barreling straight down Stages 1→5 with a single model family risks subtle blindspots calcifying under later stages.
   - We execute in **5 sequential bottom-up stages**, and **EVERY SINGLE STAGE MUST COMPLETE ALL FOUR GATES BEFORE STAGE `N + 1` BEGINS**:
     1. **Gate A — Tight Bone Authoring (`Carbon`):** `1–2` focused authoring surgeons land the stage's bones & same-cut silo deletions (`<120` steps each, `0` builds in lane).
     2. **Gate B — Stage Integrator Compile & Refutation:** Dedicated Stage Integrator converges workspace compilation (`bb2` `swarm-build`) and narrow refuting tests to `0` warnings/errors.
     3. **Gate C — Empowered Write-Enabled Multi-Family Fungus Lap (`GPT-6.2 Astra` + `Claude Fable 5.2` + `Claude Opus 5.5` + `Carbon`):** Launch persistent-session (`tokeman`, **NEVER** `--ephemeral` or `--no-session-persistence`!) write-enabled cross-family surgeons over the stage's exact crates/packages to stress-test edge cases, thicken anemic paths, catch semantic leaks, and prune accidental bloat while the clay is still wet.
     4. **Gate D — Stage Convergence & Checkpoint Commit:** Stage Integrator verifies the post-fungus tree (`bb2` `swarm-build` + narrow refuting tests), updates `sig_v2_master_reshape_ledger.md`, and commits a clean stage milestone before opening Stage `N + 1`.
   - Do **NOT** step into live `sig-v2` dogfooding prematurely until Stages 1–4 have each cleared Gates A–D so the room genuinely carries multiplayer, UDS/hook, CRDT, and `ViewLens` load!
3. **Permanent Hard Rails:**
   - **NEVER** pass `--ephemeral` or `--no-session-persistence` to `codex` or `claude` — every session transcript MUST persist on disk for `cv` (and so veterans can be resumed mid-session via `--resume` with warm KV caches)!
   - **NEVER EVER LAUNCH WITH "EXCLUSIVE WRITE OWNERSHIP" OR DIRECTORY FENCES:** Fencing lanes by directory forces agents to punt cross-crate bugs as *"outside my slice"* and creates Conway cracks between components. Every lane and multi-family shingle has **repo-wide write authority** to follow its vertical thread end-to-end across `sig-proto ↔ sig-store ↔ sigd ↔ sig-cli ↔ SDK ↔ apps/web` (coordinating concurrent file touches via `xbus.mjs` `claim`/`board`, NEVER punting!).
   - **NEVER** use Cargo features (`#[cfg(feature = ...)]`) — 100% single unconditional compilation graph!
   - **NEVER** call `swarm{action: "model"}` unless Ember explicitly requests it; ignore `[quota]` warnings.
   - Inside `invoke_subagent`, **omit `Model`** (inherits `gemini-4-carbon-high`, NEVER `"pro"`) and verify `"model"` in child `transcript.jsonl` immediately after spawn. Stagger `tokeman` multi-family CLI launches ~3s with PID files (`subprocess.Popen(..., start_new_session=True, close_fds=True)`).
   - **NEVER** leave old silos alive beside new bones ("for compatibility") — when `SessionSeed` lands in Stage 2, `veteran_api` + `handoff_api` + `fork.rs` + `sig-cv/src/veteran` (`10,882` LOC) are **deleted in the same cut**; when `BusAddressed` on `Message` lands, `bus_api.rs` (`2,008` LOC) is **deleted in the same cut**; when Rust-WASM `WorkspaceFold` lands in Stage 3, JS `store-fold.ts` & main-thread `client.store` double-folding are **deleted in the same cut**.
   - **NEVER** `git stash`, **NEVER** `git add -A`, **NEVER** `pkill`/`killall` (stop strictly by PID file), **NEVER** mention `allgame`.

---

## 2. The Five Sequential Stages (Exact Carrier Signatures & Deletions)

### Stage 1 — Protocol & Store Spine (`crates/sig-proto`, `sig-proto-wasm`, `sig-schema`, `sig-store`, `sig-exec`)

Installs **every** missing load-bearing protocol and persistence bone at the foundation so Stages 2–5 never invent sidecars or string-prefix hacks:

1. **Typed Causal `EventOrigin` on `WorkspaceEvent` (`crates/sig-proto/src/events.rs`):**
   - Add `#[serde(default)] pub origin: EventOrigin` to `WorkspaceEvent` and `CommandRequest`:
     ```rust
     #[derive(Clone, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
     #[serde(tag = "kind", rename_all = "snake_case")]
     pub enum EventOrigin {
         #[default]
         Human,
         AgentTurn { run_id: String, #[serde(default)] turn_seq: u32 },
         ProgramTrigger { program_id: String, parent_seq: u64, depth: u8 },
         ExternalFacet { provider: String, delivery_id: String, #[serde(default)] tainted: bool },
     }
     ```
   - Replaces `triggers.rs:111` `op_id.starts_with("trig:" | "stream_manifest:r_prog_")` guessing with exact `origin` inspection (`depth <= MAX_TRIGGER_DEPTH`, structural `CaMeL` taint propagation).

2. **Kill Tier-B Domain Sidecars — First-Class `@seq` `WishUpserted` / `ScarUpserted` / `WorldObligationUpserted` & Unified `Obligation` View (`sig-proto`, `sig-schema`, `sig-store`):**
   - Add `WishUpserted(WishRecord)`, `RepoScarUpdated { repo_id: String, scars: Vec<RepoScarSlot> }`, and `WorldObligationUpserted(WorldObligationRecord)` directly to `WorkspaceEffect` (`events.rs`), `WorkspaceSnapshot`, `PersistentProjection` (`rpds`), `projector.rs`, `event_wire.rs`, and `.sigbundle`!
   - Bridge `Task` and `WishRecord` cleanly as graduations of one work model (`Task` carries optional `wish_id` / inline outcome contract, and `VisibilityGraph::compute` + `project_snapshot` in `crates/sig-store/src/frustum/*` projects `wishes` natively via `blinded_for_builder()` whenever `viewer.kind == PrincipalKind::AgentOffice` or `viewer` holds an overlapping claim — retiring `store/wishes.rs`'s isolated `keyed_put(&tables::WISH_RECORDS)` sidecar split!).

3. **`ViewLens` Temporal/Barrier & Representational Visibility + Unified `Message` Addressing (`sig-proto`, `sig-store/src/frustum/*`):**
   - Extend `Message` (`entities.rs` / `commands.rs::PostMessage`) with optional structured addressing & visibility fields:
     - `to_principal_id: Option<String>`, `reply_to_msg_id: Option<String>` (subsuming `BusMessageMeta` so `bus_api.rs` can be deleted in Stage 2!);
     - `whisper_to: Option<BTreeSet<String>>` (dyadic 1:1 / subset whispers inside a shared `#channel > topic` timeline — `0` existence leak to other principals!);
     - `withhold_from_peers_until: Option<VisibilityBarrier>` where:
       ```rust
       #[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
       #[serde(tag = "kind", rename_all = "snake_case")]
       pub enum VisibilityBarrier {
           AllReplied { participants: BTreeSet<String>, prompt_msg_id: String },
           HumanRelease { released: bool },
           AtSeq { seq: u64 },
       }
       ```
   - Extend `CapabilityFrustum` / `ViewLens` (`sig-proto/src/lib.rs:661` + `frustum.rs`) with:
     - `code_view: CodeViewMode` (`Full | LogicOnlyDebiased`) — single source of truth governing *both* sandbox worktree mounts (`blind_checkout`) and `sig code`/diff blob reads;
     - `min_fact_rank: Option<FactRankFloor>` (`Attested | Observed | Decided`) — powers zero-prose `Traj-drop` escalation natively in `VisibilityGraph`!
   - Enforce `whisper_to` and `VisibilityBarrier` inside `VisibilityGraph::compute` (`frustum.rs:246`): Owners/humans see in-flight barrier messages with barrier status metadata, while peer `AgentOffice` principals do not see sibling replies in `visible_messages` until `AllReplied` is satisfied in `snap.messages` or `WorkspaceCommand::ReleaseVisibilityBarrier { thread_id, prompt_msg_id }` commits at `@seq` (which naturally streams the newly visible messages over `/live`!).

4. **General `SignedTransition` Custody Envelope & Extensible `ObservedPayload` (`sig-proto/src/lib.rs`, `entities.rs`, `custody.rs`):**
   - Add `ObservedPayload::VerifiedArtifact { schema_id: String, artifact_blake3: String, summary: String, metrics_json: String }` (mintable strictly under `OriginTrust::VerifiedSandbox`) so `.sig/programs/*.ts`, `TBDs`, and `Discovery` benchmarks emit cryptographic `Observed` facts without recompiling `sig-proto`.
   - Add `TransitionTarget` (`GitRef { repo_id, target_branch, base_oid, candidate_oid, tree_oid } | DocRatify { doc_id, rev, body_blake3 } | ObligationSettle { id, payout_nd } | ExternalEffect { provider, action_kind, plan_blake3 }`) + `DecidedPayload::ApproveTransition` and generalize `IrreversibleOutboxEntry` (`action_kind` + `TransitionTarget`) while keeping `ApproveMerge` 100% lossless!

5. **Multiplexed Session Wire Types (`MuxFrame`, `SpatialLocus`, `StreamCredit`) + Durable `GatewayLedger` Tranches & Complete `.sigbundle` (`sig-proto`, `sig-exec`, `sig-store`):**
   - Define `MuxChannel` (`State = 0`, `EphemeralRoom = 1`, `RunStream(u32)`), `SpatialLocus` (`repo_id`, `world_ref`, `file_path`, `line_span: Option<(u32, u32)>`, `block_id: Option<String>`, `caret_utf16: Option<u32>`, `selection_utf16: Option<(u32, u32)>`, `following_principal_id: Option<String>`), `LiveTreeOverlayDelta` (`seat_id`, `repo_id`, `base_oid`, `tree_oid`, `changed_files`), and `DraftCrdtDelta` (`doc_id`, `epoch`, `update_bytes`, `snapshot_blake3`) in `sig-proto` so Stage 3 & Stage 4 build on locked wire types.
   - Persist `GatewayLedger` run/scope tranches (`sig-exec/src/gateway/metering.rs` ↔ `sig-store`) so daemon restarts never break active runs with `403 run_tranche_required` and PG19 replicas enforce global spend ceilings; include optional Git pack + `.zst`/`.frames` stream blobs in `.sigbundle` export/import (`0` `404`s on fresh-host bundle import).
   - Fix `sig-proto/src/mcp.rs:80-93` so `summarize_json_value` **never** mutates JSON `Array`s into `{items, total_count}` `Object`s on truncation (preserving schema invariance for `jq` and `Code Mode`).

---

### Stage 2 — Single `WorkspaceKernel`, Inverted `$SIG_SOCK` UDS + 3-Dialect Hooks & `.jsonl` `SessionSeed` Regeneration (`crates/sigd`, `sig-cli`, `sig-exec`, `sig-cv`)

1. **`WorkspaceKernel` Chokepoint & Daemon Twin Exorcism (`-7,000+` LOC in `sigd`):**
   - Move domain mutations/queries onto `WorkspaceKernel<'a>` (`crates/sigd/src/workspace_kernel.rs`); make HTTP, UDS, `SigdProgramHost` (`3,317 → ~450` LOC, sharing full `CodeMirror`/`TraceMirror` & routing `ctx.recordTattle` directly), and MCP thin transport adapters.
   - **Delete `crates/sigd/src/bus_api.rs` (`2,008` LOC)** (route `sig loom` / `sig bus` aliases onto `@seq` `PostMessage` + `ClaimTable`).
   - Move `@navi` & `@oracle` (`discussions/mentions.rs` `1,623` LOC) and `mesh_analyze_api` (`2,752` LOC) into `.sig/programs/*.ts` workflows; collapse `witness/audition.rs` onto `stdlib/blinded-audition.ts` and `text_merge.rs`/`doc_merge.rs` onto unified merge helpers.
2. **Inverted Harness Interface (`14-mcp-vs-cli-codeact-and-fs-scholar.md` §4):**
   - Bind `<1ms` `~/.sig/sigd.sock` + supervisor-proxied run-scoped `$SIG_SOCK` (`0` bearer token bytes in child `env` or disk — `SSH_AUTH_SOCK` capability pattern!).
   - Stop injecting `--mcp-config` by default on `sig go` / `sig wrap` (preserving 100% prompt-cache hits on standalone `--resume`; keep `--with-mcp` opt-in); ensure `-F -` / `--json-stdin` on all mutating `sig` CLI verbs.
   - Make `sig hook` tri-lingual across **`Claude Code`** (`type: "http"` loopback hook + `PostToolUse.updatedToolOutput` `>16 KiB` CAS condensation), **`Codex CLI`** (remove `hooks.rs:749` `if payload.is_none()` bug, attach `UserPromptSubmit`/`PostToolUse`/`Stop`, support `codex app-server` `turn/steer`), and **`Antigravity (AGY)`** (`.agents/hooks.json` nested `toolCall` + `PreInvocation`/`PostInvocation` `injectSteps` + `Stop` `decision: "continue"`).
   - Materialize gitignored `.sig/run/{status.md, claims.json, inbox.jsonl, sig.d.ts}` projections + `sig eval -` (QuickJS over `stdin`) + `sig loom wait` (`$0`-token blocking wakeup).
   - Upgrade `mcp_http` for bash-less web/mobile clients to Stateless `2026-07-28` + 2-tool `?mode=code` (`sig_search` + `sig_eval`) + Unicode TAG-block (`U+E0000–U+E007F`) stripping.
3. **Regenerate `10,882`-LOC Prose Continuation Silos Into `~950`-LOC `.jsonl` `SessionSeed`:**
   - **Delete** `sigd/src/veteran_api` (`2,574` LOC), `sigd/src/handoff_api.rs` (`1,791` LOC), `sigd/src/stream_api/fork.rs` (`1,915` LOC), and `sig-cv/src/veteran` (`4,602` LOC).
   - Build `crates/sig-cv/src/session_seed.rs`: projects `(WorkspaceSnapshot, ViewLens)` + spliced `TurnCapsule` spans + **synthetic first-person `Bash`/`Read` affordance turns** directly into native `Claude` / `Codex` / `AGY` `.jsonl` files (`TranscriptWriter` + `usage` revival) launched via `HarnessLaunchSpec` (`LaunchInput::ResumedTrajectory`), plus live `ATMS` `AssumptionAtom` invalidation wired into `readiness`.

---

### Stage 3 — Multiplexed BiDi WS/UDS, Live `refs/sig/live/*` ODB Overlays & Rust-WASM `replica.worker` (`crates/sigd`, `sig-vcs`, `sig-proto-wasm`, `packages/sdk`, `apps/web`)

1. **Multiplexed Bidirectional Session Socket (`core_api.rs` & `$SIG_SOCK`):**
   - Upgrade `/v1/w/{ws}/live` WS (and `$SIG_SOCK`) to carry `MuxFrame` across Channel `0` (`@seq` state + inline `CommandRequest → CommandAck`), Channel `1` (`60–120Hz` `SpatialLocus` + `DraftCrdtDelta` + `LiveTreeOverlayDelta`), and Channel `2..N` (credit-paced `LOD` run stream subscriptions — `1` socket per tab instead of $K + 1$!).
2. **Ephemeral Index-Free Live ODB Trees (`refs/sig/live/{seat_id}`):**
   - On `PostToolUse` (`Edit`/`Write`, `250ms` coalesced), hash dirty blobs in-process via `gix` into `BareHost` ODB (`<2ms`, `0` `.git/index.lock`), update `refs/sig/live/{seat_id}`, broadcast compact hunk deltas on Channel `1`, and check cross-seat `SignatureDrift` live!
3. **Rust-in-WASM `WorkspaceFold` Inside `replica.worker` (`packages/sdk/src` `26k → ~6k` LOC):**
   - Expose pure Rust `WorkspaceFold` + `narrow` + `readiness` + `collisions` + `@seq` cuts in WASM running **exclusively inside `replica.worker`**, pushing `rAF` `EntityCell` patches to a **`0`-Store `CrRendererMain`** (fixing `13-fable` §4.1 and deleting `store-fold.ts`, `readiness.ts`, `workspace-cut.ts`, `narrow.ts`, `slab.ts`, and `demo-*` regex fake-`sigd` routers in favor of `.sigbundle` replay!).

---

### Stage 4 — Block-Addressed `Loro` `SharedDraftPane`, Effortless 3-Gesture `ViewLens` UX, `120Hz` `Ride-Along` & Web Crate Replacements (`crates/sigd`, `apps/web`)

1. **Regenerate `SpecEditorPane.tsx` (`1,102` LOC) → `SharedDraftPane` (`~450` LOC `loro` / `yrs`):**
   - Block-addressed CRDT document (`blk_...` stable IDs) synced hot in `StreamHub` over Channel `1` with live peer carets/selections; `Seal / Ratify` writes `docs.crdt_snapshot_blake3` + `body_blake3` to `CAS`.
2. **Zero-Matrix Perceptual UX (`Woods` / `Hutchins` / `Klein`):**
   - `🕶 Blinded Round` + `Whisper` chips on `Loom` compose (frosted preview to Owner, auto-unseals on `AllReplied` or 1-click `Reveal`);
   - `Alt`-hover avatar perceptual `ViewLens` dimming (`👁 Seeing as @astra`);
   - 3-pill trajectory seed selector (`Continue | Fresh Eyes | Starred`);
   - **Figma-style click-avatar `120Hz` `Ride-Along`** (`Following @astra · scroll/Esc to detach`, live uncommitted ghost-diff tint from `refs/sig/live/*`, `Enter` inline steer);
   - Unified single work surface (`Task`/`Wish` merged from Stage 1).
3. **Replace Remaining Web NIH (`~2,900` LOC):** `ansi-ring.ts` → `ghostty-web`/`@xterm/xterm`, `dag-layout.ts` → `@dagrejs/dagre`, custom Loom Markdown parser → `marked` + `sig:` plugin, `<textarea>` `WorkflowsPane` → CodeMirror 6 / clean studio editor; verify on `persvati-lan` 1-worker strict `120Hz` + 4-worker 4-cell soak (`nonFatalActionErrors == 0`, `peakDomElements <= 6k`, `AXNodes <= 5k`).

---

### Stage 5 — `<250ms` Cybernetic Micro-Sensors, 4 Compiler/LSP Adapters, `.sig/tools/*.ts` & Real GitHub/Linear Facets (`crates/sigd`, `sig-exec`, `sig-programs`, `sig-sim`)

1. **Stateless `<250ms` Structured Micro-Sensors (`CompletePromptReq` + `completeBatch`):**
   - Unlock `"fast"` provider routing, `response_schema`, `disable_thinking: true`, `cache_key`, and `completeBatch` (`"abstain"` default, `$0.00015`/call) for Semantic Twin detection, `Debiased-2` Frame-Breaker hunks, Quarantined Triage, Stuck-Loop detection, and auto topic/change-group naming, with `<10%` dismissal circuit breaker.
2. **Production `LadderProbeRunner` + 4 `~200`-LOC Compiler/LSP Adapters + CoW Build Caches:**
   - **Rust** (`cargo check --message-format=json` + `$0` `rustfix` + `rust-analyzer` typed-hole context + `nextest`), **TS/Web** (`tsgo` + `oxlint --fix` + runtime `pageerror` anchors), **Python** (`pyright` + `ruff --fix` + `pytest --testmon`), **Lean 4** (`lake env lean --json` + bounded `R = 1` tactic micro-repair + daemon-resident `LeanPool`).
3. **Newspeak Faceted `.ts` Headers, Task-Ephemeral `.sig/tools/*.ts` (`Live-SWE-agent` + Change Contracts), Play Mechanics (`PIANO`, `Largo`, *Lexicon* `BoundarySeam`s, `SimSqlite` `sqlite3_serialize` CoW + general `Elle`), and Keygate-Brokered `https://` Git Push + `CaMeL`-Quarantined GitHub/Linear/Zulip/Discord Bridges.**
