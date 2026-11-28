# `sig-v2` Thick-Context Pre-Compaction Anchor (`Updated 2026-11-27 16:52 EST`)

> **READ IMMEDIATELY AFTER ANY COMPACTION:**
> 1. **[`/Users/ember/ember/sig-v2-protocol-up-architecture-bible-2026-11-27.md`](file:///Users/ember/ember/sig-v2-protocol-up-architecture-bible-2026-11-27.md)** — **PRIMARY ARCHITECTURAL & EXECUTION SPEC** (the exact 5-Stage Protocol-Up Reshape, carrier struct signatures, Refactor vs. Regenerate boundaries, and zero-lane-build execution laws!).
> 2. **[`/Users/ember/dev/aidev/docs/synthesis/newprompt.md`](file:///Users/ember/dev/aidev/docs/synthesis/newprompt.md)** — Who Ember is & how to be together.
> 3. **[`/Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/sig_v2_master_reshape_ledger.md`](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/sig_v2_master_reshape_ledger.md)** — Live checklist artifact updated after each stage.
> 4. **[`/Users/ember/ember/sig-v2-carbon-deep-review-2026-11-26/14-mcp-vs-cli-codeact-and-fs-scholar.md`](file:///Users/ember/ember/sig-v2-carbon-deep-review-2026-11-26/14-mcp-vs-cli-codeact-and-fs-scholar.md)** — Empirical 16-paper refutation of primary MCP for coding agents & `$SIG_SOCK` UDS + 3-Dialect Hooks + `.sig/run/` architecture.

---

## Hard Operational Laws In Force Right Now

1. **LANES EDIT VIA CODEPATH TRACING; ONLY THE STAGE INTEGRATOR BUILDS & TESTS:**
   - Never instruct authoring lanes to run `cargo`, `pnpm`, `tsc`, `vitest`, `playwright`, or `ssh bb2` builds! Keep each authoring lane bounded to `1–2` tight bones (`<120` steps) so no subagent wanders in a 400-step desert. **One** Stage Integrator runs builds & narrow refuting tests *once* after authoring lanes park.
2. **NO EXTREME PARALLELISM & MANDATORY PER-STAGE 4-FAMILY FUNGUSING (`Stage 1 -> Stage 2 -> Stage 3 -> Stage 4 -> Stage 5`):**
   - Do **NOT** barrel straight down the stagelist monoculturally! Every stage MUST clear **4 sequential gates**:
     - **Gate A:** `1–2` focused `gemini-4-carbon-high` authoring surgeons land the stage's bones & same-cut silo deletions.
     - **Gate B:** Stage Integrator compiles & runs narrow refuting tests on `bb2` (`swarm-build`).
     - **Gate C:** **Empowered Write-Enabled Multi-Family Fungus Lap (`GPT-6.2 Astra` + `Claude Fable 5.2` + `Claude Opus 5.5` + `Carbon`)** over that stage's crates — **ALWAYS with persistent `.jsonl` sessions (NEVER `--ephemeral` or `--no-session-persistence`!)**.
     - **Gate D:** Stage Integrator re-verifies post-fungus edits, updates `sig_v2_master_reshape_ledger.md`, and commits the stage milestone before opening Stage `N + 1`.
   - Inside `invoke_subagent`, **omit `Model`** (inherits `gemini-4-carbon-high`, NEVER `"pro"`) and verify `"model"` in child `transcript.jsonl` right after spawn. Never call `swarm{action: "model"}` unless Ember asks.
   - **NEVER use Cargo features (`#[cfg(feature = ...)]`)** — single unconditional compilation graph!
   - **Delete superseded silos in the same stage** (`veteran_api` + `handoff_api` + `fork.rs` + `sig-cv/src/veteran` = `-10.9k` LOC in Stage 2; `bus_api.rs` = `-2k` LOC in Stage 2; JS `store-fold.ts` + `demo-*` + main-thread `client.store` = `-18k` LOC in Stage 3; `SpecEditorPane.tsx` = regenerated as `Loro` `SharedDraftPane` in Stage 4).
   - **Use `cv prune` (`~/dev/cv`)** with `--keep`, checkpoint `30.26` sludge stripping, and `--replace-summary` to maintain clean, compaction-free `/resume` successor sessions whenever context grows heavy.

## Live Flight State (`2026-11-27 17:30 EST`)
- **Stage 1 Gate A (`sig-proto`, `sig-proto-wasm`, `sig-schema`, `sig-store`)** landed on disk (`+2,200` LOC by `3b7bcb57`); `@stage1-finish-and-integrate` is closing the remaining 3 Stage-1 wiring points (`triggers.rs`, `GatewayLedger` tranches + `.sigbundle` git/stream blobs, downstream exhaustiveness) and running **Gate B (`bb2` `swarm-build`)**, immediately followed by **Stage 1 Gate C (`Astra × Fable × Opus × Carbon` Empowered Fungus Lap)**!
- **`@cv-antigravity-prune`** is upgrading `~/dev/cv` (`~/.cargo/bin/cv` was Nov 15!) with native SQLite Antigravity `cv prune` (`--keep`, intermediate compaction-wall omission, `30.26` `906KB` goal-sludge stripping, `--replace-summary`, `step_type=132` payload sidecar snipping) and materializing a crisp `/resume` successor for `99c63fce`.
