# Neon H4 Slipped Founder Visions Report

- **Branch:** `feat/hyphae-transcript-packs-repo-ts-ratify-and-python-sdk`
- **Commit:** `19a935bb3803542d9b7e04f7aced61c6aceb8474` (based at `f1296bd`)
- **Worktree:** `/Users/ember/sig/v2-pool/slot-9`
- **File Cone Compliance:** 100% strict (`12` files changed, zero edits outside the assigned cone)

---

## Summary of 5 Shipped Deliverables

### 1. Curated Transcripts as First-Class Composable Artifacts (`TranscriptPackV1`) — `[WS-XRAY-030]`
- **`crates/sig-cv/src/transcript_pack.rs` & `crates/sig-cv/src/lib.rs`**:
  - Implemented `TranscriptPackV1` (`pack_blake3`, `ws_id`, `parent_pack_blake3`, `slices: Vec<TranscriptSlice>`, `curated_annotations`, `created_by`, `created_at_ms`) and `TranscriptSlice` (`run_id`, inclusive `turn_range: (u32, u32)`, `include_tool_outputs`, `redacted_summary`, verified `capsules: Vec<TurnCapsule>`).
  - Canonical domain-separated BLAKE3 digest (`TRANSCRIPT_PACK_DOMAIN = "sig.v2.transcript-pack.v1"`) verified by `verify_transcript_pack` across both top-level metadata and inner `TurnCapsule` Merkle digests.
  - Higher-order combinators:
    - `splice_packs(...)`: verifies workspace parity, deduplicates overlapping `(run_id, turn_seq)` slices, upgrades `include_tool_outputs`, and rejects conflicting `capsule_blake3` digests at the same `(run_id, turn_seq)`.
    - `fold_pack(...)`: projects packs onto `NormalizedSession` lineage chains and runs `crate::turns::collapse_fold_lineage` to collapse ancestor duplicate turns without multiplying context across repeated folds.
    - `render_adoptable_continuation(...)`: renders a byte-bounded Markdown continuation prompt from a verified pack + hydrated CAS context blocks, folding tool outputs when `include_tool_outputs == false` and preserving UTF-8 char boundaries.
- **`crates/sigd/src/veteran_api.rs`**:
  - Added mountable `veteran_api::router()` exposing existing veteran endpoints plus:
    - `POST /v1/w/{ws}/transcript-packs` (supports **pack**, **splice**, and **fold** modes with automatic `parent_pack_blake3` ancestor chain walking, `EchoScrubber` scrubbing, frustum visibility checks, CAS blob persistence via `put_blob_for_principal`, and immutable `workspace_records` indexing under `transcript_packs`).
    - `GET /v1/w/{ws}/transcript-packs` (frustum-filtered listing).
    - `GET /v1/w/{ws}/transcript-packs/{pack_id}` (`?adopt=1&max_bytes=...` verifies CAS integrity & pack digest, hydrates CAS context blocks, scrubs output, and returns `AdoptableContinuation`).
- **`crates/sig-cli/src/lab_cmd.rs`**:
  - Wired `sig lab veteran pack` (`--run`, `--slice RUN:START..END`, `--include-tool-outputs`, `--summary`, `--note`, `--parent-pack`), `sig lab veteran splice` (with `--fold`), and `sig lab veteran adopt` (`--max-bytes`, `--json`).
  - Also wired `"store_faults" | "store" | "sqlite"` into `sig lab sim sweep --local`.

### 2. Relative `.sig/lib/*.ts` Module Bundling (`crates/sig-programs/src/compiler.rs`)
- Added `ProgramCompileError` and `compile_program_with_modules(entry_path, entry_source, modules)` while keeping `compile_program` 100% backward compatible:
  - Normalizes and confines every module path strictly inside `.sig/{programs,lib}/**/*.ts`.
  - Validates all non-type-only value imports/re-exports **before** `oxc::transformer::Transformer` runs (closing a TypeScript unused-import elision bypass on forbidden `npm:`, `node:`, `http:`, `https:`, bare package, or `..` escape imports!), while still allowing `import type` erasure.
  - Detects import cycles via 3-color DFS (`ProgramCompileError::ImportCycle`), enforces the combined `256 KiB` transitive source ceiling (`ProgramCompileError::SizeLimitExceeded`), topologically compiles each dependency into an isolated lexical factory (`const __sig_mod_i = (function() { ... return { ... }; })();`) supporting named/aliased/default/namespace imports and re-exports without cross-module variable collisions, and hashes the full transitive module closure into `CompiledProgram::source_blake3`.
  - Verified live QuickJS execution (`evaluate_policy_program`) over multi-module `.sig/programs/*.ts` + `.sig/lib/*.ts` bundles.

### 3. Real `SimSqlite` Store Fault-Injection Suite (`crates/sig-sim/src/suites.rs`)
- Added `BuiltinSuiteKind::StoreFaults` (and included it in `BuiltinSuiteKind::All`) and `StoreFaultMutant` (`None`, `TornCommitOnIoFault`, `SeqGapAfterBusyRetry`).
- `execute_store_faults_universe` exercises `SimSqlite::open_in_memory(&u.seed)` (`PRAGMA reverse_unordered_selects` + `PRAGMA foreign_keys = ON`), `SimSqlite::with_tx` deterministic `SQLITE_BUSY` retry loops, mid-transaction `SQLITE_IOERR` rollback atomicity, idempotent `op_id` deduplication, gap-free `1..=N` `seq` contiguity, and zero-drift account conservation.
- Verified both planted mutants fail closed, shrink `ChoiceTape` into deterministic `ReproReceipt`s, replay cleanly via `MultiverseRunner::replay_receipt`, and pass against the gold implementation.

### 4. Physical Hardware, Battery & ZFS-ARC Guards (`crates/sig-cli/src/worker.rs`)
- Added zero-extra-crate admission guards to both `sig worker once` (`run-once`) and `sig worker daemon`, configurable via `--ignore-host-health`, `--min-free-mb` (default `2048`), and `--min-battery-pct` (default `30`):
  - **macOS**: parses `/usr/bin/pmset -g batt` and pauses job leasing on `Battery Power` below `--min-battery-pct` (always allowing `AC Power` and desktop Macs without batteries).
  - **Linux (including ZFS `hbox`)**: parses `/proc/meminfo` (`MemAvailable`, with `MemFree + Buffers + Cached` fallback) **plus** `/proc/spl/kstat/zfs/arcstats` (`size.saturating_sub(c_min)` reclaimable ZFS ARC) and pauses leasing whenever effective available headroom drops below `--min-free-mb`.
- In daemon mode, pausing drops the concurrency permit, logs once per transition, continues reaping in-flight `JoinSet` jobs and listening for `SIGTERM`/`SIGINT`, and resumes automatically when power or memory recovers.

### 5. Publishable Zero-Dependency `packages/sdk-python` (`superintelligent-sdk` / `sig_sdk`)
- Created:
  - `packages/sdk-python/pyproject.toml` (`name = "superintelligent-sdk"`, `requires-python = ">=3.10"`, `dependencies = []`)
  - `packages/sdk-python/sig_sdk/__init__.py`
  - `packages/sdk-python/sig_sdk/client.py` (`StoredProfile`, `SigApiError`, typed dataclasses, and `SigWorkspaceClient` covering snapshot/events/commands, threads/messages/steers/cuts, claims/tasks/runs/veterans/capsules, `.ts` programs & Moldable Views, `TranscriptPack` pack/splice/fold/list/get/adopt, and merges)
  - `packages/sdk-python/tests/test_client.py` (real `ThreadingHTTPServer` mock-server tests exercising every route family, `StoredProfile.load`, auth headers, and structured HTTP `401`/`404` `SigApiError` handling)
  - `packages/sdk-python/README.md`

---

## Verification Results

### Local macOS (Python only — zero local `cargo`/`rustc` runs)
- `python3 -m unittest discover -s packages/sdk-python/tests -v`: **4 passed, 0 failed** (`0.534s`).

### Remote Linux `bb2` (`SWARM_MEM_MAX=14G swarm-build`, `TMPDIR=/home/build/tmp`)
- `cargo test -p sig-cv --locked -- --test-threads=1`: **32 unit tests passed + 25 integration tests passed** (`1` env-gated `real_session_logs_parse` ignored; `0` failed). *(Note: running `sig-cv` with default 32 parallel threads occasionally tripped pre-existing wall-clock assertion `assumptions.rs:317` `<2ms` under shared box load; `--test-threads=1` ran all 32 unit tests cleanly in `0.36s`.)*
- `cargo test -p sig-programs --locked`: **13 unit tests passed + 16 integration tests (`program_teeth`) passed** (`0` failed).
- `cargo test -p sig-sim --locked`: **2 new `StoreFaults` unit tests passed + 8 `dogfood_multiverse` tests passed** (`0` failed).
- `cargo test -p sig-cli --bin sig --locked -- worker`: **3 passed, 0 failed** (including `host_health_guards_parse_macos_battery_and_linux_meminfo_plus_zfs_arc`).
- `cargo test -p sig-cli --bin sig --locked -- lab_cmd`: **1 passed, 0 failed** (`parses_transcript_slice_specs_and_veteran_pack_splice_adopt_cli`).
- `cargo test -p sigd --bin sigd --locked -- veteran_api::tests`: **3 passed, 0 failed** (including live Axum HTTP `transcript_pack_router_pack_splice_fold_adopt_and_tenant_isolation`).
- `cargo test -p sigd --locked --test e2e_veteran_continuity`: **3 passed, 0 failed**.
- `cargo check -p sig-cli -p sigd --locked`: **0 errors, 0 warnings in touched files**.
- Remote cleanup: deleted `20G` `/home/build/sig-neon-h4` on `bb2` (`CLEANED_BB2_OK`).

---

## Integrator Notes (Outside Assigned Strict File Cone)
1. **`crates/sigd/src/main.rs`** (intentionally untouched to avoid merge conflicts with sibling lanes): replace the 3 inline `veteran_api::*` `.route(...)` calls with `.merge(veteran_api::router())` (or pass `veteran_api::router()` alongside `identity_api::router()`) to mount `/v1/w/{ws}/transcript-packs` and `/v1/w/{ws}/transcript-packs/{pack_id}` on the live server binary, and remove the `#[allow(dead_code)]` markers in `crates/sigd/src/veteran_api.rs`.
2. **`crates/sigd/src/multiverse_witness_api.rs`** (outside file cone): `"all"` already runs `StoreFaults` automatically via `BuiltinSuiteKind::All`; add `"store_faults" | "store" => Ok((BuiltinSuiteKind::StoreFaults, "store_faults"))` in `parse_suite_kind` / `is_explicit_builtin_suite` when wiring direct HTTP selection of `suite: "store_faults"`.
3. **`crates/sig-programs/src/lib.rs`** (outside file cone): optionally re-export `compile_program_with_modules` and `ProgramCompileError` at crate root alongside `sig_programs::compiler::*`.
