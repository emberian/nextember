# Experiment 1: Hands-On Prototype — Metatheory, Core Machine, Leaf `.slotBook`, and Dialectical Receipt Joints

You are running as a **write-enabled `gpt-6.2-astra` experimental engineering lane** in your own isolated git worktree:
- **Local worktree (macOS, edit & git here):** `/tmp/obend-astra-wt-1` (branch `exp/metatheory-core-joints`)
- **Remote warm build tree (`bb2`, run ALL Lean/Rust checks here):** `bb2:~/obend-astra-wt-1` (pre-populated with a warm `[1333/1333]` `lean/.lake/build` cache!)
- **Prior read-only scout to read first:** `/Users/ember/ember/obend-and-dregg/astra-bottomup-2026-11-24/01-metatheory-core-carrier-coherence.md`
- **Your final report output path:** `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/01-exp-metatheory-core-joints.md`

## Hard Operational Rules (CRITICAL)
1. **NEVER run `lake`, `lean`, or `cargo` on macOS!** All compilation/typechecking MUST run on `bb2` inside `~/obend-astra-wt-1` wrapped in `swarm-build`:
   - Sync your edits from macOS to `bb2:~/obend-astra-wt-1`:
     ```bash
     rsync -az --exclude='.git' --exclude='lean/.lake' /tmp/obend-astra-wt-1/ bb2:~/obend-astra-wt-1/
     ```
   - Typecheck a single Lean file on `bb2`:
     ```bash
     ssh bb2 'cd ~/obend-astra-wt-1/lean && SWARM_TIMEOUT_SEC=180 SWARM_MEM_MAX=12G swarm-build lake env lean Obend/Reasons/DialecticalBlame.lean'
     ```
   - When you edit an imported module (e.g. `Obend/Leaf/Specialize.lean`) and want to check a downstream importer (e.g. `Obend/Spec/CrossPackage.lean` or a test), rebuild the module's `.olean` first via narrow `lake build`:
     ```bash
     ssh bb2 'cd ~/obend-astra-wt-1/lean && SWARM_TIMEOUT_SEC=240 SWARM_MEM_MAX=12G swarm-build lake build Obend.Leaf.Specialize Obend.Spec.CrossPackage'
     ```
2. **Stay strictly inside `/tmp/obend-astra-wt-1` and `bb2:~/obend-astra-wt-1`** (plus writing your report in `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/01-exp-metatheory-core-joints.md`). Never modify `/Users/ember/dev/obend` or `bb2:~/obend-unified-verify`. Never run `pkill`, `killall`, `git stash`, or unfiltered `cargo test`.
3. Leave your real prototype edits (and optional clean local commits on `exp/metatheory-core-joints` via `git -c commit.gpgsign=false commit -m ...`; never push) in `/tmp/obend-astra-wt-1` so they can be inspected and cherry-picked.

## Your 3 Hands-On Prototypes & Experiments

Read `/Users/ember/ember/obend-and-dregg/astra-bottomup-2026-11-24/01-metatheory-core-carrier-coherence.md`, then actually implement, compile on `bb2:~/obend-astra-wt-1`, and explore the downstream theorem consequences of fixing these three foundational joints:

### Joint A: `lean/Obend/Leaf/Specialize.lean:150,703,716,724` (`.slotBook` `defItem` judgment & member binding)
- **Current defect:** In `Candidate.slotBook (objectName : String) (member : String) (comp : Composition) (defItem : LeafDef)`:
  - `Candidate.supports` returns `coneSupports C (slotReadCone C member)` (ignoring `defItem`), and
  - `Candidate.judge` returns `C.closedB` (ignoring `defItem`!).
  - Consequently, substituting completely unrelated `defItem.code`, `defItem.name`, or `defItem.reads` remains admitted! Also inspect `lean/Obend/Spec/CrossPackage.lean:65,350` (`slotCandidate`) and `lean/Obend/Leaf/Emit.lean:728,820`.
- **Experiment:**
  1. Tighten `Candidate.supports` / `Candidate.judge` on `.slotBook` in `Obend/Leaf/Specialize.lean` so `defItem` is genuinely bound to `member` in `emit C` (e.g., checking `(emit C).defs.find? (·.name == member) == some defItem` or matching `defItem.name == member` and `defItem.code` against `emit C` / `C.symUnfold member`, and examine whether `slotReadCone` 2-hop vs transitive closure suffices for member evaluation!).
  2. Prove a non-vacuous soundness + negative rejection theorem in `Obend/Leaf/Specialize.lean` (e.g. `slotBook_forged_def_rejected` and `slotBook_usable_member_eq` / evaluation agreement when the read cone holds).
  3. Rebuild `Obend.Leaf.Specialize` and all downstream consumers (`Obend.Spec.CrossPackage`, any `tests/` importing it — use `rg "slotBook"` in `lean/`) on `bb2:~/obend-astra-wt-1`. Fix or document every consumer broken by tightening `.slotBook`!

### Joint B: `lean/Obend/Reasons/DialecticalBlame.lean:135-158,855` (Binding Merkle Receipt Openings to `bindings`)
- **Current defect:** `verifyNonEmptyBlindedMultiproof256 (H : Hash) (proof : BlindedMultiproof256) (expectedRoot : Digest256)` never receives `bindings : List (BoundSlot Pin)`. So `buildDialecticalAuditBase` emits `receiptVerifiedAtom` for *any* valid non-empty Merkle opening against `expectedRoot` (and `lean/tests/metasystem/SlotReceiptIntentionRevivalTest.lean:156` passes using an unrelated `sampleLeaves256`!). Also note `IsAuditStratified` duplicating `UnifiedEquilibrium.IsStratifiedBy`.
- **Experiment:**
  1. Inspect how `BlindedMultiproof256` (`Obend/Receipt/Merkle.lean` or wherever defined) exposes opened indices/leaf digests/payloads, and how `BoundSlot Pin` encodes canonical slot-binding identity.
  2. Modify `DialecticalBlame.lean` so receipt verification in `buildDialecticalAuditBase` checks that the opened leaves in `proof` correspond to `bindings` (or canonical binding leaf digests for `bindings`), rejecting unrelated valid Merkle openings!
  3. Compile `Obend.Reasons.DialecticalBlame`, check what breaks in `diagnoseDialecticalBlame_inl_sound` and `tests/metasystem/SlotReceiptIntentionRevivalTest.lean` (and any apex theorems in `quarry/obend-apex.toml` referencing `DialecticalBlame`), repair the test to construct its Merkle tree from actual `bindings`, and verify on `bb2:~/obend-astra-wt-1`!

### Joint C: `lean/Obend/Metatheory/SponsorAndMigration.lean:82,329,395,670` (`stepMachineKnot` vs Real `Core.Machine` Execution)
- **Current defect:** `machineGuestRunner` (line 82) runs `Core.Machine.runBounded` / `Machine.resume`, whereas `machineHeapRegime.stepMetered` calls `stepMachineKnot` (line 329), which ONLY steps initial closed `.fix` or jumps `.binary .add (.nat a) (.nat b)` to `.complete`, returning `none` (0 cycle spend, infinite zero-cost stutter) on all other reducible states!
- **Experiment:**
  1. Inspect `Core/Machine.lean`, `Core/MachineReify.lean` (`reifyMachineDag` and what transitions preserve `reifyMachineDag` + `IEquiv`), `Core/Proofs/Completeness.lean`, and `SponsorAndMigration.lean:329-450`.
  2. Prototype replacing or extending `stepMachineKnot` / `machineHeapRegime` so metered stepping delegates to real `Core.Machine` transitions (`Machine.stepRaw` / `Machine.step` / bounded step) and charges nonzero cycles for transitions taken!
  3. Test compiling `Obend.Metatheory.SponsorAndMigration` on `bb2:~/obend-astra-wt-1`! Specifically test where `reifyMachineDag` + `IEquiv` holds in one shot vs where `reifyMachineDag` fails or administrative stack/heap frames require a general `reifyMachineDag_step_iequiv` lemma in `Core/MachineReify.lean`. Prove as much of the real machine-step bridge as cleanly compiles within budget, and isolate the *exact* lemma statement in `Core/MachineReify.lean` if general mid-flight heap closures need more machinery!

## Deliverable Report (`01-exp-metatheory-core-joints.md`)
Write a thorough, concrete engineering & proof report to `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/01-exp-metatheory-core-joints.md` covering:
1. **Executive Summary Table:** For each of Joints A, B, C — exact files modified in `/tmp/obend-astra-wt-1`, exact `bb2` `lake` commands run & exit codes, what compiled `sorry`-free (`0` axioms), and what broke downstream.
2. **Deep-Dive Findings per Joint (A, B, C):**
   - Exact Lean 4.35 definitions and theorem signatures you wrote/modified.
   - Surprising obstacles discovered only by running Lean 4.35 (e.g., `@[expose]` module boundaries, `slotReadCone` depth vs recursion, `reifyMachineDag` invariants on heap addresses/environments, receipt leaf encoding).
   - Concrete counterexamples that were previously admitted and are now provably refused by your prototype.
3. **Exact Bottom-Up Refactor Order for `dev`:** Precise PR/commit sequence, file-by-file dependencies, and estimated proof surface to land all three joints cleanly onto `obend` `dev` while keeping `obb lint --strict --strict-expose` and `obb apex check --strict-islands` green.
