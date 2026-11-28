# fungus-devin twin-exorcism and deadwood ledger

Scope: `/Users/ember/sig/sig-v2`, working tree edits only. No git mutation commands, no process kills, no cargo build/test suite run. All touched files were claimed on `xbus`; overlapping peer-owned areas were avoided.

## Net LOC ledger

Measured with `git diff --numstat` over only the files below. Gross: `+132 / -417`; **net `-285` LOC**. The additions are not new twins: they are shared-helper wiring, canonical glob API surface, and regression coverage.

| File | + | - | Net |
|---|---:|---:|---:|
| `apps/web/src/styles/inline-objects.css` | 0 | 31 | **-31** |
| `crates/sig-cli/src/api.rs` | 30 | 6 | +24 |
| `crates/sig-cli/src/checkout_cmd.rs` | 2 | 56 | **-54** |
| `crates/sig-cli/src/export_cmd.rs` | 4 | 35 | **-31** |
| `crates/sig-cli/src/git_util.rs` | 2 | 18 | **-16** |
| `crates/sig-cli/src/go/claims.rs` | 5 | 30 | **-25** |
| `crates/sig-cli/src/handoff_cmd.rs` | 2 | 2 | 0 |
| `crates/sig-cli/src/hooks.rs` | 5 | 3 | +2 |
| `crates/sig-cli/src/init_cmd.rs` | 1 | 1 | 0 |
| `crates/sig-cli/src/main.rs` | 2 | 15 | **-13** |
| `crates/sig-cli/src/merge_cmd.rs` | 8 | 36 | **-28** |
| `crates/sig-cli/src/session/capsule.rs` | 1 | 1 | 0 |
| `crates/sig-cli/src/session/tail.rs` | 2 | 14 | **-12** |
| `crates/sig-proto/src/glob.rs` | 27 | 5 | +22 |
| `crates/sig-store/src/shard/projection/fold.rs` | 0 | 5 | **-5** |
| `crates/sigd/src/cap_auth/caveats.rs` | 23 | 94 | **-71** |
| `crates/sigd/src/discussions/mod.rs` | 18 | 63 | **-45** |
| `crates/sigd/src/verify_ladder.rs` | 0 | 1 | **-1** |
| `crates/sigd/tests/common/mod.rs` | 0 | 1 | **-1** |
| **Total** | **132** | **417** | **-285** |

## Twins unified / islands wired

### 1. `sig-cli` Git, OID, and HEAD-resolution twins

`crates/sig-cli/src/git_util.rs` already existed in `HEAD` as the canonical owner, but the command surface still kept parallel implementations. I wired the existing canonical owner rather than minting another helper.

Deleted or retired twins:

- `crates/sig-cli/src/main.rs` pre-fix `resolve_git_head_oid` at `main.rs:224`: loose `git rev-parse HEAD` subprocess. Deleted; callers now use `git_util::resolve_git_head_oid` (`crates/sig-cli/src/git_util.rs:40`).
- `crates/sig-cli/src/session/tail.rs` pre-fix `resolve_head_oid_fast` at `tail.rs:179`: a second HEAD subprocess with different strictness/environment. Deleted; live tailing now calls the canonical helper at `tail.rs:93`.
- `crates/sig-cli/src/checkout_cmd.rs` pre-fix `is_hex_oid`/`hex_oid` at `checkout_cmd.rs:156-164`: deleted; imports canonical helpers at `checkout_cmd.rs:17`.
- `crates/sig-cli/src/export_cmd.rs` pre-fix `is_hex_oid` at `export_cmd.rs:43-45`: deleted; canonical import at `export_cmd.rs:5`.
- `crates/sig-cli/src/checkout_cmd.rs` pre-fix `user_git` at `checkout_cmd.rs:415-437`: deleted; canonical runner import at `checkout_cmd.rs:17`.
- `crates/sig-cli/src/export_cmd.rs` pre-fix `git_out` at `export_cmd.rs:268-289`: deleted. Its fetch/push/log call sites now use canonical `user_git` at approximately `export_cmd.rs:351`, `:361`, and `:369`.
- `crates/sig-cli/src/checkout_cmd.rs` pre-fix `resolve_local_commit` at `checkout_cmd.rs:1487-1506`: deleted. `--base` resolution now uses canonical `resolve_commit_oid` at `checkout_cmd.rs:1657`.
- `crates/sig-cli/src/merge_cmd.rs` pre-fix local `resolve_rev_to_oid` subprocess closure at `merge_cmd.rs:91-106`: replaced by `resolve_commit_oid` at `merge_cmd.rs:90`.
- `crates/sig-cli/src/merge_cmd.rs` direct `git rev-parse --git-common-dir` subprocess: now canonical `user_git` at `merge_cmd.rs:139-142`.
- `crates/sig-cli/src/handoff_cmd.rs:192` and `:256`, `init_cmd.rs:359`, `hooks.rs:449`, and `session/capsule.rs:110` now use the canonical HEAD helper.
- `crates/sig-cli/src/git_util.rs` pre-fix `user_git_with_env` at `git_util.rs:26-55` had zero callers after audit and was removed instead of preserved as speculative surface.

Bugs/semantic divergences fixed by that unification:

- Revision strings beginning with `-` are now rejected before `rev-parse`, closing the option-injection footgun in ad-hoc revision resolution (`git_util.rs:51-53`).
- Merge-side revision resolution previously accepted the all-zero 40-hex object id. Canonical `is_hex_oid` rejects it (`git_util.rs:9-11`).
- HEAD resolution no longer has loose/strict twins. It is uniformly `rev-parse --verify HEAD^{commit}` through the scrubbed git runner (`git_util.rs:40-44`).
- The canonical runner strips inherited Git location/config-count environment and uses null stdin (`git_util.rs:22-37`), instead of each command reinventing slightly different subprocess behavior.

### 2. Raw HTTP POST twin in scope-claim handling

- Added one shared workspace POST builder in `SigHttpClient`: `post_ws_json` at `crates/sig-cli/src/api.rs:369`.
- Added `post_json_status` at `api.rs:393-409` for protocol endpoints whose non-2xx body is meaningful.
- `crates/sig-cli/src/go/claims.rs` pre-fix `post_claims_json` constructed a raw `reqwest::Client`, manually formatted `/v1/w/:ws/claims`, and duplicated bearer/status/body handling. It now delegates to `post_json_status` at `go/claims.rs:50-58`.

This removes the parallel HTTP path while preserving the required `409 ScopeConflict` status/body contract.

### 3. Glob/path matcher convergence

Canonical owner: `crates/sig-proto/src/glob.rs`.

- Exposed canonical bounded brace expansion as `expand_glob_braces` (`glob.rs:43`).
- Exposed canonical normalization as `normalize_glob_segments` (`glob.rs:51`), exactly matching `path_matches_glob` semantics: empty/`.` segments removed and literal/trailing-slash globs cover descendants.
- Exposed canonical single-segment wildcard matching as `glob_segment_matches` (`glob.rs:61`).
- `path_matches_glob` itself now uses the same normalized-segment path (`glob.rs:27-32`).

`crates/sigd/src/cap_auth/caveats.rs` deleted three local duplicate implementations:

- pre-fix `glob_seg_matches_literal` at `caveats.rs:83-108` (DP wildcard matcher),
- pre-fix `expand_braces_simple` at `caveats.rs:110-156` (different depth/count caps),
- pre-fix `normalize_glob_parts` at `caveats.rs:158-174` (different literal-cone semantics).

The subset checker now uses canonical functions at `caveats.rs:92-133`.

Bug fixed: a literal parent scope such as `src/scoped` is already a directory cone under canonical SIG glob semantics, but the caveat subset checker normalized it without the terminal `**`. Consequently valid attenuations such as child `src/scoped/**` under parent `src/scoped` were rejected. Added regression coverage at `caveats.rs:1301-1312` for:

- `src/scoped/**` within `src/scoped`,
- `src/scoped/sub/**` within `src/scoped`,
- rejection of widening to `src/**`.

`crates/sig-cli/src/go/claims.rs` pre-fix `glob_matches_repo_path` at `go/claims.rs:225-238` only understood exact matches and `/**`/`/*` prefixes, diverging from canonical `*`, `?`, brace, and zero-segment `**` behavior. It is deleted; refused-path highlighting now uses `sig_proto::glob::path_matches_glob` at `go/claims.rs:236` and `:240`.

Audit notes for non-collapsed lookalikes:

- `crates/sig-ledger/src/claims/globs.rs` is exact scope-language algebra/intersection machinery, not merely another single-path matcher; it already delegates single-path matching to `sig_proto::glob` and was not flattened.
- `crates/sig-vcs/src/jail.rs` does not contain a general user-glob matcher twin. Its `**` strings are documentation/rules around explicit supply-chain denylist and test-definition classification, enforced by path/ref logic rather than scope-glob matching.

## Deadwood deleted

### Rust

- `crates/sigd/src/discussions/mod.rs` pre-fix `remap_span` at `discussions/mod.rs:619-650`: zero production callers; only self-tests referenced it. Deleted the helper and its test assertions. `remap_line_through_hunks` remains live at `discussions/mod.rs:586`.
- `crates/sig-store/src/shard/projection/fold.rs` pre-fix `RunIndex::hot` at `fold.rs:61-64`: zero callers in the workspace. Deleted.
- Removed stale `#[allow(dead_code)]` from `LadderRequest::with_max_level` (`crates/sigd/src/verify_ladder.rs:1007`), which is actually used.
- Removed stale `#[allow(dead_code)]` from test-harness `restart_dev` (`crates/sigd/tests/common/mod.rs:46`), which is used by veteran-continuity tests.

### CSS

`apps/web/src/styles/inline-objects.css` contracted from 40 to 9 lines (**-31 LOC**). Removed zero-reference classes/rules including:

- `sig-inline-prose`
- `sig-inline-card-title-group`
- `sig-inline-kind-kicker`
- `sig-inline-status-pill` and its state variants
- `sig-inline-budget-row/track/fill`
- `sig-inline-pill-list`
- `sig-inline-file-pill`
- `sig-inline-steer-form/input`
- `sig-inline-toolbar-label`
- `sig-inline-conflict-banner`
- `sig-inline-transcript-turns/notes/continuation`
- unused `data-kind`/`data-epistemic` variants of `sig-inline-object-card`

The retained selectors are the ones actually present in `apps/web/src/rooms/loom/InlineObjects.tsx`: `sig-inline-stream`, `sig-inline-object-card`, nested verified-facts table layout, `sig-inline-card-header`, and `sig-inline-toolbar`.

I deliberately did **not** delete other scan candidates such as `sig-ansi-fg-*`: those are dynamically constructed in `apps/web/src/runtime/ansi-ring.ts` (`sig-ansi-fg-${fg - 1}`), so a literal zero-text-hit scan would be a false positive.

## Verification performed

- `rustfmt --edition 2021` was run over every touched Rust file.
- `rustfmt --edition 2021 --check` over the touched non-crate-root Rust files exited `0`.
- The canonical glob module is self-contained, so I ran its real unit tests directly without a cargo workspace build:

  ```text
  rustc --edition 2021 --test crates/sig-proto/src/glob.rs -o /tmp/fungus-devin-glob-test
  /tmp/fungus-devin-glob-test --nocapture
  running 2 tests
  test tests::matches_wildcards_braces_and_segment_boundaries ... ok
  test tests::any_glob_and_brace_expansion_cap ... ok
  test result: ok. 2 passed
  ```

- Source-level sweep found no remaining references to the deleted twins (`resolve_head_oid_fast`, `crate::resolve_git_head_oid`, local `git_out`, local `resolve_local_commit`, `glob_matches_repo_path`, caveat helper triplets, or `remap_span`) outside their canonical replacement definitions.

Not run: cargo check/clippy/tests. This follows the shared-tree Wave-1 rail to defer heavyweight cargo verification while parallel writers are active; the centralized/wave-2 steward lane is responsible for full Rust verification. The last board-visible centralized build already had Rust errors before these edits, so a red centralized build cannot be attributed to this lane without a fresh run.

## Remaining audit conclusions / non-actions

- TypeScript program stdlib files were not contracted into cross-file modules because built-in programs are embedded and compiled as standalone QuickJS units; introducing cross-file imports there would risk breaking the actual runtime model.
- `packages/sdk/src/program-meta.ts` and active web/TS surfaces were left alone because they are peer-owned/active on the shared board.
- Broader CSS scan found additional zero-literal candidates, but many need dynamic-construction and ownership scrutiny. Only the fully verified `inline-objects.css` block was removed.
