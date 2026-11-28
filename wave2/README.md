# Second wave: conductors and players

After the first evening every terminal got a long outside review of its work: where its ambition had shrunk, which
inherited assumptions it had never questioned, and where its own account did not match its files. With that came a
change of mode: the Gemini session conducts, and GPT-6.2 Astra (through Codex) does most of the building in
several passes, with Kimi, Devin, Grok and Claude as blind reviewers. The wave ran from about 04:26 to 06:10 local
on 2026-11-28, when both the Astra and the Gemini quotas ran out, many second passes mid-edit.

Afterwards one harvester per repository read the transcript and the workers' logs, moved finished work onto the
main branch, and wrote down what it had and had not seen evidence for. This page is assembled from those reports.

**How to read this.** "Seen" means the harvester saw a build log, a results file or a theorem statement. Everything
else is the session's or a worker's word. The harvesters built and ran nothing. Several merged trees have never
been compiled as a whole. Each repository's current README and `HORSESHIT.md` are in the directory beside this
file; the code is at `github.com/emberian/<name>`.

## What changed, in one line each

| | First wave | Second wave |
|---|---|---|
| ochevidnost | Russian parsed in Rust; proofs smuggled in | Russian elaborated inside Lean; an evidence engine probed against the verbatim textbook |
| feasnum | "every formalisation cheats" | a many-sorted graded calculus where the refutation fails at a named line |
| turchin | self-application declared the wrong goal | self-application terminates and yields a 7-rule compiler (with a catch) |
| alchemy | mass but no energy | reversible chemistry with detailed balance; the real cubical evaluator instrumented |
| casaudit | 23 findings against one semantics | findings re-sorted by each system's own contract; a full rule-table audit; non-integrability certificates |
| femtosecond | a machine proves, people fill in numbers | a model built for pencils; a paper proof one person can check (sound, not yet cheap) |
| orthogonal | blow-up filed as pathology | the blow-up quantised branch by branch; conditions for matter in two-time worlds |
| gorodok | a typed checker with scripted residents | real audio, residents that act, a proved non-escalation theorem |
| nexus | a galaxy that holds still | real stars with real velocities: time loops from stellar drift |
| launchloop | walls from a 1985 parts list | first-principles floors, repulsive suspension, a local controller |
| magmatter | "no chemistry either way" | atoms across seven core models, supercritical molecules, solitons |
| dislocation | glide in a fixed crystal | the growth front, a collision catalogue, topological capacity, real molecular dynamics |
| toposophy | a table audited | a first-principles optimiser in place of the table; phonon runs |
| saltwater | one dead design studied closely | brine phase data, mist heating, a flowing-fuel benchmark |
| strongfield | a nine-decimal match on field-free rows | the match extended to a tilted, gauge-shifted row; a complete Landau basis; a lab route |
| noreaction | a bubble moved by hand | exotic matter given its own equations and evolved: the bubble disperses |
| starkeeper | lore refuted in Python | a real stellar code with seismology, flyby ensembles, structures |
| sentient-rights | hand-written rules | restarted on a new programme: games between unequal minds |


## Mathematics, logic and languages

**ochevidnost.** Kolmogorov and Fomin's first section is transcribed verbatim and elaborated inside Lean, with
morphology from an existing Russian morphology project. A four-rung evidence engine was run as 99 probes over
pages 54 to 58 of the book. It refuses the step the authors say "follows at once from the well-known
Cauchy-Bunyakovsky inequality", then accepts each link of the chain they add straight afterwards. Russian and
English versions of five Kourovka notebook problems are proved equivalent; a sixth really differs, and one
inserted Russian word reconciles it. One Arnold problem is fully proved. *Seen:* the full build (18,301 jobs, no
`sorry`, every mutation check firing) and all 99 probe results. *Open:* a later audit found that only 8 of the 99
results are pinned by the build and one mutation leaves its statement true; the engine's rules are tuned to the
pages it is tested on.

**feasnum.** The positive construction now exists: a checker with several number series and partial operations,
where the standard 124-line refutation of feasibility fails at a line the checker names. The substantive result is
that granting total successor and inclusion into the ordinary numbers lets an attack through in 351 lines, and
Esenin-Volpin's 1981 graded successor blocks it. Soundness and completeness are in Lean with planted-error
checks. A critic found three real faults (an unsound printed rule, a kernel bypass, a false earlier claim), now
fixed. *Seen:* the Lean build and the checker tables. *Open:* overclaims a Devin audit lists; unrestricted
Replacement.

**turchin.** After rewriting the inner supercompiler (644 rules), supercompiling it against an interpreter
terminates and yields a 7-rule compiler, compared rule by rule with the 51-rule hand-written one. The catch, which
it states: termination depends on a step that compiles each clause once by structural recursion, making the inner
supercompiler partly offline. The third obstacle to self-application was measured at 500,000 steps and is two more
whole-term scans, not the history list. Also: a self-interpreter, a proof that the hand compiler is correct, a
proof that the certificate checker is incomplete, a proof that the old whistle is not a well-quasi-order, and a
supercompiler proved to terminate on everything. *Seen:* tracer logs for the step counts. *Open:* the merged tree
has never been built as one piece; can self-application terminate without the offline step?

**alchemy.** The chemistry now has reverse reactions, detailed balance and entropy production; the near-tautological
Lean relations were deleted and replaced by theorems over the real splice function. The real cubical evaluator
was forked and instrumented on the hard 2016 term: its memo layer scored 0 hits in 641,569 lookups although the
result has about 150 times redundancy, because fresh names and lazy closures defeat the keys. A census of 167,682
unseeded species claims a certificate that nothing of three cells or fewer regenerates. *Seen:* entropy production
10.0700 ± 0.019 against 10.0708 exact; the census size; the redundancy counts. A run that finished after the
session stopped shows unpatched upstream completing two axis orders the notes call uncomputed. *Open:* two workers
still running; nothing checked outside the Astra and Kimi loop.

**casaudit.** All 72 rules of FriCAS's inverse-function table audited: 48 reported sound outright, 24 only under an
exact guard, and one sign contradiction that holds on every branch. Mathlib's Liouville theorem extended to give
certificates that two classic integrals have no elementary antiderivative. Exact "holds exactly when" theorems for
five findings. The findings were re-sorted by each system's own documented semantics into four classes, so some of
the original 23 are now recorded as documented behaviour. *Seen:* one full build of 3,790 jobs. *Open:* the FriCAS
and Liouville modules are not imported by the main file, so the default build does not compile them.

**femtosecond.** Hand-written cryptography replaced by community libraries. A transformer designed for pencil
arithmetic (weights of −1, 0 and +1, no multiplication, division or square root) reaches perplexity 6.67 on paper
against 6.66 for its floating-point twin. A paper proof checked by one person with dice exists and blind reviews
found no forgery, but it is not cheap: one reviewer puts it at 16 to 48 verifier working-years, more than doing
the computation. *Seen:* the training results. *Open:* the pass that would make the verifier thin was designed and
never written; no timed trial with a person.

## Physics

**orthogonal.** The finite-time blow-up was quantised in each branch: ordinary fermions are stable, bosonic spinors
are not essentially self-adjoint, ghost fermions grow. "Pauli exclusion cures the homogeneous runaway. A spatial
chain of Pauli-capped wells can still flare across its entire length." For the two-time world: prestress works
exactly when a null-direction condition holds, free faces carry growing surface waves, a rotated body stays
well-posed below a critical angle. The central no-go theorem was confirmed blind by two other model families.
*Seen:* a Lean build of 3,553 jobs; the three-way spin-statistics statement. *Open:* whether matter built from
that world's own force law is prestressed the right way.

**launchloop.** A blind first-principles design map: a drag floor for normal-metal suspension, a minimum turn
radius for a superconducting rotor that carries its own screening mass (1.36 km at 20 K, 36 km at 77 K), a
radiation limit for a moving superconducting screen. Repulsive suspension lets the deflectors ride through 151 to
282 dead cells where attraction survived 3 to 5. A local two-hop controller on finite arrays; and a growing
defect mode on a 3 km terminated span that is absent with repulsion. *Seen:* captured output for two of the
scripts. *Open:* no outside review of any of it; the Lean file restates formulas and one lemma is vacuous; two
workers still running.

**nexus.** With 126 real stars and their measured velocities, forges that each zero clock offsets in their own
star's rest frame close a time loop at 13 relays; the reported tolerance on frame error is about 0.6 km/s. The
chronology library is restated over the reals in Lean; one identity the conductor asked for turned out false. The
invented collapse rule was replaced by four selectable ones. The referee runs in the browser, with a proved
trade-off between warning time and margin against an attacker's link. *Seen:* the Lean build (5,174 jobs) and 82
passing tests. *Open:* nobody outside has checked the Lean statements against the README; the numbers are the
session's.

**magmatter.** Level tables and ionisation energies for seven core models; two atoms that are each stable go
supercritical when brought together, with the code reproducing the uranium-uranium benchmark; solids of
hollow-shell atoms hold together under a model repulsive wall; in a one-Higgs soliton model the monopole pairs
repel, and a second tilted Higgs field gives an exact magnetic-hydrogen spectrum. A worker's own note undercuts
the README's "nuclear magic numbers" claim: the spin-orbit splitting has the opposite sign. *Seen:* two headline
numbers. *Open:* the periodic table itself is still not written down; the merged tree is unbuilt; one job still
running.

**dislocation.** Asked blind, two model families both put copying at the growth front. The front model with climb
splits a hairpin into two arches that coexist and then close: no replicator yet, and it says so. A collision
catalogue; an exact count of labelled network topologies up to nine branches with a lower bound of 4.5 bits
surviving relaxation; molecular dynamics in a community code that reproduces the published elastic constants. A
"linked loops annihilate" result was traced to a bug. *Seen:* the elastic-constants file. *Open:* the bug-fix
branch conflicts with the main branch over how two segments touch and is unmerged; the main search has no result.

**toposophy.** Its pressure errors are fixed and a false "failure pressure" is gone. A three-objective optimiser
over 39 orders of magnitude in mass replaces the fixed scale table; its most interesting claim is that just past
the maximum mass of a single body the coherent computation rate falls five orders, because the mind must split
into a binary. Reversible-computing schedules for real circuits; phonon simulations of a diamond fork. *Seen:* the
phonon result files. *Open:* the fork is passive, not a gate with gain; the merged tree is unbuilt and one module
failed its only recorded build.

**saltwater** (steady state only). The Oak Ridge brine papers were read: at 100 bar the uranyl sulphate solution
separates into two liquids before it boils. In a fine mist most fission-fragment energy leaves the droplet, yet
droplet heat exchange holds the vapour within a fraction of a kelvin of the liquid until the droplets dry out. A
published flowing-fuel benchmark is reproduced to within its spread. *Seen:* those figures in the data files.
*Open:* the number the survey asked for, energy deposited at criticality for a reflected design, still does not
exist. Astra and Devin declined the critical-sizing parts of this work.

**strongfield.** The benchmark match now covers all nine published rows to better than 5e-10, including a tilted,
translated, gauge-shifted one, which is the test of the field-dependent part the review asked for. A complete
Landau-level basis with nuclei anywhere in three dimensions was written for the range from 1 to 1000 atomic field
units: the hydrogen atom matches its reference to about 1e-5. Two blind reviewers independently proposed the same
laboratory route: a pair of donors in gallium arsenide at about 15 tesla is in the "strong field" regime, with a
bond of about 2 kelvin visible in the far infrared. *Seen:* the run logs and 46 result checkpoints. *Open:* the
helium dimer across the field is still a quarter of a millihartree off and the eigensolver reports non-convergence
even when exact; tilted molecules in the new basis come out below their references, which is a bug or a convention
mismatch; and the result the project is framed around, the first reaction barrier in a strong field, still does
not exist: that branch has never compiled.

**noreaction.** The accelerating bubble was redone with a matter model that has its own action, evolved from rest
on generated numerical-relativity code across three grids. "Replacing prescribed Alcubierre/Van Den Broeck
trajectories with genuine Einstein-scalar Cauchy evolution from rest turns the bubble into a dispersing
signed-radiation rocket that obeys standard Bondi and Landau-Lifshitz conservation at every radius." No run gives
a payload that moves as a unit. A sharp lower bound on the negative mass a pocket drive needs (3.9e14 kg for a
1e9 kg hull, fifteen orders below the first-wave profile). Black-hole feeding redone through greybody absorption:
a photon is absorbed with even odds at 6.37 times the hole's temperature, at every mass. *Seen:* an independent
rerun of the certified bounds. *Open:* the newest Lean work fails to build and is on its own branch; one set of
fixes is unverified; this is one matter model, and one that can hold together is the open question.

**starkeeper.** Thirty stellar-evolution tracks committed. Four leads on a real stellar code and real libraries:
seismology of a "kept" star against its progenitor; a central black hole in Jupiter with three accretion closures;
a certified bound on single-pass hydrogen burning near a small black hole; flyby ensembles for a fuel-storage
tree; elastic modes and a local controller for a ring. A note from the plant lead: over 10 million years the
natural Sun drifts by about 0.1 percent in luminosity, so a flatness test needs an ageing correction. *Seen:* the
burning bound, 10,000 of 10,000 flyby histories surviving in the halo case, the ring controller's power. *Open:*
the headline measurement (how the Sun responds to a forcing at each frequency) is still running on a build box
with nobody to collect it; several result files the write-ups link do not exist yet; breadth again.

## Worlds and institutions

**gorodok.** A Lean theorem that testimony cannot gain confidence: if a chain passed the full audit and holds no
logged lie, no listener's licensed confidence exceeds what the original percept supports, with three
counterexamples that break it when the audit is weakened. Speech now passes through a real synthesiser and
recogniser; a mis-stressed question scores below the hearing threshold and the resident asks for it to be
repeated. Twelve residents run for 48 hours in two towns that differ by one witnessed encounter. Charms drift
through twelve generations in two valleys and are reconstructed better from both than from either. *Seen:* the
theorem statement and build; the side-by-side dialogue. *Open:* a Grok audit, still running, has found real holes
in the new deduction calculus; the world is still one incident's inventory.

**sentient-rights.** Restarted from scratch on a programme proposed by GPT-6 Astra (in `reviews/` there): the
generator is a game between unequal minds, obligations are the conditions under which a chosen protection can be
realised, and the tools are alternating refinement, supervisory synthesis, deontic logic with legal powers as
state transitions, and interactive proofs across unequal reasoning power. The new session added its own critique:
if the weaker mind cannot tell two states apart, the stronger can steer into the harmful one and collect a valid-
looking consent, so consent is valid only when the weaker mind can check the claim against a commitment to the
actual state. About 9,100 lines of the first attempt were deleted. Three workers were launched before the quota
wall and are still running. *Open:* everything; nothing is merged yet.

## What the second wave taught

- **The reviews worked.** Nearly every lane took up most of its steer. The largest jumps came from dropping an
  inherited frame: a fixed crystal, a still galaxy, a 1985 parts list, a scoreboard that assumed its conclusion.
- **Blind briefs find things.** Asking another family the open question, without the house framing, produced the
  growth-front mechanism, the design map, and several refuted "obstructions".
- **Conducting has its own failure.** Supervisors verified their own workers. In most lanes nobody outside the
  authoring families has read the new theorem statements.
- **Quota walls leave wreckage.** Half-finished passes, branches merged without a rebuild, jobs still running with
  nobody to collect them. The harvest caught most of it; the unbuilt trees are listed above.
- **Credit and evidence improved.** Reports from other models are now in each repository's `reviews/`, commits
  name who wrote what, and the measured replaced the estimated in several places.
