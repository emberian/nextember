# 16c — Stage 2: operation catalog codegen, route exhaustiveness, e2e continuity

Lane: Fable 5.2. No cargo, pnpm, vitest or ssh was run. Verification here is `node scripts/workspace-operations.mjs --check` (exit 0) and `rustfmt` parsing the four edited tests. **Nothing was compiled or executed**, so every test claim below is "written against the handler source", not "passes".

## 1. Catalog and codegen — done, `--check` exits 0

- `operations/mcp.json`: `sig_post` → `handoff` action `rest` now `["fork_run", "compile_session_seed"]`. That was the only dangling `rest` id; the generator validates every other one and passes.
- `main.jsonl`: not edited. The merged `seed_api::*`, `coordination_api::*` and `repo_api::repo_merge_trees_handler` rows are well-formed and every Rust type they name exists.
- Ran the codegen once. Regenerated: `sig-proto/src/operations/{catalog,wire}.rs`, `sigd/src/workspace_routes.rs`, SDK `workspace-operation-{routes,types}.ts`, `types/operation-wire.ts`, `client/{operations,operation-reads}.ts`, `effect/operation-errors.ts`, and the site's `workspace-operations.ts`. `sig-cli/src/api/aliases.rs` and `mcp_http/operations.rs` were already current.
- `veteran_api/`, `handoff_api/` and `bus_api/` were **not** recreated. `workspace_routes.rs` was stale before this (still routed `stream_api::fork_turn_capsule_handler`, had none of the seed, bus or merge-trees routes).
- Removed by regeneration: catalog ids `run_handoff`, `get_run_handoff`, `put_handoff_config`, `get_handoff_config`, `build_veteran_resume_pack`; wire types `RunHandoffReq`, `RunHandoffWireResp`, `HandoffConfig`, `HandoffCut`, `BuildVeteranResumePackWireReq`; SDK methods `buildVeteranResumePack`, `fetchHandoffConfig`, `saveHandoffConfig`.

Left alone on purpose: `scripts/workspace-operations.mjs` still maps scopes `bus`, `handoff`, `veterans` to the deleted `operation_routes.rs` paths. It is inert while those `.jsonl` files do not exist, and the script is outside my slice. Whoever owns it should drop the three entries.

## 2. The four e2e tests — migrated, unrun

| Test | What it exercises now |
|---|---|
| `e2e_frustum_and_outbox.rs` | Scoped seat gets 404 on `/runs/run_secret/{seed,fork}`. Its own run's seed, in all three presets, is line-delimited JSON objects with the status affordances and zero secret tokens. The owner's seed of the same run does list `task_secret`, so the absence is the lens. |
| `e2e_veteran_continuity.rs` | `/seed` on the stranded run: paired first-person `sig status --json` tool call and result, scrubbed steer as a prompt, verified receipt, obligations as a command result, no prose-pack headings. `fresh_eyes` drops attested prose and has no free-text assistant line. Seed reflects obligation settlement, scrubs the caller prompt, returns 413 on an oversized body, and drops forged facts after DB tampering. Archive-limit test now probes `/obligations` + `/seed`. |
| `e2e_handoff_and_merge_trees.rs` | `/fork` at the parent's last capsule: child run, world ref in the bare repo pointing at the capsule head, copied capsule prefix, stored `.jsonl` seed ending on the goal, refusals (unknown turn 404, escaping ref 400, foreign member 403) that register no run. Merge-trees and worktree-prep sections untouched (`sig repo merge-trees` → `/repos/{repo}/merge-trees`). |
| `e2e_offhost_handoff.rs` (linux only) | `/fork` registers the child; with a worker enrolled it must have a queued `hoff_<child>` job, which the worker then runs. Test renamed `a_worker_continues_a_forked_run_off_host`. |

Dropped because the new routes have no equivalent: byte/token budgets, folded-output byte-range pointers, the handoff card and its entity links, `run_handoffs` receipts, op-id replay (`replayed: true`, 409 on a conflicting retry), and every `sig run pack resume` / `sig run handoff` CLI call.

## 3. Expected reds — real gaps in the daemon, not in the tests

I kept these assertions because they are the contract the old suite guarded. They belong to the owners of `seed_api.rs` and `mesh_analyze_api`.

1. **Off-host dispatch is orphaned.** `mesh_analyze_api::enqueue_handoff_job` has zero callers since `handoff_api` was deleted. A forked child stays `Queued` forever and no worker can pick it up. `e2e_offhost_handoff` fails at "queued no worker job" until `/fork` (or a launch step after it) enqueues one.
2. **Stream-archive errors are swallowed.** `evaluate_run_obligations` turns every `run_streams` error into "no stream", and `list_veterans` hardcodes `unavailable_runs: BTreeMap::new()`. The old 413 (oversized, zip bomb, lying seek table), 422 (corrupt) and 403 (symlink escape) answers are gone. `check_archive_limits_isolation_and_path_confinement` will fail on those until the errors surface again.
3. **Possible credential echo on a type error.** `/seed` formats the serde error into the 400 body. The test posts `{"pinned_ids": "sig_inv_invalid-Key8"}` and asserts the value is not echoed; I expect this to fail unless the error envelope scrubs.

## 4. Other half-done Stage 2 items found (outside my slice, not touched)

- **`mcp_http/mod.rs:476-491` still calls `crate::bus_api::mcp_bus`, `crate::handoff_api::mcp_handoff`, `crate::veteran_api::mcp_transcript_pack`.** sigd cannot compile until these point at `coordination_api::mcp_bus`, `seed_api::mcp_transcript_pack` and a fork-backed handoff. The `sig_post` input schema in `mcp.json` still describes the old handoff arguments (`action: get`, `at_seq`, `next_goal`, `spawn_child_run`, `runner_program`, `budget_limit_nd`); I left it because the right shape depends on what that dispatcher becomes.
- **Capsule fork silently drops four request fields.** `fork_turn_capsule_handler` accepts `execute_continuation`, `continuation_argv`, `run_verify`, `verify_cmd` and ignores them. `e2e_turn_time_travel/forks.rs`, `programs/workspace_ops.rs:765` and the web `TimeTravelAndHandoffPane` all depend on them. I left the wire record unchanged so the contract stays visible.
- **`/seed` is catalogued `Member` but writes a CAS blob**, which `put_blob_for_principal` refuses for viewers and read-only lenses. Those callers get 403 from a read route.
- **Fork retry is not idempotent**: same `op_id` + `new_run_id` re-persists capsules and rewrites the world ref; no replay or conflict answer.
- **The seed never splices run-stream turns**, only thread messages and capsules. A run with a transcript stream and no capsules seeds with status and obligations alone.
- **`fresh_eyes` keeps capsule `user` blocks verbatim** and the status affordance still lists recent thread messages, including the seat's own posts.
- `seed_api::read_contract` still reads `RunHandoff` / `ContinuationContractV1`.
- **Clients of deleted routes:** `sig-cli/src/api.rs:999` (`resume-pack`), `handoff_cmd.rs:201` (`/handoff`), SDK `client/peer-coordination.ts:59`, `effect/live-layer.ts:306`, `demo-writes.ts:378`, web `TimeTravelAndHandoffPane.tsx:353,459,476` (calls three SDK methods that no longer exist), and `packages/sdk-python/sig_sdk/_generated_ops.py` (stale; its generator was not part of this run).
- **No client for the new routes:** `/runs/{run}/seed` and `/runs/{run}/fork` have no `sdk` entry and no CLI caller.

## 5. `sig-analyze/src/facts/routes_extract/*` — audited, no edit needed

The extractor is structural: it follows `.merge(workspace_routes::router())` from `main.rs`, reads method and path from each `.route(...)` (walking through `.layer(...)`), and resolves CLI and SDK calls against `catalog.rs`. Nothing in it names a handler module, so `coordination_api`, `seed_api` and kernel-backed handlers are recognised the same as any other; all former sub-router routes now sit in the one generated router it already walks.

What the analyzer will report after this cut is true, not false-positive: unconsumed-route warnings for `/runs/{run}/seed` and `/runs/{run}/fork`, and `SIG-API-001` errors for the SDK and CLI calls to the deleted routes listed in §4.

---

## Unfenced Pass — Closed Punts

Same rule as above: **no cargo, tsc, vitest or Playwright ran.** Checks that did run: `node scripts/workspace-operations.mjs --check` (0), `python3 packages/sdk-python/scripts/generate_operations.py --check` (0), and `rustfmt` parsing every Rust file I touched (0 syntax errors). Everything below is unbuilt and needs the integrator's compile.

### Daemon

| Punt from §3/§4 | What landed |
|---|---|
| Off-host dispatch orphaned | `/runs/{run}/fork` now calls `enqueue_handoff_job` for a `Queued` child when a worker is enrolled and a Keygate provider exists for its harness. `HandoffJobSpec` carries `seed_cas_blake3`, `seed_session_id` and `prompt_cas_blake3` in place of `handoff_id`; the lease adds `seed_jsonl` and `seed_session_id` beside `prompt`. The answer carries `dispatch` (`queued` + `job_id`, `not_configured`, `failed`, `skipped`). |
| Stream-archive errors swallowed | The bounded archive reader is back in `seed_api.rs` (pinned `openat` components, seek-table reconciliation, per-frame limits). `/obligations`, `/seed` and `/fork` answer 413 / 422 / 403 again, and `/veterans` fills `unavailable_runs`. The fork checks the source archive before registering anything. |
| Credential echo on `/seed` 400 | The body names line and column only. |
| `/seed` 403 for viewers | A caller that may not write gets the transcript inline with `cas_stored: false`; nothing is written to the CAS. |
| Fork not idempotent | A receipt is stored under the `op_id` and under the child id (the existing `turn_capsule_forks` table). A matching retry answers `replayed: true`; a different goal, child or op_id gets 409. An `op_id` without `new_run_id` derives a stable child id. |
| Capsule fork drops four fields | **`stream_api/fork.rs` is restored verbatim from the previous commit** (it compiled there and `stream_api.rs` had only lost the `mod` line). `execute_continuation`, `continuation_argv`, `run_verify`, `verify_cmd`, the differential verdict and its own crash-resumable receipts work as before. `seed_api` is now a layer over it: fork the turn, compile the seed, dispatch, record the receipt. A run with no recorded turn takes a small plain-child path. |

Decision for you: restoring `fork.rs` (1,919 LOC) reverses a deletion the bible lists for Stage 2. I did it because the instruction was to wire those fields and nothing smaller keeps `e2e_turn_time_travel` honest. If the deletion should stand, the counterfactual verify/continuation feature has to be cut from the wire, the web fork form and that test instead.

### Catalog, CLI, SDKs, web

- **Catalog**: `sdk` rows `compileSessionSeed` and `forkRun`; capsule-fork wire gains `preset`, `pinned_ids`, `dispatch`; the three dead scope mappings are gone from `scripts/workspace-operations.mjs`. Codegen rerun; Python `_generated_ops.py{,i}` regenerated with its own script (no deleted route left in it).
- **MCP**: `sig_post kind=handoff` only ever posts a handoff card now, so its schema no longer advertises `next_goal`, `spawn_child_run`, `runner_program`, `action: get` and friends, and its `rest` is `apply_command`.
- **CLI**: `sig run pack resume` compiles the seed (`--preset`, `--pin`, `--prompt`, `--harness`) and prints the `.jsonl`. `sig run handoff <goal>` forks; `--spawn` dispatches, `--out` writes the seed, `--runner-program` is removed. `api.rs` gains `compile_session_seed`, `fork_run`, `get_blob_bytes`.
- **TS SDK**: `handoffRun` and the effect-layer `handoff` post `/fork` and return `ForkRunResponse`; the demo sandbox's handoff is a simulated fork (child registered, card posted, `dispatch: skipped`). New types `CompileSessionSeedRequest/Response`, `ForkRunRequest/Response`, `ChildDispatch`, `SeedPreset`; `BuildVeteranResumePack*` deleted.
- **Web**: sprint4 had already moved the pane to `/seed` and `/fork`. I added the dispatch outcome to the fork receipt, taught `describeHandoffDispatch` the new shape, and moved `veteran-continuity.spec.ts` and its fixture to the seed pane.
- **Tests**: the four sigd e2e files now also assert replay, the three 409s, `dispatch`, and a viewer seed with `cas_stored: false`. SDK `veterans.test.ts`, `effect-sdk.test.ts` and web `coordination-hq.test.ts` follow the new shapes.

### Still open

1. **The worker does not resume from the seed yet.** It still pipes `prompt` to the harness; installing `seed_jsonl` as a native session is `stage2-astra-unfenced`'s lane (they have the field names).
2. **No on-host managed runner for a plain fork.** The old `start_native_child` path was not restored; without a worker the answer is `not_configured`. A capsule fork with `execute_continuation` still runs on the daemon host.
3. **MCP cannot fork.** The fork handlers authenticate from request headers; an MCP entry needs that split out first.
4. **Leftovers of the prose handoff**: `seed_api::read_contract` and the program-host read at `programs/workspace_ops.rs:1426`, `RunHandoff` in proto/store/snapshots, unused helpers in web `handoff-models.ts` (`HANDOFF_MODES`, `summarizeAssumptions`, `handoffCliCommands`).
5. **Assumptions I could not check without a build**: the `viewer` invite role in the new e2e, `r_84` existing in the demo fixture, the Playwright selectors in the migrated spec, and that the `mesh_analyze_api` hunks survive stage2c's ongoing contraction of that file.
