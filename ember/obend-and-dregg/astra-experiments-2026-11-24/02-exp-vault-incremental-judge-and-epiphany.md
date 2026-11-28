# Vault judgment reuse, workbook replay, and Epiphany observability

Experimental branch `exp/vault-kg-epiphany`, based on `c6707b260bb5ceb8aea58b6c7ef031e551889d71`. Source paths below are relative to `/tmp/obend-astra-wt-2`. All Lean execution and measurements took place on `bb2` in `~/obend-astra-wt-2`. The branch was not pushed. The starting evidence was [the Vault/SemanticKG/Polis scout](/Users/ember/ember/obend-and-dregg/astra-bottomup-2026-11-24/02-vault-semantickg-polis-epiphany-sel4-chain.md) and [the S5 Vault measurements](/Users/ember/dev/obend/review/VAULT-PERF-RESULTS.md).

## Results

| Prototype | Source and test edits | Verification on bb2 | Result |
|---|---|---|---|
| A · Slot-pinned judgment | `lean/Obend/Vault/{Store,IncrementalJudge}.lean`, `lean/tests/vault/IncrementalJudgeBench.lean`, imports in `lean/{Obend,Obend/Census}.lean` | `lake build Obend.Vault.IncrementalJudge` (0), benchmark at 500 and 2,000 (0) | 0 holes / 0 custom axioms. Exact equality to the ordered scan, including the full first-refusal string. A single changed read required 1 judgment in each workload. |
| B · Workbook replay | `lean/Obend/FFI/Bridge.lean`, `lean/tests/metasystem/{WorkbookReplayTest,FfiTruthfulnessTest}.lean`, dependency proof in `lean/Obend/SemanticKG/SemanticCert.lean` | `lake build Obend.FFI.Bridge`, writer and separate reader using `WorkbookReplayTest.lean` (all 0) | 0 holes / 0 custom axioms. Four admitted records. A fresh Lean process recovered the complete workbook from 2,482 bytes. |
| C · Scanout | `lean/Obend/Polis/EpiphanyCompositor.lean`, `lean/tests/metasystem/EpiphanyCompositorTest.lean`, dependency proof in `lean/Obend/Trailblaze/StageBInstances.lean` | `lake build Obend.Polis.EpiphanyCompositor` (0), compositor suite with the Affordance native module loaded (0) | 0 holes / 0 custom axioms. The live, unreachable `vault` cell receives the dedicated refusal. For every accepted turn, every overlay ID is reachable from the session viewer. |

The prototype proofs introduce **0 proof holes and 0 custom axioms**. A single `lake env lean --stdin` process imported all three modules and ran `#print axioms` on their headline theorems (exit 0). For batch agreement and workbook replay it printed `[propext, Classical.choice, Quot.sound]`. For unreachable-overlay refusal and multi-turn scanout soundness it printed `[propext, Quot.sound]`. The executable cache uses structural decidable equality. An axiom count that included foundational Lean axioms would be nonzero.

## A. Which observations carry a judgment across tips?

The cache belongs to a **particular prepared write**. Its type is `CachedJudgment (pr : Prepared)`. The old/new graphs and states, actor, poster, request, logical turn/height, own laws, row measures and environment all remain those of that value. A caller changing a write, its preparation, actor or law context must supply a slot for the newly prepared value. An old certificate cannot inhabit the new slot without a Lean equality. The result concerns `judgeAll` after preparation. It does not license skipping `prepareWrite`, its grant checks, or stale-kind detection.

For fixed `pr`, let `E(es,res,over)` be `observe es res pr over (Index.bucket (entryLinkIndex es) pr.p.id)`. Here `es` supplies existing versions and laws, `res` resolves identities and coupled-tip versions, and `over` is the ordered tip overlay. Equality of **four ordered observations** suffices for equality of the complete judgment.

| Observation | What the proof retains |
|---|---|
| Own laws over links | For every resolved outgoing identity name, its name and optional state as seen by `queryContext.store`, in judgment order. Empty when there are no such laws. |
| Incoming laws over links | The reverse raw-cite bucket preserves source order and duplicates. Each candidate contributes either a miss/inapplicable marker or its owner name, resolved laws, and the optional state observed for the writer. The live identity-link check still runs. |
| Own laws over backlinks | Each live linker name and its effective state with `listed` applied. That bit depends on which outgoing target IDs resolve to names in `es`. Empty when there are no backlink laws. |
| Cited pages’ laws over backlinks | Each outgoing name is resolved in `es`. An applicable slot contains its law owner, resolved laws and optional writer state augmented with the return-link bit. The checked graph for that bit is the old graph for an empty overlay, or the first matching graph in `res` with the old graph as fallback for a coupled tip. |

The precise sufficient condition is `E(es,res,over) = E(es',res',over')`. `judgePrepared_frame` proves it for the original scan. `judgePreparedFrom_frame` proves the underlying statement for supplied buckets. `judgeIncremental_eq_judgeAll` states

```lean
judgeIncremental es res over slots = judgeAll es res over (slots.map Slot.prepared)
```

The proof projects each field of `Reads`, establishes equality of the link checks on those observations, then inducts over the ordered batch. `Store.judgeOutgoingLinks` factors the existing terminal loop out of `judgePreparedFrom`. The normal scan and indexed checker use that same loop. The prototype compares operands before running law evaluation. Its successful fresh branch obtains evidence by pattern matching on the actual checker. Failed judgments never produce a certificate. The prototype keeps these slots in process. Restarting with an untrusted serialized read list requires fresh validation or independently checked evidence before that slot can skip a judgment.

There are several ways for an apparently untouched page to change judgment. New incoming citations can introduce an entirely new judge. A remote page’s `lawsFor` can change through a kind edit, including a change to which enclosing kind exists or a registry parse failure. A resolved name with a missing base state can acquire a state. An identity absent from `res` can start resolving. Duplicate IDs/names make first-match order observable. A tip entry shadows the writer’s new state, which in turn shadows the base pins. `pinsAtIndexed` preserves optional observations and `queryContext.store` forces its footprint on demand. A list of successful old pin reads misses these cases.

For an ordered batch, define Δcone as the indices with no prior certificate or with unequal old and current observations. The implementation increments its counter exactly at those indices. It visits through the first refusal, inclusive, or through the end on success. Thus its fresh call count is the size of the intersection of Δcone with that prefix. The formal theorem above proves the verdict; the count follows directly from the branches of `validate` and `walk`.

This footprint is sufficient for all inputs, including refusal diagnostics. It is conservative: an inapplicable candidate is represented by `none`, entire applicable law lists are retained, and later slots can be observed even if an earlier law refuses. Distinct observations may still lead to identical verdicts.

### Measured cost

The driver constructs real `Entry` graphs and `Prepared` writes, gives each writer an own amount law, and gives the last writer a resolved link law limiting a target balance to 100. It first checks all writes at balance 2. Only the target’s tip value changes in the measured calls. The accepting case changes it to 3. At 101 the last writer refuses, so the baseline must still visit every entry. The driver compares the actual refusal strings. It separately checks that a newly introduced incoming law refuses the first write, and that removing a base version while keeping its identity resolved invalidates a prior hit. At both 500 and 2,000 slots, adding both an unrelated overlay and a second, shadowed target binding at 101 produced **zero** new judgments and retained acceptance.

| Prepared writes | New balance | Full indexed calls | Warm calls | Indexed wall ms | Warm wall ms |
|---:|---:|---:|---:|---:|---:|
| 500 | 3 | 500 | 1 | 115 | 9 |
| 500 | 101 | 500 | 1 | 116 | 9 |
| 2,000 | 3 | 2,000 | 1 | 2,248 | 119 |
| 2,000 | 101 | 2,000 | 1 | 3,606 | 159 |

These are individual `IO.monoMsNow` intervals in the Lean runner on a shared build host. Setup and the initial all-dirty fill are outside both timers. A repeat at 500 measured 387/26 ms and 223/15 ms, respectively. The warm count is instrumented at the two branches that call the checker. The baseline count follows from the indexed traversal visiting all writes on success and refusing at the last write in the other fixture. A 2,000-entry repeat measured 1,682/117 ms and 1,640/112 ms with the same calls and verdicts. Including the shadowed-overlay check in the driver, a further 2,000-entry run measured 1,270/55 and 924/92 ms. The exact call savings were 99.8% and 99.95%. The call bound scales with changed observations plus new slots. Total time still includes rebuilding the reverse index, walking the batch, evaluating dependencies and returning a refreshed slot list. Reachable-link enumeration, kind parsing and pin materialization can dominate on a dense graph. This experiment does **not** establish an end-to-end sublinear algorithm.

The S5 record measured 65 ms of land/write and 945 ms of judge time on a 20k one-page edit. Its B10/B100 merge rows measured 5,537/7,822 ms. Those are whole production paths. `judgeAll` judges the prepared batch, whose size can differ greatly from the store size. `Branch.TextsConsent` characterizes what `Store.writeTexts` admitted. `Merge.findCoupledGroup` can prepare and rejudge candidates repeatedly at smaller tips. There is no measured speedup for either production path here. The experiment supplies an API for retaining accepted slots across candidate tips.

## B. What survives a restart?

The exported step and scrub functions now call `runWorkbook`. The authoritative view is `workbookFromWorld s.replaySession.world`. The independent mutable `SessionState.workbook` field has been removed. Worlds without the reserved page yield the original empty workbook. A present page is interpreted as an ordered history of workbook commands using the existing `stepWorkbookJsonBytes` and `scrubWorkbookCellJsonBytes` engine functions.

Each version of the reserved page contains one line with `wb1-step` or `wb1-scrub`, a space, and the hex encoding of the exact UTF-8 request. Hex prevents markdown, wikilinks, and user-supplied newlines in JSON strings from changing the operation during Vault parsing. Responses omit information needed for recovery, including executable cell bodies, so they cannot serve as the storage format. Re-execution also preserves the engine’s actual field-pin behavior across cell edits and lens scrubs. Equal workbook values compare title, sections, ordered cells, ASTs, visibility/salt, pins, programs, values and receipts. The proof and restart test use the same engine revision. Future engine changes need a compatible v1 interpreter or a checked format migration to preserve historical workbook results.

Creation chooses a page ID excluding live and tombstoned IDs, judges the birth, and admits a `.base` record containing the new world. Subsequent edits use the existing `.wrote` turn on the reserved page. A successful `Log.Session.admit` binds the operation and before/after world digests in the record. Before publishing the new session, `commitWorkbook` checks that reading its admitted world reconstructs exactly the engine result. Format, admission and reconstruction failures return the old session. A redacted export is a read. Generic session commits can still replace or modify pages; the prototype does not establish exclusive authority over this reserved namespace.

`workbookStepJsonCore_preserves_reachable` and `workbookScrubCellJsonCore_preserves_reachable` cover success and refusal without a caller-provided disk flag. `commitWorkbook_replays_edit` proves that success yields the expected workbook from `Log.replay Replay.deployed Replay.genesis next.log`, using the actual admission and `Replay.state_eq_replay_log`. `runWorkbook_replays_edit` lifts this to the shared entry point: on a reachable input whose decoded workbook is `wb`, if the engine returns `(next,out)` for a mutating request and the ABI call succeeds, decoding the replayed log of the returned session gives exactly `some next`. The two-process test also exercises the physical log codec: the writer initializes a one-cell workbook, edits its body, edits a markdown section and scrubs a numeric field to 5. It checks rejection and a read-only export, writes the four records, and exits. The reader opens only the encoded bytes, calls `Log.recover`, checks four complete records and an empty tail, then compares the full workbook against independent engine execution and checks the section and computed value.

The record payload lengths were **1,276, 161, 183 and 190 bytes**. The first record serializes the whole world. Later records carry a page name and a command, while the deployed machine still hashes both world manifests. Session admission also walks/appends the list log. Reading the workbook folds its page history and recomputes engine outputs. The post-admit equality check folds it again. Workbook responses still encode the cells and rebuild their commitment tree. Wire payload growth, CPU cost and history growth therefore need separate budgets. In the existing `turnCommitCore`, proposals carrying `replayBytes` already admit their typed payload directly. The ordinary footprint/witness path calls `applyWritesToWorld` and encodes `.base nextWorld`. Generalizing the workbook delta approach to that path requires one replay turn that applies all legs atomically, checks the pins and witnesses, and preserves the receipt ID contract.

`committedRoots` is the FFI receipt-opening allowlist for ordinary committed turn IDs. Workbook edits commit to the **Vault world** through its record while preserving that allowlist. A workbook cell Merkle root, an FFI turn ID, and a deployed Vault world root have different contracts. The existing full-state response retains its workbook root. The C session initializer still starts at genesis; the fresh-process test explicitly persists and restores the WAL. Automatic storage or restoration by a host embedding the C ABI requires a host persistence API. Durable commands may contain sealed cell inputs; access to the whole reserved page is owner-side, while sharing a redacted view uses the existing projection path.

## C. What the display judge now proves

`EpiphanyFrameQuery w viewer` and `EpiphanySessionTurn w viewer` take a `FrustumMembrane.World` and a `CellId` as type parameters. A trace fixes both for all its turns. The world has a functional cell lookup. Indexing avoids inventing an equality test on worlds and keeps the authority snapshot outside the overlay payload. A host chooses the trusted snapshot and authenticated viewer when invoking the judge. Changing authority epochs requires beginning a trace under the new snapshot or extending the trace transition to model revocation.

At sufficient grade the checker computes `w.visible viewer` once and checks every submitted overlay ID against it. Failure returns `.refused .unauthorizedBeliefOverlay [9]` before the display or sensor branches. A low grade remains `.uncovered`. The checker rejects a dirty plane rather than silently changing its length and comparing a certificate for different content. `EpiphanyScanoutMeaning.observable` is graph-theoretic `∀ ov ∈ q.beliefPlane.overlays, Reach w viewer ov.cellId`. `overlaysObservable_iff` connects the executable test to that relation using `canObserve_iff`. All accepted overlays thus survive the `scrubBeliefPlane` filter.

The success equivalence, certificate-independent refutation, constructive completeness and grade monotonicity now cover that clause. The session step invokes the strengthened check. `validEpiphanySessionTrace_sound` consequently gives observability on every admitted turn together with the existing sensor-seal trace. The concrete demo world has Alice’s read edge to Bob and a live, disconnected vault cell. The accepted fixture names Bob. Substituting the vault cell while retaining the in-bounds rectangle, color, count and seal gives the dedicated refusal for every certificate, and the session step returns `none`. The chrome-overlap test uses authorized Bob, isolating its original failure condition.

`chrome_non_occludable_and_unforgeable` still concerns composition and `sensorFrameSeal_binds` still concerns the redacted **sensor** frame. Neither authenticates an overlay’s caller-supplied RGBA fill. The next proof would bind the viewer and authenticated replay revision, open a particular page/version/field from `CertifiedPartialView`, relate the range projection to the frustum’s capability reachability, and derive the actual painted surface and hit target from that opening. Concretely, `CertifiedPartialView.verifyPartialView pt expectedRoot` checks its own tree root. A consumer still needs a map from the authenticated key ranges in `CapFrustum` to the same snapshot’s string cell IDs, and a renderer whose inputs include the opened field value. Raw `scanoutPixel` remains a low-level renderer. There is no end-to-end theorem yet that a displayed pixel was derived from certified page bytes.

The grade still counts overlays, hazard boxes and sensor tiles. It bounds the existing query fragment but does not pay for traversal of a large authority graph. For a long-lived trusted snapshot, a caller could retain its visible set with evidence tying the set to that snapshot.

## Verification on bb2

All commands below ran in the isolated remote tree. The command column gives the complete Lake invocation after the resource wrapper. For example, the final bridge build was:

```sh
ssh bb2 'cd ~/obend-astra-wt-2/lean && SWARM_TIMEOUT_SEC=400 SWARM_MEM_MAX=12G timeout --kill-after=10s 600s swarm-build env LEAN_NUM_THREADS=2 taskset -c 0,1 lake build Obend.FFI.Bridge'
```

The test and timing runs used the same 12 GiB cgroup, CPU affinity and 600-second outer timeout, with per-invocation timeouts of 180–600 seconds. Output was redirected to `~/obend-astra-wt-2/exp-*.log`. Selective `rsync -azR` copied changed source files into the warm tree. Every result below is a process exit code. The expected errors printed by successful `#tooth` mutation tests are evidence that the mutant was killed.

| Area | Command | Exit | Evidence |
|---|---|---:|---|
| A | `lake build Obend.Vault.IncrementalJudge` | 0 | Store, cache and agreement proofs elaborated |
| A | `lake build Obend.Vault.Merge Obend.Vault.Branch Obend.Vault.FormCheck` | 0 | Existing production consumers elaborated |
| A | `lake env lean --run tests/vault/IncrementalJudgeBench.lean 500` | 0 | Accept, refuse, backlink, missing pin, axiom audit and mutation guards |
| A | `lake env lean --run tests/vault/IncrementalJudgeBench.lean 2000` | 0 | Timed accepted and refused cases with 1,999 skipped calls |
| B | `lake build Obend.FFI.Bridge` | 0 | 335 jobs, including final reachability, root-allowlist and replay proofs |
| B | `lake env lean --run tests/metasystem/WorkbookReplayTest.lean write ../exp-workbook-final.wal` | 0 | Actual ABI cores, four physical records, mutation guard |
| B | `lake env lean --run tests/metasystem/WorkbookReplayTest.lean read ../exp-workbook-final.wal` | 0 | Independent process, recovered from serialized bytes |
| B | `lake env lean tests/metasystem/FfiTruthfulnessTest.lean` | 0 | Existing bridge contracts; fixture needs `import all Obend.Vault.Hyperedge` to unfold its sealed constructor |
| B | `lake env lean tests/metasystem/WorkbookAndProjectionLensTest.lean` | 0 | Existing workbook and projection engine tests |
| C | `lake build Obend.Polis.EpiphanyCompositor` | 0 | 257 jobs, includes strengthened single- and multi-turn theorems |
| C | `lake build +Obend.Vault.Affordance:dynlib` | 0 | Native definitions used by the frustum fixture |
| C | `lake env lean --load-dynlib=.lake/build/lib/lean/obend_Obend_Vault_Affordance.so tests/metasystem/EpiphanyCompositorTest.lean` | 0 | Accepted visible overlay, universally refused hidden overlay, session refusal and tooth tests |
| C | `lake build Obend.Polis.SecureHardwareEnv` | 0 | 339 jobs |
| C | `lake env lean tests/metasystem/SecureHardwareEnvTest.lean` | 0 | Independent secure-hardware suite, including its four-turn PQ ceremony and mutation guards |
| Integration | `lake build Obend.Vault.UnifiedDeos Obend.Hardware.PinoutEquiv` | 0 | Dependencies of DurableNodeTest, 370 jobs |
| Integration | `lake env lean tests/metasystem/DurableNodeTest.lean` | 0 | Existing durable-node and FFI integration tests |
| Integration | `lake build +Obend` | 0 | Public library root, 645 jobs |
| Tier 2 | `lake --fail-fast build +Obend.Census` | 124 | First pass reached the 600-second cap while compiling cold application and test fixtures |
| Tier 2 | `lake --fail-fast build +Obend.Census` | 124 | A second 600-second run with `LEAN_NUM_THREADS=3 taskset -c 4,5,6` verified the machining certificate and additional fixtures. Missing direct imports fell from 55 to 17. |
| Tier 2 | `lake --fail-fast build +Obend.Census` | 124 | With `LEAN_NUM_THREADS=2 taskset -c 4-9`, all 734 prerequisite jobs completed. The 600-second timer expired during the final census module. |
| Tier 2 | `lake --fail-fast build +Obend.Census` | 1 | Warm, it identified four existing, unregistered test modules. Its independent axiom-tree and documentation audits passed. |

**Two proof-only dependency repairs are part of this worktree.** Before the repairs, capped builds of `Obend.SemanticKG.SemanticCert` and the `SecureHardwareEnv` dependency tree exited 143. With a smaller internal Lean limit, the kernel identified `verifyPositiveReceipt_inhabited` and `runStageBCathedralTrace_two_turn_inhabited`. The first was rewriting an opener over a concrete Merkle fixture. The second was unfolding the session decision over fixture RAM state. In `lean/Obend/SemanticKG/SemanticCert.lean`, `verifyEdbSpanOpening_intro` composes its existing premises over an abstract opening. In `lean/Obend/Trailblaze/StageBInstances.lean`, `stepPolisSession_of_checks` composes the five existing checks over an abstract state and turn. The concrete witnesses now instantiate these lemmas. Both original theorem statements and all executable definitions are preserved. Lake reported 13 seconds for the repaired SemanticCert and 28 seconds for StageBInstances on the scoped rebuilds. The repaired modules also independently passed `lake env lean -M 4800 -j1 -DElab.async=false Obend/SemanticKG/SemanticCert.lean` and `lake env lean -M 5200 -j1 -DElab.async=false Obend/Trailblaze/StageBInstances.lean` (both 0).

`SecureHardwareEnv.lean` imports `Sel4MicrokitKernel`, and has no compositor import or query constructor to migrate. Its test imports the secure-hardware module. The actual direct importers of the compositor are `Obend.lean`, `Obend/Census.lean`, and the compositor test. The umbrella and census each gained an import for A. The first full audit also identified four test modules already in the base revision but missing from the census: `Obend.Teeth.CertifiedPartialViewTeeth`, `Obend.Teeth.ZkCapFoldTeeth`, `Obend.Teeth.HeapImageAndUpgradeTeeth` and `Obend.Teeth.SemidirectGspTeeth`. I registered them in `lean/Obend/Census.lean` so the whole-tree coverage check includes those suites.

### Repository gates

These commands ran from `~/obend-astra-wt-2` under `SWARM_TIMEOUT_SEC=180 SWARM_MEM_MAX=12G timeout --kill-after=10s 600s swarm-build`.

| Command | Exit | Result |
|---|---:|---|
| `obb lint --repo . --strict --strict-expose --strict-harnesses` | 0 | 0 errors, 4 monolithic-module warnings |
| `obb cone --repo .` | 0 | 918 modules, 2 file-wide exposes in large modules, 107 proof-cone leaks, 0 public meta-import leaks |
| `obb pipeline check --repo . --strict` | **2** | `UNDECLARED`: zero discovered obligation classes, zero smuggled holes or axioms. The strict command explicitly rejects this empty registry. |
| `obb apex check --repo .` | 0 | 314/314 valid, 3/3 planned entries materialized. 661/662 modules wired to apexes or executables. The new cache is the sole unwired leaf. |
| `obb harness check --repo .` | 0 | All 11 harness files passed |

No new declaration uses `@[expose]`. Store remains at 12, Bridge at 3, EpiphanyCompositor at 6, SemanticCert at 1, StageBInstances at 6, and IncrementalJudge at 0. The code in the new or edited prototype files contains zero `sorry`, `sorryAx` terms and custom `axiom` declarations. The unrelated pre-existing working-tree edit to `lean/Obend/Judge/Lrat.lean` is outside the experiment.

## Recommended landing sequence for dev

1. Land the four missing census registrations as a small build-coverage commit, followed by the two proof-only build repairs as one independently reviewable commit. They remove two reproducible 12 GiB build failures without relaxing the kernel or the propositions.
2. Land the compositor policy and its regression test together. Require consumers to select the world and viewer from their authenticated session when constructing a query. Keep the separate certified-pixel provenance work visible in the display roadmap.
3. Land the replay-backed workbook bridge with both existing suites and the fresh-process WAL regression. Before promising application restart recovery, connect the embedding host’s WAL reader/writer and specify ownership of the reserved namespace. A typed, replay-validated page-birth turn would remove the first edit’s full-world record. A versioned workbook snapshot can bound the cost of folding long histories.
4. Land the cache proof, companion module, imports and benchmark as an experimental API. For production integration, retain the slots across candidate tips in `findCoupledGroup`, index reverse dependencies for names, misses, kind resolution and citation buckets, and invalidate slots when preparation changes. Replay the S5 and B10/B100 workloads before publishing a production speedup. Once there is a real consumer, rerun apex coverage and verify the unwired leaf disappears.
5. Resolve the project’s strict pipeline policy for a tree with zero registered obligation classes before promoting these commits. The experiment leaves the failing strict result visible. The local prototype is uncommitted and unpushed.
