# Experiment 1 — Binding a Leaf member, a receipt, and a machine tick

Three executable changes on `exp/metatheory-core-joints`, based on `c6707b260bb5ceb8aea58b6c7ef031e551889d71`. All Lean elaboration, tests and mutation checks ran on `bb2:~/obend-astra-wt-1` with Lean 4.35.0. The three local, unsigned cherry-picks are `5b7e434c` (A), `934f691a` (B), and `79aaa429` (C). The pre-existing working-tree edit to `Obend/Judge/Lrat.lean` is outside these commits. The scout inspected an earlier revision. The field the scout called `LeafDef.name` is `LeafDef.member` here.

## Results

Paths in this table are relative to `/tmp/obend-astra-wt-1/lean/`. The command ledger below expands the checks and gives the unsuccessful iterations.

| Joint | Files modified | Compiled result and decisive remote checks | Downstream consequence |
|---|---|---|---|
| A — Leaf | `Obend/Leaf/Specialize.lean`, `Obend/Spec/CrossPackage.lean`, `Obend/Apps/SiliconKernelVerilator.lean`, `tests/metasystem/FutamuraAndObjectsTest.lean` | Exact member lookup, forged-payload rejection, transitive projected reads. `lake build Obend.Leaf.Specialize Obend.Spec.CrossPackage Obend.Apps.SiliconKernelVerilator` exited 0. Final transitive-cone version rebuilt through Stdlib and the silicon app. `lake env lean tests/metasystem/FutamuraAndObjectsTest.lean` exited 0. | The stale-pin theorem needs prior admission. The equivalence-certified rebind theorem and its silicon caller need an artifact lookup in the linked composition. |
| B — Reasons | `Obend/Reasons/DialecticalBlame.lean`, `tests/metasystem/SlotReceiptIntentionRevivalTest.lean` | Canonical, injective binding payloads, exact opening equality and uniqueness of the ordered realization. `lake build Obend.Reasons.DialecticalBlame` and `lake env lean tests/metasystem/SlotReceiptIntentionRevivalTest.lean` exited 0. | The old positive fixture was a valid Merkle tree for unrelated bytes. The policy-cycle fixture also opened only one leaf for two bindings. Both positive paths now use real binding payloads. |
| C — Metatheory | `Obend/Core/MachineReify.lean`, `Obend/Metatheory/SponsorAndMigration.lean`, `tests/metasystem/HouyhnhnmMetatheoryTest.lean` | All running controls use `Machine.stepRaw`. A funded raw transition costs one cycle, including entry to refusal. `lake build Obend.Metatheory.SponsorAndMigration Obend.Metatheory.StratifiedCut Obend.Metatheory.LiveEvolutionAndLink` and `lake env lean tests/metasystem/HouyhnhnmMetatheoryTest.lean` exited 0. | The single-cycle addition assertion was false for the demand machine. Resource and capability conservation remain unconditional over traces. The semantic trace theorem now requires readback coverage on its prefixes. |

**Verification scope.** All three joint-specific regressions passed. Of eleven metasystem tests directly importing the Leaf modules, eight passed in place, two encountered the 12 GiB cap directly or through a dependency, and one passed a diagnostic rerun with its missing private imports supplied. Lake confirmed 130 of the 149 Leaf library targets current. Two memory-limited prerequisites blocked the full package census. Strict lint and strict-island apex passed. The separate strict pipeline inventory exited 2 with `UNDECLARED`. The final section identifies each exception.

**Trust.** The prototype introduces zero custom axioms and zero proof placeholders. Lean's built-in axiom dependencies vary by theorem. `bindingPayload_injective`, `receipt_bindings_unique`, `slotBook_forged_def_rejected`, `stepMachineKnot_eq_raw` and the generic multi-turn accounting proof use `propext` and `Quot.sound`. The diagnosis extractor also prints exactly those two. `slotBook_usable_member_eq`, `diagnoseDialecticalBlame_inl_sound` and `reifyMachineDag_step_iequiv` additionally print `Classical.choice` through proof dependencies. The appendix and test files make these distinctions reproducible.

## A. Follow the artifact and the third read

`emittedMember C m` looks up the first definition whose `member == m` in `(emit C).defs`. A static item has no definition. The comparison covers `member`, `slot`, `kind`, `reads` **in order**, and the entire Core term in `code`. The term comparison uses the project's structural equality checker and its soundness theorem. This matters because a cell's emitted code introduces two lambdas and shifts its body. Comparing a payload directly with `C.symUnfold m` would reject legitimate cells. The two directions of `slotBook_judge_iff` give callers both an admission criterion and the identity they may rely on. [Emitter](/tmp/obend-astra-wt-1/lean/Obend/Leaf/Emit.lean:134) · [Judgment](/tmp/obend-astra-wt-1/lean/Obend/Leaf/Specialize.lean:826)

Support follows the supplied definition's member. For an accepted payload, `slotBook_supports_of_judge` identifies this with the requested member's cone using the result of `find?`. A stale dependency on an admitted payload still gives a named blocked pin. A forged payload fails the judge even if every environmental pin is live. Both `CrossPackageLink.slotCandidate` and `rebindEquivSlotCandidate` can still represent an untrusted proposal. The theorem that promotes a re-bound proposal now requires `emittedMember (linkComposition C L) target = some defItem`. Equivalence of an override alone gives no such byte-for-byte identity. [Cross-package rebind](/tmp/obend-astra-wt-1/lean/Obend/Spec/CrossPackage.lean:395) · [Silicon caller](/tmp/obend-astra-wt-1/lean/Obend/Apps/SiliconKernelVerilator.lean:135)

The smallest depth counterexample I ran was a flat layer with `a = self.b`, `b = self.c`, `c = self.d` and `d = n`. The old cone evaluated to `["a","b","c"]`. With fuel 50, Core's source runner returned 0 and 1 for `get a` when only `d` changed. The prototype produces `["a","b","c","d"]`. The regression takes the actual emitted definition and checks admission in its original view, rejection in the changed view, and rejection of independent code, read-list and member substitutions. A mutation replacing the judge with unconditional admission breaks `slotBook_forged_def_rejected`. [Regression](/tmp/obend-astra-wt-1/lean/tests/metasystem/FutamuraAndObjectsTest.lean:319)

The transitive walk builds a first-entry-wins adjacency map from the resolved vtable, tracks visited names and emits each reachable name once. Its worklist starts with one name. Each expanded row enqueues at most its number of outgoing reads, so one plus the sum of the edge counts bounds worklist pops even on cycles or duplicate rows. A shallow path avoids building the graph when every direct read has no successors. The graph path has expected linear graph traversal cost after resolution and extraction of reads. The shallow path still pays for the existing symbolic lookups. In Lean 4.35 the general path alone broke the existing kernel-reduced one-method witness in `Lower.Reflect`. The shallow path restored that witness without editing its theorem. The two exposed cone definitions reuse the exposure allowance freed by removing two redundant instance annotations.

**Proof boundary.** The usable theorem identifies the artifact in the originating `emit C`. It does not assert layout identity or evaluation agreement across every future composition. Projected syntactic reads alone do not capture an escaping bare `self`. The worklist bound above is an algorithmic argument. The prototype has a concrete third-hop regression and no general reachability-iff-membership theorem for the collector. A full linked evaluation theorem must relate actual slot indices and environments, require the no-escape and well-scoped-read properties, and handle recursive dispatch. `leafDef_reads_frame_sound` already gives the local expression result under those hypotheses. `emit_typed` reads a type from a row and supplies no typing derivation for the emitted code. [Frame theorem](/tmp/obend-astra-wt-1/lean/Obend/Leaf/Emit.lean:728) · [Type lookup](/tmp/obend-astra-wt-1/lean/Obend/Leaf/Emit.lean:820)

## B. Make the receipt name its subject

The Merkle verifier already authenticates the ordered indices, tree geometry, salts and payloads against the supplied root. Its proof tree exposes actual `(index, SaltedLeaf256)` pairs via `syntacticOpenedLeaves`. I reused the existing correspondence with `evalBlindedNode256` to prove `openedBindingPayloads_build`. This avoids unfolding a well-founded tree construction or computing cSHAKE inside the kernel. [Merkle verifier](/tmp/obend-astra-wt-1/lean/Obend/Receipt/Merkle.lean:790) · [Opening projection](/tmp/obend-astra-wt-1/lean/Obend/Reasons/DialecticalBlame.lean:218)

The chosen receipt format assigns binding ordinal (i) to leaf (i), starting at zero. Every binding must be open, in order, with its exact payload. Additional blinded suffix leaves are allowed. Additional opened leaves, missing openings, order changes and zero queries fail. The verifier compares actual opening bytes before checking the root. The Merkle verifier still authenticates the salt at its own position. A partial-disclosure receipt for a subset of the proposed bindings would need a different audit claim.

`bindingPayload` uses the domain `obend.bound-slot.v1` and Merkle's unbounded LEB128 field framing. It serializes the interface's slot ID, expected kind, intention reference, grade, fuel, specification term and ordered peer dependencies. The candidate contributes its ID, claimed slot ID, kind name/version/ordered ancestors, actual intention pin, implementation term, ordered gluing tags and ordered shared-resource IDs. Terms use the existing HeapImage byte-array writer. Its refinement to the list encoder and the decoder round trip prove term injectivity. Strings and nested lists have unambiguous boundaries. A generic intention supplies an injective stable textual key through `ReceiptPin`. The concrete String instance uses identity. [Serialization and proof](/tmp/obend-astra-wt-1/lean/Obend/Reasons/DialecticalBlame.lean:136)

The two strongest consequences are independent of any hash hardness assumption. Equal payloads imply equal `BoundSlot` values. If a **fixed proof** verifies for two proposed lists at the same root, the lists are equal. Distinct proof trees against one root are the separate subject of Merkle collision extraction. Both the audit base and the constructive diagnosis branch call the binding-aware check. The successful diagnosis theorem now yields the actual indexed payload equality alongside nonemptiness, root verification, supported admissibility, budget and policy results. The negative theorem names failure of the same combined check. The audit's duplicate stratification predicate became an alias, and the duplicated induction became an application of `UnifiedEquilibrium.stratified_implies_totalWF`. The registered theorem remains `dialecticalAudit_unique_equilibrium`. [Diagnosis](/tmp/obend-astra-wt-1/lean/Obend/Reasons/DialecticalBlame.lean:953) · [Apex registration](/tmp/obend-astra-wt-1/quarry/obend-apex.toml:1587)

The end-to-end witness negotiates codec V1 and transport V1, builds leaves 0 and 1 from those bindings, and keeps leaves 2 and 3 redacted. For **every** hash, the unrelated four-leaf fixture with the same queried positions still verifies at its own root and the binding-aware verifier rejects it. This controls for a bad root, index order and an empty proof. The mutation tests replace the serializer with constant bytes and independently restore the old root-only test. Both mutations break stored proofs. [Receipt tests](/tmp/obend-astra-wt-1/lean/tests/metasystem/SlotReceiptIntentionRevivalTest.lean:157)

## C. Meter execution independently of readback coverage

The running controls are `.evaluate`, `.enter` and `.returned`. With positive cycle credit each takes exactly one `Machine.stepRaw` transition for `oneCycleGrade`. An already finished, yielded, blackholed or refused state spends zero. The step **entering** any such state still costs one cycle. `stepMachineKnot_of_tick` proves that whenever the capacity-aware guest step admits a tick, the metered runner selects its precise successor. The sponsor interface has a cycle budget and no heap/stack `Limits` parameter. It implements the raw transition, while `Machine.step limits` can postpone that transition for capacity. [Machine limits](/tmp/obend-astra-wt-1/lean/Obend/Core/Machine.lean:255) · [Metered bridge](/tmp/obend-astra-wt-1/lean/Obend/Metatheory/SponsorAndMigration.lean:326)

| Executed program or state | Observed real result |
|---|---|
| `19 + 23` | First tick evaluates 19 with `.binaryLeft .add (.nat 23) []` on the stack. Completion at 42 costs six ticks. |
| `(λx. x) 7` | Completion at 7 costs eight ticks through allocation, forcing, an update frame and caching. |
| `perform 7`, resumed with 23 | One tick to yield address 0. A second sponsor poll spends zero. The actual `Machine.resume` continuation completes at 23 in two further ticks. |
| Initial closed hole | One charged tick to `.refused .unresolvedHole`, then zero. Readback changes from `.ok (.hole n [])` to `.error (.machineRefused .unresolvedHole)`. |
| `fix (λself. λsuper. 5) {}` | Allocation produces an enter state. Forcing its cell pushes `.update 0`. Both states reify. The one-step source join fails for that edge, and the final meter still executes and charges it. |

The initial prototype gated execution on a readback comparison. The fixpoint experiment refuted that design: a missing proof would have frozen a runnable cell. The final interface has a proof-only `readbackCovered` field. The machine step never calls the reifier or the source-step comparison. `validSponsorTrace_accounting` proves quota and capability conservation over **all** operational traces. `validSponsorTrace_preserves_invariants` additionally propagates migratability and `IEquiv` when each prefix supplies coverage. The term and RTL regimes use the default `True` coverage because their existing preservation proofs already cover their transitions. [Trace theorems](/tmp/obend-astra-wt-1/lean/Obend/Metatheory/SponsorAndMigration.lean:635)

For a closed application, `reifyMachineDag_initial_app_step` proves the administrative frame push reads back to the original application for arbitrary closed function and argument. For general states, `readbacksJoin` compares each readback and its optional one-step source successor. Sharing can introduce a beta redex on the successor side. Any common term gives `IEquiv` by composing the existing source-step and interaction theorems. The original initial-`.fix` lemma remains available. The closed-hole theorem rules out the unconditional total-successor readback law previously demanded by the regime. The scoped, reachable, **two successful readbacks** conjecture is stated explicitly in `MachineReify.lean` and reproduced below. The existing ranked simulation in `Proofs.Completeness` relates `budgetWhole` under an address meaning to source steps. It does not identify that interpretation with the DAG's let spine or update zipper. That is the remaining semantic bridge. [Readback bridge](/tmp/obend-astra-wt-1/lean/Obend/Core/MachineReify.lean:810) · [Ranked simulation](/tmp/obend-astra-wt-1/lean/Obend/Core/Proofs/Completeness.lean:1112)

## Refactor order for dev

1. **Land A as one atomic change.** Put lookup, judge equivalence, support transport and rejection in `Leaf/Specialize`. Rebuild through `Lower/Reflect`, `Spec/CrossPackage`, `Apps/SiliconKernelVerilator`, Stdlib and the Futamura test in the same PR. The prototype supplies the definition-identity proof and three-hop regression. For a later current-view evaluation PR, budget one graph-closure induction, a slot-layout correspondence theorem and a linked recursive-frame proof. The latter is the substantial part.
2. **Land B independently.** Start with `ReceiptPin`, the payload codec and injectivity proof in `Reasons/DialecticalBlame`. Use the existing Merkle spec/exec results. Switch the base, diagnosis and both soundness directions together. Migrate the inhabitedness proof, policy-cycle tests and end-to-end fixture in that same commit. The proof surface is framing/decoder injectivity, one Merkle builder projection, two verdict branches and their fixtures. Existing receipt producers adopting this audit need the versioned binding layout and a fixed pin codec. The raw Merkle format stays usable.
3. **Land C from Core upward.** First integrate the symbolic frame and readback lemmas in `Core/MachineReify`. Change the regime law and the sponsor trace proof before wiring the real raw transition into `Metatheory/SponsorAndMigration`. Land the charged refusal, yield/resume and uncertified fix-edge tests alongside it. The prototype covers this proof surface. Consumers that previously inferred unconditional migration from a `ValidSponsorTrace` must choose the unrestricted accounting theorem or produce coverage.
4. **Generalize readback in a separate proof PR.** Start with a reachable-state relation between `reifyMachineWithOrder` and Core's address interpretation. Prove it across allocation, entry, suspended/evaluating/cached transitions, update-frame splitting and recoverable cycles. Treat yielding, blackholes, and refusal as distinct outcomes. Expect several independent lemma families indexed by control/frame and heap extension, plus a resume theorem. An unconditional `∃ b, reifyMachineDag next = .ok b` is already refuted. Replace the bounded source join with proved semantic coverage where these lemmas apply.
5. **Converge once on the actual import cone.** Re-run strict expose/harness lint, cone, pipeline, strict-island apex, and harness checks, then the named module and test commands below on the designated build host. The two requested gates and the separate pipeline inventory have distinct outcomes, recorded below.


**Cherry-pick surface.** A changes four files, with 113 added and 21 removed lines. B changes two files, with 242 added and 111 removed. C changes three files, with 195 added and 88 removed. For the proposed dev order, the existing cherry-picks are ready as three review units.

```sh
git cherry-pick 5b7e434c
git cherry-pick 934f691a
git cherry-pick 79aaa429
```

The prototype already checks the five Leaf admission/support implications, the two changed cross-package consumers and the silicon restatement. For B, allow one proof each for string, term, string pair, ancestor pair, list framing and composite-record identity, followed by the list uniqueness and verdict proofs. C's outstanding generalization has two separate deliverables: observational equality when both readbacks succeed, then coverage or an explicit outcome for each reachable successor. The latter cannot be discharged by an unqualified preservation theorem. Cost estimates for those two depend on whether the DAG-to-address-meaning relation composes with shared updates.

## Lean declaration reference

Excerpts preserve the module namespaces and local opens of their source files. The theorem excerpts end at the proposition. Each source link contains the checked proof.

### Leaf

[Source](/tmp/obend-astra-wt-1/lean/Obend/Leaf/Specialize.lean)

```lean
def emittedMember (C : Composition) (member : String) : Option LeafDef :=
  (emit C).defs.find? (·.member == member)

def matchesMember (C : Composition) (member : String) (d : LeafDef) : Bool :=
  match emittedMember C member with
  | none => false
  | some e => e.member == d.member && e.slot == d.slot && decide (e.kind = d.kind) &&
      e.reads == d.reads && Obend.Law.termEq e.code d.code

@[expose] def Candidate.supports : Candidate → List LeafPin
  | .book name C => ⟨.object name, C.code⟩ :: C.layers.map fun L => ⟨.layer L.name, L.code⟩
  | .slotBook _ _ C d => coneSupports C (slotReadCone C d.member)
  | .specialized name C _ => ⟨.object name, C.code⟩ :: C.layers.map fun L => ⟨.layer L.name, L.code⟩
  | .machine => []

@[expose] def Candidate.judge : Candidate → Bool
  | .book _ C => C.closedB
  | .slotBook _ member C d => C.closedB && matchesMember C member d
  | .specialized _ C pins => C.closedB && specializedJudgeB (emit C) pins
  | .machine => true

theorem slotBook_judge_iff (name member : String) (C : Composition) (d : LeafDef) :
    (Candidate.slotBook name member C d).judge = true ↔
      C.closedB = true ∧ emittedMember C member = some d

theorem slotBook_supports_of_judge {name member : String} {C : Composition} {d : LeafDef}
    (h : (Candidate.slotBook name member C d).judge = true) :
    (Candidate.slotBook name member C d).supports = coneSupports C (slotReadCone C member)

theorem slotBook_usable_member_eq {name member : String} {C : Composition} {d : LeafDef}
    {v : LeafView} (h : specSlot.usable (holdsAt v) (.slotBook name member C d) = true) :
    emittedMember C member = some d

theorem slotBook_forged_def_rejected (name member : String) (C : Composition) (d : LeafDef)
    (h : emittedMember C member ≠ some d) :
    (Candidate.slotBook name member C d).judge = false

theorem slotBook_moved_pin_blocks {v : LeafView} {name member : String} {C : Composition}
    {defItem : LeafDef} (hj : (Candidate.slotBook name member C defItem).judge = true)
    {p : LeafPin} (hp : p ∈ (Candidate.slotBook name member C defItem).supports)
    (hd : holdsAt v p = false) :
    ∃ d, specSlot.read (holdsAt v) (some (.slotBook name member C defItem)) =
      .blocked (.slotBook name member C defItem) d ∧ p ∈ d ∧
      ∀ q, q ∈ d ↔ q ∈ (Candidate.slotBook name member C defItem).supports ∧ holdsAt v q = false
```

### Receipt

[Source](/tmp/obend-astra-wt-1/lean/Obend/Reasons/DialecticalBlame.lean)

```lean
class ReceiptPin (Pin : Type) where
  key : Pin → String
  key_inj : ∀ {a b}, key a = key b → a = b

def bindingPayload {Pin : Type} [ReceiptPin Pin] (b : BoundSlot Pin) : List UInt8 :=
  let str := Obend.Core.HeapImage.encStrSpec
  let pairs (xs : List (String × String)) :=
    encodeFields (xs.map fun (a, v) => encodeFields [str a, str v])
  let term (t : Obend.Core.Term.Term) := (Obend.Core.HeapImage.pushTerm ByteArray.empty t).data.toList
  let i := b.iface
  let c := b.cand
  encodeFields [str "obend.bound-slot.v1", str i.slotId, str i.expectedKind, str i.intentionRef,
    leb128 i.budget.grade, leb128 i.fuel, term i.specTerm, pairs i.peerDeps,
    str c.candId, str c.slotId, str c.kindPin.name, leb128 c.kindPin.version,
    encodeFields (c.kindPin.ancestors.map fun k => encodeFields [str k.name, leb128 k.version]),
    str (ReceiptPin.key c.intentionPin), term c.implTerm, pairs c.gluingTags,
    encodeFields (c.sharedResourceIds.map str)]

theorem bindingPayload_injective {Pin : Type} [ReceiptPin Pin] {a b : BoundSlot Pin}
    (h : bindingPayload a = bindingPayload b) : a = b

def openedBindingPayloads (proof : BlindedMultiproof256) : List (Nat × List UInt8) :=
  proof.tree.syntacticOpenedLeaves.map fun (i, leaf) => (i, leaf.payload)

def expectedBindingPayloads {Pin : Type} [ReceiptPin Pin] (bindings : List (BoundSlot Pin)) :
    List (Nat × List UInt8) :=
  bindings.zipIdx.map fun (b, i) => (i, bindingPayload b)

@[expose] def verifyNonEmptyBlindedMultiproof256 {Pin : Type} [ReceiptPin Pin] (H : Hash)
    (bindings : List (BoundSlot Pin)) (proof : BlindedMultiproof256) (expectedRoot : Digest256) : Bool :=
  !proof.queriedIndices.isEmpty && (openedBindingPayloads proof == expectedBindingPayloads (Pin := Pin) bindings) &&
    verifyBlindedMultiproof256 H proof expectedRoot

theorem unrelated_opening_rejected {Pin : Type} [ReceiptPin Pin] (H : Hash)
    (bs : List (BoundSlot Pin)) (p : BlindedMultiproof256) (root : Digest256)
    (h : openedBindingPayloads p ≠ expectedBindingPayloads bs) :
    verifyNonEmptyBlindedMultiproof256 H bs p root = false

theorem receipt_bindings_unique {Pin : Type} [ReceiptPin Pin] {H : Hash}
    {xs ys : List (BoundSlot Pin)} {proof : BlindedMultiproof256} {root : Digest256}
    (hx : verifyNonEmptyBlindedMultiproof256 H xs proof root = true)
    (hy : verifyNonEmptyBlindedMultiproof256 H ys proof root = true) : xs = ys

theorem diagnoseDialecticalBlame_inl_sound {W Pin Fact Err : Type} [ReceiptPin Pin]
    {ks : Obend.Kind.Kinds} {I : Obend.Intention W String Pin Fact Err} {w : W}
    {H : Hash} {bindings : List (BoundSlot Pin)}
    {proof : BlindedMultiproof256} {expectedRoot : Digest256}
    {policyBase : Base} {policyTarget : Option String}
    {cert : AdmissibleRealizationCert}
    (h : diagnoseDialecticalBlame ks I w H bindings proof expectedRoot policyBase policyTarget = .inl cert) :
    let bAudit := buildDialecticalAuditBase ks I w H bindings proof expectedRoot
    (∀ b ∈ bindings, checkCandidateLocal ks I w b.iface b.cand = true ∧
      Obend.Equiv.CostAtMost b.cand.implTerm b.iface.budget.grade) ∧
    realizerGraphValid bindings = true ∧
    allPairsGluingCompatible bindings = true ∧
    proof.queriedIndices ≠ [] ∧
    openedBindingPayloads proof = expectedBindingPayloads bindings ∧
    verifyBlindedMultiproof256 H proof expectedRoot = true ∧
    status bAudit realizationAdmissibleAtom = .supported ∧
    unifiedEquilibriumJudge.check 0 bAudit.program (wf bAudit.program).1 = .ok ∧
    cert.slotCount = bindings.length ∧
    cert.totalDeclaredBudget = totalDeclaredSlotBudget bindings ∧
    (∀ t, policyTarget = some t → status policyBase t = .supported)
```

### DAG readback

[Source](/tmp/obend-astra-wt-1/lean/Obend/Core/MachineReify.lean)

```lean
theorem reifyMachineDag_initial_app_step (f a : Term) (hf : Scoped 0 f) (ha : Scoped 0 a) :
    reifyMachineDag (Machine.stepRaw (Machine.initial (.app f a))) = .ok (.app f a)

def readbacksJoin (a b : Term) : Bool :=
  (neighbours a).any fun x => (neighbours b).any (Obend.Law.termEq x)

theorem readbacksJoin_of_step {a b : Term} (h : Step a b) : readbacksJoin a b = true

theorem readbacksJoin_inhabited (n : Nat) : readbacksJoin (.done (.nat n)) (.nat n) = true

theorem readbacksJoin_sound {a b : Term} (h : readbacksJoin a b = true) : IEquiv a b

theorem reifyMachineDag_step_iequiv {st : State} {a : Term}
    (h : checkReifiedStep st (Machine.stepRaw st) = true) (ha : reifyMachineDag st = .ok a) :
    ∃ b, reifyMachineDag (Machine.stepRaw st) = .ok b ∧ IEquiv b a

theorem reifyMachineDag_hole_step (n : Nat) :
    reifyMachineDag (Machine.initial (.hole n [])) = .ok (.hole n []) ∧
    reifyMachineDag (Machine.stepRaw (Machine.initial (.hole n []))) =
      .error (.machineRefused .unresolvedHole)
```

### Sponsor

[Source](/tmp/obend-astra-wt-1/lean/Obend/Metatheory/SponsorAndMigration.lean)

```lean
def stepMachineKnot (st : State) : Option State :=
  match st.control with
  | .evaluate .. | .returned .. | .enter .. => some (Obend.Core.Machine.stepRaw st)
  | _ => none

theorem stepMachineKnot_eq_raw {st next : State} (h : stepMachineKnot st = some next) :
    next = Obend.Core.Machine.stepRaw st

theorem stepMachineKnot_of_tick {limits : Limits} {st next : State}
    (h : Obend.Core.Machine.step limits st = .suspended .ticks next) :
    stepMachineKnot st = some next

theorem machineHeapRegime_charges_raw_step {budget : CompositeGrade} {st next : State}
    (hc : 1 ≤ budget.cycles) (hs : stepMachineKnot st = some next) :
    machineHeapRegime.stepMetered budget st = (Obend.Core.Machine.stepRaw st, oneCycleGrade)

theorem validSponsorTrace_accounting {C : Type} (R : ImplementationRegime C)
    {c₀ cₙ : SponsoredCell C} {n : Nat} (tr : ValidSponsorTrace R c₀ n cₙ)
    (h : c₀.spent ≤ c₀.quota) :
    cₙ.spent ≤ cₙ.quota ∧ cₙ.heldCaps = c₀.heldCaps ∧ cₙ.quota = c₀.quota

theorem validSponsorTrace_preserves_invariants {C : Type} (R : ImplementationRegime C)
    {c₀ cₙ : SponsoredCell C} {n : Nat} {t₀ : Term}
    (hTr : ValidSponsorTrace R c₀ n cₙ)
    (hWf₀ : SponsoredCellWF R c₀) (hR₀ : R.reify c₀.carrier = .ok t₀)
    (covered : ∀ k mid, k < n → ValidSponsorTrace R c₀ k mid →
      R.readbackCovered (remainingGrade mid.quota mid.spent) mid.carrier) :
    SponsoredCellWF R cₙ ∧ cₙ.heldCaps = c₀.heldCaps ∧ cₙ.quota = c₀.quota ∧
    ∃ tₙ, R.reify cₙ.carrier = .ok tₙ ∧ IEquiv tₙ t₀
```

### Remaining readback statement

This candidate lemma appears in a source comment. It has no axiom declaration or proof placeholder. A proof must handle both the representation of a shared heap cell and the evaluation context reconstructed from its frames.

```lean
∀ {source a b : Term} {st : State}, Scoped 0 source →
  Obend.Core.Invariant.Reachable (Machine.initial source) st →
  reifyMachineDag st = .ok a →
  reifyMachineDag (Machine.stepRaw st) = .ok b →
  IEquiv b a
```

## Remote verification ledger

The working directory for each Lake command was `bb2:~/obend-astra-wt-1/lean`. Each command below ran under `SWARM_MEM_MAX=12G timeout --kill-after=10s 600s swarm-build`. `SWARM_TIMEOUT_SEC` was 240 for focused checks and 600 for the wider consumer builds. The outer GNU timeout enforced the wall cap. Source files were synced with `rsync -azR` using explicit worktree-relative filenames, preserving the warm cache. Repeated commands show exit codes in run order.

| Command after the wrapper | Exit codes |
|---|---|
| `lake build Obend.Leaf.Specialize Obend.Spec.CrossPackage` | 1, 1 |
| `lake build Obend.Leaf.Specialize Obend.Spec.CrossPackage Obend.Apps.SiliconKernelVerilator` | 1, 0 |
| `lake build Obend.Reasons.DialecticalBlame` | 1, 1, 1, 0 |
| `lake build Obend.Core.MachineReify Obend.Metatheory.SponsorAndMigration` | 1 |
| `lake build Obend.Core.MachineReify Obend.Metatheory.SponsorAndMigration Obend.Reasons.DialecticalBlame` | 1 |
| `lake build Obend.Leaf.Specialize Obend.Spec.CrossPackage Obend.Metatheory.SponsorAndMigration` | 1 |
| `lake env lean tests/metasystem/SlotReceiptIntentionRevivalTest.lean` | 1, 1, 0, 0, 0, 0 |
| `lake env lean ProbeJoints.lean` | 1, 0 |
| `lake build Obend.Leaf.Specialize Obend.Spec.CrossPackage Obend.Stdlib Obend.Apps.SiliconKernelVerilator Obend.Teeth.Leaf.StaticTeeth` | 1 |
| `lake build Obend.Metatheory.SponsorAndMigration Obend.Metatheory.StratifiedCut Obend.Metatheory.LiveEvolutionAndLink Obend.Reasons.DialecticalBlame Obend.Receipt.Export` | 1 |
| `lake build Obend.Leaf.Specialize Obend.Spec.CrossPackage Obend.Lower.Reflect Obend.Core.MachineReify Obend.Metatheory.SponsorAndMigration` | 1 |
| `lake build Obend.Lower.Reflect Obend.Spec.CrossPackage Obend.Reasons.DialecticalBlame Obend.Metatheory.SponsorAndMigration` | 0 |
| `lake build Obend.Stdlib Obend.Apps.SiliconKernelVerilator Obend.Teeth.Leaf.StaticTeeth Obend.Teeth.Leaf.ReviewTeeth Obend.Metatheory.StratifiedCut Obend.Metatheory.LiveEvolutionAndLink Obend.Receipt.Export` | 0 |
| `lake build Obend.Metatheory.SponsorAndMigration Obend.Metatheory.StratifiedCut Obend.Metatheory.LiveEvolutionAndLink` | 0 |
| `lake env lean tests/metasystem/FutamuraAndObjectsTest.lean` | 0 |
| `lake env lean tests/metasystem/HouyhnhnmMetatheoryTest.lean` | 0, 0 |
| `lake env lean tests/m1/Challenger2Test.lean` | 0 |
| `env LEAN_NUM_THREADS=2 lake --log-level=error build +Obend.Census +metasystem.ExpVerkleAndOpenHashTest +metasystem.FrustumLivingScreenshotTest +metasystem.FutamuraAndObjectsTest +metasystem.GrainPowerboxMembraneTest +metasystem.MetaprogPdeCompilerTest +metasystem.PdeAcceleratorBridgeTest +metasystem.ReactiveNotebookTest +metasystem.Sel4MicrokitKernelTest +metasystem.SurviveFireAndContinuationTest +metasystem.SwitchedCapRfAndPdeCertTest +metasystem.TrueFutamuraAndBytecodeJitTest` | 143 |
| `env TMPDIR=/home/build/obend-astra-wt-1/.experiment-tmp LEAN_NUM_THREADS=2 lake build Obend.Hardware.VerilateRunner` | 0 |
| `env TMPDIR=/home/build/obend-astra-wt-1/.experiment-tmp LEAN_NUM_THREADS=2 lake --log-level=error build +Obend.Census +metasystem.ExpVerkleAndOpenHashTest +metasystem.FrustumLivingScreenshotTest +metasystem.FutamuraAndObjectsTest +metasystem.GrainPowerboxMembraneTest +metasystem.MetaprogPdeCompilerTest +metasystem.PdeAcceleratorBridgeTest +metasystem.ReactiveNotebookTest +metasystem.Sel4MicrokitKernelTest +metasystem.SurviveFireAndContinuationTest +metasystem.SwitchedCapRfAndPdeCertTest +metasystem.TrueFutamuraAndBytecodeJitTest` | 143 |
| `env TMPDIR=/home/build/obend-astra-wt-1/.experiment-tmp lake build Obend.Metatheory.SponsorAndMigration Obend.Core.MachineReify Obend.Metatheory.StratifiedCut Obend.Metatheory.LiveEvolutionAndLink Obend.Reasons.DialecticalBlame Obend.Receipt.Export` | 0 |

The two `ProbeJoints.lean` runs were temporary diagnostics. The first printed the depth-two cone and both evaluated numerals, then failed to resolve the unqualified name `holdsAt` in a separate expression. The second printed the four-name cone and `some false` for stale-view admission. The persistent tests retain the assertions. The initial library failures exposed a private helper referenced by an exposed declaration, missing lookup hypotheses in the two cross-package proofs, and a kernel-reduction issue in the lowering witness. On B, `rfl` could not unfold the well-founded Merkle builder into the expected list. The builder projection theorem fixed this. Public test statements also needed public fixture names. An intermediate mixed batch saw a missing MachineReify olean during a rebuild. The ordered downstream build subsequently passed.

The first census invocation was stopped after the SAT solver produced truncated LRAT proofs in `Hardware.VerilateRunner`. At inspection the shared `/tmp` had only 332 KiB free. Re-running that unmodified module with a worktree-local `TMPDIR` succeeded. The second combined census invocation reached the cgroup's 12,884,901,888-byte limit and systemd recorded `oom-kill`. The subsequent verification used one module target at a time and retained the memory cap.

### Mechanical gates

All commands ran on bb2 from the worktree root under the same wrapper. Each used `--repo . --workspace . --state-dir .experiment-checks`.

| Additional command and flags | Final exit | Result |
|---|---:|---|
| `obb lint --strict --strict-expose --strict-harnesses` | 0 | Zero errors. The four warnings identify pre-existing modules above 4,000 lines. |
| `obb cone` | 0 | Public cone depth 54, zero public meta-import leaks. |
| `obb pipeline check --strict` | 2 | `UNDECLARED`. The scanner found zero obligation classes and reported zero smuggled sorries or axioms. A release process requiring all five gates green still needs a decision about the repository's Stage-A inventory. |
| `obb apex check --strict-islands` | 0 | 314/314 apex declarations, 3/3 planned materialized, 661/661 modules wired, zero unwired leaf islands. |
| `obb harness check` | 0 | 11 files checked, zero issues. |

The first strict lint pass identified the abstract pin type parameter in the new receipt check. Making the parameter explicit at the serializer call cleared the error. A source-step inhabitedness lemma and the name `receipt_bindings_unique` cleared the remaining warnings in the changed modules. `git diff --check` passed across all three commits. The Houyhnhnm transitive audit reported no package constant resting on `sorryAx` or a declared axiom. Its separate compiled-trust inventory reported eight existing replayed oracles in Hardware dependencies. The new sources introduce no oracle.

### Downstream build and diagnostic controls

The verifier visited prerequisites before each test and requested fresh or missing oleans individually. It then traversed the package census. Its exact per-target invocation, from the same remote Lean directory, was:

```sh
env TMPDIR=/home/build/obend-astra-wt-1/.experiment-tmp LEAN_NUM_THREADS=1 \
  SWARM_TIMEOUT_SEC=600 SWARM_MEM_MAX=12G \
  timeout --kill-after=10s 600s swarm-build lake --log-level=error build "+$module"
```

Per-target names, exit statuses, elapsed times and dependency skips are in `bb2:~/obend-astra-wt-1/.experiment-checks/cone-build/results.tsv`. The adjacent module logs give the full Lean diagnostics. The driver's `-15` means SIGTERM (shell exit 143). For the memory failures below, systemd separately recorded `oom-kill` at exactly 12,884,901,888 bytes.

- **ExpVerkleAndOpenHashTest.** The build and a direct `env TMPDIR=/home/build/obend-astra-wt-1/.experiment-tmp LEAN_NUM_THREADS=1 lake env lean tests/metasystem/ExpVerkleAndOpenHashTest.lean` each exited 143. Repeating the latter with `MIMALLOC_PURGE_DELAY=0` and Lean flags `-j1 -DElab.async=false` also exited 143. These runs produced no type error. The test imports Leaf.Specialize in its broad private-body inventory. It has no slot-book assertion.
- **StageBInstances.** This 5,024-line prerequisite hit the cap in its individual build. The transitive source imports of `Obend.Trailblaze.StageBInstances` exclude all five edited Leaf, CrossPackage, Reasons, MachineReify and Sponsor library modules. Its missing artifact blocked the Sel4 test through `IrreversibleOutbox` and `Sel4MicrokitKernel`.
- **SurviveFireAndContinuationTest.** The checked-in file's only error was the final `#assert_axioms_tree` at line 441. It reported 635 declarations, including private definitions in `SemidirectGsp` and `Logic`. A control using the exact same test body and six additional `import all` lines passed the census. The added modules were `Obend.Crypto.BinaryTower256`, `Obend.Logic.EnvHarness`, `Obend.Logic.MultiTurnHoare`, `Obend.Logic.Turn`, `Obend.Vault.SemidirectGsp` and `Obend.Vault.WorldTree.ShardedWorld`. All six were already transitively imported and missing from the direct private imports at base revision `c6707b26`. The diagnostic command was `env TMPDIR=/home/build/obend-astra-wt-1/.experiment-tmp LEAN_NUM_THREADS=1 lake env lean ../.experiment-checks/SurviveImportProbe.lean`, exit 0. This private-import fix can land independently.

Eight of the eleven direct metasystem importers passed in place: the updated `FutamuraAndObjectsTest`, and the unchanged `TrueFutamuraAndBytecodeJitTest`, `FrustumLivingScreenshotTest`, `GrainPowerboxMembraneTest`, `MetaprogPdeCompilerTest`, `PdeAcceleratorBridgeTest`, `ReactiveNotebookTest` and `SwitchedCapRfAndPdeCertTest`. The three exceptions appear above. The direct M1 importer `Challenger2Test` also passed. A reverse-import scan found two library consumers outside the census traversal. The additional command `env TMPDIR=/home/build/obend-astra-wt-1/.experiment-tmp LEAN_NUM_THREADS=1 lake --log-level=error build +Obend.Teeth.CertifiedPartialViewTeeth +Obend.Teeth.SemidirectGspTeeth` exited 0 for both.

The independent build of `Obend.SemanticKG.SemanticCert` also reached the cgroup limit. The file imports the Leaf changes transitively, with no direct slot-book use. Running `env TMPDIR=/home/build/obend-astra-wt-1/.experiment-tmp LEAN_NUM_THREADS=1 MIMALLOC_PURGE_DELAY=0 lake env lean -j1 -DElab.async=false Obend/SemanticKG/SemanticCert.lean` reproduced exit 143 at the same memory peak. This blocked `Obend.Judge` and the FFI bridge before their own elaboration.

**Library closure.** The reverse-import scan yielded 149 library targets including `Leaf.Specialize` itself. Lake verified the current build traces and artifacts for 130 of them in one `--no-build` invocation (exit 0, 528 jobs). That check would fail for a stale target. `SemanticKG.SemanticCert` hit the cap itself. The other 18 could not elaborate because of missing prerequisites. The seven final buildable proof modules passed in a 301-job build (exit 0) using `env TMPDIR=/home/build/obend-astra-wt-1/.experiment-tmp LEAN_NUM_THREADS=1 lake --log-level=error build +Obend.Teeth.Hardware.Fixtures +Obend.Teeth.Leaf.ReviewTeeth +Obend.Teeth.Hardware.SiliconTeeth +Obend.Teeth.Leaf.MachineSeven +Obend.Teeth.Lower.Fixtures +Obend.Teeth.Spec.TermWire +Obend.Teeth.Vault`.

<details>
<summary>Exact Lake freshness check for the 130 buildable library targets</summary>

```sh
env TMPDIR=/home/build/obend-astra-wt-1/.experiment-tmp LEAN_NUM_THREADS=1 \
  lake --no-build --log-level=error build \
  +Obend.Analysis.Cli +Obend.Analysis.LaxWendroffConvergence +Obend.Analysis.NonlinearPdeCli \
  +Obend.Analysis.RelativityBssnZ4c3D +Obend.Apps.FidgetCam +Obend.Apps.FidgetCamCert \
  +Obend.Apps.FocHil +Obend.Apps.RelativityZ4cApp +Obend.Apps.SdrFt8Rx \
  +Obend.Apps.SiliconKernelVerilator +Obend.Apps.ZkNtt +Obend.Consensus.Finality \
  +Obend.Doc +Obend.Doc.Backlinks +Obend.Doc.Graph \
  +Obend.Doc.Merge +Obend.Doc.Patch +Obend.Doc.ReactiveNotebook \
  +Obend.Doc.Render +Obend.Doc.Section +Obend.Doc.Structured \
  +Obend.Doc.WorkbookEngine +Obend.Elab.AutoCert +Obend.Elab.AutoCertTaylorSound \
  +Obend.Elab.PdeSolverElab +Obend.Elab.Workbook +Obend.FFI.BridgeTypes \
  +Obend.Hardware.Cli +Obend.Hardware.Codec +Obend.Hardware.Fabulous.Cli \
  +Obend.Hardware.Hvm +Obend.Hardware.Hvm.Inet +Obend.Hardware.Hvm.Lower \
  +Obend.Hardware.HvmConfluence +Obend.Hardware.HvmStrongConfluence +Obend.Hardware.Judge \
  +Obend.Hardware.MultiDStencilCorrect +Obend.Hardware.NotebookProjection +Obend.Hardware.OpenHypergraphQuotient \
  +Obend.Hardware.PdeHypergraphSymmetry +Obend.Hardware.PdeSolvers +Obend.Hardware.PinoutEquiv \
  +Obend.Hardware.PipelinedRisc +Obend.Hardware.QuantumMatter +Obend.Hardware.ReductionMachine \
  +Obend.Hardware.ReductionMachine.Arena +Obend.Hardware.VerilateRunner +Obend.Hardware.YosysLec \
  +Obend.Leaf.BytecodeRegisterJit +Obend.Leaf.LinkSpecialize +Obend.Leaf.Served \
  +Obend.Leaf.Specialize +Obend.Leaf.Static +Obend.Ledger.Cli \
  +Obend.Ledger.Commit +Obend.Ledger.Report +Obend.Ledger.Vault \
  +Obend.Lower.DiscrTreeLUT +Obend.Lower.ExprCAM +Obend.Lower.ExprCAM.ConeAndWire \
  +Obend.Lower.ExprCAM.HwTypes +Obend.Lower.LeanKernel +Obend.Lower.MetaUnify \
  +Obend.Lower.Proofs.SiliconKernel +Obend.Lower.Reflect +Obend.Lower.SiliconElabFabric \
  +Obend.Metatheory.LiveEvolutionAndLink +Obend.Metatheory.StratifiedCut +Obend.Polis.EpiphanyCompositor \
  +Obend.Polis.GrainCustodyHost +Obend.Polis.GrainPowerbox +Obend.Run.Adapter \
  +Obend.Run.Core4 +Obend.Run.Proofs.Adapter +Obend.Run.Proofs.Core4 \
  +Obend.SemanticKG.Databank +Obend.SemanticKG.HypergraphChase +Obend.SemanticKG.SpanParse \
  +Obend.Spec.Capture +Obend.Spec.CrossPackage +Obend.Spec.FrontEnd \
  +Obend.Spec.Identity +Obend.Spec.Preview +Obend.Spec.Proofs.FrontEndAdequacy \
  +Obend.Spec.Workspace +Obend.Stdlib +Obend.SymbolicZk.CamUnifyArith \
  +Obend.Tactic.SiliconElab +Obend.Teeth.CertifiedPartialViewTeeth +Obend.Teeth.Extracted.AnalysisTeeth \
  +Obend.Teeth.Extracted.DocVaultSlotTeeth +Obend.Teeth.Extracted.RunLeafLowerTeeth +Obend.Teeth.Hardware.CliffordKernel \
  +Obend.Teeth.Hardware.Fixtures +Obend.Teeth.Hardware.SiliconTeeth +Obend.Teeth.Leaf.MachineSeven \
  +Obend.Teeth.Leaf.ReviewTeeth +Obend.Teeth.Leaf.StaticTeeth +Obend.Teeth.Lower.Fixtures \
  +Obend.Teeth.RunExamplesTeeth +Obend.Teeth.SemidirectGspTeeth +Obend.Teeth.Spec.TermWire \
  +Obend.Teeth.Vault +Obend.Vault.Affordance +Obend.Vault.Branch \
  +Obend.Vault.BranchCli +Obend.Vault.CertifiedPartialView +Obend.Vault.CheckedCarry \
  +Obend.Vault.Cli +Obend.Vault.DecodeCache +Obend.Vault.Escrow \
  +Obend.Vault.Form +Obend.Vault.FormCheck +Obend.Vault.FormCheckCache \
  +Obend.Vault.FrustumMembrane +Obend.Vault.Json +Obend.Vault.Law \
  +Obend.Vault.Log +Obend.Vault.Merge +Obend.Vault.Page \
  +Obend.Vault.Rehydration +Obend.Vault.Replay +Obend.Vault.Retention \
  +Obend.Vault.Store +Obend.Vault.SurviveFirePor +Obend.Vault.SwarmLedgerSeams \
  +Obend.Vault.TransclusionAndMirror +Obend.Vault.Transport +Obend.Vault.WorldTree \
  +Obend.Vault.WorldTree.ShardedWorld
```

</details>

The eighteen dependency-blocked library targets were `Obend`, `Obend.Apps.SovereignDrex`, `Obend.Census`, `Obend.Doc.SemanticKG`, `Obend.FFI`, `Obend.FFI.Bridge`, `Obend.Judge`, `Obend.Main`, `Obend.OS.Sel4MicrokitKernel`, `Obend.OS.SmmuDmaConfinement`, `Obend.OS.SmmuRadixTables`, `Obend.Polis.PqThresholdCustody`, `Obend.Polis.SecureHardwareEnv`, `Obend.Teeth.Extracted.AppsTeeth`, `Obend.Teeth.Extracted.CoreTeeth`, `Obend.Teeth.Extracted.HardwareCryptoZkTeeth`, `Obend.Vault.IrreversibleOutbox` and `Obend.Vault.UnifiedDeos`. A distinct freshness check, `env TMPDIR=/home/build/obend-astra-wt-1/.experiment-tmp LEAN_NUM_THREADS=1 lake --no-build --log-level=error build +Obend.Census`, exited 3 twice. After the sequential traversal finished, it named exactly two targets, `Obend.SemanticKG.SemanticCert` and `Obend.Trailblaze.StageBInstances`.

The sequential traversal accounted for all 743 selected nodes, including the direct metasystem tests and the census prerequisites. Of 583 individual Lake commands, 579 returned 0, three reached the memory cap and one reached the failing private-body census. It skipped 19 dependency-blocked nodes and reused current artifacts for the other 141. The two out-of-census proof targets and the fixed-import diagnostic run are reported separately above.
