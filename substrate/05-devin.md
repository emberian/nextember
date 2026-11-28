# 05-devin — What do all of these need? (round two)

Reading basis: 01, 03, 04, 11, 12 read in full; 14 read in full to entry 17 and through the coordinator's
entry-level notes after that; 15 read in the entries the coordinator did not transcribe plus its full
heading/pitch text; 22–25 and 35 through the coordinator's heading index and spot checks (the Kimi files
are formulaic — every crack is "an obend dialect with X, proved in Lean, lowered to GPU and RTL" — and 35
is covered by its 60 headings). The obend autopsy, AMBITION.md, NEXT-MATHEMATICA.md, PHYSICAL.md, the
three-steps-ahead substrate note, the dregg/cv archaeology, the whatember map and the fn README were read
from source. Where I lean on the coordinator's transcription rather than my own reading I say so in-line.

Total finds: ~865 by the catalogues' own counts (65+102+65+72+70+75+70+67+60+70+62+60+12-line stub that
lists only its brief). I treat overlapping duplicates (OGAS ×3, khipu ×2, Utility Fog ×3, Setun ×2,
self-reproducing constructors ×4, Nomic ×2, gevulot ×1 but echoed everywhere) as separate demands on the
same machinery.

---

## 1. The census

I went through the finds and asked of each: what object has to exist before this can be attempted?
Not "a GPU" or "agents" — the actual machinery. The count below is finds, not catalogues.

### The demand table

| # | Machinery | Finds (approx.) | Representative finds |
|---|-----------|-----------------|----------------------|
| M1 | **A referee that returns either a separating experiment or a certificate of indistinguishability.** Given two candidate worlds/models/histories and a declared instrument class, produce (a) the observation/intervention that distinguishes them, (b) a proof no admissible observation does, or (c) an undecided verdict with the budget spent. | ~140 | 03:1,6,14,16,29,33,34,35,36,37,45,46,50,53,55,62,66,73,78,98,100; 11:6,20,24,33,34,37,41,45,47,52,58,65,66; 12:11,15,18,20,30,37,42,51,52,54,61,65,69; 14:15,32,45,47,49,50,51,52,53,55,61,64,69; 15:30,37,46,69; 04:35,53,54 |
| M2 | **A bit-exact replayable world.** A step function that replays bit-identically, forks at any tick, and whose state is the fold of an append-only log — so "the same events under a different rule/observer/schedule" is an executable request. | ~95 | 03:2,3,7,8,13,40,44,46,47,48,49,51,56,66,67,68,70,71,75,77,81,84,87,90,95,97; 11:3,4,16,29,40,49,55,60,68,70,72; 12:9,16,17,29,33,38,40,58,61; 14:5,7,11,18,58; 15:7,8,23,27,34,44,48,55,60,70; 04:1,16,22,27,29; 01:16,45,58 |
| M3 | **A per-observer epistemic record.** For each inhabitant, a replayable cone of what it could have known and when — private observations, testimony received, inferences permitted — queryable independently of the omniscient log. | ~55 | 03:7,48,60,66,75,84,87,89,91,97; 11:1,6,49,62,66; 12:16,40,41,61; 14:11,32,50; 15:6,8,13,14,17,24,33,34,36,40,46,63,67; 04:15,22; 01:30 |
| M4 | **Laws stated once, run on every substrate.** A law/rule/physical model written as a Lean term that lowers to GPU kernels, RTL/FPGA, and a checker, with the semantic relation between the lowerings proved. | ~65 | 03:9,10,15,17,19,25,26,28,38,39,41,42,51,64,72,77; 11:9,22,50,51,52,65; 12:3,14,21,24,33,34,57; 14:1,4,5,10,24; 04:1,4,7,8,9,10,24; 01:6,41,49,59,64; 22:5,11,12,18,33; 23:41,46,47,49; 24:28,31; 25:5,21,50,58 |
| M5 | **A proposer–disposer separation.** Untrusted search (GPU search, SAT/CAS/solver output, swarm labor) produces candidates and witnesses; a small total checker in the kernel disposes. The asymmetry — expensive to find, cheap to check — is the labour model. | ~75 | essentially all of 04 Part II (36–65); 03:9,15,18,23,32,38,40,53,55,58,73; 11:22,41,47,51,53,57,64,67,71; 12:23,25,30,35,49,65,67; 14:24,34,61; 01:11,37,38,50,62 |
| M6 | **Delay-tolerant, forkable history.** Replicas partition, evolve independently, and later meet; merges are semantics, not timestamps. Includes "the archive that survives its medium" and "the branch that may close its vote." | ~45 | 03:2,70,75,81,82,84,87,95,97; 11:12,13,14,19,29,70; 12:10,16,33,55; 14:11,45; 15:10,44,49,60,70; 01:7,17,26,52,61; 23:26,52,54 |
| M7 | **Bodies with different senses in one world.** Inhabitants whose observation channels differ by construction (different sensors, bodies, clocks, bandwidth), such that "what can this body know" is a physical fact of the simulation. | ~45 | 03:12,29,31,54,55,59,63,74,94; 11:31,35,46,48,61,63; 12:1,19,25,27,39,45,49,51,52,57,60; 14:16,33,38,39,54,74; 15:38,39,48,56; 04:16,29,30,60; 22:15,64; 24:33,64; 23:22,60 |
| M8 | **Inversion machinery.** Generative forward models you can run backward: inverse graphics, inverse physics, preimage/posterior computation, inverse design ("generate the world that would leave this trace"). | ~45 | 03:1,14,15,16,21,33,34,35,36,37,45,88; 11:25,31,33,34,44,46,62; 12:6,23,24,34,44,47,48,50,66; 14:13,14,15,45,46,47,48,49,50,51,53,55,61; 15:37,46; 04:5,35; 22:27,45,62; 24:46,61 |
| M9 | **Invented-notation machinery.** The substrate inside which a community can invent a glyph, a verb, a rite, an institution — give it executable semantics — and transmit it to a stranger whose tools differ. | ~40 | 03:5,43,54,57,62,65,76,79,85; 11:5,8,20,31,39,43,44,51,57,63,71; 12:19,26,27,49,50,63,68; 14:12,43,56,57,59; 15:1,2,5,9,26,45,48,64; 04:32,57; 01:3,29,65 |
| M10 | **Cultural transmission as the test.** Multi-generation lineages where skills, institutions, meanings must survive succession — the outcome is measured by what a *descendant* can do, not what the founder stored. | ~35 | 03:3,29,30,36,61,62,74,76,79,80,90; 11:7,15,48,63; 12:11,17,25,36,63; 14:35,37,57; 15:25,33,40,44,61,64,66; 04:16,17,35; 23:13,16 |
| M11 | **Institutions as executable mechanisms.** Ministries, markets, treaties, journals, courts, wills — rules plus per-participant knowledge plus deviation payoffs, run as games with a reconciler. | ~30 | 03:7,8,48,73,81,83,86,91,96,97,102; 11:30,42,49,70; 12:13,16,33,38,40; 14:11,30,75; 15:8,11,24,31,32,36,51,62,64; 04:31; 23:23,24,25,28,29,40; 25:27,29,62 |
| M12 | **Open-ended artificial chemistry/evolution.** A substrate in which heredity, variation and selection are emergent, not scripted — and where "did anything new get invented" is itself a measurable event. | ~25 | 03:13,46,47,49,51,69,77; 11:17,30,52,65; 12:2,4,12,38,53; 14:21,30; 04:1,4,27,28,29; 22:6,12,13,14,51; 23:51; 25:6 |
| M13 | **Formalization campaigns with certificates.** Whole literatures, problem lists, scripts and corpses of mathematics made machine-checkable, each entry a theorem or a located gap. | ~50 | all of 04:36–65; 03:18,19,22,23; 11:16,47,58; 12:65,67; 22:42,43; 24:63; and ~40 of the Kimi finds whose "crack" is a Lean development |
| M14 | **Certified numerics.** Interval/Taylor-model enclosures, exact rational arithmetic, certified residual/error bounds for continuous and physical claims. | ~30 | 03:9,15,16,19,21,23,25,26,28,38,41,42,45,78,88; 11:21,33; 12:21,35,43,65; 14:4,19,24,67; 04:3,5,6,7,8,9,24,26; 22:33 |
| M15 | **Exotic-spacetime substrate.** Non-Euclidean, higher-dimensional, relativistic, signature-switched, causal-anomaly worlds where geometry and simultaneity are laws, not renderer settings. | ~25 | 03:25,26,27,30,53,66,95,100; 11:18,51; 12:11,16,20,21,57,59,60,70; 14:18,19,27,33,69,70; 15:30,47; 04:3; 24:17,27,28,29,31,45; 25:50,54 |
| M16 | **Cryptographic observation contracts.** Perception, memory, testimony and proof negotiated cryptographically: gevulot, sealed auctions, mental poker worlds, PIR notebooks, threshold estates. | ~25 | 03:89,96,97,98,99,100; 11:61,66; 12:61; 04:15,22; 23:24,25,26,27,28,29; 25:29,38 |
| M17 | **Archaeology of dead media.** Executable critical editions: fragment joining, palimpsest reading, undeciphered-script hypothesis elimination, netlists from die photos, source from binaries — each with provenance to the raw evidence. | ~20 | 03:79,82,87,101; 11:31; 12:23,45,46,47,48,60; 14:55,60,61,62; 15:44,58,69; 04:14,52,53,54,55,56,59 |
| M18 | **Managed time / retrocausality.** The past is editable data: retroactive edits, alternate causal histories, skip-ahead compaction, playable backward replay. | ~15 | 03:48,70,75,84; 11:3,4,16,34,55,68; 12:9,16; 15:11,18,34; 01:16,58 |
| M19 | **Composition/translation between theories.** Dictionaries, functors, interpretations between mutually alien ontologies, with checked transport of theorems and named failure loci. | ~20 | 03:56,57,62; 11:26,37,53,56,64,65,68; 12:8,30,44; 14:34,44,63; 15:2,13,17,49; 01:29,42,50; 04:12,64 |
| M20 | **Physical simulation fleets.** Fluid/structure/N-body/climate/MD/geophysics solvers at population scale, deterministic enough to be controls for each other. | ~35 | 03:25,28,38,40,41,43,72,78,93; 11:35,36,40; 12:1,2,5,7,15,24,43,53,57; 14:1,2,3,4,9,10,19,20,27,36,38,39,40,41,42; 04:6,7,8,9,21,25,26,33,34; 22:26,36,49,53,54,55,62; 23:39; 24:5,6,10,12,13 |

### What almost nothing needs

- **Real-world actuation and noisy sensors.** Counted: bee choice station (12:1), volumetric printer
  (12:6), sealed jars (04:34), a physical crochet hook (12:49), hobby-servo bush robot (04:25), an
  educational interferometer (12:54), the DNA-tile handoff (04:4), actual FPGA boards (12:53),
  a tank trial (14:1). ~9 finds of ~865. The hunts stayed almost entirely inside simulation.
- **Live inter-network deployment.** A handful (03:95, 12:55, 23:27, 04:22) — nothing needs the open
  internet; nearly everything is single-machine or simulated-partition.
- **A new programming language *as such*.** Even the LtU catalogue's finds mostly need a *substrate*,
  not a syntax — see §6.
- **Proofs about the real world.** Almost every checkable claim is about a world we built. Sealed
  ground truth (M1's hidden answer) is always available because we generated the world. The finds
  that touch actual ground truth — real Earthshine, real IceCube data, real light curves, the
  connectome, real board tolerances — are a small minority (~15) and are where the design is hardest.
- **Consensus/global agreement.** ~6 finds want Byzantine agreement; ~40 want the opposite —
  durable disagreement without a merger.

Two honest caveats on the counts. First, my M1/M2/M3 tags are correlated: astra's house format puts a
referee and a replay in nearly every entry, so the top of the table partly measures the hunters' style,
not just the finds' needs — see objection 2 in §5. Second, even discounting that, M1 is the real signal:
every catalogue independently reinvented "the instrument names what it cannot tell apart."

---

## 2. The shapes

### Pieces that are really one piece

**(a) The referee, the separating-experiment synthesizer, and the counterexample finder are one
object.** Call it a **Discriminator**: given a space of worlds W, an instrument class I, and a
query ("does A differ from B observably under I?"), it returns `Separating experiment e`,
`Indistinguishable certificate`, or `Budget-exhausted`. The Aspen Moviemap two-scene referee (03:1),
the interpreter-behavior discriminator (11:68, 15:2), the gait museum (12:51), the acoustic twins
(14:52), Euclid's counter-diagram (11:47), the mystery-without-a-reader (11:66), and the
verification-game level trial (11:45) are all instances. Its structure is literally the *dual* of
obend's `Judge` class: `Judge` checks `Meaning obj cert`; the Discriminator checks
`∀ cert, Meaning_A obs cert ↔ Meaning_B obs cert` over an instrument family — or finds the `obs` that
breaks it. Data structure: a pair of candidate models + declared observation kernel + instrument
budget + three-valued verdict. Owner: whoever generated the hidden world (sealed ground truth).
Cost: separating experiments are search (NP-ish in general, easy in the game-sized instances the
finds actually pose); the indistinguishability certificate is the hard direction and should only be
claimed for bounded instrument classes. Failure mode: a "certificate" over an instrument class the
players can silently exceed (an instrument that reads the implementation, not the world).

**(b) Replay, forking, and per-observer epistemic projection are one substrate at three depths.**
A world = fold(log). Fork = shared prefix. Observer view = a *projection* of the log with
provenance — which is exactly obend's `Form.peval` residual membrane applied to histories rather
than vault fields, and fn's model of durable turns with distinct `accepted/refused/uncertain`. The
epistemic record (M3) is not a third thing: it is the pair (log, per-observer projection law +
non-omission argument). Where catalogues differ: astra wants "what could this inhabitant have known"
(03:84); the cryptographic finds want "prove you could not have known" (11:66, 03:98). Same
projection, opposite direction of claim — one needs completeness (nothing knowable was hidden),
the other soundness (nothing hidden was leaked).

**(c) The world-compiler, the law-lowerer, and don's binary oracle are one pipeline seen from three
ends.** "State laws once, lower to GPU/RTL/checker" (M4) is obend's Leaf→HVM→{WGSL, RTL, CakeML}
path. "Same transition function on two engines" is don's differential replay. "Does the fast
version still mean the slow one" is `rtl_eq_gpu`/`certifyDump_sound`. The catalogue pattern
"GPU proposes, Lean disposes" is this pipeline with the two ends staffed differently.

**(d) Invented-notation (M9), custom-house translation (M19), and cultural transmission (M10) are
one mechanism: the portable meaning.** A guild invents a verb (11:43), a population invents a glyph
(03:5), a community invents a test standard (15:3), a stranger must reproduce the effect (12:25).
The object in every case is a *semantics package*: a procedure + its evidence + the minimal
vocabulary it depends on. Its test is always the same: a recipient with different tools reproduces
the behavior on held-out cases. That is a `Slot` — a named intention whose supports are explicit —
plus a transmission experiment.

**(e) Open-ended evolution (M12) and the ecology of software (01:4) are the same ask:** a world
whose fitness landscape is its own physics, with instrumentation to *detect* novelty (a new
mechanism, a new level of selection) rather than merely count it. 03:13's metasystem-transition
detector and 04:27's mechanism census are the same instrument pointed at the same soup.

### Pieces that look alike and are not

- **"Replay" vs "branching time" vs "counterfactual."** fn/obend replay is deterministic fold of an
  actual log. resequence-rs is possible-worlds: many branches, some later pruned by evidence.
  VMλ-style hypothetical values (11:62) and 04:23's belief circles are *epistemically* branching —
  the world is one, the accounts are many. Three different data structures (log; branch DAG with
  evidence edges; per-agent theory lattice) that the finds routinely blur. Cost of the confusion:
  counterfactual queries against a replay log answer "what would this log have been," not "what
  could have happened" — the wrong tool for 03:75, 11:04, 14:58.
- **"Determinism" vs "bit-exactness."** A world can be deterministic and non-portable (FPGA vs GPU
  float order). Finds that say "replayable" mean bit-identical across *substrates* (04:1's explicit
  demand), which is the stronger property and the one obend's fixed-point Q32.32 work actually
  supplies; ordinary float determinism is not enough for half the census.
- **"A language the inhabitants invent" vs "a notation the designer invents."** 01's LtU finds are
  about designer notation; M9 is about inhabitant notation — a community inside the world grows a
  medium the substrate did not name. The machinery is not an extensible parser; it is a *semantics
  graft*: a running system that can accept a new law/dictionary as data while the world runs
  (obend's `LawfulTurnRegistry` extensibility is the seed, but the finds want it at the
  social/inhabitant level, not the module level).
- **"Sealed ground truth" vs "no ground truth."** Most M1 finds need a hidden answer (the generator
  knows which world). A minority — the expedition nobody sees whole (12:61), the mystery whose
  author cannot read the solution (11:66), gevulot (04:15) — need the *absence* of a readable
  ground truth even to the host: commitments + ZK, not a sealed variable. These are incompatible
  versions of "hidden": one is a value withheld, the other is a value distributed. Choice costs:
  the ZK version can never answer "what really happened" — it can only answer "what was proved."
- **"A swarm that searches" vs "a checker that decides."** Nearly every entry wants both, and they
  must not be the same artifact: the finds' repeated controls (blinded evaluators, withheld
  instruments, shuffled histories, planted falsehoods) only mean something when the checker cannot
  see the proposer's process. This is the strongest existing convention in the corpus — and it is
  already obend's load-bearing axiom (external solvers propose, total kernel judges dispose).

---

## 3. Against what exists

Paths are from the audited source, not from docs' claims.

| Piece | Supplied, with path | In name not in fact | Absent |
|---|---|---|---|
| Discriminator (M1) | `Obend.Judge.Class` (`lean/Obend/Judge/Class.lean`): total checkers with `Verdict.ok / refused clause path / uncovered`, `checkBytes_sound` + planted-refusal discipline across 39+ formats; `#tooth` mutation-sensitivity (`Tactic/Tooth.lean`) | The `refused` verdict exists; the *existential* direction — "synthesize the separating observation" — does not: Judge answers cert-queries, not experiment-queries | No instrument-class parameterization, no indistinguishability certificate format, no experiment search. This is the corpus's #1 need and the least built. |
| Replayable world (M2) | `Vault/Replay.lean`: `state_eq_replay_log`, `checkpoint_is_cache` — state is fold of cSHAKE-chained turn log. fn: `fn2-turn` bounded executor + BLAKE3 journal commits (`books/commit*.lisp`). don: bit-exact RTS replay vs original binary. resequence-rs: branching histories | Replay exists as a *theorem about a model*; the worlds the finds want (inhabited, concurrent, many agents) are not instantiated. fn durability keystones: 34 of 102 still `:owed` (whatember Dossier 29) | A *bit-exact portable* step function across GPU/CPU/FPGA for inhabited worlds — Q32.32 fixed-point discipline exists for PDE solvers, not for a general world engine. No fork/merge of running agent worlds. |
| Epistemic overlay (M3) | `Vault/Form.lean` `NExpr.peval`: residual membranes, `residual_reads_nothing_known`, `admit_no_amplification`; `Polis/EpiphanyCompositor` redacted sensor frames | Membranes are *static partial views of state*, not temporal epistemic logs — nothing reconstructs "what agent A could have concluded by tick t" | Per-observer cone computation over the log; knowledge-derivation tracking (testimony/inference/lie provenance per belief); common-knowledge queries. Entirely absent — this is the largest single gap relative to demand. |
| Laws-once (M4) | The whole `lean/Obend` spine: Leaf flattening (`flatten_sound`), HVM strong confluence (`ic_strong_confluence_and_unique_nf`), `Square` `rtl_eq_gpu`, RDNA2 `certifyDump_sound`, FABulous readback, 11 PDE solvers with `EndToEndPdeCert` (`PdeSolvers.lean`), `#pde_solver` elaborator | Real and unusual. Limits: solvers are hyperbolic/balance-law family (Euler, MHD, Maxwell, Z4c, shallow water, Vlasov-Poisson) — no elasticity/robotics/MD/population-dynamics family; `.obend` is a module language, not an inhabited-world language | Declarative *agent/social* laws; CA-rule compiler with conservation-law proof (04:1's exact ask); anything where inhabitants modify the law while running. |
| Proposer-disposer (M5) | Judge registry; `obb` anti-vacuity lints (37 rules); `crates/obend-sandbox` confined external workers; `#tooth`; Stage-A `*Obligations`/Stage-B promotion | Strong convention, but coverage is checker-by-checker hand-written; there is no generic "witness format" for experiment results, which is what M1 needs | Witness schemas for: separating experiments, indistinguishability, transplant equivalence, tournament results. |
| Forkable history (M6) | fn: delay-tolerant durable log, NNTP model, partitions; `Vault/Branch.lean` merge | `confluentLaw` auto-merges **3 Nat ops only**; all other concurrent edits serialize at tip or stall as `Conflict.writes` (three-steps-ahead doc, §0 row 1 — verified in `Vault/Branch.lean:611-674`) | Semidirect-product RDTs, GSP prefix speculation, CISE escrow — the doc's own diagnosis stands. For the finds: merge of *epistemic views*, not just state. |
| Bodies (M7) | chreatures: 165,122-neuron connectome in a closed sensorimotor loop; `intmat2` GPU fields | One body, one species. The finds want *populations of differently-abled bodies* sharing a world with per-body observation channels | Body/morphology as data; sense-channel projection per body (M3's physical half); a vocabulary for "this body's affordances" (03:59 Sloman). |
| Inversion (M8) | Interval/TaylorModel enclosures; `symJacobian_frechet_taylor`; Lax–Wendroff weak-residual bounds | One-directional: forward solvers with error tubes. No inverse problem as a first-class object | Preimage/posterior over world-histories (11:33's exact ask); inverse graphics; inverse design ("world that leaves this trace" — 12:66). A whole absent family. |
| Institutions (M11) | `Reasons.lean` non-monotonic justification; `Ledger` conserved double-entry; `Consensus` BFT traces; CapTP/ZkBiscuit capability chains | All are single-authority or single-jurisdiction models; nothing runs rival institutions on the same physical events (03:7's actual experiment) | Deviation payoffs, per-ministry private state, treaty search, "can refuse the network" — the game layer is absent even though every piece below it exists. |
| Invented notation (M9) | `LawfulTurnRegistry` extensibility; Doc cells with pins; elaborator | Extensibility is *module-level*; nothing accepts an inhabitant-authored law as data mid-run | Semantics-as-data with graft checks; transmission test harness (M9/M10's whole requirement). |
| Time (M18) | resequence-rs branching RTS study; Vault retention/compaction | No managed time in the substrate; no retrocausal edits; no skip-ahead algebra (03:70 names exactly this) | All of it — M18 is nearly greenfield. |

**Where obend's shape helps:** the Judge discipline is precisely the proposer-disposer asymmetry the
entire corpus assumes; `Slot`/`Intention` is exactly the "named intention with explicit supports"
that M9's portable meanings and M1's staleness need; `Form.peval` is a real, proved version of
per-view information restriction; the lowering spine genuinely exists end-to-end to silicon.

**Where obend's shape is in the way:** obend's centre of mass is *certificates about single
trajectories of single systems*. The finds' centre of mass is *populations of observers inside
forkable worlds*. `Vault/Branch.lean` merging 3 Nat combinators is not a quirk, it is the tell: the
substrate is strongest exactly where the corpus needs least (one world, proved) and thinnest where
it needs most (many worlds, many observers, proved relations between them). The `Reasons`/
justification machinery is non-monotonic over *propositions*; the finds need it over *perceived
histories*. And the catalogue pattern "state = fold(log)" assumes a total order of turns — the
finds constantly want partial order (light cones, partitions, eight timescales at one port).

fn supplies the durable log honestly (with 34 owed keystones named, not hidden — the `:owed`
discipline is the right shape). don supplies the binary-oracle method. resequence-rs supplies the
branching-time instinct. chreatures supplies the only body. None of them compose yet: there is no
system in which a chreatures inhabitant's observations are a `Form.peval` projection of an
`fn`-durable log replayed by a `don`-checked step function. **That sentence is the gap.**

---

## 4. The thing these ideas are asking for

Not a language. Not a fork of obend. The catalogues are independently converging on one system:

**A laboratory for inhabited worlds.** Its unit of input is *a law* — a step function stated once,
in a form the kernel can reason about — plus *bodies and instruments* declared in the same form.
Its unit of output is not a run; it is a **certified experimental result**: a separating
experiment, an indistinguishability witness within a declared instrument class, a transplanted
mechanism that survived, or an honestly-open question with its search budget spent.

Concretely, the smallest set of commitments:

1. **World = fold(log), bit-exact across substrates.** The step function is a fixed-point/total
   function the same in Lean, Rust, GPU, RTL. This already exists for PDE solvers
   (`EndToEndPdeCert`); the commitment is extending it to inhabited worlds — agents, events,
   partial observations. Cost discipline: fixed-point and explicit fuel, exactly as obend already
   does.
2. **Observers are projections.** Every inhabitant's knowledge is a declared projection of the
   log with a non-omission argument — `Form.peval` generalized from state-fields to event-cones.
   M3 and M16 both live here; the difference between "an inhabitant that cannot know" and "a
   participant that cannot be seen knowing" is a flag on the projection.
3. **The Discriminator is the native query type.** Not "did the test pass" but "name the
   observation that separates, or bound the class that can't." External search proposes the
   separating experiment; a `Judge`-registered checker verifies it, or certifies coverage of the
   instrument class on bounded domains. This is the one genuinely new object — nothing in the
   workshop has its shape.
4. **Meanings are portable packages.** A semantics (notation, verb, law, institution, repair) is
   a `Slot` closure: code + explicit supports + evidence. It can be transmitted to a differently-
   tooled recipient and tested by reproduction on held-out cases. M9/M10/M19 are all this.
5. **Forks are first-class and merges are honest about order.** Branch DAG with per-branch logs;
   merge is a proved function of the branches' *intersection*, with named conflict residue —
   never timestamp arbitration. This is fn's `uncertain`-as-first-class lifted to world-histories,
   and it is where `Vault/Branch.lean` is weakest today.

At the centre is not the prover and not the world-engine; it is the **claim that experiment is the
native epistemic act of a computational reality**. Everything else — proofs, replays, membranes,
markets — is plumbing for questions of the form "what could distinguish these?" That's why M1
topped the census across thirteen independent hunts.

**Famous commitments that turn out unnecessary:** a new surface language (the finds want semantics,
not syntax); global consensus or a shared present (the finds repeatedly want *no* global present);
AI agents as oracle (they are labour inside the propose half, never the dispose half); a general
solution to inverse problems (only instrument-class-bounded separation is ever required); rich
ontologies (the finds need bodies and instruments, not Cyc); real hardware (unneeded by ~99% of
finds — which is itself a finding, see §6).

**What it enables that no catalogue asked for:** the Discriminator applied to the substrate itself.
Once "which observation separates two worlds" is a native, checkable query, you can ask which
*implementations* of the substrate are observably distinct — i.e., the inhabitants' own ability to
do science on their host (03:6, 14:5, 12:58) becomes measurable: the catalogue of implementation
choices that became laws of nature. That's a new instrument class — an experimental metrology of
simulators — and it's the natural home of ember's stated goal for gevulot: perception negotiated
by contract is, formally, a declared observation projection with a privacy claim, which is
commitment 2 with the M16 flag set. The gevulot isn't a feature of this system; it's one of its
two native observation modes.

---

## 5. Three ways to be wrong

**Objection 1: The Discriminator is a literary device, not a buildable object.**
The strongest version of the worry: astra's house format puts "two worlds the instrument cannot
tell apart" in nearly every entry because it makes for a beautiful entry, not because the finds
need it. Most of the 140 M1 finds could be attempted perfectly well by just *building the thing*
(two Aspens, a reversible-CA palaeontology, a seven-D field bench) and seeing what's hard. The
separating-experiment framing may be the hunters projecting a referee aesthetic onto work that is
actually ordinary engineering. Evidence for the objection: the Kimi catalogues — which lack the
referee tic entirely — propose essentially the same substrate machinery (replay, capabilities,
lowering, proof) *without* needing a Discriminator anywhere; and obend's existing Judge class has
no experiment-search because the real problems it solved never needed one. If right, §4's centre
is wrong: the laboratory is just "build worlds + replay + check," and the Discriminator is
ornament. Counter-evidence: the pattern appears in the *sources* too — the Aspen students, the
Drexler bearing dispute, the HELIC case generator, Campin's receipt — it's not only astra's
imposition; but the objection survives on the "build first, referee when stuck" reading.

**Objection 2: The census measures the brief, not the ideas.**
Every hunter was told to name this person's tools and write "what a real crack looks like with this
person's tools." The recurrence of fn, don, chreatures, obend in the proposals is therefore
*designed in*; my census inherits the bias — I counted the cracks the hunters wrote, which were
prompted to be shaped like the substrate that already exists. Evidence: the Kimi files literally
apply the same template to every find; astra names `fn`/`don`/`chreatures` in its proposals.
If right, the honest version of §1 is much weaker: the finds need (compute + swarm + a checker +
determinism discipline), which is generic, and the "shared substrate" is partly self-fulfilling.
My partial defense: M3 (epistemic overlay) and M9 (invented notation) were *not* in the brief and
recur anyway — those two rows of the table are the least contaminated signal.

**Objection 3: The inhabited world is the hard part and it's the part nothing supplies.**
Everything in §4 exists as *theorems about models* in obend, or as one-off experiments (don,
chreatures, resequence). The actual missing object — a running world with many embodied observers,
forkable, replayable, with per-observer cones — is not close to any existing piece. Evidence:
`Vault/Branch.lean` merges 3 Nat ops; fn's durability keystones are a third owed; chreatures is one
body; there is no agent-population runtime anywhere in the workshop; the seL4 verifier and PQ-MPC
crates were deleted Nov 24, moving hardware-in-the-loop further away. If right, "the laboratory"
is currently a prestige noun: §4 describes what the catalogues *should* converge on, and the
workshop's real position is that it has world-class machinery for proving single trajectories and
almost nothing for the multi-observer worlds the corpus actually wants. This objection is, I
believe, mostly correct — and it's why §3's last line is the load-bearing one.

---

## 6. Where I disagree

**With the coordinator's note on Kimi.** READING.md dismisses the Kimi files as index-only because
every crack is "obend dialect + Lean + GPU/RTL." Fair as design critique. But two Kimi finds are
substrate candidates in their own right that the Astra framing misses: **languages as external
morphisms (01:50)** — build languages by proving invariants over a semantic category with a tiny
checker + assembler — which is arguably a better-shaped substrate for the corpus's
laws-as-data needs (M4/M9/M19) than extending obend's object language; and **the preservation
language (01:35)** — functions parameterized by what they preserve — which is the right type-level
home for the Discriminator's instrument classes and the epistemic projections (a projection *is*
a preservation claim about which observations a view keeps).

**With ember's framing, partially.** The brief asks "what can guide obend or whatever replaces and
surpasses it." My answer cuts the question differently: obend is the strongest *disposal half*
imaginable and the corpus's demands live overwhelmingly in the *propose half plus the inhabited
half*. The system to build is not obend-plus-agents; it is the laboratory of §4 with obend
*inside* it as its checker-of-record — and the parts of obend that matter most for it
(Judge, Slot, Form.peval, Replay, the Q32.32 discipline, the lowering pipeline) are maybe a fifth
of the tree. The rest (consensus, ledger, Doc notebooks, most of the crypto spires) is real work
the corpus doesn't need. That is an uncomfortable census result: the most impressive mass is not
the most demanded mass.

**With the corpus's silence.** The hunts stayed inside simulation ~99% of the time, while the
outside reader's diagnosis (physical actuation, noisy sensors, open-world perception, wet biology)
named exactly that as the untouched territory. The catalogues did not so much refute the diagnosis
as decline to look at it: nine finds need physical rigor at all. I don't read this as evidence the
territory is unimportant; I read it as evidence that *the hunt's instrument* (archived text) can
only recover ideas that were once writable in a forum. The substrate in §4 is necessary for the
simulated half; for the physical half the same shapes apply but the checker must face a world it
didn't generate — and that is the one direction where "sealed ground truth" is impossible, which
is why it's the interesting one. A Discriminator whose indistinguishability claim is about
reality, not about a hidden variable, is a different and harder object — and it is what 03:55
(the animal that invents a sense) actually demands.

**With the brief's own instruction, mildly.** It asks which machinery "almost nothing needs" —
the honest answer (physical actuation, real sensors, live networks, consensus) is uncomfortable,
because those are exactly the territories the outside review marked as untouched. Either the hunts
collectively re-confirmed a blind spot, or the blind-spot diagnosis was itself wrong. I'd bet on
the former: nothing in the catalogues *refutes* the physical half; they just never reached it.
The substrate sketched in §4 is the same either way — but its referee has to be able to lose.
