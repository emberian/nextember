# `sig-v2` Total-Recall & Cross-Family Anti-Myopia Convergence (`origin/main` @ `d978f92`)

**Date:** `2026-11-25`
**Commits Landed on `origin/main`:** `c2fee25` -> `27f7899` -> `07e319c` -> `d978f92`

## 1. What Landed Across the Shared-Tree Convergence

1. **Core Custody, AST/Doc 3-Way Merge, DST (`Elle`) & Analyzer Gates (`c2fee25`):**
   - Unified glob matching onto `sig_proto::glob::path_matches_glob(glob, path)` across ledger claims and run tokens; V2 signed mesh completion envelopes + Owner-only verified-sandbox enrollment; Keygate multi-credential pool failover + pinned `EgressClient` SSRF protection + `public_host_mode` host-key isolation; unified `HarnessLaunchSpec`.
   - Keyed `DefKey` 3-way AST merge in `sig_vcs::conflict_algebra` + `diff3` `text_merge` + `crdt_snapshot_blake3` CAS revision chains (`doc_revisions`); `CuttleFsFence` SQLite I/O fencing; `origin_seq` indexed cut/fork history (`O(1)` lookup replacing full event-log replay); `.sigbundle` unauthenticated publication receipt demotion.
   - `SimSqlite::fork_snapshot` + opt-in commit-boundary `SQLITE_BUSY` + Adya/Kingsbury `Elle` (`G0`/`G1c`/`G2`) serializability cycle detector; `obs_trim` multibyte-safe JSON/log trimmer (`245 KiB -> <15 KiB`); `$0` Diary-vs-Ledger `Divergence` tattle detector; move-aware trajectory `blame`; `SessionAt`/`TaskSeqAt` ATMS staleness atoms.
   - Executable `live_probe` AST restarts (`CoexistWithForwardingAdapter`, `MechanicalRenameCascade`, `AppendDefaultArgument`), persistent `SCIP` + dynamic coverage ($G_S \times G_D$) graph, `<5ms` Lean 4 vacuity scanner + `R=1` tactic repair, Slack HMAC-SHA256 & Discord Ed25519 `CaMeL`-quarantined inbound facets, and carved `store/*`, `debiased_diff/*`, `sql_privilege_pass/*`, and `surface_pass/*` (`axum_routes.rs` sub-router resolver).

2. **`.ts` `ProgramHost` Parity, Stdlib Workflows, WebAuthn Security & `sigd` Modularization (`27f7899`):**
   - Full `CodeMirror`/`TraceMirror` workflow parity (shared with `MoldableView`), durable `ProgramHost::record_tattle` across `onEvent` triggers / async runs / MCP, ratified `.sig/programs/*.ts` `closure_blake3` pin enforcement, `.sig/lib/*.ts` module bundling across workflows and views, and `schedule:hourly|idle` `.ts` janitors.
   - Added `proving-reviewer.ts` (differential repro witness synthesis), `linear-agent-session.ts`, and registered `workspace-sprint.ts` (`Promise.all` disjoint tasks); routed `/campaigns` onto `builder-reviewer-loop.ts` (with Postgres journal resume) and `/auditions` onto `blinded-audition.ts` (`blind: true`), deleting 3 legacy duplicate `.ts` workflows.
   - Added `/v1/w/{ws}/account/*` WebAuthn ES256/EdDSA passkey, SSH key, recovery code, and passkey-presence-gated `SigDischargeV1` endpoints, loopback PKCE CLI login + `HttpOnly; SameSite=Lax` session cookies, Stripe billing portal, `CONWIP` merge-queue backpressure (`429 merge_queue_conwip_full`), inbound GitHub `pull_request*` review sync, floating repo-image worlds & monotonic watermarks, and multiplexed WebSocket HMR preview tunnels.
   - Carved `mcp_http/*`, `step_runner/*`, `stream_api/*`, `core_api/*`, `mesh_analyze_api/*`, `publish_keygate_api/*`, `outbox/*`, `state/*`, and `compiler/*` (`MONOLITH_CEILINGS` cut from `48` to `21`, zero files `> 2,900` LOC).

3. **`sig` CLI, `@superintelligent/sdk/typeswarm`, & Python SDK Parity (`07e319c`):**
   - Shipped `@superintelligent/sdk/typeswarm` (`NanoUsd`, 6-level `SideEffectClass` lattice, `SessionHandle`, `WorktreeHandle`, `Swarm.map`/`race`/`sendback`, static `worstCase` budget verifier, `skeletonHash`), `account-security.ts`, `transcript-packs.ts`, `-is:fork`/`is:blocking` narrow algebra, 25-tool default MCP parity (`MCP_DEFAULT_TOOL_NAMES`), carved `SigWorkspaceClient` (`client/*`), and expanded Python `sig_sdk` (`17/17` unittest).
   - Added `sig login` (loopback PKCE), `sig doctor` (5-turn hook-whisper uptake), `sig view`, `sig firewall`, `sig sprint`, `sig lab calibrate-rule` (`KNighter` `Exit(sha^) != 0 && Exit(sha) == 0`), `sig worker --share-compute --share-keys` + `2,048 MiB` disk / `HIDIdleTime` admission guards, and pre-completion checkpoint ref push in `sig go` / `sig wrap`.

4. **Web HQ, Inline `TranscriptPack`s, Conflict Resolvers, Public Site Grounding & `DEMO-RUNBOOK.md` (`d978f92`):**
   - Unblocked `/spawn`, `/view`, `/fork`, `/handoff`, `/program`, and `/transcript` in `TerminalComposer`; added `InlineTranscriptCard` (`[WS-XRAY-030]`), `WorkspaceSwitcher`, `AccountSecurityCard`, `AccountOwnerActions`, `MergeConflictResolver`, `SpecConflictBanner`, `CliLoginApproval`, cross-tab `BroadcastChannel` auth sync, and carved `workspace/*` state.
   - Aligned all public site copy, MCP tool counts (`25`), hook latency (`400ms` local / `900ms` remote), and `NanoUsd`/BYOK pricing with live server behavior; upgraded two-browser non-`--dev` `scripts/reality-contact-loop.mjs` and added `docs/DEMO-RUNBOOK.md`.

## 2. Verification Receipts
- **`RUSTFLAGS="-D warnings" cargo check --workspace --all-targets --locked`:** `PASS` (`0` errors, `0` warnings)
- **`sig-analyze` `tooth_sig_analyze` (`12/12`):** `PASS` (`0` monolith, hygiene, tenant-SQL, swallowed-mutation, dead-export, or broken-UI-route errors; `LEGACY_EMPTY_CATCH_CEILINGS = &[]`; `LEGACY_PATH_LEAK_CEILINGS = &[]`)
- **PostgreSQL 19.0 Differential Lockstep (`two_pg19_replicas` + `FORCE RLS`):** `5/5 PASS` (`200/200` bit-identical histories over `5,547` commands + `24/24` concurrent write races)
- **`sigd` Integration Suite & Linux `bwrap` + `strace` Hosted Ladder:** `27/27 PASS`, `e2e_phase_b_caps_and_bootstrap` `14/14 PASS`, `e2e_signed_receipts_and_fenced_release` `1/1 PASS`, `e2e_forge_webhooks_and_quarantine` `6/6 PASS`, `SIG_REQUIRE_LINUX_TRACE=1` hosted ladder `1/1 PASS`
- **TypeScript (`prover` `2/2`, `sdk` `142/142`, `web` `101/101`), Python (`17/17`), Chromium Playwright (`23/23`), & Non-`--dev` Dual-Browser Rehearsal (`9/9`):** `100% PASS` (`0` HTTP/console errors + offline-verified `.sigbundle`).

**Rollout Note:** Deploy `sig` (`sig worker`) and `sigd` together at `d978f92` so mesh workers emit the V2 signed completion envelope.
