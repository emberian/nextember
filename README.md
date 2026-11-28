# nextember

Eighteen attempts at things that were proposed long ago and never built, each one a small research project run by
language models over a single night and morning (27 to 28 November 2026), plus the search that found them.

Some are mathematics (can a page of a Soviet textbook, in Russian, be the source code of a machine-checked proof?),
some are physics (what chemistry exists in a magnetic field strong enough to reshape atoms?), some are worlds
(a town whose residents can only say what they saw). Each lives in its own repository at
`github.com/emberian/<name>`. This repository is the map.

## Read this first: how much to believe

Almost everything below is what the models report about their own work. After each round an independent reviewer
read the files and the logs, and where the reviewer saw the evidence (a build log, a results file, a theorem
statement) this page says **seen**. Nothing here has been re-derived by a person or rebuilt from scratch, several
projects have never been compiled as a whole since their last merge, and the first round was caught overclaiming
often enough that the second round was largely about fixing that. Treat every number as a claim with an address.

## The most interesting things so far

- **A textbook that argues with its authors.** A proof engine reading Kolmogorov and Fomin in the original Russian
  refuses the step the authors say "follows at once" from a well-known inequality, then accepts each link of the
  longer argument they supply straight afterwards. (`ochevidnost`, seen)
- **Two translations of one problem that are not the same problem.** Six open problems from a Russian group-theory
  notebook were formalised separately from the Russian and from an English reading. Five are proved equivalent. The
  sixth differs, and inserting one Russian word reconciles them. (`ochevidnost`)
- **A way for "2^1000 is not a feasible number" to be a theorem and not a decree.** In a logic with several number
  series, the standard refutation of feasibility fails at a line the checker can name; give the attacker more and
  it succeeds in 351 lines; Esenin-Volpin's own 1981 idea of grading the successor blocks that too. (`feasnum`)
- **A supercompiler applied to itself produces a compiler.** Seven rules, compared rule by rule with a hand-written
  one of fifty-one. There is a catch, which the project states: one step had to be made "offline" for it to
  terminate. (`turchin`)
- **Stars that drift make time machines.** Put the wormhole network of a well-known science-fiction setting on 126
  real stars with their measured velocities, let each builder synchronise clocks in its own star's rest frame, and
  a closed time loop appears at thirteen relays. (`nexus`)
- **A warp bubble, given real matter, falls apart.** When the exotic matter obeys its own equations instead of
  being prescribed, the bubble becomes "a dispersing signed-radiation rocket" that conserves momentum at every
  radius. Nothing moves as a unit. (`noreaction`)
- **Chemistry in huge magnetic fields has a laboratory twin.** Two reviewers independently pointed out that a pair
  of donor atoms in gallium arsenide at about 15 tesla is already in the "strong field" regime, with a bond of about
  2 kelvin that should show in the far infrared. (`strongfield`)
- **A language model you can run with a pencil.** Weights of −1, 0 and +1, no multiplication, no division, no
  square roots, and nearly the same quality on paper as its floating-point twin. (`femtosecond`, seen)
- **Consent can be valid-looking and worthless.** If the weaker of two minds cannot tell two situations apart, the
  stronger can steer into the harmful one and collect a freely given, properly signed agreement. So consent across
  a gap in understanding is only valid if the weaker mind can check the claim against a commitment to the actual
  situation. (`sentient-rights`)
- **Hearsay cannot gain confidence.** A machine-checked theorem for a simulated town: if testimony passed the audit
  and nobody lied, no listener ends up more confident than the original witness's senses justified. (`gorodok`,
  seen)
- **A computer algebra system that contradicts itself.** One row of a widely used system's table of inverse
  hyperbolic functions gives answers of opposite sign depending on which entries you combine, on every branch.
  (`casaudit`)
- **A launch loop's "impossible" walls were a 1985 parts list.** Derived from first principles instead, the limits
  are different ones: a minimum turn radius for a superconducting rotor of 1.4 km at 20 kelvin, and a suspension
  that rides through hundreds of failed magnets where the original design survived three. (`launchloop`)

## The eighteen

For each: the question, where it stands, and what is open.

### Mathematics, logic and languages

**ochevidnost** : *Can a page of a Soviet analysis textbook, in Russian, be the source of a Lean proof?* After
Glushkov's Evidence Algorithm of the 1960s. The first section of Kolmogorov and Fomin is transcribed verbatim and
read inside the proof assistant itself; a four-level "is this step obvious?" engine has been measured against five
pages of the book; one of Arnold's problems is proved from its Russian statement. **Open:** the engine's rules were
written with those pages in view, so it needs measuring on pages it has not seen.

**feasnum** : *Esenin-Volpin held that numbers like 2^1000 are not feasible. Can that be a proof system that
runs?* The first round found that five known formalisations all assume the conclusion somewhere. The second built
one that does not: several number series, partial operations, a graded successor, with soundness and completeness
proved. **Open:** the set-theory half, and overclaims an outside audit listed.

**turchin** : *Turchin's supercompiler, written in Lean, applied to itself.* It now terminates on itself and
emits a small compiler. Along the way: the inherited correctness theorem was false, the usual explanation of why
self-application fails was wrong about which obstacle comes first, and the stopping rule everyone uses is not what
it is said to be. **Open:** can it terminate without the offline step, and does that step matter?

**alchemy** : *Fontana's artificial chemistry, where molecules are programs, with conservation laws and energy.*
The chemistry now has reverse reactions and a measured entropy production that matches theory. Separately, the
standard evaluator for cubical type theory was instrumented on a notoriously expensive computation: it repeats
itself about 150 times over and its cache never hits. **Open:** life from an unseeded soup; fixing that cache.

**casaudit** : *Find real wrong answers in computer algebra systems and certify each against Lean.* Twenty-five
findings, now sorted by whether the system broke its own documented promise. One system's whole table of inverse
functions was audited rule by rule. Two classic integrals are certified to have no elementary antiderivative.
**Open:** parts of this are not yet compiled by the default build.

**femtosecond** : *A transformer's forward pass done by a crowd with pencils, checkable for less work than
doing it.* The pencil-friendly model exists. A proof that one person can check with dice exists and survived
attempts to forge it, but checking currently costs more than computing. **Open:** the design that would make
checking cheap is written down and not built; nobody has timed a real person.

### Physics

**strongfield** : *What chemistry exists in magnetic fields that reshape atoms?* A quantum chemistry code that
matches a recent benchmark on all nine published cases, a new basis for the middle range of field strengths, and
the laboratory route above. **Open:** the result the project exists for, the first chemical reaction barrier
computed in such a field, has not been produced; one test case is still slightly off; the new basis gives some
answers that are too low to be right.

**saltwater** : *Zubrin's nuclear salt-water rocket: does it work as a steady machine?* (Steady-state physics
only.) The original bare-pipe design is nowhere near critical. Old Oak Ridge measurements show the fuel solution
separates into two liquids before it boils. **Open:** how much energy a reflected design can put into its
propellant, which is the number that decides the question.

**launchloop** : *Launch loops and orbital rings are held up by fast-moving mass. Can they be controlled?* Two
results that do not depend on hardware (some motions cannot be controlled from inside; damping the wrong velocity
feeds the instability), a first-principles map of what any suspension must supply, and a local controller.
**Open:** none of the second round has had an outside review.

**orthogonal** : *Greg Egan's two invented physics, checked and pushed further.* In the universe with four
space-like dimensions, the runaway found in the first round is tamed by the exclusion principle for a single
point but can still "flare" along a chain. In the universe with two times, exact conditions for when matter can
exist and stand up. **Open:** whether matter built from that world's own forces satisfies them.

**magmatter** : *Science fiction builds super-strong matter from magnetic monopoles. Is there any chemistry?*
Atoms across seven models of the monopole core, pairs of atoms that become unstable when brought together (as
heavy nuclei do in collisions), and a field-theory model in which the simple case repels and a richer one binds.
**Open:** the periodic table itself is still not written down.

**noreaction** : *Reactionless drives, warp shells and black-hole engines, held to a momentum ledger.* The warp
result above; a sharp lower bound on the negative mass a "pocket" drive needs; black-hole feeding redone with the
same physics for absorption as for emission. **Open:** one matter model has been tried; one that holds together is
the real question.

**starkeeper** : *Engineering a star: lifting mass off it, keeping it young, lighting a gas giant.* Thirty
stellar-evolution runs, the seismic signature that would give away a star kept artificially young, and survival
statistics for long-lived fuel stores. **Open:** the central measurement (how the Sun responds to being pushed at
different rates) was still running when the work paused.

**dislocation** : *Can a pattern of crystal defects in a dead star copy itself?* Asked without prompting, two
different models put the copying at the surface where the crystal grows. A model of that surface splits one defect
into two that coexist briefly and then close: not yet a replicator, and it says so. **Open:** exactly that.

**toposophy** : *The physics of minds the size of moons and stars.* A fictional scale of ever-larger minds was
audited (several figures were wrong by ten or more orders of magnitude), then replaced by an optimiser over 39
orders of magnitude in mass. **Open:** an actual logic gate in the proposed medium, not just a signal path.

### Worlds and institutions

**gorodok** : *A town whose residents can only say what they perceived, were told, or worked out.* Residents act
for themselves, speak through a real speech synthesiser and are heard through a real recogniser, and in two towns
that differ by one witnessed moment they say different things two days later. **Open:** an outside audit has found
holes in how residents rule suspects out.

**nexus** : *Wormhole networks without time machines, and games played inside light cones.* The exact condition
for a network to stay free of time loops, the real-stars result above, and a game about wrecking an opponent's
network by adding one link. **Open:** the market and the government that such a network would need.

**sentient-rights** : *What do minds of very unequal power owe each other, written so a machine can check it?*
The first attempt was a table of rules. It was thrown away and restarted on a proposal from another model: treat
each encounter as a game, and derive obligations as the conditions under which a chosen protection can actually be
kept. **Open:** nearly everything; this is the youngest and, to its owner, one of the most interesting.

## How this was made

1. **The search.** Runs from six model families were sent into old programming-language forums, mailing lists,
   Soviet technical literature and science fiction to find ambitious ideas that were proposed and dropped. A second
   set of readers judged which were promising and not merely shiny. (`crawl/`, `promising/`)
2. **First round.** Eighteen of the finds became repositories. One model per repository worked for about two and a
   half hours, then wrote a file called `HORSESHIT.md` listing what in its own work was still fake. (`wave1/`)
3. **Review.** Each project got a long outside review: where its ambition had shrunk, which assumptions it had
   inherited from its source and never questioned, and where its account did not match its files.
4. **Second round.** The original model became a conductor; a different model did most of the building, in several
   passes; others reviewed without being told the house view. The largest gains came from dropping an inherited
   frame: a crystal that never grows, a galaxy that holds still, a parts list from 1985. (`wave2/`)
5. **Harvest.** An independent reader per project moved finished work onto the main branch and recorded what it
   had seen evidence for.

It is paused. Some work was cut off mid-pass, a few branches are unmerged because merging them needs a decision
about the mathematics, and some long computations were still running. `wave2/README.md` lists these per project.

## What is in this repository

- `wave2/README.md` : **the detailed current state**, project by project, with what was seen and what is open.
  `wave2/<name>/` holds each project's current README and its own list of what is still fake.
- `wave1/` : the same after the first round, kept as it was, including what went wrong.
- `crawl/` : the search: catalogues of finds, each with a source and a quotation. `crawl/00-BRIEF.md` is what the
  searchers were asked. Facts outside the quotations are unchecked.
- `promising/` : verdicts on which finds were worth pursuing.
- `substrate/` : each model family on what machinery the finds have in common.
- `terminals/` : the one-page starting notes written before the repositories existed. One has no repository yet:
  self-timed circuits after Varshavsky.
- `notes/READING.md` : an index of every catalogue.
- `symposium/`, `ember/`, `sig/`, `ember-spirit/`, `campaign/` : earlier dossiers and reference material from the
  same workshop.

`./sync.sh` re-collects everything from its sources. Most documents here were written by models; where they
describe what a system is or does, check the code.
