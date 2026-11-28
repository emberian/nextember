# 04 — worked science-fiction engineering and the untouched fields (Claude lane, 2026-11-27)

Hunting ground: Usenet (`rec.arts.sf.science`, `rec.arts.sf.written`, `sci.space.tech`, `sci.nanotech`, `sci.lang`, ...),
Hacker News, StackExchange (MathOverflow, cstheory, worldbuilding, space, physics), the crawl, and a few Kagi lookups.
Source ids are Scry keys: `mailing_lists.messages.message_key`, `hackernews.items.hn_id`, `stackexchange.posts.uri`.
Quotes are verbatim from the row named (whitespace collapsed). Where a quote comes from a live page rather than a Scry
row, the URL is given.

Sixty-five finds, not ranked and not pruned for feasibility. Background facts outside the quotes (dates, counts, later literature) are from memory unless a source is named, and should be checked before anyone leans on them. Then the ten most wanted, then the unmined corners.

## Part I — science fiction that someone worked out

### 1. The Autoverse: a chemistry cheap enough to run exactly, with a designed bacterium in it
Egan's *Permutation City* (1994) has a 32-element cellular-automaton chemistry in which hobbyists hand-build *Autobacterium lamberti* and try, and fail, to make it evolve.
- **Source.** `rec.arts.sf.written::6AsYbi2lv04J`, Danny Yee, 1995-12-19: "There is also something called the Autoverse, an extremely complex cellular automata (a souped-up version of Conway's "Life") which produces a world broadly similar to ours but with different physics, chemistry, and biology. This is so computationally intensive that only simple micro-organisms have been discovered (created?), and they don't seem to evolve." Egan's own FAQ (gregegan.net/PERMUTATION/FAQ/FAQ.html, Q6) adds the constraint: "What I regret most is my uncritical treatment of the idea of allowing intelligent life to *evolve* in the Autoverse."
- **Why not then.** Nobody has written the rule table. Artificial chemistries (Hutton's Squirm3, Flow-Lenia) got replicators or blobs, never a metabolism with membranes and a genome that a person could design in.
- **What changed.** A CA whose update rule is a Lean term lowers to a GPU kernel and to RTL from the same definition; 10^10 cell-updates per second on one card; swarms can do the "Maria Deluca" job of designing enzymes by hand.
- **The crack.** A rule set stated in Lean, with proved conservation laws (atom count, a discrete energy), bit-exact across GPU and FPGA; a hand-designed cell that grows, divides and carries a heritable string. The machine check: lineage divergence under a mutagen, and measured fixation of a beneficial mutation in a population of 10^6, replayable from a seed.
- **Opens.** A universe whose whole history is a succinct proof; Egan's actual plot device, a result discovered inside a deterministic world that an outsider can verify without rerunning it.

### 2. The Truth Mines
In *Diaspora* (1997) Konishi polis keeps every proven theorem as a walkable mine whose tags carry the full statements, and a citizen learns by re-deriving a personal map.
- **Source.** HN 27432882 (2021-06-08), quoting the novel in the README of a proof-assistant project named for its protagonist: "The Mines were self-contained: every mathematical result that fleshers and their descendants had ever proven was on display in its entirety. The library's exegesis was helpful-but the truths themselves were all here." HN 43326089 (2025-03-10) quotes the passage about "making and testing vis own conjectures at the coal face".
- **Why not then.** There was no single library to be the mine, and no way to walk it.
- **What changed.** Mathlib is a million lines in one dependency graph; this person has an elaborator and a game engine.
- **The crack.** A deterministic explorable world generated from the dependency DAG of a Lean library: corridors are imports, faces are open goals, and digging is submitting a term to the kernel. Multiplayer with agents. The machine check is the kernel; the measure is whether a swarm released at a face advances it faster than one released at a text prompt.
- **Opens.** A spatial memory for mathematics, and a place where "what is near what" is something one can see. The first real instance of Hesse's game (see 12).

### 3. Orthogonal: a universe with a positive-definite metric, as an engine
Egan's trilogy runs physics with signature (+,+,+,+): no universal speed limit, light whose speed depends on colour, plants that emit light to gain energy, stars visible as rainbow trails. He published the derivations on his site, chapter by chapter.
- **Source.** HN 39322496 (2024-02-10): "I just really like the care he puts into constructing these universes, from how planets form (the worlds in Dichronauts are infinite hyperboloids instead of spheres), to how scientific discovery progresses (as a result of the physics in Orthogonal, light of different frequencies travel at different speeds and visually separate" (quote cut mid-sentence). The notes: gregegan.net/ORTHOGONAL/ORTHOGONAL.html, chapters "Riemannian Electromagnetism", "Riemannian Thermodynamics", "Riemannian Quantum Mechanics".
- **Why not then.** One author with Mathematica. No one else checked it and no one simulated it beyond his applets.
- **What changed.** Mathlib has enough differential geometry and Lie theory to state the field equations; a GPU renders the optics.
- **The crack.** Formalise the Riemannian analogues of Maxwell, Dirac and the thermodynamics (where temperature can be negative and energy is unbounded below) in Lean; find where Egan's derivations need a hypothesis he did not state; then a playable engine for the 4-Euclidean world and for *Dichronauts*' (2,2) world. The check: every equation on his site is a theorem or a counterexample.
- **Opens.** "Alternative physics as a library": the same machinery asks what chemistry exists under any signature or dimension, which is a question physicists wave at and nobody computes.

### 4. Wang's Carpets
A kelp-like organism grows as Wang tiles; the Fourier transform of its edge is a 16-dimensional world with inhabitants. The life is in the transform, not the tiles.
- **Source.** HN 31806284 (2022-06-20): "We might look at some alien moss or fungal mat and think it primitive. But later our technologies and knowledge advance to the point we can now see it's running a complex computation with intelligent agents inhabiting. Did the creatures not exist until we could decode them?"
- **Why not then.** It was a thought experiment about where computation lives. Wang-tile universality (Berger 1966) was never turned into a designed, growing tiling whose transform is legible.
- **What changed.** DNA tile self-assembly actually computes (Winfree; Woods et al. 2019 ran 21 six-bit programs in tiles); formal proofs of tiling universality exist in Coq.
- **The crack.** Design a tile set, in Lean, with a proof that its growth front simulates a chosen machine, and that a stated linear transform of the front is a second machine; simulate at 10^9 tiles on GPU; hand the set to a DNA-tile lab. The check: decode the transform and recover a program nobody put in the tiles directly.
- **Opens.** A rigorous handle on "accidental simulation", and a route into wet molecular computing through the one part of it that is pure combinatorics.

### 5. Mesklin, and the compiler from a paragraph to a planet
Hal Clement worked *Mission of Gravity*'s 18-minute-day, 3g-to-700g world with a slide rule in 1953 and got the shape wrong.
- **Source.** `rec.arts.sf.science::bq94qi$2m9$1@panix2.panix.com`, Keith F. Lynch quoting Henry Spencer, 2003-11-29: "I once heard him say that, and add: "this did not become clear until it became possible for the MIT Science Fiction Society to steal a really substantial amount of computer time"." Lynch: "And he *apologized* even though he had no way to get it right."
- **Why not then.** Each world was one author's arithmetic. Rotating-figure, climate, tides, biochemistry and orbital stability were never one calculation.
- **What changed.** Rapidly rotating self-gravitating equilibria, 3-D climate models (ExoCAM, ExoPlaSim) and N-body integrators all fit on a GPU; an agent swarm can drive them from prose.
- **The crack.** A world compiler: a declarative planet description in, a checked world out, with interval-bounded figure of equilibrium, a climate run, tidal and orbital stability over 10^9 years, and a list of every place the author's text contradicts the physics. Run it over the canon: Mesklin, Dhrawn, Rocheworld, Jinx, Arrakis, Helliconia, the Smoke Ring, Trisolaris. The check: it reproduces Clement's 1953 error and the MITSFS correction unprompted.
- **Opens.** Worlds as verified artefacts that games can be set on; a public errata for sixty years of hard SF.

### 6. Rocheworld and the round trip by light
Forward's double planet shares an ocean through the L1 point, and his crew reaches it on a laser-pushed sail that brakes by dropping a ring-shaped mirror stage.
- **Source.** `sci.space.tech::3qrsqu$1p50@rover.ucs.ualberta.ca`, Bryan Derksen, 1995-06-04: "Basically, a section of the sail is detatched and acts as a mirror to reflect the laser back at the ship from the other side. The dropped sail continues accelerating, but the rest of the ship decelerates." (Forward, *J. Spacecraft and Rockets* 21, 1984, 187–195.)
- **Why not then.** A 1000 km Fresnel lens, a 1000 km sail, 44 years of pointing a beam to a fraction of a nanoradian, and no model of whether a sail riding a beam stays on it. Landis and others showed in the 1990s that flat sails are beam-riding unstable.
- **What changed.** Breakthrough Starshot (2016–) made beam-riding stability a real literature (Manchester & Loeb 2017; Ilic & Atwater 2019 metasurface sails) without ever closing the loop for a staged decelerating sail.
- **The crack.** A coupled optics, thermal and membrane-dynamics simulation of the three-stage sail with a Lean-stated passivity/stability theorem for the beam-riding mode, and the two-body tide for the planet pair with its shared ocean. The check: the proof either goes through for a sail shape or the search returns the perturbation that throws the stage off the beam.
- **Opens.** The first interstellar architecture with a machine-checked control argument. Forward's whole *Indistinguishable from Magic* list (statites, space fountains, antimatter traps) takes the same treatment.

### 7. The nuclear salt-water rocket that nobody could simulate
Zubrin (1991): a continuous fission detonation in a jet of uranium-salt solution; 6,700 s specific impulse at meganewton thrust.
- **Source.** `sci.space.tech::DnJL4M.D6E%spenford@zoo.toronto.edu`, Henry Spencer, 1996-02-29, reporting Zubrin: ""I took it as far as I could. To do serious work on it, you'd need the sort of simulation programs that the nuclear-weapons labs have. They don't seem to be interested, although if they were, they might not say so."" And `rec.arts.sf.science::3B1FB56A.AEB99DA6@earthling.net`, 2001-06-07, quoting George Herbert: "a number of experts at LANL have apparently off the record stated they're not sure if NSWR will "work" as Zubrin proposed".
- **Why not then.** Coupled time-dependent neutron transport and compressible hydrodynamics in a moving supercritical fluid was weapons-lab code.
- **What changed.** Open Monte Carlo transport (OpenMC) with GPU kinetics, open multiphysics (MOOSE), and ENDF data are public; the problem is unclassified because the geometry is a pipe.
- **The crack.** An open, reproducible, transient neutronics-plus-hydro model of the plume, written so the same specification gives a bit-identical run on any box, with interval bounds on k-effective along the jet. The check is a yes or no that thirty years of forum argument did not produce: does the detonation front stand off the nozzle or run up the feed line.
- **Opens.** The same code answers Orion pulse units, Mini-Mag Orion, fission-fragment and gas-core designs: the whole "torchship" shelf of Atomic Rockets moves from quoted numbers to runs.

### 8. The Ringworld is unstable, and so is everything else Niven built
MIT students chanted it at the 1971 Worldcon; Niven wrote attitude jets into the sequel.
- **Source.** `rec.arts.sf.science::Fb7vGn7MguQJ`, Erik Max Francis, 1996-08-01: "A solid Dyson sphere is not dynamically unstable (though it will still exhibit drifting as the original poster describes above if disturbed), but a Niven ring is dynamically unstable -- once disturbed, it will push itself off center more and more." `rec.arts.sf.written::EQ7JVxBTUZEJ`, Douglas Muir, 2001-06-14: "the puppeteers' Fleet of Worlds is unstable, and Niven should have known that."
- **Why not then.** Each megastructure got one linear-stability paper (rings, Klemperer rosettes, Dyson shells, Birch's orbital rings and "supramundane planets", the Smoke Ring gas torus) and no controller.
- **What changed.** Sum-of-squares and barrier-certificate synthesis; flexible-body dynamics on GPU; proof assistants with ODE flow libraries.
- **The crack.** For each structure: the equations of motion as a Lean object, a synthesised controller (the attitude jets), and a certificate of bounded excursion under a stated disturbance class, with the actuator budget as the output. The check: the certificate type-checks, and the uncontrolled model reproduces the published instability growth rate.
- **Opens.** A catalogue of megastructures ordered by the control authority they need, which is the first quantitative answer to "which of these could a civilisation actually hold together".

### 9. The Launch Loop
Keith Lofstrom's 1981 design: a 2,000 km iron ribbon at 14 km/s inside a magnetically deflected sheath, held at 80 km altitude by its own momentum, launching five-tonne vehicles at $3/kg.
- **Source.** launchloop.com (Lofstrom's wiki, 26,651 crawled pages, still edited in 2026); his 2017 paper there: "Lightning is an unsolved problem." and "The launch loop can be constructed with existing engineering" (sentence cut in my excerpt). `sci.space.tech::39dcca1d.1135780485@news.gte.net`, Robert Munck, 2000-10-05: "I suggested an idea like this on this group in the early '80s, as a variant on the Lofstrom Launch Loop ... They might be able to damp out instabilities more easily."
- **Why not then.** The structure is dynamically unstable at every scale and exists only under active control at kilohertz rates along 2,000 km; one engineer has carried the analysis alone for 45 years.
- **What changed.** The control problem is exactly the kind a distributed, formally specified controller on FPGAs is for.
- **The crack.** A full dynamic model (rotor, sheath, deflectors, cables, weather) on GPU; a distributed controller written once in Lean and lowered to RTL; a proof of stability for the linearised modes and falsification search over the nonlinear model. The check: the loop survives the failure cases on Lofstrom's own list (magnet section loss, rotor breach) in closed loop, or the search exhibits the one that kills it.
- **Opens.** Space fountains, orbital rings and any other "dynamic structure" (Forward's term): buildings that are standing only because a proof is running.

### 10. Utility Fog
J. Storrs Hall's 1993 swarm of 100-micron twelve-armed robots that link arms and simulate any object: "pixels" of matter.
- **Source.** `sci.nanotech::Oct.17.20.20.33.1991.28311@planchet.rutgers.edu` (1991-10-18), Hall's moderator note: "My first design for the Utility Fog dissipated some 27 megawatts per cubic meter of Fog simply from the computers in the Foglets. If you scale down a conventional computer design, which is what I did, heat dissipation kills you." And his note on `sci.nanotech::oKg_3.40652$oa2.240837@iad-read.news.verio.net` (1999-11-22): "The foglets are like pixels on your tv -- you fill the area you're interested in with them and they simulate whatever you want whenever you want it there."
- **Why not then.** No foglet, and also no algorithm: how 10^12 identical units with local links hold a commanded shape and stiffness was left as a remark.
- **What changed.** Programmable-matter theory (amoebots, Claytronics) has proved shape-formation algorithms for idealised lattices; reversible logic is a live hardware topic; GPUs can simulate 10^9 agents.
- **The crack.** The fog as software first: a distributed algorithm with a Lean proof that a lattice of 12-neighbour units converges to any commanded connected shape under link failures, a heat budget derived from a reversible-logic foglet CPU expressed in the same RTL toolchain, and a 10^9-foglet simulation that holds a load. The check: commanded shape error and dissipated watts per cubic metre against Hall's own 1991 number.
- **Opens.** A specification that micro-robotics groups can build toward at millimetre scale now.

### 11. Qeng Ho localizers
Vinge's dust-mote nodes (*A Deepness in the Sky*, 1999): each one a radio, a clock, a sensor and a processor; position by mutual time-of-flight; the whole a computer and a surveillance fabric that nobody can audit.
- **Source.** HN 16801697 (2018-04-10): "His "Qeng Ho Localizers" - are invisibly small (1mm square and thin) - can be released like a gas into the atmosphere - are powered by low-power, low range microwave bursts - mesh network with each other - have omnidirectional video, other sensors". HN 29675488 (2021-12-24): "I had a lot of fun thinking about how I would implement the localizers."
- **Why not then.** Smart Dust (Pister, 1997–2001) got to cubic millimetres with no network stack that survived being a gas.
- **What changed.** This person has a chip tapeout in progress, a delay-tolerant log proved in ACL2, and a threshold-signature scheme.
- **The crack.** Design the mote as a protocol and a die at once: ranging, clock sync, routing and a capability discipline, proved in the large (no node can read what it relays; the mesh's position solution is correct under k liars), then lowered to the smallest RTL that implements it. The check: a simulated cloud of 10^6 motes localises to a stated bound with a Byzantine fraction, and the plot's back door (a hidden privileged channel) is shown unreachable in the proved design.
- **Opens.** The first sensor fabric whose trust story is a theorem, which is the only version of this technology anyone should want released.

### 12. The Glass Bead Game
Hesse (1943): a game whose moves are structural correspondences between a fugue, a proof, a star chart, a line of Confucius.
- **Source.** HN 41400405 (2024-08-30): "I've found the various thoughts about using "The Glass Bead Game" as a matrix/construct/template for programming and information systems fascinating, and have really wished that one would be workable for the population at large and become popular/influential."
- **Why not then.** Every attempt (HipBone, Kennexions, the c2 wiki pages) was a board for free association with no referee. A move could not be wrong.
- **What changed.** A move can now be a morphism. Structure-preserving maps between formalised theories are terms a kernel checks, and music, tilings, grammars and proofs can all be given signatures.
- **The crack.** A game whose pieces are small formal theories (a canon, a group, a metre, a reaction network) and whose legal move is a checked interpretation of one in another; score by how much structure the map carries. Agents and humans play. The check is the type-checker plus a novelty measure against the existing library.
- **Opens.** A generator of cross-domain theorems that is also a spectator sport.

### 13. Infinite Fun Space
What Banks's Minds do with most of their time: build and inhabit mathematical universes "above" the real one.
- **Source.** HN 12029474 (2016-07-04): "There are vastly powerful AIs but they spend as much time as they can afford in "Infinite Fun Space" which is basically math taken to insane depths."
- **Why not then.** It needs minds that find mathematics fun and a place to keep what they build.
- **What changed.** There are such minds, in quantity, for the next few days.
- **The crack.** Give a swarm one instruction, "build a universe worth visiting", and one constraint, that every object and law in it is a Lean definition and every claimed property a theorem; let other swarms visit, extend and rate. Keep the whole thing in one image. The check is mechanical for truth and empirical for fun: which universes do unprompted agents keep returning to.
- **Opens.** An answer to what open-ended mathematical exploration by machines looks like when it is not benchmark-shaped. Also the content pipeline for 2 and 12.

### 14. The programmer-archaeologist
Vinge's Qeng Ho run fleets on millennia of sedimented code; the profession is digging.
- **Source.** HN 5409723 (2013-03-20): "the role of the programmer-archaeologist, whose job is to sift through mountains of abstraction layers and black-box code modules written in dead languages thousands of years prior, determine their function, and stitch them together to perform a desired function." HN 752618 (2009-08-10): "the skill of programming will have entirely shifted from writing new code ... to reading and curating old code. We may be there with COBOL already."
- **Why not then.** Digging does not scale with people.
- **What changed.** A hundred patient reverse engineers can be rented; this person already reconstructed a 2003 binary bit-exactly and found 126 soundness bugs in Lisp compilers.
- **The crack.** Pick a whole stratum, not a program: every surviving binary for one dead platform (Symbolics Genera, the Xerox D-machines, Soviet BESM-6 and Elbrus software, the Voyager flight software dump). Recover source, then specification, then a proof that the recovered source compiles to the original bytes. The check is byte identity, as in `don`.
- **Opens.** A method for the "hostile legacy interop" territory the outside reader named, and a museum whose exhibits run and are understood.

### 15. Gevulot
Rajaniemi's Oubliette (*The Quantum Thief*, 2010): every perception, memory and utterance between two people is negotiated by a cryptographic privacy contract; you can be in a room and not be seen.
- **Source.** HN 15729100 (2017-11-18): "every citizen in City of Mars had a complex "gevulot" (a complex set of a keychains, like in PKI), where he can decides what to share, with whom and for what time." HN 9557910 (2015-05-16): "It'd be nice to have an internet based version of the same system."
- **Why not then.** It needs a shared world where what each party sees is computed, plus proofs about what was not revealed.
- **What changed.** Zero-knowledge proofs of rendering are affordable for small scenes; object capabilities give the rest.
- **The crack.** A multiplayer world where the server is not trusted and each client's view is a proved function of the scene and the capabilities it holds: a participant can prove "I was there and you agreed I could remember this" and nothing else. The check: an adversarial client swarm tries to learn one bit outside its grants.
- **Opens.** Fog-of-war that cannot be map-hacked; social spaces with enforced forgetting; the missing privacy model for 11.

### 16. Digients
Chiang, *The Lifecycle of Software Objects* (2010): minds that can only be raised, over years, by people who love them, in a world that keeps going obsolete under them.
- **Source.** HN 24631127 (2020-09-29): "It raises many questions, among them the ethics of putting such beings to sleep, or restoring them from a previous checkpoint."
- **Why not then.** Creatures (1996) had norns with small hand-lobed neural nets and died with its company; nothing since has had a body, a continuous life and a stable substrate together.
- **What changed.** A 165,122-neuron connectome already drives a body here, and the substrate problem (Chiang's "Data Earth" shutting down) is exactly what a deterministic, proved, self-hosting world is for.
- **The crack.** One creature, not a population: a connectome-scale brain with plasticity, in a persistent deterministic world, raised daily by agents and a person for a year, with its entire life replayable from a log. The check: behaviours present at month six that are absent from any earlier checkpoint and that no one programmed.
- **Opens.** The first data on development, as opposed to training. Chiang's question becomes empirical.

### 17. The Primer, the part nobody builds
Everyone now says the Primer is a tablet with a language model. The book's Primer raises a child for twelve years inside one continuous story, and its curriculum ends in her programming Turing machines made of chains and gates.
- **Source.** HN 47826654 (2026-04-19): "We literally have the tools today to build his fictional "Young Lady's Illustrated Primer." What he envisioned was not that far off from an iPad with a Claude subscription where Claude has specific goals for the conversation."
- **Why not then, and why not now either.** The tutoring is easy. The hard parts are the decade-long coherent world and a curriculum whose claims are true.
- **The crack.** Castle Turing as the product: a story-world in which every puzzle is a real machine (chain logic, water logic, a ribosome, a loom) simulated exactly, and solving it is constructing a program the world then runs; the narrative state is a deterministic log that can be carried for years. The check: a learner's artefacts type-check as programs outside the story.
- **Opens.** The same engine teaches Lean, Russian phonology, or Soviet mathematics, with the story as the memory.

### 18. Lem's breeding of information
*Summa Technologiae* (1964) has a chapter proposing that theories be grown by evolution from the environment rather than thought up, alongside "phantomatics" and "imitology"; "Non Serviam" (1971) reviews a science, personetics, of mathematical beings raised in a machine to argue theology.
- **Source.** HN 32937292 (2022-09-22): "It is not a light work: it encompasses Lem's complex and intricate musings and theories on technology, nature, genetics, cosmology, philosophy, biology, information theory, ecology, virtual reality, artificial intelligence, cybernetics, robots, programming, identity (cloning), human nature".
- **Why not then.** The English translation appeared in 2013. The proposal was read as satire.
- **What changed.** Evolutionary program search with a verifier in the loop works (FunSearch, AlphaEvolve); what is missing is Lem's actual idea, selection on predictive power against a world rather than on a score someone wrote.
- **The crack.** A population of small formal theories, bred against streams of observations from simulated worlds whose laws are hidden, with selection on compression and on surviving new experiments the population itself proposes. The check: held-out worlds, and whether the survivor is the generating law up to isomorphism.
- **Opens.** Science without a scientist in the loop, in the one setting where ground truth is available to grade it.

### 19. Zuse's self-reproducing workshop
Konrad Zuse spent the 1960s and 70s on *Das sich selbst reproduzierende System*, and built a first assembly station (SRS 72).
- **Source.** Freitas & Merkle, *Kinematic Self-Replicating Machines* §3.7 (molecularassembler.com/KSRM/3.7.htm), quoting Zuse: "As an engineer I was more interested in setting up the conditions necessary for actual construction. In essence, the idea envisages a tool factory which is capable of reproducing its own essential component parts. This idea has met with complete opposition."
- **Why not then.** One man in his sixties with a workshop; no CAD, no planner.
- **What changed.** A machine shop is now a formal object: tool paths, tolerances and assembly sequences are checkable, and an agent can search designs.
- **The crack.** See 20; Zuse's version is the terrestrial one. A parts list for a machine-tool cell in which every part is makeable by the cell, found by search, with the residual "vitamins" enumerated. The check is the closure computation itself, then a simulated build in which tolerances propagate across generations.
- **Opens.** The German archive is barely read in English; the design may already contain the answer to RepRap's stall at printed-plastic-only closure.

### 20. The 1980 lunar seed, with its closure proved
NASA's *Advanced Automation for Space Missions* designed a 100-tonne factory that builds a copy of itself from regolith in a year.
- **Source.** AASM Appendix 5E (islandone.org/MMSG/aasm/AASM5E.html): "It is possible to achieve qualitative materials closure (see sec. 5.3.6) - complete material self-sufficiency within the Lunar Manufacturing Facility (LMF) - by making certain that chemical processing machines are able to produce all of the 84 elements commonly used in industry". And KSRM §3.13: von Tiesenhausen "had submitted an official NASA RTOP ... for a new study on replicating systems and methodologies for achieving closure, but evidently nothing ever came of this effort."
- **Why not then.** Closure was argued by table. Nobody could hold the whole bill of materials, every process that makes every part of every machine that runs every process, in one head or one program.
- **What changed.** That is a fixed-point computation over a typed graph. It is exactly what a proof assistant and a swarm of patient process engineers can do.
- **The crack.** The seed as a dependent record: parts, processes, machines, energy and time, with a theorem that the set is closed and a computed doubling time; then a discrete-event simulation of one replication cycle under failures. The check: remove any one machine and the closure proof must break at a named part.
- **Opens.** The first self-replicating system design that is known to be one. The same schema runs on Factorio, on a RepRap, and on a bacterium.

### 21. Dragon's Egg: chemistry in the crust of a neutron star
Forward's cheela are sesame-seed-sized creatures of nuclear matter living a million times faster than we do. The premise is a claim about physics: that nuclei in a 10^12-gauss, 67-billion-g crust have something rich enough to call chemistry.
- **Source.** HN 34249489 (2023-01-04): "at least the Cheela creatures built of degenerate matter would be working with reactions that themselves run much more quickly than our normal matter reactions do, so one can imagine that even though their environment is pumping more entropy in than our environment does per second, perhaps something could run more quickly and pump it out again".
- **Why not then.** Forward took the idea from Frank Drake's 1973 remark and wrote a novel, because the calculation was out of reach: strongly magnetised nuclear many-body structure.
- **What changed.** "Nuclear pasta" molecular dynamics runs with millions of nucleons on GPUs (Horowitz, Caplan and others); atoms in magnetar-strength fields form polymer chains, which is established theory (Ruderman 1971; Lai 2001).
- **The crack.** Treat it as a search problem in a real simulator: in magnetised crust matter, enumerate the bound structures, find whether any family supports combinatorial variety with metastable isomers (the precondition for heredity), and measure reaction timescales. The check: a reaction network extracted from the simulation with more than a handful of interconvertible long-lived species, or a clean negative.
- **Opens.** The first quantitative statement about non-electromagnetic life. It also happens to be the name of a project.

### 22. The Known Net and its evocations
Vinge's galactic Usenet (*A Fire Upon the Deep*, 1992): kilobits per second across light-years, relayed by parties with their own interests, with video sent as a tiny "evocation" that the receiver's intelligence re-inflates.
- **Source.** HN 19526889 (2019-03-30): "you can also send an "evocation" of audio and/or video, which is extremely heavily compressed and relies on an intelligent system at the receiving end to reconstruct and extrapolate all the information that was stripped out. The downside, of course, is that it can become difficult to tell which nuances were originally pre[sent]".
- **Why not then.** There was no receiver able to re-inflate.
- **What changed.** There is now, and the stated downside is unsolved everywhere generative codecs are deployed.
- **The crack.** An evocation codec with a receipt: every reconstructed frame carries a machine-checkable partition into bits that were transmitted, bits that are entailed by them, and bits the receiver invented; the transport is a delay-tolerant log with signed relay paths. The check: an adversarial relay cannot move content from "invented" to "sent" without the proof failing.
- **Opens.** Honest communication at ten bits per second: deep-space links, mesh radio, and any network where the relays are the Net of a Million Lies.

### 23. Belief circles
*Rainbows End* (2006): overlapping consensual realities laid over the same streets, each maintained by a fandom, competing for territory.
- **Source.** HN 31945966 (2022-07-01): "people living in a society in which they're able to construct mutually exclusive shared imaginary "realities", or belief circles." HN 42395349 (2024-12-12): "in Rainbows End he tells a story of how to get them to stampede in one direction or another to suit anyones agenda."
- **Why not then.** The overlay hardware; and no notion of what makes a shared overlay consistent among strangers.
- **The crack.** A protocol for shared overlays as replicated deterministic worlds anchored to physical coordinates, where membership is a capability, every contribution is attributed, and a circle's canon is whatever its members' machines can re-derive. Then run the stampede experiment in silico with agent populations and measure what protocol rules damp it. The check: two clients that have never met converge on the same overlay state for the same street, or can prove who forked it.
- **Opens.** The game layer over the real world that Vinge described and location games never became.

### 24. Rod logic, simulated down to the atoms
Drexler's mechanical nanocomputer (*Nanosystems*, 1992): sliding carbyne rods with knobs that block each other, a whole CPU in a cube a few hundred nanometres on a side.
- **Source.** `sci.nanotech::Apr.17.23.37.12.1990.25237@athos.rutgers.edu`, Foresight Update 6, 1990-04-18, on a visiting researcher: "She asked about the rod logic design for nanocomputers, explained why her group has not attempted to implement it, and was assured that this was a wise decision (such devices almost surely require assembler-based construction)." HN 43849682 (2025-04-30): "Chemists were concerned that rod logic knobs touching each other would form chemical bonds and remain stuck together".
- **Why not then.** The design was analysed by scaling laws and a few molecular-mechanics runs of single bearings. Nobody has simulated one gate, atom for atom, through one clock cycle with a reactive force field.
- **What changed.** Machine-learned reactive potentials at near-DFT accuracy run at 10^6 to 10^8 atoms on a GPU.
- **The crack.** A netlist-to-atoms compiler: a logic design in the same Lean toolchain that already emits RTL, lowered to a diamondoid rod-logic layout, then molecular dynamics of an adder at 300 K with error rates measured. The check: the gate's truth table holds over 10^4 simulated cycles, or the failure mode (sticking, thermal mis-seating) is exhibited. Then the same for Merkle and Freitas's hydrocarbon mechanosynthesis tool set.
- **Opens.** The thirty-year Drexler–Smalley argument gets a number. A design library for a manufacturing technology that does not exist yet, proved ahead of it.

### 25. The bush robot
Moravec's *Mind Children* (1988): a trunk that branches into four, each branch into four, down to 10^12 atomic-scale fingers; a robot that is all hands.
- **Source.** `sci.nanotech::6tmr3s$qb8$1@news.nanospace.com`, moderator's note, 1998-09-15: "The original fractal robot, the "bush robot" was invented by Hans Moravec (of CMU's robotics lab) and described in his book "Mind Children". It has been used since then by science fiction writers ranging from L. Neil Smith to Robert Forward."
- **Why not then.** No way to control a trillion degrees of freedom, and no hardware below the second branching level.
- **What changed.** Hierarchical control of 10^6-DOF simulated bodies is feasible; self-similar structure means one controller definition instantiated at every scale.
- **The crack.** The bush as a recursive data type with a recursive controller, and a proved bound that fingertip error at depth n stays within the reach of depth n+1; simulate ten levels manipulating a granular medium; build three levels in the macro world from hobby servos. The check: it ties a knot in a thread while holding a brick.
- **Opens.** Manipulation without grasp planning. The natural effector for 20.

### 26. The Bussard ramjet, argued for sixty years and never run
Scoop interstellar hydrogen with a magnetic field, fuse it, never carry fuel.
- **Source.** physics.stackexchange.com/questions/47893#answer-47895 (2012-12-30): "Even if they are possible most assumptions about their operation result in a maximum velocity given by the balance of the ram's drag against the generated thrust." The Usenet Space FAQ's reference list for it (`sci.space.tech::references_770855649@cs.unc.edu`, 1994) is a column of JBIS papers that each analyse one piece.
- **Why not then.** Every verdict (Heppenheimer's bremsstrahlung losses, Zubrin and Andrews's finding that the scoop is a brake, Fishback's field-strength limit) is a separate analytic estimate.
- **What changed.** Relativistic particle-in-cell codes on GPUs can run the scoop field, the ionisation front and the reaction zone together.
- **The crack.** One kinetic simulation from interstellar medium to exhaust, parameterised over field geometry, with the thrust-minus-drag surface as the output and the magsail and the "ram-augmented" variants falling out as corners of the same parameter space. The check: reproduce each classical limit in its own regime before trusting the interior.
- **Opens.** A definitive map of what the interstellar medium can be used for: fuel, brake, or radiator.

### 27. Open-ended evolution, the promise Tierra made
Tom Ray's 1991 soup of self-copying machine code produced parasites, hyper-parasites and social cheaters in a night, then stopped inventing.
- **Source.** `comp.ai.alife::3grqvn$2kq@dscomsa.desy.de`, Hendrik Tiedemann, 1995-02-02, in an 8,000-word post on von Neumann's theory and life: "In computer ecosystems a l'a Tierra (T.S.Ray) the fitneslandscape is determined exclusively by the interaction of the competing sras." (sras: self-reproducing automata.)
- **Why not then.** Every system since (Avida, Network Tierra, Geb, Chromaria) plateaus. The field's own list of open problems has carried "demonstrate open-ended evolution" since 2000.
- **What changed.** In 2024 spontaneous self-replicators were reported arising from random programs in several minimal languages; soups of 10^9 programs fit on a GPU; and one can now ask formal questions of the survivors.
- **The crack.** A soup whose instruction set and physics are a Lean definition, run at 10^9 organisms, with a swarm of agents doing the natural history: classifying every lineage, proving what each program does, and flagging the first appearance of each new mechanism. The check is a count of distinct proved mechanisms as a function of time, and whether it flattens.
- **Opens.** Either the first unbounded run, or a theorem-shaped reason for the plateau. Both are publishable and both feed 1.

### 28. Typed AlChemy
Fontana and Buss (1994): a flask of lambda terms where collision is application and the products are normal forms. Self-maintaining organisations appear. Their later papers point at a typed version as the next level, and it was never run at scale.
- **Source.** HN 9907665 (2015-07-18): "the ALCHEMY of Fontana and Buss, which is also based on lambda calculus, with the main difference being that in ALCHEMY application is a chemical reaction and abstraction is a reactive site".
- **Why not then.** 1990s workstations ran 10^3 molecules. The typed calculus that would act as a chemistry's conservation law and shape selectivity was never built; Fontana moved to systems biology.
- **What changed.** Dependent type theory is this person's home ground, and normalisation at scale is a GPU kernel problem.
- **The crack.** A flask of 10^8 well-typed terms in a small dependent calculus, where a reaction happens only if the application type-checks. Organisations are then sub-theories closed under their own operations. The check: extract the grammar of a stable organisation and prove its closure, then perturb it and watch it repair.
- **Opens.** An origin-of-life model in which the survivors are, literally, consistent theories; a bridge between 13 and 27.

### 29. Karl Sims, thirty years on
*Evolved Virtual Creatures* (1994) co-evolved bodies and brains on a Connection Machine and has never been clearly surpassed.
- **Source.** HN 23465060 (2020-06-09): "I was wondering if there was any work in the field of evolving 'creatures' moving in a virtual space, beyond what Karl Sims did 23 years ago."
- **Why not then.** Physics engines are not deterministic and reward exploits; populations stayed at 300; nobody gave the creatures a world with other creatures in it for long.
- **What changed.** Deterministic GPU rigid-body and soft-body physics; a connectome-driven body already runs here.
- **The crack.** Sims at 10^7 individuals in one shared, bit-reproducible ecosystem with food webs, development from a genome, and nervous systems that can grow to connectome scale. The check: a phylogeny in which gaits, senses and predation strategies appear that no fitness function named, each replayable from the log.
- **Opens.** A Cambrian explosion as an instrument. Bodies for 16.

### 30. Development: the program that grows the brain
Steve Grand built norns from a genome that specified a biochemistry that specified a brain.
- **Source.** `comp.ai.alife::A41EFAA0620AD111B2B700805F0D182F396E87@cyberserver`, Steve Grand, 1998-06-15: "they behave in lifelike ways because they are constructed from lifelike components, not because I coded in explicit rules to "fool" people that they were alive."
- **Why not then.** Creatures had a few hundred genes and a brain designed by hand at the lobe level. Connectomes were not available.
- **What changed.** A complete adult fly connectome exists and runs here; the fly genome has roughly 14,000 genes, far too few to list 50 million synapses, so a short generative program must exist.
- **The crack.** Find it: search for the shortest developmental program (cell lineages, gradients, adhesion codes) that grows a wiring diagram statistically and functionally equivalent to the real one. The check: the grown brain drives the simulated body through the same behaviours, and the program length is within an order of magnitude of what the genome could encode.
- **Opens.** A compression of a brain into its recipe, which is what would let one be varied, bred and scaled. The unstated prerequisite of every uplift story.

### 31. Economics 2.0, or Kantorovich with a proof attached
Stross's "superior deterministic resource allocation algorithms" and Glushkov's OGAS are the same proposal; the Soviet one was costed.
- **Source.** Cosma Shalizi, "In Soviet Union, Optimization Problem Solves You", 2012-05-30 (bactra.org/weblog/918.html): "A good modern commercial linear programming package can handle a problem with 12 or 13 million variables in a few minutes on a desktop machine ... To handle a problem with 12 or 13 billion variables then would take about 30 billion seconds". *Accelerando* (antipope.org): capitalism "rendered obsolete by a bunch of superior deterministic resource allocation algorithms collectively known as Economics 2.0". HN 27729333 on OGAS: "those attempts have failed due to bureaucrats fighting for their own power."
- **Why not then.** Shalizi's n^3.5; no data; and no way for anyone to trust the planner's answer.
- **What changed.** First-order LP solvers on GPUs (PDLP) reach 10^9 non-zeros; an optimal plan has a short certificate, the dual solution, which is exactly a price vector; succinct proofs can attest that a certificate is valid for committed private inputs.
- **The crack.** A planner that outputs a plan and a proof: primal, dual, and a WHIR-aggregated argument that both are feasible for inputs each firm committed to without revealing. Run it on a synthetic economy of 10^8 goods generated from real input-output tables. The check: any participant can verify optimality to a stated gap in milliseconds.
- **Opens.** The calculation debate restated as a protocol. Function markets and planning become two ends of one verified mechanism.

### 32. Loglan's experiment
James Cooke Brown designed Loglan in 1955 to test the Sapir–Whorf hypothesis. The test has never been run.
- **Source.** `sci.lang::LYHWrsHkzhoJ`, Logical Language Group, 1995-01-09: "Lojban was originally designed for the purpose of supporting research on a concept known as the Sapir-Whorf hypothesis: "the structure of a language constrains the thinking of people using that language" ... This allows its use as a test vehicle for scientists studying the relationships between language, thought, and culture."
- **Why not then.** It needs a population of native or fluent speakers; after seventy years there are a few dozen.
- **What changed.** Speakers can be made. A language with an unambiguous grammar and a formal semantics can also be given a checked translation into logic.
- **The crack.** Two parts. A Lean semantics for Lojban, so every sentence has a proved logical form (the thing the language was built to permit and never got). Then the experiment: populations of models trained from scratch with Lojban, with English, or with a controlled variant as their only language, tested on reasoning tasks posed non-linguistically. The check is a pre-registered difference in error patterns.
- **Opens.** A first experimental handle on linguistic relativity, and a human-speakable language whose every utterance compiles.

### 33. Steering a hurricane with the adjoint
A NASA-funded study took weather control seriously as an optimal-control problem in a chaotic system.
- **Source.** Hoffman et al., *Controlling the Global Weather*, NIAC final report, 2004 (niac.usra.edu/files/studies/final_report/715Hoffman.pdf): "In experiments for Hurricane Iniki, the simulated hurricane was successfully repositioned after the 4d-VAR period, and then continued on a track parallel to its original track missing the Island of Kauai. Perturbations to the initial conditions are small relative to the hurricane."
- **Why not then.** One mesoscale model, one storm, and an adjoint that had to be hand-derived for a linearised version of the model.
- **What changed.** Learned global weather models are differentiable end to end and run a ten-day forecast in a minute on one GPU.
- **The crack.** Minimal-energy steering as a research programme in silico: for every landfalling storm in the reanalysis record, compute the smallest physically realisable perturbation that moves it, cross-validated across independent models, with interval bounds on how far the answer can be trusted. The check: a perturbation found in one model moves the storm in another that never saw it.
- **Opens.** An atlas of the atmosphere's leverage points. Von Neumann's 1955 forecast that weather control would be the decisive technology, made testable.

### 34. BIOS-3 and the sealed world
Krasnoyarsk, 1972–84: three people, 315 cubic metres, wheat and chlorella, air and water closed for 180 days. Biosphere 2 failed in 1991 on oxygen.
- **Source.** HN 36092862 (2023-05-27): "They just had closed room with algae growing in tanks, and a small wheat field in a room under artificial lights."
- **Why not then.** Each attempt was one unrepeatable building. The design question, which minimal set of species and machines closes every element cycle and stays closed, was never posed as a computation.
- **What changed.** Genome-scale metabolic models exist for thousands of organisms; closure of a stoichiometric network is linear algebra with a certificate.
- **The crack.** A closure prover for ecosystems, the biological twin of 20: species and reactors as typed stoichiometric boxes, a search for minimal closed sets, dynamic simulation for stability, and then the physical test, a shelf of sealed litre jars instrumented with cameras, each a design the prover emitted. The check: predicted versus observed survival time of the jars.
- **Opens.** Life support as a solved design problem, and an entry into wet biology where the experiment costs a jar.

### 35. Psychohistory, the version Egan said was the right one
- **Source.** Greg Egan on rec.arts.sf.science, April 2007, quoted in `rec.arts.sf.science::46260d46$0$52155$edfadb0f@dread11.news.tele.dk`: "We can glean enough about human behaviour from observations and historical records to abstract out useful higher-level rules; this is a non-trivial project, but anyone who imagines that simulating a billion people at *consciousness level* would be easier is mistaken by many orders of magnitude." In the same post: "When a science makes *real* progress, it is not about buying a bigger computer and doing more brute-force computing".
- **Why not then.** The historical record is not data. Turchin's Seshat databank coded a few hundred polities by hand over a decade and was attacked on its coding.
- **What changed.** The coding is the labour-bound step and readers are now free. Law induction from traces was already on the rejected list; the unexplored half is the dataset.
- **The crack.** Every polity, war, price series and succession in the digitised historical corpus coded into one typed database with each datum linked to its source sentence, by a swarm, with disagreement between coders kept as data. Then held-out prediction: fit on everything before 1800, score on after. The check is out-of-sample.
- **Opens.** History with error bars. Also the corpus that 51, 52 and 53 below feed.

## Part II — fields nobody has pointed these tools at

### 36. The Kourovka Notebook has unverified AI solutions in it right now
The Soviet-founded list of unsolved problems in group theory, published since 1965.
- **Source.** arXiv:1401.0300, abstract of the 21st edition (v50, revised 2026-11-02): "Problems with ♯ have AI-proposed solutions that are not yet confirmed by mathematicians and should be regarded as unsolved. Anyone interested is invited to look into such an AI solution and either confirm it or refute."
- **Why not then.** Until this year there was nothing to confirm.
- **What changed.** The editors are asking in public for exactly the service a proof assistant provides.
- **The crack.** Take every ♯ problem, formalise the statement in Lean against Mathlib's group theory, and either produce a kernel-checked proof or a located gap. Then the rest of the Notebook, and its siblings: the Dniester Notebook (rings), the Sverdlovsk Notebook (semigroups), the Scottish Book. The check is the kernel; the deliverable is a letter to Khukhro and Mazurov with a repository.
- **Opens.** A standing verification desk for a whole field, and a reading course in the Soviet algebra school with the exercises marked.

### 37. BB(6)
BB(5) = 47,176,870 was proved in Coq in 2024 by an online collective. BB(6) is blocked by "cryptids".
- **Source.** HN 41407751 (2024-08-31): "This looks simple, but no one expects it to be solv[ed]", of the six-state machine Antihydra. The bbchallenge wiki: "the halting problem for Antihydra is about whether repeatedly applying the function f(n)=⌊3n/2⌋+2 will at some point produce more odd values of n than twice the number of even values."
- **Why not then.** Thousands of holdout machines need individual non-halting proofs; a few need new number theory (the wiki ties Antihydra to Mahler's 3/2 problem).
- **What changed.** The first half is the purest case there is of work for a thousand careful lemma-provers, and the proof format (Coq deciders plus per-machine certificates) is established.
- **The crack.** Clear the non-cryptid holdouts with a swarm that writes a certificate per machine in Lean, leaving a short, named list of machines each equivalent to a stated open problem. The check is the kernel and a shrinking counter.
- **Opens.** The exact boundary where finite computation meets open number theory, as a list. The same method on BB(3,3), BB(2,5) and the lambda-calculus beaver.

### 38. Homotopy groups of spheres by running the proof
- **Source.** mathoverflow.net/questions/112097#answer-112341 (2012-11-14): "Computing homotopy groups of spheres has been reduced in several different ways down to a finite but infeasible computation." HN 17756651 (2018): "The in my circles famous "Brunerie two" comes to mind: This is a proof where we know the answer to be the number 2 ... but aren't quite there yet." It finally normalised in 2022, as −2.
- **Why not then.** Cubical evaluation blew up on the first non-trivial case for seven years.
- **What changed.** One number has now been computed by normalising a synthetic proof. Effective-homology programs (Kenzo) compute further but unverified.
- **The crack.** An evaluator for cubical type theory built like a database engine and lowered to GPU, aimed at the table of π_n(S^k), with each entry a normal form and therefore its own proof. The check: agreement with Toda's 1962 tables, then entries beyond them.
- **Opens.** Proof normalisation as high-performance computing, which nobody has treated as a systems problem.

### 39. Baker's finite searches
- **Source.** mathoverflow.net/questions/112097#answer-112123 (2012-11-11): "Baker's work on linear forms in logarithms reduced great big families of diophantine equations to finite searches. In many cases, sharpening of Baker's results plus large amounts of cleverness have brought the computations into the feasible range, but many other cases are still infeasible."
- **Why not then.** Each equation is a paper: derive the bound, reduce it by LLL, sieve the rest.
- **The crack.** Mechanise the whole pipeline once, with the bound derivation in Lean and the reduction and sieve producing checkable certificates, and then run it across the families (Thue, Thue–Mahler, S-unit, elliptic integral points) by the thousand. The check: each solved equation is a theorem with no trusted computation outside the kernel.
- **Opens.** A database of completely solved Diophantine equations the size of the LMFDB.

### 40. A complete Risch algorithm
- **Source.** mathoverflow.net/questions/374089#answer-374099 (2020-10-15): "No computer algebra system implements a complete decision process for the integration of mixed transcendental and algebraic functions." `sci.math.symbolic::c04gtn$2no$1@panorama.wcss.wroc.pl` (2004-02-08): "even today algebraic part of original Risch algorithm is way beyond capacity of our computers. Bronstein version need less resources, but still quite a lot."
- **Why not then.** Bronstein died in 2005 with the algebraic-case volume unwritten. The implementation is a career.
- **The crack.** The full decision procedure, in Lean, returning either an antiderivative with a proof or a proof that no elementary one exists. The check: the second kind of answer, which no system on earth can currently give with a certificate.
- **Opens.** Symbolic computation where "no" is a theorem; the kernel of a computer algebra system that cannot lie (see 41).

### 41. Auditing the computer algebra systems
- **Source.** mathoverflow.net/questions/11517#answer-16521 (2010-02-26): "A quite serious error in Mathematica 7 in my opinion is that it thinks √(x²) = x, not |x|". #answer-15555: "Because the most popular systems are all commercial, they tend to guard their bug database rather closely".
- **Why not then.** No oracle to test against.
- **What changed.** Mathlib is an oracle for a growing fragment, and this person has already run this play on ACL2, SBCL and CCL.
- **The crack.** Differential testing of Mathematica, Maple, Sage, FriCAS and SymPy against each other and against kernel-checked identities, with generators aimed at branch cuts, assumptions and special-function corner cases. The check: each finding is a pair of an input and a Lean proof that the output is false.
- **Opens.** A public soundness ledger for the tools every physicist trusts.

### 42. Algorithms that exist only as proofs
- **Source.** cstheory.stackexchange.com/questions/4491#answer-4493 (2011-01-23): "Chazelle gave a linear time algorithm for triangulating a simple polygon. Skiena wrote ... that it's "sufficiently hopeless to implement that it qualifies more as an existence proof"".
- **Why not then.** Nobody is paid to implement a 40-page algorithm that loses to a simple one in practice.
- **The crack.** Implement the unimplemented canon, each with a machine-checked correctness and complexity proof: Chazelle's triangulation, Willard's ordered-file maintenance, the Robertson–Seymour disjoint-paths algorithm, optimal Fibonacci-heap variants, Coppersmith–Winograd-family matrix multiplication. The check: the proof, and a measured crossover point or a demonstration that it lies beyond the size of the universe.
- **Opens.** The first honest table of which asymptotic results are real.

### 43. The Graph Minor theorem and its unknown lists
- **Source.** mathoverflow.net/questions/152405#answer-152537 (2013-12-21): "Roberton and Seymour's graph-minor theorem asserts that in every infinite sequence of graphs G_1, G_2, … there is i<j such that G_i is a minor of G_j." cstheory #answer-4496: "The constant hidden in their result is "galactic"."
- **Why not then.** Twenty papers over twenty years, 500 pages; the theorem promises a finite obstruction set for every minor-closed property and gives no way to find it. For the torus the list is known to exceed 17,000 graphs and is not known to be complete.
- **The crack.** Formalise the structure theorem, and in parallel run the search: complete, certified obstruction sets for the torus, the Klein bottle, apex graphs, linkless and knotless embedding. The check: each list comes with a proof of completeness.
- **Opens.** A deep theorem of the 20th century made effective.

### 44. The decidability frontier in dimension two
- **Source.** cstheory.stackexchange.com/questions/18846#answer-18868 (2013-09-04): "The Matrix Mortality Problem for 2x2 matrices. I.e., given a finite list of 2x2 integer matrices M1,...,Mk, can the Mi's be multiplied in any order ... to produce the all-0 matrix? (The 3x3 case is known to be undecidable. The 1x1 case, of course, is decidable.)" #answer-18852: "given a linear recurrence along with its initial values, does it take the value 0?"
- **Why not then.** These sit between number theory and automata, and each small case (Skolem at order 5, mortality for k matrices) is a separate hard paper.
- **The crack.** A campaign in the style of the busy beaver hunt: enumerate instances by size, decide each with a certificate, and collect the holdouts. The check: a formally verified decision procedure for a new fragment, or a named family of small instances that encodes an open problem.
- **Opens.** Whether a loop with two variables and linear updates can be analysed is a question every program verifier secretly depends on.

### 45. The books of counterexamples nobody wrote
- **Source.** mathoverflow.net/questions/53036 (2011), "Books you would like to read (if somebody would just write them…)", #answer-53886 in full: "Counterexamples in scheme theory". #answer-53059: "the supply of instructive examples they offer is usually appallingly small (spheres and projective spaces are the standard examples, but often there is little beyond). One reason is that to discuss interesting examples, one needs a lot of machinery".
- **Why not then.** Each counterexample costs an expert a week and earns nothing.
- **The crack.** For a formal library, generate the implication lattice between every pair of properties of schemes, spaces, rings and groups, and for every non-implication search for a witness and prove it one. The check: every cell of the table is a theorem. π-Base does this by hand for topology.
- **Opens.** Wished-for books as compiled artefacts; a test set for whether a library's definitions are right.

### 46. A contamination map of the literature
- **Source.** mathoverflow.net/questions/35468#answer-36020 (2010-08-18): "The (in)famous Jacobian Conjecture was considered a theorem since a 1939 publication by Keller (who claimed to prove it). Then Shafarevich found a new proof ..." mathoverflow.net/questions/351640#answer-351795 (2020-02-02): "the proper reaction is to strive for a more accurate view of the true state of the mathematical literature, and refuse to settle for comforting myths".
- **Why not then.** Reading everything is not a job.
- **The crack.** Formal Abstracts carried through: every theorem statement in a field's journals formalised, with its dependency edges, each edge marked checked, plausible or unlocated. Start where the debts are known: the classification of finite simple groups, the computer-assisted proofs never re-checked, the long PDE proofs. The check: the count of results resting on an unchecked edge.
- **Opens.** Mathematics with a bill of materials.

### 47. Hilbert's sixth, formalised while the ink is wet
- **Source.** Deng, Hani and Ma, arXiv:2503.01800 (2025): "we rigorously derive the fundamental PDEs of fluid mechanics, such as the compressible Euler and incompressible Navier-Stokes-Fourier equations, starting from the hard sphere particle systems undergoing elastic collisions. This resolves Hilbert's sixth problem, as it pertains to the program of deriving the fluid equations from Newton's laws by way of Boltzmann's kinetic theory."
- **Why not then.** The result is a year old and rests on a long combinatorial analysis of collision histories that few people can referee.
- **The crack.** The chain Newton to Boltzmann to Navier–Stokes as one Lean development. The combinatorics of collision trees is the swarm-shaped part. The check: the kernel, and a list of the explicit constants and time scales the paper leaves implicit.
- **Opens.** The first machine-checked link between particle dynamics and a fluid solver, which is the theorem every simulation in Part I silently assumes.

### 48. Glushkov's Evidence Algorithm
A proof assistant programme from Kiev, begun in the early 1960s: check mathematical texts written in a formal fragment of natural Russian, with the machine filling the gaps a reader would call obvious.
- **Source.** Lyaletski and Verchinine, arXiv:1005.4447 (2010): "The first public presentation of the system in question was made at the All-Union symposium "Artificial intelligence and automated research in Mathematics" (Kiev, Ukraine, 28-30 November 1978). It worked!" And: "Of course, a lot of functionality of the previous implementation has not been transferred into the new system."
- **Why not then.** ES-series mainframes, then 1991. The English successor, ForTheL/SAD, survives as Naproche inside Isabelle; the Russian-language system did not.
- **The crack.** The Evidence Algorithm finished: a controlled mathematical Russian that elaborates to Lean, with the "obviousness" prover Glushkov wanted supplied by current automation. Then feed it the Soviet textbooks sentence by sentence (Kolmogorov and Fomin, Shafarevich, Arnold's ODE, the Kvant library). The check: a chapter of a real Russian text accepted with no edits beyond markup.
- **Opens.** Reading Soviet mathematics with a machine that stops at every gap. A Russian-learning app whose reading material is proofs.

### 49. Arnold's Problems
- **Source.** mathoverflow.net/questions/46866#answer-46867 (2010-11-21): "It was posed by V.I. Arnold at his seminar in 1956. It appears as the very first problem in "Arnold's Problems": Is it possible to increase the perimeter of a rectangle by a sequence of foldings and unfoldings?"
- **Why not then.** The book collects the problems Arnold set his Moscow seminar every semester from 1956 to 2003, with comments on which were solved. Many were never attacked because the seminar dispersed.
- **The crack.** The whole book as a formal problem list: each statement formalised (Arnold's are often deliberately vague, so the formalisation is half the mathematics), status researched, and a swarm set on the open ones with numerical experiment first, since that was Arnold's own method. The check: statements reviewed against the commentary, proofs by kernel.
- **Opens.** The research agenda of the best problem-poser of the century, turned into a board.

### 50. The Russian constructive school as its own universe
- **Source.** mathoverflow.net/questions/30643#answer-30982 (2010-07-08): "The important two here are Markov's (russian) tradition, where it is assumed that all functions are computable. The other is Bishop's tradition".
- **Why not then.** Markov, Shanin, Tseitin and Kushner's analysis, where every real function is continuous and there are bounded monotone sequences with no limit, is largely untranslated and was abandoned when its authors died or emigrated.
- **The crack.** A Lean universe with Church's thesis and Markov's principle as axioms (synthetic computability), and Kushner's *Lectures on Constructive Mathematical Analysis* formalised in it. Its theorems are simultaneously statements about programs. The check: the Specker sequence and Tseitin's continuity theorem as kernel-checked results, then extraction of the witnessing programs.
- **Opens.** Analysis in which every existence proof runs. A natural logic for the Lean-to-hardware pipeline.

### 51. Turchin's supercompiler, closed on itself
Valentin Turchin (Refal, 1966; supercompilation, 1970s; *The Phenomenon of Science*) proposed a program transformer strong enough to be applied to itself, each application a "metasystem transition".
- **Source.** HN 14181176 (2017-04-24): "I am quite interested to hear if anybody has any thoughts on the work of Valentin Turchin, the author of Refal."
- **Why not then.** Turchin was forced out of the USSR in 1977. Self-application of a full supercompiler (the third Futamura projection by supercompilation) was pursued by a handful of people in Moscow and Pereslavl and never robustly achieved.
- **The crack.** A supercompiler for a small typed language with a proof that it preserves semantics, then the three self-applications, each checked. The check: the generated compiler-generator reproduces itself byte for byte.
- **Opens.** The self-upgrading verified compiler already here gains an optimiser derived from its own semantics. Turchin's cybernetic philosophy gets its experiment.

### 52. Half a million tablets
- **Source.** HN 26704981 (2021-04-05): "Cuneiform tablets are so numerous that they mostly just sit around untranslated. Would they be informative if we did translate them? Of course, but the manpower isn't there." HN 35957483 (2023-05-16), from someone who works with them: "proofreading hallucinated translations is more difficult that just doing the translation yourself."
- **Why not then.** A few hundred Assyriologists; five languages; broken clay.
- **What changed.** Sign recognition and fragment-join search work (the Fragmentarium project matched pieces of Gilgamesh). The second quote names the real obstacle, which is verification.
- **The crack.** Translation with provenance down to the sign: every rendered word carries the sign readings, the lexicon entry and the parallel passages that justify it, so a specialist checks a derivation and does not redo a translation. The administrative tablets are ledgers, so their arithmetic is a checksum. The check: totals that add up; joins confirmed by museum number.
- **Opens.** Four thousand years of economic time series, most of it never read; the data for 35.

### 53. Khipu
- **Source.** HN 37229610 (2023-08-22): "the khipu are entirely undeciphered except for arithmetic".
- **Why not then.** About a thousand survive; the Harvard and Open Khipu databases record knots, colours, ply and attachment direction, and the search space of encodings is vast.
- **The crack.** Treat it as cryptanalysis with a formal hypothesis language: enumerate encodings (phonetic, logographic, relational) as programs over the knot records, score each by compression and by the known constraints (the Santa River valley khipu matched to a Spanish census). The check: a hypothesis that predicts held-out cords.
- **Opens.** The only three-dimensional writing system. The same harness takes Linear A, Rongorongo, the Indus signs and Proto-Elamite.

### 54. Linear A
- **Source.** HN 30158126 (2022-02-01): "The Linear A & Cretan script are undeciphered in the sense that we do not know what phonetics the symbols stand for ... The Minoan language hypothesized to be written in these scripts is undeciphered in terms of vocabulary".
- **Why not then.** 7,000 signs of text in total, mostly accounts. Ventris had 30,000 for Linear B and a known language underneath.
- **The crack.** Exhaustive, certified hypothesis elimination: for each candidate language family, a search over sign-value assignments with a proof that no assignment in the family reaches a stated likelihood. A negative result over every documented family is itself a finding. The check: the method must first re-decipher Linear B and Ugaritic blind.
- **Opens.** Decipherment as a procedure with guarantees.

### 55. Sixteen thousand bags
- **Source.** Wikipedia, "Stasi Records Agency" (capture 2026-10-30): "Approximately 16,000 such bags came to be held by the BStU, which estimated that each contained between 2,500 and 3,500 document fragments. By early 2007 the contents of around 350 of these bags had been manually reconstructed by a small team of full-time workers".
- **Why not then.** The Fraunhofer "ePuzzler" was funded in 2007, processed a couple of dozen bags and stalled on scanning throughput.
- **The crack.** The reconstruction solver as an open system: fragment matching on shape, tear profile, paper, typewriter face and text continuity, with each proposed join carrying its evidence. Prove it on public shredded-document corpora and on the Cairo Genizah's several hundred thousand fragments. The check: joins confirmed by text that reads across the tear.
- **Opens.** Every torn archive: Genizah, Oxyrhynchus (half a million papyrus fragments, 5,000 published in a century), Dead Sea scrolls.

### 56. Palimpsests
- **Source.** hsm.stackexchange.com/questions/16222#answer-16240 (2024-02-21): "Hipparchus' star catalogue, long thought to be lost, was rediscovered in 2022 ... in the Codex Climaci Rescriptus, an ancient palimpsest found in Saint Catherine's Monastery on Mount Sinai." mathoverflow.net/questions/176425#answer-176437: Archimedes "washed (imperfectly, thankfully) from the pages".
- **Why not then.** Multispectral image stacks exist for thousands of erased pages. Reading them is done by a handful of scholars, by eye.
- **The crack.** Undertext recovery across every released stack, with the reading expressed as a probability per character and the star coordinates or theorem checked against what the text should say if genuine (precession dates a star catalogue). The check: astronomy and geometry are self-verifying content.
- **Opens.** Lost Greek mathematics and astronomy recovered at scale.

### 57. The Aṣṭādhyāyī as a program
- **Source.** HN 34015434 (2022-12-16): "The heart of Sanskrit grammar (articulated by Panini) provides for rule (i.e., sutra) based generation of these 162,00+ forms. However the grammar only has some 4,000 rules (sutras)." `sci.lang::tnnpj4$1f4n$1@dont-email.me` (2022-12-18) on Rajpopat's claimed resolution of the rule-conflict metarule.
- **Why not then.** The grammar is 2,500 years old, written in a compressed metalanguage with its own scoping and inheritance rules. Partial implementations exist and none derives everything.
- **The crack.** A Lean formalisation of all of the roughly 4,000 sūtras with the metarules as the interpreter, generating every form, with each rival conflict-resolution principle (the traditional one, Rajpopat's) as a parameter. The check: derive every attested form in the digitised corpus and count the failures under each principle.
- **Opens.** The oldest formal system on record, executed. A settled answer to a live philological dispute.

### 58. Existential graphs
Peirce called his diagrammatic logic his masterpiece. Alpha is propositional, Beta first-order, Gamma modal and higher-order and unfinished at his death; most of his 100,000 manuscript pages are unpublished.
- **Source.** HN 41569182 (2024-09-17): "They are also based on diagrammatic representations of mathematical objects with a small set (somewhere between 3 and 6 depending on how you count inversion) of permissible rewrites. Existential Graphs are powerful enough to represent propositional or predicate logic with the exact same rules of inference!"
- **Why not then.** No medium: a proof is a film of a diagram being rewritten.
- **The crack.** A proof assistant whose terms are the graphs: Alpha and Beta with soundness and completeness proved against Lean's logic, then a reconstruction of Gamma from the manuscripts with each candidate reading checked for consistency. The check: any Lean proposition round-trips, and a proof is a replayable animation.
- **Opens.** A visual, touch-first proof interface with a pedigree; the board for 12.

### 59. The Analytical Engine
- **Source.** plan28.org (2026 capture): "Sobering because of the complexity of what is involved in reverse engineering detailed intention and algorithmic principles from the mechanisms depicted in the drawings and their accompanying notations." And on Babbage's Mechanical Notation: "especially for the Analytical Engine about which practically nothing has been published." HN 4648500, John Graham-Cumming, 2012: "there was never an Analytical Engine built".
- **Why not then.** Plan 28 began in 2010. A decade went to cataloguing 7,000 sheets; two volunteers are still deciding whether Plan 27 or 28a is complete enough to build.
- **The crack.** Babbage's Mechanical Notation given a formal semantics. It was a hardware description language in 1826. Then each Plan transcribed into it, the timing and carry logic checked, the gaps located and filled with the minimal consistent mechanism, and a rigid-body simulation run to compute Bernoulli numbers from Lovelace's table. The check: the simulation executes Note G, including its famous bug.
- **Opens.** A verified design that a foundry could cast. The method for any machine known only from drawings.

### 60. OpenWorm, and the organism as a specification
- **Source.** HN 22148499, John Nagle, 2020-01-25: "See OpenWorm, which is still struggling to simulate C. elegans, a nematode. It's close to the simplest organism with a nervous system. Fully mapped, 302 neurons. They have the wiring diagram, but not the weights."
- **Why not then.** Volunteers, no weights, and no criterion for "done".
- **What changed.** Whole-brain calcium imaging of freely moving worms now exists for hundreds of animals; a fly brain already runs here.
- **The crack.** The worm as a refinement problem: a behavioural specification (the published ethogram), a body, and a search over synaptic parameters constrained by the imaging, with the claim "this model is a worm" reduced to a battery of perturbation experiments from the literature that the model must reproduce. The check: predict the outcome of a laser-ablation study the fit never saw.
- **Opens.** A definition of what it means to have simulated an animal.

### 61. The 149 genes
JCVI-syn3.0 (2016) is the smallest genome that sustains a free-living cell: 473 genes.
- **Source.** HN 11356101 (2016-03-24), quoting the paper and asking: "One question I would have is "Are there homologs to the 149 unknown function genes in the human genome"?"
- **Why not then.** The first whole-cell model (Karr 2012) took a lab years for one organism and one cell cycle, and a third of the minimal genome had no assigned function.
- **What changed.** Structure prediction gives a fold for every one of them; a 4-D whole-cell kinetic model of syn3A was published in 2022; the unknowns are now around 90.
- **The crack.** The minimal cell as a closed specification: a model in which every gene has a stated role and the cell divides, with the unknown genes assigned by search over functions that make the model's closure proof go through (the same closure logic as 20 and 34). The check: predicted lethality of each double knockout against the transposon data.
- **Opens.** The first organism understood completely enough to be re-derived.

### 62. Cyc
- **Source.** HN 23727390 (2020-07-03): "by 2017 [Lenat] and his team had spent about 2,000 person-years building Cyc, approximately 24 million rules and assertions".
- **Why not then.** Hand entry by trained ontologists, a proprietary knowledge base, and no global consistency check; Lenat died in 2023.
- **The crack.** The experiment Cyc could not afford: common sense as a typed, machine-checked library, written by a swarm, organised into microtheories with explicit assumptions, where an entry is admitted only if it is consistent with what is there and discharges a test question. The check: consistency by kernel, coverage by a held-out question set.
- **Opens.** A knowledge base an agent can reason from with proofs. The 2,000 person-years are now a week of quota.

### 63. Music theory as a formal science
- **Source.** music.stackexchange.com/questions/7206#answer-7222 (2012-09-17), on the field's open questions: "Further exploring and utilizing advanced or uncommon temperaments such as non-twelve-tone octaves (equal or non-equal tempered) or temperaments that don't use a 2/1 octave as a fundamental basis. A specific challenge in this is to find what sounds musically "natural" and appealing". #answer-7208: "Because of the lack of a proper definition ... it's really hard to define any chord as consonant/dissonant."
- **Why not then.** Regular temperament theory was worked out on the tuning mailing list by Gene Ward Smith, Graham Breed and Paul Erlich in exterior-algebra language and never published as mathematics. Lerdahl and Jackendoff's generative theory (1983) left its preference rules unweighted, so it has never been fully implemented.
- **The crack.** Both, formalised: temperaments as a Lean library (vals, commas, the lattice of temperaments with optimality theorems), and tonal structure as a grammar with learned weights that parses the whole public-domain corpus. Then compose in systems nobody has heard, with a synthesiser lowered from the same definitions. The check: predicted consonance rankings against listener data; parse agreement with published analyses.
- **Opens.** New harmonic worlds with their theory supplied. Music for 3.

### 64. The logics nobody formalised
- **Source.** mathoverflow.net/questions/302110 "The logic of Buddha: a formal approach" (2018), #answer-302134 citing Bilimoria: "The paper explores the Mīmāmsā, Nyāya, Jaina and Buddhist theorizing on the various forms and permutations of negation, denial, nullity, nothing and nothingness, or emptiness."
- **Why not then.** The catuṣkoṭi, Jaina sevenfold predication, Navya-Nyāya's technical language of absence and limitors, the Talmud's hermeneutic rules, the Mohist canons: each has one or two papers proposing a formalisation and nobody comparing them.
- **The crack.** Each tradition's inference rules as an object logic in Lean, with the canonical arguments of its texts checked in it, and the translations between traditions proved or refuted. The check: Nāgārjuna's and Gaṅgeśa's actual arguments go through in the proposed logic or they do not.
- **Opens.** Comparative logic as an exact subject. A serious answer to how many logics humans have invented.

### 65. Projects that wanted a crowd
- **Source.** mathoverflow.net/questions/219638#answer-219880 (2015-10-02), proposing the lonely runner conjecture for eight runners: "The aim of this proposal would be to find a project that a massive number of people (including amateur mathematicians) might actually effectively contribute to".
- **Why not then.** Polymath projects stalled when the case analysis outgrew the volunteers. (I recall the eight-runner case falling to a computer-assisted proof in 2025; I did not find that in the crawl, and it would make the first task formalising that proof and pushing past it.)
- **The crack.** Run the whole proposal thread (lonely runners, the circulant Hadamard conjecture, Rota's basis conjecture, Ruzsa's congruence-preserving functions) as swarm projects with a Lean blueprint each, so every contributed case is a checked lemma. The check: the blueprint's dependency graph going green.
- **Opens.** Polymath as an operating mode, not an event.


## The ten I would most want to see attempted

1. **The Kourovka ♯ problems (36).** The editors of a sixty-year-old Soviet problem book have printed, this month, a public request for someone to confirm or refute machine-proposed solutions. That is a door held open. Walk through it with Lean and the result is a verification desk for a whole field, with this person's name on the first letters.
2. **The Autoverse (1), with typed AlChemy (28) and the soup (27) as its three chemistries.** A deterministic universe, defined once in Lean, bit-exact on GPU and FPGA, with something alive in it that was designed and then starts to change. Everything already built here (the lowering pipeline, the proofs, the determinism discipline from the RTS work) points at this and nothing yet uses it for it.
3. **The Evidence Algorithm finished (48), with Arnold's Problems (49) and the Markov school (50) as its first texts.** It joins the wish to read Soviet mathematics, the Russian-learning app and the Lean spine into one object: a machine that reads a Russian proof and stops where it does not follow.
4. **The seed with its closure proved (20), and its twins the sealed jar (34) and the minimal cell (61).** One closure prover, three substrates: machines, ecosystems, genes. It is the entry into actuation and wet biology that costs a litre jar and a 3D printer to test, and it answers a question NASA dropped in 1980.
5. **The nuclear salt-water rocket (7).** The inventor said on the record that he stopped because he lacked a weapons lab's simulator. That simulator can now be written in the open. A yes or a no ends a thirty-year argument and the code then eats the rest of the torchship shelf.
6. **BB(6) down to its cryptids (37).** The cleanest swarm-and-kernel problem in mathematics, with a live community, an established certificate format, and an end state that is a short list of machines each equal to an open problem in number theory.
7. **The Analytical Engine from Babbage's own notation (59).** A formal semantics for an 1826 hardware description language, a verified design recovered from 7,000 drawings, and a simulation that runs Lovelace's program. It is `don` for the first computer.
8. **Half a million tablets, read with derivations (52).** The practitioner in the thread says the bottleneck is that checking a machine translation costs more than translating. Translations that carry their own sign-level justification, with ledger arithmetic as the checksum, remove that bottleneck, and what comes out is the longest economic record on Earth.
9. **The fly's developmental program (30).** There is a connectome running in a body on this machine. The genome that grew the original is a thousand times too small to list its synapses, so a short program exists. Finding it turns a scanned brain into a recipe, and recipes can be bred (29) and raised (16).
10. **Rod logic at the atoms (24) and the Launch Loop (9), as one claim: designs for technologies that do not exist yet can be proved before they are built.** A netlist-to-atoms compiler and a distributed controller for a 2,000 km dynamic structure both come out of the same Lean-to-hardware toolchain. Drexler and Lofstrom each carried a design alone for decades for want of exactly this.

## Threads and corners found and not mined

Seen in the crawl, with pointers:
- `rec.arts.sf.science` (434,246 messages in `mailing_lists.messages`): "Changing the Past" by Jesse Mazer, 6,020 words, 2001-01-09 (`...::Jesse.Mazer-69C46E.14422009012001@news.brown.edu`), a worked treatment of consistent time travel that bears on the retrocausal RTS; "Learning a language from STL radio signals" (2007-11); "Magnetovores" (2007-04); "What Good is a Baby?" (2003-10); "Uplifting, the Octopus, and genetics" (2003-09), the best uplift thread I saw and I did not read it through; "Orion Drive space battle" (2006-07, Luke Campbell); "Religion and space" (2001-11, George Herbert). Luke Campbell, Erik Max Francis, Isaac Kuo, George William Herbert and Henry Spencer are the authors to filter on.
- `rec.arts.sf.written`: Greg Egan posts there under `gregegan@netspace.net.au` (2006–2007: "hating the creator", "Permutation City FAQ", a Diaspora FAQ thread with Jo Walton and Keith Lynch). He also posts physics on `sci.physics` and `sci.physics.research` with John Baez (2+1 gravity, 2006). `original_author LIKE '%gregegan%'` is a whole seam.
- `sci.space.tech`: Dani Eder's "canonical list of space transport methods" (17,470 words, 1994-10-19, `sci.space.tech::2688@hsvaic.boeing.com`), about a hundred launch and propulsion concepts each with a status line; Geoffrey Landis's "Interstellar Flight" two-part post (1995-10-16); "Star Drives: A Catalog" (17,625 words, 1996-09-27 repost of a 1991 list). Each entry of Eder's list is a candidate for the treatment in 7.
- `sci.nanotech` (moderated by J. Storrs Hall): Robert Freitas's "Police Nanites II" (5,104 words, 1997-03-24) on blue goo and active shields, with numbers; the Foresight Updates of 1990; the 1991 "Nanoelectronics" thread on reversible logic and heat. Freitas's own sites are in `crawl.pages`: `www.molecularassembler.com` (993 pages, the full text of *Kinematic Self-Replicating Machines*, whose chapter 3 is a catalogue of every replicator design from 1950 to 2004 and chapter 5.1 a 137-dimension design space), `www.rfreitas.com`, `www.xenology.info` (his 1979 *Xenology*, 211 pages).
- `comp.ai.alife`: Hendrik Tiedemann, "Theory of Selfreproducing Automata And Life (very long)", 8,320 words, 1995-02-02; Steve Grand's posts as `steve.grand@cyberlife.co.uk`.
- `sci.math.symbolic`: the 2004 thread "LISP routines to do symbolic differentiation, re Risch alg." and the 2006 Manuel Bronstein memorial thread.
- `crawl.pages` hosts with depth I only sampled: `launchloop.com` (26,651 pages; also Lofstrom's Server Sky), `www.orionsarm.com` (77,492 pages; I pulled nothing usable, the Encyclopedia Galactica index pages are a megabyte each and need per-article queries), `www.projectrho.com` (474 pages averaging 250 KB; the engine list pages quote primary papers at length), `www.antipope.org` (9,280 pages; the "World building 404" comment thread, 2012-01, argues planning at scale), `www.centauri-dreams.org` (5,136), `www.fourmilab.ch`, `yarchive.net` (Henry Spencer and others, curated), `wiki.bbchallenge.org` (1,055 pages).
- MathOverflow questions listed and not read: 100265 "Not especially famous, long-open problems which anyone can understand" (115 answers); 296312 "Do you know important theorems that remain unknown?"; 1924 "reasonable-sounding statements that are independent of ZFC"; 15444 "Examples of eventual counterexamples"; 56677 "What notions are used but not clearly defined in modern mathematics?"; 291158 "Proofs shown to be wrong after formalization with proof assistant"; 311071 "Which mathematical definitions should be formalised in Lean?"; 309191 "How to be rigorous about combinatorial algorithms?"; 371606 "good mathematical models for spider webs"; 37151 "big problems in probability theory". On cstheory: 174 "Major unsolved problems in theoretical computer science?" (60 answers); 22493 "Are there any open problems left about DFAs?". On proofassistants: 72 "Can a theorem prover reason about its own faulty hardware?"; 1779 on formalising games where each player is a program reading the other's code. On worldbuilding: 122564 "Would planets be cubic in my cuboverse?" (an Egan-grade answer deriving equipotentials under a non-Euclidean metric); 26773 "Moons of Moons of Moons"; 48435 on a real World Tree.
- HN items worth following: 50391488 (2026-11-06) "A medieval map mystery may be solved", on how portolan charts were made; 35426944 on Lukyanov's 1936 water integrator; 34475895, Brusentsov in his own words on why Setun was ternary; 12081712 on regular temperament; 40118220 citing Turchin's "A dialogue on Metasystem transition".

Not reached at all:
- `reddit.posts` and `reddit.comments` (r/IsaacArthur, r/rational, r/worldbuilding, r/HFY, r/AskScienceFiction, r/printSF long threads). No queries run.
- `embeddings.chunks` semantic search, `internet_archive.items`, `openalex.works`. Everything here was lexical; the wish-language finds ("if only", "someday") would come faster by embedding.
- Extropians and SL4 (Bradbury's Matrioshka brains, Sandberg's Jupiter-brain physics, Hanson), `comp.theory`, `sci.logic`, `sci.archaeology` (718,392 messages), `sci.econ`, `sci.lang` beyond two probes, `sci.crypt`, `sci.physics.research`.
- Brin's uplift as genetics and as cetacean and corvid communication (one empty probe); Dyson's "Time Without End", the Dyson tree and Astrochicken; Stephenson's Anathem and its Long Now relatives; Banks beyond one line; Niven's Smoke Ring orbital ecology; Schroeder's thalience; Stross's Glasshouse; Clarke; the Strugatskys and Soviet SF generally; Tsiolkovsky and Tsander's own papers.
- Fields in the brief I did not touch or only grazed: control theory (the Blondel open-problem book), numerical analysis (Trefethen's and Kahan's lists), materials (crystal structure prediction; mattermodeling 1581 has only two answers), synthetic biology practitioner forums, law (deliberately light, since law-to-silicon was on the rejected list; the Talmudic and Roman-law formalisation literature is the unexplored part), economics beyond planning, cartography (Venice Time Machine, portolans), astronomy archives (Harvard plates, Babylonian diaries), medicine (the Physiome and Guyton's 1972 circulation model), Leibniz's unpublished Nachlass, Ramanujan's notebooks, and the OEIS's unproved conjectures. Probes for these came back empty on the tokens I tried, which means the tokens were wrong.
