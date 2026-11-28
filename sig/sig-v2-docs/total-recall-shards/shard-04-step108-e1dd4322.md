# Shard 1 Master Ledger: Full-Transcript & Human-Steer Spelunk vs. `/Users/ember/sig/sig-v2` Ground Truth

**Sources Exhausted (100% Read, Zero Skips):**
- `99c63fce`: All `251` `<USER_REQUEST>` turns (`main_user_inputs.md:1-11507`) + all `424` `MODEL_RESPONSE` turns (`main_model_responses.md:1-7388`)
- `steers-sig.md` (`SIG-001`..`SIG-092`) + `STEERING-MOVES-SYNTHESIS.md`
- `ember-dispatches/`: All `17` files (`01`..`14`, `2026-11-25-01`, `2026-11-25-02`, `INDEX.md`)
- Sibling & interactive sessions: `session_2537df56.md` (`cv` Cybernetics), `session_d10db8f7.md` (`SessionPipe` vs SIG & co-steering), `cv_interactive_sig.md` (`fable-fungus-ax`, `fable-cybernetic`, `FB-1`, `slot-4`, `slot-9`, `5fbbca39` Musical Chairs, `9346aad6` Audit Lap 1, `364c7baa` Audit Lap 2, `4a14f6aa` Productability, `e6e18bb7` Live Image, `01a20e8f` Local CI, `01a20d00` Veteran, `01a20ce6` Frustum/Outbox, `b881bdb9` Sidecar/PG19, `275d0cbc` Z3, `01a20ca4` Programs)
- Direct code verification against `/Users/ember/sig/sig-v2` (`HEAD = 9382eb5` + live working tree, `406,646` LOC).

---

## 1. `[UNSTARTED / SLIPPED]`
*(Surfaced in human steers, proposals, or sibling sessions; `0` implementation in `/Users/ember/sig/sig-v2` today.)*

### A. Live Repo Image, Keyed-Definition Multiverse & Build-Cache Acceleration
1. **Keyed-Definition 3-Way Map Merge (`DefKey` Commuting Merge) (`99c63fce #182, #186`, `cv_interactive_sig e6e18bb7`)**
   - **Vision:** Represent module declarations as a keyed map `DefKey = (pkg, mod, ns, kind, name) -> (header_hash, body_hash)` so two lanes adding sibling `fn`s or `use`/`import` statements in the same file commute cleanly without text-hunk conflicts.
   - **Where to build:** `crates/sig-vcs/src/conflict_algebra.rs`, `crates/sig-analyze/src/live_probe.rs` (only read-only single-file `probe_proposed_edit` exists today; `live_image` was never landed), `crates/sigd/src/merge_api/train.rs`.
2. **Signature-Drift Restart Obligations Instead of `409 scope_conflict` Freezes (`99c63fce #182, #186`, `cv_interactive_sig e6e18bb7`, `SIG-058`)**
   - **Vision:** LISP-Machine conditions/restarts over `uses(caller -> callee, Sig | Body)`: body-only edits never block callers; signature edits mint non-blocking caller-migration `OpenObligation`s (or temporary `foo_v1` coexistence shims) discharged before merge rather than mutex-locking files upfront.
   - **Where to build:** `crates/sig-analyze/src/live_probe/restarts.rs` (advisory simulation only today), `crates/sigd/src/claims_api.rs`, `crates/sigd/src/merge_api/landing.rs`.
3. **Warth *Worlds* Continuous Forward Percolation from `trunk` (`99c63fce #186`, `cv_interactive_sig e6e18bb7`)**
   - **Vision:** Active lane branches/worktrees continuously forward-percolate committed `trunk` advances (re-running incremental semantic-cone checks on conflict-free rebases) instead of diverging until end-of-run `MergeTrain` failure.
   - **Where to build:** `crates/sig-vcs/src/merge_train.rs`, `crates/sigd/src/merge_api/train.rs`, `crates/sig-cli/src/bus_cmd.rs`.
4. **Nix / Bazel / `sccache` / `RUSTC_WRAPPER` Shared Cache Auto-Detection & Lease (`99c63fce #118`, `ember-dispatches/07, 14`)**
   - **Vision:** Auto-detect host `sccache`, Nix store, Bazel remote/disk cache, and shared `CARGO_TARGET_DIR` leases across sandboxed worktrees so isolated runs don't recompile Rust/TS from cold scratch.
   - **Where to build:** `crates/sig-exec/src/cache_lease.rs`, `crates/sig-vcs/src/worktree_prep.rs`, `crates/sig-cli/src/worker.rs`, `crates/sigd/src/step_runner.rs`.

### B. TypeScript Programmability Parity & Autonomous Janitors
5. **Remaining `.ts` `ProgramHost` / `ctx.*` Parity Gaps vs. `sig` CLI (`99c63fce #250`, `ember-dispatches/2026-11-25-02`, `cv_interactive_sig 01a20ca4`)**
   - **Vision:** Anything an operator/agent can do from `sig-cli` (short of human `Decided` approvals/custody) must be callable as a journaled `ctx.*` effect in `.ts` programs. Still missing from `ProgramHost` + `EXT_EFFECTS` (`crates/sig-programs/src/host.rs:1003-1191`, `crates/sig-programs/src/host_ext.rs:47-64`):
     - `ctx.stopRun` / cancel in-flight run (`sig stop`)
     - `ctx.widenScope` on held fenced claims (`sig widen-scope`)
     - `ctx.pairSession` (`sig pair` checkout/handoff registration)
     - `ctx.exportBundle` / `ctx.verifyBundle` (`sig bundle`)
     - `ctx.getBlob` raw CAS read (`sig blob get`)
     - `ctx.runProgram` nested child `.ts` workflow invocation with budgeted `spawn`/`return` (`#133`, `cv_interactive_sig 01a20ca4`)
     - `ctx.bisectSnapshots` standalone snapshot bisection (`bisect_failing_snapshot` is trapped inside `crates/sigd/src/verify_ladder.rs:507`)
     - Partial ladder climb `maxLevel: 0 | 1` (`host_ext.rs:390` explicitly errors unless `maxLevel == 2`).
   - **Where to build:** `crates/sig-programs/src/host_ext.rs`, `crates/sig-programs/src/runtime.rs`, `crates/sigd/src/programs/workspace_ops.rs`.
6. **Procedural Large-JSON Tool-Output Trimmer (`245k -> 15k`) & Scheduled Workspace Janitors (`99c63fce #228, #239`, `ember-dispatches/2026-11-25-01`, `2537df56 #44`)**
   - **Vision:** Procedural structural JSON/log compressor for giant tool outputs (`245 KiB -> 15 KiB` schema-preserving elision before context/CAS bloat) plus scheduled `.ts` cron/idle janitors for stale doc drift, orphan worktree GC, and abandoned claim/branch cleanup.
   - **Where to build:** `crates/sig-cv/src/obs_mask.rs`, `crates/sig-programs/programs/` (no cron/interval scheduler exists in `crates/sigd/src/programs/triggers.rs`—only event-driven `dispatch_event_to_triggers`).

### C. Discussions, Collaborative Docs & Inline Transcript Transclusion
7. **Real-Time Collaborative Prose Editing (`Yjs` / `yrs` CRDT Docs) (`99c63fce #205`, `SIG-064`)**
   - **Vision:** Multiplayer Google-Docs/Notion-grade CRDT prose specs (`yrs` on `sigd` + `Yjs` in SolidJS `ThreadsSpecsSurface`) co-edited live by cofounders and agents with inline `CodeAnchors` and `@seq` cuts. Today `docs` only supports whole-blob CAS replacement (`WorkspaceCommand::UpsertDoc`, `0` matches for `yjs`/`yrs`/`crdt` across the repo).
   - **Where to build:** `crates/sig-store/src/`, `crates/sigd/src/discussions/`, `apps/web/src/components/ThreadsSpecsSurface.tsx`.
8. **Inline Thread Transclusion of Verified Turn Slices (`run@t8..t14` / `TranscriptPackV1` Cards) (`d10db8f7 #19, #31`, `99c63fce #198, #218`)**
   - **Vision:** Paste `sig://ws/runs/r_123@t8..t14` or a `TranscriptPackV1` ID in any thread message to render an expandable, cryptographically verified turn-slice card inline (with 1-click `Adopt` / `Fork from turn`). `InlineThreadObjectModels.ts:560-895` only supports `view | run | diff | task | program | decision`—zero `capsule` or `transcript_pack` object kinds.
   - **Where to build:** `apps/web/src/components/InlineThreadSyntax.ts`, `apps/web/src/components/InlineThreadObjectModels.ts`, `apps/web/src/components/InlineThreadObjects.tsx`.
9. **Discord & Slack Inbound Bidirectional Facets (`99c63fce #102, #198`)**
   - **Vision:** Bidirectional thread/topic facets beyond Zulip & Matrix so replies in Slack/Discord threads map back into workspace topics under `CaMeL` sender verification. Today `crates/sig-facet/src/notify.rs` only does *outbound* webhook/email notifications for Slack/Discord/email; only Zulip (`zulip.rs`) and Matrix (`matrix.rs`) have inbound facets.
   - **Where to build:** `crates/sig-facet/src/`, `crates/sigd/src/facets_api.rs`.

### D. `cv` Cybernetic Architecture Cross-Pollinations (`session_2537df56.md` & `session_d10db8f7.md`)
10. **Tokenless Diary-vs-Ledger `Divergence` Detector (`2537df56 #33, #51`, `STEERING-MOVES-SYNTHESIS.md`)**
    - **Vision:** Pure deterministic `0`-LLM pass comparing what an agent's assistant monologue/summary *claims* (`"all tests pass"`, `"deleted twin"`, `"wired X"`) against actual `Observed` tool/check receipts and git diff in the same turn range, emitting high-precision `Divergence` tattles.
    - **Where to build:** `crates/sig-cv/src/distill.rs`, `crates/sigd/src/tattle_api.rs`.
11. **`[WITHDRAWN]` Tombstones & `SessionAt` / `TaskSeqAt` Staleness Atoms (`2537df56 #28, #49`)**
    - **Vision:** First-class `[WITHDRAWN]` tombstones in distilled resume packs when an agent explicitly retracts an earlier hypothesis (preventing compaction from resurrecting dead diagnoses), plus `SessionAt(run_id, turn_seq)` and `TaskSeqAt(task_id, seq)` atoms alongside `FileBlob`/`RepoHead`/`FactHolds`/`NoDissentOn` in `crates/sig-cv/src/assumptions.rs:14-31`.
    - **Where to build:** `crates/sig-cv/src/assumptions.rs`, `crates/sig-cv/src/distill.rs`, `crates/sig-cv/src/veteran/compaction.rs`.
12. **`Origin::Import` Anti-Amplification Guard & Antigravity SQLite `.db` Ingest (`2537df56 #19, #64`, `d10db8f7 #12`)**
    - **Vision:** Tag imported historical sessions with `Origin::Import` so imported turns never fire live triggers/webhooks/steers or re-ingest recursively, and support Antigravity's native SQLite `.db` state alongside JSONL transcripts in `sig import-session`.
    - **Where to build:** `crates/sig-cv/src/ingest.rs`, `crates/sig-proto/src/lib.rs`, `crates/sigd/src/programs/triggers.rs`.
13. **Dyadic Human+Model Co-Reasoning Bricks & Move-Resilient File-Carve `blame` (`2537df56 #41, #72`, `99c63fce #207`)**
    - **Vision:** Index `(human_steer -> trajectory_pivot -> diff)` as first-class dyadic bricks for veteran retrieval; teach `crates/sig-cv/src/blame.rs` copy/move hunks (`git blame -C -C` / intra-repo module carves) so carving monoliths `<1,600` LOC doesn't erase original trajectory attribution.
    - **Where to build:** `crates/sig-cv/src/blame.rs`, `crates/sig-cv/src/veteran/packs.rs`.
14. **`sig doctor` Measured 5-Turn Whisper Uptake Telemetry (`2537df56 #59` Five Whisper Laws)**
    - **Vision:** Measure whether injected `sig hook` whispers (`sibling_stem`, scope overlap, tattle steers) actually alter agent actions within the next 5 turns, surfacing uptake/ignore rates in `sig doctor` and auto-muting noisy whispers.
    - **Where to build:** `crates/sig-cli/src/hooks.rs`, `crates/sig-cli/src/main.rs` (`Doctor`), `crates/sigd/src/tattle_api.rs`.

### E. Identity, Multi-Workspace SaaS, Keygate Subscriptions & Fleet Dogfooding
15. **Cross-Workspace User Accounts, WebAuthn Passkeys, 1-Click GitHub App Manifest & Linear OAuth (`99c63fce #198, #215`, `cv_interactive_sig 4a14f6aa`, `slot-9`)**
    - **Vision:** Real multi-workspace human account identity (switch workspaces under one login), WebAuthn/Passkey hardware sign-in for `Decided` custody actions, 1-click GitHub App manifest registration (`POST /github-app-register`), Linear OAuth (`POST /linear-oauth`), and Stripe customer billing portal (`POST /create-billing-portal`). Today `crates/sigd/src/identity_api.rs:48-54` ONLY binds a GitHub OAuth login to an already-minted single-workspace principal!
    - **Where to build:** `crates/sig-store/src/store.rs`, `crates/sigd/src/identity_api.rs`, `crates/sigd/src/forge/`, `crates/sigd/src/stripe_billing.rs`, `apps/web/src/components/SettingsIntegrationsCard.tsx`.
16. **Keygate Subscription OAuth Refresh (Claude Max / Codex OAuth) & AWS Bedrock SigV4 (`99c63fce #118`, `cv_interactive_sig 4a14f6aa`)**
    - **Vision:** Let cofounders pool OAuth-backed frontier subscriptions (token refresh rotation in `SealedVault`) and AWS Bedrock SigV4 upstream signing through Keygate, plus `sig worker --share-compute --share-keys` 1-flag cofounder pooling (`0` matches for `share-compute`/`share-keys`/`bedrock`/`sigv4` in `crates/`).
    - **Where to build:** `crates/sig-exec/src/gateway/`, `crates/sigd/src/publish_keygate_api.rs`, `crates/sig-cli/src/worker.rs`.
17. **Supervisor-Outside Kernel Syscall Tracing (`strace` / EndpointSecurity -> `TraceIrRecord`) & HID Idle Guard (`99c63fce #118`, `ember-dispatches/06`)**
    - **Vision:** Capture unforgeable file/network `TraceIrRecord`s from *outside* the child sandbox (Linux `strace`/`seccomp-unotify` or macOS EndpointSecurity/fs_usage) and pause opportunistic `sig worker` leases when human HID keyboard/mouse input is active on a workstation (`worker.rs:59-255` checks macOS `pmset` battery and Linux `/proc/meminfo` + ZFS ARC, but has zero HID idle check and zero external syscall tracer).
    - **Where to build:** `crates/sig-exec/src/trace_ir.rs`, `crates/sig-cli/src/worker.rs`.
18. **Production Cloud Runner Fleet IaC, Litestream/PG19 Continuous WAL Backup & `DEMO-RUNBOOK.md` (`99c63fce #200, #215, #245`, `cv_interactive_sig 4a14f6aa`)**
    - **Vision:** Provisioned Firecracker/Hetzner/Fly cloud runner pool behind `cloud_dispatch.rs`, automated continuous Litestream/WAL-G object-store streaming (`deploy/backup-restore.sh` is a manual snapshot script), `DEMO-RUNBOOK.md` (referenced in synthesis turns, does not exist on disk), and real multi-machine two-cofounder dogfooding (`git push sig://...` + live `superintelligent.group` workspace).
    - **Where to build:** `deploy/`, `crates/sigd/src/cloud_dispatch.rs`, `docs/DEMO-RUNBOOK.md`.

---

## 2. `[HALF-BUILT / ISLAND / SHALLOW]`
*(Code exists on disk in `/Users/ember/sig/sig-v2`, verified by exact `file:line`, but is unwired, bypassed by defaults, duplicated, regressed, or missing its envisioned loop.)*

1. **CLI Top-Level Bloat (`55+` Visible Subcommands) (`99c63fce #174, #192`, `MODEL_RESPONSE #325, #356`)**
   - **Exists today:** `crates/sig-cli/src/main.rs:86-675` still exposes **55+ visible top-level subcommands** across `DAILY` (11), `DISCUSSIONS` (13), `GRAPH` (11), and `OPS` (26+). Only `Hook` (`main.rs:666`) and `DemoSprint` (`main.rs:674`) have `#[command(hide = true)]`.
   - **Missing/Shallow:** Envisioned a ~12-verb daily-driver CLI (`go`, `status`, `inbox`, `threads`, `bus`, `handoff`, `pair`, `land`, `program`, `view`, `worker`, `lab`) with plumbing (`CalibrateGate`, `Audition`, `Sim`, `Outbox`, `MergeEnqueue`, `Export`, `Import`, `Campaign`, `Events`, `ImportSession`, `Turns`, `Stream`, `Veteran`) folded under `sig lab` (`main.rs:351`) or hidden aliases; `TranscriptPackV1` (`pack`/`splice`/`adopt`) is buried under `sig lab` (`crates/sig-cli/src/lab_cmd.rs:145-185`) instead of ergonomic `sig session`.
2. **MCP Progressive Disclosure (`?compact=1`) Disabled Everywhere & `Default` Omits Coordination Tools (`99c63fce #192, #205`, `cv_interactive_sig fable-fungus-ax`)**
   - **Exists today:** `McpToolListMode` (`crates/sig-proto/src/mcp.rs:568-611`) defines `Default` (21 tools), `Compact` (`COMPACT_TOOL_NAMES` + `sig_list_all_tools`), and `All` (`Default` + `coordination_tool_definitions()`).
   - **Missing/Shallow:** (a) Zero callers (`crates/sig-proto/src/mcp.rs:670`, `packages/sdk/src/mcp-config.ts`, `apps/web/src/components/AttachHarnessDrawer.tsx`, `crates/sig-cli/src/go.rs`, `wrap.rs`) pass `?compact=1` or `SIG_MCP_COMPACT=1`; (b) `McpToolListMode::Default` (`mcp.rs:594`) returns `supercoordinator_tool_definitions()` WITHOUT `coordination_tool_definitions()`, hiding `sig_bus`, `sig_handoff`, `sig_oracle_critique`, `sig_program_eval`, and `sig_list_all_tools` from default MCP clients!
3. **CoW Build-Cache Worktree Seeding (`clone_dir_cow`) Is an Unwired Island (`ember-dispatches/07, 14`, `MODEL_RESPONSE #305`)**
   - **Exists today:** `sig_exec::clone_dir_cow` (`crates/sig-exec/src/sandbox.rs:239-330`, APFS `cp -cR` / Linux `cp --reflink=always`).
   - **Missing/Shallow:** Only called in `crates/sigd/src/sprint_api/dev_demo.rs:458` and `crates/sigd/src/witness/sweep.rs:434,471`. Never called by `crates/sig-cli/src/wrap.rs:166`, `go.rs`, `worker.rs`, or `crates/sigd/src/step_runner.rs` (`prepare_worktree_environment` in `crates/sig-vcs/src/worktree_prep.rs:612` only symlinks `.sig/linked` donor entries).
4. **Five Separate Agent-Launch Stacks & `sig go` Missing Minute-0 `RepoMap` / Auto-Tunnel (`99c63fce #192, #216`, `ember-dispatches/09, 14`)**
   - **Exists today:** `crates/sigd/src/step_runner.rs:2447`, `crates/sigd/src/programs/agent.rs`, `crates/sig-cli/src/worker.rs`, `crates/sig-cli/src/go.rs:1-350`, and `crates/sig-cli/src/wrap.rs` each construct harness env/args/hooks separately.
   - **Missing/Shallow:** Not unified onto one `HarnessLaunchSpec`; `sig go` (`crates/sig-cli/src/go.rs`) has zero `build_compact_repo_map` Minute-0 prompt/context seeding (`RepoMap` only lives in `analyze_cmd.rs:134`, `code_graph_api.rs`, and `ctx.repoMap`), and `--preview-port` (`go.rs:48`) does not auto-spawn `tunnel_cmd` for remote workspaces.
5. **`handoff_api.rs` Parks `spawn_child_run: true` as `ChildDispatch::NotConfigured` by Default (`99c63fce #216`, `cv_interactive_sig fable-fungus-ax` & `fable-cybernetic`)**
   - **Exists today:** `crates/sigd/src/handoff_api.rs:309-340` (`recent_first` + `handoff.select/v1`) and `dispatch_child_run` (`handoff_api.rs:636-657`).
   - **Missing/Shallow:** Unless the caller explicitly passes `runner_program` or pre-configures `PUT /v1/w/{ws}/handoff/config`, `spawn_child_run: true` returns `ChildDispatch::NotConfigured` and leaves the child run sitting idle instead of dispatching onto an enrolled local/cloud worker or default runner workflow.
6. **`50+` `workspace_records` Collections Bypass the Event Log, `@seq` Cuts & PG19 `NOTIFY` (`99c63fce #205` L9403, `cv_interactive_sig b881bdb9`)**
   - **Exists today:** `upsert_workspace_record` / `update_workspace_record` across `29` files (`turn_capsules`, `turn_capsule_forks`, `fenced_claims`, `release_gate`, `programs`, `program_runs`, `program_journals`, `program_sessions`, `program_nogoods`, `code_anchors`, `message_moves`, `message_revisions`, `topic_*`, `bus_*`, `workspace_views`, `campaigns`, `sprints`, `witnesses`, `auditions`, `tattles`, `oracle_critiques`, `nano_judgements`, `run_handoffs`, `transcript_packs`, `landing_intents`, `stripe_*`, `cloud_*`, `forge_*`, `identity_github_*`).
   - **Missing/Shallow:** Sidecar mutations do not advance `events(ws_id, seq)`, cannot be time-traveled via `GET /v1/w/{ws}/cuts/{seq}` (`crates/sigd/src/discussions/cuts.rs`), and do not emit `WorkspaceWake` over PostgreSQL `LISTEN ws_events` (`crates/sig-pg/src/listener.rs`).
7. **Four Coexisting Bearer Token Formats (`SigCapV1` Migration Incomplete) (`99c63fce #195, #215`, `cv_interactive_sig 9346aad6`)**
   - **Exists today:** `SigCapV1` (`sig_cap_` in `crates/sig-proto/src/capability_token.rs` & `crates/sigd/src/cap_auth.rs`) coexists with legacy `sig_rtok_` (`crates/sigd/src/run_token.rs`), `kgm_` (`crates/sig-exec/src/macaroon.rs`), and `sig_tok_` (`crates/sig-store/src/store.rs`).
   - **Missing/Shallow:** Envisioned retiring `sig_rtok_` and `kgm_` onto one attenuated `SigCapV1` token family across CLI, MCP, Keygate, and runner leases.
8. **Duplicate `webhook-issue-triage.ts` & Residual Fixed-Function Rust Orchestration (`99c63fce #228, #239, #250`, `ember-dispatches/2026-11-25-01`)**
   - **Exists today:** Both `crates/sig-programs/programs/webhook-issue-triage.ts` (`437` LOC) AND `crates/sig-programs/stdlib/webhook-issue-triage.ts` (`490` LOC) exist on disk; `crates/sigd/src/forge_webhooks.rs` (`6` LOC) re-exports `crates/sigd/src/forge/*.rs` (`5,001` LOC), while `navi_api.rs` (`571` LOC), `sprint_api.rs` (`1,234` LOC), and `campaign_api.rs` (`656` LOC) still keep bespoke Rust orchestration wrappers around `.ts` workflows.
   - **Missing/Shallow:** Delete duplicate `.ts` twin; finish shrinking Rust wrappers into thin trigger/HTTP adapters over `.ts` programs.
9. **Monolith Ceilings (`36` Production Files `>1,600` LOC) & Grandfathered Path-Leak / Seatbelt Debt (`99c63fce #207, #215`, `cv_interactive_sig 364c7baa`)**
   - **Exists today:** `MONOLITH_CEILINGS` in `crates/sig-analyze/src/quality_gate.rs:106-154` grandfathers `47` entries (`36` currently `>1,600` LOC, led by `store.rs` `5,676`, `client.ts` `4,201`, `mcp_http.rs` `3,898`, `stream_api.rs` `3,669`, `debiased_diff.rs` `3,337`, `step_runner.rs` `3,312`, `core_api.rs` `3,142`, `workspace-context.tsx` `2,989`, `demo-engine.ts` `2,097`); `LEGACY_PATH_LEAK_CEILINGS` (`quality_gate.rs:95-98`) grandfathers `709` `/Users/...` occurrences in two test files; and while `MacSeatbeltDriver` (`crates/sig-exec/src/seatbelt.sb:1-32`) was hardened to `(deny default)` + system allowlist, `crates/sig-exec/src/reflective_gate.rs:64-68` still uses `(allow file-read* ...)` + regex denylist! Also `sig-v2` has no `knip.json` at repo root so `verify_ladder` (`commands.rs:137`) skips `knip` on `sig-v2` itself unless globally installed.
10. **Public-Site Jargon Leaks & Unremoved `WorkSceneCanvas.tsx` (`99c63fce #192, #202`, `MODEL_RESPONSE #401`, `SIG-017..028`)**
    - **Exists today:** `apps/web/src/site-home/docs-content.tsx:676,969-970` still renders visible `<C>Debiased-2</C>` and `<C>ΔErosion</C>` jargon; `apps/web/src/site-home/home/WorkSceneCanvas.tsx` still exists and is actively imported in `PlatformPage.tsx:14`, `CofounderPage.tsx:7`, and `FleetRuntimePage.tsx:7` despite `MODEL_RESPONSE #401` claiming removal.
11. **Retroactive `MoveMessages` & `EditMessage` Implemented as Overlay Sidecars Rather Than Canonical Event-Log Commands (`99c63fce #198, #205`)**
    - **Exists today:** `crates/sigd/src/discussions/forks.rs:29` (`move-messages`) and `revisions.rs` (`PATCH /messages/{msg_id}`) write `message_moves` and `message_revisions` records into `workspace_records` (merged at read time in `facets_api.rs:151-156` and `discussions/`).
    - **Missing/Shallow:** Not first-class `WorkspaceCommand` variants in `sig-store`'s 21-verb event-log decider, so bundle replay/search/cuts must specially overlay sidecar tables.

---

## 3. `[REAL & FUNGUSED]`
*(End-to-end human-requested visions verified across Rust backend, CLI/MCP, SDK, `.ts` runtime, and SolidJS UI.)*

1. **Epistemic Kernel, Non-Self-Approval, Blocking `Dissent` & Z3/NFA Fenced Scope Claims (`99c63fce #14–#90`, `ember-dispatches/01..05`, `cv_interactive_sig 275d0cbc`)**
   - Phantom-typed `FactId<Attested|Observed|Decided>` (`crates/sig-proto/src/lib.rs`), `approver != proposer` & `Dissent` merge/plan gates (`crates/sig-store/src/store.rs`, `crates/sigd/src/merge_api/landing.rs`), polynomial NFA glob intersection + concrete witness path `prove_scope_disjoint_or_witness` + real `QF_LIA` Z3 obligations (`crates/sig-ledger/src/`), client-side Ed25519 receipt prover with zero Dafny/theater remnants (`packages/prover/src/{ed25519,custody}.ts`).
2. **Double-Entry `NanoUsd` Ledger, Keygate Proxy, `EchoScrubber` & Outbox Idempotency (`99c63fce #40–#90`, `cv_interactive_sig 01a20ce6, 364c7baa`)**
   - `DoubleEntryLedger` + `TrancheBroker` + `unknown_liability` holds (`crates/sig-ledger/src/`), `SealedVault` + SSRF-pinned `CapabilityGateway` SSE metering (`crates/sig-exec/src/gateway/`), split-secret `EchoScrubber` + `zeekstd` 128 KiB seekable stream archive (`crates/sig-stream/src/`), `IrreversibleOutboxEntry` with Owner `POST /outbox/reconcile` resolving `UncertainReconcileRequired` (`crates/sigd/src/outbox.rs:1726-2265`), per-workspace `ProviderCredential` & Stripe webhook secret slots (`crates/sigd/src/stripe_billing.rs:308-465`), server-measured `server_elapsed_ms` cloud billing (`crates/sigd/src/cloud_dispatch.rs:2224-2231`), and Owner-gated `.git`-stripped witness sweeps (`crates/sigd/src/witness/sweep.rs:347,431-436`).
3. **Calm 4-Room Workspace HQ Chrome, Dual Obsidian/Archival Paper Theme & Moldable `.ts` Views (`99c63fce #174, #192, #196, #204`)**
   - `Inbox` (`g i`), `Discussions` (`g t`), `Live Runs` (`g l`), `Reviews` (`g m`) + collapsible `Tools & Repos` (`apps/web/src/components/WorkspaceShell.tsx`), `MoldableViewRenderer.tsx` evaluating pure `16 MiB / 50 ms` `ViewSpec`s (`crates/sig-programs/src/runtime.rs:618`, `crates/sigd/src/views_api.rs`) with fail-closed row steers (`MoldableViewRenderer.tsx:418,498`) and Scratchpad -> `.sig/views/*.ts` Git promotion (`:339`).
4. **Capability-Sandboxed `.ts` Workflows, Crash-Resumable `DurableStepJournal`, Policy Stages & Cybernetic `nano_judge` (`99c63fce #125–#148, #228–#250`, `ember-dispatches/09, 12, 2026-11-25-01`)**
   - `<1ms` `oxc` TS compiler + `rquickjs` async isolate (`crates/sig-programs/src/runtime.rs:1-650`), CAS-reconciled `DurableStepJournal::open_backed_cas_or_reconcile` (`crates/sigd/src/programs/execution.rs:440`), `24` core `ProgramHost` effects + `16` `EXT_EFFECTS` (`crates/sig-programs/src/host_ext.rs:47-64`, `crates/sigd/src/programs/workspace_ops.rs:80-103`), synchronous `evaluatePolicy` + `evaluateEnqueue`/`evaluateSteer`/`evaluatePush` stage policies (`crates/sigd/src/policy_stages.rs:120-195`, `git_http.rs:464-485`), `verify_ratified_repo_program` closure-hash pins (`crates/sigd/src/witness/mod.rs:140`), `CaMeL`-quarantined `execute_forge_event_triggers` (`crates/sigd/src/programs/triggers.rs:253`, wired in `forge/mod.rs:681`, `github.rs:136`, `linear_session.rs:527`), and `ctx.judgeShort` / `ctx.completeBatch` + open `ctx.recordTattle` + calibration feedback (`crates/sigd/src/tattle_api.rs`, `InboxCoordinationModels.ts:16-85`).
5. **Non-Blocking Peer Bus (`sig bus`), `@oracle` Plan Critique, `Spike Compare`, `sig pair` & Territory Map (`99c63fce #160–#240`, `STEERING-MOVES-SYNTHESIS.md`, `cv_interactive_sig 5fbbca39`)**
   - `bus_api.rs` + `sig bus` (`touch`, `send`, `ask`, `answer`, `inbox`, `board`, `watch-build` in `crates/sig-cli/src/bus_cmd.rs`) + `Inbox` `[ask]` surfacing, cross-family `@oracle` critique (`oracle_api.rs` + `PlanAndSpikeCard.tsx`), parallel worktree `Spike Compare` (`PlanAndSpikeCard.tsx`), `sig pair` (`crates/sig-cli/src/pair_cmd.rs`), `SpeedBugStrip.tsx` (`:289-296` fail-closed steer/branch), and `TerritoryCodeMap.tsx` (`:370-385` `activateTile` navigating to file inspection in `Repos & Previews`).
6. **Zulip `channel > topic` Loom, `@seq` Cuts, Blocking 6-Stage `CodeAnchors`, Zulip & Matrix Facets (`99c63fce #95–#155, #198`)**
   - Narrow parser (`crates/sigd/src/discussions/narrow.rs`), `GET /v1/w/{ws}/cuts/{seq}` (`discussions/cuts.rs`), 6-stage edit-surviving `CodeAnchors` with UI blocking toggle & resolve flow (`discussions/anchors.rs`, `ThreadsSpecsSurface.tsx:604-646,1143-1187,1664`), Zulip `/api/v1/*` (`sig-facet/src/zulip.rs`) and Matrix `/_matrix/app/v1/*` (`sig-facet/src/matrix.rs`, `facets_api.rs`), and verified-principal Linear `AgentSessionEvent` steers (`forge/linear_session.rs:860-935`).
7. **TurnCapsule Time-Travel, Sandboxed Counterfactual `/fork`, ATMS Veteran Packs (`Escalate`/`Downshift`) & Line-to-Trajectory `blame` (`2537df56`, `d10db8f7`, `cv_interactive_sig slot-4, 01a20d00`)**
   - `TurnTimeTravelPanel.tsx` (`:339-375,673-715` honest differential check & context diff), `POST /runs/{run}/capsules/{turn}/fork` (`crates/sigd/src/stream_api.rs:2652`), `sig-cv` ATMS `AssumptionAtom`s (`assumptions.rs:14-31`), `Escalate` (`Traj-drop`) & `Downshift` (`HiAgent`) handoff modes (`veteran/briefs.rs:421-618`), frozen-stride CAS observation masking (`obs_mask.rs`), `TranscriptPackV1` (`transcript_pack.rs`), hedged `<15ms` `blame_line` (`blame.rs`), `sig hook` trust-tiered steer envelopes + `0`-byte pass + `sibling_stem` whisper (`crates/sig-cli/src/hooks.rs:1-320,816,978,1176`).
8. **Polyglot Verification Ladder, Live Signature-Impact Probe, PostgreSQL 19 `FORCE RLS`, Self-Enforcing `sig-analyze` Gate & Dual-Signed Local CI (`99c63fce #180–#248`, `cv_interactive_sig 01a20e8f, b881bdb9`)**
   - `SandboxLadderProbeRunner` + `bisect_failing_snapshot` + Rust/TS/Py/Lean adapters (`crates/sigd/src/verify_ladder.rs`, `crates/sig-analyze/src/lang_adapters.rs`), `probe_proposed_edit` (`crates/sig-analyze/src/live_probe.rs:274`), `--database-url` pooled PostgreSQL 19 `FORCE ROW LEVEL SECURITY` + `LISTEN ws_events` (`crates/sigd/src/main.rs:1104-1112`, `crates/sig-pg/src/listener.rs`), `<50ms` `sig lab analyze . --strict` (`quality_gate.rs`, `sql_privilege_pass.rs`, `debiased_diff.rs`), zero-dep Python 3.10+ SDK (`packages/sdk-python/sig_sdk/`), and mode-0600 Ed25519 runner+operator `scripts/ci-local.{sh,mjs}`.
