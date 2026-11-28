# Astra Deep-Craft Obend Build O-A4: Unified `Core4`-in-`Vault` Living Objects, Grove Typed Conflict Holes (`POPL '25`), & Plante–Ringer Univalence-Free `(Co)algebra` Proof Repair (`Oct '26`)

You are working in isolated git worktree `/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair` on branch `exp/grove-living-objects-and-coalg-repair` (based on `dev @ ea68e7af`).

## Hard Rules (`GEMINI.md`, `~/dev/obend/AGENTS.md`, `~/swarm/RULES.md`)
- **NEVER run `lake`, `lean`, `cargo`, or `rustc` on macOS!**
- Sync your edits to an isolated directory on `bb2` (`/home/build/obend-a4`) seeded with a fresh copy (NEVER `cp -al` `.lake` hardlinks! Copy or rsync `.lake/build` without `-l`, or rsync source files onto a dedicated `/home/build/obend-a4` worktree with `cp -r /home/build/obend-unified-verify/lean/.lake /home/build/obend-a4/lean/.lake`) and run narrow `SWARM_MEM_MAX=16G swarm-build lake build <Module>` + `/Users/ember/.cargo/bin/obb lint --strict --strict-expose` checks!
- **`seL4` / `obebuilder` Proof Bar**: `0 sorry`, `0 axiom`, `0 Classical.choice` on computational/canonical paths (`#print axioms`), no vacuous `P -> P` wrappers, no `*V2` twin modules when extending an existing carrier works cleanly, and zero internal swarm/model codenames in identifiers, comments, or commit messages.

## Context & Architectural Gap (`~/ember/` Primary Dossiers)
Read these three files first:
1. `/Users/ember/ember/obend-and-dregg/dregg-obend-cv-archaeology-and-gaps.md` (lines 149–180: the `Core4` `Term.prototype` vs `Vault.Store` first-order `Data` schism!)
2. `/Users/ember/ember/literature-2026-11/r2-live-images-worlds-and-semantic-patches.md` (Grove POPL 2025 2P-Set AST multigraphs with typed conflict holes + the disconnected-subtree delete/modify stranding bug!)
3. `/Users/ember/ember/literature-2026-11/r4-dbsp-lionsos-durable-os-egglog-proof-repair.md` (Plante & Ringer Oct 2026, `2610.36669`, univalence-free `(co)algebra` proof & state repair via `WTypeConfig ≃ InitAlg P C` and `MTypeCoConfig ≃ FinalCoalg P C`!)

## Mission: Build Two Foundational `obend` Capabilities Over Real Existing Carriers
1. **Close the `Core4` ↔ `Vault` Schism + Grove Commutative Graph Patches With Covering-Safe Typed Conflict Holes (`Obend/Doc/GroveLiveObject.lean` or extending `Obend/Doc/Merge.lean` & `Obend/Core/HeapImage.lean`)**:
   - Bridge `Core4` executable `HeapImage` / `Term.prototype` cells into `Vault` (`Doc.Graph` / `Vault.Replay`) so a Vault cell can hold a live, resumable open-recursive `Core4` object + `StateTyping`-backed continuation checkpoint (not just dead markdown or first-order `Data` rejecting `.executableValue`!).
   - Build commutative **Grove (`POPL 2025`) 2P-Set Structure Patches** over typed `Core4` / `Doc` terms where concurrent incompatible edits (`f(a)` vs `f(b)`, multi-parent splice, type mismatch) internalize directly into **first-class typed conflict holes** inside a total evaluator (`Term.hole` / `ConflictHole`), proving:
     1. **Patch Commutativity & Idempotence** (`apply p1 (apply p2 G) = apply p2 (apply p1 G)`),
     2. **Total Evaluation & Hole Localization** (disjoint subtrees evaluate to identical ground values while touching a conflict hole yields a named `ConflictHole` suspension rather than aborting the world!), AND
     3. **Curing Grove's Disconnected-Subtree Stranding Bug**: Prove a `DeleteModifyCover` theorem showing that concurrent edge-deletion + child-modification is visibly surfaced as a `DeletedParentModifiedChild` conflict hole on the live root rather than silently stranding edits in an unreachable `NP` graveyard!
2. **Univalence-Free `(Co)algebra` Proof & State-Machine Repair (`Obend/Repair/CoalgebraicRepair.lean`, connecting directly to `Obend/Repair/UpgradeEnvelope.lean` & `Obend/Core/Machine.lean`)**:
   - Following Plante & Ringer (`Oct 2026`), formalize constructive polynomial container `InitAlg P C` (inductive schemas, with `Eta` derived constructively without `funext`/`univalence` where representable or explicit observational bisimilarity!) and `FinalCoalg P C` / indexed coalgebraic simulations over **actual `Core.Machine.State` / `UpgradeEnvelope` transitions**!
   - Prove an executable **Coinductive Upgrade Transport Theorem**: given an `UpgradeEnvelope` coalgebra homomorphism / bisimulation lift between Epoch $A$ and Epoch $B$ over `Core.Machine` (or `Habitat` / `ValidVerifierLoop`), safety/floor invariants (`holds_forever`) and bounded execution traces transport mechanically across the representation change with **`0` custom axioms and `0` univalence**!
3. **Verify & Report**:
   - Compile & verify all new/touched Lean modules on `bb2` (`0` errors, `0` warnings, `0 sorryAx`, `obb lint --strict --strict-expose` clean), commit cleanly on `exp/grove-living-objects-and-coalg-repair`, clean up any extra `bb2` temp build artifacts once verified, and write a comprehensive report (`file:line`, exact theorem signatures, `#print axioms` output, and concrete execution examples) to `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/04-exp-grove-living-objects-and-coalg-repair.md`!
