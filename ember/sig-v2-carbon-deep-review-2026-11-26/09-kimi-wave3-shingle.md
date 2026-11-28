# 09 — Kimi K3.1 Pro Wave-3 Shingle Ledger (Site 1:1 Truth, Python SDK & Deadwood Purge)

## Executive Summary

| ID | Category | Exact file:line | Concrete Defect & In-Place Fix | Verification |
|---|---|---|---|---|
| S-01 | SEAM-CLOSED | `apps/site/src/site-home/docs-content.tsx:261` | Auth copy omitted key rotation and cross-worker verification. Documented `root_key_id`, signed attenuation blocks, and offline public-key verification across workers, Keygate, and previews. | Site typecheck, 15/15 unit tests, production build |
| S-02 | SEAM-CLOSED | `apps/site/src/site-home/docs-architecture.tsx:480` | Merge documentation lacked the concrete speculative ref and cache boundary. Added `refs/sig/train/{repo}/{batch_id}`, warm CoW `CacheLeaseDir` donors, and explicit execution of the real `test_cmd`. | Site render tests and production build |
| S-03 | SEAM-CLOSED | `apps/site/src/site-home/docs-architecture.tsx:501` | Wish fulfillment, sealed holdouts, scar bounds, and cold review were absent from public architecture docs. Documented the real lifecycle, builder blinding, negative controls, eight scar slots, actual disposition names, and Debiased-2 ordering. | Behavioral assertions cover every major contract |
| S-04 | SEAM-CLOSED | `apps/site/src/site-home/docs-cli-runtime.tsx:55`, `:337` | No public `sig wish` workflow existed. Added an executable create → witness → verify → list example using one explicit Wish ID and actual CLI flags. | CLI documentation render test |
| S-05 | HARDENING | `apps/site/src/site-research/content/v2Milestones.ts:17`, `apps/site/src/site-research/views/VersionLogView.tsx:25` | Version-log capabilities omitted outcome verification and cold review. Added Wish holdouts, bounded scars, and Debiased-2 milestones. | Site unit tests and build |
| S-06 | HARDENING | `apps/site/test/truth-hygiene.test.ts:40`, `apps/site/test/render-pages.test.tsx:106` | MCP coverage hardcoded nine tools; new documentation lacked regression assertions. Removed the numeric count and added rendered CLI/architecture contract checks. | 15/15 site tests |
| P-01 | BUG-FIX | `packages/sdk-python/sig_sdk/client.py:108` | `transport="stdlib"` was accepted but silently constructed an HTTPX client. Removed the obsolete transport parameter and separated workspace validation. | 13/13 local non-live tests; owner-verified 14/14 full Linux suite |
| D-01 | TWIN-DELETED | `.sig/programs/code-policy.ts:812`, `crates/sig-analyze/tests/check_architecture.rs:164` | Policy remediation and its fixture still prescribed retired `PagedWindow`. Replaced with canonical `SlotList`/`VirtualList` retained rendering. | Narrow analyzer test: 1 passed, 17 filtered |
| D-02 | TWIN-DELETED | `crates/sig-programs/src/swarm_manifest.rs:1`, `crates/sig-programs/tests/check_typeswarm_and_park.rs:588` | Removed surviving retired manifest-VM terminology while preserving the AST/no-guest-execution contract. | Retired-name search: zero matches |
| D-03 | HARDENING | `apps/web/src/components/composer/CaretAutocomplete.tsx:5`, `apps/web/src/rooms/reviews/train-stack-model.ts:3`, `:108`, `apps/web/src/rooms/runs/runs-model.ts:16`, `apps/web/src/rooms/workgraph/workgraph-model.ts:594` | Removed a redundant caret re-export and made internally consumed bisect, geometry, and preview-URL helpers private. | `knip`: zero findings; 9/9 focused web tests; web typecheck |
| D-04 | TWIN-DELETED | `packages/sdk/src/slab.ts:50`, `packages/sdk/src/types/runs-and-claims.ts:132`, `packages/sdk/src/generated/archive-record-schema.ts:34` | Purged remaining retired check terminology across SDK, simulation prose, tests, scripts, and documentation. Renamed the span label to `check_pass`, preserving numeric wire tag `6`; regenerated SDK artifacts. | Full SDK typecheck and build; 9/9 focused SDK tests; terminology search zero |
| R-01 | BUG-FIX | `crates/sig-sim/src/fold_bijection/vector_check.rs:261` | Generated frame view’s private `header` field was accessed directly. Replaced with the canonical `header()` accessor. | Hunk compiled in the subsequent daemon build |
| R-02 | BUG-FIX | `crates/sigd/src/programs/agent.rs:1114` | `draw_tranche` moved `parent_scope` out of `&mut self`. Replaced the move with `std::slice::from_ref`, matching the settlement path without cloning. | Hunk compiled; build later stopped in unrelated active peer files |

## Forensic Notes by Subsystem

### Public site

- Confirmed live custody uses `biscuit-auth = "6"` at `Cargo.toml:48`.
- Existing TypeSwarm examples already use the canonical `export const meta = defineMeta(...)` and `ctx.scope(...)`; no double-entry workflow examples remain.
- MCP names and counts derive from the SDK’s generated catalog and are checked against Rust rather than duplicated numerically.
- Pricing examples remain explicitly illustrative; metering copy matches the integer-nanodollar implementation.
- Public-site searches found zero retired symmetric-token, test-selector, old TypeSwarm, or check-terminology references. The unrelated research essay discussing another system’s macaroons was not rewritten.

### Python SDK

- Rust, TypeScript, site, and Python operation catalogs passed their freshness checks.
- Verified current Wish/Scar methods, `failed_checks`, binary run-progress frame kind `45`, and native custody bindings.
- The initial live attenuation failure came from a stale local daemon binary. A fresh Linux daemon and native SDK completed **14/14 tests**, including `test_live_workspace`; the actual log contains `14 passed`.
- Local isolated testing completed **13/13 non-live tests**. The final local daemon rebuild was not green because it later encountered active `host_impl.rs`/`obstacle_fence.rs` structural drift. Those errors were routed to their owners, not patched around.

### Remaining legacy-looking references

- `sig_rtok_` and `kgm_` remain only in rejection/scrubbing negative controls and historical material; they are not accepted authentication paths.
- `SigCapV1` remains as a Rust alias to `BiscuitCap` at `crates/sig-proto/src/capability_token.rs:226`; it is not the retired symmetric implementation and was not misclassified as deadwood.

## Deadwood & Twin Deletions

- **Physical removals: `-3` lines** from the redundant caret re-export and stale manifest comment.
- Removed **six exported surfaces** that had no external consumers.
- Removed all occurrences of the targeted retired UI, manifest, test-selector, and check terminology, including generated artifacts.
- **No whole files were deleted**: final `knip` findings concerned exports, not orphaned files.
- No wrappers, parallel implementations, or silent fallbacks were introduced.

## Verification Commands & Results

| Command | Result |
|---|---|
| `pnpm --filter @superintelligent/sig-site test:unit` | **15/15 passed** |
| `pnpm --filter @superintelligent/sig-site typecheck` | **Passed** |
| `pnpm --filter @superintelligent/sig-site build` | **Passed** |
| `pnpm -C apps/web exec vitest run test/unit/caret-autocomplete.test.ts test/unit/merge-train-bisect-ui.test.ts` | **9/9 passed** |
| `pnpm --filter @superintelligent/sig-web typecheck` | **Passed** |
| `pnpm -C packages/sdk exec vitest run test/narrow-and-anchors.test.ts` | **9/9 passed** |
| `pnpm --filter @superintelligent/sdk program:env` | **Regenerated successfully** |
| `pnpm --filter @superintelligent/sdk typecheck` | **Passed** |
| `pnpm --filter @superintelligent/sdk build` | **Passed** |
| `pnpm exec knip` | **Zero findings** |
| `node scripts/workspace-operations.mjs --check` | **Passed** |
| `python3 -I packages/sdk-python/scripts/generate_operations.py --check` | **Passed** |
| Isolated native Python `pytest -k 'not live_workspace'` | **13 passed, 1 deselected** |
| Fresh Linux native Python full suite, SDK owner’s log | **14/14 passed** |
| `cargo test -p sig-analyze --locked --test check_architecture rooms_raw_for_over_workspace_entities_is_rejected_while_retained_and_sliced_pass` | **1 passed** |
| Scoped `git diff --check` | **Passed** |
| Latest local `cargo build -p sigd --locked` | **Not green**: compiled the two hunks above, then stopped in active peer-owned obstacle/host structural drift; reported with full log |

No commits, stash, reset, or history operations were performed; all edits remain in the shared working tree.
