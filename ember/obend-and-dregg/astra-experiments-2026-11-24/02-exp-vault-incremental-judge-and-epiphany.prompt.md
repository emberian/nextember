# Experiment 2: Hands-On Prototype — Vault Incremental Slot-Pinned Judgment, Replay-Backed FFI Workbook, and Scrubbed Epiphany Scanout

You are running as a **write-enabled `gpt-6.2-astra` experimental engineering lane** in your own isolated git worktree:
- **Local worktree (macOS, edit & git here):** `/tmp/obend-astra-wt-2` (branch `exp/vault-kg-epiphany`)
- **Remote warm build tree (`bb2`, run ALL Lean/Rust checks here):** `bb2:~/obend-astra-wt-2` (pre-populated with a warm `[1333/1333]` `lean/.lake/build` cache!)
- **Prior read-only scouts/docs to read first:**
  - `/Users/ember/ember/obend-and-dregg/astra-bottomup-2026-11-24/02-vault-semantickg-polis-epiphany-sel4-chain.md`
  - `/Users/ember/dev/obend/review/VAULT-PERF-RESULTS.md`
- **Your final report output path:** `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/02-exp-vault-incremental-judge-and-epiphany.md`

## Hard Operational Rules (CRITICAL)
1. **NEVER run `lake`, `lean`, or `cargo` on macOS!** All compilation, typechecking, and benchmarks MUST run on `bb2` inside `~/obend-astra-wt-2` wrapped in `swarm-build`:
   - Sync your edits from macOS to `bb2:~/obend-astra-wt-2`:
     ```bash
     rsync -az --exclude='.git' --exclude='lean/.lake' /tmp/obend-astra-wt-2/ bb2:~/obend-astra-wt-2/
     ```
   - Typecheck a single Lean file on `bb2`:
     ```bash
     ssh bb2 'cd ~/obend-astra-wt-2/lean && SWARM_TIMEOUT_SEC=180 SWARM_MEM_MAX=12G swarm-build lake env lean Obend/Polis/EpiphanyCompositor.lean'
     ```
   - When you edit an imported module and want to check downstream importers, rebuild the touched modules via narrow `lake build`:
     ```bash
     ssh bb2 'cd ~/obend-astra-wt-2/lean && SWARM_TIMEOUT_SEC=240 SWARM_MEM_MAX=12G swarm-build lake build Obend.Polis.EpiphanyCompositor Obend.Polis.SecureHardwareEnv'
     ```
2. **Stay strictly inside `/tmp/obend-astra-wt-2` and `bb2:~/obend-astra-wt-2`** (plus writing your report in `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/02-exp-vault-incremental-judge-and-epiphany.md`). Never modify `/Users/ember/dev/obend` or `bb2:~/obend-unified-verify`. Never run `pkill`, `killall`, `git stash`, or unfiltered `cargo test`.
3. Leave your real prototype edits (and optional clean local commits on `exp/vault-kg-epiphany` via `git -c commit.gpgsign=false commit -m ...`; never push) in `/tmp/obend-astra-wt-2`.

## Your 3 Hands-On Prototypes & Experiments

Read the scout report and `VAULT-PERF-RESULTS.md`, then implement, typecheck on `bb2:~/obend-astra-wt-2`, and measure/prove the consequences of these three prototypes:

### Prototype A: Incremental Slot-Pinned Judgment (`O(|Δcone|)` Early-Cutoff vs `Vault`'s `judgeAll` Bottleneck)
- **Context & bottleneck:** In `review/VAULT-PERF-RESULTS.md`, Shard S5 (`ChunkedWorld`) slashed `land+write` on a 20k-page 1-page edit from `1,812 ms` to `65 ms`, leaving `judge` at `945 ms` and `B10`/`B100` rejoin merges at `5.5s–7.8s` (dominated by `judgeAll` / coupled-turn judgment across `Store.lean:1380-1495`, `Branch.lean:1156`, `Merge.lean`).
- **Experiment:**
  1. Inspect `lean/Obend/Vault/Store.lean` (`Prepared`, `pinsAt`, `pinsAtIndexed`, `judgePrepared`, `judgePreparedFiltered`, `judgeAll`, `judgeAllIndexed`), `Branch.lean`, and `Merge.lean`.
  2. Examine what `judgePrepared es res pr over` actually depends on: incoming citation laws (`entryLinkIndex`), `pr`'s own laws, and `pinsAt` / `queryContext`! Identify the exact read/pin cone `Δcone` of an already-judged entry or prepared batch when only a small delta `Δ` of pages/overlays changes!
  3. Prototype an incremental early-cutoff judgment (e.g., `judgeAllIncremental` / `CachedJudgment` witnessing that an entry's prior `judgePrepared = .ok ()` transfers across an edit/overlay `Δ` whenever its pinned read cone & incoming link bucket are untouched by `Δ`) in `Obend/Vault/Store.lean` (or a new companion module `Obend/Vault/IncrementalJudge.lean`), prove its exact soundness/agreement theorem (`judgeIncremental ... = judgeAll ...` — zero unverified disk flags!), compile it on `bb2:~/obend-astra-wt-2`, and measure or evaluate on a synthetic 500–2,000-entry workload on `bb2` how many `judgePrepared` calls / ms it eliminates!

### Prototype B: Routing `FFI/Bridge.lean:1066,1076` Workbook Edits Through `Replay.Session`
- **Current defect:** In `lean/Obend/FFI/Bridge.lean:1066-1082`, `workbookStepJsonCore` (`obend_workbook_step_json`) and `workbookScrubCellJsonCore` (`obend_workbook_scrub_cell_json`) mutate `s.workbook` in memory (`{ s with workbook := wb' }`) completely beside `s.replaySession`! Process restart or replay (`Obend.Vault.Replay.state_eq_replay_log`) loses all workbook edits, and workbook cells have no committed Vault root.
- **Experiment:**
  1. Inspect `lean/Obend/FFI/BridgeTypes.lean`, `lean/Obend/FFI/Bridge.lean` (`SessionState`, `turnCommitCore`, `workbookStepJsonCore`, `workbookScrubCellJsonCore`, `turnCommitCore_preserves_reachable`), `lean/Obend/Doc/WorkbookEngine.lean`, and `lean/Obend/Vault/Replay.lean`.
  2. Prototype routing `workbookStepJsonCore` and `workbookScrubCellJsonCore` through `s.replaySession` (e.g., encoding the admitted workbook cell/section state into a `Replay` page/record admission on `s.replaySession` and updating `committedRoots`, or deriving `s.workbook` from a reserved durable workbook page in `s.replaySession.state.world`), so a workbook edit advances `s.replaySession` and survives replay!
  3. Compile `Obend.FFI.Bridge` (and check any FFI Lean tests) on `bb2:~/obend-astra-wt-2`. Prove or verify that `Session.Reachable` and replay reconstruction recover the edited workbook state, and document every friction point (wire format, `O(cells)` vs delta encoding, `committedRoots` contract)!

### Prototype C: Enforcing `scrubBeliefPlane` in `Polis/EpiphanyCompositor.lean:176,718,819`
- **Current defect:** `scrubBeliefPlane (w : World) (viewer : CellId) (plane : UntrustedBeliefPlane)` is defined and proved at `EpiphanyCompositor.lean:176-180` (`frustum_unreachable_belief_scrubbed`), yet `EpiphanyFrameQuery`, `checkEpiphanyScanout` (line 718), and `stepEpiphanySession` (line 819) never take `(w : World)` or `(viewer : CellId)` and never call `scrubBeliefPlane` or check `w.canObserve viewer ov.cellId`! An unreachable secret `cellId` overlay in `q.beliefPlane` passes `epiphanyScanoutJudge` and `stepEpiphanySession`!
- **Experiment:**
  1. Inspect `lean/Obend/Polis/EpiphanyCompositor.lean` (whole file, including `EpiphanyFrameQuery`, `EpiphanyScanoutMeaning`, `checkEpiphanyScanout`, `epiphanyScanoutJudge`, `stepEpiphanySession`, `chrome_non_occludable_and_unforgeable`, `sensorFrameSeal_binds`) and all importers (`rg "EpiphanyCompositor|checkEpiphanyScanout|stepEpiphanySession|EpiphanyFrameQuery" lean/`).
  2. Enforce frustum observability directly in `EpiphanyCompositor.lean`: bind `world : World` and `viewer : CellId` (or require `∀ ov ∈ q.beliefPlane.overlays, q.world.canObserve q.viewer ov.cellId = true` with a dedicated `EpiphanyRefusalClause.unauthorizedBeliefOverlay` refusal in `checkEpiphanyScanout`, AND/OR have `stepEpiphanySession` scrub/verify against the session's viewer & world), updating `EpiphanyScanoutMeaning`, `checkEpiphanyScanout_ok_iff`, `epiphanyScanoutJudge` (`sound`, `refuted`, `complete`, `mono`), and `validEpiphanySessionTrace_sound`!
  3. Rebuild `Obend.Polis.EpiphanyCompositor` and its downstream importers (`Obend.Polis.SecureHardwareEnv`, tests) on `bb2:~/obend-astra-wt-2`! Verify `0 sorry` and prove a concrete refusal theorem showing an unreachable `BeliefViewOverlay` is now rejected by `checkEpiphanyScanout`!

## Deliverable Report (`02-exp-vault-incremental-judge-and-epiphany.md`)
Write a thorough, concrete engineering & proof report to `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/02-exp-vault-incremental-judge-and-epiphany.md` covering:
1. **Executive Summary Table:** For Prototypes A, B, C — exact files modified/added in `/tmp/obend-astra-wt-2`, exact `bb2` `lake` build/test commands & exit codes, `sorry`/axiom count (`0`), and measured/proved results.
2. **Deep-Dive Findings per Prototype (A, B, C):**
   - **Prototype A:** Exact mathematical footprint condition under which `judgePrepared` is invariant across world/tip deltas, exact Lean theorem proved, what subtle dependencies (incoming backlinks/citations, `pinsAt` misses vs hits, `over` tip overlay) can invalidate naive caching, and measured call-count / wall-time reduction on `bb2`.
   - **Prototype B:** How workbook state maps onto `Replay.Session`, exact replay-survival theorem/check, and what it reveals about unifying `FFI/Bridge.lean`'s O(world) vs delta record admission.
   - **Prototype C:** Exact changes to `EpiphanyFrameQuery`, `EpiphanyScanoutMeaning`, `epiphanyScanoutJudge`, and downstream `SecureHardwareEnv` / tests — plus what STILL remains to bind `ov.fill` pixel provenance (not just `ov.cellId` reachability) to `CertifiedPartialView`!
3. **Recommended Landing Plan for `dev`:** Clean commit sequence and `obb` lint/apex impact (`<= 12` `@[expose]` per module rule, etc.).
