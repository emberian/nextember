# Neon Hyphae Builder H3 Report: Reviews Firewall UI, Settings & Integrations, Studio Fixes & `sig-analyze` Web Surface Pass

- **Worktree:** `/Users/ember/sig/v2-pool/slot-8`
- **Branch:** `feat/hyphae-reviews-debiased-ui-settings-and-surface-gate`
- **Base Commit:** `f1296bd`
- **Head Commit:** `2b17d18` (`20` files changed, `+3,835 / -282`, strictly within the authorized file cone)

---

## 1. Reviews, `Debiased-2`, `ΔErosion`, `test_def_blake3` Ratification & Multi-Repo Train

- **[VerificationReceiptCard.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/VerificationReceiptCard.tsx)**
  - Added reusable `SecurityDiffAndErosionDrawer` invoking `hq.client.debiasedDiff(...)` and `hq.client.erosionAudit(...)` directly on merge cards, rendering comment-stripped unified diffs (`debiased_patch.unified_patch`), omitted/comment-only file warnings, frame-breaker contradictions, spec-gaming signals, `ΔErosion` bps + clone delta + Stage-I structural violations, high-complexity (`CC > 10`) functions, and clean upstream caller excerpts.
  - Pinned `expectedWorkspacePubkeyHex` from `hq.client.fetchSigningKey()` (cached per backend/baseUrl/workspace) inside `verifyMergeReceiptOffline(r, expectedWorkspacePubkeyHex)` so browser Ed25519 checks verify workspace custody identity rather than self-consistency alone, surfacing `Ed25519 Key Mismatch` distinctly from malformed/invalid signatures.
  - Bound `[b]` keyboard shortcut in `onKeyDown` to inspect the associated run & scrubber, and disabled `Record Dissent Fact` when empty or busy.
  - Added reusable `RatifyTestDefControl` showing an explicit human **"Review & Ratify Test/Manifest Change (`test_def_blake3`)"** button whenever an entry modifies tests/`Cargo.toml`/`package.json` without a declared `test_def_blake3` (calling `POST /v1/w/{ws}/merges/{entry_id}/ratify-test-def` and catching up workspace events).
- **[MergeTrainSurface.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/MergeTrainSurface.tsx)**
  - Mounted `SecurityDiffAndErosionDrawer` and `RatifyTestDefControl` on `TrainEntryCard` as well so `rejected` entries missing `test_def_blake3` can be reviewed and unlocked cleanly.
  - Bound surface-level `[l]` keyboard shortcut (respecting input focus and card-level `[l]` handlers).
  - Updated `runTrain()` to target distinct repositories that actually have `landable` / `ready_to_land` entries rather than passing `null` indiscriminately.
  - Fixed `Rebase in Agent Worktree` to focus the `'campaigns'` Lab section.
- **[merge_api.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/merge_api.rs)**
  - Updated `run_train_handler` (`repo_id: None`) to prefer repos with `MergeState::ReadyToLand` entries before falling back to `Queued`/`Verifying`.
  - Updated `run_train` so unresolved dissents on individual entries are recorded in `dissent_blocked` / `TrainReport.skipped` (`status: "blocked"`) without `409`-aborting healthy non-dissented entries behind them (preserving durable `ReadyToLand` state so resolving dissent unblocks them cleanly, and still returning `409 Conflict` when an explicit `entry_ids` batch contains only dissent-blocked approved entries).
  - Implemented `ratify_test_def_handler` (`POST /v1/w/{ws}/merges/{entry_id}/ratify-test-def`, human Owner/Member only) to compute `compute_tree_test_def_blake3` from the bare ODB, verify optional expected candidate OID/digest, and re-enqueue with explicit `test_def_blake3` pinned.

---

## 2. Settings & Integrations Surface + Studio Deadlock & Persistence Fixes

- **[SettingsIntegrationsCard.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/SettingsIntegrationsCard.tsx)** (mounted in **[SystemLabSurface.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/SystemLabSurface.tsx)** under the `Settings & Integrations` tab and linked from **[KeygateAndPublishCard.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/KeygateAndPublishCard.tsx)** and **[PricingPage.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/site-home/PricingPage.tsx)**):
  - **Budget & Keygate BYOK:** `GET/PUT /budget-cap`, multi-provider Keygate API key sealing (`anthropic`, `openai`, `zai`, custom via `POST /keygate/providers`), and Owner-only unknown-liability reconciliation via `POST /keygate/reconcile-liability`.
  - **Principals & Invites:** Live principals table with `POST /principals/{id}/revoke` (self-revoke guarded) plus explicit Human/Agent invite minting & `POST /invites/{id}/revoke`.
  - **Forges & Outbox:** `GET/PUT /forges/github-app`, `GET/PUT /forges/linear/config`, `POST /forges/linear/sync-receipt`, `GET /forges/linear/receipts`, and `GET /outbox` + `POST /outbox/reconcile`.
  - **Cloud & Stripe Credits:** `GET/PUT /cloud/config`, `GET/PUT /billing/config`, `POST /billing/checkout-session`, and `GET /billing/sessions`.
  - Updated [PricingPage.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/site-home/PricingPage.tsx) to replace the stale *"Self-serve checkout is not wired"* disclaimer with live links to `?surface=lab&lab=settings`.
- **[KeygateAndPublishCard.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/KeygateAndPublishCard.tsx)**
  - Defaulted `openPr` to `false`, filtered `reference_only` repos out of publishable entries, surfaced refresh errors instead of silent `catch {}`, added clipboard copy feedback, and linked straight to `Settings & Integrations`.
- **[MoldableViewRenderer.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/MoldableViewRenderer.tsx)**
  - Gated view bootstrap on `hq.queriesReady()` and active auth (removing the hardcoded `'ws_aurora'` pre-auth 401 deadlock and resetting bootstrap key on retryable failure).
  - Removed the false `hq.isPublicHost()` block on `steer_run` (permitted by `main.rs:351`).
  - Updated template selection to sync `selectedSlug`/`promoteSlug` and refused silent downgrade when promoting `.sig/views/*.ts` with zero hosted repos.
- **[ProgramsStudioCard.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/ProgramsStudioCard.tsx)**
  - Fixed `Resume Durable Replay` to pass the original run's persisted `input` (or `{}`) instead of the current form inputs, preventing `400 "resume input differs from original run"`.
  - Added **`↻ Sync .sig/programs/*.ts`** calling `POST /v1/w/{ws}/repos/{repo}/sync-programs` and removed hardcoded `'repo_aurora'` / `'p_rowan'` fallbacks.
- **[MultiModelCampaignCard.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/MultiModelCampaignCard.tsx)**
  - Removed the broken `custom|gemini-2.5-pro` preset lacking custom argv, filtered out `reference_only` repositories, and disabled mid-flight steering on terminal campaigns (`ready_for_approval`, `budget_exceeded`, `failed`).
- **[MultiverseWitnessCard.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/MultiverseWitnessCard.tsx)**
  - Loaded persisted `GET /witnesses` and `GET /auditions` on mount/readiness with interactive history selectors so page reloads preserve sealed blinded auditions.
  - Dynamically resolved default `repo_id`, `base_oid`, `candidate_oid`, and repo `test_cmd` instead of hardcoding `repo_aurora`/`main~1`, guarded demo-mode scratch probe repair, and fixed the demo witness CLI hint (`sig witness repro`).
- **[ProveItStudioCard.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/ProveItStudioCard.tsx)**
  - Removed silent `C4ScopeAttenuation` substitution when Z3 is unavailable; clicking a Z3 scenario pill now clearly reports missing Z3 on the host instead of silently executing a different kernel.
- **[gate_api.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/gate_api.rs)** & **[GateCalibratorCard.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/GateCalibratorCard.tsx)**
  - Signed ratified gate calibration receipts with the workspace custody Ed25519 key (`workspace_signing_key`), bound `receipt_blake3` deterministically to the custody signature, persisted ratified gates in `state.store` (`workspace_records/calibrated_gates`), added `GET /v1/w/{ws}/gates`, and displayed persisted custody-signed gates in `GateCalibratorCard.tsx`.
- **[MeshAndAnalyzerCard.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/components/MeshAndAnalyzerCard.tsx)**
  - Filtered/guarded `reference_only` repos, adopted selected repo's `test_cmd` as default command, and added a toggle to view all jobs beyond the first 6.

---

## 3. Decoy Route Removal, `surface_pass.rs` Web Extension & Docs Hygiene

- **[main.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/main.rs)**
  - Deleted the misleading `workspace_bundle_import_disabled_handler` stubs on `POST /v1/w/{ws}/analyze` and `POST /v1/w/{ws}/programs` (retaining `/v1/w/{ws}/bundle/import` to preserve `e2e_phase_b_caps_and_bootstrap` and existing `client.ts` contract).
  - Mounted `POST /v1/w/{ws}/merges/{entry_id}/ratify-test-def`, `GET /v1/w/{ws}/gates`, and Owner-only `POST /v1/w/{ws}/keygate/reconcile-liability`.
- **[surface_pass.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-analyze/src/surface_pass.rs)**
  - Extended `run_surface_pass` to scan `apps/web/src/**/*.{ts,tsx}` (non-test, non-`site-home`) using `oxc_parser`:
    1. Direct web `fetch(...)` and `postWorkspaceJson`/`getWorkspaceJson`/`requestWorkspaceJson` calls are verified against mounted `sigd` routes under `SIG-API-001` (`Error`) and counted as route consumers.
    2. Public `SigWorkspaceClient` HTTP methods with zero transitive callers in `apps/web/src` and zero matching `sig-cli` route consumers emit advisory `SIG-SURFACE-UI-001` (`Info`) diagnostics.
    3. Empty JSX `onClick`/`onSubmit={() => {}}` handlers emit advisory `SIG-SURFACE-UI-001` (`Info`) diagnostics.
  - Added two unit tests covering uncalled SDK method advisories, empty JSX handlers, and unmounted web `fetch` errors.
- **[DeveloperStart.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/site-home/home/DeveloperStart.tsx)** & **[docs-content.tsx](file:///Users/ember/sig/v2-pool/slot-8/apps/web/src/site-home/docs-content.tsx)**
  - Updated all stale `"10-tool HTTP / 7-tool stdio"` copy to reflect the unified 15-tool MCP surface (`MCP 2025-11-25`, 8 KiB reply cap, zero approval tool).
- **[UNIFIED-SYSTEM-SYNTHESIS.md](file:///Users/ember/sig/v2-pool/slot-8/docs/UNIFIED-SYSTEM-SYNTHESIS.md)**
  - Scrubbed all leaked emails (`bobb@ember.software`), local filesystem paths (`/Users/ember/...`, `file:///...`), session UUIDs, machine names, and internal model/wave/swarm codenames (verified 0 matches via `rg`).

---

## 4. Verification Results

| Check | Environment | Result |
|---|---|---|
| `pnpm typecheck` (`sim`, `prover`, `sdk`, `apps/web`) | Local macOS | **PASS** (`0` errors) |
| `pnpm test:unit` (`sim` 7, `prover` 4, `sdk` 67, `apps/web` 47) | Local macOS | **PASS** (`125 / 125` passed) |
| `pnpm -C apps/web build` | Local macOS | **PASS** (Vite bundle built in `2.44s`) |
| `cargo test -p sig-analyze --locked` | `bb2` (`swarm-build`, `14G` cap) | **PASS** (`28` unit + `12` integration incl. full workspace self-analysis, `0` errors / `0` warnings) |
| `cargo check -p sigd --tests --locked` | `bb2` (`swarm-build`, `14G` cap) | **PASS** (`0` errors / `0` warnings) |
| `cargo test -p sigd --locked --bin sigd merge_api` | `bb2` (`swarm-build`, `14G` cap) | **PASS** (`1 / 1` passed) |
| Remote cleanup (`rm -rf /home/build/sig-neon-h3`) | `bb2` | **VERIFIED** (`9.5G` removed; directory absent) |
| File cone & public hygiene audit | Local macOS (`git show --stat`) | **PASS** (`20` files strictly in cone; `0` leaked identifiers/codenames) |
