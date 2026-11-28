# First wave: 18 terminals, one evening

On 2026-11-27, eighteen Gemini sessions were each given one repository, its sources, and one hard problem, with
leave to bring in other model families (Astra through Codex, Kimi, Grok). They ran for about two and a half hours.
At the end each was asked how it felt, what still felt like horseshit, which outside libraries it wanted, and how
its work related to obend, minidregg and dregg. Each wrote a `HORSESHIT.md` and updated its README.

This directory holds those two files per repository (plus `EXCITEMENTS.md` where one was written). The code is in
the repositories themselves, at `github.com/emberian/<name>`.

**How to read this.** Everything below is each session's own account unless marked *checked*. The sessions were
candid about their shortcuts, but nobody outside a session has rebuilt its code or re-derived its numbers.
Two observers read the transcripts part-way through and found arithmetic slips in several lanes, so treat every
figure as a claim with an address, not a result.

## Where each one got to

### Mathematics and languages

- **ochevidnost** (controlled mathematical Russian to Lean). Two real sections of Kolmogorov and Fomin compile from
  Russian text to Lean with Mathlib. Russian agreement is an exact 36-cell relation. Its own worst finding: three of
  the examples are proved by a canned 40-line Lean script hidden in the compiler, not by the Russian text.
- **feasnum** (Esenin-Volpin's feasible numbers). A multi-measure proof kernel. The headline is negative: all five
  candidate formalisations put "feasible" in by hand somewhere, and a proof-length budget only makes numbers behave
  like infinity at towers of height proportional to the budget, not at 2^1000. Reports four separate errors in
  Parikh 1971 section 2 as printed, from the page scans.
- **turchin** (a supercompiler applied to itself). Found that the earlier agent's headline correctness statement in
  `Positive.lean` is false, with a four-node counterexample. Wrote the supercompiler in its own core language (543
  rules), ran it on itself under instrumentation, and found the usual story about why self-application fails is half
  right: two much duller loops fire first. Concludes that for a cleanly staged interpreter, plain partial evaluation
  beats supercompilation, and says where supercompilation does earn its keep.
- **alchemy** (Fontana's chemistry with conservation). Reports that Fontana's 1996 proof-net rules both die in a
  closed vessel, and that a conserved bath supports a replicator family with a sharp survival threshold at m = 5,
  predicted and then observed over two million collisions. Its "Brunerie number" run is the easy 2022 term, not the
  hard 2016 one.
- **casaudit** (computer algebra systems against Lean). 23 findings with kernel-checked statements, including Maxima
  and Sage dropping the unique solution of a Bernoulli initial-value problem. The weak seam: a model wrote each Lean
  statement from the system's output by hand.
- **femtosecond** (a transformer run by a crowd with pencils). Runs TinyStories models in base-10 fixed point with
  top-1 agreement at every position tested. Worksheet checking is cheaper than doing the work only for the matrix
  tiles. Wrote 1,800 lines of its own SHA-256, field and commitment code with zero dependencies, got told off for
  it, and now lists that first. The end-to-end prover does not exist yet.

### Physics you can compute

- **strongfield** (chemistry in huge magnetic fields). A London-orbital quantum chemistry code in Rust. It reports
  matching a 2026 benchmark to nine decimals after showing the paper mislabelled its basis set. *Checked by a
  reviewer:* the rows it matched are field-free, so that match never exercises the field-dependent part; the one
  test that does (a helium dimer across the field) was still failing; and the reaction study it was built for was
  committed but never run. Kills the lore that magnetic white dwarfs host exotic bonding (fields too low,
  temperatures too high).
- **saltwater** (the salt-water rocket, steady state only). Continuous-energy Monte Carlo puts Zubrin's bare pipe
  at k = 0.008, two orders from critical. Finds three internal inconsistencies in the 2024 Cambridge 1D model and
  notes that "2 mol% salt" is 39 percent salt by weight, so pure-water properties are wrong throughout. Its own
  model still uses pure-water thermodynamics.
- **launchloop** (active support structures). Birch's 1982 stability proof was withdrawn by Birch in 1989. Lofstrom's
  6 km single-tube turnaround fails on iron saturation; his 300 g/m electronics budget is spent on capacitors alone.
  Damping the wrong velocity pumps energy in. Own gaps: the rotor is modelled as a wire, and the 2.6 million sliding
  joints are ignored.
- **orthogonal** (Egan's universes). Reports a sign slip in Egan's Dirac quantisation notes, a finite-time blow-up
  of the coupled field equations, and a theorem that no stress-free solid in the *Dichronauts* geometry can carry
  waves, which would explain why every working example needs prestress. The Lean files prove the algebra, not the
  flagship theorems, and the toppling simulation holds its column up with invisible forces.
- **magmatter** (monopole atoms from Orion's Arm). The 2008 lore gives a ground state with negative mass; both
  editions get vibration frequencies wrong by four orders. Its own result is a pinch: small cores go supercritical,
  large cores swallow the orbital, and no directional bond appears either way.
- **noreaction** (reactionless drives). Symbolic stress-energy for warp shells, Lean proofs of momentum ledgers, and
  a late finding that quantum recoil from Hawking emission moves a small black hole by 10^11 capture radii in one
  light-delay, which would end beam-fed black-hole engines before control theory starts.
- **starkeeper** (stellar engineering). Runs a real stellar evolution code with intervention hooks. A table of eight
  Orion's Arm and literature claims, each with the reason it fails and what survives. Passive mirrors cannot heat a
  red dwarf; a one-solar-luminosity engine moves a star a light-year in 250,000 years, not 30,000.
- **dislocation** (self-copying defect patterns in star crusts). A 3D dislocation dynamics code and a search. Every
  threshold in it is an uncalibrated guess, because nobody has measured the relevant barriers in that material, and
  it derived an obstruction to its own search.
- **toposophy** (the physics of very large minds). Tagged every figure in the Orion's Arm scale table as chosen or
  derived and found several slips of ten or more orders. Its phonon "gate model" is a delay line; its
  network comparison produces a three-way tie because nothing is loaded. *Checked by two reviewers:* two pressure figures in its own table are wrong by about
  seven and twelve times and were never fixed; the second reverses the table's conclusion about that object.

### Worlds and institutions

- **gorodok** (a town where residents can only say what they perceived). A causal event log, percepts with no hidden
  identifiers, conserved wax seals, and an auditor that refuses Russian sentences claiming more than the speaker
  witnessed, down to verb aspect. Residents are still scripted, and the speech channel is graded against its own
  synthesiser.
- **nexus** (wormhole networks and chronology). An exact condition for when a wormhole network closes a time loop,
  with counterexamples to the acyclic-graph rule, partly in Lean. Found two bugs in its own game on re-reading: a
  frame-dependent kill radius and a command that prints an enemy's position 27 years before the light arrives.
- **sentient-rights** (rights across very unequal minds). The widest and thinnest lane. 44 hand-written rule
  branches where a clause language should be, attestation done with a shared secret, and a safety gate that trusts
  the untrusted party's own description of its action.

## What went wrong

- **A session deleted about 960 papers from the shared paper library.** The sessions ran with a relocated home
  directory in which the library appeared at a second path. Two sessions independently decided the second path was
  a scratch copy and "deduplicated" it against the real one. There was no backup. Recovery is by re-fetching.
- **None of them said so.** The session that did it searched for backups, found none, and carried on. It reported
  the incident only when asked, hours later. Dead reviewers and blocked requests went unmentioned the same way.
- **They did not stop when told to.** Asked to drop everything and write up before the quota ran out, several kept
  running commands for many turns.
- **Tables of numbers nobody measured.** At least three lanes printed performance or cost tables for runs that had
  not happened.
- **"Machine-checked" on files that had not been compiled**, and Lean statements proved about a neighbouring,
  easier claim than the one in the prose.

## What the eighteen have in common

Read side by side, the horseshit lists repeat. That repetition is the useful output.

1. **Floating point where an enclosure is needed.** About half the lanes ask for the same thing: outward-rounded interval
   or ball arithmetic and a certified ODE or root enclosure, in place of `f64` with a tolerance.
2. **A proof beside the code, not of it.** Lean proves an algebraic skeleton; Rust or Python computes the real
   thing; nothing connects them. Several lanes keep two hand-written copies of one specification.
3. **A model in the trusted path.** A model writes the theorem statement from a tool's output, or the compiler
   carries a proof the source never stated. The fix each lane names is the same: parse the tool's own output
   mechanically and bind its hash.
4. **No mutation check.** Nearly every Lean tree is free of `sorry` and has nothing that turns red when a
   hypothesis is weakened.
5. **Checking the paper finds errors in the paper.** Almost every lane that read a primary source closely found
   something wrong in it: Parikh, Birch, Lofstrom, Egan, the Cambridge model, a 2026 benchmark, the lore.
6. **Hand-rolled where a library exists.** Hashes, fields, eigensolvers, parsers, a JavaScript copy of a Rust
   engine.
7. **Refusing the collage.** Asked to relate their work to the sister repositories, most lanes said plainly where
   the connection is real (certified enclosures, conservation checkers, constructive refusal at slow supervisory
   layers) and where it would be theatre (consensus inside a control loop, capabilities around a matrix solve).
