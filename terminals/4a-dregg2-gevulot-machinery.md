# 4a. The gevulot machinery in breadstuffs / Dregg2

Read-only investigation of `/Users/ember/dev/breadstuffs` at `origin/main` = `83908efd` (2026-11-15). Local `main` is 1 commit ahead and 39 behind; everything below was read with `git show origin/main:<path>`, and every line number is a line number in that ref. Paths are relative to the repository root unless they start with `/`. Nothing was built or run.

## What the earlier reader got wrong

The earlier reader searched obend, found little, and reported that the repositories disagree with ember's account. Ember's account is accurate, on three counts.

1. **It is in breadstuffs, as ember said.** All three axes are here: graded data (`Visibility`, `Tier`, `FieldVisibility`, `ReadCap`), graded predicates (`RelPred`, `PrivPred`, `WitnessedKind`, the emitted predicate circuits), and graded programs (public constraint programs, committed programs behind a hash, the private-operator cost cliff), with prices attached.
2. **It is not filed under that name.** "Gevulot" occurs in none of the four repositories. A search by name finds nothing anywhere, including here. The repository's words are disclosure dial, privacy tiers, private predicates, selective disclosure, membrane, fog of war, attestation cube.
3. **Obend holds part of it too.** `/Users/ember/dev/obend/lean/Obend/Polis/PrivatePredicate.lean:815-825` is a `PrivPred` with the same three fragments, and `/Users/ember/dev/obend/lean/Obend/Vault/Projection.lean:5` says "Absorbs `breadstuffs/Dregg2/Deos/FogOfWar.lean`". "Little in obend" was an undercount.

The founding note makes the match explicit. `.docs-history-noclaude/private-predicates.md:17-20` (May 2026) is a grid of public/private data against public/private predicate with a cost and a date on every cell, and `.docs-history-noclaude/programmable-predicates.md:254-291` adds public versus committed programs. That is ember's sentence, written down in May 2026.

## What is here, in brief

- **The grading is modelled thoroughly.** Three independent dials (how much is disclosed, to whom the proof is convincing, how final the turn is) are each defined, ordered and bundled into one per-turn type, `Turn.Attest` (§1.5). Nothing carries that type on a real turn.
- **Most privacy theorems are definitions read back.** The hiding theorems are facts about projection functions; the "reveals nothing" theorems are labels assigned by definition; the cryptographic content is named as an outside obligation every time (§2). Two statements are worse than weak: `unlinkable` is satisfied by a view that *is* the recipient, and the value-level conservation theorem assumes an injectivity that no finite group has (§2.3, §2.5). The repository proves several of its own gaps: an accepted compound-AND trace with all inputs false, and vacuous deployed bindings for custom proofs and sovereign cells (§2.7, §2.11).
- **One cell of the grid runs.** Private value, public threshold, public program: authored in Lean, emitted, proved by Plonky3 from Rust (§3.1). At this commit the full credential presentation is deliberately shut off, the hidden-threshold and hidden-program provers are stubs, and the predicate proofs use a non-hiding configuration over a constant trace, which by my reading exposes the value (§3.2; inferred, not run).
- **Views are computed, never recorded.** No per-party log of what was shown exists in Lean or Rust, and the design says reads leave no trace (§4.2). Grants are objects; uses are not.
- **Against gevulot** (§5): choosing what to share and with whom is here; proving without sharing is here in one cell; the per-exchange contract, the proof convincing only its recipient, and each party grading its own side of an exchange are modelled only; hiding from your counterparty, a memory of what was shared, and un-sharing are absent, the last two by stated choice.
- **Carried forward** (§6): nanodregg dropped all of it by ember's ruling; minidregg kept the shapes on hash-based primitives and lists the disclosure dial as owed; obend absorbed the predicate shapes and the per-viewer projection as transparent checks.

How this was read: the Lean files named in §1 and §2 were read directly: in full for `Predicate`, `PrivatePredicate`, `SelectiveDisclosure`, `Disclose` and `EpistemicDial`, and by header and theorem statement for the rest. Design-record quotes were located by a sub-agent and each one quoted here was re-checked against `origin/main`. Rust facts are marked in §3 as checked or (survey). The sibling survey in §6 covers definitions and headers; I re-checked the minidregg, nanodregg and obend items quoted there, and not the rest of the tables.

## 0. Orientation

The word "gevulot" does not occur anywhere in `origin/main` (`git grep -i gevulot origin/main` returns nothing; nor do "Quantum Thief", "Rajaniemi", "exomemory"). The thing itself is here under the repository's own names:

| gevulot idea | name in this repository | where |
|---|---|---|
| how much of your state another party sees | privacy tiers, the disclosure dial, `Tier`, `Dial` | `metatheory/Dregg2/Privacy.lean`, `metatheory/Metatheory/EpistemicDial.lean`, `metatheory/Dregg2/Circuit/Argus/Disclose.lean` |
| proving a fact about hidden state | private predicates, witnessed predicates, selective disclosure | `metatheory/Dregg2/Authority/{PrivatePredicate,Predicate,SelectiveDisclosure}.lean` |
| to whom a proof is convincing | the transferability dial (designated verifier) | `metatheory/Dregg2/Authority/DesignatedVerifier.lean` |
| a per-exchange point combining these | the attestation cube `Turn.Attest` | `metatheory/Dregg2/AttestCube.lean` |
| per-viewer perception | fog of war, membrane | `metatheory/Dregg2/Deos/{FogOfWar,Membrane}.lean` |
| what leaks anyway | the metadata boundary | `metatheory/Dregg2/Privacy/Metadata.lean` |

One file on the suggested reading list is not part of this subject. `metatheory/Dregg2/Bridge/PublicEvalWeld.lean` is about the Mina/kimchi verifier: it proves that the hand-rolled evaluation `publicEvalAt` of the public-input polynomial `p(ζ)` equals the shipped `KimchiVerify.publicEval` (`publicEvalAt_is_publicEval`, line 177) and that `powFast` computes `^` (`powFast_eq_pow`, line 84). "Public" there means the public inputs of a SNARK, not public predicates.

## 1. The model

### 1.1 Data: three things can be hidden, at three places

`metatheory/Dregg2/Privacy.lean:1-49` states the design as "the three privacy tiers", "distinguished by *what* is hidden": a field's value, an amount, and who interacts with whom.

**Field tier.** Each named slot of a cell record is marked public or private (`metatheory/Dregg2/Privacy.lean:70-95`):

```lean
inductive Visibility where
  | pub
  | priv
  deriving DecidableEq, Repr

abbrev FieldVisibility (Name : Type u) := Name → Visibility
abbrev State (Name : Type u) (V : Type u) := Name → V
abbrev Obs (Name : Type u) (V : Type u) := Name → Option V

def project {Name V : Type u} (s : State Name V) (vis : FieldVisibility Name) :
    Obs Name V :=
  fun n => match vis n with
    | Visibility.pub  => some (s n)
    | Visibility.priv => none
```

**Value tier.** An amount is hidden behind an additively homomorphic commitment (`metatheory/Dregg2/Privacy.lean:124`, `structure Commitment` with fields `commit : V → B → C` and `homomorphic`). The predicate layer uses its own concrete carrier (`metatheory/Dregg2/Authority/PrivatePredicate.lean:64-69`):

```lean
structure Committed where
  value : Int
  blinding : Int
  deriving Repr
```

"The prover knows `value`/`blinding`; the verifier knows only the commitment" (same file, lines 61-63).

**Graph tier.** Stealth addresses, a zero-knowledge authority chain, blinded set membership, and nullifiers, as abstract carriers bundled with their laws in two classes, `GraphPrivacyKernel` (`metatheory/Dregg2/Privacy.lean:349-389`) and `BlindedMembershipKernel` (lines 396-416).

**Whole-cell grade.** The cell a turn writes can be shown at one of three settings (`metatheory/Dregg2/Circuit/Argus/Disclose.lean:131-153`):

```lean
inductive Tier where
  | trusted
  | selective (sel : FieldName → Bool)
  | sovereign

def Tier.mask : Tier → FieldVisibility FieldName
  | .trusted       => fun _ => Visibility.pub
  | .selective sel => fun f => if sel f then Visibility.pub else Visibility.priv
  | .sovereign     => fun _ => Visibility.priv

def DiscloseAt (tier : Tier) (k : RecordKernelState) (c : CellId) : Obs FieldName Int :=
  project (cellView k c) tier.mask
```

(`sovereign` is the fully private setting; the file notes at lines 136-138 that `private` is a Lean keyword.) So the data grade is a per-field boolean mask; `trusted` and `sovereign` are the two constant masks and `selective` is every mask in between.

There is also a kernel effect that takes a cell private for good: `makeSovereignA` replaces a cell's host-readable record with a commitment-only record `[(commitmentField, .dig (stateCommitment (cell target)))]` (`metatheory/Dregg2/Circuit/Spec/sovereigncommitment.lean:1-37`, `metatheory/Dregg2/Circuit/Argus/Effects/MakeSovereign.lean:1-37`). After that the ledger holds 32 bytes and the owner proves each transition `old_commit → new_commit`.

### 1.2 The grades of disclosure

The single scale every disclosure story is mapped onto (`metatheory/Metatheory/EpistemicDial.lean:63-73`):

```lean
inductive Dial where
  /-- One bit. The verifier learns ONLY acceptance ... -/
  | acceptanceOnly
  /-- Chosen facts + the conclusion. ... -/
  | selective
  /-- Cleartext + trace. ... -/
  | fullDisclosure
  deriving DecidableEq, Repr
```

It is given a `LinearOrder` and `BoundedOrder` by ranking the constructors 0, 1, 2 (lines 81-105). The same file names "dregg2's three privacy modes `{Trusted, Selective, Fully-Private}`" (line 10) and defines them as `Dregg2Mode` (lines 259-266), which it later calls "invented mode enums ... same-file toys" (line 380). The real type it then ties to the dial is `Privacy.Visibility`: `priv ↦ acceptanceOnly`, `pub ↦ fullDisclosure` (`visToDial`, lines 414-416).

An older, four-point scale classifies predicates by what the verifier ends up holding (`metatheory/Metatheory/ConstructiveKnowledge.lean:168-178`):

```lean
inductive EpistemicPosition where
  | cleartext     -- the verifier learns the full content
  | commitment    -- the verifier learns a binding commitment to the content
  | acceptance    -- the verifier learns ONLY that the statement is accepted
  | outOfBand     -- settled out of band: the verifier learns nothing in-band
```

(comments abridged from the docstrings at those lines). The prose order is "`Cleartext-inside ⊑ Commitment-inside ⊑ Acceptance-inside ⊑ Out-of-band` — the four predicate-kinds, ordered by *how much the verifier learns*" (lines 152-155).

Each of several verifiers can sit at a different notch of the same schedule (`metatheory/Metatheory/EpistemicDial.lean:490-501`):

```lean
structure PartySchedule (ι : Type v) (I P W : Type u) [Preorder I] [Verifiable P W] where
  S : DiscloseAt I P W
  pos : ι → Dial

def learnedBy (PS : PartySchedule ι I P W) (i : ι) : I := PS.S.leaked (PS.pos i)
```

This is the closest thing in the repository to "what I share with *you* differs from what I share with *them*": a per-party dial position over one shared disclosure schedule.

### 1.3 Predicates: public, private, and witnessed

**Public (cleartext) predicates.** The guard language over named cleartext slots (`metatheory/Dregg2/Authority/RelationalClosure.lean:83-95`):

```lean
inductive RelPred where
  | affineLe (terms : List Term) (k : Int)   -- Σ cᵢ·record[fᵢ] ≤ k
  | and (p q : RelPred)
  | or (p q : RelPred)
  | not (p : RelPred)
  | top
  | bot
```

Bounded quantifiers sit on top and compile back into it (`metatheory/Dregg2/Authority/QuantifiedPredicate.lean:68-74`):

```lean
inductive QuantPred (ι : Type) where
  | forall_ (range : List ι) (P : ι → RelPred)
  | exists_ (range : List ι) (P : ι → RelPred)
  | memberOf (kind : WitnessedKind)
```

**Witnessed predicates.** A predicate whose truth is established by a proof checked by a registered verifier, the prover untrusted (`metatheory/Dregg2/Authority/Predicate.lean:35-67`):

```lean
inductive WitnessedKind where
  | dfa
  | temporal
  | merkleMembership
  | nonMembership
  | pedersen
  | blindedSet
  | bridge
  | custom (vk : Nat)
  deriving DecidableEq, Repr

abbrev Verifier (Stmt Wit : Type) := Stmt → Wit → Bool
abbrev Registry (Stmt Wit : Type) := WitnessedKind → Option (Verifier Stmt Wit)
```

The header says it mirrors `cell/src/predicate.rs` `WitnessedPredicateKind`, and that `custom (vk)` is "the OPEN extension point: an app-registered, content-addressed verifier keyed by `vk`" (lines 50-52).

**Private predicates.** A predicate over a mix of committed and cleartext values (`metatheory/Dregg2/Authority/PrivatePredicate.lean:82-87, 178-197, 235-243`):

```lean
structure PrivAffineEq where
  ins : List Committed
  outs : List Committed

structure RangeClaim (Digest : Type) where
  commitment : Digest
  lo : Int
  hi : Int

structure WitnessedRange (Digest : Type) (Proof : Type) where
  reg : Registry (RangeClaim Digest) Proof
  vk : Nat
  claim : RangeClaim Digest

structure PrivPred (Digest Proof : Type) where
  affine : PrivAffineEq
  range : Option (WitnessedRange Digest Proof)
  clear : RelPred
  cleartext : Value
```

So one predicate is a conjunction of three fragments of different privacy and price: a homomorphic equality over commitments, an optional witnessed range proof, and a cleartext `RelPred`. Its overall grade is the join of the three (`PrivPred.disclosure`, lines 330-331; `affineDisclosure`, `rangeDisclosure` are `Dial.acceptanceOnly` by definition at lines 314 and 318; `clearDisclosure` at lines 323-326 is `fullDisclosure` for anything except the literal `top`/`bot`).

**Credential predicates.** What a holder can prove about a hidden attribute (`metatheory/Dregg2/Authority/SelectiveDisclosure.lean:47-60, 86-88, 105-112, 129-138`):

```lean
inductive Predicate where
  | gte (threshold : Nat) | lte (threshold : Nat) | gt (threshold : Nat)
  | lt (threshold : Nat)  | neq (target : Nat)    | inRange (low high : Nat)

structure Credential (n : Nat) where
  attr : Fin n → Nat

structure ProvenPredicate {n : Nat} (cred : Credential n) where
  slot : Fin n
  pred : Predicate
  holds : evalPred pred (cred.attr slot) = true

structure Presentation {n : Nat} (cred : Credential n) where
  disclose : Fin n → Bool
  predicateProofs : List (ProvenPredicate cred)
  blinding : Nat
  anonymous : Bool
```

**In the circuit.** The public/private split is concrete column by column. For `value > threshold` (`metatheory/Dregg2/Circuit/Emit/PredicatesGtEmit.lean:43-74`): `INPUT` (column 0) is the private value, `PI_THRESHOLD` (public input 0) the public threshold, `PI_FACT_COMMITMENT` (public input 1) a public commitment to the fact, and `BLINDING` (column 24) "a PRIVATE witness column ... the prover chooses it and the verifier never learns it" (lines 57-70), so that two presentations of one fact carry different public commitments.

### 1.4 Programs

This is the thinnest of the three axes in Lean and the best documented in the design records.

**What a program is.** A cell's program is a `RecordProgram`: "the admissibility filter ... decidable and computable", "faithfully transcribed from dregg1's ~21-variant `StateConstraint` catalog (`cell/src/program.rs`)", with witnessed constraints "*declared* here and routed to their seam downstream" (`metatheory/Dregg2/Exec/Program.lean:1-20`). In the model the program is public: the executor and every re-executing validator evaluate it over the record.

**How a program is named.** By a content hash of four things (`metatheory/Dregg2/Authority/VerificationKey.lean:71-80`):

```lean
structure VkComponents where
  programHash : Nat
  airFingerprint : Nat
  verifierFingerprint : Nat
  provingSystem : ProvingSystemId
```

A proof-authorized turn must claim the verification-key hash the cell currently holds (same file, lines 114-135, after Mina's side-loaded keys). This is what makes a hidden program *possible*: a verifier can check a proof against a key hash without holding the program. `WitnessedKind.custom (vk : Nat)` is the same idea at the predicate level.

**What "private program" means in the design records.** Three different things, at three prices.

1. *Committed program*: hidden from third parties, known to the prover. `.docs-history-noclaude/programmable-predicates.md:254-273`: "The verifier commits to a program without revealing it: `program_hash = Poseidon2(program_bytes)` ... Third parties see only `program_hash` — they learn 'some program was satisfied' but not which program. The prover learns the program (necessary for proof generation). ... **When to use:** Proprietary business logic (hiring thresholds, risk models, scoring algorithms) where the program itself is a trade secret." The same document's public counterpart (lines 290-291): "Programs are public (anyone can inspect them). Privacy comes from the INPUTS, not the program."
2. *Private predicate*: hidden from the prover too. `.docs-history-noclaude/private-predicates.md:17-20` gives the grid this whole subject is organised around:

   | | **Public Predicate** | **Private Predicate** |
   |---|---|---|
   | **Public Data** | Trivial (no proof needed) | "Prove this public dataset satisfies a condition I won't reveal" |
   | **Private Data** | Current `PredicateAir`: "Prove my secret value >= your public threshold" | "Prove my secret value satisfies your secret threshold" |

   and widens it to six classes A–F (lines 28 onward; summary table at 582-591). "Program obliviousness: Prove satisfaction of a program you don't know" is listed as a research frontier (`programmable-predicates.md:607-608`).
3. *Private cell program*: a hidden cell that issues public claims. `docs/deos/SHIELDED-CELLS.md:52-53`: "**M2-d** — **ZK attestations**: a private cell program issuing a *public verifiable claim* — 'this hidden cell satisfies predicate P / made this valid transition,' checkable, revealing nothing". Status in that file, lines 81-83: "tested library primitives ..., not yet Effects."

**What Lean has for hidden programs.** No type represents a program the verifier does not hold. The pieces present are the key-hash discipline above, the `custom (vk)` slot, and the refutation in §2.11: the deployed constraint that should bind a custom sub-proof to a verifying proof is vacuous.

**What Rust has for hidden programs.** A hash-only program shape exists and is refused (`cell/src/program/types.rs:6`, `cell/src/program/eval.rs:132-134`):

```rust
pub enum CellProgram { None, Predicate(Vec<StateConstraint>), Cases(Vec<TransitionCase>), Circuit { circuit_hash: [u8; 32] } }
// evaluate:
CellProgram::Circuit { circuit_hash } => Err(ProgramError::CircuitProofRequired { circuit_hash: *circuit_hash }),
```

(the enum is abridged to its variants). The Rust survey found `circuit_hash` read nowhere under `turn/src`, and found that `Custom { vk_hash }` verifiers are resolved through a host-side program registry that holds the predicate bytes (`cell/src/predicate.rs:73-114`, `turn/src/executor/membership_verifier.rs:643`). The two bridge entry points for hidden predicates are stubs that say so: `prove_committed_threshold` returns `None` ("no proof can be produced (the retired hand-AIR gadget is gone)", `bridge/src/present.rs:3094-3106`), and the programmable-predicate provers return `Unsupported` (`bridge/src/present.rs:3201, 3223`, by the survey). A `circuit/descriptors/by-name/committed-threshold.json` and `metatheory/Dregg2/Circuit/Emit/CommittedThreshold{Emit,Refine}.lean` do exist in the tree, so that stub's comment ("has no emitted IR-v2 descriptor") is either stale or the descriptor is unwired; I did not resolve which.

So on the program axis: public programs run; committed programs are designed, were once built against the old engine, and are not provable at this commit; programs hidden from the prover were research from the start.

### 1.5 Two further axes: to whom, and how final

`metatheory/Dregg2/Authority/DesignatedVerifier.lean:1-40` observes that the shipped verifier "takes only `&self`" and so "the model cannot even express 'convincing only to verifier V'", calls this "a genuine missing axis", and adds it (lines 117-123):

```lean
inductive TransferDial (Verifier : Type) where
  | transferable
  | designated (V₀ : Verifier)
```

`metatheory/Dregg2/AttestCube.lean:69-76` then bundles three dials into one per-turn point:

```lean
structure Turn.Attest (V : Type) where
  disclosure : Dial
  transferability : TransferDial V
  agreement : Tier        -- Finality.Tier: causal < ackThreshold < bft < constitutional
```

with the header gloss: disclosure is "*How much* a verifier learns", transferability is "*To whom* the proof is convincing", agreement is "*How finalized* the turn is" (lines 10-18). This is the nearest formal object to a gevulot contract's terms. Nothing in the repository carries a `Turn.Attest` on an actual turn: the file "ASSEMBLES three independently-proved dials" (line 4) and proves facts about the product type.

"For how long" exists on a different object: authority tokens carry time-window caveats (`metatheory/Dregg2/Authority/Caveat.lean:66-78`, constructors `validAfter`, `validUntil`, `heightLt`). Those bound when a capability may be exercised; they do not un-disclose anything already shown.

### 1.6 What "varying levels of expense" means

No single ladder covers data, predicates and programs. There are five partial price lists, in four different units. The first three are in Lean; the fourth and fifth are in design records.

**(a) The private-predicate ladder, qualitative.** `metatheory/Dregg2/Authority/PrivatePredicate.lean:7-22`, "the graded ladder of cost vs. disclosure":

| fragment | price as written | what the verifier does |
|---|---|---|
| affine equality over committed values | "FREE + PRIVATE ... with ZERO extra ZK machinery" | adds commitments, compares |
| affine ≤ / range over a committed value | "a witnessed range proof" | runs a registered range verifier |
| non-linear over committed values | "full witnessed ZK (also `witnessed(vk)`)" | runs a registered proof verifier |
| cleartext `RelPred` | (reveals its slots) | evaluates it |

No unit is attached. The matching disclosure "price" is a dial position, not a compute cost: committed fragments are charged `⊥`, any cleartext fragment `⊤` (§2.3).

**(b) Constraint counts for public predicates.** `metatheory/Dregg2/Authority/RelationalClosure.lean:281-287`:

```lean
def constraintBudget : RelPred → Nat
  | .affineLe terms _ => terms.length + 1
  | .and p q          => constraintBudget p + constraintBudget q + 1
  | .or p q           => constraintBudget p + constraintBudget q + 1
  | .not p            => constraintBudget p + 1
  | .top              => 1
  | .bot              => 1
```

Unit: circuit constraints, one per syntax node. A bounded quantifier over `N` indices costs the sum of its bodies plus `N + 1` (`andFold_budget`, `orFold_budget`, `metatheory/Dregg2/Authority/QuantifiedPredicate.lean:166-183`). This is a counting function defined in Lean, proved bounded by syntactic size (`relPred_constraints_bounded`, line 294); it is not tied to the emitted descriptors. For scale, the emitted private-value `>` descriptor is 25 columns wide with a 29-bit range table and two Poseidon2 lookups (`PredicatesGtEmit.lean:72-76, 122-130`).

**(c) Coordination cost of who must know.** `metatheory/Dregg2/Authority/Epistemic.lean:955-982`:

```lean
inductive CoordCost where
  | free | quorumLatency | finalityLatency

def EpistemicAtom.cost : EpistemicAtom → CoordCost
  | .knownBy _           => .free
  | .privateTo _         => .free
  | .distributedAmong .. => .quorumLatency
  | .commonAt _          => .finalityLatency
```

Unit: rounds of coordination. Proving something to one party, or privately to one designated party, is free; to a threshold group costs a quorum round; making it common knowledge costs finality. The atoms are "DESIGN — signatures + denotation ... NOT installed here" (lines 948-951, 964-965).

**(d) Time and bytes per privacy grade (design records, May 2026).** These are the only places a grade is priced in milliseconds and kilobytes.

`.docs-history-noclaude/verification-modes.md:9-13`, for presenting a credential:

| Mode | Latency | Proof size | Verifier learns | Trust assumption |
|------|---------|-----------|-----------------|------------------|
| Trusted | ~8 us | 0 (no proof) | Everything | Verifier holds root key |
| Selective Disclosure | ~200 ms | ~45 KB | Chosen facts + conclusion | STARK soundness |
| Fully Private | ~500 ms | ~80 KB | One bit (allow/deny) | STARK soundness |

`.docs-history-noclaude/mpcith-predicates.md:299-306`, for hiding the *predicate's* threshold:

| System | Proof size | Proving time | Threshold hidden? |
|--------|-----------|-------------|-------------------|
| PredicateAir (current) | ~8 KiB | ~5 ms | No (public input) |
| **Committed threshold** | ~10 KiB | ~7 ms | From 3rd parties only |
| Bulletproofs | ~0.7 KiB | ~30 ms | No |
| Garbled circuits | ~100 KiB | ~50 ms | Yes |
| FHE comparison | ~1 MiB | ~10 s | Yes |
| **Full MPCitH STARK** | ~25 KiB | ~15 ms | Yes |

(two columns of the original omitted). `.docs-history-noclaude/private-predicates.md` prices its classes the same way: compound predicates "+1 trace row per predicate slot ... For 4 sub-predicates: ~+80ms over baseline" (line 84); a private threshold "5-10x slower than standard predicate proof. Proof size 2-3x larger" (line 153); and by calendar (582-591: class A "TODAY ... Shipped", B "2-3 months", C and F "Research ... 6+ months").

These numbers are estimates written against the hand-written STARK engine, which `docs/deos/LEGACY-STARK-DELETION-SCOPE.md:3-4` (2026-07-06) records ember directing to be removed ("kill the legacy hand-rolled Rust STARK engine and its ~45 hand-authored AIRs"). I found no re-measurement of the same ladder against the current prover.

**(e) The private-program cliff.** `docs/deos/DREGGFI-PRIVACY-TIERS.md` prices three tiers of one product over one kernel: "FHE > STARK-GPU > public" (line 199), with the FHE tier "tractable at **N ≈ 32–512 orders per pair at minute cadence** on one server today" and breaking "at N in the thousands" (lines 89-92). `docs/deos/FHEGG-KERNEL.md:171-176` states where a private *program* stops being affordable: "**The cheap-regime boundary is 'matrices public,' not 'convex.'** ... A program with a *private* matrix (e.g. a private covariance) falls off the cheap public-matvec line regardless of convexity". So in this design private data under a public program is cheap, and a private operator is the expensive corner.

Two further cost levels exist that are not privacy grades but are easy to mistake for them. `metatheory/CONSTRUCTIVE-KNOWLEDGE.md:149-162` describes `WitnessMode::Symbolic`, where a turn's state transition is applied and its proof material deferred ("a local UI/terminal turn pays effectively zero hashing"). `metatheory/Dregg2/Exec/Gas.lean:60-65` is an action gas schedule (revoke 1, balance 2, delegate 3, burn 4, mint 5) with no privacy dimension.

minidregg's carve-up of this repository states the intended end form in one line: "disclosure (cleartext → committed → range-proved → garbled; 'what the proof does not need, it does not see')", one of "two **computed dials**" (`/Users/ember/dev/minidregg/ATLAS.md:76-79`). In breadstuffs the dial is not computed; each of (a) to (e) is written down separately.

## 2. The theorems

Statements are quoted as written. "Reads" is one sentence on what the statement says. "Note" says where it is weaker than its name or leans on a hypothesis.

### 2.1 Field and cell disclosure

`metatheory/Dregg2/Privacy.lean:101-104`

```lean
theorem field_projection_hides_private
    {Name V : Type u} (vis : FieldVisibility Name) (s s' : State Name V)
    (hpub : ∀ n, vis n = Visibility.pub → s n = s' n) :
    project s vis = project s' vis
```

Reads: two states that agree on the public fields have the same projection. Note: this is exact and unconditional, and it is a statement about a Lean function, not about a transcript. The file's header (lines 41-49) and `Disclose.lean:63-72` both say the computational claim (that a published commitment or proof leaks nothing) is "NEVER discharged" in Lean.

`metatheory/Dregg2/Circuit/Argus/Disclose.lean:204-207`

```lean
theorem disclose_hides_private (tier : Tier) (k k' : RecordKernelState) (c : CellId)
    (hpub : ∀ f, tier.mask f = Visibility.pub → fieldOf f (k.cell c) = fieldOf f (k'.cell c)) :
    DiscloseAt tier k c = DiscloseAt tier k' c
```

Reads: the same law, stated over the kernel state the verified executor produces. Companion statements in that file: `disclose_refines` (238-242, a field revealed at a lower tier has the same value at any higher tier), `private_is_glb` (262-264, any two cells of any two states have the same `sovereign` view), `disclose_transfer_reveals_balance` (297-300, after a committed transfer the `trusted` view of the source balance is the executor's post-balance), `disclose_app_reveals_gated_slot` (376-379) and `disclose_app_hides_other_slot` (390-393). Note: `private_is_glb` proves that the sovereign view is constant, which is less than a greatest-lower-bound statement; `disclose_transfer_private_hides` (308-310) does not use its hypothesis.

### 2.2 The dial

`metatheory/Metatheory/EpistemicDial.lean:199-201`

```lean
theorem accepts_invariant_under_dial (S : DiscloseAt I P W) (d₁ d₂ : Dial) :
    S.accepts d₁ ↔ S.accepts d₂
```

Reads: whether a statement verifies does not depend on how much is disclosed. Note: `DiscloseAt` has a field `accepts_eq : ∀ d, accepts d ↔ Discharged pred wit` (line 173), and the theorem is that field used twice. It is a property required of any schedule, not one derived about a system.

`metatheory/Metatheory/EpistemicDial.lean:516-521`

```lean
theorem dial_is_party_count_agnostic [Fintype ι] (PS : PartySchedule ι I P W) :
    (∀ i : ι, PS.learnedBy i = PS.S.leaked (PS.pos i)) ∧
    (∀ i j : ι, PS.pos i ≤ PS.pos j → PS.learnedBy i ≤ PS.learnedBy j) ∧
    (∀ i j : ι, PS.S.accepts (PS.pos i) ↔ PS.S.accepts (PS.pos j))
```

Reads: each party learns what its own notch leaks, a lower notch learns no more, and all parties agree on acceptance. Note: the first conjunct is the definition of `learnedBy`, the second is the `mono` field, the third is the theorem above. `leaked` is an abstract monotone map into an abstract preorder; nothing connects it to `project` or to any transcript.

`metatheory/Metatheory/ConstructiveKnowledge.lean:212-215`

```lean
theorem verifier_learns_only_acceptance
    {E : Type u} [PartialOrder E] (D : Disclosure E) :
    D.acceptancePos < D.contentPos
```

Reads: in a `Disclosure` structure, the acceptance position is strictly below the content position. Note: much weaker than its name. `Disclosure` has fields `accept_le_content` and `accept_ne_content` (lines 196-198); the theorem is `a ≤ b` and `a ≠ b` give `a < b`. `zk_is_dial_bottom` (`EpistemicDial.lean:573-576`) is this applied to the dial. The file says so itself in its closing `OPEN` note (lines 590-605): that the order "REFLECTS AN ACTUAL INDISTINGUISHABILITY" is "a circuit/cryptographic obligation, NEVER merged into this Lean order-law".

### 2.3 Private predicates

`metatheory/Dregg2/Authority/PrivatePredicate.lean:136-142`

```lean
theorem private_conservation_checks_homomorphically [CryptoPrimitives Digest]
    (p : PrivAffineEq) :
    p.homCheck (Digest := Digest)
      ↔ CryptoPrimitives.commit ((p.ins.map Committed.value).sum)
            ((p.ins.map Committed.blinding).sum)
        = (CryptoPrimitives.commit ((p.outs.map Committed.value).sum)
            ((p.outs.map Committed.blinding).sum) : Digest)
```

Reads: the sum of the input commitments equals the sum of the output commitments exactly when the commitment of the summed inputs equals the commitment of the summed outputs. Note: this is the homomorphism and nothing more; it does not mention the hidden values being equal. The docstring's "holds **iff** the hidden values conserve" is the next theorem.

`metatheory/Dregg2/Authority/PrivatePredicate.lean:152-158`

```lean
theorem private_conservation_iff_value_sum [CryptoPrimitives Digest]
    (p : PrivAffineEq)
    (hblind : (p.ins.map Committed.blinding).sum = (p.outs.map Committed.blinding).sum)
    (injOnValue : ∀ a b r : Int,
      (CryptoPrimitives.commit a r : Digest) = CryptoPrimitives.commit b r → a = b) :
    p.homCheck (Digest := Digest)
      ↔ (p.ins.map Committed.value).sum = (p.outs.map Committed.value).sum
```

Reads: given equal blinding totals and a commitment that is injective in its value at fixed blinding, the commitment check holds exactly when the hidden value sums are equal. Notes, two of them.

1. `injOnValue` quantifies over all integers `a b`. For a Pedersen commitment into a finite group of order `q`, `commit a r = commit (a + q) r`, so the hypothesis is false outright, not merely hard to break. It holds in the file's reference model, where `commit v r := v + r` over `ℤ` (line 410). As written the theorem therefore applies to the toy and not to a real curve; the real statement needs values bounded below `q`, which is what the range fragment is for, and the two are not connected.
2. `hblind` is something the verifier cannot check; it is the prover's promise. In the reference model an inflating prover defeats `homCheck` by lowering a blinding (input `5 + 3`, output `9 + (−1)`). `Reference.inflation_caught_privately` (lines 451-454) catches the inflation only because the example fixes both blindings at 3 (lines 430-432). Binding in both arguments is the cryptographic assumption that closes this, and it is outside the file ("the §8 crypto residue, never a Lean law", line 148).

`metatheory/Dregg2/Authority/PrivatePredicate.lean:212-217`

```lean
theorem witnessed_range_is_sound {Digest Proof : Type}
    (w : WitnessedRange Digest Proof) (proof : Proof)
    (haccept : w.check proof = true) :
    @Discharged (RangeClaim Digest) Proof
      (verifiableOfRegistry w.reg (.custom w.vk)) w.claim proof
```

Reads: if the registered range verifier returns true then the claim counts as discharged. Note: `Discharged` at this instance unfolds to `registryVerify … = true`, so this is `haccept` restated (it is `registry_sound`, `Predicate.lean:99-104`, whose proof is the hypothesis). It says nothing about the committed value lying in `[lo, hi]`; the file says the range circuit is not implemented here: "we model the interface, we do NOT implement the range AIR" (line 20).

`metatheory/Dregg2/Authority/PrivatePredicate.lean:336, 340, 346-348`

```lean
theorem affine_reveals_nothing : affineDisclosure = (⊥ : Dial) := rfl
theorem range_reveals_only_truth_bit : rangeDisclosure = (⊥ : Dial) := rfl
theorem fully_committed_privpred_is_at_floor {Digest Proof : Type}
    (p : PrivPred Digest Proof) (htriv : p.clear = .top) :
    p.disclosure = (⊥ : Dial)
```

Reads: the labels assigned to the two committed fragments are the bottom of the dial, and a predicate whose cleartext part is `top` has the bottom label. Note: weaker than the names. `affineDisclosure` and `rangeDisclosure` are defined to be `Dial.acceptanceOnly`; these theorems read the definition back. They are an accounting convention (which fragment is charged which grade), not a proof that a commitment or a range proof reveals nothing. `privPred_floor_reveals_only_truth` (398-406) uses a schedule whose `leaked` is `fun _ => ()` (line 387), so it carries no information about leakage either.

### 2.4 Selective disclosure of credentials

`metatheory/Dregg2/Authority/SelectiveDisclosure.lean:191-197`

```lean
theorem presentation_hides_undisclosed {n : Nat}
    {cred cred' : Credential n}
    (p : Presentation cred) (p' : Presentation cred')
    (hmask : p.disclose = p'.disclose)
    (hpred : predicateView p = predicateView p')
    (hdisc : ∀ i, p.disclose i = true → cred.attr i = cred'.attr i) :
    observerView p = observerView p'
```

Reads: two presentations with the same mask, the same list of proven `(slot, predicate)` pairs and the same disclosed values look identical to the observer. Note: genuine as a statement about `observerView` (lines 172-174), which is defined to contain the disclosed values and the predicate list and nothing else. What the verifier learns from the predicates themselves (that the hidden age is at least 18) is in the view by design.

`metatheory/Dregg2/Authority/SelectiveDisclosure.lean:239-243`

```lean
theorem proven_predicate_holds {n : Nat} {cred : Credential n}
    (p : Presentation cred) (pp : ProvenPredicate cred)
    (_hmem : pp ∈ p.predicateProofs) :
    evalPred pp.pred (cred.attr pp.slot) = true :=
  pp.holds
```

Reads: a proven predicate is true of the credential. Note: `ProvenPredicate` has the Lean proof as a field, so this returns the field. It models an ideal proof system in which only true things have proofs; the membership hypothesis is unused. The file marks circuit soundness as the external obligation (lines 96-98).

`metatheory/Dregg2/Authority/SelectiveDisclosure.lean:270-275`

```lean
theorem multishow_unlinkable {n : Nat} {cred : Credential n}
    (p₁ p₂ : Presentation cred)
    (hmask : p₁.disclose = p₂.disclose)
    (hpred : predicateView p₁ = predicateView p₂)
    (_hfresh : p₁.blinding ≠ p₂.blinding) :
    observerView p₁ = observerView p₂
```

Reads: two shows of one credential with the same policy have the same observer view. Note: weaker than its name. The view does not contain `blinding` by definition, so the freshness hypothesis is unused and the result holds equally for two shows with the *same* blinding. What it establishes is that the modelled view omits the per-show randomness. Whether two real transcripts (two different public fact commitments, two proofs) can be correlated is the cryptographic question the header leaves outside (lines 22-25).

### 2.5 The graph tier

`metatheory/Dregg2/Privacy.lean:431-435`

```lean
theorem unlinkable [GraphPrivacyKernel]
    (R : Recipient) (a a' : StealthAddr)
    (h : GraphPrivacyKernel.derivedFrom a R) (h' : GraphPrivacyKernel.derivedFrom a' R) :
    GraphPrivacyKernel.addrView a = GraphPrivacyKernel.addrView a' :=
  GraphPrivacyKernel.unlinkable_law R a a' h h'
```

Reads: two addresses of the same recipient have the same observer view. Note: this is a class field returned as a theorem, and the property is not unlinkability. A view that simply *is* the recipient satisfies it, and that is exactly the file's reference instance: `recipientOf a := ⟨a.oneTimeKey % 2⟩`, `addrView a := a.oneTimeKey % 2` (lines 552-556), with the non-vacuity example at line 643 showing that addresses of different recipients have different views. Under that instance an observer links every payment to its recipient. Unlinkability needs the view to be independent of the recipient; the law states the converse direction. `stealth_anonymity_set_large` (441-446) has the same shape: its anonymity set is a set of addresses of the *same* recipient.

`metatheory/Dregg2/Privacy.lean:452-456`

```lean
theorem zkauthchain_sound [GraphPrivacyKernel]
    {P W : Type u} [Verifiable P W] (chain : ZkAuthChain P W)
    (_h : Discharged chain.pred chain.wit) :
    ∃ path : AuthPath, GraphPrivacyKernel.LegalDerivation path :=
  GraphPrivacyKernel.zkauthchain_law
```

Reads: some legal derivation path exists. Note: much weaker than its name. The conclusion does not mention `chain`, the hypothesis is unused, and the class field it returns (line 385) asserts existence of a legal path unconditionally. The reference instance sets `LegalDerivation _ := True` (line 559).

`metatheory/Dregg2/Privacy.lean:512-515` (`nullifier_hides_identity`) returns the class field `nullifier_hides_law : ∀ n n', nullifierView n = nullifierView n'` (line 389). Note: this forces `nullifierView` to be constant (the reference uses `fun _ => 0`, line 562), so the "view" is by construction not the published tag, which is what an observer actually sees and what `nullifier_prevents_double_spend` (494-498) relies on being distinct per note. The no-double-spend half is real and is lifted to the executor in `metatheory/Dregg2/Exec/PrivacyTheorems.lean` (`chainNoteSpend_then_reject`, line 110; `nullifier_persists`, line 146; `seq_no_respend`, line 184).

### 2.6 Witnessed predicates and quantifiers

`metatheory/Dregg2/Authority/Predicate.lean:139-144`

```lean
theorem adversarial_find_cannot_forge {Stmt Wit : Type}
    (reg : Registry Stmt Wit) (k : WitnessedKind) (v : Verifier Stmt Wit)
    (hreg : reg k = some v) (stmt : Stmt) (wit : Wit)
    (hreject : v stmt wit = false) :
    ∀ (find : Stmt → Option Wit), find stmt = some wit → registryVerify reg k stmt wit = false
```

Reads: if the registered verifier rejects a witness, dispatch rejects it whoever proposed it. Note: this is that dispatch calls the verifier. The file is explicit that "the actual crypto soundness of the crypto kinds ... is NEVER a Lean law" (lines 14-17). `custom_distinct_vk` (175-180) is the content-addressing fact: a verifier installed at `custom vk₁` is not consulted for `custom vk₂`.

`metatheory/Dregg2/Authority/QuantifiedPredicate.lean:148-149`

```lean
theorem compile_sound (p : QuantPred ι) (r : RelPred) (hc : compile p = some r) (rec : Value) :
    p.evalClear rec = r.eval rec
```

Reads: a bounded ∀ or ∃ over cleartext evaluates the same as its N-fold ∧ or ∨. Note: genuine. Membership in a committed set does not compile (`memberOf_no_cleartext_compile`, line 247) and its cleartext evaluation is `false` (line 253); it is discharged only through the registry.

### 2.7 The emitted predicate circuits

`metatheory/Dregg2/Circuit/Emit/PredicatesGtRefine.lean:27-30, 80-86`

```lean
structure ArithGtSem (env : VmRowEnv) : Prop where
  gt        : env.pub PI_THRESHOLD < env.loc INPUT
  domain    : env.loc INPUT - env.pub PI_THRESHOLD - 1 < (2 : ℤ) ^ DIFF_BITS
  factBinds : env.loc FACT_COMMITMENT = env.pub PI_FACT_COMMITMENT

theorem predicateGt_sat_imp_sem {hash : List ℤ → ℤ} {minit : ℤ → ℤ} {mfin : ℤ → ℤ × Nat}
    {maddrs : List ℤ} {t : VmTrace}
    (hrange : t.tf .range = rangeRows DIFF_BITS)
    (hlen : 2 ≤ t.rows.length)
    (hcanon : GtCanon t)
    (hsat : Satisfied2 hash predicateGtDesc minit mfin maddrs t) :
    ArithGtSem (envAt t 0)
```

Reads: a trace satisfying the emitted descriptor has a private input strictly above the public threshold, with the public fact commitment equal to the committed column. Note: this is a real refinement of an emitted artifact. It depends on `GtCanon` (lines 70-76), which asserts that the private cells `INPUT`, `SLOT_A`, `THRESHOLD` lie in the low half of the field; that is a hypothesis about witness cells, shown satisfiable by `gtWitness_canon` (line 220) and not derived from the descriptor's own constraints (only `DIFF` is range-checked, by the C6 lookup).

`metatheory/Dregg2/Circuit/Emit/PredicatesGtRefine.lean:239-248`

```lean
theorem predicateGt_fact_opens_to_input ...
    (hChip : ChipTableSound hash (t.tf .poseidon2))
    (hlen : 2 ≤ t.rows.length)
    (hcanon : GtCanon t)
    (hsat : Satisfied2 hash predicateGtDesc minit mfin maddrs t) :
    (envAt t 0).pub PI_FACT_COMMITMENT
      = hash [hash [(envAt t 0).loc PREDICATE_SYM, (envAt t 0).loc INPUT,
                    (envAt t 0).loc TERM1, (envAt t 0).loc TERM2, 0, FACT_MARK, 1],
              (envAt t 0).loc STATE_ROOT, (envAt t 0).loc BLINDING, 0]
```

Reads: the public commitment is the blinded hash of a fact whose value slot is the very column the comparison is about, so the prover cannot prove `>` about one value while presenting the commitment of another. `predicateGt_value_forge_rejected` (273-290) turns that into a rejection, under a hypothesis `hinj` that the hash is injective in the value slot over all integers. Note: for a hash into a 31-bit field no such injectivity holds; the instance used elsewhere in the file is `hash0 := fun _ => 0` (line 136), which does not satisfy it, and I found no instance in the file that does. The repository records the same problem for a sibling floor: `Poseidon2SpongeCR` is "PROVED FALSE at deployed BabyBear parameters" (`metatheory/Dregg2/Circuit/CustomCarrierAttack.lean:35-37`).

The same pattern (an `…Emit.lean` descriptor and an `…Refine.lean` bridge) exists for `≥` (`PredicatesArithmetic{Emit,Refine}.lean`), `≤`, `<`, `≠`, in-range, and the relational and compound predicates.

`metatheory/Dregg2/Circuit/Emit/PredicatesCompoundWeakCountermodel.lean:42-43, 134`

```lean
def GenuineAndSound (env : VmRowEnv) : Prop :=
  env.loc OP_AND = 1 → env.loc COMPOSED = 1 → ∀ j, j < 8 → env.loc j = 1

theorem satisfied_compound_but_not_genuine_and : ...
```

Reads: there is an accepted trace of the deployed compound-predicate descriptor in which all eight sub-results are false and the published AND result is true. Note: this is the repository proving its own compound predicate unsound: "no emitted gate recomputes `AND_INT` from `sub_result[0..7]`" (header, lines 6-8).

`metatheory/Dregg2/Circuit/Emit/QuantifiedAbsenceRefine.lean:198-207` (`quantifiedAbsence_refines`) concludes `QuotientAbsenceRel` (line 121), the identity `w · (α − elem) + v = Acc_all` over the extension field. Note: weaker than the family name. Both files say the descriptor "does NOT verify that `Acc_all` is a genuine product `∏(α − hᵢ)` or that `v` is the honest cofactor" and warn "no reader \[should\] mistake the descriptor for a full non-membership proof" (`QuantifiedAbsenceEmit.lean:34-41`).

### 2.8 Per-viewer views and membranes

`metatheory/Dregg2/Deos/FogOfWar.lean:140, 149-150`

```lean
def agreeOn (v : List Auth) (s₁ s₂ : Scene γ) : Prop := visibleTo v s₁ = visibleTo v s₂

theorem noninterference (v : List Auth) (s₁ s₂ : Scene γ) (hagree : agreeOn v s₁ s₂) :
    visibleTo v s₁ = visibleTo v s₂ := hagree
```

Reads: if two scenes have equal views for a viewer then they have equal views for that viewer. Note: the headline theorem is its own hypothesis, and the docstring says so (lines 145-148). `view_deterministic` (98-99) is `x = x`. The content is in the corollaries:

```lean
theorem hidden_change_invisible (v : List Auth) (pre post : Scene γ) (c c' : SceneCell γ)
    (hc : canSee v c = false) (hc' : canSee v c' = false) :
    visibleTo v (pre ++ c :: post) = visibleTo v (pre ++ c' :: post)     -- 173-175

theorem hiddenCell_absent (v : List Auth) (s : Scene γ) (c : SceneCell γ)
    (hhide : canSee v c = false) : c ∉ visibleTo v s                       -- 122-123

theorem vision_monotone {v₁ v₂ : List Auth} (h12 : v₁ ⊆ v₂) (s : Scene γ) :
    visibleTo v₁ s ⊆ visibleTo v₂ s                                        -- 203-204
```

Reads: replacing a cell the viewer cannot see with another it cannot see leaves the view unchanged; a cell the viewer cannot see is absent from the view rather than redacted; more rights give a superset view. These are genuine and are facts about `List.filter`.

`metatheory/Dregg2/Deos/Membrane.lean:122-123`

```lean
theorem reshareN_attenuates (keeps : List (List Auth)) (cap : Cap) :
    capAuthConferred (reshareN keeps cap) ⊆ capAuthConferred cap
```

Reads: however many times a surface is re-shared, the last holder's authority is a subset of the first holder's. Note: genuine, and about authority (what you may do), not about information (what you have seen).

### 2.9 To whom

`metatheory/Dregg2/Authority/DesignatedVerifier.lean:191-197` (`designated_is_deniable`) reads: for any statement there is a transcript the designated verifier accepts and could have produced itself. Note: this is the class field `simulate_verifies` (line 78), which the file labels a "§8 OBLIGATION, a class field, NEVER a Lean theorem". `metatheory/Dregg2/AttestCube.lean:211-219` (`deniable_bft_quorum_empty`) reads: a turn cannot be at once deniable to all but one verifier, finalized by a BFT quorum, and verifiable by that quorum. Note: conditional on `BftQuorumVerifiable`, a definition the file calls "the honest bridge" (line 188); `disclosure_transfer_orthogonal` (123-124) is `rfl` on a structure projection.

### 2.10 What leaks anyway

`metatheory/Dregg2/Privacy/Metadata.lean:129-131, 267-270`

```lean
theorem obs_drops_payload (t t' : Transcript)
    (hslot : t.slot = t'.slot) (hpart : t.partners = t'.partners) (hvol : t.volume = t'.volume) :
    obsView t = obsView t'

theorem unique_metadata_deanonymizes (corpus : Finset Transcript) (t : Transcript)
    (ht : t ∈ corpus)
    (huniq : ∀ t' ∈ corpus, obsView t' = obsView t → t' = t) :
    payloadAnonymitySet corpus (obsView t) = {t.payload}
```

Reads: an observer of the network sees the slot, the set of cells that took the turn together and the volume, and not the payload; and a turn whose metadata is unique in the corpus has an anonymity set of one. Note: this file is the one place the model states the negative result, and it does so plainly: the shielded layer hides amounts while "an observer of the DAG / network still sees the **coordination structure** ... the **timing** ... and the **traffic volume**" (lines 4-9).

### 2.11 The repository's own refutations

Two files prove that deployed circuits enforce less than the model assumes, and both bear on private programs and private state.

`metatheory/Dregg2/Circuit/CustomCarrierAttack.lean:148` (`deployed_admits_unbacked`) and `:175` (`starkSoundCustom_unsound_over_deployed`): the deployed constraint for binding a custom sub-proof has denotation `True` ("`VmConstraint2.holdsAt … (.proofBind _) = True` (`:570`, vacuous)", header lines 16-19), so a trace with a forged custom-proof commitment satisfies the deployed descriptor.

`metatheory/Dregg2/Circuit/SovereignBackingAttack.lean:214` (`deployed_admits_unbacked_sovereign`): for a sovereign cell the pre-state anchor, the owner signature and the replay sequence are "checked ENTIRELY OFF-AIR, by a re-executing validator", the columns that could carry them are "DEAD-ZERO", and "for a pure light client the sovereign transition is admitted with NO witnessed authority" (header lines 13-33). The file's summary: "REAL as re-executed, VACUOUS as deployed-light-client".

## 3. What is compiled to circuits and what runs

The Rust findings in this section come from reading code at `origin/main`; nothing was executed. Items marked (survey) were read by a sub-agent and not re-read by me; the rest I checked directly.

### 3.1 The path from a predicate to a proof

For "my hidden value is greater than your public threshold":

1. **Author the constraints in Lean.** `metatheory/Dregg2/Circuit/Emit/PredicatesGtEmit.lean:122-130` defines `predicateGtAir : EffectAir` as seven legs: two public-input pins, two gates, one range lookup, two Poseidon2 lookups. The descriptor is the compiler's lowering of that (`EffectLower.lowerAir`), and its JSON wire string is pinned by a `#guard` in the file (`PredicatesArithmeticEmit.lean:36-48` describes the scheme: "the hand-written `VmConstraint2` list literal is DELETED, not kept beside").
2. **Prove in Lean what satisfying it means.** `PredicatesGtRefine.lean` (§2.7).
3. **Ship the artifact.** `circuit/descriptors/by-name/predicate-arith-gt.json` (siblings: `predicate-arith.json` for `≥`, `-le`, `-lt`, `-neq`, `-inrange`, `relational-predicate.json`, `compound-predicate.json`, `quantified-absence.json`, `committed-threshold.json`, `blinded-membership.json`, `bound-presentation.json`, `attested-fact-membership.json`).
4. **Load it in Rust by name.** `circuit/src/descriptor_by_name.rs:1-34`: "each predicate kind's proof is re-expressed as an `EffectVmDescriptor2` ... [`descriptor_by_name`] returns [`Option::None`] on a miss — never a stand-in descriptor, never a silent accept".
5. **Build the witness.** `circuit/src/predicate_arith_witness.rs:244-290` (and `predicate_comparison_witness.rs`): one row holding the value, threshold, difference, fact columns and blinding, then `let trace = vec![row; height];`.
6. **Prove and verify.** `prove_vm_descriptor2` and `verify_vm_descriptor2` (`circuit/src/descriptor_ir2.rs:7508, 7702`) under `ir2_config()` (line 7236), a Plonky3 `StarkConfig` whose commitment scheme is `TwoAdicFriPcs` (`circuit/src/plonky3_prover.rs:82-97`).
7. **Call sites.** `bridge/src/present.rs:2682` (`prove_predicate_for_fact`), `:2854-2875` and `:2974-2994` (verification), reached from the credential and SDK paths.
8. **Gate tests.** `circuit-prove/tests/predicates_arithmetic_emit_gate.rs`, `predicates_comparison_emit_gate.rs`, `predicates_relational_compound_emit_gate.rs`, `quantified_absence_emit_gate.rs`: each decodes the pinned JSON, proves an honest witness through the real prover, and mutates the witness to check rejection (described in `PredicatesArithmeticEmit.lean:36-43`; not run here).

Rust authors no constraints on this path. It interprets the Lean-emitted descriptor.

### 3.2 The proofs on that path are not zero-knowledge

Two facts, both read directly:

- The predicate prover uses the non-hiding configuration. A hiding one exists: `circuit/src/stark_zk.rs:1-16` describes adopting Plonky3's `HidingFriPcs` so that "query openings reveal nothing about the witness beyond the public inputs", with entry points "beside the AIRs they instantiate". `prove_vm_descriptor2` does not use it; the survey found the hiding configuration used for note spends, shielded transfers and the "dark" circuits only.
- The predicate trace is one row repeated (step 5), so every column is a constant polynomial.

What follows is my inference, not something I ran: a STARK proof under a non-hiding scheme carries the evaluations of every trace column at an out-of-domain point, and the evaluation of a constant column anywhere is the constant. If so, the `INPUT` column's opened value *is* the hidden value, and anyone holding a predicate proof can read it. The narrowest check that could refute this is to decode one `Ir2BatchProof` from `prove_predicate_for_fact` and compare the opened value at column 0 with the private input. Until that is checked, the safe reading is that predicate proofs at this commit establish that the statement is true and should not be assumed to hide the value.

### 3.3 What exists in Rust

| piece | state at `origin/main` | where |
|---|---|---|
| witnessed-predicate registry | real: `enum WitnessedPredicateKind { Dfa, Temporal, MerkleMembership, NonMembership, BlindedSet, BridgePredicate, PedersenEquality, Custom { vk_hash: [u8; 32] } }`, a verifier trait, fail-closed default | `cell/src/predicate.rs:207-302, 504-521, 793` (survey) |
| which kinds verify on a node | Merkle membership, non-membership (adjacency STARK), Pedersen range (Bulletproof), DFA: real. Blinded set: fails closed at issuer-root binding. Temporal, bridge predicate: not wired ("the `..._full` variant below has no production caller"). TEE and oracle custom kinds: "reject every proof until the host injects the real ... crypto" | `turn/src/executor/membership_verifier.rs:990-1037` |
| per-field visibility | a three-valued marker; hiding is by accessor (below) | `cell/src/state.rs:113-121, 835-857, 888-905` |
| encrypted read path | real: `ViewKey`, `FieldSet`, `ReadCap::attenuate`, `ReadCap::open`, ECIES per slot | `cell-crypto/src/read_cap.rs:71-460` |
| per-fact disclosure choice | real type: `enum FactDisclosure { Reveal, Predicate {..}, CommittedThreshold {..}, ArithmeticPredicate {..}, Hidden }`, `struct DisclosureSpec { facts: Vec<(usize, FactDisclosure)> }` | `sdk/src/cipherclerk.rs:139-185` |
| single-attribute predicate proofs (`≥ ≤ > < ≠`, range as a pair) | real, sound, non-hiding | `bridge/src/present.rs:2682-2742` |
| full credential presentation, `present` / `present_anonymous`, SDK Selective and Fully Private modes | shut off: `fn wide_issuer_path(..) -> Option<WideIssuerPath> { None }`, "RETURNS `None` UNCONDITIONALLY — the issuer ring-membership leg is FAIL-CLOSED, blocked on the federation-root flag day ... every caller short-circuits" | `bridge/src/present.rs:198-228`; consequences for `credentials/src/presentation.rs:176, 235` by the survey |
| committed threshold, programmable predicate programs | stubs returning `None` / `Unsupported` | `bridge/src/present.rs:3094-3106, 3201, 3223` |
| relational, compound, in-range, quantified-absence descriptors | proved and verified in tests only; no production consumer | `circuit-prove/tests/*_emit_gate.rs` (survey) |
| Pedersen commitments, Bulletproof range proofs, conservation | real, classical curve25519 | `cell-crypto/src/value_commitment.rs` (survey) |
| note spend with nullifier | real, hiding proof; the spent value is public: "The value is already a circuit public input (`PI[38]`)" | `cell/src/nullifier_set.rs:1-7` |
| shielded transfer | executor arm fails closed without a verifier; the circuit verifier is constructed only in a test | `turn/src/executor/apply.rs:1843-1859`; `turn-prover/tests/shielded_executor.rs:96` |
| stealth addresses | real (X25519 + Ed25519 one-time keys) | `cell-crypto/src/stealth.rs` (survey) |
| garbled circuits, oblivious transfer | real primitives; "single predicate (>=), 2-party, output decoded BY THE GARBLER, semi-honest, and the integrity STARK is RETIRED" | `docs/MPC-STACK-SCOPE-2026-07-25.md:20-23` |
| membrane | real authority forwarder, `exposed ⊑ a_mask & b_mask`; not cryptographic | `cell/src/membrane.rs` (survey) |
| per-viewer projection | real: `Board::project_for`, `Membrane`, `project_membrane`, `MembraneNegotiation`, `SpectatorGrant` | `starbridge-web-surface/` (`docs/deos/DEOS-APPS.md:114-116, 157-159`) |
| transferability (designated verifier) | absent: "shipped dregg sits entirely at the transferable pole" | `docs/THE-FEDERATION-KNOWS.md:502-503` |
| private legs of joint turns | absent: "**design + model**, not yet production wiring" | `metatheory/docs/PRIVATE-OFFLINE-CELLS.md:12-13` |

**The field marker hides by accessor.** `cell/src/state.rs:113-121`:

```rust
pub enum FieldVisibility {
    /// Value stored in plaintext — anyone can read it.
    Public,
    /// Only a hash commitment is stored publicly. The actual value is private.
    Committed,
    /// Committed, but the holder can produce membership/predicate proofs
    /// over the value without revealing it.
    SelectivelyDisclosable,
}
```

`set_field_visibility` (lines 835-857) writes `commitments[index]` and leaves `fields[index]` in place; `get_field_public` (888-905) returns the commitment instead of the value. `EncryptedState::seal_field` (`cell-crypto/src/read_cap.rs:433-460`) adds a ciphertext beside the cell and likewise does not clear the plaintext. Outside tests the only non-test callers of `set_field_visibility` are that function and a UI lens (`starbridge-v2/src/read_cap_lens.rs:282-284`); no turn effect sets a field private. And "the cell-layer `SelectivelyDisclosable` tag currently routes like `Committed`" (`docs/THE-FEDERATION-KNOWS.md:504-505`). So a party reading through the accessor sees a commitment, and the machine holding the cell holds the value.

**The demos** (survey, not run): `demo-agent/examples/private_auction.rs` and `private_hiring.rs` call the real single-attribute predicate prover; `private_orderbook.rs` uses plain commitments and no proofs; `base_private_transfer.rs` proves a note spend with the amount public and simulates the bridge; `progressive_disclosure.rs` runs its Selective and Fully Private modes through the shut-off presentation path.

## 4. What a party can and cannot learn, and whether anything records it

### 4.1 What another party can learn, by grade

Taking the model at its word (§2 says how far each word is backed):

| what you are shown | you learn | you do not learn | source |
|---|---|---|---|
| a cell at `trusted` | every field | nothing withheld | `Disclose.lean:144-147` |
| a cell at `selective sel` | the `sel` fields; every other field reads `none` | the withheld values | `Disclose.lean:204-207` |
| a cell at `sovereign`, or a sovereign cell | that the cell exists; for a sovereign cell its 32-byte state commitment and each change of it | any field | `Disclose.lean:255-257`; `Spec/sovereigncommitment.lean:1-37` |
| a committed amount | the commitment; that sums of commitments balance | the amount | `PrivatePredicate.lean:91-100` |
| a range or predicate proof | the predicate and its public threshold, the truth bit, a blinded commitment to the fact | the value | `PredicatesGtEmit.lean:57-74`; `SelectiveDisclosure.lean:163-165` |
| a credential presentation | the disclosed attributes, the list of predicates proven, whether it was anonymous | undisclosed attributes; (modelled) which earlier show it matches | `SelectiveDisclosure.lean:156-174` |
| a per-viewer surface | the cells your rights open | whether a cell you cannot see exists at all | `FogOfWar.lean:93, 122-123` |
| a private leg of a joint turn | two commitments, the shared turn id, an acceptance bit | the leg's pre and post state | `Distributed/PrivateLeg.lean:74-83, 198-215` |
| a published nullifier | that some note was spent, never twice | (claimed) who spent it | `Privacy.lean:494-515` |
| the network, whatever the grade | the slot, the set of cells that took the turn together, the volume | the payload | `Privacy/Metadata.lean:83-110` |

Four limits the repository states about itself:

- The grade governs observers, not counterparties. "today disclosure is *to the public*, not *between co-parties* ... dregg's privacy hides from *observers*; MPC hides from *co-computing-parties*. That is a dimension of the disclosure dial dregg has never had." (`.docs-history-noclaude/rebuild/dregg2-design/DREGG4-CROSS-POLLINATION.md:518-522`)
- The cell-level dial is a read projection over state the machine already holds: "`Disclose.Tier` is currently a *read projection over already-public state* — it hides fields when you OBSERVE a cell." (`metatheory/docs/PRIVATE-OFFLINE-CELLS.md:65-66`). The executor reads cleartext; `audits/AUDIT-privacy.md:668` has the row "Cell-state hidden from hosted executor | No".
- Metadata is not hidden: "We should NOT claim metadata privacy from M0–M2" (`docs/deos/PRIVACY-CONFIDENTIALITY.md:333-334`), and `unique_metadata_deanonymizes` (§2.10) proves the consequence.
- Asking is itself a signal: "A predicate proof 'value > 1000' reveals *that you asked* and the predicate shape; rich disclosure histories can themselves leak." (`docs/deos/PRIVACY-CONFIDENTIALITY.md:340-343`)

### 4.2 Are views recorded?

In the Lean model, no. Every view is a pure function applied at the moment of asking and nothing is written when it is applied:

- `project s vis` (`Privacy.lean:91`), `DiscloseAt tier k c` (`Disclose.lean:152`), `observerView p` (`SelectiveDisclosure.lean:172`), `visibleTo v s` (`FogOfWar.lean:93`), `obsView t` (`Privacy/Metadata.lean:110`), `PartySchedule.learnedBy` (`EpistemicDial.lean:501`).
- None of them takes or returns kernel state. `RecordKernelState` has no field for who was shown what, and a search of `metatheory/` for a disclosure log, a shown-to record or a who-saw-what structure finds none.
- The one append-only record the kernel does keep is the receipt chain of *turns* (`{ actor, src, dst, amt } :: s.log`, e.g. `metatheory/Dregg2/Circuit/Argus/Effects/CellSeal.lean:16-20`). A disclosure is not a turn and adds no row.
- `PartySchedule.pos : ι → Dial` (§1.2) says where each party sits; it is a parameter of a theorem, not stored state.

The design records choose this on purpose: "*a read is the exercise of an attenuable viewing-authority over committed state, leaving no trace and revealing nothing beyond what the authority discloses.*" (`docs/deos/PRIVACY-CONFIDENTIALITY.md:24-26`). And there is no law that disclosure is one-way: "Grep finds **no monotone-disclosure / no-unpublish / irreversibility theorem** on the disclosure face anywhere." (`.docs-history-noclaude/rebuild/dregg2-design/FOUNDATIONS-modal-dials.md:220-223`)

Two things come near a record. The two words "disclosure receipt" appear in Lean only as prose about minting: an amplifying act "carries an indelible disclosure receipt" is named as an obligation "explicitly NOT faked here" (`metatheory/Metatheory/Open/AuthorityClosure.lean:283-296`). And a *grant* of viewing rights is an object that exists and can be inspected (§3), so who *may* see is recorded even though who *did* see is not.

In Rust the answer is the same. The survey searched for a presentation log, disclosure log, shown-to record, view log or observer store and found none. What exists near it:

- A grant is an object: `ReadCap { target, slots, view_key, breadstuff }` (`cell-crypto/src/read_cap.rs:305`). It records who *may* read which slots. The design sketch gave it `caveats: Vec<Caveat> // attenuation: expiry, predicate, viewer-bind` (`docs/deos/PRIVACY-CONFIDENTIALITY.md:124-130`); the shipped struct has no caveats field, so no expiry.
- Exercising it leaves nothing: "This hides slot *contents*, never *that a read happened*" is listed as a limit on metadata, and no code writes a read event (`cell-crypto/src/read_cap.rs:47-48`).
- Revocation looks forward only: "only key-rotation stops a revoked holder reading *new* content, and nothing un-reveals a past read" (`cell-crypto/src/read_cap.rs:43-46`).
- Proofs carry freshness, not history: a verifier-side maximum age (default five minutes) and a verifier nonce (`bridge/src/present.rs:1922, 2240-2247`, survey); credentials carry `not_after` and an issuer revocation set (`credentials/src/presentation.rs:338`, `credentials/src/revocation.rs`, survey). These bound when a credential can be shown, and record nothing about to whom it was.

## 5. Against gevulot

Gevulot as given: every perception, memory and exchange between two parties is negotiated by a cryptographic privacy contract; you choose what to share, with whom, for how long.

### 5.1 Part by part

"Runs" means there is Rust at `origin/main` that does it (subject to §3). "Modelled" means Lean definitions and theorems with no running counterpart. "Designed" means a design record only.

| gevulot part | status | what there is |
|---|---|---|
| **what to share**: per-field | runs, weakly | `FieldVisibility` marker with accessor hiding; per-slot encrypted `ReadCap` (§3.3). Model: `Visibility`, `Tier`, `project` (§1.1) |
| **what to share**: per-fact, with a grade per fact | runs as a type; proving path shut off at this commit | `FactDisclosure { Reveal, Predicate, CommittedThreshold, ArithmeticPredicate, Hidden }` (`sdk/src/cipherclerk.rs:146-176`) |
| **share a fact about a value, not the value** | runs for one attribute and one comparison; hiding unverified (§3.2) | Lean-emitted predicate circuits (§3.1); model `PrivPred`, `Presentation` |
| **amounts hidden, conservation enforced** | runs (Pedersen, Bulletproofs); note spends publish the amount | `cell-crypto/src/value_commitment.rs`; `cell/src/nullifier_set.rs:1-7` |
| **perception**: each viewer sees a different world | runs for surfaces; modelled | `Deos/FogOfWar.lean`; `starbridge-web-surface` projection |
| **with whom**: a grant to a named holder, narrowable when passed on | runs | `ReadCap::attenuate`; `Deos/Membrane.lean` `reshareN_attenuates` |
| **with whom**: a proof that convinces only its recipient | modelled only | `TransferDial.designated`; "shipped dregg sits entirely at the transferable pole" |
| **with whom**: hiding from the counterparty inside the exchange | absent | "a position the dial cannot currently express; today disclosure is *to the public*, not *between co-parties*" |
| **exchange**: each side of one atomic exchange picks its own grade | modelled only | `Distributed/PrivateLeg.lean`; "**design + model**, not yet production wiring" |
| **negotiated**: an ask met by what the granter holds | runs for rights | "The negotiated projection is `ask(R) ⊓ held(G)`" (`docs/desktop-os-research/FRUSTUM-REPLAY-MEMBRANE.md:165-171`); `MembraneNegotiation` |
| **a contract**: one object stating the terms of an exchange | modelled as a type, carried by nothing | `Turn.Attest` (disclosure × transferability × agreement) |
| **a contract the proof shows it honoured** | designed | "A **quantified leakage descriptor** ... turns the disclosure dial into a *contract* the badge proves it honored." (`DREGG4-CROSS-POLLINATION.md:355-358`) |
| **for how long**: a grant that expires | runs for capabilities, credentials and proof freshness; designed for read caps | `CaveatPred.validUntil`; credential `not_after`; `ReadCap` sketch `caveats` |
| **for how long**: taking back what was shown | absent, and stated to be impossible | "past reads cannot be un-seen, exactly as in every encryption system" (`docs/deos/PRIVACY-CONFIDENTIALITY.md:146-150`) |
| **memory**: a record of what each party was shown | absent, by choice | "leaving no trace" (§4.2) |
| **public / private predicates** | public: runs. Private from third parties: stubbed. Private from the prover: research | §1.4 |
| **public / private programs** | public: runs. Committed: designed. Private operator: priced out. Hidden from the executor: "a 5-year frontier idea ... the one position (hide from the executor) that nothing else in dregg's design space reaches" (`DREGG4-CROSS-POLLINATION.md:549-552`) | §1.4, §1.6(e) |
| **varying expense** | five separate price lists; no computed dial | §1.6 |
| **metadata**: that an exchange happened, between whom, when | not hidden, and proved not hidden | `Privacy/Metadata.lean` |

In The Quantum Thief gevulot also governs what the other party is able to *remember*. Nothing here reaches into the recipient: once a value is disclosed the recipient holds it. The nearest things are the designated-verifier mode (the recipient keeps the value and cannot prove to anyone else where it came from), which is modelled only, and sealed computation (the recipient computes on what it never sees), which exists as primitives.

### 5.2 Ember's words in the design records

No record states the gevulot aim by name or as a whole. What the records hold in ember's voice are the specific asks that built the pieces:

- The per-party grade inside one exchange. `metatheory/docs/PRIVATE-OFFLINE-CELLS.md:3-5`: "ember's question (2026-06-13): *how flexible is the system toward participating in a consensus operation in a turn with a cell that someone else maintains OFFLINE and only wants to publish witnessless ZK proofs about?*" The same file's answer, lines 113-115: "**the architecture admits each participant choosing public vs. proof-only, in one atomic turn, without weakening whole-turn conservation or authority.**"
- Negotiated views. `docs/desktop-os-research/REHYDRATABLE-SURFACES.md:3-4, 56`: "The canonical articulation of ember's 'rehydratable screenshot' idea ... the vision is ember's", and the heading "The membrane negotiation IS a GitHub-org settings page (ember, the adoptability unlock)".
- `HORIZONLOG.md:12516-12518`: "THE VISION (ember→spwashi): a screenshot/message embeds a 'frustum-culled rehydratable MEMBRANE' = a cap-bounded FORK of the deos world at the capture moment; recipients rehydrate it + drive real turns (live MULTIPLAYER)".
- Private cell programs. `docs/deos/SHIELDED-CELLS.md:64-66`: "**VK perturbation is free** (ember: 'i don't care how often or for what reason the vk changes — it is not used at all')".
- The limit of what hiding can promise. `GOAL-MULTICHAIN-SETTLEMENT.md:554`: "ember: 'why t-of-n? can't we do unconditional?'"

The nearest statement of the aim in the repository's own design voice is `docs/deos/PRIVACY-CONFIDENTIALITY.md:24-26`: "*a read is the exercise of an attenuable viewing-authority over committed state, leaving no trace and revealing nothing beyond what the authority discloses.*" and, for the grade-as-a-dial idea, `docs/deos/DREGGFI-PRIVACY-TIERS.md:41-43`: "competitors force you to pick one privacy posture and trust their one viewer; DrEX makes the viewer a *dial* over one kernel whose can't-be-cheated guarantee never moves".

### 5.3 The short version

The description "graded public/private data and public/private predicates with public/private programs (at varying levels of expense)" matches the repository's founding research note almost word for word: `.docs-history-noclaude/private-predicates.md` is a public/private data × public/private predicate grid with a cost and a date on each cell, and `programmable-predicates.md` adds the public/committed program axis. The Lean metatheory then formalised the *grades* (the dial, the tiers, the cube) more fully than the *guarantees*: most privacy theorems are projections and definitions, with the cryptographic content named as an outside obligation each time. The circuits and Rust built the cheapest cell of the grid (private data, public predicate, public program) to the point of running, and that cell is the one whose hiding is in doubt at this commit.

## 6. What was carried into minidregg, nanodregg and obend

Read from the working trees as they stood (minidregg `3cfc12070`, 2026-11-23; nanodregg `80c622a`, 2026-10-27; obend `d71edbbb`, 2026-11-27). This section is a survey of definitions and headers, not of proofs. None of the three contains the word "gevulot" either.

### nanodregg: dropped, by ruling

`/Users/ember/dev/nanodregg/CHARTER.md:16`: Ember: "we agree that nano has nothing to do with proof systems, host-hiding, or multi-node agreement." Lines 26-31: "**Proof systems.** Nothing. Admission is re-execution; the proof slot stays empty ... breadstuffs holds that lineage." and "**Hiding from the Host.** Nothing. The operator is a trusted vat: the Host and every key holding a follow grant see every byte; membership is the confidentiality boundary". `/Users/ember/dev/nanodregg/decisions/ledger.md:71`: "Every follower sees every balance (no privacy: declared absent)." Every follower re-executes every law, so programs are public as well. Nothing from §1 is present; the only nullifier is a replay guard (`Kernel/Receive/Ledger.lean:51`).

### minidregg: the shape kept, the dial owed

`/Users/ember/dev/minidregg/CLAUDE.md:3` calls it a "Formal-first reimplementation of ~/dev/breadstuffs at ≤10% of its LOC".

| breadstuffs piece | in minidregg | evidence |
|---|---|---|
| witnessed registry, `custom (vk)` | one constructor `Pred.witnessed (vk : Vk)`, which the compiler refuses | `Pred/Core.lean:154-157, 221`; `Compiler/PredCompile.lean:18-21, 969` ("`witnessed`: REFUSED. It has no deployed discharge") |
| `PrivPred` (Pedersen + range + cleartext) | gone; replaced by hash commit-and-reveal `hashEq` and cleartext `sumEq`; hiding "**assumed, not proved**" | `Pred/Core.lean:222-226`; `Pred/HashEq.lean:20-22` |
| the disclosure dial | not built; named residual `[PRED-disclosure-dial]` "the disclosure ladder as a computed price" | `Pred.lean:8-11`; `ATLAS.md:76-79, 264` |
| `Visibility` / `project` | reshaped as `PrivacyProfile.publicView : Observer → State → PublicObservation`, and `PrivateTurn` (public half, private witness) | `Theory/PrivacyProfile.lean:18-29`; `Kernel/PrivateTurn.lean:51-115` |
| per-request disclosure terms | new: `DisclosureRequest (Observer Policy Recipient Purpose)`, `VerifiedRelease` | `Theory/DisclosureDeclaration.lean:37, 144, 202` |
| private computation kinds | new: `PrivateComputationKind \| witnessZk \| sharedMpc \| encryptedRnsFhe` | `Theory/PrivateComputationDeclaration.lean:21-32` |
| selective-disclosure credentials | hash-based `PqSelectiveBiscuit`; no `gte`/`lte` predicate proofs found | `Theory/PqSelectiveBiscuit.lean:434-455` |
| fog of war | carried (by way of obend) | `Assurance/LightClientAndViewLens.lean:205` |
| membrane | absent, declared | `INDEX.md:1040` |
| bounded quantifiers, non-membership, shielded note spend | carried | `Pred/BoundedQuantifiedView.lean`; `Theory/AuthTrie.lean:495`; `Compiler.lean:103` |
| emitted predicate circuits | carried as the only predicate-to-circuit path | `Compiler/PredCompile.lean:1-30` |
| stealth addresses, `Tier` trusted/selective/sovereign, sovereign cells, transferability dial | absent | searches |
| hidden program | absent: a verifier sees the program or its committed identity | `Pred/Core.lean:172-181, 227-231` |

`DisclosureRequest` with `Observer`, `Recipient` and `Purpose` is closer to a gevulot contract's terms than anything in breadstuffs. I did not read how far it is proved or wired. `/Users/ember/dev/minidregg/PROJECT.md:114-115` gives the rule as two numbered items: "Computation and disclosure are different effect families." and "Private computation is sealed by default; a later release needs new authority and a causal link to an output commitment."

### obend: several pieces absorbed, with their weaknesses written down

(Paths below are under `/Users/ember/dev/obend/lean/Obend/`.)

| breadstuffs piece | in obend | evidence |
|---|---|---|
| `PrivPred` | carried nearly field for field: a `structure PrivPred` with fields `ins`, `outs : List (BitVec 256)`, `ranges : List RangeClaim`, `clear : DistPred`, checked by `homCheck p.ins p.outs && (p.guard.evalWith o σ).accepts` | `Polis/PrivatePredicate.lean:815-825` |
| the blinding gap of §2.3 | recorded as a theorem: `homCheck_accepts_unblinded_forgery` ("if `blindSum ins = blindSum outs` is NOT verified, `[⟨0, 0⟩] → [⟨200, -120⟩]` passes `homCheck`") | `Polis/PrivatePredicate.lean:641-646` |
| witnessed predicates | `DistPred.witnessed (vk : VkId)` | `Polis/PrivatePredicate.lean:36-38` |
| fog of war | "Absorbs `breadstuffs/Dregg2/Deos/FogOfWar.lean`, `Rerender.lean`, and `Rehydration.lean`"; the headline is still `:= hagree` | `Vault/Projection.lean:5, 132-133` |
| membrane | carried as partial evaluation to a residual | `Vault/Form.lean` |
| selective-disclosure credentials | carried, "Receipts disclose witness data; this module does not claim zero knowledge." | `Polis/VerifiableCredentials.lean:4-5, 166` |
| non-membership, nullifiers, sealed escrow | carried | `SymbolicZk/SemiringDatalog.lean:403`; `Polis/ZkCapFold.lean`; `Vault/Escrow.lean:5` |
| disclosure dial, `Tier`, transferability dial, attestation cube, stealth, shielded notes, sovereign cells, emitted STARK predicate circuits | absent (`Receipt.Dial \| full \| cited \| bit` is a receipt-verification dial) | `Receipt.lean:622-626` |

So obend does hold part of this. What it holds is the predicate shapes and the per-viewer projection, as transparent Lean checks. What stayed in breadstuffs is everything that makes them private in fact: the proving stack, the commitments on a real curve, the shielded pool, the encrypted read path, and the three-dial grading.
