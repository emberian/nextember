# Program 2026-11-27 · The end-of-month campaign

Twenty-four projects to launch across the agent pools and build boxes between 2026-11-27 and about 2026-12-04, while the subscriptions that fund the swarm are still live. Each one has a single gate that a stranger could re-run, and a named thing that would show it failed. Eight finish work that is one push from a real claim, eight revive something stalled, and eight open new ground: geospatial, building automation and space vehicles, which have never been discussed before, and five others that exist only as a note or a README.

This is a proposal. Nothing here has been launched. The choices that belong to ember are listed in [section 6](#6-decisions-that-are-embers).

Grounding for every "exists today" statement below is [Dossier 29](sources/strands/29-november-2026-late-wave-fn-keystones-qsag-quintic-chip-obend-cv-new-repos.md); the status of each active repository is in [`INITIATIVES.md`](INITIATIVES.md) section 0.

---

## 1. What there is to spend

### Agent quota (read from `tokeman`, 2026-11-27 20:05 local)

| Pool | Left | When it resets or ends |
|---|---|---|
| Claude subscriptions, six usable accounts | 90%, 72%, 61%, 47%, 35% and 11% of a weekly window; the Fable share of each is 83%, 45%, 26%, 9%, 0% and 6% | two windows reset on the morning of 11-28, one on 11-30, the rest 12-02 to 12-04 |
| Claude subscriptions, four more accounts | none usable | three are refused at the organization level, one has no credential |
| Codex | 59% of a weekly window | resets 12-04; at the 11-27 evening rate it is empty in about five hours |
| Antigravity, three accounts | Gemini 79%, 38% and 10%; the Claude-and-GPT pool is at 100% on all three | resets 12-03 to 12-04 |
| Kimi Code | 93% | resets 12-03 |
| GLM | 0% | resets 11-30 evening |

Three things follow.

- **Quota in a window that resets tomorrow is lost tomorrow.** The 61% and 35% left on the two accounts that reset on 11-28 should be spent first, tonight, on work that needs no setup: the audits and ledgers in projects 1, 2, 5 and 9.
- **The largest untouched pool is the Antigravity Claude-and-GPT allowance.** It has not been used at all. Projects whose leads can run under `agy` should go there before the Claude accounts are drawn down.
- **Fable is the scarce model.** Only two accounts have a real Fable share left. Fable is for leads, statement audits and design; proof grinding, porting and differential testing go to Codex, Gemini and Kimi.

Which subscriptions lapse on 11-30 and which merely reset is not recorded in `tokeman` (its login expiries read 12-09 to 12-11). The spending order above is right either way; the stop date depends on the answer.

### Machines (all answered on 2026-11-27)

| Box | Cores, RAM | Root disk free | State | Use in this campaign |
|---|---|---|---|---|
| hbox | 24, 123 GB, RX 6750 XT | 108 GB | load about 5 | everything that needs the GPU; Lean builds under `swarm-build` |
| bb2 | 32, 122 GB | 92 GB (84% full) | load about 7 | obend only, as now; no new trees |
| dregg-forge | 16, 30 GB | 154 GB | idle | `fn`; small Rust builds at 12 GB and 8 threads; pause for the 10:00 UTC nightly |
| persvati | 24, 83 GB | 569 GB | idle | the only box with room for many new build trees, if ember allows it beyond minidregg and fn2 |
| the Mac | | 155 GB free of 7.3 TB | 98% full | editing, single-file Lean, Playwright; no build trees |

**Disk is tighter than quota.** Twenty-four projects with Lean or Rust build trees do not fit on hbox and bb2. The plan below puts the new work on persvati and forge and keeps the Mac out of it. Under the standing rule, a low disk means stop, measure and report; no project in this campaign frees space on its own.

No project below needs a new cloud server. Two would be faster with one (a second 32-core box is about EUR 1 an hour, about EUR 170 for the week); that is listed as a decision, not assumed.

---

## 2. How every project runs

1. **One lead holds the context.** Diagnose and fix are one agent's job. A lead that nears its ceiling is distilled once with `cv distill`, not replaced from a summary.
2. **Ground truth first.** Every brief carries the real signatures, the absolute paths and the commit it starts from. A lane that cannot see its foundation builds a mirror of it.
3. **The gate is a statement someone else can check.** Each project names one gate and one refuter. A theorem counts only after a second model family has read its statement for vacuity and a `#tooth` mutation has turned it red.
4. **The narrowest test that could refute the change.** No unfiltered suites, anywhere. Builds on hbox and bb2 run under `swarm-build`; forge under `systemd-run` with a memory cap.
5. **Constraint systems are written in Lean.** Rust calls the export.
6. **Processes stop by PID file or not at all.** No kill by pattern.
7. **Park before the wall.** A lead that will outlive its account's window writes its continuation and parks; `tokeman` forecasts say when.
8. **Each project ends with one page**, `RESULT.md` in its own repository: what was claimed, what the gate showed, what was refuted along the way, and what is still open. The register row is written from that page.

---

## 3. The projects at a glance

"Days" is lead-agent wall time with its lanes. "Pool" is where the lead runs; lanes use whatever is cheapest.

| # | Project | Kind | Box | Pool | Days | Gate |
|---|---|---|---|---|---|---|
| 0 | Campaign control plane | finish | Mac, forge | Claude | 1 | one real repository lands a change through `landd` with a `keygate` token and an `obb` receipt |
| 1 | `fn` durability spine | finish | forge, persvati | Codex | 4 | `fn2-commit-ack-implies-durable` discharged; native append, kill, restart, fetch is byte-exact |
| 2 | `qsag` at the Johnson radius | finish | hbox | Claude lead, Codex lanes | 4 | the `hRest` hypothesis is gone from the soundness theorems, or the schedules are re-derived under the proved range |
| 3 | `qsag-chip` respin | finish | hbox | Gemini, Codex | 3 | place-and-route on the current RTL with 0 DRC, 0 LVS and non-negative slow-corner slack |
| 4 | The Lean circuit generator | finish | bb2 | Fable lead | 5 | one Lean program emits the AIR and its Rust call surface for three existing circuits, byte-identical to today's, under one generator theorem |
| 5 | zkML: one number for the whole receipt | finish | hbox | Codex | 3 | a single checked bound for the 24-layer Qwen3.5 receipt at or below 2^-100; proving under 30 s on the GPU |
| 6 | `minidregg` flat appends | finish | hbox | Codex | 3 | flatness under 1.59 on the 1,000-turn workload, and flatness gates green |
| 7 | `spice-smt-bench` exact and continuous | finish | persvati | Kimi, Gemini | 3 | exact rational lexing; the 16 real-only proofs lifted; continuous-time enclosure for one ODE deck |
| 8 | `compiler-audit` upstream | finish | Mac | Gemini | 2 | every one of the 127 classes filed or queued with its reproducer; the ledger regenerated |
| 9 | `cv` 0.20 and identity at birth | revive | Mac | Claude | 3 | `v0.20.0` tagged; a lane's parent and intent are recorded when it is spawned |
| 10 | Proof transport | revive | persvati | Fable lead, Codex | 4 | the "widen one felt to eight" refactor carried across a real subtree in one pass, with a census |
| 11 | The `svenvs` ouroboros | revive | hbox | Codex | 5 | `hol-reflection` builds on current HOL4; one compiler pass replaced under the theorem gate at run time |
| 12 | Descent of Nations: exact, then a player | revive | persvati | Codex, Kimi | 5 | the save-game oracle exact across a full match; a scripted player that beats the original AI |
| 13 | `chreatures` second generation | revive | hbox GPU | Gemini | 4 | a population whose bodies and connectomes diverge under selection, with no connectome bypass |
| 14 | A world with an economy | revive | forge | Claude | 5 | thirty resident agents and any visitor share one persistent world for 48 hours with a conserved currency |
| 15 | Robigalia boots | revive | persvati | Codex | 5 | a seL4 image boots in QEMU with networking and a terminal; a process moves between two instances |
| 16 | Physics sandboxes, honestly | revive | hbox GPU | Kimi, Gemini | 4 | a 3D Monte Carlo transport code within the published uncertainty of three open criticality benchmarks |
| 17 | Certified geospatial kernel | new | persvati | Fable lead, Codex | 5 | exact predicates proved in Lean; overlay agrees with GEOS on a million cases or produces a reproducer; a map server that cannot omit a feature |
| 18 | Building control you can prove | new | forge | Claude, Codex | 5 | ASHRAE Guideline 36 air-handler sequences with machine-checked safety invariants, running a simulated building over BACnet |
| 19 | Spacecraft: guaranteed propagation and a referee | new | persvati | Fable lead, Gemini | 5 | interval enclosures that contain reference ephemerides; a 2009 collision replayed and flagged; Right of Way no longer a toy |
| 20 | A semantics of the GPU | new | hbox | Fable lead | 5 | a Lean model of a compute-shader subset validated against the real card; one kernel proved to sit within 5% of its bound |
| 21 | One protocol from constant-rate channels | new | Mac, forge | Fable lead | 4 | a Lean model with safety proved and a simulator showing ordering and traffic-analysis resistance together |
| 22 | How models learn logics | new | Mac | every pool | 3 | a checker-scored study across at least five model families, published with the transcripts |
| 23 | The body, mechanistically | new | hbox GPU | Gemini, Kimi | 5 | cardiac, respiratory and sleep models coupled, each reproducing a published dataset |
| 24 | Navier–Stokes for Mathlib | new | persvati | Codex | 4 | ten general analysis lemmas in review-ready form, each used by a stated step of the modern theory |

---

## 4. Finishing and reviving (projects 0 to 16)

### 0 · Campaign control plane

The campaign needs the tools it is supposed to produce. `landd` (merge train and tree checker) reports no deployment, and 1,205 of its 1,216 test cones still depend on the whole tree. `keygate` (credential broker) has never been built on macOS. `tokeman` cannot yet forecast a wall per lane.
**Three days:** put `landd`, `keygate` and `obebuilder` receipts end to end on one real repository; add `tokeman forecast` so a coordinator parks lanes before a window closes.
**Refuter:** a planted bad change lands, or a lane hits a wall with no continuation written.

### 1 · `fn` durability spine

`fn` has 73 of 102 keystones discharged; the 34 left are the ones the claim is made of: `fn2-commit-ack-implies-durable`, `fn2-turn-refinement`, `fn2-cns-served-refines`, `fn2-resource-no-deadlock` and the recovery set. Two refuting traces already exist (`508e7570a`).
**Gate:** the stronger inductive turn invariant found and the recovery chain discharged through `fn2-commit-ack-implies-durable`; `docs/OWED.md` regenerated (it still reads 2 of 969 from 11-08); the native milestone run, two socket appends, kill, restart, two byte-exact fetches, with a receipt.
**Refuter:** a satisfiability witness for each discharged keystone's hypotheses. A keystone whose hypotheses nothing satisfies is struck.

### 2 · `qsag` at the Johnson radius

Soundness at the Johnson radius takes `NonExcludedDecompBound` as a hypothesis; it is proved only below that radius (`lean/Qsag/Coding/Cwyz26.lean:188-230`). Twenty commits sit unmerged in worktrees, three of them with over 700 uncommitted files.
**Gate, in order:** land `astra/master` on `main` and re-sync `dregg-sig`; then prove the bound at the radius, or re-derive the 13 schedules under the proved range and say so in the security claim; then the depth-16 bound for the `dkt26(23)` schedule the Rust root uses.
**Also:** the GPU path gives 1.0x to 2.2x on whole proofs and loses on two rows. Make every row win or take the GPU off the proving path. Beam verify is 21.58 to 69.00 ms against an 8 ms target: meet it or withdraw it in writing.

### 3 · `qsag-chip` respin

The signed-off GDSII for the GF180MCU enclave belongs to an older netlist; the RTL has since gained the turbo datapath and a 256-bit vault. FPGA and ASIC timing figures disagree between this repository and `qsag/ASSURANCE.md`.
**Gate:** LibreLane place-and-route on the current `hardware/ass2/rtl/`, clean signoff with the RTL commit recorded beside it; one timing table with one command per row; `lean/` given a lakefile and an axiom audit; the PUF hand-placed or removed.
**Needs ember:** an ECP5-85F board on the desk for the hardware replay; whether a wafer.space slot is actually booked.

### 4 · The Lean circuit generator

The most repeated directive in eighteen months of prompts: no hand-written AIR. `WpGenerator.lean` and `Obend/Logic/CircuitDerive.lean` exist; the generator that makes the rule structural does not.
**Gate:** a Lean metaprogram that takes a relation and emits the constraint system and the Rust call surface together, with one theorem for the generator (emitted constraints are satisfied exactly by the relation). Demonstrated on three circuits that exist today, with emitted bytes identical to the hand-written ones, after which the hand-written ones are deleted.
**Refuter:** a relation in the supported fragment where the emitted system accepts a non-member. A fuzzer runs against the generator for the whole campaign.

### 5 · zkML: one number for the whole receipt

All 24 Qwen3.5 layers prove in 94.7 s with a 134 ms verify and a 3.87 MB receipt. The repository's own note lists the composed bound as open, with the weakest term near 97 bits. On the obend side, the "unconditional" soundness theorem is a disjunction of five bad events with no probability bound, and the suite it names as deployed is refused by its own gate.
**Gate:** one theorem whose conclusion is a number for the whole cascade and lookup schedule; a deployed parameter set the gate accepts by `decide`; proving moved onto the RX 6750 XT under 30 s with a byte-identical receipt; the quantization step from published weights to the committed table proved, so a weight changed after quantization is rejected.

### 6 · `minidregg` flat appends

The board says 0 red while appends cost 1.88x to 2.32x against a 1.59 bound, because flatness does not gate green.
**Gate:** change the commitment format so a write does not rekey every entry salt; flatness under 1.59 on the 1,000-turn workload; flatness added to the green gate. Simplex liveness proved, or the exact missing partial-synchrony hypothesis written beside the safety proof.

### 7 · `spice-smt-bench` exact and continuous

19 of 19 targets are proved over the reals. Three things stand between that and the claim it sounds like: decimal parsing still goes through binary64; 16 of 22 theorems are stated for the reals only; transient results hold at sample points, not for continuous time.
**Gate:** an exact rational lexer in `src/numeral.rs`; the 16 lifted to `TranscendentalField`, or a written reason each cannot be; a continuous-time enclosure for one ODE deck, checked in Lean.
This is also the numerical foundation for projects 17, 18 and 19.

### 8 · `compiler-audit` upstream

126 bug classes with reproducers, 72 of them soundness or wrong-code, plus one new segfault not yet in the ledger. The next gate has been "upstream filing" since 11-13.
**Gate:** each class filed with its maintainers or queued with a drafted report and its reproducer; the ledger regenerated at 127. Filing is outward-facing: the lead prepares, ember sends.
**Seed for later:** the first step of the formal equivalence proof across Common Lisp hosts, a shared operational semantics for the fragment ACL2 uses.

### 9 · `cv` 0.20 and identity at birth

258 commits past `v0.19.3`, untagged, with a plan document that stops at 11-21. The 0.19 design question is still open: cv learns about a lane from its transcript after the fact, so a lost transcript is a lost lane.
**Gate:** `v0.20.0` cut at a frozen commit with the gate list re-run; a recorder that writes a lane's parent, intent and brief when it is spawned; crash tests at each index publication boundary, each with a mutation that turns it red. The stale Tantivy index that made `cv search` refuse during this survey is rebuilt as part of the release.

### 10 · Proof transport

"We don't have good enough tools for doing a refactoring like 'widen 1 to 8 felts' even though it's actually quite mechanical as a proof repair task." `lean-transport` has two commits.
**Gate:** carry one real Lean subtree across a representation change in a single pass, reporting closed, repaired and residual declarations. The test case is the felt widening itself, on a copy of the minidregg subtree that needs it.
**Refuter:** a declaration reported "repaired" whose statement changed meaning. Every repaired statement is diffed against its original by a second model.

### 11 · The `svenvs` ouroboros

The aim is a CakeML system that upgrades its own active compiler pass under a theorem gate, with theorems about the running semantics. `svenvs` now has verified Pancake optimizer passes and checks obend's five Pancake kernels; `hol-reflection` and the Candle repair have been stalled since May.
**Gate:** `hol-reflection` building on current HOL4; one optimizer pass replaced at run time through the gate, with a planted unsound pass refused. First, the local checkout is reconciled with the rewritten remote, which is ember's call because local `main` holds 90 commits the remote does not.

### 12 · Descent of Nations: exact, then a player

A bit-exact reimplementation of a lockstep strategy game, stalled 10-04 at a usage wall with the save-game oracle exact on 15 of 15 channels across 55 frames.
**Gate:** the oracle exact across a full match; the original AI replicated; then a scripted player from an analytic study of build orders that beats it. A learned player is the stretch, on the hbox GPU.
**Refuter:** the first divergent frame, kept as a regression.

### 13 · `chreatures` second generation

165,122 neurons in closed loop with a simulated body, stalled 09-08. The idea ember voiced is evolution: the connectome as a starting point that diversifies with its world.
**Gate:** a population of bodies and connectomes under selection in a world rich enough to select for something, with measurable divergence after a fixed budget and no path from sensor to motor that skips the connectome.
**Refuter:** an ablation where a shuffled connectome does as well.

### 14 · A world with an economy

"I've always wanted to build a distributed MUD." `delvetalk2` is live; the resident agents are in `allgame`; `spween` is now a picture-card workshop and Discord game.
**Gate:** thirty resident agents and any human visitor in one persistent world for 48 hours, with a currency whose conservation is a checked invariant of the kernel, goods that are made and traded, and a public log. Views that render live in the world are the stretch, since the tactics game ember wants needs them.
**Refuter:** any ledger in which currency was created outside the mint rule.

### 15 · Robigalia boots

"A full, bootable seL4 image with actual networking support and a full dregg TUI", and the original aim: processes that move between machines. obend deleted its seL4 verifier crate on 11-24, so this project also settles whether seL4 stays in the O3 row.
**Gate:** a Microkit image that boots in QEMU with a network stack and a terminal, whose manifest passes `smmuChokepointCheck`; then one process checkpointed on one instance and resumed on another with its capabilities intact.

### 16 · Physics sandboxes, honestly

`plymouth-rock` (a sodium fast reactor sandbox) broke at its Godot extension the day it started; `buckeye` wanted 3D Monte Carlo and a 2D finite-element solve.
**Gate:** a 3D Monte Carlo neutron transport code on the GPU with continuous-energy cross sections from the open evaluated libraries, within the published uncertainty of three open criticality benchmarks, then coupled to a thermal solve. The sandbox front end comes after the physics is right.
**Refuter:** a benchmark it misses, published with the miss.

---

## 5. New ground (projects 17 to 24)

None of the first three had been mentioned in any session before 2026-11-27. Each is designed so that its first week lands on things already built: exact arithmetic and certified enclosures from `spice-smt-bench` and obend, authenticated non-omission from the Merkle mountain range work, parsing certificates, capability brokering from `keygate`, and the delay-tolerant log in `fn`.

### 17 · A certified geospatial kernel

Geospatial software fails in two quiet ways: floating-point predicates that give inconsistent answers, so overlays produce invalid polygons, and coordinate transformations with no stated error. Both are problems this workshop already has tools for.
**Build:** exact orientation and in-circle predicates over rationals with their correctness proved in Lean; polygon overlay and validity on top of them; map projections and datum shifts with interval enclosures, so every transformed coordinate comes with a proved error bound; an OpenStreetMap extract loaded into a Merkleized spatial index, where the server's answer to "everything in this box" carries a proof that nothing was left out; and terrain work (viewshed, flow accumulation) from an open elevation model on the GPU.
**Gate:** the predicates proved; one million differential cases against GEOS and PROJ, where every disagreement is either a bug here or a reproducer for them; the non-omission theorem stated over the real index, with a tampered server refused.
**Refuter:** a pair of valid polygons whose overlay is invalid.

### 18 · Building control you can prove

Buildings run on protocols with no authentication and control sequences nobody has proved. ASHRAE Guideline 36 publishes standard sequences for air handlers and zone boxes in prose precise enough to formalize.
**Build:** BACnet and Modbus frame parsers generated from grammars with parsing certificates, fuzzed against the open reference stack; the Guideline 36 sequences for one air handler and its zones as hybrid automata in Lean; invariants proved (never heating and cooling one zone at once, freeze protection always pre-empts, minimum ventilation held); a resistor-capacitor thermal model of a building to run them against; and a `keygate`-brokered gateway so every write to a device carries a capability.
**Gate:** the proved controller running the simulated building for a simulated year over the real protocol, energy within a stated margin of the reference sequences and no invariant violated.
**Refuter:** a weather trace or fault injection that reaches a forbidden state; that would be a counterexample to the published sequence, which is worth publishing.
**Later, and needing ember:** a real thermostat or a real building.

### 19 · Spacecraft: guaranteed propagation and a referee

Conjunction screening rests on propagated orbits whose error is estimated, not bounded. A propagator that returns an enclosure makes "these two objects cannot be within a kilometre" a theorem about the integrator and the force model.
**Build:** a six-degree-of-freedom rigid-body and orbital propagator with validated integration (Taylor models over intervals) for two-body, J2 to J6, drag and third-body forces; attitude dynamics with a proved-stable controller, a Lyapunov certificate checked in Lean; and Right of Way rebuilt on it, where agents for operators who do not trust each other negotiate avoidance burns and a deterministic core checks each proposal. The log between them is `fn`, which was designed with store-and-forward links in mind.
**Gate:** enclosures containing published reference ephemerides over a week of propagation for twenty objects; the 2009 Iridium–Cosmos collision replayed from public elements and flagged, with a stated lead time; the referee refusing every member of a suite of unsafe manoeuvres.
**Refuter:** a reference position outside its enclosure.
**Also on hand:** the decompiled analysis of *Children of a Dead Earth* in `coade-sim`, a ready source of test scenarios for the dynamics.

### 20 · A semantics of the GPU

"'Proved nothing about a GPU' is definitely a flaw of our own work and not of the idea." Every GPU result in the register is a measurement.
**Build:** a Lean semantics for the SPIR-V compute subset that `qsag` and obend actually emit, validated by differential runs on the RX 6750 XT; a cost model of the card (memory bandwidth, arithmetic throughput) with measured constants; and a static check that a kernel's schedule sits at a stated fraction of its bound.
**Gate:** the Poseidon2 Merkle kernel proved equal to its specification under the semantics, and shown by the static check and by measurement to be within 5% of its roofline, or the gap named.
**Refuter:** a shader the card executes differently from the model.

### 21 · One protocol from constant-rate channels

"Why can't we figure out a system that is built out of constant-rate channels and does some kind of layered nonsense with broadcast domains that simultaneously also comes to consensus on an order." Nothing in any repository attempts it.
**Build:** a design in which every link carries fixed-rate fixed-size cells, payload or cover, with fountain-coded dissemination and an ordering protocol whose votes ride in the same cells; a Lean model with agreement and total order proved; a simulator measuring latency, overhead and what a global passive observer learns.
**Gate:** safety proved in the model; the simulator showing ordering under a third of nodes faulty, with observer advantage at the level of the cover-traffic bound.
**Refuter:** a traffic-analysis attack in the simulator that beats the bound.

### 22 · How models learn logics

`formal-organisms` holds unpublished studies of how models pick up, misread and repair formal systems in context. This is the one project that wants every pool at once, because the subjects are the models.
**Build:** a battery of small invented logics and protocols with machine checkers, so no judge model is needed; runs across every model family the pools reach; analysis of which rules are adopted, how late, and which errors recur by family.
**Gate:** a published study with transcripts, covering at least five families, where every score comes from a checker.
**Refuter:** a result that disappears when the logic's surface syntax is permuted.

### 23 · The body, mechanistically

`humanbody` is a README: "a mechanistic multilevel simulation of a human body. Sleep. Digestion. Muscle flexion and repair. Immune. Course of illness." Its ancestors are `brorb` and `luteastress`.
**Build:** three subsystems to start, each from the published mechanistic literature and each validated alone before coupling: cardiovascular control with baroreflex, respiratory gas exchange and control, and the two-process sleep model with its hormonal outputs. Then the couplings between them.
**Gate:** each subsystem reproducing a named open dataset within stated error, and the coupled system reproducing one cross-system response, the heart-rate and ventilation response to graded exercise.
**Refuter:** a coupling that is only a fitted curve; every coupling has to name its mechanism.

### 24 · Navier–Stokes for Mathlib

The aim ember stated is general analysis lemmas that the modern theory needs and Mathlib lacks, contributed upstream. `navier-stokes-proof` has twelve commits.
**Build:** a census of what the Leray–Hopf weak-solution theory uses that Mathlib does not have; then ten of those lemmas, in Mathlib style.
**Gate:** ten lemmas review-ready, each tied to the step of the theory it serves. Opening pull requests is ember's call.
**Refuter:** a lemma already in Mathlib under another name; the census checks first.

---

## 6. Decisions that are ember's

1. **Which subscriptions actually lapse on 11-30**, and so whether the campaign has three days or seven.
2. **Which of the 24 to run.** All of them is about 100 lead-days of agent time; the quota table supports it only if the Antigravity pool and Kimi carry most of the lanes. A first cut that fits comfortably: 0, 1, 2, 4, 5, 9, 10, 17, 18, 19, 20, 22.
3. **persvati for new projects.** It is approved today for minidregg and fn2 pools only. Without it, at most three build-heavy new projects fit.
4. **A second cloud build box** for the week, about EUR 170, or none.
5. **`qsag-chip`:** whether a wafer.space slot is booked, and whether an ECP5 board is available for the hardware replay.
6. **Outward-facing steps** that leads will prepare and not send: bug reports for `compiler-audit`, Mathlib pull requests, differential-test reproducers for GEOS and PROJ, and any published counterexample to a Guideline 36 sequence.
7. **Stale checkouts** found during the survey, each of which needs an owner's choice before a lead starts from it: `svenvs` (local `main` and the remote share no ancestor), `breadstuffs` (local 1 ahead, 39 behind), `DreggNet` (79 dirty paths on a 11-06 branch), and the uncommitted work in `qsag-wt`.
8. **The four Claude accounts that are refused.** If they can be restored, the Fable budget roughly doubles.

## 7. Launch order

- **Tonight (11-27):** projects 1, 2, 5 and 9, on the two accounts whose windows reset in the morning. Their first step is in each case a ledger or an audit that needs no new build tree.
- **11-28:** project 0, then 4, 10 and the three new leads that need Fable for design (17, 19, 20), on the freshly reset windows and the Antigravity pool.
- **11-29 to 11-30:** the remaining finish and revive projects on Codex after its reset credit becomes usable, Kimi and Gemini; GLM joins when it resets on the evening of 11-30.
- **Every project** writes its `RESULT.md` by 12-04 whatever state it is in, and its row in `INITIATIVES.md` is written from that page.
