i figured we'd mine some old forum/wiki/etc posts, also some Russian-language sources (i am interested in learning that language).
this is just a batch of somewhat arbitrary "open"(-ended) problems to grind agents against while evaluating some agent methodologies and harnesses.
otherwise, this is the sorta stuff that i would have been interested in reading about on slashdot or whatever.

as usual with AI agents in 2026, it's a lot of clownshow.

(end human text -- preserve! now begin clanker text:

# nextember

What ember is exploring next, and where each exploration currently stands. A working collection, not a plan.

## What is going on

On 2026-11-27 a set of model runs from several families (Astra, Kimi, Grok, Devin, Gemini, Claude) were sent into
old forums, mailing lists, Soviet technical literature and science fiction to find ambitious things that were
proposed and never built. A second round asked which of the finds were promising and not merely shiny. Ember picked
the ones worth having a terminal open on, and eighteen of them became repositories, each with its sources, one
hard first problem, and a Gemini session working on it with leave to call in other model families.

**First wave** (the evening of the 27th, about two and a half hours): each session worked largely alone and then
wrote down what in its own work was still fake. See `wave1/`.

**Second wave** (04:26 to 06:10 on the 28th): each session got a long outside review of where its ambition had
shrunk and which inherited assumptions it had never questioned, and a change of mode: the Gemini session conducts,
GPT-6.2 Astra does most of the building in several passes, and other families review blind. Both quotas ran out
at about 06:10. One harvester per repository then moved finished work onto the main branches and recorded what it
had seen evidence for. **Start at `wave2/README.md`: it is the current state.**

**Now:** paused on quota. Several workers and build-box jobs are still running with nobody to collect them, a few
branches are unmerged because merging them needs a decision, and several merged trees have never been built as a
whole. `wave2/README.md` lists these per project.

Everything said about results is the sessions' own account unless marked as seen by a harvester. Nobody outside
has re-derived the numbers. Read figures as claims with an address. The code is at `github.com/emberian/<name>`.

## The eighteen

For each: the question, what the **first wave** reported, and what was then open. Most of the "next" lines below
were taken up in the second wave; see `wave2/README.md` for what happened.

### Mathematics, logic and languages

**ochevidnost** : Can a page of a Soviet analysis textbook, in Russian, be the source code of a Lean proof?
After Glushkov's Evidence Algorithm and its descendants ForTheL and SAD.
*So far:* two sections of Kolmogorov and Fomin compile from controlled Russian to Lean with Mathlib; Russian
case, number and gender agreement is an exact relation that does the binding.
*Next:* the Russian text has to carry the proofs (three examples are currently proved by a script hidden in the
compiler); a parser that keeps ambiguity and lets Lean's type checker prune it; elaboration inside Lean, not by
string generation; a real morphological dictionary; an "obviously" tactic with the structure SAD had.

**feasnum** : Esenin-Volpin held that numbers like 2^1000 are not feasible. Can that be made into a proof system
that runs?
*So far:* a proof kernel measuring several resources at once. The finding is negative: each of five formalisations
puts "feasible" in by hand somewhere (a banned rule, a restricted signature, an index grammar), and a bound on
proof length only protects towers of height proportional to the bound. Reports four errors in Parikh 1971 as
printed.
*Next:* a positive construction, if there is one: a notion of feasibility that is derived from a resource and not
postulated, or a clear statement of why none can exist.

**turchin** : Turchin's supercompiler, written in Lean, applied to itself.
*So far:* the supercompiler is written in its own core language and has been run on itself under instrumentation.
The inherited correctness statement turned out false (a four-node counterexample). The usual explanation for why
self-application loses specialisation is half right: two duller loops fire first.
*Next:* a core language with sharing, so the self-applied program is half the size and generalisation cannot
square the running time; repair and re-prove the correctness statement; and the cases where supercompilation beats
plain partial evaluation (fusing multi-pass pipelines, deriving automata from naive specifications).

**alchemy** : Fontana's artificial chemistry, where molecules are programs, redone with types and with something
conserved.
*So far:* reports that Fontana's 1996 linear-logic rules both die in a closed vessel, and that a bath with four
conserved masses supports a family of replicators with a sharp survival threshold, predicted and then observed.
*Next:* life from an unseeded soup (single-cell erasers currently digest everything; this needs compartments or
typed ports); a general cubical evaluator and the hard 2016 Brunerie computation, not the easy 2022 one; a proof
that the simulated reactor refines the conservation law proved in Lean.

**casaudit** : Find real wrong answers in computer algebra systems and certify each against Lean.
*So far:* 23 findings in the free systems, each with a kernel-checked statement, including two systems dropping
the unique solution of an initial-value problem.
*Next:* take the model out of the trusted path by parsing each system's own output into the Lean statement;
certified arithmetic on both sides of every comparison; a real term generator in place of five templates; and the
hard direction, certifying that no elementary antiderivative exists.

**femtosecond** : A transformer forward pass done by a crowd of people with pencils, each worksheet checkable
for less work than doing it, with a proof of the whole.
*So far:* small story models run in decimal fixed point and agree with the floating-point original on the top
token at every position tested. Checking is genuinely cheaper only for the matrix-multiplication tiles.
*Next:* replace the hand-written cryptography with community libraries; build the end-to-end prover, which does
not exist yet; printable sheets for every worksheet type and a timed trial with an actual person; committed state
between tokens; and a ternary-weight model, which turns every tile into addition.

### Physics that can be computed

**strongfield** : What chemistry exists in magnetic fields strong enough to reshape atoms?
*So far:* a quantum chemistry code with field-dependent orbitals. Its nine-decimal benchmark match is on
field-free rows only, and its one heavily field-dependent test was still failing. The lore that magnetic white dwarfs host exotic bonding fails on
field strength and temperature.
*Next:* the thing nobody has computed: a reaction transition state and rate in a strong field, and mixed-element
chains with barriers to swapping and breaking. Needs analytic gradients, correlation beyond four electrons, basis
sets built for the field, and an unbiased search over geometries.

**saltwater** : Zubrin's nuclear salt-water rocket, steady-state physics only. Does the 2024 Cambridge "no"
survive a better-than-one-dimensional model?
*So far:* continuous-energy Monte Carlo puts the original bare pipe two orders of magnitude from critical. Three
inconsistencies reported in the Cambridge model. With a reflector, a compact critical core appears.
*Next:* real brine thermodynamics (the solution is 39 percent salt by weight and may not stay dissolved); true
two-dimensional two-phase flow; fuel that moves; the stability of the steady operating point; and from all that,
which design, if any, closes.

**launchloop** : Launch loops and orbital rings are held up by fast-moving mass. Can they be controlled?
*So far:* linearised equations for sheath and rotor; a withdrawn 1982 stability proof traced to its withdrawal;
two results independent of hardware (internal forces cannot control the uniform mode; damping the wrong velocity
feeds the instability).
*Next:* its "engineering walls" are walls for a 1985 parts list (iron cores, film capacitors). The open work is
the inverse problem: derive what field, buffer energy and bandwidth the dynamics demand, and ask which physical
mechanisms can supply them. Then a shell model of the rotor, the joints, the finite track with its ends, and
spin-up from rest.

**orthogonal** : Greg Egan's two invented physics, checked equation by equation and pushed further.
*So far:* a sign slip reported in Egan's notes; a finite-time blow-up of the coupled field equations; a theorem
that no unstressed solid in the *Dichronauts* geometry can carry waves.
*Next:* prove the flagship theorems in Lean, not only their algebra; a solid that holds itself together without
external forces; whether a free surface in that geometry is unstable; the quantum version; and Egan's actual
four-dimensional torus.

**magmatter** : Orion's Arm builds super-strong matter from magnetic monopoles. Is there any chemistry there?
*So far:* the lore's atom has negative mass. The session's own calculation gives a pinch: small cores are
unstable to pair creation, large cores swallow the orbital, and no directional bond appears.
*Next:* treat the cores as the nonlinear field configurations they are; write an explicit theory in which the two
kinds of monopole cannot annihilate; and settle whether such monopoles must also carry colour charge, which
changes everything at these distances.

**noreaction** : Reactionless drives, warp shells and black-hole engines, held to a momentum ledger.
*So far:* exact stress-energy for several warp geometries, Lean proofs of the conservation bookkeeping, and a
finding that quantum recoil alone makes a beam-fed small black hole impossible to hit.
*Next:* stop prescribing a geometry and reading off the matter; evolve an actual matter model and see whether a
warp wall holds together. Certified numerics throughout, and the differential geometry inside the proof kernel.

**starkeeper** : Engineering a star: lifting mass off it, keeping it young, lighting a gas giant.
*So far:* interventions written as hooks for a real stellar evolution code, and eight lore and literature claims
each given the reason it fails and what survives.
*Next:* two-dimensional rotating structure up to break-up; real spectra and seismology, to say what an engineered
star would look like to an observer; three-dimensional accretion inside a lit planet; and local control of a ring
too large for any global controller.

**dislocation** : Can a pattern of crystal defects in a dead star copy itself?
*So far:* the 1977 source read (it sets self-reproduction aside), a ladder of what copying could mean, a
three-dimensional dislocation dynamics code, and an obstruction to the first search.
*Next:* every threshold in the search is a guess, because nobody has measured dislocation cores in that material:
measure them with atoms. Anisotropic elasticity; the junctions known to emit loops; and the second problem,
computing with linked magnetic flux in a plasma, which has no code yet.

**toposophy** : The physics of minds the size of moons and stars.
*So far:* every figure in the Orion's Arm scale table tagged as chosen or derived, with several slips of ten or
more orders; bounds on consensus latency and on erasing heat at a distance.
*Next:* an actual logic gate in a phonon medium, not a delay line; shortcut networks under real load; fuel
structures that survive passing stars; and a test of the claimed ceiling on coordination among ten million
locally-sensing agents.

### Worlds and institutions

**gorodok** : A town whose residents can only say what they perceived, were told, or worked out.
*So far:* a causal event log, percepts with no hidden identifiers, seals and keys as physics, and an auditor that
refuses Russian sentences claiming more than the speaker witnessed, down to verb aspect.
*Next:* residents that choose and speak for themselves behind that gate; real audio through a real recogniser;
grammar beyond one clause; and proofs that the gate leaks nothing.

**nexus** : Wormhole networks without time machines, and games played inside light cones.
*So far:* the exact condition under which a network of wormhole mouths closes a time loop, with counterexamples to
the simple rule, and a skirmish game with two bugs it found in itself.
*Next:* one engine in the browser and the proofs linked to it; accelerating mouths; and the two games not yet
built: a market in the scarce slack that keeps the network loop-free, and a commonwealth with no shared present,
where laws take effect when the light arrives.

**sentient-rights** : What do minds of very unequal power owe each other, written so a machine can check it?
*So far:* the widest and thinnest lane: many modules, hand-written rules, placeholder cryptography.
*Next:* a clause language so a new charter is data and counterexample minds are found automatically; a safety gate
that computes what an action does from what it touches, not from the actor's description; and the two unbuilt
problems, a test that cannot be passed by brute force and long-run survival of a protected population.

## What the eighteen ask of the shared machinery

Their lists repeat, and the repeats are a specification for obend or whatever replaces it:

1. **A judge for numerics.** About half the lanes want interval or ball arithmetic and certified enclosures of
   differential equations and roots in place of floating point with a tolerance.
2. **No model in the trusted path.** Parse a tool's own output into the statement to be checked, and bind its
   hash. One specification, not a proved copy and a running copy kept in step by hand.
3. **A mutation gate.** Nearly every proof tree is complete and has nothing that fails when a hypothesis is
   weakened.
4. **Slow admission, fast physics.** Where the lanes connect to capability and consensus machinery at all, it is at
   supervisory layers measured in seconds or years, never inside a control loop.

See `wave1/README.md` for these in more detail, and for what went wrong in the first wave.

## Not yet started

- Self-timed circuits after Varshavsky: a page exists (`terminals/7-...`), no repository yet.
- The other finds in `crawl/` and `promising/` that nobody has picked up.

## What is in this repository

- `wave2/` : the current state: what each terminal did in the second wave, with each repository's current README
  and `HORSESHIT.md`.
- `wave1/` : a frozen snapshot after the first evening: each terminal's `HORSESHIT.md` and README, and a summary.
- `terminals/` : the one-page starting notes written before the repositories existed.
- `crawl/` : the hunting runs. Each catalogue gives its finds with a source thread and a quote; `crawl/00-BRIEF.md`
  is what they were asked. Dates, counts and later-literature claims outside the quotes are unchecked.
- `promising/` : a second family's verdicts on which finds are promising.
- `substrate/` : each family asked what machinery the finds share.
- `symposium/` : three families' monographs on a narrower question asked earlier the same night.
- `notes/READING.md` : the coordinator's index of every catalogue, with what recurs.
- `ember/` : earlier dossiers: literature rounds, multi-model dialogues, the obend and dregg excavations.
- `sig/`, `ember-spirit/` : reference material. Left out of `sig/sig-v2-docs`: the v1 audits and one demo note. A
  local password and a home network's addresses are scrubbed from the copies.
- `campaign/00-first-draft-rejected.md` : the first attempt at a list, kept as the thing not to do.

`./sync.sh` re-collects everything from its source directories; the sources are never modified. Most documents
here were written by models. Where they describe what a system is or does, check the code.
