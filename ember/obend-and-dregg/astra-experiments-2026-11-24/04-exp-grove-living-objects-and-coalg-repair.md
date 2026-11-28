# Living Core4 objects in Vault, Grove conflict coverage, and coalgebraic upgrade repair

Branch `exp/grove-living-objects-and-coalg-repair` · commit `a37ae44608ded562ae56cd5575b39e4f50e53a6e` · base `ea68e7af` · verified on bb2 with Lean 4.35.0.

A Vault checkpoint restored an already allocated, open-recursive prototype and its yielded continuation. Replying with `5` produced `47`. Concurrent structural patches converge by literal graph-state equality. A new or withdrawn edge anywhere beneath a disconnected child appears as a typed conflict at the selected document root. The repair theorem transports every bounded sequence of observations and every related safety floor. The concrete epoch cutover also enforces the new gate’s extra cap after migration.

**Acceptance boundary.** The seven touched Lean modules pass with warnings promoted to errors. All five repository gates exit successfully. The repository linter still reports four pre-existing monolithic-file warnings. The transitive kernel audit finds only Lean’s three standard axioms across the seven modules. The blanket zero-`Classical.choice` request remains unmet on deployed JSON Replay, existing Core4 typing, concrete habitat admission, and several graph correctness proofs using standard ordered-map laws. Raw image restoration, raw Vault cell reads, the executable Grove pipeline, patch commutativity/idempotence, the executable machine observer and the generic upgrade transport pass the choice check. The full output and cause chains follow.

## Reading a live object

The checkpoint cell uses the ordinary `Doc.Content.cell` and the versioned `core4.heap/1` variant with a lowercase hex heap image. Existing graph, page and sharded-world codecs can carry it. The image encodes the heap and its sharing, addresses, environments, current control and continuation frames. Decoding consumes UTF-8 bytes through the strict byte-array hex decoder. Saving checks that the destination atom is fresh and the parent exists or is the root. The world writes the result through its existing versioned, judged page write. Other pages retain their previous lookup. [Doc/GroveLiveObject.lean:52](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveLiveObject.lean:52) [Doc/GroveLiveObject.lean:29](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveLiveObject.lean:29) [Doc/GroveLiveObject.lean:63](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveLiveObject.lean:63) [Core/HeapImage.lean:2521](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Core/HeapImage.lean:2521) [Core/HeapImage.lean:3543](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Core/HeapImage.lean:3543) [Vault/LiveObject.lean:51](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/LiveObject.lean:51)

`Checkpoint A types result` pairs the exact runtime state with erased evidence of its `StateTyping`. `checkpointTurn` builds a registered `core4.checkpoint` extension. `checkpoint_read_after_replay` derives the exact stored state from a successful turn. `checkpoint_resume_after_restore` additionally round-trips the sharded world and proves that a well-typed reply resumes a yielded checkpoint with its computation type. Arbitrary external turn bytes receive syntactic decoding and ordinary Store admission. Reconstructing a typing derivation for arbitrary untrusted bytes would require a separate validator. The type guarantee here follows the state written by a certified producer through replay and restoration. [Doc/GroveLiveObject.lean:69](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveLiveObject.lean:69) [Vault/LiveObject.lean:26](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/LiveObject.lean:26) [Vault/LiveObject.lean:87](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/LiveObject.lean:87) [Vault/Replay.lean:951](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/Replay.lean:951) [Vault/Replay.lean:1256](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/Replay.lean:1256) [Vault/Replay.lean:1286](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/Replay.lean:1286)

## Concurrent graph editing and demand

Each edge is identified by its occurrence UID, source port and destination. A delete carries the edge and the author’s live-edge snapshot. Insert and delete sets are canonical sorted arrays using Obend’s verified linear merge. Union is commutative and idempotent as equality of the stored arrays. A tombstone suppresses its edge occurrence in every delivery order. An unseen edit can therefore be distinguished from an unchanged child present when the cut was authored. Catalog entries are immutable for an editing session. The graph operations take a common vertex catalog, and a missing catalog entry projects to a named conflict. The patches carry edge changes and causal snapshots. The API stores a resolved document program in Vault through `freezeRoot`; persistence of the editable multigraph itself would require an additional wire format. [Doc/Grove.lean:45](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:45) [Doc/Grove.lean:52](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:52) [Doc/Grove.lean:88](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:88) [Doc/Grove.lean:150](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:150) [Doc/GroveEvaluation.lean:126](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveEvaluation.lean:126)

The typed structural fragment consists of application ports and leaves containing arbitrary closed Core4 terms with a typing derivation. Function and argument slots carry the declared arrow/domain type. The projector checks exact Core4 type equality. It represents empty slots, competing edges, multiple incoming parents, missing vertices, type mismatches and cycles explicitly. `project_typed` covers every projection from a valid catalog; `catalogOf_valid` supplies such catalogs from certified entries. The evaluator assigns conflict IDs above ordinary source-hole IDs, then follows the real call-by-need machine. A demanded conflict returns its identity, expected type, source port, cause, machine checkpoint and ID table. An unforced conflict stays dormant. A closed region has identical bounded outcomes under edits outside the region when its incoming **and** outgoing edges agree. Incoming agreement matters because an external parent can introduce a splice. [Doc/Grove.lean:175](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:175) [Doc/Grove.lean:204](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:204) [Doc/Grove.lean:557](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:557) [Doc/Grove.lean:590](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:590) [Doc/GroveEvaluation.lean:24](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveEvaluation.lean:24) [Doc/GroveEvaluation.lean:67](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveEvaluation.lean:67) [Doc/GroveEvaluation.lean:91](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveEvaluation.lean:91)

`DeleteModifyCover` quantifies over an inductive path of any length from the severed child to the edit’s source. It accepts both an unseen live edge and a previously observed edge that was withdrawn. The hypothesis of disconnectedness uses ordinary paths from the selected root, so another incoming edge from an unreachable component does not hide the edit. The worklist proof charges every queued neighbor to the unique expansion of its parent. It establishes that the computed root region is exactly path reachability. The root publishes all covered edits. Its default demand selects the first, while the program and other holes remain separately inspectable. `concurrent_delete_insert` derives coverage in both delivery orders from hypotheses on the common base. Growing tombstones and the snapshot cost of a delete remain real costs. Equality of catalog identity across replicas is an input convention. [Doc/Grove.lean:354](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:354) [Doc/Grove.lean:411](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:411) [Doc/Grove.lean:469](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:469) [Doc/Grove.lean:504](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:504) [Doc/GroveEvaluation.lean:79](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveEvaluation.lean:79)

The design uses Grove’s identity-bearing 2P edge algebra and treats the disconnected-edit warning discussed in §2.3.4 as a proved root obligation. The implementation is a typed Core4 fragment. The paper also gives an Agda-calibrated full-language bidirectional calculus and a decomposition/recomposition theorem. [Grove, §2.3.4](/Users/ember/paperbin/adams-griffis-porter-satish-zhao-omar2025-grove-collaborative-structure-editing.txt:582) · [architecture dossier](/Users/ember/ember/obend-and-dregg/dregg-obend-cv-archaeology-and-gaps.md:149)

## Repair across representations

The module instantiates Obend’s existing polynomial `InitPAlg` and `FinalPCoalg`. For finite input histories the constructors are empty and cons. Folding this constructor algebra is pointwise the identity by induction. For Moore behavior, a history selects the output reached on those inputs. Coalgebra uniqueness is proved at each history. Packaging pointwise statements as equality of functions in the existing universal-property records uses `funext` and audits to `Quot.sound`. The pointwise eta, pointwise behavior uniqueness, heterogeneous bisimulation transport, and envelope floor lift have empty axiom lists. The paper’s configuration results relate two carriers over a common polynomial. Its inductive theory assumes function extensionality and its coalgebra section distinguishes logical and homotopy finality. The branch adds concrete executable instances and upgrade transport to Obend’s existing formalization. [Repair/AlgConfig.lean:89](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/AlgConfig.lean:89) [Repair/CoalgConfig.lean:241](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgConfig.lean:241) [Repair/CoalgebraicRepair.lean:28](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:28) [Repair/CoalgebraicRepair.lean:33](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:33) [Repair/CoalgebraicRepair.lean:66](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:66) [Repair/CoalgebraicRepair.lean:75](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:75) [Plante, Paul, Viola, Kavvos and Ringer](/Users/ember/paperbin/plante-ringer2026-algebraic-coalgebraic-proof-repair-2610.36669.txt:138)

`InputBisim` relates states with different carrier types. Each input preserves the relation and each related pair gives the same observation. `observations` records the initial output and the output after each input. `holds_forever` quantifies over all finite histories, including the empty history. The concrete Core4 coalgebra executes `stepRaw` or `resume` and retains the state when a response does not apply. Its observations distinguish scalar results, waiting, refusal reason, divergence and other terminal values. The relocation theorem relates every machine state to its heap-prefix relocation for every sequence of ticks and replies. These safety and trace results permit divergence. [Repair/CoalgebraicRepair.lean:83](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:83) [Repair/CoalgebraicRepair.lean:96](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:96) [Repair/CoalgebraicRepair.lean:112](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:112) [Repair/CoalgebraicRepair.lean:143](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:143) [Repair/CoalgebraicRepair.lean:161](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:161)

The historical prefix runs on epoch two using the envelope’s anchored version-one gate and the audited habitat’s own transition. Its persistent complement tracks the target state, including a write counter. `recordEpochBisim` proves the relation for every action. The actual cutover then uses `recordCrossHabitatEnvelope.nextGate`, which adds the cap `x ≤ 50`. The historical home floor transfers automatically. The stronger cap must hold at migration because the old gate could admit a larger value. From there, `upgraded_floors_forever` covers **all** later inputs, including refusals. In the concrete execution, historical admission accepts writes of 12 and 80. The upgraded gate accepts the first and refuses the second. [Repair/CoalgebraicRepair.lean:192](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:192) [Repair/CoalgebraicRepair.lean:207](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:207) [Repair/CoalgebraicRepair.lean:239](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:239) [Repair/UpgradeEnvelope.lean:1782](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/UpgradeEnvelope.lean:1782) [Repair/UpgradeEnvelope.lean:1760](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/UpgradeEnvelope.lean:1760)

## Execution evidence

The checked actor constructs `fix (λ self. λ super. prototype (project self) super) 42`. Its guard forces the prototype before the first yield. At 48 raw ticks the saved heap contains a cached prototype and its control is yielded. Reflecting its method after the typed reply follows self back to the inherited target. The fixture encodes and decodes the Replay turn, executes it, encodes and decodes the sharded world, reads the cell, resumes, and executes the continuation. [Teeth/GroveAndRepair.lean:40](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:40) [Teeth/GroveAndRepair.lean:84](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:84) [Teeth/GroveAndRepair.lean:92](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:92) [Teeth/GroveAndRepair.lean:112](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:112)

**cachedPrototype** · [GroveAndRepair.lean:103](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:103)

```text
true
```

**replayObject** · [GroveAndRepair.lean:127](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:127)

```text
Except.ok 47
```

**groveExamples** · [GroveAndRepair.lean:166](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:166)

```text
["17", "Obend.Doc.Grove.Conflict.alternatives [(2, (1, 1), 3), (3, (1, 1), 4)]",
  "Obend.Doc.Grove.Conflict.multiParent 3 [(2, (1, 1), 3), (4, (9, 0), 3)]",
  "Obend.Doc.Grove.Conflict.mismatch 5 (Obend.Core.Ty.Ty.boolean)",
  "Obend.Doc.Grove.Conflict.deletedParentModifiedChild (0, (0, 0), 1) (3, (1, 1), 4)"]
```

**deeperEdits** · [GroveAndRepair.lean:177](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:177)

```text
["Obend.Doc.Grove.Conflict.deletedParentModifiedChild (0, (0, 0), 1) (11, (3, 0), 8)",
  "Obend.Doc.Grove.Conflict.deletedParentModifiedChild (0, (0, 0), 1) (2, (1, 1), 3)"]
```

**otherDemands** · [GroveAndRepair.lean:193](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:193)

```text
["8", "23", "23", "0", "0", "1"]
```

**foreignHoleRefused** · [GroveAndRepair.lean:203](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:203)

```text
true
```

**freezeAndReplay base** · [GroveAndRepair.lean:216](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:216)

```text
Except.ok 17
```

**freezeAndReplay (apply (remove base entry) (apply (insert alternate) base))** · [GroveAndRepair.lean:220](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:220)

```text
Except.error "Obend.Doc.Grove.Conflict.deletedParentModifiedChild (0, (0, 0), 1) (3, (1, 1), 4)"
```

**upgradedReply** · [GroveAndRepair.lean:228](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:228)

```text
Obend.Repair.MachineObservation.natural 47
```

**gatedWrites** · [GroveAndRepair.lean:239](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:239)

```text
(2, 1)
```

Eight `#tooth` mutations were rejected by the kernel. They replaced patch union with projection, ignored demanded holes, dropped the root cover list, returned a fixed untyped projection, disabled Store lookup, disabled audited transitions, reset the relocated machine, or disabled image restoration. The fixture also enforces a choice-free axiom budget on the graph and image operations and on generic repair. [Teeth/GroveAndRepair.lean:230](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Teeth/GroveAndRepair.lean:230)

## Verification and exact axiom output

The isolated bb2 directory received a fresh ordinary copy of the warm Lean artifacts and synchronized source. Each Lean invocation ran under `SWARM_MEM_MAX=16G` and `timeout --kill-after=10s 600s` with `swarm-build`. The narrow build included all seven modules and the existing Vault CLI consumer. Its final line was `Build completed successfully (261 jobs).`. Lean replayed 656 warnings from other modules in this build log. The seven requested modules also passed direct elaboration with `-DwarningAsError=true`.


```text
Obend/Doc/GroveLiveObject OK
Obend/Vault/LiveObject OK
Obend/Vault/Replay OK
Obend/Doc/Grove OK
Obend/Doc/GroveEvaluation OK
Obend/Repair/CoalgebraicRepair OK
Obend/Teeth/GroveAndRepair OK
```

The private and public declaration census used Lean’s `collectAxioms` on every constant attributed to the seven modules, including the pre-existing contents of Replay. It failed on any axiom outside the three standard kernel axioms.


```text
2897 declarations in the seven modules; every transitive axiom belongs to the three standard Lean axioms.
```

| Gate | Result |
| --- | --- |
| `obb lint --repo . --strict --strict-expose --strict-harnesses` | obb lint: repo=. files_scanned=1359 lean_decls=55189 lean_inductives=1101 · totals: 4 findings (0 errors, 4 warnings) |
| `obb cone --repo .` | obb cone: repo=. scan_ms=55.54ms modules=921 (`module`=812, legacy=109) · imports: public=4587 private=6931 meta=374 ／ max_public_cone_depth=54 ／ file_wide_expose(>80L)=2 ／ public_meta_leaks=0 ／ proof_cone_leaks=108 |
| `obb pipeline check --repo . --strict` | obb pipeline check [STAGE_B_SEALED]: repo=. passed=true ready_for_parallel_swarm=true ready_for_claimed=true · ledger_basis: apex_manifest quarry/obend-apex.toml (apex_valid=318/318 unwired_leaf_islands=0) ／ theorem_declarations=22834 · obligations: total=0 sealed=0 open_stage_a=0 consumer_sites=0 ／ smuggled_sorry=0 smuggled_axiom=0 |
| `obb apex check --repo .` | obb apex check [PASS]: repo=. apex_valid=318/318 planned_materialized=3/3 · coverage: apex_cone=623/666 modules (93.5%) ／ wired(apex+exe)=666/666 (100.0%) ／ apex_decls=19380/47267 ／ unwired_leaf_islands=0 |
| `obb harness check --repo .` | obb harness check [PASS]: repo=. schema=v4 checked_files=11 issues=0 |

The four lint warnings are module-length advisories in `Hardware/GeometryCAM`, `Hardware/Gpu/Rdna2/Insts/Vector`, `Trailblaze/CathedralApex`, and `Trailblaze/StageBInstances`. The patch leaves those files at the base revision.

### Kernel output

The following are the actual results of `#print axioms` for the public declarations of the new modules, the new Replay interface, and the existing carriers used for comparison.


```text
'Obend.Doc.Grove.Port' does not depend on any axioms
'Obend.Doc.Grove.Edge' does not depend on any axioms
'Obend.Doc.Grove.Edge.port' does not depend on any axioms
'Obend.Doc.Grove.Edge.target' does not depend on any axioms
'Obend.Doc.Grove.Cut' does not depend on any axioms
'Obend.Doc.Grove.orderOn' does not depend on any axioms
'Obend.Doc.Grove.edgeOrder' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.cutOrder' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.StructurePatch' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.apply' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.apply_comm' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.apply_idem' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.insert' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.liveEdges' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.remove' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.Adjacency' depends on axioms: [propext]
'Obend.Doc.Grove.indexEdges' depends on axioms: [propext]
'Obend.Doc.Grove.index_slot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.index_parent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.Vertex' does not depend on any axioms
'Obend.Doc.Grove.Vertex.type' does not depend on any axioms
'Obend.Doc.Grove.Vertex.Valid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.Catalog' does not depend on any axioms
'Obend.Doc.Grove.Catalog.Valid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.catalogOf' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.catalogOf_valid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.Conflict' does not depend on any axioms
'Obend.Doc.Grove.ConflictHole' does not depend on any axioms
'Obend.Doc.Grove.Marked' does not depend on any axioms
'Obend.Doc.Grove.LiveRoot' does not depend on any axioms
'Obend.Doc.Grove.project' depends on axioms: [propext]
'Obend.Doc.Grove.EdgePath' does not depend on any axioms
'Obend.Doc.Grove.RootPath' does not depend on any axioms
'Obend.Doc.Grove.portType' depends on axioms: [propext]
'Obend.Doc.Grove.liveRoot' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.DeleteModifyCover' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.concurrent_delete_insert' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.HasType' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.project_typed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.project_frame' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.HoleTable' does not depend on any axioms
'Obend.Doc.Grove.HoleTable.lookup' does not depend on any axioms
'Obend.Doc.Grove.Marked.lower' does not depend on any axioms
'Obend.Doc.Grove.Observation' does not depend on any axioms
'Obend.Doc.Grove.observe' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.evaluate' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.demanded_hole' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.evaluate_hole' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.LiveRoot.demand' does not depend on any axioms
'Obend.Doc.Grove.covered_demand' depends on axioms: [propext, Quot.sound]
'Obend.Doc.Grove.evaluate_disjoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.Marked.resolve' does not depend on any axioms
'Obend.Doc.Grove.resolved_typed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.Grove.freezeRoot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.LiveObject.decodeImageText' depends on axioms: [propext, Quot.sound]
'Obend.Doc.LiveObject.decodeImageText_encode' depends on axioms: [propext, Quot.sound]
'Obend.Doc.LiveObject.checkpointCell' depends on axioms: [propext, Quot.sound]
'Obend.Doc.LiveObject.restore' depends on axioms: [propext, Quot.sound]
'Obend.Doc.LiveObject.allocate' depends on axioms: [propext, Quot.sound]
'Obend.Doc.LiveObject.Checkpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.LiveObject.save' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Doc.LiveObject.load' depends on axioms: [propext, Quot.sound]
'Obend.Doc.LiveObject.load_allocate' depends on axioms: [propext, Quot.sound]
'Obend.Doc.LiveObject.resumeAt' depends on axioms: [propext, Quot.sound]
'Obend.Doc.LiveObject.resumeAt_typed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.LiveObject.Write' does not depend on any axioms
'Obend.Vault.LiveObject.Write.encode' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.LiveObject.Write.decode' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.LiveObject.Write.decode_encode' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.LiveObject.Write.version' depends on axioms: [propext, Quot.sound]
'Obend.Vault.LiveObject.Write.land' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.LiveObject.Write.land_frame' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.LiveObject.readAt' depends on axioms: [propext, Quot.sound]
'Obend.Vault.LiveObject.readAt_land' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Repair.PathPos' does not depend on any axioms
'Obend.Repair.pathConstruct' does not depend on any axioms
'Obend.Repair.pathFold' does not depend on any axioms
'Obend.Repair.path_eta' does not depend on any axioms
'Obend.Repair.pathInitial' depends on axioms: [Quot.sound]
'Obend.Repair.Moore' does not depend on any axioms
'Obend.Repair.afterInputs' does not depend on any axioms
'Obend.Repair.behavior' does not depend on any axioms
'Obend.Repair.behaviorCoalg' does not depend on any axioms
'Obend.Repair.behavior_unique' does not depend on any axioms
'Obend.Repair.behaviorFinal' depends on axioms: [Quot.sound]
'Obend.Repair.InputBisim' does not depend on any axioms
'Obend.Repair.InputBisim.after' does not depend on any axioms
'Obend.Repair.observations' does not depend on any axioms
'Obend.Repair.InputBisim.trace' does not depend on any axioms
'Obend.Repair.holds_forever' does not depend on any axioms
'Obend.Repair.coinductiveUpgradeTransport' does not depend on any axioms
'Obend.Repair.MachineInput' does not depend on any axioms
'Obend.Repair.MachineObservation' does not depend on any axioms
'Obend.Repair.machineObservation' depends on axioms: [propext]
'Obend.Repair.machineCoalgebra' depends on axioms: [propext, Quot.sound]
'Obend.Repair.relocatedMachineBisim' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Repair.relocatedTrace' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Repair.UpgradeEnvelope.floor_forever' does not depend on any axioms
'Obend.Repair.recordEpoch' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Repair.auditedEpoch' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Repair.recordEpochBisim' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Repair.audited_home_forever' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Repair.upgraded_floors_forever' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.Replay.liveObjectExt' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.Replay.checkpointTurn' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.Replay.checkpoint_replays' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.Replay.checkpoint_read_after_replay' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.Replay.checkpoint_resume_after_restore' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Core.HeapImage.encodeHeapImage' depends on axioms: [propext, Quot.sound]
'Obend.Core.HeapImage.decodeHeapImage' depends on axioms: [propext]
'Obend.Core.HeapImage.decodeHeapImage_encodeHeapImage' depends on axioms: [propext, Quot.sound]
'Obend.Core.Check.PartialTyping' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Core.MachineTyping.StateTyping' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.Store.writeTexts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Obend.Vault.Replay.stepTurn' depends on axioms: [propext, Classical.choice, Quot.sound]
'Lean.Json' depends on axioms: [propext, Classical.choice, Quot.sound]
```

### Why choice remains visible

Lean includes constants mentioned in types and erased proofs. In particular, the existing `StateTyping` relation reaches standard order proofs and the deployed Replay wire type `Lean.Json` reaches the implementation of string ordering. The graph proofs also use standard ordered-map laws. The following dependency paths were collected directly from the compiled environment.


```text
[Obend.Doc.Grove.DeleteModifyCover,
 _private.Obend.Doc.Grove.0.Obend.Doc.Grove.edgeIndex_contains,
 Nat.instTransOrd,
 Std.TransOrd.compareOfLessAndEq_of_antisymm_of_trans_of_total_of_not_le,
 lt_iff_not_gt_and_ne_of_antisymm_of_total_of_not_le,
 _private.Init.Data.Ord.Basic.0.lt_iff_not_gt_and_ne_of_antisymm_of_total_of_not_le._simp_1_1,
 Classical.not_not,
 Classical.propDecidable,
 Classical.choice]
[Obend.Doc.Grove.evaluate_disjoint,
 Obend.Doc.Grove.project_frame,
 Obend.Doc.Grove.index_slot,
 Nat.instTransOrd,
 Std.TransOrd.compareOfLessAndEq_of_antisymm_of_trans_of_total_of_not_le,
 lt_iff_not_gt_and_ne_of_antisymm_of_total_of_not_le,
 _private.Init.Data.Ord.Basic.0.lt_iff_not_gt_and_ne_of_antisymm_of_total_of_not_le._simp_1_1,
 Classical.not_not,
 Classical.propDecidable,
 Classical.choice]
[Obend.Doc.Grove.project_typed,
 Obend.Doc.Grove.Vertex.Valid,
 Obend.Core.Check.PartialTyping,
 Obend.Core.Check.PartialTyping.conversion,
 Obend.Core.Check.sameType,
 Obend.Core.EquiRecursiveAgreement.agrees,
 Obend.Core.TypeGraph.candidate,
 Obend.Core.FinitePresentation.ClosedSupport.agreement,
 Obend.Core.FiniteBisimulation.visitedSame,
 Obend.Core.FiniteBisimulation.worklist,
 Obend.Core.FiniteBisimulation.worklist._unary,
 Fin.instLinearOrderPackage,
 Std.LinearOrderPackage.ofLE,
 Std.LinearOrderPackage.ofLE._proof_2,
 Std.instLawfulOrderMaxOfIsLinearPreorderOfLawfulOrderLeftLeaningMax,
 Classical.propDecidable,
 Classical.choice]
[Obend.Core.MachineTyping.StateTyping,
 Obend.Core.MachineTyping.StateTyping.mk,
 Obend.Core.MachineTyping.StackTyping,
 Obend.Core.MachineTyping.StackTyping.conversion,
 Obend.Core.Check.sameType,
 Obend.Core.EquiRecursiveAgreement.agrees,
 Obend.Core.TypeGraph.candidate,
 Obend.Core.FinitePresentation.ClosedSupport.agreement,
 Obend.Core.FiniteBisimulation.visitedSame,
 Obend.Core.FiniteBisimulation.worklist,
 Obend.Core.FiniteBisimulation.worklist._unary,
 Fin.instLinearOrderPackage,
 Std.LinearOrderPackage.ofLE,
 Std.LinearOrderPackage.ofLE._proof_2,
 Std.instLawfulOrderMaxOfIsLinearPreorderOfLawfulOrderLeftLeaningMax,
 Classical.propDecidable,
 Classical.choice]
[Obend.Vault.LiveObject.Write.encode,
 Lean.Json,
 Lean.Json.obj,
 String.instOrd,
 String.compare,
 String.decidableLT,
 String.toList,
 String.Internal.toArray,
 String.Internal.toArray._proof_1,
 ByteArray.isSome_utf8Decode?_iff,
 _private.Init.Data.String.Basic.0.ByteArray.isSome_utf8Decode?go_iff,
 ByteArray.utf8DecodeChar?_eq_utf8DecodeChar?_extract,
 _private.Init.Data.String.Decode.0.ByteArray.utf8DecodeChar?_eq_utf8DecodeChar?_extract._proof_1_7,
 Classical.propDecidable,
 Classical.choice]
[Obend.Vault.LiveObject.Write.land,
 Obend.Vault.Store.writeTexts,
 Obend.Vault.judgeAll,
 Obend.Vault.judgeAll._f,
 Obend.Vault.judgePrepared,
 Obend.Vault.judgePreparedFrom,
 Obend.Vault.scalarFields,
 String.Slice.Pattern.ToForwardSearcher.DefaultForwardSearcher.instIteratorLoopIdSearchStep,
 Std.IteratorLoop.defaultImplementation,
 Std.IterM.DefaultConsumers.forIn',
 WellFounded.extrinsicFix₃,
 WellFounded.extrinsicFix,
 Classical.propDecidable,
 Classical.choice]
[Obend.Repair.relocatedMachineBisim,
 Obend.Repair.stepRaw_liftContinuationState,
 Obend.Core.Term.splitValues_map,
 Obend.Core.Term.splitValues_map._f,
 Obend.Core.Term.find?_map_snd,
 Obend.Core.Term.find?_map_snd._f,
 String.instTransOrd,
 String.le_antisymm,
 List.le_antisymm,
 Classical.propDecidable,
 Classical.choice]
[Obend.Repair.recordEpochBisim,
 Obend.Judge.Genealogy.Store.set,
 Obend.Judge.Genealogy.Store.set._f,
 String.decidableLT,
 String.toList,
 String.Internal.toArray,
 String.Internal.toArray._proof_1,
 ByteArray.isSome_utf8Decode?_iff,
 _private.Init.Data.String.Basic.0.ByteArray.isSome_utf8Decode?go_iff,
 ByteArray.utf8DecodeChar?_eq_utf8DecodeChar?_extract,
 _private.Init.Data.String.Decode.0.ByteArray.utf8DecodeChar?_eq_utf8DecodeChar?_extract._proof_1_7,
 Classical.propDecidable,
 Classical.choice]
```

## Exact theorem signatures and source locations

Signatures retain the namespaces and local opens of their source modules.

### Doc/GroveLiveObject.lean

[Doc/GroveLiveObject.lean:33](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveLiveObject.lean:33)

```lean
@[simp] theorem decodeImageText_encode (s : State) :
    decodeImageText (byteArrayToHex (encodeHeapImage s)) = some s
```

[Doc/GroveLiveObject.lean:80](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveLiveObject.lean:80)

```lean
theorem load_allocate
    {g saved : Graph} {atId parent : AtomId} {name : String} {s : State}
    (ok : allocate g atId parent name s = some saved) :
    load saved atId = some s
```

[Doc/GroveLiveObject.lean:101](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveLiveObject.lean:101)

```lean
theorem resumeAt_typed {A : Assumptions} {types : AddressTypes} {P R T : Ty}
    {g saved : Graph} {atId parent plan : Nat} {name : String} {s : State}
    (typed : StateTyping A types s (.computation P R T))
    (ok : save g atId parent name ⟨s, ⟨typed⟩⟩ = some saved)
    (yielded : s.control = .yielded plan) {reply : Term} {uses : Uses}
    (checked : PartialTyping A [] reply R uses) :
    ∃ next, resumeAt saved atId reply = some next ∧ resume reply s = some next ∧
      Nonempty (StateTyping A types next (.computation P R T))
```

### Vault/LiveObject.lean

[Vault/LiveObject.lean:35](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/LiveObject.lean:35)

```lean
theorem Write.decode_encode (w : Write) : Write.decode w.encode = .ok w
```

[Vault/LiveObject.lean:51](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/LiveObject.lean:51)

```lean
theorem Write.land_frame {w : Write} {s t : Store} (ok : w.land s = .ok t)
    {n : String} (other : n ≠ w.page) : t.page? n = s.page? n
```

[Vault/LiveObject.lean:87](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/LiveObject.lean:87)

```lean
theorem readAt_land {w : Write} {s t : Store} (ok : w.land s = .ok t) :
    readAt t w.page w.atom = some w.state
```

### Vault/Replay.lean

[Vault/Replay.lean:1260](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/Replay.lean:1260)

```lean
theorem checkpoint_replays (w : World) {A types ty} (page : String) (atom parent : Nat)
    (name : String) (c : Obend.Doc.LiveObject.Checkpoint A types ty) :
    let op : LiveObject.Write := ⟨page, atom, parent, name, c.state⟩
    stepTurn w (checkpointTurn page atom parent name c) =
      liftStep ((op.land w.store).map fun s => { w with store := s })
```

[Vault/Replay.lean:1269](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/Replay.lean:1269)

```lean
theorem checkpoint_read_after_replay {w w' : World} {o : Outcome} {A types ty}
    {page : String} {atom parent : Nat} {name : String} (c : Obend.Doc.LiveObject.Checkpoint A types ty)
    (ok : stepTurn w (checkpointTurn page atom parent name c) = .ok (w', o)) :
    LiveObject.readAt w'.store page atom = some c.state
```

[Vault/Replay.lean:1286](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Vault/Replay.lean:1286)

```lean
theorem checkpoint_resume_after_restore {w w' : World} {o : Outcome} {A types P R T}
    {page : String} {atom parent plan : Nat} {name : String}
    (c : Obend.Doc.LiveObject.Checkpoint A types (.computation P R T))
    (ok : stepTurn w (checkpointTurn page atom parent name c) = .ok (w', o))
    (yielded : c.state.control = .yielded plan) {reply : Obend.Core.Term.Term} {uses : Uses}
    (checked : PartialTyping A [] reply R uses) :
    ∃ next, ((ChunkedWorld.decodeShardedWorld (ChunkedWorld.encodeShardedWorld w')).toOption.bind
        (fun world => (LiveObject.readAt world.store page atom).bind (resume reply))) = some next ∧
      Nonempty (StateTyping A types next (.computation P R T))
```

### Doc/Grove.lean

[Doc/Grove.lean:52](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:52)

```lean
theorem apply_comm (p q g : StructurePatch) : apply p (apply q g) = apply q (apply p g)
```

[Doc/Grove.lean:58](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:58)

```lean
theorem apply_idem (p g : StructurePatch) : apply p (apply p g) = apply p g
```

[Doc/Grove.lean:115](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:115)

```lean
theorem index_slot (edges : List Edge) (p : Port) :
    (indexEdges edges).slots.getD p [] = edges.filter (fun e => e.port == p)
```

[Doc/Grove.lean:124](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:124)

```lean
theorem index_parent (edges : List Edge) (v : Nat) :
    (indexEdges edges).parents.getD v [] = edges.filter (fun e => e.target == v)
```

[Doc/Grove.lean:163](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:163)

```lean
theorem catalogOf_valid (entries : List (AtomId × {v : Vertex // v.Valid})) :
    (catalogOf entries).Valid
```

[Doc/Grove.lean:469](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:469)

```lean
theorem DeleteModifyCover (nodes : Catalog) (expected : Port → Ty)
    (rootPort : Port) (g : StructurePatch) (cut : Cut) (edit : Edge)
    (deleted : cut ∈ g.removed.val.toList)
    (changed : (edit ∈ liveEdges g ∧ edit ∉ cut.2) ∨ (edit ∈ cut.2 ∧ edit ≠ cut.1 ∧ edit ∉ liveEdges g))
    (inside : EdgePath (liveEdges g) cut.1.target edit.port.1)
    (detached : ¬ RootPath (liveEdges g) rootPort cut.1.target) :
    ⟨cut.1.port, portType nodes expected cut.1.port, .deletedParentModifiedChild cut.1 edit⟩ ∈
      (liveRoot nodes expected rootPort g).detached
```

[Doc/Grove.lean:504](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:504)

```lean
theorem concurrent_delete_insert (nodes : Catalog) (expected : Port → Ty)
    (rootPort : Port) (base : StructurePatch) (edge edit : Edge)
    (parentLive : edge ∈ liveEdges base)
    (onlyParent : ∀ other ∈ liveEdges base, other.target = edge.target → other = edge)
    (fresh : edit ∉ base.inserted.val.toList) (neverDeleted : ∀ cut ∈ base.removed.val.toList, cut.1 ≠ edit)
    (childEdit : edit.port.1 = edge.target) (noLoop : edit.target ≠ edge.target) :
    let d := remove base edge
    let p := insert edit
    let h : ConflictHole := ⟨edge.port, portType nodes expected edge.port, .deletedParentModifiedChild edge edit⟩
    h ∈ (liveRoot nodes expected rootPort (apply d (apply p base))).detached ∧
    h ∈ (liveRoot nodes expected rootPort (apply p (apply d base))).detached
```

[Doc/Grove.lean:557](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:557)

```lean
theorem project_typed (nodes : Catalog) (valid : nodes.Valid) (idx : Adjacency)
    (fuel : Nat) (seen : List Nat) (p : Port) (ty : Ty) :
    HasType (project nodes idx fuel seen p ty) ty
```

[Doc/Grove.lean:590](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/Grove.lean:590)

```lean
theorem project_frame (nodes : Catalog) (a b : StructurePatch)
    (region : Nat → Prop)
    (incident : ∀ e : Edge, region e.port.1 ∨ region e.target →
      (e ∈ liveEdges a ↔ e ∈ liveEdges b))
    (closed : ∀ e ∈ liveEdges a, region e.port.1 → region e.target)
    (fuel : Nat) (seen : List Nat) (p : Port) (ty : Ty) (hp : region p.1) :
    project nodes (indexEdges (liveEdges a)) fuel seen p ty =
    project nodes (indexEdges (liveEdges b)) fuel seen p ty
```

### Doc/GroveEvaluation.lean

[Doc/GroveEvaluation.lean:67](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveEvaluation.lean:67)

```lean
theorem demanded_hole (table : HoleTable) (limits : Limits) (ticks : Nat)
    {s : State} {id : Nat} {subst : List Term} {env : Environment} {h : ConflictHole}
    (demand : s.control = .evaluate (.hole id subst) env) (named : table.lookup id = some h) :
    observe table limits ticks s = .conflict h s table
```

[Doc/GroveEvaluation.lean:73](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveEvaluation.lean:73)

```lean
theorem evaluate_hole (h : ConflictHole) (limits : Limits) (ticks : Nat) :
    evaluate (.hole h) limits ticks = .conflict h (initial (.hole 0 [])) ⟨0, #[h]⟩
```

[Doc/GroveEvaluation.lean:84](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveEvaluation.lean:84)

```lean
theorem covered_demand (r : LiveRoot) {h : ConflictHole} {rest : List ConflictHole}
    (visible : r.detached = h :: rest) (limits : Limits) (ticks : Nat) :
    evaluate r.demand limits ticks = .conflict h (initial (.hole 0 [])) ⟨0, #[h]⟩
```

[Doc/GroveEvaluation.lean:91](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveEvaluation.lean:91)

```lean
theorem evaluate_disjoint (nodes : Catalog) (a b : StructurePatch)
    (region : Nat → Prop)
    (incident : ∀ e : Edge, region e.port.1 ∨ region e.target →
      (e ∈ liveEdges a ↔ e ∈ liveEdges b))
    (closed : ∀ e ∈ liveEdges a, region e.port.1 → region e.target)
    (p : Port) (ty : Ty) (hp : region p.1) (limits : Limits) (ticks : Nat) :
    evaluate (project nodes (indexEdges (liveEdges a)) nodes.size [] p ty) limits ticks =
    evaluate (project nodes (indexEdges (liveEdges b)) nodes.size [] p ty) limits ticks
```

[Doc/GroveEvaluation.lean:108](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveEvaluation.lean:108)

```lean
theorem resolved_typed {m : Marked} {ty : Ty} (typed : HasType m ty) {t : Term}
    (ok : m.resolve = .ok t) : PartialTyping {} [] t ty []
```

[Doc/GroveEvaluation.lean:126](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Doc/GroveEvaluation.lean:126)

```lean
def freezeRoot (nodes : Catalog) (valid : nodes.Valid) (entry : Port → Ty) (p : Port)
    (g : StructurePatch) : Except ConflictHole (LiveObject.Checkpoint {} [] (portType nodes entry p))
```

### Repair/CoalgebraicRepair.lean

[Repair/CoalgebraicRepair.lean:28](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:28)

```lean
theorem path_eta {I : Type} (path : List I) : pathFold pathConstruct path = path
```

[Repair/CoalgebraicRepair.lean:33](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:33)

```lean
def pathInitial (I : Type) : InitPAlg (Option I) PathPos (List I)
```

[Repair/CoalgebraicRepair.lean:66](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:66)

```lean
theorem behavior_unique {I O X : Type} (src : Moore I O X) (h : X → List I → O)
    (law : ∀ x, (behaviorCoalg I O).out (h x) = PolyF.map h (src.out x))
    (x : X) (path : List I) : h x path = behavior src x path
```

[Repair/CoalgebraicRepair.lean:75](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:75)

```lean
def behaviorFinal (I O : Type) : FinalPCoalg O (fun _ => I) (List I → O)
```

[Repair/CoalgebraicRepair.lean:88](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:88)

```lean
theorem InputBisim.after {I O X Y : Type} {a : Moore I O X}
    {b : Moore I O Y} {R : X → Y → Prop} (sim : InputBisim a b R)
    (path : List I) {x y} (xy : R x y) : R (afterInputs a x path) (afterInputs b y path)
```

[Repair/CoalgebraicRepair.lean:100](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:100)

```lean
theorem InputBisim.trace {I O X Y : Type} {a : Moore I O X}
    {b : Moore I O Y} {R : X → Y → Prop} (sim : InputBisim a b R)
    (path : List I) {x y} (xy : R x y) : observations a x path = observations b y path
```

[Repair/CoalgebraicRepair.lean:112](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:112)

```lean
theorem coinductiveUpgradeTransport {I O X Y : Type} {a : Moore I O X}
    {b : Moore I O Y} {R : X → Y → Prop} (sim : InputBisim a b R)
    {x y} (xy : R x y) {old : X → Prop} {new : Y → Prop}
    (floor : ∀ {s t}, R s t → old s → new t) :
    (∀ path, behavior a x path = behavior b y path) ∧
    (∀ path, observations a x path = observations b y path) ∧
    (holds_forever a old x → holds_forever b new y)
```

[Repair/CoalgebraicRepair.lean:148](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:148)

```lean
theorem relocatedMachineBisim (pre : Array Cell) :
    InputBisim machineCoalgebra machineCoalgebra (fun s t => t = liftContinuationState pre s)
```

[Repair/CoalgebraicRepair.lean:161](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:161)

```lean
theorem relocatedTrace (pre : Array Cell) (s : State) (inputs : List MachineInput) :
    observations machineCoalgebra s inputs =
      observations machineCoalgebra (liftContinuationState pre s) inputs
```

[Repair/CoalgebraicRepair.lean:170](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:170)

```lean
theorem UpgradeEnvelope.floor_forever {H K : Habitat} {C E F I O : Type}
    (env : UpgradeEnvelope H K C E F) (a : Moore I O H.State)
    (b : Moore I O (K.State × C))
    (sim : InputBisim a b (fun x y => env.lens.Consistent x y.2 y.1))
    (x : H.State) (φ : H.Floor) (safe : holds_forever a (H.holds φ) x) :
    holds_forever b (fun y => K.holds (env.liftFloor φ) y.1) (env.lens.initRight x)
```

[Repair/CoalgebraicRepair.lean:192](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:192)

```lean
theorem recordEpochBisim (φ : RecFloor) : InputBisim (recordEpoch φ) (auditedEpoch (anchorAuditedGate genesisRecordGate) φ)
    (fun s t => recordCrossHabitatEnvelope.lens.Consistent s t.2 t.1)
```

[Repair/CoalgebraicRepair.lean:207](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:207)

```lean
theorem audited_home_forever :
    holds_forever (auditedEpoch (anchorAuditedGate genesisRecordGate) (.home 4)) (fun st => RecFloor.holds (.home 4) st.1.1)
      (recordCrossHabitatEnvelope.lens.initRight ⟨[], [], []⟩)
```

[Repair/CoalgebraicRepair.lean:239](/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair/lean/Obend/Repair/CoalgebraicRepair.lean:239)

```lean
theorem upgraded_floors_forever (prefixInputs : List RecAct)
    (capAtMigration : RecFloor.holds (.cap "x" 50)
      (afterInputs (recordEpoch (.home 4)) ⟨[], [], []⟩ prefixInputs)) :
    let start := recordCrossHabitatEnvelope.lens.initRight ⟨[], [], []⟩
    let migrated := afterInputs (auditedEpoch (anchorAuditedGate genesisRecordGate) (.home 4)) start prefixInputs
    holds_forever (auditedEpoch recordCrossHabitatEnvelope.nextGate (.home 4))
      (fun t => RecFloor.holds (.home 4) t.1.1 ∧ RecFloor.holds (.cap "x" 50) t.1.1) migrated
```

## Build directory

The dedicated bb2 build directory, including its private copy of the warm cache, was removed after verification. The shared seed directory was left in place.
