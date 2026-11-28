# 08 — Claude Opus 5.5 Write-Enabled Hyphae, Policy & CLI/Program Ledger

`SIG-ISLAND-001` now reads `routes.uncalledClientMethods`. Before wiring it in, I fixed the analyzer's false positives: on this repo it flagged 87 SDK methods, and I reduced that to 16. I checked each of the 16 by grep and none has a production caller. I fixed three workflow-program bugs and added the three CLI commands. All edits are left in the working tree: no commits, no stash.

**Tests run** (filtered, in a private target dir):
- sig-analyze `routes_extract` unit tests: 3/3 pass.
- `check_architecture` surface-policy and custom-policy tests: 2/2 pass.
- sig-cli parse and surface tests: 3/3 pass.
- sig-programs builtin compile tests: 2/2 pass.
- SDK `test/programs.test.ts`: 3/3 pass, and `program-env --check` exits 0.
- **Still red:** the workspace self-analysis test fails on 2 `SIG-TENANT-001` errors at `crates/sig-store/src/projector.rs:376` and `:459`. That file belongs to a peer and I didn't touch it; my changes add no `SIG-API-001` errors.
- **Not compiled:** the one-field edit in `crates/sigd/src/programs/routes.rs`.

## Bugs fixed
| Where | Bug → fix |
|---|---|
| `ts_surface.rs:336` | Route propagation stopped after 4 passes, so wrappers more than 4 calls deep were never judged. It now runs until nothing changes. A mutation check confirmed the new test fails under the old cap. |
| `ts_surface.rs:476,481` | `ops`, the receiver at 209 web call sites (`createSigResource(key, ops => …)`), wasn't recognized as a client handle. |
| `ts_surface.rs:511` (`is_self_receiver`), alias tracking near `:1144` | Calls through `this.kernel.x()` and through aliases like `const programs = this.operations` were missed. The hardcoded `eff\|client\|operations\|reads` list is gone. |
| `ts_surface.rs:996,1057` | Bare-name calls to SDK functions, from the web or within the SDK, weren't counted (`openArchiveLog` was a false positive). |
| `routes_extract.rs:316,369` | CLI verbs that use `&operations::CONST` weren't counted as route consumers. They now resolve through `catalog.rs` (cleared `moveTopic`, `resolveTopic`, campaigns, `unregisterRunPreview`). |
| `calibrate-code-policy.ts:411,657` | If one side of a commit pair fell back from `analyzeRepo` to raw facts, it compared two different rule sets and produced fake resolved/introduced rules. Diagnostics are now tagged by source and mixed pairs are skipped. |
| `compiler-and-proof-repair.ts:1088` | Merge target was hardcoded to `"main"`. Now omitted unless given, so sigd uses the repo's `default_branch`. |
| `promote-steer-to-policy.ts:143` | Same hardcoded `"main"`, in `packContext`. |
| `programs_cmd.rs` | The CLI copied the server's $2 budget default and always sent it, which silently raised a smaller prior budget on `--resume`. It's now optional. |

## Wiring added
- **Policy rule:** `.sig/programs/code-policy.ts:995` emits `SIG-ISLAND-001` per uncalled method. For the two generated SDK files (`:105`) the fix it suggests is to retire the operation in `crates/sig-proto/operations` and regenerate.
- **`sig code calibrate`** (`analyze_cmd.rs:70`): `--pair <parent>..<commit>`, `--max-commits 1..=32`, the threshold flags, `--no-persist`, `--thread`.
- **`sig code repair`** (`analyze_cmd.rs:101`): `--rev`, `--toolchain`, `--max-turns 1..=2`, `--auto-enqueue` / `--target-branch`, and a custom check command after `--`.
- **`sig thread promote-steer`** (`thread_cmd.rs:62`): `--steer-text`, or `--message <id> --thread <id>`. The program now reads the directive from that message itself (`promote-steer-to-policy.ts:149`), and `steerText` is optional in the generated SDK types.
- **Shared plumbing:** `LaunchArgs`, `program_input` (drops unset fields so program defaults apply) and `launch_program` in `programs_cmd.rs:12–35`. `sig program run` now uses them too.
- **MCP:** `sig_program action=list` now includes each program's `description` (`routes.rs:751`). Agents could already list and run all three workflows through MCP.
- **New tests:** `routes_extract.rs:773`, an island assertion added to `check_architecture.rs`, and the CLI parse test.

## Twins / deadwood
- **Deleted:** the duplicated `programs/{slug}/run` request code and the hardcoded facet list in `ts_surface.rs`.
- **Not deleted:** the 16 real uncalled methods. 10 are generated from `crates/sig-proto/operations`, and several of the hand-written ones are public SDK API covered only by tests, so removing them is a product decision. I sent the list to `fungus-devin`: `/tmp/sig-shared-swarm/fungus-opus-uncalled-client-methods.txt`.

## Audited, nothing to fix
- `live_probe/{actuate,restarts,resolution}.rs`: no processes or temp files, and every loop terminates.
- The `sig-cv/blame.rs` git child is killed and reaped on every path.
- The `veteran_api` per-commit `git log` runs on the blocking pool, so it doesn't stall the async runtime.

## Not done
- No `--rule` flag for calibrate, because the program has no such input.
- MCP doesn't expose a typed input schema per program. Agents read the program source via `action=get`.

**LOC changes (approximate):** `analyze_cmd.rs` +180, `thread_cmd.rs` +80, `routes_extract.rs` +84, `programs_cmd.rs` about +45/−12, `ts_surface.rs` about +25/−20, `code-policy.ts` +24/−2, `promote-steer-to-policy.ts` +18/−6, `calibrate-code-policy.ts` about +12/−6. `ts_surface.rs` and the two `programs/*.ts` files are untracked since `e2983d4a`, so git can't diff them; those three numbers are estimates.
