# Neon Hyphae Builder H4: Build 5 Slipped Founder Visions (`TranscriptPack` Curated Artifacts, `.sig/lib/*.ts` Bundler, Real `SimSqlite` DST, `sig worker` Hardware Guards, & `packages/sdk-python`)

You are a write-enabled `gemini-4-neon-xhigh` systems engineer working in isolated git worktree `/Users/ember/sig/v2-pool/slot-9` on branch `feat/hyphae-transcript-packs-repo-ts-ratify-and-python-sdk` (based at `f1296bd`).

## Hard Rules (`GEMINI.md` & `~/swarm/RULES.md`)
- **Strict File Cone (touch ONLY these files so sibling lanes merge with 0 conflicts!):**
  - `crates/sig-cv/src/{lib.rs,transcript_pack.rs}` (new `transcript_pack.rs`)
  - `crates/sigd/src/veteran_api.rs`
  - `crates/sig-cli/src/{lab_cmd.rs,worker.rs}`
  - `crates/sig-programs/src/compiler.rs`
  - `crates/sig-sim/src/suites.rs`
  - `packages/sdk-python/**` (new zero-bloat Python 3.11+ SDK package: `pyproject.toml`, `sig_sdk/__init__.py`, `sig_sdk/client.py`, `tests/test_client.py`, `README.md`)
- **NEVER run `cargo` or `rustc` on macOS!** Run `python3 -m unittest discover -s packages/sdk-python/tests` locally, sync to `bb2:/home/build/sig-neon-h4` (`TMPDIR=/home/build/tmp`, `SWARM_MEM_MAX=14G swarm-build`), run `cargo test -p sig-cv --locked && cargo test -p sig-programs --locked && cargo test -p sig-sim --locked && cargo test -p sig-cli --bin sig --locked -- worker && cargo test -p sigd --locked --test e2e_veteran_continuity`, delete `/home/build/sig-neon-h4`, and commit cleanly (`0` model/swarm codenames, `#tooth`, or `Co-Authored-By:`).

## Mission: Turn 5 Slipped Founder Visions Into Clean, General, Reality-Tested Code
Read `/Users/ember/sig/sig-v2-docs/2026-11-25-vision-slippage-and-reality-audit.md` (Part 1: items 1.1, 1.3, 1.7, 1.8 & Part 4) first!

1. **Curated Transcripts as First-Class Composable Artifacts (`crates/sig-cv/src/transcript_pack.rs`, `veteran_api.rs`, `lab_cmd.rs`) — `[WS-XRAY-030]`**:
   - *"Curated-transcripts-as-first-class-artifacts — they are 100× richer than a brief and allow for higher-order functions and coordinations (`pack`, `splice`, `fold`, `adopt`)."*
   - Build `crates/sig-cv/src/transcript_pack.rs`:
     - Defines `TranscriptPackV1` (`pack_blake3`, `ws_id`, `parent_pack_blake3: Option<String>` for fold-lineage deduplication!, `slices: Vec<TranscriptSlice>` selecting exact `(run_id, turn_range, include_tool_outputs, redacted_summary)` over `TurnCapsule`s, `curated_annotations`, `created_by`, `created_at_ms`), canonical domain-separated BLAKE3 digest (`"sig.v2.transcript-pack.v1"`), `splice_packs(...)`, `fold_pack(...)` (collapsing ancestor duplicate turns via `collapse_fold_lineage`!), and `render_adoptable_continuation(...)`!
     - Expose `POST /v1/w/{ws}/transcript-packs`, `GET /v1/w/{ws}/transcript-packs`, and `GET /v1/w/{ws}/transcript-packs/{pack_id}` on `veteran_api::router()` (auto-mounted in `sigd`!) storing verified packs in CAS + `workspace_records`, AND wire `sig lab veteran pack` / `splice` / `adopt` in `crates/sig-cli/src/lab_cmd.rs`!
2. **Relative `.sig/lib/*.ts` Module Bundling in `crates/sig-programs/src/compiler.rs:212-226`**:
   - Currently `compiler.rs:212` rejects ALL `ImportDeclaration`s!
   - Add `compile_program_with_modules(entry_path: &str, entry_source: &str, modules: &BTreeMap<String, String>) -> Result<CompiledProgram, ProgramCompileError>`: resolves relative imports (`./foo`, `../lib/bar.ts`) strictly within `.sig/{programs,lib}/**/*.ts` from the immutable `modules` map, detects import cycles, topologically orders modules, strips `export`/`import` syntax cleanly via `oxc`, enforces the combined `256 KiB` ceiling, and hashes the full transitive module closure into `source_blake3` — while still hard-rejecting any external `npm:`, `http:`, `node:`, or `..` escape imports!
3. **Wire Dark `SimSqlite` Into Real Store Fault-Injection Suites (`crates/sig-sim/src/suites.rs`)**:
   - Currently `SimSqlite` (`crates/sig-sim/src/faults.rs:130`) has `0` callers in `suites.rs`! Wire a real `BuiltinSuiteKind::StoreFaults` (included in `BuiltinSuiteKind::All`) exercising `SimSqlite` deterministic `SQLITE_BUSY` / I/O fault schedules + seeded state-transition invariants (`seq` contiguity, conservation, no torn commits) with shrinkable `SimSeed` reproduction!
4. **Physical Hardware, Battery & ZFS-ARC Guards in `crates/sig-cli/src/worker.rs`**:
   - Add lightweight, zero-extra-crate host admission guards before `sig worker` leases a heavy build job (bypassable via `--ignore-host-health`):
     - **macOS**: check `pmset -g batt` — pause job leasing if running on `Battery Power` below `30%`!
     - **Linux (including ZFS `hbox`)**: parse `/proc/meminfo` (`MemAvailable`) **plus** `/proc/spl/kstat/zfs/arcstats` (`size` - `c_min` reclaimable ZFS ARC!) so ZFS ARC cache is counted as available headroom, pausing job leasing when available RAM drops below configurable floor (`--min-free-mb`, default `2048`)!
5. **Ship Publishable `packages/sdk-python` (`pyproject.toml` + `sig_sdk`) for PyPI**:
   - Create `packages/sdk-python/pyproject.toml` (`name = "superintelligent-sdk"`, Python `>=3.10`, zero required third-party runtime deps so any Python ML/research agent imports `sig_sdk` immediately!), typed dataclasses & `SigWorkspaceClient` covering workspace snapshot/events, threads/messages/steers/cuts, claims/tasks/runs, `.ts` programs & Moldable Views, `TranscriptPack` pack/adopt, and merges, backed by real `unittest` HTTP mock-server tests in `packages/sdk-python/tests/test_client.py`!

Verify all Python + `bb2` Rust tests, commit cleanly, and write `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/neon-h4-slipped-visions-report.md`!
