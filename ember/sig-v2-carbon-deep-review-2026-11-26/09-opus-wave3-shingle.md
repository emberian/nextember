# 09 — Claude Opus 5.5 Wave-3 Shingle Ledger (Worktree Engine, HarnessLaunchSpec, Portability & SIG-* Policy Gate)

All my targeted tests pass, but goals 3 and 5 are only partly done. `.sigbundle` export was silently dropping every Wish, and now carries Wishes, program journals, turn-capsule forks and landing intents with a round-trip test. I fixed an analyzer bug that made real CLI callers look unused, which brought `SIG-ISLAND-001` from 35 to 12. `SIG-TENANT-001` is at 0, but `SIG-ISLAND-001` and `SIG-NOTWIN-001` are not (details in section 2).

## 1. Executive Summary Table

| ID | Category | Exact file:line | Concrete defect & in-place fix | Verification |
|---|---|---|---|---|
| S1 | BUG-FIX | `crates/sig-store/src/portability/records.rs:469` | Export hard-coded `wish_records: BTreeMap::new()`, so every Wish was lost on export even though import could restore them. Now exported. | round-trip test below ✅ |
| S2 | SEAM-CLOSED | `records.rs:142`, `:1088`; `packages/sdk/src/bundle-private-state.ts`; `packages/sdk/src/bundle-replay.ts` | `program_journals`, `turn_capsule_forks` and landing intents (live and quarantined) were dropped by the current export. Only the legacy importer handled them. Now they are exported, validated, rebound on clone and restored, with the quarantine flag kept. The SDK mirrors the fields in the same order, so the private-state hash still matches. | Rust `wishes_journals_forks_and_landing_intents_survive_the_bundle_while_holdouts_stay_sealed` ✅ (re-export is identical; the sealed witness command appears in no bundle file); `private_security_state_is_never_exported_and_never_imported` ✅; SDK bundle vitest 56/56 ✅ |
| S3 | BUG-FIX | `crates/sig-analyze/src/facts/routes_extract.rs:256`, `:280` | The CLI route extractor ignored `ws_url(...)`, `put_json`, `post_json_status` and paths chosen by `if`/`else`. As a result, `PUT /blobs`, `/mcp` ×3, `/runs/{run}/frames`, `/runs/{run}/stream` and `/me/permissions` were reported as unused islands. It now reads every literal in the first argument and takes the HTTP method from the enclosing `.get(`/`.post(`/`.put(`/`.delete(`. | new `cli_url_builders_and_branching_paths_count_as_route_consumers` plus the 3 existing tests ✅; live tree ISLAND 35 → 12 |
| S4 | SEAM-CLOSED | `crates/sig-cli/src/api.rs:516`, `:555` | `post_frames` and `get_stream_bytes` passed a `let path` variable, which the analyzer can't see. Paths are now written directly in the `ws_url(...)` call. | build ✅ |
| S5 | TWIN-DELETED | `crates/sig-store/src/store/typed_programs.rs`, `typed_security.rs` | Both files were tracked in git but never declared as modules, so they never compiled; all 16 functions duplicated `typed_state.rs`. Deleted. | build ✅ |
| S6 | HARDENING / TWIN | `crates/sig-exec/src/sandbox/runner.rs:37`; `crates/sig-cli/src/wrap.rs:612` | `sig wrap` forwarded Ctrl-C by running whatever `kill` binary was first on `PATH`. It now uses a new `interrupt_isolated_process_group`, which sends SIGINT through the same checked path as the existing kill helper. | build ✅ |
| S7 | BUG-FIX | `crates/sig-cli/src/checkout_cmd.rs:102` | `current_patchset_rev` did not compile (`.then_some(())?.and(...)`, E0599). Rewritten as a plain guard. | `worktree_engine` tests 2/2 ✅ |
| S8 | BUG-FIX / TWIN | `crates/sig-cli/src/api.rs:404`; `crates/sig-cli/src/token_cmd.rs:374`; `crates/sig-cli/src/worker/handoff_job.rs:129` | `token_cmd` called a `get_root_json` that has never existed (E0599). Added `SigHttpClient::fetch_biscuit_keyset`. The worker handoff job now uses it too, replacing its own one-off HTTP client for the same fetch. | build ✅ |
| S9 | BUG-FIX | `crates/sig-cli/src/analyze_cmd.rs:35`, `:479` | `sig world lint` (alias `sig code lint`) printed about 4,000 lines of JSON even on a terminal. Added `--json` and a terminal summary: counts per rule, every error, and at most 5 warnings per rule. | `lint_summary_lists_every_error_and_caps_warnings_per_rule` ✅ |
| S10 | TWIN-DELETED | `crates/sig-cli/src/wish_cmd.rs:130`; `crates/sig-cli/src/pair_cmd.rs` | `wish_cmd` had its own copy of the "terminal or JSON?" check; it now uses `api::should_emit_json`. In `pair_cmd`, a test-only import was moved into the test module to clear a warning. | build ✅ |

## 2. Forensic Notes by Subsystem

- **Worktree engine:** `checkout`, `pair` and `go` all go through `worktree_engine.rs`. A peer added rollback on the checkout failure path at 03:57, before I got to it. I reviewed it: the only directory it deletes outright is one this run created (missing or empty at start), so I left it as is. One gap remains: checking out a branch in place moves the user's HEAD and is not undone on failure.
- **Harness launches:** all five paths converge. `go`, `wrap` and the worker handoff build a `HarnessLaunchSpec`; `step_runner` uses `sig_exec::plan_host_harness_launch`. The `acp` delegate runs a user-supplied shell command, not a harness family, but it does get the shared `SessionEnv` and the parent-env scrub.
- **Portability, decision for you:** the convenor relayed your confirmation to also export `program_step_receipts`. Right now that table is deliberately private, and a Rust test plus the SDK's private list enforce that. I left that change to `sidecar-and-site-purge`, who claimed it, and listed exactly what has to change with it (the test, the SDK list, the struct doc). Receipts hold raw effect outputs, so they're worth checking for secrets before they go into bundles. Without receipts, imported runs still replay their committed steps from the journal; only a step that was mid-flight at export runs again.
- **Legacy archive path:** older archives can still restore step receipts. An importer can only plant them into a workspace they own, so I judged this low severity and did not change it.
- **Analyzer counts on the live tree (04:30):** TENANT 0, API 0, UI 0, NOTWIN 0 errors. Not my areas, still open:
  - `SIG-ISLAND-001`: 12 warnings remain.
    - 4 come from SDK paths built by helper functions in `client/administration.ts`; sent to `moldable-studio-zero`, who holds that file.
    - 2 are WebSocket routes (`/live`, `/runs/{run}/stream/live`) that the extractor doesn't model.
    - 6 look genuinely uncalled; I didn't investigate them further.
  - `SIG-NOTWIN-001`: 378 warnings, all crate-root re-exports nothing outside their crate uses. Demoting them touches nine crates that a dozen lanes are editing, so I didn't.
  - `SIG-HYGIENE-001`: 24 errors, all the word `stage2` in peers' program files.
  - `merge_api` had silently discarded state writes (`let _ = apply_command`) and was over the 4,000-line ceiling. I reported both to `shingle3-astra`, who was editing it; they're clean in the latest run.
  - `go.rs` still has 2 unused-import warnings. A peer was editing it, so I left it.
- **No changes needed:** `workspace_records` has no remaining uses in `crates/sigd/src`. The `vault.rs` and `sig-cv` errors the convenor routed to me were already fixed when I checked.

## 3. Deadwood & Twin Deletions

- `typed_programs.rs` −163, `typed_security.rs` −186.
- `handoff_job.rs`: its one-off HTTP client for the key fetch (~−12).
- `wrap.rs`: the external `kill` call (−3).
- `wish_cmd.rs`: the duplicate terminal check (−2).

Net about **−365 LOC** of dead code and duplicates removed. The new tests and features add code on top of that.

## 4. Verification Commands & Results

The shared tree kept going red from peers' half-finished edits. A background loop (with a PID file) retried `cargo check -p sig-exec -p sig-cli -p sig-store -p sig-analyze --lib --bins --tests` until it passed on attempt 4 at 04:28, then ran:

| Test | Result |
|---|---|
| `cargo test -p sig-store --lib portability::tests::wishes_journals` | 1/1 ✅ |
| `cargo test -p sig-store --test workspace_store private_security_state_is_never_exported` | 1/1 ✅ |
| `cargo test -p sig-cli --bin sig lint_summary` | 1/1 ✅ |
| `cargo test -p sig-cli --bin sig worktree_engine` | 2/2 ✅ |
| `cargo test -p sig-analyze --lib routes_extract` | 4/4 ✅ |
| `npx vitest run` on the 4 SDK bundle test files | 56/56 ✅ |
| `npx tsc --noEmit` (SDK) | 1 error, in a peer's `review-moves.ts`; none in my files |

The `SIG-*` counts come from a scratch binary in `/tmp` that runs `analyze_directory` on the live tree; output is in `/tmp/shingle3-opus-analyze.log`. I deleted its 1.2 GB build directory afterwards.
