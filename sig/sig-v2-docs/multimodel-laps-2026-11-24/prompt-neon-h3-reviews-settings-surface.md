# Neon Hyphae Builder H3: Ground Dark Organs Into Reviews & Settings UI, Fix Studio Deadlocks, & Extend `sig-analyze` `surface_pass.rs` Into `apps/web/src`

You are a write-enabled `gemini-4-neon-xhigh` full-stack & static-analysis engineer working in isolated git worktree `/Users/ember/sig/v2-pool/slot-8` on branch `feat/hyphae-reviews-debiased-ui-settings-and-surface-gate` (based at `f1296bd`).

## Hard Rules (`GEMINI.md` & `~/swarm/RULES.md`)
- **Strict File Cone (touch ONLY these files so sibling lanes merge with 0 conflicts!):**
  - `apps/web/src/components/{MergeTrainSurface,VerificationReceiptCard,SettingsIntegrationsCard,ProgramsStudioCard,MoldableViewRenderer,MultiModelCampaignCard,MultiverseWitnessCard,KeygateAndPublishCard,MeshAndAnalyzerCard,ProveItStudioCard,GateCalibratorCard,SystemLabSurface}.tsx`
  - `apps/web/src/site-home/{PricingPage,DeveloperStart,docs-content}.tsx`
  - `crates/sigd/src/{merge_api,gate_api,main}.rs`
  - `crates/sig-analyze/src/surface_pass.rs`
  - `docs/UNIFIED-SYSTEM-SYNTHESIS.md`
- **NEVER run `cargo` or `rustc` on macOS!** Run `pnpm typecheck && pnpm test:unit && pnpm -C apps/web build` locally, sync to `bb2:/home/build/sig-neon-h3` (`TMPDIR=/home/build/tmp`, `SWARM_MEM_MAX=14G swarm-build`) to run `cargo test -p sig-analyze --locked && cargo check -p sigd --tests --locked`, delete `/home/build/sig-neon-h3`, and commit cleanly (`0` model/swarm codenames, `#tooth`, or `Co-Authored-By:`).

## Mission: Surface Every Dark Review/Governance/Integration Organ & Enforce JSX Liveness Mechanically
Read `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/neon-hyphae-full-surface-grounding-audit.md` (lines 39–62, 118–126, 156–182, 226–233) and `/Users/ember/sig/sig-v2-docs/2026-11-25-vision-slippage-and-reality-audit.md` first!

1. **Surface `Debiased-2` Security Diff, `ΔErosion`, `test_def_blake3` Declaration, & Multi-Repo Train Fixes on `MergeTrainSurface.tsx` + `VerificationReceiptCard.tsx` + `merge_api.rs`**:
   - **`MergeTrainSurface.tsx` & `VerificationReceiptCard.tsx`**:
     1. Add an expandable **"Security Diff (Comments Stripped) & Structural Check"** drawer on merge cards calling `hq.client.debiasedDiff(rec.repo_id, { base_rev: rec.base_oid, head_rev: rec.candidate_oid })` and `hq.client.erosionAudit(...)`, displaying stripped code hunks, `omitted_files` warnings, frame-breaker mismatches, and structural complexity delta right where human reviewers make decisions!
     2. Pin `expectedWorkspacePubkeyHex` from `hq.client.fetchSigningKey()` inside `VerificationReceiptCard.tsx:52-66` so Ed25519 verification checks workspace custody identity (not just self-consistency!), and bind the `[b]` / `[l]` keyboard shortcuts advertised in UI!
     3. When an agent merge touched tests/`Cargo.toml`/`package.json` (`test_def_modified`), provide an explicit Owner/human **"Review & Ratify Test/Manifest Change (`test_def_blake3`)"** button instead of leaving it in a permanent `409` dead end!
   - **`merge_api.rs:1083-1091, 1899-1908`**:
     1. In `runMergeTrain(None)` (`:1899`), prefer repos that actually have **`ready_to_land`** entries before falling back to `queued`!
     2. When one entry in a train has an unresolved dissent (`:1083`), skip/mark that entry `blocked`/`skipped` in the train report instead of `409`-aborting healthy non-dissented entries behind it!
2. **Ground Dark Admin/Integration Routes via `SettingsIntegrationsCard.tsx` (Mounted in `SystemLabSurface.tsx`) & Fix Studio Bugs**:
   - Build a clean, compact **`SettingsIntegrationsCard.tsx`** (and mount in `SystemLabSurface.tsx` + link from `KeygateAndPublishCard` / `PricingPage`) wiring the dark SDK/backend routes:
     - **Workspace Budget Cap** (`PUT /budget-cap`) & **Keygate Multi-Provider Sealing** (`anthropic`, `openai`, `zai` API key input + `POST /keygate/reconcile-liability`),
     - **Principal & Invite Revocation** (`POST /principals/{id}/revoke`, `POST /invites/{id}/revoke`),
     - **GitHub App, Linear Sync, Outbox Reconcile (`GET /outbox`, `POST /outbox/reconcile`), Cloud Sandbox Config (`GET/PUT /cloud/config`), & Self-Serve Stripe Credits (`POST /billing/checkout-session`, updating `PricingPage.tsx:269`!)**.
   - **Fix Studio Deadlocks & Bugs**:
     - `MoldableViewRenderer.tsx:390, 414-435`: Wait for `hq.queriesReady()` before setting `bootstrapped = true` (eliminating the `'ws_aurora'` pre-auth 401 deadlock!), and allow `steer_run` on public hosts (`main.rs:349` allows it!).
     - `ProgramsStudioCard.tsx:207-229`: On `Resume Durable Replay`, pass the original run's `input` (or omit input override) so `programs_api` never `400`s, and add a **`Sync .sig/programs/*.ts`** button calling `POST /repos/{repo}/sync-programs`!
     - `MultiModelCampaignCard.tsx:52-56`: Fix or remove the broken `custom|gemini-2.5-pro` preset that lacks `argv`, filter out `reference_only` repos, and disable campaign steer on terminal campaigns.
     - `MultiverseWitnessCard.tsx`: Load persisted `GET /witnesses` and `GET /auditions` on mount (so page reload preserves blinded auditions!) and dynamically resolve default `repo_id`/`base_oid`/`candidate_oid` instead of hardcoding `repo_aurora`/`main~1`!
     - `ProveItStudioCard.tsx:448-466`: Never silently substitute `C4ScopeAttenuation` when Z3 is unavailable — report clearly if Z3 solver is absent!
     - `gate_api.rs` / `GateCalibratorCard.tsx`: Sign calibrated gate receipts with the workspace custody signing key (`state.custody_signer`) and persist calibrated gates to `state.store`!
3. **Delete Decoy Route Stubs (`main.rs:263, 395, 754`), Extend `surface_pass.rs` Into `apps/web/src`, & Scrub `docs/UNIFIED-SYSTEM-SYNTHESIS.md`**:
   - Remove the misleading `workspace_bundle_import_disabled_handler` decoys on `/analyze` and `/programs` in `crates/sigd/src/main.rs:263, 395`.
   - Extend `crates/sig-analyze/src/surface_pass.rs` to scan `apps/web/src/**/*.{ts,tsx}` alongside `packages/sdk/src` & `crates/sig-cli/src`, flagging SDK methods with zero callers in both Web UI and CLI as informational/advisory diagnostics while keeping `cargo test -p sig-analyze` `0` errors!
   - Update stale `"10-tool HTTP / 7-tool stdio"` copy in `DeveloperStart.tsx:53` & `docs-content.tsx:421` to match the unified MCP surface, and scrub all leaked emails (`bobb@ember.software`), local paths (`/Users/ember/.gemini/...`), and internal model/wave codenames out of `docs/UNIFIED-SYSTEM-SYNTHESIS.md`!

Commit cleanly and write `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/neon-h3-reviews-settings-and-surface-report.md`!
