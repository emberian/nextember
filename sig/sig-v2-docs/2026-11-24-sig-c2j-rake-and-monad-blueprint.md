# Come-to-Jesus Audit: 6-Shard Neon Rake, De-LARP Purge & The Non-Totalizing Monad

> [!IMPORTANT]
> **Status at `2026-11-24T13:12-05:00`:** All 6 `gemini-4-neon-xhigh` rakers completed (`335 KB` of line-grounded findings in `scratch/neon-rake/neon-{1..6}-*.out.md`). Vesper also pushed Alif's legibility snapshot (`origin/vesper/demo-ui @ 9b71258d`, live as web-only `demo-2026.11.24.3-ui1`). Four expansive `gemini-4-carbon-high` builder/architect lanes are now executing in parallel across isolated worktrees (`slot-{2,3,4,5}`) to purge leaked jargon/PII, delete dead twins, fix real security/perf bugs, fold Alif's UI cleanly onto `main`, and prototype discussion-first inline live objects.

---

## 1. What the 6 Neon Rakers Actually Found (Signal vs. Theater)

### A. Orphan Crates, Split-Brain Stores & Dead Twins (~22.7 kLOC of Disconnected Weight)
| Subsystem | Reality in Source | Action |
|---|---|---|
| [crates/sig-wasm-rt](file:///Users/ember/sig/sig-v2/crates/sig-wasm-rt/Cargo.toml) (`3,334 LOC` + `wasmtime 49`) | **100% orphan.** Zero workspace crates depend on it; its own `restore_and_branch` doesn't even snapshot Wasm tables or passive segments ([snapshot.rs](file:///Users/ember/sig/sig-v2/crates/sig-wasm-rt/src/snapshot.rs#L887-L1058)). | **Delete** crate & drop `wasmtime`/`Cranelift` build tax until Wasm inline objects are genuinely needed. |
| [crates/sig-pg](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/sqlite.rs) (`4,604 LOC`) + [crates/sig-schema](file:///Users/ember/sig/sig-v2/crates/sig-schema/src/lib.rs) (`1,742 LOC`) vs [crates/sig-store](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs) (`11,625 LOC`) | **Complete store split-brain.** `sigd` never depends on `sig-pg` or `sig-schema`. `sig-pg` implements an incompatible second SQLite store covering only 12/21 commands with zero-entropy token hashing (`blake3("sig_tok_v2:...")` at [decider.rs](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/decider.rs#L1579-L1583)) and full `O(Events)` scans per command. Meanwhile `sig-store/src/schema.rs` still runs string `.replace()` DDL hacks and lacks `sig-schema`'s 5 partial `WHERE` indexes. | **Wire `sig-schema` directly into `sig-store`** as single-source SQLite + PG19 DDL (including all budget columns + partial indexes) and remove the broken `SqliteAuthority` twin. |
| [double_entry.rs](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/double_entry.rs) (`1,155 LOC`) & [stitch.rs](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/stitch.rs) (`277 LOC`) & [WorkSceneCanvas.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/site-home/home/WorkSceneCanvas.tsx) (`587 LOC`) | **100% dead code** — zero production callers (`unified.rs` replaced `double_entry.rs`; `HomePage.tsx` never renders `WorkSceneCanvas`). | **Delete** dead twins in place. |
| `AppState` process-global caches ([state.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L90-L99), [custody_sign.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L652-L732)) | `AppState.claims` (in-memory, used only by `sprint_api`) is split-brain from durable SQLite `fenced_claims` (`core_api`/`mcp_http`); `AppState.release_gate` is never read; `keygate.upstreams` is lost on `sigd` restart. | **Unify** onto per-workspace durable state inside `AppState` and persist `keygate` provider upstreams. |

### B. Real Security, Custody & Correctness Bugs Caught by the Rake
1. **Missing Server-Side `SIG_PUBLIC_HOST=1` Enforcement & `*.localhost` Auth Bypass ([main.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/main.rs#L452), [state.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L250)):**
   - `HostCapabilities` only hid UI buttons; `sigd` relied entirely on external Caddy rules to block `/campaigns`, `/programs`, `/repos/import`, `/merges/run-train`, `/gates/calibrate`, `/multiverse/sweep`, etc., and `is_loopback_origin` matched `.ends_with(".localhost")` (`*.preview.localhost`!) alongside `CorsLayer::permissive()`.
2. **Merge Custody, Two-Party & Push-Jail Holes:**
   - **`.sigbundle` Receipt Laundering ([portability.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs#L875-L882)):** `import_workspace` stripped foreign/missing signatures and re-signed untrusted imported `MergeReceipt`s with the host's live Ed25519 custody key.
   - **Unsigned `updated_seq` ([custody_sign.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L550)) & Unchecked `FinalizeMerge` ([store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2860-L2926)):** Any member/agent could transition `Rejected -> Landed` or regress `Landed -> Queued`; `derive_merge_verification_status` stamped `VerificationPassed` even when `test_def_modified: true` or `passed == 0` ([store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6333-L6386)).
   - **Scope-Claim Defeat ([claims.rs](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/claims.rs#L636), [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L1503)):** `"/"` normalized to `vec![]` (`scope_globs_overlap("/", "**") == false`), and `sig_claim_scope` caught `ScopeConflict` and retried with `Vec::new()` (empty globs!), silently defeating conflict fencing.
   - **Chained-Symlink Escape in Push Jail ([jail.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs#L399-L453)) & `ZERO_OID_HEX` in Outbox ([outbox.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L362)).**
3. **Keygate Spend Bypass, Secret Scrubber Leak & Sandbox Fork Storm:**
   - **Client `X-Sig-Worst-Case-Nd: 1` Bypass ([gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L1157), [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L837)):** Client header overrode server `TariffBook` down to `1 nd`, and `settle_clamped` clamped real token spend to `1 nd`; `state.keygate` was also global across workspaces.
   - **Raw Secret Leak in `EchoScrubber` ([scrubber.rs](file:///Users/ember/sig/sig-v2/crates/sig-stream/src/scrubber.rs#L787)):** When `scrub_json_value` missed a secret (`changed == false`) and `raw_checked` caught it, line 787 returned `serde_json::to_string(&parsed)` (unscrubbed!) instead of `raw_checked`.
   - **500 forks/sec RSS Sampler ([sandbox.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/sandbox.rs#L450-L470)):** Spawned `/bin/ps -A` every 2ms per sandboxed run.
   - **Fake Repo Verification Stamp ([multiverse_witness_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/multiverse_witness_api.rs#L1060-L1108)):** Passing `repo_id` + `rev_oid` with `"suite": "ledger_pico"` stamped an `Observed` green `ConeVerify` fact onto an untested commit.
4. **SDK & Web Performance / Data-Loss Bugs (Why the UI Felt Sluggish & Janky):**
   - **Permanent WebSocket Event-Gap Data Loss ([client.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/client.ts#L803-L814)):** `applyEvent(20)` bumped `headSeq = 20` *before* `catchUpEvents()` ran, so `GET /events?after=20` permanently skipped events `11..19`; `drive_live_ws` ([core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L777)) also stopped after 1 page of 1,000 events.
   - **60 req/s HTTP Self-DDoS ([workspace-context.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/state/workspace-context.tsx#L629-L708), [VeteranContinuityCard.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/VeteranContinuityCard.tsx#L115)):** `createEffect`s tracking `runsTick` fired unthrottled `GET /budget-cap`, `GET /turns`, and `GET /veterans` 60 times/sec during streaming.
   - **60Hz Swimlane DOM Destruction & Lane Teleportation ([SwimlaneLoomSurface.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/SwimlaneLoomSurface.tsx#L505)):** Rebuilt every lane DOM node 60x/sec (stealing input focus) and sorted lanes by `updated_seq` instead of `created_seq`.
   - **WAN Co-Steering Hook Drops ([hooks.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/hooks.rs#L9-L78), [mcp.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/mcp.rs#L313)):** `150ms` timeout + full `/snapshot` fetch dropped steers over WAN TLS 1.3; `drain_steers(None)` omitted `ack=1` causing infinite steer redelivery.

### C. Leaked Internal Jargon, PII & Workshop LARP Being Purged
- **PII / Internal Infra / Model Codenames (zero-tolerance purge across Rust, TS, Docs & Tests):**
  - `bobb@ember.software` & `tokeman` / `SIG_TOKEMAN_CLAUDE_ACCOUNT` hardcoded in [campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L1407-L1433) and [pricing.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/pricing.rs#L62)
  - `hbox`, `wk_hbox_24c`, `ember-macbook`, `"Ember's fleet"` in [CoordinationStory.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/site-home/home/CoordinationStory.tsx#L41-L59), [demo-engine.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/demo-engine.ts#L232-L250), [seed.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/seed.ts#L78-L95), and [proofs/README.md](file:///Users/ember/sig/sig-v2/proofs/README.md)
  - `gpt-6.2-astra`, `claude-fable-5-2`, `claude-opus-5-5`, `gemini-4-carbon-high`, `gemini-4-neon`, `02-codex-astra-*`, `Wave 4`, `shikka`, `landd`, `astra_blindspot_teeth.rs`, `tooth_shikka_primitives.rs`
- **Formalist / Sci-Fi LARP Renamed to Plain Engineering Nouns:**
  - `First-Person Eclosion` / `Veteran Eclosion` $\rightarrow$ **Session Handoff / Resume Pack**
  - `C4ScopeAttenuation` / `c4_law` / `sheaf_usable` UI copy $\rightarrow$ **Scope Constraint / Glob Subset Check**
  - `CapabilityFrustum` / `FogOfWar` UI & docs $\rightarrow$ **Access Scope**
  - Duplicate 8-card System Lab widgets stripped out of core workflow views (`Overview`, `Agents`, `Discussions`, `Reviews & Merges`) so they live cleanly under `Verify & Lab`.

---

## 2. Aligning the Two Tracks: Link Ventures Demo Today vs. The Real SIG Monad

```mermaid
flowchart LR
  subgraph Demo["Track A: Immediate Link Ventures Live Demo"]
    D1["Persistent Discussions + Co-Steering (WAN Hook 1.5s + Hosted 10-Tool MCP)"]
    D2["BYO Harness (cli.superintelligent.group + Claude/Codex/AGY/GLM-5.3 Residents)"]
    D3["Governed Repo Merge + Ed25519 Receipt + Live NanoUsd Meter"]
    D1 --> D2 --> D3
  end
  subgraph Monad["Track B: The Non-Totalizing Monad (Post-Demo Substrate)"]
    M1["delta.dev-Style Shared Threads as Primary Door (Kills Silo / Black-Cloud Debt)"]
    M2["Inline Live Program Objects (TypeSwarm: Metered Compute & Rich Interactive Blocks)"]
    M3["Capability-Factored State (Multi-Locus Provenance + 3-Valued Epistemics)"]
    M1 --> M2 --> M3
  end
  D1 -. "evolves directly into" .-> M1
  D2 -. "spawns inline" .-> M2
  D3 -. "grounds" .-> M3
```

### Why Existing Paradigms Get Rejected — and What the Monad Actually Is
- **Cursor / Zed** trap reasoning inside one human's local editor tab, maximizing what Caballero-Espinosa et al. (`arXiv:2209.10671`) diagnose as *Organizational Silo*, *Lone Wolf*, and *Black Cloud* social debt.
- **GitHub / GitLab** only enter *after* 4,000 lines of agent code have calcified into a PR diff divorced from the steering trajectory that produced it.
- **Totalizing Swarm Orchestrators (Orca / SIG v1)** wrap frontier models in rigid supervisor loops that lobotomize model agency — making the harness *worse than raw Claude Code, Codex, or Carbon*.
- **The Non-Totalizing Synthesis (`delta.dev` $\times$ `TypeSwarm` $\times$ Multi-Locus Capability Objects):**
  1. **Discussions Are the Persistent Door (`delta.dev`):** Humans and BYO harnesses meet inside shared, commit-anchored threads — never forced out of their native CLI/editor, never losing causal context.
  2. **Inline Live Rich Objects (`TypeSwarm`):** Any message or spec block in a thread can embed/spawn a **live, capability-scoped program object** (a live diff + mid-flight steer card, a NanoUsd-capped micro-program over `sig-programs`, a live verification gate, or a two-party decision block) — giving a Notion-like fluid feel where scarce model compute is explicitly budgeted and observable inline.
  3. **Capability-Factored Objects & Honest 3-Valued Epistemics:** Every inline object carries `(state_digest, access_scope, budget_cap_nd, causal_parents)` and honest Belnap/Kleene 3-valued status (`Verified | Unverified/Pending | Refuted` — never laundering untested commits as green, and keeping heavy SMT/absence proofs strictly opt-in rather than taxing every write).

---

## 3. Active 4-Lane Carbon Swarm (`gemini-4-carbon-high`)

| Lane | Worktree & Build Host | Disjoint Ownership | Deliverables |
|---|---|---|---|
| **Lane 1: Edge, MCP, CLI & Scrubber Hardening** | `slot-4` (`bb2`) | `sigd/{main,state,core_api,mcp_http,sandbox,campaign_api,pricing,sprint_api,navi_api,multiverse_witness_api,discussions_api,veteran_api,programs_api,gate_api}.rs`, `sig-cli`, `sig-stream` | Server-side `SIG_PUBLIC_HOST=1` middleware + spend cap, exact `localhost` origin check, WAN `hooks.rs` (`1.5s` + `/inbox`), `EchoScrubber` raw-secret fix, sandbox RSS fix, MCP claim conflict + producer auth fixes, `tokeman`/PII purge. |
| **Lane 2: Store Unification, Custody & Keygate Integrity** | `slot-2` (`hbox` `/othersys/lanes`) | `sig-proto`, `sig-schema`, `sig-store`, `sig-pg`, `sig-vcs`, `sig-ledger`, `sig-intentions`, `sig-exec`, `sigd/{custody_sign,outbox,publish_keygate_api,merge_api,intentions_api,prove_api,formal_proofs}.rs`, delete `sig-wasm-rt` | Wire `sig-schema` into `sig-store`, delete orphan `sig-wasm-rt` / `double_entry.rs` / `stitch.rs` / broken `SqliteAuthority` twin, fix `.sigbundle` receipt laundering + `updated_seq` signing + `FinalizeMerge` + symlink push jail + `X-Sig-Worst-Case-Nd` cap bypass + per-workspace `keygate` persistence. |
| **Lane 3: Fold `vesper/demo-ui` + SDK/Web Perf & De-LARP** | `slot-5` (Mac web/Playwright) | `apps/web`, `packages/sdk`, `packages/sim`, `proofs/*.md` | Clean merge of `origin/vesper/demo-ui` (`alif/v2-legibility-wip`) onto `fd0bee78`, `public-host.ts` wired to `hq.isPublicHost()`, fix WS event-gap loss + 60 req/s HTTP storm + 60Hz swimlane DOM recreation + shell quoting, 100% purge of leaked model/host/LARP strings. |
| **Lane 4: Discussion-First Monad & Inline Live Objects** | `slot-3` (Mac + `~/dev/{obend,breadstuffs}`) | `InlineThreadObjects.tsx` + `~/paperbin/2209.10671*` + `docs/architecture/non-totalizing-monad.md` | Source-grounded synthesis of `obend` + `breadstuffs` + `2209.10671` + `TypeSwarm`, plus working `InlineThreadObjects` (`/spawn`, inline run/diff/program/decision live blocks in Discussions threads) ready to snap into `ThreadsSpecsSurface.tsx`. |
