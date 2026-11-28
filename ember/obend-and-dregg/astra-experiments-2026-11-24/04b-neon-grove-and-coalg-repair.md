# `O-A4` Musical-Chairs Upgrade: Full `Core.Term` Grove, Localized Demand, Checked Living-Object Wire Replay, & Tightened Coalgebraic Repair

- **Branch:** `feat/grove-full-core-and-coalg-repair`
- **Commit:** `efd74a7b91f9247b10bdc6aa91edabcb17be5ff2` (parent: `a37ae44608ded562ae56cd5575b39e4f50e53a6e`)
- **Worktree:** `/Users/ember/dev/obend-wt/a4-grove-living-objects-and-coalg-repair`
- **Remote Verification Host:** `bb2:/home/build/obend-a4` (Lean 4.35.0, `SWARM_MEM_MAX=16G`, `timeout --kill-after=10s 600s`)

## Executive Summary

All four carrier shortcuts flagged in `carbon-musical-chairs-over-astra-o4-o6.md` (Section 1) for `O-A4` have been closed in place across the 7 target Lean modules with **`0` errors**, **`0` warnings** under `-DwarningAsError=true`, **`0 sorryAx`**, **`0` custom axioms**, **`0` `#tooth` in library modules**, and **`5/5` repository `obb` gates passing**:

1. **`Doc/GroveLiveObject.lean`, `Vault/LiveObject.lean`, & `Vault/Replay.lean` (All 3 Seams Closed):**
   - **Zero-`List UInt8` `ByteArray` hex & zero double-hex:** `encodeImageHex` / `decodeImageHex` (`Doc/GroveLiveObject.lean:62-68`) encode directly via `Codec.Hex.byteArrayToHexAscii` + a direct choice-free `ByteArray.IsValidUTF8` loop proof (`validUTF8_push_nibble` / `byteArrayToHexAsciiLoop_validUTF8`) and decode via `Codec.Hex.hexByteArrayStrict?`. `checkpointCell` (`Doc/GroveLiveObject.lean:1160`) stores raw `ByteArray` images directly in `Content.cell`'s `receipt : Option ByteArray` field alongside a 256-bit `cSHAKE256` `heapImageCidBytes` pin in `pins`, eliminating double-hex serialization through `Doc.Graph` and `ShardedWorld`.
   - **In-place multi-turn superseding:** `allocate` (`Doc/GroveLiveObject.lean:1209`) and `advance` (`Doc/GroveLiveObject.lean:1223`) now support both fresh allocation AND in-place advancement of an existing live checkpoint atom across turns (`allocate_advances_live`, `load_allocate_ne`, `allocate_refuses_non_checkpoint`, `checkpoint_advance_across_turns` at `Vault/Replay.lean:1305`). Tombstoned atoms and non-checkpoint atoms at `atId` remain refused.
   - **Closed erased-ghost typing bypass on wire decode:** `StateCert` and `verifyStateCert` / `checkStateCert` (`Doc/GroveLiveObject.lean:926-942`) verify `LexicalInvariant`, `BusyInvariant`, `FinalStackInvariant`, and full `StateTyping` (covering all 14 `FrameTyping` constructors, heap cells, values, and control states via `Obend.Core.Bidirectional`). `Vault.LiveObject.Write` carries a serialized `StateCert` on the JSON wire (`Vault/LiveObject.lean:86-107`), `Write.decode` / `liveObjectExt.decode` actively re-verifies `checkStateCert cert state = true` on every untrusted wire payload, and `liveObjectExt_step_typed` (`Vault/Replay.lean:1270`) proves every accepted `.ext "core4.checkpoint"` turn yields a kernel `StateTyping` derivation.

2. **`Doc/Grove.lean` & `Doc/GroveEvaluation.lean` (Full `Core.Term`, `Doc.Graph` Bridge, Localized Demand, & Transitive Coverage):**
   - **Full `Core.Term` collaborative vertices & typed ports:** `Vertex` (`Doc/Grove.lean:153`) and `Marked` (`Doc/Grove.lean:245`) extend beyond binary `.app` spines to `leaf`, `var`, `lam`, `app`, `letBind`, `fix`, `mix`, `prototype`, `projectProto`, `reflectProto`, n-ary `record`, `get`, `binary`, and `ifBool`, with context-aware `project_typed` (`Doc/Grove.lean:891`), `project_frame` (`Doc/Grove.lean:976`), and `resolved_typed_ctx` / `resolved_typed` (`Doc/GroveEvaluation.lean:381, 592`).
   - **Lossless `StructurePatch ↔ Obend.Doc.Graph` bridge:** `toDocGraph` / `ofDocGraph` (`Doc/Grove.lean:1102-1129`) materialize Grove edges and tombstoned cuts as `Obend.Doc.Graph` `.cell` atoms, `dead` tombstones, and real `Graph.edges`, with proved round-trip `ofDocGraph_toDocGraph` (`Doc/Grove.lean:1170`), direct edge equivalence `toDocGraph_edge_iff` (`Doc/Grove.lean:1180`), and transitive reachability equivalence `toDocGraph_before_iff` (`Doc/Grove.lean:1186`: `(toDocGraph g).Before u v ↔ ∃ e ∈ liveEdges g, e.port.1 = u ∧ EdgePath (liveEdges g) e.target v`).
   - **Localized `LiveRoot.demand` non-wipeout & transitive multi-hop `DeleteModifyCover`:** `liveRoot` (`Doc/Grove.lean:665`) indexes detached delete-modify conflicts by source port (`indexCuts`, `indexCuts_port`) and localizes them directly inside `project` (`DeleteModifyLocalized` at `Doc/Grove.lean:704`). `LiveRoot.demand` (`Doc/GroveEvaluation.lean:151`) returns `r.program` directly instead of discarding the entire program when `r.detached` is non-empty, proved by `covered_demand_at_root` (`Doc/GroveEvaluation.lean:155`) and `unaffected_ifBool_evaluates` (`Doc/GroveEvaluation.lean:182`). `concurrent_delete_insert` (`Doc/Grove.lean:746`) is upgraded from 1-hop `edit.port.1 = edge.target` to arbitrary multi-hop `EdgePath (liveEdges base) edge.target edit.port.1` in both delivery orders.

3. **`Repair/CoalgebraicRepair.lean` (Scaffolding Removed & Direct Transport Wiring):**
   - Deleted unused `PathPos`, `pathConstruct`, `pathFold`, `path_eta`, and `pathInitial` `funext` scaffolding.
   - Connected `relocatedMachineBisim` (`Repair/CoalgebraicRepair.lean:108`) directly through `coinductiveUpgradeTransport` via `relocatedMachineTransport` (`Repair/CoalgebraicRepair.lean:124`), derived `relocatedTrace` (`Repair/CoalgebraicRepair.lean:136`) through it, and instantiated concrete safety-floor transport `relocated_no_refusal_forever` (`Repair/CoalgebraicRepair.lean:145`).

---

## Execution & `#tooth` Evidence (`lean/Obend/Teeth/GroveAndRepair.lean`)

All `#guard_msgs`, kernel `decide +kernel` certificate checks, 11 `#tooth` mutation witnesses, and 24 choice-free axiom assertions pass:

| Witness | Result | What It Exercises |
| --- | --- | --- |
| `waiting_cert_ok` / `finished_cert_ok` | `by decide +kernel` ✅ | Executable `checkStateCert` on 7-cell yielded open-recursive prototype & 9-cell completed actor |
| `cachedPrototype` | `true` | Open-recursive prototype cached in heap before yield |
| `replayAndAdvanceObject` | `Except.ok (47, 47, 3)` | Turn 1 wire encode/decode + sharded world restore + resume(`5`)→`47` + Turn 2 in-place superseding on same `atom = 1` (page history len `3`) |
| `untypedWireRejected` | `(true, true, true)` | `stepTurn` rejects tampered `.ext "core4.checkpoint"` wire payloads carrying `.refused .unbound`, unscoped `.bound 9`, and ill-typed `.boolean false` |
| `groveExamples` | `["17", alternatives, multiParent, mismatch, deletedParentModifiedChild]` | Core conflict taxonomy under localized demand |
| `deeperEdits` | 2-hop addition & withdrawal conflicts | Multi-hop edits beneath deleted root edge |
| `localizedDemandTest` | `(1, "17", "Obend.Doc.Grove.Conflict.deletedParentModifiedChild (22, (10, 2), 1) (25, (3, 0), 8)")` | Non-empty `r.detached` (`length = 1`) on `else` branch does NOT wipe out `ifBool true 17 ...` (`"17"`), while flipping to `false` forces the exact 2-hop localized conflict |
| `fullCoreGroveExamples` | `["34", "17", "Obend.Doc.Grove.Conflict.deletedParentModifiedChild (43, (14, 1), 1) (44, (1, 1), 4)", "23", "true"]` | `letBind`+`binary`+`var` (`34`), `record`/`get` `"ok"` (`17`) vs localized `"cut"` conflict, full Grove-built `reflect (fix (λ self. λ super. prototype (project self) super) 23)` (`23`), and `ofDocGraph (toDocGraph _)` round-trip (`true`) |
| `freezeAndReplay` | `Except.ok 17` / `Except.error "Obend.Doc.Grove.Conflict.deletedParentModifiedChild ..."` | Certified `freezeRoot` produces a `StateCert`-verified checkpoint passing `Replay.stepTurn`, and blocks on detached cuts |
| `upgradedReply` / `gatedWrites` | `MachineObservation.natural 47` / `(2, 1)` | Relocated coalgebra observation and strengthened epoch cutover gate |

**11 `#tooth` Mutation Rejections (All Verified in `Teeth/GroveAndRepair.lean`):**
- `apply_comm`, `evaluate_hole`, `DeleteModifyCover`, `project_typed`, `ofDocGraph_toDocGraph`, `Obend.Vault.LiveObject.readAt_land`, `Obend.Doc.LiveObject.load_allocate`, `Obend.Doc.LiveObject.checkStateCert_sound`, `recordEpochBisim`, `relocatedMachineBisim`, `relocatedMachineTransport`.

**24 Choice-Free Declarations Checked via `collectAxioms` (`[propext, Quot.sound]` only, `0 Classical.choice`):**
- `Obend.Doc.Grove.{apply, apply_comm, apply_idem, insert, remove, liveEdges, indexEdges, project, liveRoot, toDocGraph, ofDocGraph, evaluate}`
- `Obend.Doc.LiveObject.{encodeImageHex, decodeImageHex, encodeImageText, decodeImageText, loadRaw_allocate, allocate_advances_live, resumeAtRaw}`
- `Obend.Vault.LiveObject.readAtRaw`
- `Obend.Repair.{behavior_unique, coinductiveUpgradeTransport, machineCoalgebra, UpgradeEnvelope.floor_forever}`

---

## Verification & Gate Results

### Remote `bb2` Build, `-DwarningAsError=true`, & Transitive Axiom Census

```text
Build completed successfully (261 jobs).
Obend/Doc/GroveLiveObject.lean WARNING_AS_ERROR=OK
Obend/Vault/LiveObject.lean WARNING_AS_ERROR=OK
Obend/Vault/Replay.lean WARNING_AS_ERROR=OK
Obend/Doc/Grove.lean WARNING_AS_ERROR=OK
Obend/Doc/GroveEvaluation.lean WARNING_AS_ERROR=OK
Obend/Repair/CoalgebraicRepair.lean WARNING_AS_ERROR=OK
Obend/Teeth/GroveAndRepair.lean WARNING_AS_ERROR=OK
AXIOM_CENSUS_OK: 4554 declarations across 7 modules; only standard Lean axioms.
```

### Mandatory `obb` Repository Gates

| Gate | Exact Output |
| --- | --- |
| `obb lint --repo . --strict --strict-expose --strict-harnesses` | `files_scanned=1359 lean_decls=55363 lean_inductives=1107 · totals: 4 findings (0 errors, 4 warnings)` *(4 pre-existing untouched >4000L monolithic-module warnings; 0 findings on touched files)* |
| `obb cone --repo .` | `scan_ms=26.84ms modules=921 (module=812, legacy=109)` |
| `obb pipeline check --repo . --strict` | `[STAGE_B_SEALED]: passed=true ready_for_parallel_swarm=true ready_for_claimed=true · apex_valid=318/318 unwired_leaf_islands=0 · theorem_declarations=22914` |
| `obb apex check --repo .` | `[PASS]: apex_valid=318/318 planned_materialized=3/3 · apex_cone=623/666 (93.5%) · wired(apex+exe)=666/666 (100.0%) · unwired_leaf_islands=0` |
| `obb harness check --repo .` | `[PASS]: schema=v4 checked_files=11 issues=0` |

## Diff Summary (`a37ae446..efd74a7b`)

```text
 lean/Obend/Doc/Grove.lean                |  780 ++++++++++++++--
 lean/Obend/Doc/GroveEvaluation.lean      |  570 +++++++++++-
 lean/Obend/Doc/GroveLiveObject.lean      | 1431 ++++++++++++++++++++++++++++--
 lean/Obend/Repair/CoalgebraicRepair.lean |   81 +-
 lean/Obend/Teeth/GroveAndRepair.lean     |  328 ++++---
 lean/Obend/Vault/LiveObject.lean         |  139 ++-
 lean/Obend/Vault/Replay.lean             |   59 +-
 7 files changed, 3023 insertions(+), 365 deletions(-)
```
