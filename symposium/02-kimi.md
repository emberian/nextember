# What could we be building?

**A blinded monograph, 2026-11-27**

The answer is not twenty-four repositories. It is a **computational world in which claims have referents, approximations have budgets, execution has provenance, and every participant can fork, inspect, inhabit, and verify the world**. Three existing research programs are fragments of that object:

- **sig** supplies the inhabited, multiplayer world: durable causal state, human and agent seats, capabilities, evidence ranks, live views, and distributed execution.
- **obend** supplies the semantic ambition: kernel-checked claims, late-bound objects, persistent state, and lowering toward machine artifacts.
- **The proposed reality kernel** supplies what neither has finished: a multilevel approximation tower connecting real mathematics, discrete models, numerical enclosures, fast kernels, hardware execution, and external evidence.

Games are not decoration on this stack. They are the form in which the whole object becomes comprehensible and testable: a physically grounded RTS, a persistent social MUD, a DEFCON seat, a geospatial world, and a building controller are different clients of the same world server.

The practical consequence is a small number of compounding build fronts, not a disconnected campaign. The first shared kernel should make it possible to write one claim such as “this controller keeps this zone safe under these disturbances,” lower it to a fast implementation, execute it, and show exactly which parts are theorem, measurement, model assumption, and open uncertainty.

## 1. What ember is actually building

### 1.1 The coherent object

The long-running goal is a **live, persistent, capability-governed, proof-carrying object environment for mixed human and machine societies**. It is not fundamentally a blockchain, an agent dashboard, a proof library, or a game engine. Those are partial implementations of one environment in which:

1. **Objects remain alive across sharing and migration.** A view is not a dead serialization. Ember’s “rehydratable membrane” requirement is that a screenshot remain interactive, forkable, attenuated, and capable of becoming a form with holes, not merely pixels (`/Users/ember/ember/obend-and-dregg/dregg-obend-cv-archaeology-and-gaps.md`, §2.2). This is the concrete unity behind CapTP, live images, partial views, local-first documents, and process migration.

2. **Authority and truth are separate axes.** Capabilities say who may act; evidence says why a claim deserves belief. `Attested`, `Observed`, and `Decided` must not collapse (`/Users/ember/sig/sig-v2-docs/2026-11-23-sig-gettogether-and-spaceage-charter.md`, §2). An agent’s report, a runner’s observation, and a human decision have different semantics even when cryptographically signed by the same key.

3. **Late binding never means silent staleness.** A name can move; an immutable pin cannot. Every derived object carries its supports and can report exactly which upstream change blocked it. This is the important core of obend’s `Slot` and `Intention`, not the surface `.obend` language (`/Users/ember/dev/obend/lean/Obend/Slot.lean`; `/Users/ember/dev/obend/lean/Obend/Intention.lean`). It also explains Unison-like code identity, reactive documents, proof repair, schema migration, and reusable verification receipts.

4. **Computation is retained, incremental, and forkable.** The desired engine does not replay the universe on every edit. Ember’s target is change-proportional work, `O(C log C)` or better, and no more than logarithmic slowdown with age (`/Users/ember/ember/ember-spirit/EMBER-SPIRIT.md`, `performance-and-systems-physics`). This is why Merkle snapshots, demand evaluation, DBSP/Salsa-style incremental state, CoW worlds, and speculative execution recur.

5. **Claims extend downward into execution.** The standard is not “a proof exists somewhere.” It is that the proof governs the bytes and machine transitions the running system actually uses. Ember’s own working rule is blunt: “BUILDS IS THE LOW-BAR. MEANINGFUL SPEC IS THE MID-BAR. l4v-QUALITY IS THE HIGH BAR.” (`/Users/ember/dev/aidev/docs/synthesis/newprompt.md`, §1). The repeated failures—self-referential `Judge.Meaning`, uninhabited assumptions, Lean/Rust mirrors, unconnected apex theorems—are all failures to connect a proof to a real referent.

6. **The environment is for inhabitants, not just users.** The destination described in `newprompt.md` is “a place for AI to stand on equal footing as humanity,” not a better supervisory console (`/Users/ember/dev/aidev/docs/synthesis/newprompt.md`, opening). Hence the insistence on agents having durable identity, memory, property, capabilities, limitations, and the ability to build inside the environment.

7. **Performance is semantic, not an afterthought.** A formally beautiful tower that takes seconds to open a page or minutes to refresh a frame is not the desired artifact. The point of proof-producing specialization is to keep abstraction without paying interpreter and serialization taxes on every turn.

The one-sentence synthesis is: **a Houyhnhnm computing environment whose objects can describe and execute approximations of reality, with every authority, approximation, and observation explicit.**

### 1.2 The things tried three times

Several recurrences are stronger evidence than any single repository’s current README.

- **Networked capabilities and persistent vats:** early Robigalia/seL4 work, `breadstuffs`, `minidregg`, `nanodregg`, and now `obend`. Each generation rediscovers the same unresolved joints: capability-chain cost, migration, revocation during offline work, and the split between live objects and stored DTOs. The archaeology documents this directly (`dregg-obend-cv-archaeology-and-gaps.md`, §§2–4).
- **A proof-carrying execution kernel:** Dregg2, `fn`, `obend`, and sig-v2 all separately build admission rules, durable logs, receipts, and transition judges. Their common need is a tiny executable fold with a meaningful external claim—not another proof-specific state machine.
- **Orthogonal persistence:** explicit `serde`, JSON vault shards, Merkle tries, and checkpointed demand machines are successive approaches to the same missing heap image. `obend/Core/HeapImage.lean` is now a real proof foothold, but it has not become a production object store.
- **Partial, attenuated live views:** `Frustum`, `Form.peval`, `CertifiedPartialView`, sig’s visibility barriers, and the play symposium’s whisper/blinding mechanics all implement aspects of per-participant reality. This is not just privacy plumbing; it is how independent judgment and fog-of-war work.
- **Human–agent continuity:** `cv`, `eclo`, sig’s `SessionSeed`, and the live-image work all attack the same problem: durable identity and context across compaction, migration, and model succession. The measured result that matters is full transcript 24/24, distilled pack 21.5/24, lane status 11.5/24, root paraphrase 0.5/24 (`/Users/ember/dev/whatember/sources/strands/15-metamanagement-open-cycles-revival-triage.md`, §1.4).
- **Games as inhabited computation:** `don`, `automatafl`, `defcon-table`, `allgame`, `spween`, and the MUD line are not unrelated side projects. They are progressively harder tests of determinism, agency, economy, persistence, and situated decision-making.

The repetition is not evidence that the vision is incoherent. It is evidence that the hard joints have repeatedly been deferred while the locally implementable parts multiplied.

### 1.3 What the repositories are fragments of

- **`cv`** is the long-term memory and lineage layer. Its unique strength is not search; it is the ability to connect code and intent to actual trajectories, then resume or fork them.
- **`keygate`** is an authority boundary for credentials and spend. It should remain an edge mechanism, not become a second ontology of truth.
- **`landd`** is a composition and integration engine. Its value is evaluating proposed transitions on exact trees; static import cones are not a sound substitute for execution, as its own hardening record shows.
- **`sig`** is the shared world and execution plane: events, claims, runs, visibility, discussion, policy programs, evidence, and interactive views. It is the natural host for the projects below, but not the owner of their numerical semantics.
- **`obend`** is a specification and proof quarry. `Judge`, `Slot`/`Intention`, `Category.Refines`, `Analysis.NonlinearErrorTube`, `CertifiedPartialView`, `SemidirectGsp`, `Hardware.Tpu.Machine`, and the RDNA2 validators are directly relevant mathematical assets. The production Lean heap, vault CLI, and `.obend` surface are not.
- **`fn`** is a durable, delay-tolerant log research program with unusually serious assurance obligations. It is evidence and transport infrastructure for remote and intermittent worlds, not a replacement for sig’s live room plane.
- **`qsag` / `zkml-research`** supply post-quantum proof machinery and verifiable inference experiments. Their current assurance documents also show why composition must be first-class: an assembly of separately derived components does not automatically yield one numeric soundness bound.
- **`spice-smt-bench`** supplies a much-needed transition to Mathlib and LeanCert, plus actual domain input and numerical claims. Its binary64 parsing and sample-point transient limitations are precisely the sort of seams the reality kernel should eliminate, not copy.
- **`don`, `defcon-table`, `allgame`, `live-image-ml`, and `chreatures`** are the beginnings of a serious inhabited-simulation research program: bit-exact replay, strategic agency, persistent social worlds, mobile residents, and embodied evolution.

### 1.4 Where the public map is wrong or blind

The public map is valuable as archaeology and weak as a theory of the present.

1. **It treats a single system as a catalog.** `whatember/README.md` correctly asks what computing looks like when commitments and proofs live in the runtime, but the campaign then splits that question into independent repository-sized gates. The cross-repository semantic joints—the actual research problem—fall between the projects.

2. **It omits the newest central substrate.** The map’s active register is largely `~/dev`; it does not capture sig-v2’s protocol-up redesign, the current role of `cv` in session regeneration, or the distinction between the old additive sig architecture and the sequential bottom-up reshape described in `/Users/ember/ember/sig-v2-protocol-up-architecture-bible-2026-11-27.md`.

3. **Its rungs conflate unlike evidence.** A checked Lean statement, a native implementation, a real artifact, and a deployed consumer are all meaningful, but one “L3” label hides the decisive question: does the production accept path consume the checked claim? Dossier 29 itself is explicit that it ran no builds and repeated repository-reported numbers (`/Users/ember/dev/whatember/sources/strands/29-november-2026-late-wave-fn-keystones-qsag-quintic-chip-obend-cv-new-repos.md`, method note).

4. **It goes stale in both directions.** The November 27 dossier records the deletion of `obend-sel4-verifier` and `obend-pq-mpc`; older excavation reports recommend vendoring them. Conversely, older gap reports call `SemidirectGsp` and `CertifiedPartialView` unbuilt, while current source contains them. Any campaign must inspect current source, not choose between documents by date alone.

5. **“A semantics of the GPU” is not wholly unstarted.** `obend/Hardware/Gpu/Rdna2/Certified.lean` is already a translation validator over decoded RDNA2 dumps, and `Hardware/Tpu/Machine.lean` contains an asynchronous refinement proof for a small machine model. The true gap is the last-mile correspondence to actual device semantics, compiler output, performance, and hardware—not the complete absence of GPU semantics.

6. **The quota-and-repo plan underestimates the shared-kernel multiplier.** A separate GIS proof library, a separate spacecraft propagator, and a separate building formalization would each rebuild intervals, real analysis, uncertainty, code generation, and evidence receipts. That is exactly the fragmentation the system exists to avoid.

### 1.5 What in obend is and is not fit for direct use

**Fit as mathematical and architectural source:**

- `Judge.Class` gives the right propose/dispose boundary: total verdicts, meaningful acceptance, explicit incompleteness, refusal, format decoding, and trust labels.
- `Category.Refines` already implements quantitative forward simulation, vertical error addition, bounded stutter composition, and trace safety.
- `Analysis.NonlinearErrorTube` is a genuine worked example of per-step defect plus discrete Gronwall composition, with Q32.32 trajectories connected to exact rational schemes.
- `Hardware.Gpu.Rdna2.Certified` is a real per-artifact translation-validation pattern. Its own comments correctly distinguish the device hypothesis from what is proved.
- `Slot`, `Intention`, `SemidirectGsp`, `CertifiedPartialView`, `HeapImage`, and `Repair.UpgradeEnvelope` are the right semantic joints for live worlds.

**Not fit as a direct production foundation:**

- There is no Mathlib foundation in the current obend tree; continuous claims are largely rational-grid constructions, not a general real-analysis library.
- The `List`-heavy executable representations, monolithic Lean shared library, thread-pinned FFI, cold vault reads, and kernel elaboration on live requests are structural performance problems documented in `/Users/ember/ember/obend-and-dregg/obend-deep-cave-autopsy.md` and `/Users/ember/sig/sig-v2-docs/EXCAVATION-OBEND-DEEP-CAVE.md`.
- There is no production network daemon, renderer, database-backed world server, or general native lowering. The proof spine does not supply these by implication.
- Several previously recommended standalone Rust crates were deleted as unverified, uncalled leaf islands. Their old existence is not current capability.
- Obend’s own history demonstrates that theorem count and `#tooth` count cannot substitute for statement adequacy. A numeric failure-event decomposition without a probability bound, or a model checker whose real device hypothesis is unstated, is not the desired endpoint.

**A clean foundation:** a new, small reality library built on Lean 4 + Mathlib, with LeanCert and exact-real/interval libraries evaluated as dependencies rather than hidden behind obend’s custom rational tower; a native Rust execution engine; explicit certificate and refinement schemas; and adapters to selected obend theorems. Reuse concepts and statements aggressively. Do not import the production runtime wholesale.

## 2. “Real verifiable computational reality”

### 2.1 The engineering object

A real claim is not a Boolean returned by a simulator. It is a packaged object with at least:

```text
Claim {
  referent:       the physical, computational, or social system being described;
  observer:       who or what can observe which quantities;
  quantity:       typed units, coordinates, frame, clock, and uncertainty convention;
  domain:         states, parameters, disturbances, and operating envelope covered;
  contract:       invariant, bound, reachability, refinement, or liveness property;
  approximation:  model, discretization, solver, arithmetic, schedule, and kernel choices;
  evidence:       proofs, certificates, traces, measurements, provenance, and versions;
  limitations:    uncovered regimes, trusted assumptions, and known failure modes.
}
```

“Verified” should mean that a machine can check the contract **and** the chain from the contract to a particular artifact. It must not mean that the model is physically true. A proof that a thermal model is stable says nothing about whether the building matches the identified parameters. A hardware trace is evidence about one execution, not a universal theorem about the device.

The fundamental result type should therefore be richer than `ok`:

```text
Covered claim + proof/certificate + executable artifact + observation envelope
Refuted claim + counterexample/counter-observation
Uncovered regime + the missing certificate, assumption, or measurement
Unavailable evidence + exactly which runner, device, decoder, or reference was absent
```

This is also where sig’s evidence ranks belong: `Attested` for a proposer’s statement, `Observed` for a real run or external measurement, `Decided` for authorized acceptance, and **KernelChecked** for a proof accepted by a specified logical kernel. These are not interchangeable.

### 2.2 The multilevel verified-approximation tower

A useful tower has distinct levels because each transition answers a different question.

| Level | Object | What the next relation must establish |
|---|---|---|
| **R0 — Referent and requirements** | Physical process, data set, user need, protocol environment | The specification talks about the right quantity under the right operating envelope; requirements are externally grounded |
| **R1 — Mathematical model** | ODE/PDE, hybrid automaton, geometry, stochastic process, game rules | Variables, units, conservation, frame conventions, uncertainty, and validity domain are explicit |
| **R2 — Abstract algorithm** | Numerical scheme, FEM weak form, controller, planner, exact transition relation | The algorithm solves or enforces the mathematical contract; convergence/stability/safety assumptions are proved |
| **R3 — Exact discrete semantics** | Rational/algebraic arithmetic, exact transitions, finite grids, formal state machines | The discrete algorithm refines R2 with truncation and approximation bounds; exact reference results are executable |
| **R4 — Machine arithmetic and approximation** | Fixed point, IEEE floats, quantized integers, reduced-order or neural surrogate | Every value carries an enclosure or defect bound; overflow, NaN, quantization, and reduced-order error are covered |
| **R5 — Typed kernel IR and schedule** | SSA/dataflow/open hypergraph, iteration spaces, tiling, AD, parallel reduction | Optimization and scheduling preserve semantics; memory bounds, dependencies, and error budget compose |
| **R6 — Backend source** | WGSL/SPIR-V, Pallas/StableHLO, RTL, C/Rust/Pancake | Emitted program implements the scheduled IR; source-level proof or per-artifact validation covers emitted bytes |
| **R7 — Machine artifact** | RDNA2 binary, FPGA bitstream, native executable, packaged FMU | Decoder and machine semantics connect the artifact to R6; caches and receipts bind exact artifact digests |
| **R8 — Executed system** | GPU/TPU/FPGA/native run, network protocol, live game, controller | Real execution evidence matches the claimed artifact and environment; nondeterminism and faults are recorded |
| **R9 — External reality contact** | Reference ephemeris, benchmark building, physical plant, sensor or consumer outcome | External observations are compared against the claim; mismatch is a model/refinement refutation, not hidden |

Not every rung should be collapsed. The tower’s value is that each rung can be independently changed and re-certified. A faster kernel should not require re-proving the physics; a changed force model should not silently reuse a kernel’s receipt.

### 2.3 What refinement states, and how error composes

An exact compiler refinement is equality of observations after decode. An approximate refinement needs more: a relation between states, an invariant domain, a metric on observations, and a defect budget.

For concrete system `C`, abstract system `A`, relation `R`, and defect `δ`, a quantitative simulation says:

```text
R(c,a)  ⇒  dist(obs_C(c), obs_A(a)) ≤ δ
R(c,a) ∧ step_C(c,u,c')  ⇒  ∃a'. step_A(a,u,a') ∧ R(c',a')
```

This is essentially the useful core of `obend/Category/Refines.lean`: vertical composition adds observation defects; bounded stutter multiplies horizon bounds; safety invariants pull back along the relation. What a clean tower must add is richer numerical and probabilistic structure.

- **Vertical composition:** if `C ⇢δ₁ M` and `M ⇢δ₂ A`, then `C ⇢δ₁+δ₂ A`, provided the same metric and validity domain cover both.
- **Horizontal composition:** independent components use product or weighted norms; coupled components need a relation over the coupled state, not independent proofs glued by hope.
- **Time composition:** a one-step defect does not add naively under dynamics. If the exact step is `L`-Lipschitz and the surrogate’s step defect is `δₖ`, then `Eₖ₊₁ ≤ L·Eₖ + δₖ`. With constant `L` and `δ`, this is `L^K E₀ + δ(L^K−1)/(L−1)` when `L≠1`. `obend/Analysis/NonlinearErrorTube.lean` already mechanizes this pattern.
- **Domain composition:** every bound carries the precondition that both trajectories remain in the certified box. Leaving the box is `Uncovered`, not a slightly worse result.
- **Interval refinement:** an implementation may return a wider enclosure, never one that omits possible values. “Tighter” is desirable but is a performance/usability claim, not soundness.
- **Model uncertainty:** parameter distributions, bounded disturbances, and unknown model structure must be separate from numerical error. Adding them as if they were rounding error produces false confidence.
- **Statistical approximation:** a neural surrogate or Monte Carlo estimator needs a distributional statement, calibration/validation evidence, and an explicit failure probability—not an interval costume.

Error should be carried as a typed algebra, not a scalar floating-point `epsilon`: physical units, norm, horizon, confidence, and source terms belong in the value.

### 2.4 Proof-producing versus verified-once

These mechanisms should coexist, but their trust statements differ.

1. **Verified compiler, once:** prove that every admitted source program compiles correctly. Every output inherits the theorem without a per-program proof. The compiler, its specification, the proof kernel, and the execution route are the trusted base.
2. **Proof-producing compiler:** compilation emits both artifact and a proof specific to that artifact. The proof kernel checks the pair. Search and compiler internals can be untrusted, but generation cost and proof size matter.
3. **Translation validation, per artifact:** an independent checker compares one input and one output. This is often the best fit for existing vendor compilers. Obend’s RDNA2 `certifyDump` is an instance.
4. **Certificate-producing solver:** an untrusted numerical/SAT/SMT/CAS solver emits a witness; a small total checker accepts or refuses it. This is the right default for hard continuous and combinatorial subproblems.
5. **Runtime certificate gate:** the production accept path checks the proof/certificate before installing or actuating. A proof stored beside an artifact but never consumed by the accept path is decoration.
6. **Differential or hardware testing:** valuable refutation and model discovery, but not proof. It becomes `Observed` evidence with a stated corpus and environment, never universal correctness.

A tower should support all six without pretending they have equal assurance. Each receipt must say which route was used and whether compiled decision procedures such as `native_decide` add compiler trust.

### 2.5 Tying hot kernels to their specifications

The common interface is not “generate CUDA.” It is a **kernel bundle**:

```text
 specification digest + valid domain + numerical defect budget
 + IR/schedule digest + backend source digest + machine artifact digest
 + memory/alias/ownership proof + timing/resource model
 + certificate/proof route + runtime conformance observations
```

**AMD GPU:** start with fixed-point or exactly specified integer kernels where bit equality is feasible. Reuse obend’s Q32.32 stencil and RDNA2 work. Prove the generated IR, validate decoded RADV machine code, and execute on the RX 6750 XT. Treat wait counters, memory visibility, wave scheduling, unsupported instructions, and driver differences as explicit model boundaries. Floating-point reductions need ordered-tree semantics or error bounds; fast-math and library transcendental functions are separate models, not “the same math.”

**TPU:** begin at Pallas/StableHLO/HLO with an exact numerical model and a performance/resource model. Validate transformations and run on the target. There is no basis here for claiming a proof about proprietary silicon microcode merely because XLA accepted a program. A correct tower says whether its theorem stops at HLO, at a captured executable, or at observed device behavior. Obend’s `Tpu.Machine` is a useful proof pattern for asynchronous DMA refinement, not a model of a deployed TPU.

**AWS F2 / FPGA:** connect a proved kernel to RTL, run simulation and logic equivalence, then place and route. Translation-validate bitstream configuration where the target format permits it, and bind the actual routed artifact, constraints, timing corners, and hardware observations. Timing closure and numerical correctness are different claims. A proof about an iCE40 model does not transfer to an F2 bitstream by enthusiasm.

**Native CPUs:** do not ignore them because accelerators are glamorous. Use CompCert/CakeML/Pancake, Aeneas, HACL*/Vale, or carefully scoped translation validation as appropriate. A fast native reference is often the best oracle and may outperform a GPU after transfer and setup costs.

Across all targets, keep performance claims separate. Roofline bounds and static schedules can be proved; achieved bandwidth and tail latency are measurements. “Within 5% of hardware capability” requires a named bound, counters, host state, and workload, not a universal property of a shader.

### 2.6 The trusted base

The trusted base must be printable from every artifact:

- Lean’s kernel and the precise axioms used by the proof, including whether `Classical.choice`, quotient soundness, `propext`, `native_decide`, or compiled evaluation are involved;
- Mathlib and external library versions;
- the mathematical definitions and theorem statements, not just proof scripts;
- certificate decoders and canonical wire formats;
- any compiler or runtime used to evaluate a checker;
- device and ISA models, including unsupported behavior and known omissions;
- hardware, drivers, firmware, sensors, and external data sources when the claim extends to them;
- sig runner and policy identity if a proof is used to authorize an external action.

External solvers, agents, optimizers, proof search, fuzzers, and neural proposers should be outside the logical TCB wherever a certificate can be checked. Where no checker exists, say that the system trusts a tool or an observation. There is no zero-TCB system.

### 2.7 The closest existing work, and how far it gets

The closest work is a set of partial towers, not one absent field.

- **Boldo, Clément, Filliâtre, Mayero and collaborators’ wave-equation work** proves a numerical scheme, method error, floating-point error, and a C implementation using Coq, Frama-C, Gappa, and SMT. It is a direct precedent for joining continuous and executable claims. It is a specialized C/PDE development, not a general hardware-lowering framework ([overview](https://dl.acm.org/doi/10.1007/s10817-012-9255-4)).
- **VCFloat2** explicitly separates a floating-point functional model, a C implementation proof, real-valued approximation, and a mathematical accuracy theorem; LAProof and verified Jacobi work extend this into numerical linear algebra. It is one of the best models for the middle of the tower, but does not supply heterogeneous backend semantics or an inhabited simulation ([VCFloat2](https://www.cs.princeton.edu/~appel/papers/vcfloat2.pdf)).
- **Immler and Traut’s Isabelle/HOL work** supplies formally verified ODE enclosures, Taylor models, adaptive reachability, variational equations, and the Lorenz-attractor work. This is much closer to validated dynamics than a homemade rational Picard miniature, but it is not a GPU/FPGA compilation chain ([Taylor Models](https://isa-afp.org/entries/Taylor_Models.html); [Lorenz](https://link.springer.com/article/10.1007/s10817-017-9448-y)).
- **LeanCert** supplies checked numerical certificates, multiple backends, explicit kernel-versus-compiler trust, and external candidate generation. It is immediately relevant to a Lean-native reality kernel, while still leaving dynamics, compiler refinement, and physical systems to be built ([LeanCert](https://github.com/alerad/leancert)).
- **CompCert, CakeML/Pancake, seL4, HACL*/Vale, Kôika/Cava, and Aeneas** show that real executable and hardware artifacts can carry strong semantics. They do not by themselves prove numerical approximations or continuous models.
- **Obend itself** is unusually close architecturally: its Q32 error tube, RDNA2 validator, TPU asynchronous model, and refinement algebra are real rungs. Its principal gap is not imagination but a clean mathematical foundation and a production execution system connecting them.

The defensible conclusion is narrow: **no system found in this reading supplies a general, multilevel, certificate-carrying approximation framework that spans real analysis, numerical solvers, optimized heterogeneous kernels, machine artifacts, and a live multi-user world.** Existing systems supply strong parts and explicit warnings against underestimating the joins.

### 2.8 What is known to be hard

- **Interval dependency and wrapping:** naive intervals become uselessly wide; Taylor models and affine arithmetic help but introduce their own representation and proof costs.
- **Long horizons and chaos:** error tubes can grow exponentially. A week-long orbit may be tractable while a pointwise long-horizon chaotic claim is not. Sometimes the right claim is reachability, invariant measure, or statistical behavior rather than a point trajectory.
- **Stiff, discontinuous, and hybrid dynamics:** events, contacts, shocks, and mode switches invalidate naive fixed-step assumptions. Root isolation and event timing must be inside the enclosure.
- **Continuum limits and weak solutions:** finite-grid consistency is not a general convergence proof. Shocks, blow-up, singular geometry, and FEM regularity hypotheses are substantive mathematics.
- **Tight floating-point bounds:** soundness is easier than useful tightness. FMA, signed zero, NaNs, subnormals, underflow, vector reductions, and nonstandard accelerator formats all matter.
- **Parallel semantics:** exact determinism conflicts with unrestricted parallel floating-point reduction; weak memory and warp behavior are separate from arithmetic semantics.
- **Proof size and elaboration cost:** a beautiful certificate that takes minutes to kernel-check on every edit will not be used. Incremental and staged verification are core systems work.
- **Closed accelerator stacks:** proprietary compiler internals, firmware, bitstreams, and undocumented hardware behavior limit the bottom rung. Honest claims must stop at the available model or add observational evidence.
- **Specification adequacy:** no kernel can tell whether the chosen equation is the right physics or whether a human requirement was captured. External benchmarks, adversarial review, and counterexamples are indispensable.
- **Composition of cryptographic assurances:** failure probabilities, grinding, lookup arguments, and recursive composition need a single quantitative theorem. Separate “128-bit” labels on components do not compose automatically.

These are reasons to design the tower carefully, not reasons to shrink it.

## 3. The literatures the paperbin does not touch

The paperbin has 4,327 directory entries, including 2,282 PDFs, with dense coverage of cryptography, agent systems, programming languages, and selected formal-hardware work. Its absences are unusually informative. A filename and title inventory finds essentially no geospatial literature, no building-controls literature, and no astrodynamics literature; the word “trajectory” is mostly agents and motion libraries. Verified numerics are present but thin. The following are not reading recommendations; each changes a design decision.

Some cited subjects have a local foothold. I distinguish those from fields that are genuinely absent: the problem is often not an empty folder but that the folder has not changed the representation or acceptance rule.

### 3.1 Exact and validated real computation

**Stand on:** Norbert Müller’s **iRRAM**, Andrej Bauer and Paul Taylor’s **Marshall**, Michal Konečný’s **AERN**, Pieter Collins’s **Ariadne**, Martin Berz’s **COSY**, Tomasz Kapela and Marian Mrozek’s **CAPD**, and Siegfried Rump’s **INTLAB**. Add the constructive/computable-real literature behind these systems rather than treating intervals as a synonym for real analysis.

**What it changes:** the tower needs more than exact rationals. It needs a deliberate choice among computable reals, exact algebraic numbers, rational certificates, dyadic intervals, affine arithmetic, and Taylor models. CAPD and Ariadne show how rigorous dynamics become executable; iRRAM and Marshall show why “a real number” is not merely a large rational. The clean foundation should provide refinement between these representations and explicit cost/precision control, not make `CanonicalRat` the universal ontology.

### 3.2 Verified numerical analysis that reaches executable programs

**Stand on:** Fabian Immler and Christoph Traut’s Isabelle/HOL **Ordinary Differential Equations**, **Taylor Models**, **Verified Reachability Analysis of Continuous Systems**, and **A Verified ODE Solver and the Lorenz Attractor**; Sylvie Boldo, Guillaume Melquiond, François Clément, Jean-Christophe Filliâtre, Micaela Mayero and collaborators’ **Flocq**, **CoqInterval**, **Gappa**, wave-equation, Lax–Milgram, and FEM formalizations; Andrew Appel and Ariel Kellison’s **VCFloat2** and the **LAProof** line.

**What it changes:** do not invent a new Picard theorem or floating-point semantics in isolation. Reuse or port statements and certificates. The Coq work demonstrates that a C implementation can be connected to both rounding and continuous error; Isabelle demonstrates adaptive validated integration and serious dynamical systems. The differentiator here should be heterogeneous lowering, incremental certificates, and live interaction—not claiming the first verified ODE solver.

### 3.3 Lean-native numerics

**Stand on:** **LeanCert**, **FloatLib**, the Lean radii-polynomial work, and Mathlib’s analysis maintainers and design idioms. LeanCert’s explicit distinction between kernel-only and compiler-assisted certificate checking is especially relevant ([LeanCert](https://github.com/alerad/leancert); [radii polynomials](https://arxiv.org/html/2610.02335v1)).

**What it changes:** a new project should be Mathlib-native and should expose the trust route in its API. It should contribute general lemmas upstream rather than accumulating an obend-local shadow analysis library. It also needs a policy for proof-producing numerics versus fast compiled checkers, rather than allowing `native_decide` to make an invisible trust escalation.

### 3.4 Robust computational geometry and exact CAD

**Stand on:** Jonathan Shewchuk’s adaptive predicates and **Triangle**; Guy Blelloch’s staged predicate generation; Guillaume Melquiond’s **formal certification of arithmetic filters**; Marco Attene’s indirect predicates and exact mesh-arrangement work; Victor Milenkovic’s geometric rounding; **CGAL**, **CORE**, **LEDA**, **libfive**, and **OpenCASCADE** ([Shewchuk](https://www.cs.cmu.edu/~quake/robust.html); [filters](https://guillaume.melquiond.fr/doc/05-imacs17_2-article.pdf)).

**What it changes:** exact orientation and in-circle predicates are only the beginning. CAD needs exact constructions, degeneracy handling, arrangement topology, rounding policy, tolerances, and validity under transformation. A proof about an overlay predicate is not a proof that a solid model remains valid. The architecture should separate exact predicates from interval-enclosed constructions and use fast filters with proved fallback.

### 3.5 FEM, exterior calculus, and numerical evidence

**Stand on:** Douglas Arnold, Richard Falk, and Ragnar Winther’s **Finite Element Exterior Calculus**; the Prager–Synge and equilibrated-error literature; Salari and Knupp’s method-of-manufactured-solutions work; **libCEED**, **Firedrake**, **FEniCS**, and **MFEM**. Obend’s `SimplicialFeecFem` already has a real mathematical foothold, but it must be connected to standard solvers and benchmark practice.

**What it changes:** a verified FEM kernel should be generated from weak forms and element definitions, with mesh geometry, quadrature, assembly, linear-solver convergence, and a posteriori error as separate rungs. It should run manufactured solutions and standard benchmarks through existing ecosystems. FEEC is not just a formalism; it constrains which discretizations preserve the physics.

### 3.6 Hybrid systems and control verification

**Stand on:** André Platzer’s **KeYmaera**, Goran Frehse’s **SpaceEx**, **C2E2**, **Ariadne**, barrier-certificate work by Stephen Prajna and Ali Jadbabaie, and the **ARCH** verification competitions. Add hybrid systems modelers who have already dealt with events, Zeno behavior, disturbances, and reachability.

**What it changes:** building and vehicle controllers should not be hand-coded “state machines plus a simulation.” They should be hybrid models with proved invariance under disturbance, explicit event timing, and controller/referee separation. KeYmaera-style proof artifacts and SpaceEx-style reachability are complementary: theorem proving alone does not supply efficient validated flowpipes, and simulation alone does not supply guarantees.

### 3.7 Geospatial systems

**Stand on:** **JTS/GEOS**, **CGAL**, **PROJ**, **GDAL**, **PostGIS**, Google **S2**, Uber **H3**, OGC standards, and Martin Davis’s work on robust spatial predicates. The paperbin’s only spatial-looking hit in a broad filename scan is a SpatialOS article, not GIS.

**What it changes:** the project must distinguish planar, spherical, ellipsoidal, projected, and datum-specific geometry. “Exact predicates over rationals” does not answer map-projection error or geodetic datum shifts. The right kernel is a geometry/projection stack with exact topology, rigorous coordinate transformation, spatial indexes, and certified non-omission, differentially tested against GEOS and PROJ rather than presented as a greenfield invention.

### 3.8 Building automation and controls

**Stand on:** ASHRAE **Guideline 36**, **Modelica Buildings**, LBNL’s **Spawn**, **EnergyPlus**, **FMI/FMU**, **BOPTEST**, **VOLTTRON**, and standard BACnet/Modbus stacks. BOPTEST already supplies repeatable, high-fidelity emulators and control KPIs ([BOPTEST](https://ibpsa.github.io/project1-boptest/); [framework paper](https://ibpsa.github.io/project1/pubs/pdf/BlumJorissenEtAl_2019_1.pdf)).

**What it changes:** the deliverable is not a toy RC thermal model with a safety badge. It is a controller that can run against established FMUs, compare comfort and energy with reference sequences, survive protocol-level fault injection, and then speak to devices through a capability gateway. Guideline 36 supplies an actual specification target; BOPTEST supplies an external reality contact.

### 3.9 Astrodynamics and flight software

**Stand on:** **Orekit**, **Tudat**, NASA **GMAT**, **SPICE/NAIF**, **SOFA**, JPL **Horizons**, **Basilisk**, **JSBSim**, **Rebound**, and the **ARCH** style of benchmark design. Orekit’s Taylor-algebra propagation is particularly relevant to uncertainty and derivatives ([Orekit propagation](https://www.orekit.org/static/architecture/propagation.html); [Tudat](https://arxiv.org/abs/2510.23179)).

**What it changes:** “two-body plus RK4” is a test fixture, not a spacecraft program. The tower needs frames, time scales, ephemerides, events, maneuvers, attitude, aerodynamic and gravitational models, and uncertainty propagation. Reference ephemerides are external evidence, while validated integration supplies enclosures under the stated force model. The two must not be conflated.

### 3.10 Reflection, staging, and verified program synthesis

**Stand on:** Nada Amin and Tiark Rompf’s **LMS-Verify**, **Collapsing Towers of Interpreters**, and definitional-interpreter work; Oleg Kiselyov, Chung-chieh Shan, and Yukiyoshi Kameyama’s staging lineage; **MetaOCaml**; William Byrd’s **miniKanren**; Emina Torlak’s **Rosette**; Armando Solar-Lezama’s **Sketch**; Nadia Polikarpova’s **Synquid**; and the Metareflection lab’s **Multi-stage Relational Programming**, **Dolorem**, **Formal Disco**, and reasonable-reflection work ([Metareflection publications](https://namin.seas.harvard.edu/publications); [Collapsing Towers](https://metareflection.seas.harvard.edu/research/collapsing/)).

**What it changes:** the tower itself should be staged. A mathematical specification can specialize into a numerical kernel, and the specialization can produce the refinement proof. Relational programming gives a way to search designs and repairs while preserving constraints; verified synthesis gives a way to make agents proposers without making their output trusted. This is also the answer to repetitive hand-written AIR and solver bindings.

### 3.11 Extensible metatheory and proof engineering

**Stand on:** Ende Jin, Yizhou Zhang, and Nada Amin’s **family polymorphism / FPOP**; **Persimmon**; Cyrus Omar’s **Hazel/Hazelnut/Grove** line; Talia Ringer’s **DEVOID**, **Pumpkin Pi**, quotient repair, and proof-repair work; and the OPLSS 2026 material on separation logic, symbolic execution, session/mailbox types, and agentic proof-oriented programming ([OPLSS 2026 topics](https://www.cs.uoregon.edu/research/summerschool/summer26/topics.php)).

**What it changes:** extensibility must include the metatheory, not just user definitions. New numerical domains and proof rules need a governed way to extend the tower. Structure editing and proof repair should make representation changes routine; they should not become another swarm of manual edits. The OPLSS material is useful because it connects local reasoning to bugs, concurrency, and agent-produced proofs rather than treating verification as a single monolithic logic.

### 3.12 Distributed live objects and capabilities

**Stand on:** Norm Hardy’s **KeyKOS**, Mark Miller’s **E** and Agoric work, Christine Lemmer-Webber’s **Spritely**, **CapTP**, **AmbientTalk**, **Argus**, **Orleans**, and the local-first literature already partly in the paperbin. The important missing synthesis is operational: migration, revocation, upgrades, partial views, and local action under one object model.

**What it changes:** sig should not become a chat service with a ledger. It should be an object environment where a participant can hold a live, attenuated reference to a process, document, simulation, device, or agent. Existing capability systems provide real protocols and failure models; use them before inventing another token format.

### 3.13 Game engines, netcode, and deterministic play

**Stand on:** **GGPO**, **OpenRA**, **Spring/Beyond All Reason**, **OpenTTD**, **Factorio**’s desync engineering, **MineRL/Mineflayer**, **PySC2**, **SparCraft**, and the lockstep/rollback literature already partly captured locally. Factorio’s own account is unusually clear about both the bandwidth win and the slowest-peer/desync costs ([Factorio lockstep](https://www.factorio.com/blog/post/fff-76)).

**What it changes:** netcode is not a transport afterthought. Lockstep, rollback, server-authoritative simulation, interest management, and replay imply different state and determinism contracts. The project should build those contracts explicitly, with desync traces as first-class evidence. Game AI benchmarks should expose actual game state and deterministic evaluators, not judge model transcripts.

### 3.14 Numerical optimization, surrogate models, and scientific ML

**Stand on:** **FPTaylor**, **Herbie**, **Daisy**, **Rosa**, **Gappa**, **Marabou**, **ERAN**, and **α,β-CROWN**. The last three matter when neural components enter a physical loop. Existing GPU-equivalence work is also relevant to distinguishing functional correctness from numeric acceptability.

**What it changes:** every learned surrogate needs an error model, a validity region, and an external validation set. A neural model can propose a control, a mesh, or a proof; it should not silently become the oracle. Numerical optimization tools can improve bounds, while formal verification tools determine whether a learned component may act without a referee.

### 3.15 Deterministic simulation and crash reality

The paperbin is comparatively strong here, but the important literature has not yet disciplined the designs: **FoundationDB**, **TigerBeetle**, **Jepsen/Elle**, **Fray**, **Antithesis**, **PACE**, **CTRL**, **CuttleFS**, and **LazyFS**. The crucial point is not “add fuzzing.” It is that deterministic protocol simulation and real storage/device faults are different evidence planes. FoundationDB’s own escapers at the filesystem boundary are the warning.

**What it changes:** sig should own a deterministic transition semantics and run counterfactual schedules, while the reality kernel owns the physical and numerical fault models. Production evidence must distinguish a protocol race, a numeric divergence, a device fault, and an unavailable checker. A single green `sim` badge erases exactly the distinction needed for debugging.

## 4. Game technology as the carrier

Taking games seriously changes the system’s shape. A game is a low-latency, stateful, concurrent, authorable, observable, economically constrained world with participants who can act strategically. That is precisely the environment the rest of the work needs.

### 4.1 The engine is a verified transition system

The core engine should have one canonical transition:

```text
step(world_cut, participant_intents, environment_inputs)
  -> { next_world, observations, effects, evidence }
```

The simulation clock is fixed and logical. Rendering, presence, and ride-along run independently at the display rate. Ember’s recorded target is 480 Hz with 240 Hz as a fallback and sub-millisecond frames on a powerful machine—not a silently substituted 120 Hz target (`/Users/ember/ember/ember-spirit/EMBER-SPIRIT.md`, `performance-and-systems-physics`). A slow simulation tick must not make the interface feel stalled; an unrelated rendering effect must not perturb the simulation seed.

Every world state is content-addressed. Every intent carries a participant and authority. Every observation is projected through a viewer lens. Every external effect crosses an outbox. Every cut can be replayed, forked, compared, or resumed. This gives deterministic lockstep, rollback, server replay, multiverse debugging, and agent evaluation from one mechanism rather than five unrelated subsystems.

### 4.2 Different games force different truth machinery

- **A bit-exact RTS** forces canonical arithmetic, deterministic scheduling, replay, interaction testing, desync localization, and long-horizon strategic competence. `don` already supplies binary-oracle evidence; the new value is making the underlying transition system inspectable and modifiable without losing exactness.
- **A physics and vehicle game** forces the approximation tower. The player sees a world; the engineer sees the active model, error envelope, current assumptions, and evidence. Switching to a faster surrogate is a visible refinement decision, not an engine hack.
- **A distributed MUD** forces persistence, local-first behavior, partial views, economies, migration, and social institutions. It is the natural carrier for sig’s world graph and obend’s live objects.
- **A DEFCON seat** forces strategic decision-making under incomplete information and real-time pressure. `defcon-table` must first complete a real game on its standalone harness; a fake-engine dry run is not evidence of play.
- **An inhabited engineering world** forces authoring. Participants must be able to create objects, tools, views, laws, markets, and games from inside the world. This is where the play symposium’s Wish/Claim separation matters: merging an artifact is not fulfilling the wish (`/Users/ember/ember/play-mechanics-symposium-2026-11-26/00-play-trajectory-multifamily-synthesis.md`, §1.2).

The game is therefore not a demo skin. It is an executable requirements document for the entire platform.

### 4.3 Authoring is the main engine feature

A serious engine lets a participant edit the running world without destroying it. Every object can be inspected through multiple views; every view can be edited; every edit creates a fork; every fork carries its evidence and can be stitched back through a governed merge. This combines live-image programming, structured editing, and game-editor immediacy.

The interface should include:

- a spatial world view and a causal timeline, synchronized at the same cut;
- an inspector that can move from an entity to its rules, source, proof, producing run, and historical alternatives;
- a replay/rollback debugger that can change an input and show the resulting counterfactual world;
- side-by-side candidate worlds with live play, exact cost, checks, and unresolved differences;
- a view-language for new domain instruments, not a fixed set of dashboard cards;
- structural anchors for discussion and steering attached to entities, rules, code, or physical locations.

This is where sig’s moldable views, `cv` trajectory blame, obend’s forms, and game-editor practice converge. A welcome screen should open directly into that live instrument.

### 4.4 Netcode is evidence plumbing

Deterministic lockstep is suitable for an RTS because inputs are small and the world is large. Rollback is suitable for fast local action because it hides latency through prediction and resimulation. A persistent MUD needs server- or federation-authorized cuts, interest management, and offline reconciliation. These are not interchangeable.

A shared engine should make the following machine-checkable:

- identical cut plus inputs produces the same next-state digest on every supported host;
- a desync report identifies the first divergent transition and the relevant inputs, not just a final hash mismatch;
- rollback never replays an irreversible effect;
- late or duplicated intents are idempotent and causally attributed;
- each participant receives exactly the view its capabilities permit, without omission becoming invisible;
- a slow participant’s effect on latency is explicit rather than disguised as a universal performance claim;
- recorded sessions can be replayed under a candidate engine to expose semantic differences.

The result is a general counterfactual execution fabric. Netcode supplies the hard requirements; sig’s deterministic simulation supplies the exploration machinery; obend supplies the semantic claims.

### 4.5 Economies and societies need rules, not points

An inhabited world needs resources, production, exchange, obligations, and institutions. It does not need a transferable reputation score that agents can farm. The seven-family play symposium independently converged on rejecting hoardable principal points; budgets should be leased to tasks and stages and lapse back to a pool, not become social currency.

A useful world economy has conserved assets, explicit mint rules, escrow, bounded capabilities, priced external resources, and inspectable contracts. It also has non-economic goods: attention, care, authorship, trust, and reputation with provenance. These should not be collapsed into one ledger scalar.

For agents, the environment should support standing residents and bounded troupes, each with different tenure and memory. Humans retain the authority to decide, but agents can hold real responsibilities, own projects, maintain domain lenses, and suffer or benefit from actual outcomes. That is the difference between a society and a queue of tool calls.

### 4.6 What follows strategically

The strongest carrier is a **family of interoperable worlds on one engine**, not one game:

1. a verified physics world where numerical approximations are playable;
2. a bit-exact strategy world where agents and engine changes are evaluated;
3. a persistent social/economic world where residents build durable institutions;
4. geospatial, building, fabrication, and space operations worlds where real data and devices enter through the same interfaces.

Each new domain increases the value of the others. A map can be a GIS instrument and a game board. A building can be a controlled plant and a social place. A spacecraft can be a physics benchmark and a multiplayer negotiation setting. The engine turns “verified computational reality” into something a person can enter, manipulate, and understand.

## 5. Twenty-seven things to build

The order is by how much each changes what the others can do. “Three days” names the first real artifact, not a promise to finish the research program.

### 1. The reality kernel: a common approximation and evidence calculus

**Object and novelty:** a Lean 4 + Mathlib library for typed physical quantities, validity domains, exact and approximate refinement, interval/Taylor enclosures, stochastic claims, proof/certificate formats, and runtime evidence. It is the shared object that turns numerical code into claims with referents.

**Stands on:** `obend/Category/Refines.lean`, `obend/Analysis/{TaylorModel,NonlinearErrorTube}.lean`, `obend/Judge/Class.lean`, `spice-smt-bench`’s Mathlib/LeanCert bridge, and sig’s ranked facts.

**Build clean:** the core schemas and analysis on Mathlib, not obend’s `CanonicalRat` island; native Rust execution; certificate decoders and proof-route reporting.

**After three days:** a damped oscillator and one heat/diffusion step with an exact mathematical claim, a validated numerical enclosure, a fast executable implementation, and a certificate consumed by the accept path.

**Machine checks:** axiom/trust census; theorem statement review; enclosure checks against exact and high-precision references; mutation of the defect bound; refusal outside the declared domain.

**Refutation:** a reference result outside the enclosure, or a production path that accepts an artifact without checking its claim.

### 2. The inhabited world engine

**Object and novelty:** a deterministic, content-addressed, multiplayer simulation engine where humans and agents hold live objects, act under capabilities, fork worlds, and replay counterfactuals. It is the common engine for games, research, and operations.

**Stands on:** sig’s linearizable workspace events and protocol-up design (`/Users/ember/ember/sig-v2-protocol-up-architecture-bible-2026-11-27.md`), obend’s replay/form/frustum models, and the play symposium’s Wish/Claim mechanics.

**Build clean:** one canonical transition fold; logical time; separate effect and observation channels; no fake demo engine and no parallel JavaScript/Rust folds.

**After three days:** two real clients sharing a small world, forking at a cut, taking different actions, and comparing or stitching the outcomes through actual sig execution.

**Machine checks:** cross-host state-digest equality; unauthorized action refusal; duplicate and lost message tests; crash/restart; no irreversible effect during replay.

**Refutation:** divergent next state from one cut and input tape, or a replay that performs an external effect twice.

### 3. The verified heterogeneous kernel compiler

**Object and novelty:** one typed array/dataflow IR with iteration spaces, tiling, fusion, differentiation, numerical defects, and certificates, lowered to native CPU, AMD GPU, TPU-facing StableHLO/Pallas, and FPGA RTL. This turns every domain project into a performance-and-verification client.

**Stands on:** `obend/Hardware/{OpenHypergraph,Square,MultiDStencilCorrect,Gpu,Tpu}.lean`, `obend/Lower/Pancake`, qsag’s accelerator work, and the RDNA2 translation validator.

**Build clean:** the IR and proof-producing/validating interfaces; do not preserve handwritten backend mirrors. Keep hardware observations separate from proofs.

**After three days:** one stencil or NTT compiled to a native reference and AMD GPU, with the RADV dump validated, zero word disagreement on executed cases, and a measured resource report; a TPU and F2 target each have an explicit last covered rung.

**Machine checks:** universal refinement theorem for the IR lowering; per-binary validation; planted instruction mutation; performance counters tied to exact artifact digests.

**Refutation:** any target output outside the specified word/error semantics, or a claimed target whose artifact cannot be decoded and checked.

### 4. The paged live-object and partial-view store

**Object and novelty:** an external-memory, copy-on-write, authenticated object heap that stores live computations, continuations, document graphs, capabilities, and world snapshots, with non-omitting partial views and in-place upgrades.

**Stands on:** `obend/Vault/{WorldTree,CertifiedPartialView,SemidirectGsp,LiveObject}.lean`, `obend/Core/HeapImage.lean`, `obend/Repair/UpgradeEnvelope.lean`, `leanuweave`’s causal and seam work, and the MMR non-omission work in `degg-research`.

**Build clean:** native indexed storage rather than JSON shards and list scans; a small Lean specification of admission, replay, view completeness, and migration; explicit hot-path versus cryptographic-boundary commitments.

**After three days:** a million-object synthetic world with incremental edits, a certified range answer, a suspended computation resumed after restart, and a mixed-version migration of one object family.

**Machine checks:** range completeness against a full scan; stale-pin and revoked-capability cases; crash at each durability barrier; mixed-version trace bisimulation.

**Refutation:** an omitted matching object, an accepted stale continuation, or recovery exposing a state never durably committed.

### 5. The Lean relation-to-circuit generator

**Object and novelty:** one metaprogram that takes a relation and emits the constraint system, native witness/checking surface, and a theorem relating acceptance exactly to the relation. It finally makes “Lean-first” structural rather than motivational.

**Stands on:** `obend/Logic/CircuitDerive.lean`, `obend/Elab`, `obebuilder`’s anti-vacuity checks, and existing circuits in `obend` and `qsag`.

**Build clean:** a small relational/core AIR semantics, proof-producing elaboration, and generated wire bindings; delete the handwritten equivalent after byte or semantic comparison.

**After three days:** one existing range/lookup or hash circuit regenerated with its theorem and native interface, including a second independently generated circuit to show that the first was not a fixture.

**Machine checks:** member acceptance and nonmember refusal; generator theorem; cross-language golden bytes; planted omitted constraint; axiom audit.

**Refutation:** an emitted system accepts a nonmember, or a “generated” path still depends on the handwritten constraint definition it claims to replace.

### 6. A multilevel orbital-vehicle world

**Object and novelty:** a playable, physically serious vehicle simulator with translational and attitude dynamics, thrust, mass change, thermal and power state, component failure, and multiple validated approximation levels. It is the direct successor to the `coade-sim` requirements excavation, not a re-skin of it.

**Stands on:** `coade-sim/analysis/decompiled/{01_strategic_numerically_integrate,05_body_tick_motion,29_celestial_gravity,34_craft_inertia_tensor,35_radiator_steady_state,40_engine_delta_v}.c`, obend’s numerical and hardware work, and the reality kernel.

**Build clean:** dynamics and units, quaternion/frame discipline, force and torque provenance, adaptive validated integration, and explicit fidelity switching.

**After three days:** a two-body vehicle with thrust, attitude, mass flow, and thermal load; exact two-body reference cases; a real-time playable view; and one refined fixed-point or GPU trajectory.

**Machine checks:** conservation and analytic-orbit tests; enclosure checks; frame and unit mutations; replay determinism; comparison against decompiled formulas as historical evidence, not as ground truth.

**Refutation:** an analytic case outside its bound, a trajectory that changes meaning when fidelity changes, or an enclosure failure under a covered maneuver.

### 7. A certified geospatial world and map server

**Object and novelty:** exact robust geometry, rigorous map projection, authenticated spatial indexes, terrain computation, and interactive world authoring in one GIS/research engine.

**Stands on:** the reality kernel, the partial-view store, obend geometry, and the hardware compiler. There is no meaningful existing GIS corpus in the local workshop.

**Build clean:** spherical/ellipsoidal and projected models; exact predicates and explicit construction rounding; GEOS/PROJ interoperability; OGC data formats.

**After three days:** orientation and in-circle predicates with proofs; an OpenStreetMap extract loaded into a spatial index; a bounding-box answer carrying a non-omission proof; one projection with an error enclosure.

**Machine checks:** adversarial degenerate geometry; differential GEOS/PROJ cases; overlay validity; omitted-feature server mutation; projection enclosure checks.

**Refutation:** an invalid overlay from valid inputs, a reference coordinate outside its enclosure, or a map answer with an undetected omitted feature.

### 8. A building controller that can survive reality

**Object and novelty:** a verified hybrid controller and protocol gateway for actual HVAC sequences, running against established building emulators before any device is touched.

**Stands on:** the reality kernel, sig capabilities/outbox, obend hybrid and SOS/CBF work, and the world engine.

**Build clean:** Guideline 36 state semantics, disturbance and fault models, BACnet/Modbus parsing, FMI/BOPTEST adapters, and explicit comfort/energy metrics.

**After three days:** one air-handler/zone sequence with freeze protection and mutually exclusive heating/cooling proved, running against one real BOPTEST FMU through its control interface with a recorded weather trace.

**Machine checks:** invariant proof; weather/fault counterexample search; protocol fuzzing; comparison with the reference sequence’s energy and comfort results; external-write authorization.

**Refutation:** any forbidden state under a covered disturbance, a frame accepted differently by the reference parser, or comfort/energy claims that disappear on the reference emulator.

### 9. A verified CAD/FEM workbench

**Object and novelty:** a structure-preserving CAD and numerical-analysis environment where geometry, meshing, weak forms, solver convergence, and physical error are all inspectable and computable.

**Stands on:** `obend/Analysis/SimplicialFeecFem.lean`, `obend/Geometry/{CochainAndGauge,DeRhamHodgeComplex}.lean`, `obend/Hardware/GeometryCAM.lean`, the reality kernel, and the heterogeneous compiler.

**Build clean:** exact topology, robust constructions, weak-form/element generation, solver certificates, and external mesh/geometry formats.

**After three days:** a two-dimensional Poisson or elasticity problem on a simplicial mesh with a manufactured solution, an a posteriori error certificate, and exact mesh-validity checks.

**Machine checks:** residual and error identities; mesh orientation/degeneracy tests; convergence under refinement; comparison against an established FEM backend; planted wrong element map.

**Refutation:** the manufactured solution violates the claimed error bound, or an accepted mesh/element combination fails the stated weak-form assumptions.

### 10. Space operations: validated propagation and a conjunction referee

**Object and novelty:** a research-grade flight-dynamics environment plus a negotiation referee for operators who do not trust one another. It connects validated propagation to concrete avoidance maneuvers, not merely to a visualization.

**Stands on:** the vehicle world, reality kernel, sig/fn evidence and transport, and the existing Right of Way requirement recorded in `/private/tmp/claude-501/-Users-ember-dev-whatember/e411ead2-f0f6-4166-b02a-2a280ae78781/scratchpad/part-D-ideas.md`, row 26.

**Build clean:** time scales and frames; J2+ perturbations; event detection; uncertainty and covariance/enclosure distinctions; maneuver commitments; Orekit/SPICE/Horizons interoperability.

**After three days:** one public-object trajectory compared with a reference ephemeris, a validated two-body/J2 enclosure, and a two-party avoidance proposal checked by a deterministic referee.

**Machine checks:** enclosure containment; event-time tests; maneuver conservation and authorization; replay of public conjunction scenarios; unsafe-proposal mutation suite.

**Refutation:** a covered reference position outside its enclosure, an unsafe maneuver accepted, or a collision claim whose uncertainty assumptions disappear from the receipt.

### 11. The deterministic multiverse and crash-reality laboratory

**Object and novelty:** one exploration engine spanning language-level schedules, distributed faults, numerical variation, storage reordering, device faults, and real-runner observations. It turns rare failures into small, inspectable counterfactual worlds.

**Stands on:** `sig-sim`, sig’s live snapshots, obend `Vault/FsDurability.lean`, and the local FoundationDB/Antithesis/PACE/CTRL/CuttleFS/LazyFS corpus.

**Build clean:** domain-separated choice tapes; safety and liveness predicates; non-vacuity measurement; real filesystem/device adapters; explicit differences between simulated and observed faults.

**After three days:** one sig world run under schedule, network, and storage faults, with a minimized replay cut and a real crash/restart observation linked to the same claim.

**Machine checks:** coverage and witness goals; corruption and non-linear tear schedules; cross-host replay; refusal when a required fault model or observation is unavailable.

**Refutation:** a reported reproduction that does not reproduce, a property never exercised but reported green, or a real crash trace outside the simulator’s claimed model.

### 12. The bit-exact RTS and strategic-agent laboratory

**Object and novelty:** a deterministic strategy-game engine that is simultaneously a binary-compatibility project, a counterfactual debugger, and a serious agent research environment.

**Stands on:** `don`’s existing binary-oracle work, `defcon-table`, `resequence-rs`, the world engine, and the heterogeneous compiler.

**Build clean:** canonical simulation arithmetic and ordering; complete replay and desync localization; stable public observation/action protocols; no privileged agent state hidden from the evaluator.

**After three days:** a longer real `don` replay with first-divergence proof, one scripted scenario with a measurable strategic objective, and two model families playing through the same harness.

**Machine checks:** state-channel equality; full-match replay as the program matures; fixed-seed paired agent evaluation; replay under candidate engine changes.

**Refutation:** an unexplained divergent frame, an agent result that cannot be replayed, or a claimed strategic improvement that vanishes under paired seeds.

### 13. The persistent MUD and agent economy

**Object and novelty:** a durable social world with production, trade, land or workspace rights, institutions, and mixed human/agent inhabitants. This is the first full test of whether the platform supports a society rather than a fleet.

**Stands on:** `allgame`, `delvetalk2`, `spween`, obend ledger/seat/mandate models, the play symposium, and the world engine.

**Build clean:** conserved currencies and goods; non-transferable reputation; attention budgets; persistent resident identity; explicit retirement and succession; real production recipes rather than decorative chat.

**After three days:** several residents and two human visitors share one world, make and trade goods, commission work, survive restart, and retain a public replayable history.

**Machine checks:** conservation; authorization and revocation; sleep/attention policy; persistence and migration; anti-collusion and anti-farming scenario tests.

**Refutation:** value created outside a mint/production rule, a resident losing its obligations on restart, or agents optimizing a score while producing no world value.

### 14. The verified network orb and constant-rate private ordering fabric

**Object and novelty:** a high-performance verified dataplane combined with fixed-rate cover channels, erasure/fountain dissemination, and ordered consensus messages. It explores privacy and ordering as one system rather than separate network and blockchain stacks.

**Stands on:** `DreggNet`, `drorb`, `fn`, obend Pancake/Simplex/CapTP models, and the world engine.

**Build clean:** a precise channel and threat model; consensus safety and liveness assumptions; padding/cell schedule; queueing and bandwidth bounds; a real packet path.

**After three days:** three simulated nodes exchanging fixed-size fixed-rate cells with an ordered committed log, a proof of agreement under the stated fault model, and a measured passive-observer baseline.

**Machine checks:** agreement proof; fault and partition search; delivery and conservation invariants; traffic-analysis evaluation; packet-loss and backpressure measurements.

**Refutation:** two conflicting committed logs under covered faults, an observer attack beating the stated advantage bound, or a timing side channel omitted from the model.

### 15. Proof-carrying inference for agents and residents

**Object and novelty:** model identity, exact or bounded inference, commit-then-audit, and proof-carrying agent turns integrated into the world’s authority system. An agent’s model and tools become part of the claim, not invisible provider state.

**Stands on:** `zkml-research`’s model identity and Qwen audit work, `qsag`, obend’s `ProvenZkmlGate`, and sig run/evidence records.

**Build clean:** one composed soundness bound; weight/quantization provenance; calibrated approximate-inference claims; audit sampling that cannot fail open silently.

**After three days:** one small model or model slice served through sig with a complete identity receipt, a sampled recompute or proof observation, and an explicit bound for the covered inference relation.

**Machine checks:** weight/tokenizer/prompt/tool mutation; receipt verification; fail-open timeout test; independent recompute; theorem audit of the composed bound.

**Refutation:** altered weights or tools accepted under the same identity, an audit that silently stops, or a composed probability claim contradicted by its own components.

### 16. The self-evolving, proof-transporting compiler

**Object and novelty:** a compiler and proof environment that transports declarations across representation changes and can replace an active pass only after the running system checks the new pass’s claim.

**Stands on:** `svenvs`, `live-image-ml`, `lean-transport`, `obend/Repair`, `obend/Judge/Genealogy.lean`, and obend’s specialization work.

**Build clean:** operational semantics shared with the running artifact; proof transport over actual edits; explicit trust genealogy; no proof of an unused replacement semantics.

**After three days:** one real representation change carried through a Lean subtree, plus one compiler pass replaced in a running harness with an unsound alternative refused.

**Machine checks:** declaration-by-declaration semantic diff; closed/repaired/residual census; runtime accept-path observation; planted unsound pass; rollback with live state.

**Refutation:** a repaired declaration whose meaning changed silently, or an active pass admitted without the theorem its own runtime contract requires.

### 17. Computational fabrication with a safety referee

**Object and novelty:** an interactive design and manufacturing system for machining and additive fabrication where geometry, toolpaths, machine constraints, and production evidence are linked. No physical actuation occurs until separately authorized.

**Stands on:** the CAD/FEM workbench, `obend/Hardware/GeometryCAM.lean`, `obend/Apps/FidgetCam*`, and sig’s irreversible-effect outbox.

**Build clean:** exact solid and swept-volume semantics; machine kinematics; tolerances; RS-274/STL interoperability; collision and gouge certificates; simulation before hardware.

**After three days:** one nontrivial part compiled to G-code or an additive path with a checked no-gouge/no-collision certificate and a replayable machine simulation.

**Machine checks:** independent geometric intersection; tool-axis and machine-limit mutations; file-format differential tests; authorization gate before any external write.

**Refutation:** a simulator finds a covered collision or gouge, or a transformed artifact no longer matches the certificate’s geometry.

### 18. A robotics and actuation digital twin

**Object and novelty:** a verified control environment for arms, mobile robots, and infrastructure actuators, with hybrid contact dynamics, safety envelopes, and capability-bound commands.

**Stands on:** the reality kernel, building controller, heterogeneous compiler, and obend’s physical-envelope and outbox models.

**Build clean:** dynamics/contact model; real-time scheduling; sensor uncertainty; watchdog and fail-safe semantics; simulator-to-device boundary.

**After three days:** a two-link arm or mobile robot following a path while maintaining a proved obstacle/torque envelope under a sampled disturbance and sensor-delay model.

**Machine checks:** reachability and invariant checks; event/contact counterexamples; deadline misses; stale or unauthorized command refusal; hardware-in-the-loop evidence clearly labeled when absent.

**Refutation:** a covered disturbance drives the system outside its envelope, or a late command is treated as if it were fresh.

### 19. An honest multiphysics reactor sandbox

**Object and novelty:** a neutron-transport and thermal sandbox built from real cross-section data and published benchmarks, with numerical uncertainty and model error exposed instead of hidden behind a game UI.

**Stands on:** the reality kernel, CAD/FEM workbench, GPU compiler, and the requirements recorded for `plymouth-rock` and `buckeye` in `part-D-ideas.md`, row 23.

**Build clean:** evaluated nuclear-data ingestion; geometry and material semantics; Monte Carlo estimator statistics; thermal coupling; uncertainty propagation.

**After three days:** one simplified but real transport case and one thermal case compared with an open benchmark, with confidence intervals and numerical discretization reported separately.

**Machine checks:** particle and energy conservation; estimator convergence; geometry mutations; benchmark replay; uncertainty accounting.

**Refutation:** a published benchmark falls outside the claimed statistical/numerical envelope, or an unmodeled physical effect is silently absorbed into a fitted parameter.

### 20. Embodied connectome evolution

**Object and novelty:** a coevolving world in which bodies, environments, and connectome-initialized controllers diversify under selection, with every sensorimotor path visible and ablatable.

**Stands on:** `chreatures`, the world engine, the compiler, and the multiverse laboratory. The requirement and no-bypass rule are recorded in `part-D-ideas.md`, row 13.

**Build clean:** deterministic population and lineage records; body/environment variation; neural and non-neural ablations; reproducible selection metrics.

**After three days:** a small population with inherited structural variation, one selection task, complete lineage replay, and shuffled-connectome and direct-sensorimotor controls.

**Machine checks:** no-bypass static/dynamic audit; seeded replication; population divergence measurements; paired ablation evaluation.

**Refutation:** a shuffled connectome performs as well under the full evaluation, or a claimed evolved capability cannot be replayed from its lineage and seed.

### 21. The certified scientific-surrogate laboratory

**Object and novelty:** a workbench for replacing expensive solvers with reduced-order or neural surrogates without losing track of coverage, error, calibration, and when the expensive solver must resume.

**Stands on:** the reality kernel, domain simulators, hardware compiler, and the scientific-ML literature above.

**Build clean:** surrogate/solver refinement protocol; domain coverage and active learning; uncertainty calibration; counterexample return path; no universal accuracy claim from a test average.

**After three days:** one PDE or vehicle surrogate that returns a bound and domain status, automatically escalates uncovered inputs, and is compared with the full solver on held-out and adversarial cases.

**Machine checks:** held-out coverage; calibration and enclosure tests; out-of-domain detection; proof that escalation preserves the system’s outer contract.

**Refutation:** an input inside the claimed domain exceeds the bound without escalation, or the surrogate’s average advantage disappears when certification and fallback costs are counted.

### 22. A planetary fluid, terrain, and climate laboratory

**Object and novelty:** a multiscale environment for terrain hydrology, shallow-water flow, atmospheric boundary cases, and eventually coupled climate-process models, using real elevation and forcing data.

**Stands on:** the GIS kernel, vehicle dynamics, obend’s shallow-water and hyperbolic solver catalog, the FEM workbench, and GPU compilation.

**Build clean:** terrain data semantics; mass and energy conservation; wetting/drying and event handling; stable time integration; real terrain and meteorological data adapters.

**After three days:** a GPU shallow-water simulation over a real elevation tile with exact mass accounting, a reference-case comparison, and an interactive flood/front view.

**Machine checks:** conservation; lake-at-rest and analytic solutions; refinement convergence; terrain-projection errors; cross-backend agreement.

**Refutation:** mass leaks under a covered boundary condition, lake-at-rest fails, or a real-data transformation invalidates the model’s coordinates.

### 23. A building-to-grid energy and thermal orchestrator

**Object and novelty:** several buildings, storage, generation, and controllable loads composed into a microgrid with certified safety, conserved value, and verifiable demand response.

**Stands on:** the building controller, MUD economy, hybrid control stack, and external BOPTEST/FMI models.

**Build clean:** electrical and thermal constraints; battery and inverter limits; market versus physical authority; pricing and settlement evidence; disturbance scenarios.

**After three days:** one building, one battery, and one solar source under a controller that respects thermal and electrical envelopes while executing a measured demand-response event.

**Machine checks:** power balance; state-of-charge bounds; comfort constraints; settlement conservation; network loss/delay and unauthorized dispatch tests.

**Refutation:** a feasible-looking dispatch violates a physical limit, or a market settlement pays for an outcome the measured plant did not deliver.

### 24. Active structures and programmable materials

**Object and novelty:** a computational design environment for morphing trusses, shape-memory or electroactive components, adaptive façades, and other structures whose geometry and control co-evolve.

**Stands on:** CAD/FEM, robotics, building control, and the heterogeneous compiler. This opens a science-fiction engineering pathway without requiring imaginary physics.

**Build clean:** material constitutive models and uncertainties; geometry-changing topology; stability and fatigue criteria; actuation energy and fault models.

**After three days:** one morphing truss or adaptive façade optimized under a stated load and actuation model, with certified safe configurations and a refusal region where the model is unsupported.

**Machine checks:** static and dynamic stability; actuator-fault cases; geometry/topology invariants; external solver comparison; safe-configuration enforcement.

**Refutation:** an admitted configuration violates a load or stability bound, or a topology change leaves the proof referring to the old structure.

### 25. Robigalia: a bootable, migratable capability appliance

**Object and novelty:** a small seL4/Microkit-based world appliance with real networking, persistent object state, and process migration under explicit capabilities. It supplies a hardware-rooted deployment target for the world engine.

**Stands on:** `breadstuffs`’s seL4 history, `obend/OS`, `obend/Lower/Pancake`, `live-image-ml`, `DreggNet`, and the live-object store. Dossier 29 records that the old host-side verifier was deleted; that is a requirement to rebuild cleanly, not a reason to cite it as present.

**Build clean:** current Microkit image and device model; explicit verified/unverified components; checkpoint format; migration and revocation protocol.

**After three days:** one image boots in QEMU, two protection domains exchange a live object, and one computation is checkpointed and resumed on a second instance with its authority intact.

**Machine checks:** boot and protocol traces; capability attenuation; corrupt checkpoint refusal; interrupted migration; device and SMMU configuration checks.

**Refutation:** migrated code runs with more authority than its checkpoint grants, or an interrupted migration leaves two independently authoritative writers.

### 26. A quantum graph, control, and error-correction laboratory

**Object and novelty:** a verified toolkit for graph states, stabilizer systems, quantum-control pulses, noise models, and decoder experiments, linked to `graphplay` rather than started as an isolated quantum demo.

**Stands on:** `graphplay`, obend’s hypergraph and symmetry work, the reality kernel, and accelerator compilation.

**Build clean:** finite-dimensional semantics; complex-number and numerical conventions; noise and sampling models; syndrome and decoder certificates; clear separation between simulation and hardware claims.

**After three days:** one small stabilizer code with exact syndrome checks, a noise sweep, one decoder with a checked correctness property on its covered error class, and a reproducible performance baseline.

**Machine checks:** linear-algebra and stabilizer identities; syndrome mutation; decoder refusal outside its covered class; cross-backend numeric agreement.

**Refutation:** a covered correctable error is decoded incorrectly, or a noise/threshold claim changes when its sampling assumptions are exposed.

### 27. Extreme propulsion and megastructure engineering

**Object and novelty:** a serious computational laboratory for solar sails, beamed propulsion, tethers, rotating structures, and large orbital assemblies—the science-fiction pathways for which there is no local starting point.

**Stands on:** the orbital vehicle world, CAD/FEM, thermal and materials models, space-operations referee, and heterogeneous computing.

**Build clean:** radiation pressure and thermal coupling; flexible-body and tether dynamics; material envelopes; attitude/control interaction; staged fidelity and published-model comparison.

**After three days:** one solar-sail or tethered vehicle with coupled orbit, attitude, and thermal behavior, checked against an analytic or published reference case and enclosed under a stated model.

**Machine checks:** momentum and energy accounting; stability and thermal limits; model-refinement comparison; unsafe maneuver refusal.

**Refutation:** the coupled model misses a reference behavior, violates its own energy/material limits, or claims a regime where its constitutive model is invalid.

## 6. How they compose

### 6.1 Which of these are one system

Most of the twenty-seven are applications or research programs of four shared systems.

**A. The reality and compilation system:** projects 1, 3, 5, 9, and 21 form one toolchain. The reality kernel defines claims and refinement; the compiler produces fast artifacts; the circuit generator handles constraint systems; CAD/FEM supplies a first deep mathematical consumer; the surrogate laboratory explores adaptive approximation.

**B. The live-world and execution system:** projects 2, 4, 11, and 25 form one runtime. The world engine owns transitions and participants; the object store owns durable state and migration; the multiverse laboratory owns counterfactual and fault execution; Robigalia supplies a small, strongly isolated deployment target.

**C. The inhabited application family:** projects 6–8, 10, 12–14, 17–20, and 22–27 are domain packs over A+B. They should share geometry, control, evidence, protocols, UI, and agents, but not pretend to share one equation.

**D. The scientific-agent program:** projects 12–16 use the same worlds to study strategy, society, inference, and self-modification. They are not separate from the applications; agents should work in the same vehicle, map, building, and fabrication worlds as people.

This composition is the anti-fragmentation rule: a new domain adds models, reference data, instruments, and scenario packs—not another interval library, credential format, event log, and renderer.

### 6.2 The shared kernel

The shared kernel is a small set of exact interfaces:

```text
WorldCut       = immutable state + causal sequence + artifact roots + support pins
Transition     = relation + admitted intents + next state + observations + evidence
Claim          = referent + domain + units + contract + approximation + trust basis
Refinement     = relation + defect/uncertainty algebra + validity + composition rules
Artifact       = source/IR/backend/machine digests + certificate route + observations
Capability     = principal + permitted object/action + constraints + revocation lineage
View           = observer + visible objects + non-omission/declassification contract
Effect         = prepared action + authorization + idempotent delivery + reconciliation
Experiment     = world cut + input/fault tape + candidate artifacts + measured outcome
```

A simulation, a controller, and a coding agent all use this same vocabulary. A theorem says something about a transition; a certificate supports a claim; a view discloses part of a world; an effect changes something outside it; an experiment can refute any of them.

### 6.3 What lives in obend, sig, and something new

**In obend:** mathematical mechanisms and selected proofs; `Judge`, `Refines`, numerical error tubes, hardware models, partial-view semantics, upgrade relations, and open-object research. Obend should become easier to consume as a specification and proof source. It should not be required on the production hot path.

**In sig:** principals, workspaces, conversations, wishes and claims, runs, capabilities, visibility, world cuts, live collaboration, policy programs, external effects, and user/agent interfaces. Sig is the world server and social/execution fabric, not the owner of real analysis.

**In one new foundation:** the reality library, native numerical execution, typed kernel IR, backend validators, certificate formats, and shared domain models. This is not a mandate for a monorepo containing all science. It is a deliberate home for interfaces that currently have none. External systems such as BOPTEST, GEOS, Orekit, Modelica, CakeML, and vendor toolchains remain external and are connected through explicit adapters.

**In existing specialist repositories:** qsag, zkml-research, fn, cv, spice-smt-bench, don, chreatures, and others keep their deep expertise. The new architecture should consume their artifacts and evidence instead of assimilating their names.

### 6.4 The first composition sequence

The first wave should have four shared fronts, each small enough to integrate and large enough to matter:

1. reality kernel + one validated numerical vertical slice;
2. world engine + paged store + two real participants;
3. compiler + one native/AMD artifact;
4. circuit generator + one existing circuit regenerated.

Immediately after that, run three domain vertical slices in parallel: vehicle, GIS, and building. They will force the shared interfaces to become general. The next wave adds the multiverse laboratory, CAD/FEM, and the MUD. The remaining fronts then have somewhere real to land.

This is compatible with ember multiplexing across many projects, but not with every project inventing its own foundations. The scarce central role is maintaining the shared semantics while agents build outward.

## 7. Disagreements

### 7.1 With the coordinator’s campaign

The campaign is not too ambitious; it is **too disconnected**. Its individual gates are mostly reasonable, but its structure allocates separate repositories to what should be shared mechanisms. It also turns repository-reported status into scheduling input without a fresh build, while containing mutually incompatible source claims. The right correction is not fewer projects. It is fewer foundations and much larger compositions.

The campaign’s “one gate per project” is also too weak for the tower. A real project needs a claim matrix: mathematical statement, production accept path, real artifact, external reference, and known limitations. One green gate can hide every other rung.

### 7.2 With the existing sig documents

The sig literature oscillates between “wire every speculative feature immediately” and “delete every mechanism that has not proved product value.” Both are wrong for this program. Some mechanisms belong in the product spine; others belong in a research workbench with honest claims. A deterministic world engine is central. A customer-facing full-stack DSL is not. Matrix federation, custom runtimes, and deep numerical semantics should be decided by actual requirements rather than by the latest purge.

The documents also repeatedly turn mutation checks into universal theater or universal vindication. Keep mutation testing as one narrow sensitivity instrument. Do not display it as proof of specification adequacy, and do not remove it merely because earlier uses were theatrical.

Finally, cross-family review is not independent proof. Different models can share the same bad premise, and prose consensus cannot outrank a reproducible counterexample. The architecture already knows this; the execution process should act on it.

### 7.3 With obend’s current direction

Obend’s mathematical breadth is real, but breadth has repeatedly outrun production connection. The answer is not to keep adding apexes. It is to choose a small number of full towers whose accept decisions consume the proved statement and whose artifacts run outside Lean.

The insistence on eliminating every nonconstructive axiom is also not inherently the right objective. The objective is explicit trust and executable meaning. Classical logic in a mathematical proof is different from untrusted compiled computation; conflating them makes the census less informative, not more rigorous.

Obend’s custom numerical foundation should not be protected out of loyalty. Mathlib, LeanCert, Isabelle, Coq, and the validated-numerics ecosystem contain too much relevant work. Port what is good, connect what is external, and stop building a parallel universe by default.

### 7.4 With ember, in a few precise places

**“Physically plausible” is not a sufficient target.** A simulator can look plausible and be wrong. The target should be explicit model coverage, quantitative error, external validation, and visible refutation. The later demand for rigorous grounding already points this way; I would make that the requirement from the first line.

**Rate and parallelism do not remove integration physics.** A person and swarms can cover astonishing ground in days, but a shared proof interface or numerical model cannot be designed independently by twelve lanes without becoming twelve models. Keep the center sequential and the periphery wide.

**Games are the carrier, but play is not measurement.** A beautiful world can still be scientifically empty. Every game needs external references, counterexample search, and room for un-scored behavior. Do not let scores, currencies, or performance targets eat the substance.

**“Verified” should not imply uniform maximal assurance.** A proof-producing compiler, a device measurement, and an agent attestation answer different questions. The system should make their differences visible rather than chasing one badge.

**Do not overcorrect against engineering approximations.** Approximation is not the enemy. Untracked approximation is. Reduced-order models, fixed point, quantized inference, statistical estimators, and neural surrogates are all legitimate when their domain and error semantics are explicit.

### 7.5 The disagreement that matters most

The existing documents often ask whether to preserve or discard an artifact. The better question is: **what observation could change my mind about the claim?**

That question cuts across every repository and every project. It selects the theorem to prove, the test to run, the machine to use, the literature to read, and the thing to build next. It also supplies the final architectural rule:

> Every object in this world should carry enough meaning, evidence, and executable connection that another participant can independently discover that it is wrong—and then fork the world to build something better.
