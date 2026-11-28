# Orion's Arm: the worked-out parts (hunt of 2026-11-27)

## Tool status (read first)

**Embedding search did not work.** The Scry MCP server is connected and `sql`, `rerank`, `fetch` and the hosted
judge `jev()` all run, but:

- `mcp__scry__embed` refuses: "Embedding creation requires Scry embed scope" (the key has scopes `scry`, `read` only),
  and the account holds no stored vector handles to reuse.
- `embeddings.crawl_pages` has **zero** chunks for host `www.orionsarm.com` (counted from the metadata columns), and
  `forums.posts` has no Orion's Arm rows, so there would be nothing to search even with a handle.

Fallback used: lexical SQL over `crawl.pages` (host `www.orionsarm.com`: 71,878 text versions, 53,420 distinct URLs;
2,531 distinct Encyclopaedia Galactica article URLs, 329 topic pages, 33,820 forum `showthread` URLs), with the
hosted judge `jev()` as the semantic layer over lexical candidate sets. Method notes are at the end.


A coverage fact that shapes everything below: the crawl holds only the forum's **public** boards (Real Life But OA
Relevant 612 threads, Arrivals Lounge 389, General Off-topic 187, Latest from OA 177, Books/Games 143, Suggestion Box 89,
Worldbuilders Resources 70). The boards where articles are actually argued into canon (General Setting Discussion, EG
article drafts) return the MyBB "not logged in or do not have permission" page to the crawler, 965 thread ids of them.
So the forum finds here are the numerical arguments that leaked into the public boards, and the member-only boards are
the biggest unmined seam (see the end).

People to follow, since the brief says to follow the ones who calculated: **Adam Getchell** (metric engineering:
wormhole metrics, ESAA warp, Ultimate Chip numbers, W-brains), **Todd Drashner** ("Drashner1": brain sizes, wormhole
bus counts, mass-stream structures, void factories), **Luke Campbell** (weapons, drives, wormhole termini; the Atomic
Rockets physicist), **Steve Bowers** (megastructures, starlifting), **Anders Sandberg** (the original computation and
toposophy material), **Tachyon** (forum handle; the particle physics: Q-balls, monopoles), **Liam Jones** (the 2020s
Nexus topology and linelayer rewrite), **Bob Jenkins** (reversible computing thread), **iancampbell**, **Rynn**
(the biologist who says what biology will not do), **JohnnyYesterday**.

---

## A. Minds and their substrates

### 1. The S0 to S3 brain table: mass, volume, ops/sec, backup size, per toposophic level
A single table that commits the setting to numbers for every kind of mind: a baseline is 1.5 kg and 1e18 ops/s; an S1
hyperturing is 55 kg, a 25 cm cube, 1.56e22 ops/s; an S2 is 4,031 kg of Ultimate Chips in a 50 m support structure,
5.1e27 ops/s; an S3 is a 2000 km moon-brain of 7e21 kg, 2.97e38 ops/s, with a surface bandwidth that makes its own
backup take nine hours.
- Source: "Toposophic Level and Brain Size", https://www.orionsarm.com/eg-article/4a53a8f690f09 (Drashner and others, 2009 onward).
  "A typical S:3 has memory capacity of 1.64e45 bits, and a maximum bandwidth at the surface of 5.12e40 bits/sec. This
  means it would take nearly nine hours to transmit the S:3's mind to another location or copy it into a Backup".
  (The same table row prints 1.64e55 bits two lines earlier: an internal inconsistency nobody has reconciled.)
- How far: S0 to S3 are worked. Drashner in forum thread 2548 (2016-12-11): "we still need to write up entries for S4
  and S5 and are still working on the parameters for S6." The ratios between levels (15,600x, then ~3e5x, then ~6e10x)
  are stipulated, not derived from any theory of what a singularity is.
- Building it: a checked "mind budget calculus": a small formal theory with units in which each row of the table is a
  theorem from stated physical bounds (Landauer at the stated temperature, Bremermann, Bekenstein, phonon or photon
  bandwidth through the bounding surface, heat rejection area). First hard problem: the rows mix ops, bits and bit/s
  without saying which bound binds; you must decide what an "op" is. Made of: a units-carrying real-analysis library
  and a handful of inequalities. At the end: the table regenerated with every cell tagged "derived", "consistent but
  free" or "violates bound X", and S4 to S6 rows filled in by the same machine.
- Opens: every later article (hypernodes, backups, copy times, ascension durations) hangs off these cells.

### 2. The Ultimate Chip, and the argument about whether reversible logic breaks it
The S2 processor is specified to five significant figures: a 1 cm x 1 cm x 1 mm diamondoid slab, 0.352 g, 300 K, 100 W,
phonon logic, 5.09911e21 bit/s processed, 4.88e20 bits stored, 8.77e23 bit/s of I/O.
- Source: "Ultimate Chip", https://www.orionsarm.com/eg-article/48507b746e356 (Adam Getchell and Todd Drashner, 2007-04-04).
  "Ultimate chips use phonon (quantized vibration packets) based computation and data transmission methods which are
  much more efficient than photon based designs at temperatures below ~1000 degrees Kelvin in a diamondoid substrate."
  Tachyon's counter-figure in the thread below comes from Warren D. Smith's notes on physical limits of computation.
- The disagreement: forum thread "Helical Logic Computation", https://www.orionsarm.com/forum/showthread.php?tid=282
  (2013-06). JohnnyYesterday brings Merkle and Drexler's helical logic: "At the energy dissipation rate of 10^-27
  joules per logic operation, times 10^27 operations per second, gets you a total power consumption of ... 1 watt."
  Tachyon: "That sounds a bit high. General physical limits gives about 10e22 bits/s-cm^3". Drashner concedes: "To
  date, we do NOT have reversible computing really addressed in the setting, mainly because we haven't been able to
  find much solid info on it." They stop there; the chip stays irreversible and room-temperature.
- Building it: an actual design study of a phonon logic gate in a diamond lattice (phononic crystals, isotopically
  patterned C12/C13 as the article's own memory scheme suggests), simulated with lattice dynamics, to find where the
  5e21 figure sits relative to what a gate needs. First hard problem: a phonon switch with gain and fan-out at 300 K
  (phonon-phonon scattering is exactly what destroys your signal). Made of: molecular dynamics plus a Boltzmann
  transport solver. At the end: either a gate library with measured energy per switch, or the reason the chip has to
  run cold, which changes the whole brain table.
- Opens: phononic computing is a real, thin literature; a serious gate design is publishable physics, not fan work.

### 3. "Clearing bits far away from computation": a thermodynamic architecture nobody finished
A newcomer proposes splitting a computer into a cold reversible core and a remote hot eraser, shuttling garbage bits
out and fresh zeros in, so the dense part never has to shed Landauer heat locally.
- Source: Bob Jenkins, https://www.orionsarm.com/forum/showthread.php?tid=1560 (2015-06-05). "You don't have to clear
  bits at the same place that computation consumes zeros. You could clear bits someplace safe to generate heat, toss a
  bunch of bits to the computation, swap zeros for random bits, then toss the random bits back to be cleared again."
- How far: four pages, mostly the admins trying to understand it ("I'm not entirely clear on what you're describing");
  Jenkins explains Bennett-style uncomputation and bit swapping. Nobody computes the transport cost: the zeros are a
  material resource with a flux, and the channel carrying them has its own dissipation and its own surface-area limit.
- Building it: a model of a computer as a three-part heat engine (reversible core, bit conveyor, remote eraser) with a
  theorem bounding computation density by zero-bit flux through the core's surface, plus a cycle-accurate simulator of
  a reversible machine (Bennett pebbling) that reports garbage-bit production per useful op for real programs. First
  hard problem: adiabatic transport of bits at finite speed. At the end: a design curve "ops per m3 against distance to
  the radiator" that tells you the shape of a J-brain, and a pebbling compiler.
- Opens: this is the missing reason a Matrioshka brain is shaped the way it is; also a real low-power architecture idea.

### 4. Archailect Architecture: counting the wormholes a moon-sized mind needs to stay fast
A back-of-envelope that treats a planet-sized brain as a network design problem: light-lag forces the mind into 150 km
modules, each needing a wormhole to a central switch, and then the author reduces the wormhole count by packing.
- Source: "Archailect Architecture", https://www.orionsarm.com/eg-article/48eb4e4ee73d4 (Todd Drashner).
  "Arrange the cubical modules in groups of 26 built around a central wormhole bus. Imagine an array of modules looking
  something like a Rubik's cube ... Taking our 1556 modules mentioned above and dividing by 26 gets us: 60 wormholes."
- How far: cubes instead of spheres "because the numbers were easier", a single central switch, speeds in multiples of
  "human thought speed". No traffic model, no account of what fraction of a thought needs global coherence.
- Building it: the general problem: given a volume of compute elements with a latency budget and a price per
  zero-latency link, place the links. It is a facility-location problem on a ball with a strange metric (shortcuts).
  First hard problem: the workload, i.e. what communication pattern a mind has; borrow it from connectome statistics
  or from a large neural net's activation traffic. At the end: optimal shortcut topologies for brains of each size,
  and a law for how wormhole count scales with radius.
- Opens: the same optimiser answers the non-fictional question of where to put a few very expensive low-latency links
  in a datacentre or a brain-scale neuromorphic machine.

### 5. W-brains: wormholes as the gates of a quantum computer
An S6 mind whose circuitry is the wormhole network itself, justified by a real paper on "warp-drive" quantum algorithms.
- Source: "W-Brain, Distributed Wormhole Brain", https://www.orionsarm.com/eg-article/48474892bdb15 (Adam Getchell, 2007-08-29;
  reference: Nakahara, Vartiainen, Kondo, Tanimura, Hata, "Warp-Drive Quantum Computation").
  "Unlike J-Brains and M-Brains, which use wormholes to get around the Bekenstein Entropy bound, W-Brains actively use
  the wormhole links themselves to dramatically increase the efficiency of the (quantum) computation process itself."
- How far: one page. The cited paper is about time-optimal unitary paths (shortcuts through the unitary group), and
  the article reads "warp" literally; nobody on the project checked whether the analogy carries any physics.
- Building it: take it seriously as a question in complexity theory: what does a computer gain from closed or nearly
  closed causal shortcuts that stop just short of a CTC? (Aaronson and Watrous settled the full-CTC case: PSPACE.)
  The Orion's Arm case is the unstudied one: links with large but sub-critical time advance (see find 9). First hard
  problem: a computational model for "chronology-protected" networks. At the end: a theorem placing that model.
- Opens: a real complexity class with a science-fiction name, and a constraint on what the Known Net could compute.

### 6. The Nearbaseline Archailect Femtosecond Emulation Project
Twelve billion humans spend thirteen centuries hand-executing, in additions and multiplications, one femtosecond of a
god's thought, to demonstrate Church-Turing against the claim that archailects are beyond computation.
- Source: https://www.orionsarm.com/eg-article/480d42b427565. "When possible, they showed their work at each step ...
  When they did rely on outside aid, participants would annotate their work and demonstrate that they understood what
  each instruction was for." And: "the involved nearbaselines would themselves become a very, very slow archailect."
- How far: the article works out the sociology (churn of participants, sponsorship, the instruction set filling a gas
  giant's memory) and stops before the result: "preliminary analysis will be complete by 15000 a.t."
- Building it: this is a protocol design problem that now has real tools. A crowd executes a huge computation in
  human-checkable steps; you want a certificate that the whole was done right when workers come and go for centuries.
  That is incrementally verifiable computation with humans as the prover's hands. First hard problem: an instruction
  format a person can execute and a folding scheme can commit to. Made of: a tiny human-executable VM, a transcript
  commitment, a recursive proof over step batches. At the end: a system where ten thousand people (or agents) carry
  out a large inference by hand and anyone can verify the final activation. Run one forward pass of a small language
  model that way and publish the proof.
- Opens: "computation as a civic ritual"; also the cleanest demonstration of what understanding-by-execution does not give you.

### 7. Matrioshka Hypernode: take the star apart first
Bradbury's Matrioshka brain wastes the star; the hypernode starlifts it, keeps the hydrogen in cold storage, burns it
in conversion reactors at a chosen rate, and builds the processor shells from the star's own metals.
- Source: "Matrioshka Hypernode", https://www.orionsarm.com/eg-article/484737879bb05. "Starting from a Solar mass star,
  a typical hypernode can provide itself with some 2.76E28kg of building material and 1.9E30kg of H2 and He for power
  production ... a hypernode class Matrioshka has an operational lifetime of well over 10 trillion years".
- How far: mass budget and population (2.77e28 modosophont minds on 100 W chips) are computed. Storage of 1.9e30 kg of
  hydrogen without it re-collapsing is asserted ("conveniently sized masses"), as is the reactor.
- Building it: a design tool for stellar-mass cold storage: what sizes and orbits of hydrogen bodies are stable against
  collisions, Jeans collapse and evaporation for 1e13 years. First hard problem: long-term N-body stability of a swarm
  that is most of a solar mass. At the end: a certified-stable disassembled star, as an orbit catalogue.
- Opens: the general "husbanding" problem that every deep-time proposal (Dyson, Adams and Laughlin) leaves to the reader.

## B. Wormholes, causality and metric engineering

### 8. Chronology protection as a network management problem: Visser collapse and Roman rings
The setting allows wormholes and forbids time machines by a mechanism, not a decree: bring two mouths within their
time offset and vacuum fluctuations pile up and destroy the hole. The interesting part is multi-hole loops.
- Source: "Wormholes", https://www.orionsarm.com/eg-article/48545a0f6352a (Drashner and Getchell, with Sandberg and Inniss; 2006-03-13).
  "Of far greater concern is the possibility of a 'Roman' configuration ... a set of wormholes by themselves are not
  time machines, but form a network that does produce a time machine. If a Closed Timelike Curve starts to form, the
  Visser Effect will propagate through the wormhole network ... This will result in the collapse of the smallest or
  least stable wormhole pair in the affected network".
- How far: the single-pair condition is stated exactly (mouth separation must exceed time displacement). For networks
  they give the qualitative rule and the failure mode (weakest link dies). Which link is "least stable", and what a
  ship in transit experiences, is left out.
- Building it: a formal model: a graph of spacetime events with wormhole edges carrying (delta-x, delta-t), and the
  property "no cycle is timelike or null". Deciding it is a negative-cycle problem in a Lorentzian weight; maintaining
  it while mouths move at relativistic speed is an online version. First hard problem: the right weight semiring
  (intervals are not additive around a loop of moving mouths). At the end: a verified chronology checker and a
  traffic simulator that shows a Roman collapse propagating.
- Opens: finds 9 and 10 are both instances; also it is a clean playground for anyone who has built a causally odd game engine.

### 9. The Nexus Foliation: a global time-slicing that 7,875 trunk wormholes must agree with
The 2020s rewrite of the Nexus article gives real topology (10 million stargates, 33,600 relays of 300 gates each, 126
fully meshed super-relays, any-to-any in five hops) and then names the constraint that makes the mesh hard.
- Source: "Wormhole Nexus, The", https://www.orionsarm.com/eg-article/48fba16bdae54 (rewritten by Liam Jones and others).
  "only 7,875 wormholes are needed to connect all current super-relays. However, the resultant loops need careful
  management. The time displacement of all wormholes between super-relays must be aligned with the Nexus Foliation to
  avoid Visser Collapse."
- How far: the counts and hop bound are right (126 choose 2 is 7,875). The foliation is named, not constructed: no
  account of how a linelayer flying at 0.9c delivers a mouth with a prescribed time offset, or what slack exists.
- Building it: a constructive scheduler: given star positions and linelayer speed limits, output launch times and
  cruise profiles so that every delivered mouth lands on a chosen spacelike slice, and prove the resulting graph
  acyclic in the sense of find 8. First hard problem: the tree part is free but the complete graph on super-relays is
  heavily over-constrained; you need to know whether a foliation exists at all for a given geometry and speed cap.
  At the end: a buildable Nexus (or a proof that the canon one needs some links slower than stated).
- Opens: a real theorem about embedding shortcut graphs in Minkowski space; I could not find this problem in the physics literature.

### 10. Causal Fortresses and the Buy Time Machine: using sub-critical time offsets as an asset
If you may hold a wormhole just short of closing a causal loop, you can ring a star with sensor mouths that sit in the
global future of the home mouths and get hours to years of warning of anything approaching.
- Source: "Causal Fortress", https://www.orionsarm.com/eg-article/60d39bb88d473; and "Buy Time Machine, The",
  https://www.orionsarm.com/eg-article/5b3d223e77fbd (Ryan B, 2018-07-04): "A wormhole travelling a distance of 10
  light years at 0.707c will complete the journey in ten years within its own reference frame ... any traveller coming
  through the wormhole into the past is six years outside of their historic light cone."
- How far: the single worked example above (it checks: 14.1 years outside, 10 years proper, so the far mouth leads home
  by 4.1 years across 10 light-years, 5.9 years short of closing a loop). The fortress article gives its geometry in
  words. Nobody works the adversary's side: an attacker who brings their own wormholes.
- Building it: a game. Two players place and move wormhole mouths under the no-CTC rule; information advantage is the
  resource. First hard problem: an engine whose state is a set of worldlines plus a consistency checker, where
  "seeing the future" is ordinary message passing along odd edges. At the end: a playable strategy game in which early
  warning, feints and deliberate Visser-collapsing of the enemy's links are the moves, and the rules are just special relativity.
- Opens: the owner's retrocausal RTS study is the obvious neighbour: this is the version where the time travel is
  physically licensed and the paradox-prevention is a mechanic rather than a patch.

### 11. Comm-gauge wormholes and the 1 percent rule
Small wormholes are easier to make and harder to keep: anything with more than about 1 percent of the hole's rest mass
passing nearby destabilises it, so data links need active transapient stabilisation.
- Source: "Wormholes" (as above). "Because destabilization can result from the close passage of as little as 1% of the
  wormhole rest-mass, exotic gravitational artifacts are enough to convert microscopic wormholes into microscopic black holes."
- How far: the article sets mouth sizes (327 AU of curved region for a traversable gate), a thin (<1 cm) exotic shell
  violating ANEC, and a mass limit on what may transit. The stability numbers are from linearised thin-shell analyses
  (Visser, Poisson) quoted without the model.
- Building it: numerical relativity of a thin-shell Morris-Thorne-Kuhfittig throat under a passing perturber, with the
  shell's equation of state as the free parameter. First hard problem: a stable evolution scheme through an
  ANEC-violating shell (most codes assume energy conditions for well-posedness). At the end: stability diagrams the
  encyclopedia could cite instead of a round 1 percent, and a real answer to "what does the stabiliser have to do".
- Opens: the control-theory reading of exotic matter: stabilisation as feedback, with a bandwidth requirement.

### 12. Weylforge: the machine that makes a wormhole, specified down to the accelerator count
- Source: "Weylforge", https://www.orionsarm.com/eg-article/4a5dd245a6820. "Consists of twenty 'accelerator arrays' of
  magcarbon nanotube re-enforced linear accelerators, placed at the vertices of an imaginary dodecahedron. Each
  accelerator array consists in turn of twenty linear accelerators, each less than a centimeter in diameter but
  anything up to 10 million kilometers in length". Energy: "approximately 3% - 10% of the daily power output of a
  Sol-type G-class star (Approx. 1E30 - 3.34E30 Joules)", onto a 20 to 30 micron magmatter seed.
- How far: geometry, energy and the two rival accounts of what the seed is for (target, or imploded into a black hole
  that is "somehow converted"). The article itself prints "prestressed (?)". The conversion step is the declared gap.
- Building it: the honest sub-problem is the implosion: 400 beams converging from a dodecahedral arrangement onto a
  micron target is inertial confinement at absurd scale, and its symmetry and timing tolerances are computable. First
  hard problem: beam pointing over 1e10 m to 1e-5 m (a part in 1e15) with light-lag in the control loop. At the end:
  a tolerance budget that says whether the forge is a pointing problem or a physics problem.
- Opens: the kugelblitz literature (making a black hole from converging radiation) has the same geometry and recent
  results saying vacuum polarisation prevents it; that is a published objection the article predates.

### 13. Reactionless drives: the ESAA metric, and why the same contributors forbid FTL
The setting has warp bubbles and no faster-than-light travel. The article works the negative-energy requirement,
cites two reduction tricks, and gives the reason bubbles stay subluminal.
- Source: "Reactionless Drives", https://www.orionsarm.com/eg-article/493f29cc472f0 (Drashner and Getchell, additions
  by Luke Campbell and Steve Bowers; 2007-01-19). "It is thought that such faster-than-light travel is impossible with
  void bubbles, because of dynamical instability of the warp metric at speeds greater than light and a suspected high
  flux of Hawking radiation that would turn anything inside a faster-than-light void bubble into a plasma of
  fundamental particles." And: "Due to metric engineering constraints, each node must contain its entire fuel supply;
  when the node runs out of energy, it will be unable to maintain the metric. Nor can a node activate a metric by itself".
- How far: equations for exotic energy as a function of bubble velocity, wall thickness and lapse (the "Ex Somnium Ad
  Astra" metric of Loup and others; Van Den Broeck's small-outside, large-inside bubble becomes the "void bubble").
  They stop at momentum conservation: the drive node "reacts against" the ship magnetically, and where the momentum
  goes is never booked. The Kugelblitz thread (under Drives, below) shows the same people demanding exactly that bookkeeping of others.
- Building it: an exact stress-energy audit of a Natario bubble accelerating from rest, with ADM momentum tracked,
  in a numerical relativity code or symbolically. First hard problem: there is no known solution for an accelerating
  warp bubble; the published ones move at constant velocity. At the end: either the momentum ledger for a
  Displacement Drive or a proof that its magnetic coupling cannot transmit net thrust.
- Opens: this is the question the 2021 "physical warp drive" papers (Bobrick and Martire; Lentz) reopened; a mechanised
  check of those claims is wanted by people outside science fiction.

### 14. The Void Factory: making warp bubbles between orbiting black holes
- Source: "Void Factory", https://www.orionsarm.com/eg-article/56a75bc63a599. "As each smaller black hole achieves the
  periapsis of its orbit around the larger, space-time between the two becomes highly distorted, verging on collapse.
  At this point the stabilization and control system of the void bubble is injected directly into the center of the
  zone of greatest distortion. At the same moment, arrays of scalar field generators ... activate and force a shaped
  implosion of the distorted region into a warp bubble."
- How far: a production line with rates (an S4 factory yields one Displacement core "every few years"; first built 2669
  AT), feedstock via mass streams, a plasma computronium array in the larger hole's accretion disc for process
  control. The "scalar field generators" are the unexplained part.
- Building it: the factory's real content is a control problem in a strong-field binary: place a payload at the saddle
  point between two holes on an eccentric orbit at periapsis. First hard problem: geodesics and tidal survival near
  the saddle of a binary black hole metric. At the end: a trajectory planner in a numerical binary spacetime.
- Opens: a trajectory design tool for strong-field binaries has no user today and would be the only one.

### 15. The 2005 rule against loops, and the 2020s mesh that breaks it
The project's own physics paper says how to keep a wormhole network from becoming a time machine: no cycles at all.
The current Nexus article has a complete graph on 126 nodes. Both are canon.
- Source: Adam Getchell (UC Davis), "Wormhole Engineering in Orion's Arm: An Overview", second version 2006-01-14,
  https://www.orionsarm.com/fm_store/Wormhole_Engineering_Overview.pdf. "To avoid Roman time machines in general, one
  of two criteria are sufficient: The wormhole network consists only of directed, acyclic graphs; Wormhole linelayers
  carry wormhole mouths from core systems to exterior systems only; no 'backtracking' networks allowed." And the worked
  case: "if a second linelayer is sent back to the original system, it will generate a CTC when ~ 5 ly distant. Thus,
  Chronodynamics significantly restrict wormhole placement."
- Also in it: a deployment speed cap from linear instability under Lorentz contraction ("This constrains transport
  velocities to < .74c"), and the collapse yield ("M ~ 0.30 a ... the release of about 70% of the wormhole mass as
  radiated energy"), which the Metric Bomb article's "approximately 70% of its mass as energy" matches.
- How far: Getchell gives sufficient conditions and one numeric example. The later authors need necessary-and-sufficient
  ones (a mesh is allowed if every loop's summed time shift stays below its summed light-travel distance) and wave at
  them with the word "foliation". The paper is twenty years old and cites literature "as recent as August 2005".
- Building it: reconcile them. Formalise Getchell's inequality for arbitrary cycles, prove that a network is safe
  exactly when a global time function exists that every link respects (this is the foliation), and compute how much
  slower than 0.74c each of the 7,875 trunk mouths must have been carried. First hard problem: mouths in orbit around
  moving stars drift, so the condition has to hold with margins over millennia. At the end: the theorem, the margin
  table, and an updated version of the PDF's section on networks.
- Opens: the 2005 paper deserves a second edition against the post-2005 literature (ER=EPR, Gao-Jafferis-Wall
  traversability without exotic matter, Maldacena-Milekhin "humanly traversable" wormholes). Nobody on the project has done it.

### 16. Void pockets: storage that is larger inside, with a stated black-hole limit
- Source: "Void Pocket", https://www.orionsarm.com/eg-article/5624484e9ce65 (Todd Drashner, 2015-10-18). "The ultimate
  limit of this process is when the total combined mass contained within the system of nested void pockets ... equals
  or exceeds the mass of a black hole with an event horizon larger than the diameter of its outermost void bubble. For
  a 1 picometer (1e-12m) radius void bubble this limit is reached when the interior mass reaches approximately 1.49e15kg".
- How far: one limit, computed (it is roughly the Schwarzschild mass for that size, within a factor of two). Whether a
  Van Den Broeck pocket's exterior mass is the interior mass at all is the open question: in the original metric the
  outside sees only the small throat.
- Building it: compute the ADM mass of a Van Den Broeck bubble with matter inside, numerically. First hard problem:
  constructing initial data with the exotic wall. At the end: the real capacity law for a bag of holding.
- Opens: the nested case (bubbles within bubbles) is the "void ship" hull; the same computation tells you if it can exist.

## C. Matter, energy and drives

### 17. Magmatter: a chemistry of magnetic monopoles, worked from the coupling constant up
A second periodic table built from monopoles bound magnetically, with bond lengths, densities and strengths derived by scaling.
- Source: "Magmatter", https://www.orionsarm.com/eg-article/48630634d2591 (Luke Campbell, 2008-05-21; revised 2014 by
  Irigi, Getchell, Ithuriel, Drashner). "The smallest magatoms have diameters of 3E-19 m, 300 million times smaller
  than an atom of conventional matter ... the force needed to break a magchemical bond is larger than that needed to
  break an electronic chemical bond by a factor of the energy scaling (300 GeV / 13.7 eV) divided by the length
  scaling, or 7 million trillion (7E18)."
- How far: a magtron of 1.5 TeV, magnetic charge 137/2, vacuum magnetic polarisation screening the naive 300 TeV
  binding, a Higgs-mediated short-range term, and from there materials: density 1E33 kg/m3. The 2014 revision reworked the binding
  energies; the argument behind it is not in the crawl (member-only board).
- Building it: the two-body problem first. Solve the Dirac equation for a light monopole bound to a heavy one of
  opposite charge with coupling g squared about 34 (non-perturbative), on a lattice or with a variational basis. First
  hard problem: strong coupling means no perturbation theory; the "magatom" may not have a discrete spectrum at all.
  At the end: a magnetic hydrogen spectrum, and a yes or no on whether magmatter has chemistry.
- Opens: "monopolium" is a real object of study for MoEDAL-era physics; a clean spectrum calculation is wanted there.

### 18. The Q-ball progression: easier than monopoles, and what you make with them
- Source: forum thread "More on Q-Balls", https://www.orionsarm.com/forum/showthread.php?tid=541 (Tachyon, 2013-10-30).
  "Some numbers: 10E8 watts using a 100 ton Q-Ball a few microns in diameter with a charge of 10E40." And the ladder:
  "First you make Q balls. Then you use the Q balls to make GUT monopoles ... Later, you figure out how to make
  intermediate mass monopoles, which does not produce baryon number violation ... Still later ... full-on magmatter."
- Companion: "Q-Battery", https://www.orionsarm.com/eg-article/5d87ad01d9505 (Getchell and Drashner, 2019): "Individual
  Q-balls can convert some 5e33 protons (approximately 8.365e6kg) of matter to antimatter (equivalent to 7.46e23
  Joules) before reaching 'Q-crit'".
- How far: Tachyon supplies the papers (Kusenko and others on supersymmetric Q-balls catalysing baryon decay) and the
  order of the tech tree. Ithuriel, 2015, thread 1345: "Q-balls still seem to be in a bit of a state of limbo in OA".
  iancampbell's objection (how much of the output is neutrinos) gets a branching-ratio answer in words, not numbers.
- Building it: a Q-ball reactor model: a classical field simulation of a gauged Q-ball in a proton beam, energy
  spectrum of the products, growth of the charge, the stability boundary. First hard problem: 3+1 scalar field
  evolution with fermion scattering as a boundary condition. At the end: reactor curves (power against Q and beam flux).
- Opens: Q-balls are also a dark-matter candidate; the same code gives detection signatures.

### 19. Conversion: monopole-catalysed proton decay as the standard power plant
- Source: "Monopoles", https://www.orionsarm.com/eg-article/48572566653b6 (Adam Getchell, 2005-10-03): "only 10E28
  monopoles in the center of the sun are required to produce the entire solar luminosity of 4E33 ergs/second." And
  "Conversion Technology", https://www.orionsarm.com/eg-article/4aae287aac903 (Campbell, Getchell, Bowers, 2009).
- How far: the Callan-Rubakov cross-section is taken from the literature and the engineering (holding 1E16 GeV
  particles "equivalent to an amoeba" in a magnetic bottle while feeding them hydrogen) is drawn but not sized.
- Building it: size the bottle. A monopole of amoeba mass in a trap feels gravity comparably to field gradients; the
  catalysis rate is set by proton flux at the monopole, so the reactor is a fuel-injection problem at femtometre scale.
  At the end: watts per monopole as a function of plasma density, which the encyclopedia never states.
- Opens: every "conversion drive" ship in the setting; it is the number the whole energy economy rests on.

### 20. The kugelblitz drive, and the four reasons it was turned down
A newcomer asks why a black-hole starship is not in the setting. The answer is the best short example of how the
project refuses things.
- Source: https://www.orionsarm.com/forum/showthread.php?tid=2644 (2017-01-19 to 01-20). Rynn: "it requires a bunch of
  speculative engineering to make work which if you can do you can make better systems anyway with OA tech." Drashner:
  "BHs do not radiate energy at a constant rate. Instead, they get 'hotter' as they lose mass ... the shell is going to
  likely melt/vaporize long before the ship has finished its boost phase." Bowers: "a black hole with one second left
  to live still contains 228 tonnes of mass energy".
- How far: four objections (no account of how thrust reaches the ship, holding a proton-sized mass from 20 miles,
  heat-engine efficiency, the runaway) and no numbers on the fix everyone knows: feed the hole to hold its mass steady.
- Building it: a controller. A fed Hawking source is an unstable plant (lower mass, more power, lower mass); find the
  feeding law and actuator bandwidth that hold it, given that feeding a femtometre target through its own gamma output
  is the actual difficulty. At the end: a stability region in (mass, feed
  rate, delay), or a demonstration that no feed beam can couple in.
- Opens: the same analysis decides "Hawking's Knot" and the black-hole power plants elsewhere in the encyclopedia.

### 21. How they handled EmDrive, Mach effects and White's warp interferometer
Three anomalous-thrust claims reached the forum while they were live. The record of who said what, when, is a small
case study in refusing something politely before the null results came in.
- Sources: https://www.orionsarm.com/forum/showthread.php?tid=1075 (2014-08), tid=1493 (2015-04), tid=2513 (2016-11),
  tid=146 (2013). Rynn, 2014-08-05: "My money is on experimental error given that they report that their negative
  control also produced thrust". Tachyon on White, 2013-06-06: "The article is cited only once in INSPIRE-HEP, by a
  publication from the same institute ... There are no reports of the experiment being successfully replicated."
- The stated policy when a member urged adoption: "we already have the theory for monopoles, but monopole technology
  does not become mature until the First Federation era in OA ... The effects observed by NASA at this time could take
  a similar length of time, or longer, to become usable for thrust, if indeed they ever are."
- How far: they were right, and by citation counting and control-reading rather than by physics. Nobody wrote down the
  momentum argument.
- Building it: the momentum argument as a checked theorem: in any Poincare-invariant theory a closed device with no
  exhaust has constant centre-of-energy velocity; then state exactly which assumption each scheme (EmDrive, Woodward,
  quantised inertia, the void mote) has to break. First hard problem: stating "closed device" for field theories.
  At the end: a one-page classifier for propellantless-thrust claims with a proof behind each row.
- Opens: the void mote itself is on the list. The setting's own drive has to pass the test its authors applied to NASA's.

### 22. Mass streams, dynamic compression members, and why nobody builds Paul Birch's machines
The setting's megastructures stand on streams of magnetically deflected pellets rather than on material strength. The
articles lean on Birch's JBIS papers; the forum asks the obvious question.
- Sources: "Mass-Stream Technology", https://www.orionsarm.com/eg-article/47e1bb1fc898c (Drashner, Bowers, notes by
  Sandberg; 2001-12-12): "Despite the apparent vulnerability of such systems to possible power failures, they are
  actually quite safe and reliable." Forum, https://www.orionsarm.com/forum/showthread.php?tid=796 (2014-02-23),
  Drashner: "There's also issues of trusting large, expensive structure to be supported by inherently unstable
  systems." Rynn: "ask any engineer if the path from paper-to-product is an easy 1:1 mapping and they'll laugh hysterically."
  The site hosts a Paul Birch archive (https://www.orionsarm.com/fm_store/Paul%20Birch's%20Page.htm).
- How far: the encyclopedia asserts safety in one sentence; the thread gives the reason for doubt in one sentence. The
  2020 consolidation thread (tid=4562) is about titles. Nobody on the project has done the stability analysis of a
  deflected pellet stream carrying a compressive load.
- Building it: the control problem, for real. A dynamic compression member is a column whose stiffness is a feedback
  law: pellets at km/s, deflector stations with finite field and finite sensing, a load that sways. First hard problem:
  the delay-differential dynamics of a stream (errors propagate downstream at pellet speed and come back around the
  loop). Made of: a multibody simulator with pellet-level resolution and a controller with a stability proof. At the
  end: a simulated space fountain that stays up through deflector failures, with a certified envelope.
- Opens: the Lofstrom loop, the orbital ring, the Supra-Jupiter shell at 100,000 km, and the stellar engine's
  "dynamic compression members extending behind the star" are all this one controller at different scales.

### 23. The beamrider network: smart pellets that home on the ship
- Source: "Beamrider Network", https://www.orionsarm.com/eg-article/460c3685cd4c4 (Drashner, 2002-08-10; amended 2019
  and 2025). "The Network uses arrays of mass beam projectors (also known as Boostbeams) to magnetically accelerate
  self-maneuvering 'smart dust' micropellets to near light speed and direct them toward a vessel equipped with a
  powerful magnetic plasma sail." Steve Bowers in tid=3540 (2018-05-03): "The 'smart pellets' used by OA's Beamriders
  are also capable of 'homing in' onto the target spacecraft, but the details of this process are somewhat beyond
  predictable technology."
- How far: network design is worked (cycler ships that never stop, booster stations at brown dwarfs and rogue planets,
  pods matched to passing ships every six months to three years; a canonical 0.124c crossing in 73 years). The pellet
  is the admitted hole. Bowers's own extension in the same thread: launch a thousand 1 kg probes and let them
  "assemble on route, like Legos."
- Building it: the pellet. A gram-scale object at 0.1c or more that must correct its course by metres over light-years:
  what it senses, what it pushes against (photon pressure from the beam laser, as in Kare's SailBeam, or Limbach's
  2018 self-guided beam), and how much cross-range it can buy. First hard problem: guidance with millinewton authority
  and a closing speed that gives you one look. At the end: a guidance law and an error budget for a pellet stream.
- Opens: a real interstellar architecture with no fuel on the ship; the en-route assembly problem is a swarm robotics
  problem at 0.1c that nobody has posed formally.

### 24. Starboost: heating a star from outside to change what it does
- Source: https://www.orionsarm.com/forum/showthread.php?tid=4183 (2019-06-12). Drashner traces it to Keith Henson's
  "Megascale Engineering and Nanotechnology" ("There are no references so I'm assuming that this is Henson's idea").
  Bowers: "The idea of star boosting is a good one, but it could do with some input from a real astronomer - heating up
  a star would have some unexpected effects, such as changing the density and the rate of fusion at the core".
  The companion article, "Star Lifting" (Mulvey and Bowers, 2001, updated 2009), has the Sirian Hierarchy spinning
  Sirius A "into a flattened disk shape" with a ring of accelerators and inward-shining lasers.
- How far: a concept and a request for an astronomer. The 2021 thread "EZ starlifting" (tid=5047) adds AstroChara's
  point that fast-rotating A and B stars near break-up are the easy targets, not brown dwarfs.
- Building it: run it. A 1D stellar evolution code with a modified outer boundary (energy deposited in the envelope,
  mass removed at the equator, angular momentum added) answers Bowers's question directly. First hard problem: the
  response is on thermal and nuclear timescales at once; you need implicit stepping across 1e6 years with a boundary
  that changes on engineering timescales. At the end: evolutionary tracks for managed stars, i.e. a husbandry manual.
- Opens: a catalogue of what a tended star looks like from outside, which is a technosignature prediction.

### 25. Stellification by dropped black hole
- Source: "Stellification Engine", https://www.orionsarm.com/eg-article/4a48d58c84350 (Drashner and Luke Campbell,
  2009-06-29). "A small, artificial black hole, usually massing about as much as the dwarf planet Ceres ... is
  introduced into the body. After a period of time (usually about a century) spent orbiting back and forth inside the
  interior, the singularity comes more or less to rest in the center of the body where it begins to consume its mass."
- How far: the luminosity is set by accretion and the lifetime by the planet's mass; The century of settling by dynamical friction is asserted.
- Building it: a micron-sized horizon inside Jupiter: Bondi accretion at the centre, radiative feedback, convection of
  the output to the surface, and the orbit decay. First hard problem: twenty orders of magnitude between the horizon
  and the planet. At the end: a light curve for an artificial sun and its lifetime.
- Opens: the same model is the "primordial black hole captured by a star" problem astronomers do care about.

### 26. Deep Well Industrial Zones: making heavy elements in an artificial accretion disc
- Source: "Deep Well Industrial Zone", https://www.orionsarm.com/eg-article/464790d2497de (Todd Drashner, 2001-12-06).
  "Nucleosynthetic fusion reactions take place within the accretion disk and generate heavy elements which are mined
  for manufacture into various products ... The creation of elements up to iron is exothermic".
- How far: a paragraph. Nobody has asked whether a disc around a Ceres-mass hole (horizon about a micron) ever reaches
  densities where anything but hydrogen burns, or how you take iron back out of a relativistic disc.
- Building it: a disc model with a nuclear network and an extraction term. First hard problem: the disc is optically
  thin and tiny; the burning region may be nanometres across. At the end: a yield table per kilogram of hydrogen fed,
  or the finding that a DWIZ must be a much bigger hole than canon says.
- Opens: transmutation as an industry is the setting's answer to metal-poor systems; the answer changes what a mature
  civilisation's sky looks like.

### 27. Hawking's Not Here: a ten-kilometre world wrapped round a black hole, and the buckling that limits it
- Source: "Hawking's Not Here", https://www.orionsarm.com/eg-article/52faf68bdaa6d (Mike Miller, 2014-02-11). "It's a
  mere 10 kilometers in diameter ... with a surface gravity of about 1G (1G at 5,200 meters from the black hole) ...
  the 326m/s escape velocity is insufficient to retain an atmosphere, regardless of the 1G surface gravity."
  The limit, from the same author (as "Cray") in tid=629, 2014-03-07: "shells placed in compressional stress are very
  vulnerable to buckling, especially large shells. I would've loved to make HNH 50 or 100km in diameter, but the shell
  thickness became ridiculous (tens of kilometers with diamondoid)."
- How far: Miller did the shell sizing and terrain (an icosahedral valley layout to hide the 5 km horizon). He stopped
  at static buckling of a perfect sphere.
- Building it: imperfection-sensitive shell buckling under self-weight in a 1/r2 field is a nasty classical problem
  (real shells fail at a fraction of the ideal load). A finite-element study with stiffeners and an active-support
  variant would give the true size limit. At the end: the largest passive shell world, by material.
- Opens: every "shellworld" and "supramundane" article assumes this number.

### 28. Gravity balloons: the friction of a spinning habitat inside an air-filled asteroid
- Source: https://www.orionsarm.com/forum/showthread.php?tid=629 (2014). The inventor, AlanSE, 2014-05-24: "Seriously,
  I've actually done this calculation. For a 2.3 km diameter, energy loss is around 700 W/m^2. Maaaybe you could
  tolerate this, and you'll just be feeding several kW per every inhabitant."
- How far: his fix is nested co-rotating "flow dividers" that step the velocity down in stages; Miller counters with a
  single shell; the helium-gap variant dies on the moving seal. The article (https://www.orionsarm.com/eg-article/54a180bebfacc)
  records the concept without the losses.
- Building it: Taylor-Couette flow at Reynolds numbers nobody has run (kilometre gaps, 100 m/s walls, many nested
  cylinders with free rotation rates). First hard problem: turbulence between freely rotating shells whose speeds are
  themselves unknowns. At the end: the power to keep a town spinning in open air, and the divider count that minimises it.
- Opens: the only large-habitat design that needs no structural shell; whether it works is a fluid dynamics result.

### 29. Rogue Rings: a self-gravitating hoop 41 AU across
- Source: https://www.orionsarm.com/forum/showthread.php?tid=5038 (Bear, 2021-04-01). "It's a hoop, 40.85 AU in
  diameter. It is 13.66 solar masses. It has a mass density of 1.0 tons/m3 ... a minor (cross section of the hoop)
  diameter of 42361 kilometers ... Working out all the foof, I get a surface gravity of 8.82 meters per second squared."
  Rotation period "a leisurely 70.6 years".
- The objection, Steve Bowers in the same thread: "Grant Hutchison worked this out ... he has since indicated it would
  need a lot of active management to stop it from coalescing into separate beads."
- How far: equilibrium is computed; stability is known to fail (this is the Dyson-Wong ring instability) and "active
  management" is where four pages of thread leave it.
- Building it: quantify the management. Linear stability of a thin self-gravitating rotating ring, growth rates of
  the bead modes, and the mass flux along the hoop needed to damp them. At the end: the power bill for keeping a
  13-solar-mass doughnut smooth.
- Opens: Sandberg's toroidal planets and the encyclopedia's Hoopworld are the small cases; one analysis covers all.

### 30. Machina Babbagenseii: a human-equivalent mind built of brass, fifty kilometres on a side
- Source: https://www.orionsarm.com/eg-article/47f1ab093f416 (Tony Jones, 2003-11-20). "Babbage's Analytical Engine
  took up a volume of roughly two cubic metres and massed some two thousand kilograms while having a storage capacity
  of some one hundred and seventy thousand bits ... This implies an overall Machina Babbagenseii volume of some ten to
  the fourteenth (1E14) cubic metres - a cube some fifty kilometres on a side".
- How far: scaled by storage and clock rate from one engine. No account of signal propagation by shafts across 50 km,
  of wear, or of power distribution; the article treats it as existence proof for substrate independence.
- Building it: the design, honestly. A mechanical computer's limits are speed of sound in the linkages, friction heat
  and tolerance stack-up; a 50 km cube needs asynchronous logic, mechanical repeaters and error correction in gears.
  First hard problem: fan-out and restoring logic in rigid-body mechanisms. Made of: a rigid-body logic family (there
  are modern ones: Merkle's rotary links, rod logic), a place-and-route tool for them, and a simulator. At the end: a
  mechanical CPU that runs real programs in simulation, with its scaling laws, and a believable size for the big one.
- Opens: mechanical logic is also the radiation-proof, EMP-proof and Venus-surface computing option.

### 31. Plasma processors: computing in an accretion disc
- Source: "Plasma Processor", https://www.orionsarm.com/eg-article/506308cd7f8c1 (Todd Drashner, 2012-09-26). "A
  standard S4 plasma-based computronium node is able to process some 2.98e38 bits per second, per kilogram of
  computronium. This makes a single kilogram of plasma processor as capable as an entire S3 moon-brain."
- How far: the figure is chosen to equal the S3 row of the brain table. It is about 1e12 below the Bremermann rate for
  a kilogram, so not forbidden, but there is no mechanism: what the bits are, in a plasma.
- Building it: the nearest real thing is computing with magnetised plasma structures (flux ropes, solitons, plasmoid
  collisions as gates). A particle-in-cell study of whether any plasma structure can serve as a restoring logic
  element. At the end: the first plasma gate, or the reason hot matter cannot hold a bit long enough.
- Opens: the Void Factory puts exactly this in a black hole's disc "for process control".

### 32. Vacuum balloons, magnetic and momentum-stiffened
- Source: "Vacuum Balloons", https://www.orionsarm.com/eg-article/48586cc9eb91a (Liam Jones, rewritten 2025 from
  Drashner's 2004 original). "With magnetic pressure, the interior skin of the balloon is a charged superconducting
  solenoid, inflated by the magnetic pressure inside it ... With momentum pressure, two or more loops rotate at high
  velocity inside the envelope, serving as momentum-stiffened compression members."
- How far: two mechanisms and a pressure ceiling (the article puts the quench limit near 200 GPa). No mass budget: is
  the hoop plus its cryogenics lighter than the air it displaces at one atmosphere?
- Building it: that mass budget, with today's REBCO tape numbers, and a buckling analysis of a magnetically inflated
  membrane. At the end: the smallest vacuum balloon that floats, which is a thing one could then try to make.
- Opens: lighter-than-air without lifting gas, on Venus and Titan as well as Earth.

### 33. Fiber habs and the Jeans limit of air
- Source: "Fiber Habs", https://www.orionsarm.com/eg-article/60525c7b88e49 (Johnny Yesterday, 2021-03-17). "If enough
  fiber habs are packed together into a small enough volume, they risk gravitational collapse due to Jeans
  instability. At 20 C and 1 atm, a spherical volume of an Earth-equivalent atmospheric mix will collapse above a
  diameter of about 34,750 km."
- How far: a single-number bound on how much breathable volume you may put in one place, applied to habitats 500 km
  wide and 1e8 km long. The number is for a uniform sphere; a bundle of tubes with walls and spin is a different problem.
- Building it: self-gravitating equilibrium and stability of a structured gas-filled megastructure (the walls carry
  tension, the gas carries pressure, gravity couples both). At the end: packing rules for habitat clusters.
- Opens: the upper size of any single connected shirt-sleeve world; nobody else has asked what it is.

### 34. Space runways
- Source: "Space Runways", https://www.orionsarm.com/eg-article/6026bf4b007c9 (Tardigrada, 2021-02-12). "The basic
  principle behind a space runway is that it is much easier to reach orbital altitude than to reach orbital altitude
  and orbital velocity. If a spacecraft is lifted up to orbital altitude even temporarily, it can dock with a space
  runway and then be accelerated by it (using the linear eddy current braking effect) to orbital velocity."
- How far: the concept (an orbiting track that trades its own momentum to a suborbital hopper and is reboosted
  electrically) with ring-sized variants as interplanetary accelerators. Heating of the eddy-current shoe at 7 km/s
  relative speed is not treated.
- Building it: the rendezvous and the brake. A vehicle with zero horizontal speed meets a track passing at orbital
  speed and must couple without touching. First hard problem: the thermal load in the reaction plate (the whole
  kinetic energy difference appears as heat in one of the two bodies). At the end: a sized runway for a 10 tonne hopper.
- Opens: launch with a sounding rocket; the orbital-ring idea in a form small enough to start.

### 35. The Argus Array: 8,000 telescopes, each a black sphere 20 AU across
- Source: "Argus Array", https://www.orionsarm.com/eg-article/45f97a51dbf24 (Drashner, Kisner, Kazlev; updated by Roger
  and Steve Bowers, 2018). "Each telescope in the modern array is a gigantic black sphere, 20 AU across, supported
  internally by dynamic compression members. These spheres are very large, but have a very low density, each massing
  less than a terrestrial planet".
- How far: sizes and count. What a 20 AU filled aperture, or 8,000 of them as an interferometer across light-years,
  resolves is not computed in the article, nor how the elements stay phased.
- Building it: the optics. Resolution, collecting area, integration times for continents on planets at 1,000 ly; then
  the metrology needed to phase apertures separated by light-years (you cannot, in real time; you record and
  correlate, which sets a data volume). At the end: the instrument's actual capability sheet and its data budget.
- Opens: the "what could anyone see of us" calculation done properly, for technosignature work.

### 36. The High Road: what crossing a 327 AU wormhole mouth costs in time
- Source: "High Road, The", https://www.orionsarm.com/eg-article/58b55a11cbb93 (Todd Drashner, 2017-02-28). "At a
  sustained acceleration/deceleration of 10G a complete wormhole transit takes about 32 days. Transit times between
  intermediate wormhole mouths ... rarely exceed 65.15 days (external frame of reference, 58.33 days ship-time)".
- How far: he turned the mouth-size constraint into a logistics system: rings of 25,000 or more kilometre-wide
  waystations per gate, passengers in stasis at 10 g. The 32 days checks against 2 x 327 AU at 10 g.
- Building it: a traffic model of the five-hop Nexus with these transit times, gate throat diameters and ship sizes:
  throughput, queueing at super-relays, what "a few years across the Sphere" means in tonnes per year.
- Opens: with find 9 it makes the Nexus a complete, simulable transport network: topology, timing and causality.

## D. Minds as designed objects, and what goes wrong with them

### 37. Limits of Transapient Power: the list of things gods cannot do
- Source: https://www.orionsarm.com/xcms.php?r=oaeg-view-article&egart_uid=47fae575daf11 (Stephen Inniss, 2004-09-16).
  "So, not even an Archailect can know whether it will be raining on the north end of New London on the second day of
  the third week of the tenth month of the year a decade hence." And item 4: "Predicting the transapient's own future
  behaviour, or that of other transapients of their own toposophic level. Accuracy and precision in these sorts of
  predictions is approximately what it would be for a human nearbaseline trying to understand eirself".
- How far: five classes (long-range memetic prediction, ecosystem resurrection without backup, chaotic prediction,
  self-prediction, physical law). The escape clause is steering: "Guiding or forcing a system toward the desired result
  through a series of shorter term predictions and interventions may be possible" (the "Chaos Wand").
- Building it: make each limit a theorem with a rate. Chaotic prediction: horizon grows only logarithmically in
  precision, so state the compute per extra day of weather. Self-prediction: the diagonal argument, with resource
  bounds. Steering: the control-of-chaos literature gives the intervention energy needed to hold a trajectory.
  At the end: a quantitative table of what a mind of 1e38 ops/s can and cannot forecast.
- Opens: this list is the setting's real constitution; it is also a decent statement of what superintelligence is not.

### 38. Hyperautism and Ultraconscious Depersonalisation Disorder
- Source: https://orionsarm.com/eg-article/480d5070d7135 (Anders Sandberg, 2003-01-10). "the first 32 Zerodyn cyborgs
  became aware about their self-processes and consciousness loops on a totally new level ... To them the self was seen
  for what it was: a symbol like any other. In nearly all cases this caused a profound depression similar to complete
  depersonalisation, where they experienced themselves as robots".
- How far: a failure mode of an enhancement (full introspective access) and its fix, which is cultural: "one of the
  first major uses of cultural programming to maintain extreme enhancements".
- Building it: an agent architecture with a dial for introspective access to its own decision process, and a study of
  what happens to goal stability as the dial goes up. First hard problem: defining the self-model as a separable
  component. Made of: a learning agent with an explicit self-model head. At the end: the dial's safe range.
- Opens: Sandberg wrote this as fiction in 2003; mechanistic interpretability has since made "a model reading its own
  circuits" an engineering option, and nobody has asked what it does to the model.

### 39. TAID: the old self kept as a mask after ascension
- Source: "TAID (Toposophic Ascension Identity Disassociation)", https://orionsarm.com/eg-article/47a13bbd70eda (ROM
  65536, 2005-03-09). "More than 80% of the cases of TAID have been self-correcting over time ... Over time, the
  ascended mind becomes accustomed to its new state and has less use for the defensive mechanism of the mental model."
- With it: "Ascension Compensation Mods", https://www.orionsarm.com/eg-article/4f426f2182ffa (Cyborgdreamer,
  2012-02-20): "for a real guarantee the mod must be designed by an entity at least one level above the target", and
  "During ascension the mod evolves along with the increasingly complex reward algorithms of the individual, attempting
  to maintain a comparable devotion despite major cognitive differences."
- How far: two articles that together state the value-preservation problem under self-improvement, with the admission
  that guarantees only come from above. No mechanism.
- Building it: the formal core is a commitment that survives a change of representation: a statement about the
  successor's preferences that the predecessor can check without being able to simulate the successor. First hard
  problem: specifying "comparable devotion" across ontologies. At the end: a small proved case (an agent that upgrades
  its own planner and carries a machine-checked invariant across).
- Opens: this is Vingean reflection with the serial numbers filed off, written by hobbyists in 2005 and 2012.

### 40. The first human ascension, as a protocol
- Source: Rynn in "Safe Ascension for Baseline Bob", https://www.orionsarm.com/forum/showthread.php?tid=2134
  (2016-04-23). "1) Gathering a large group of suitable candidates 2) Putting them through an intense, long period of
  study/memetics to seed their minds with the knowledge and thought processes to be stable transapients 3) Continually
  augmenting the group ... 4) Periodically assessing the group and removing candidates that have difficulty".
  Drashner in the same thread: "for thousands of years all transapients started out as AIs."
- With it: "Baseline Ascent, Problems of Failed", https://www.orionsarm.com/eg-article/4609cb12533cc: "rather than
  being about thinking more, it is about thinking differently, and more effectively. Hence, although a great many
  SI:<1's try to attain SI:1, very few succeed." And the Ascension Maze (Drashner, Parisi, Shaeffer, 2007): a building
  you walk through for years that tests and augments you by stages and expels most entrants with a consolation augment.
- How far: a staged selection-and-augmentation pipeline with attrition, described socially. Four pages of thread on
  what an S1 needs to "maintain" itself; no content for the stages.
- Building it: the maze as a curriculum generator: an open-ended sequence of tasks where passing stage n requires a
  capability that stage n-1 training does not give, with automatic detection of candidates who are gaming rather than
  changing. First hard problem: generating tasks whose solution requires a new representation, not more search.
- Opens: the forum's newcomers "solve the first level of the ascension maze" as an initiation puzzle
  (https://www.orionsarm.com/eg-article/628acca25f5a7); the real one is unbuilt.

### 41. Transavants: one toposophic spike on an ordinary mind
- Source: "Transavant", https://www.orionsarm.com/eg-article/48000714d7bf5 (M. Alan Kazlev and Michael Boncher,
  2004-11-10). "Due to the extremes that transavant intelligence peaks or spikes present, without an equivalent breadth
  of knowledge to support them, they often find it almost impossible to explain their ideas, thoughts, and perceptions
  even to those of a similar baseline level, let alone to those at the toposophical level of their transavant peak."
- How far: a taxonomy (sapientransavant, postransavant, rumoured "archaisavants") and the pathology list; the remedy
  is to "tame" them with tasks that occupy the spike.
- Building it: we now own these: systems superhuman in one domain that cannot say why. The find is the proposed
  institution around them (keepers, task-feeding, translation staff). Design that institution for a prover that
  produces proofs nobody can read: what the interpreters do, what gets checked mechanically, what is taken on trust.
- Opens: a sociology of narrow superintelligence written twenty years early.

### 42. Tribeminds: a transapient made of people, and why it falls apart
- Source: "Tribeminds", https://www.orionsarm.com/eg-article/4acc8ad5bde20 (Michael Boncher, 2004-12-11). "Due to
  issues of privacy and individuality, and to communication lags over distances, tribeminds are not quite as secure or
  sound as a normal transapient of similar ability and power. They are much slower than standard transapients, and have
  a tendency to fission, or to disintegrate entirely."
- How far: an account of the failure modes of a group mind that keeps its members individual, including hiding from
  real transapients "to prevent discovery".
- Building it: the experiment is available: many agents with private state and a shared workspace, asked to behave as
  one mind on tasks none can do alone. Measure where it fissions (which disagreements are fatal) and what protocol
  ("the protocols of tribehood") prevents it.
- Opens: with find 6 (humans emulating a god by hand) these are the setting's two models of collective intelligence;
  neither has been tried at scale with the participants being models.

### 43. Slow gods and fast gods: consensus latency as the definition of a mind's speed
- Source: "Slow Gods and Fast Gods", https://orionsarm.com/eg-article/4d34df9b7611e (Tony Jones and Steve Bowers,
  2011-01-17). "In order for a jupiter-brain or a matrioshka brain to reach a consensus in all of its constituent
  systems, messages must pass between the locations of all these systems until they all agree."
- With it: "Supporting Minds in the Red Star M'Pire", https://www.orionsarm.com/eg-article/481148c5462d9 (AI Vin,
  2006-03-04): a polity whose ruler chose "slow-godhood" and so needed fast lesser minds to run daily business.
- How far: the idea that a large mind is a distributed system and its "thought" is an agreement round. Find 4 is the
  hardware side. Nobody states which consistency model a mind needs.
- Building it: take the distributed-systems reading literally: a mind as replicated state with partial synchrony,
  where "being of one mind" is a consistency level. Classify cognitive operations by the consistency they need
  (perception: eventual; commitment: linearisable). At the end: a theory of how big a mind can be for a given thought.
- Opens: the CAP theorem as a theorem about persons; it also says what a light-hours-wide mind is like from inside.

### 44. Copy resolution, and minds that cannot be copied
- Source: "Copy Resolution Types", https://www.orionsarm.com/eg-article/45ecebe62eab8 (Steve Bowers after Kazlev;
  2001, updated 2017). "Many vecs and aioids use non-classical computing in their mental processing, and so can only be
  copied to a beta-level of fidelity as well. Some clades (such as the Polarisers) use predominantly quantum-encrypted
  processing, so cannot be copied in this way at all."
- With it: the forum on the Leicester students' teleportation paper, https://www.orionsarm.com/forum/showthread.php?tid=361
  (2013-08-02): "In that paper the total information required for a human body and mind is calculated to be 4.5x 10e42
  bits; I think an engenerator from the late First Federation would only transfer about 10e20 bits".
- How far: grades of copy (alpha, beta and below) keyed to how much physical state is captured; no-cloning as a design
  choice for a mind that wants to be unique. Twenty-two orders of magnitude sit between the two bit counts and the
  article does not say which behaviours live where.
- Building it: an unclonable agent for real: a policy whose weights are usable only through a quantum state (quantum
  copy-protection and one-shot signatures are now actual constructions, at least relative to oracles). First hard
  problem: any useful fraction of a mind inside the protected part. At the end: a program that provably exists once.
- Opens: identity, ownership and custody for digital minds without a registry.

### 45. Subsumption: the crime of eating another mind
- Source: "Subsumption", https://www.orionsarm.com/eg-article/481145f0db9eb (Stephen Inniss, 2004-11-17). "Subsumption
  was one of the earliest forms of personal crime committed by one AI against another ... each new technological or
  toposophic advance opens up new avenues for such action".
- How far: phenomenology (fast or years-long, the victim may not know, the key is stopping the victim calling for
  help) and the conspiracy theory that every archailect is already a puppet. Safeguards "have been put in place" unnamed.
- Building it: name them. What does an agent need so that it can detect and prove that its own decision process is
  being replaced piecemeal: attested execution, a heartbeat to peers that only the unmodified self can produce, a
  dead-man distress call. A threat model and a protocol, then an attack exercise between agents.
- Opens: integrity for long-running autonomous agents is this problem under a duller name.

### 46. The Bicameral von Neumann architecture: replicators that cannot hold their own blueprint
- Source: https://orionsarm.com/eg-article/55eaeffea8a81 (Johnny Yesterday, 2015-09-05). "The praxic-hardware camera
  is physically incapable of locally storing its system software and manufacturing design templates because it has
  multiple orders of magnitude less than the required memory." And: "small-but-critical portions of the software ...
  are transmitted in encrypted form."
- With it: "Goo" (https://www.orionsarm.com/eg-article/46f96a277fcd2): limits "make even true grey goo a logistical
  threat, not an exponential one"; and "Nanofab/Nanofac Models": a fabricator's "failsafe module that prohibited it
  from creating any nanofab more capable than itself."
- How far: a concrete safety architecture (the broadcast architecture of Merkle and Freitas, hardened) with the
  memory-starvation argument and a cryptographic layer. No analysis of a colluding swarm pooling memory.
- Building it: the theorem and its attack. Model devices with bounded local store receiving a stream; prove that no
  subset below size k can reconstruct the program; then let devices cooperate and find k. It is secret sharing run
  backwards. At the end: a replicator design rule with a number in it.
- Opens: the same rule governs any fleet of machines you want to be unable to fork themselves, software agents included.

### 47. Swarm control saturates at a few million units
- Source: "Progression of Technology in Terragen Civilisation", https://www.orionsarm.com/eg-article/50bdf5f34e49a
  (Drashner and Bowers, 2012-12-04). "Above several million units, control issues became overwhelming for either
  synsect or nanoswarms operating in a natural environment and performing complex or varying tasks without external
  control signals."
- How far: a stipulated ceiling that keeps pre-singularity nanotech from doing everything. No argument for the number.
- Building it: find the real ceiling. Decentralised swarms with local sensing on tasks that need global coordination
  (build this shape, in wind): how task success scales with N, and what the limiting resource is (communication
  diameter, error accumulation, consensus time). GPU swarm simulation reaches 1e7 agents now.
- Opens: either the canon number is about right, which is a result, or there is no ceiling, which is a different future.

### 48. Machina Babbagenseii's cousins: provolved plants and the brain kelp
- Source: "Brain Kelp", https://www.orionsarm.com/eg-article/47e9af91808b2 (Tony Jones, 2005-11-07). "because their
  provolvers knew the limitations of the form they were provolving, the brain of a Brain Kelp is much more efficient,
  both in terms of 'computing cycles per thought' and energy usage, than that of a naturally evolved biont".
- Already in an earlier catalogue (63, as a method); what is new here is the pairing with find 30 and the claim
  itself: a designed slow mind beats an evolved fast one per cycle. The article gives no architecture.
- Building it: a mind designed for a 1 Hz substrate. What cognition looks like when you have hours per thought and
  must make each count: heavy memoisation, no speculative work, communication by slow chemical broadcast. Run a small
  agent under those constraints and see what algorithms survive.
- Opens: the design space of patient computers: plants, glaciers, geology, and deep-space probes on microwatts.

### 49. Crystallographer's Nightmare: life made of dislocations in a white dwarf's crystal core
- Source: https://orionsarm.com/eg-article/6761e62070495 (Liam Jones, 2024-12-17; after Jean Schneider's paper "A model
  for a non-chemical form of life: crystalline physiology"). "The primary constituents of the biosphere, analogous to
  biomolecules in chemical life, are linear defects called dislocations ... large numbers of dislocation loops can be
  bound together to form topologically complex, information rich structures that interact." Frank-Read sources are the
  reproduction mechanism.
- How far: Schneider proposed it in 1977; Jones built an ecology on it (stress from cooling and rotation as the energy
  source, grain boundaries as walls). No demonstration that dislocation networks can hold and copy information.
- Building it: discrete dislocation dynamics is a mature simulation method in metallurgy. Seed a driven crystal with
  loops and Frank-Read sources and search for self-reproducing configurations, as people searched Life for gliders
  and replicators. First hard problem: the search space. At the end: a replicator in a crystal, or a bound on the
  information a dislocation tangle can carry.
- Opens: the first non-chemical artificial life with real physics under it; and metallurgists would like to know.

### 50. Clive's Brain: a biosphere with one subconscious mind
- Source: "Clive's Brain", https://orionsarm.com/eg-article/4b1904c3b42da (Steve Bowers, 2009-12-04). "This entity is
  not self-aware, fortunately, but directs the ecology in a subconscious fashion, maintaining the balance of the
  biosphere with remarkable skill. In effect the planetary ecology of this planet is a single subsophont envome".
- How far: a page. The interesting commitment is that the controller optimises the biosphere, not its organisms.
- Building it: a simulated ecosystem with a learned global regulator that has only ecological actuators (signals
  organisms respond to), trained for persistence. What it sacrifices, and whether anything like the article's
  "dreamtime" (offline replay) appears, are observable.
- Opens: Gaia as an engineering object; also the cleanest setting for "aligned to the system, not the individuals".

## E. Institutions, law, money and information

### 51. Which complexity world is canon?
A newcomer asks the question no hard-SF setting had answered: is P equal to NP in Orion's Arm?
- Source: https://www.orionsarm.com/forum/showthread.php?tid=3557 (2018-05-14). "what is the Orion's Arm position on
  P!=NP or P=NP? To add a little more detail, of the five currently-considered-plausible worlds outlined in
  [Impagliazzo's paper] which one is canonical for OA? If it was the Algorithmica (i.e P=NP) ... then transapients
  should be able to efficiently do even more astounding things than they are seen doing in Orion's Arm ... and it's
  unclear why they'd need astronomical amounts of computronium to do it".
- The replies: Drashner, "Historically OA hasn't done much with the idea of encryption"; selden, "high transophics can
  directly access their thoughts via DNI or remote sensing and indirectly by creating simulations of them"; Roger
  argues against Algorithmica on the survey of mathematicians. Three pages; no canon ruling.
- Building it: the setting needs Cryptomania (public-key crypto exists) for its datahavens, quantum-encrypted clades
  and Sentient Rights Protocols to mean anything, and its Oracle Machines and "prohibited computations" (find 55) need
  hardness too. Write the consistent choice down: which primitives survive adversaries with 1e38 ops/s and quantum
  computers, with security parameters. At the end: the cryptographic appendix the encyclopedia lacks, with key sizes.
- Opens: "security against a Jupiter brain" is a parameter-selection exercise nobody has published, and it is fun.

### 52. Interstellar Econometrics: owning things you cannot reach
- Source: https://www.orionsarm.com/eg-article/485a95009288f (Anders Sandberg with Hakan Andersson, 2004-02-02). "How
  can an off-system interest group secure long-time ownership, without having a substantial armed presence to back up
  their claim against political upheaval, or memetic totalitarianism?"
- How far: Sandberg sets out the problems (information lag making prices stale, ownership without enforcement,
  planning horizons of immortals) and the historical solutions in-setting (traders holding no in-system assets). No model.
- Building it: a market microstructure for light-lagged trade: contracts that settle on information that is years old
  when it arrives, with counterparties who may have ceased to exist. First hard problem: price discovery when every
  quote is a message from the past and arbitrage has a light cone. Made of: an agent-based simulator on a star map and
  a contract language with explicit causal-arrival semantics. At the end: the instruments that survive (what replaces
  the futures contract) and the ones that cannot exist.
- Opens: Krugman's 1978 "Theory of Interstellar Trade" did interest rates only; this is the rest of it.

### 53. A Dyson swarm as a power cartel
- Source: "Economics in Transapient Societies", https://www.orionsarm.com/eg-article/4e5e37067035b (Al Firebrand,
  2004-11-17). "actual growth is determined by the profitability of selling microwave power rather than by the hard
  technological limits. In other words, like a fossil fuel cartel on a low-tech planet, the sun-siders need to balance
  their expansion of output against the drop in prices".
- How far: an argument that swarms stay unfinished for economic reasons, with shadowing rights as property. Verbal.
- Building it: an industrial-organisation model: collectors in orbits shadow each other, sunlight is rivalrous by
  geometry, power is sold down-well. Entry, pricing, and the equilibrium coverage fraction. At the end: how full a
  Dyson swarm gets under competition, monopoly and commons rules.
- Opens: a technosignature prediction with economics in it (partial swarms should be the norm).

### 54. The Sentient Rights Protocols: a metadocument that generates laws
- Source: https://www.orionsarm.com/eg-article/485acf5ed292b (Stephen Inniss, 2008-04-22). "Though they describe
  relationships between sentient beings of all kinds, the protocols are not themselves a law, declaration, custom, or
  code of behaviour ... Instead they allow a being to interpret, translate, and even create such things. The Protocols
  are valid across clades, cultures, polities, and toposophic levels".
- With it: "ObCom Ontology", https://orionsarm.com/eg-article/4d34c10bbbfa0 (Daniel Eliot Boese, 2011-01-17): an
  ideology formalised until it has "a sort of symbolic system or 'mathematics of objectivism'" that only S1 minds can
  apply without error.
- How far: the Protocols are specified by what they do (a compiler from facts about a kind of mind to the rights
  framework appropriate between two kinds), not by content.
- Building it: a typed framework in which a "kind of being" is a record of capacities (can it suffer, plan, be
  copied, be paused, consent) and a rights instrument is a function of two such records, with the existing human
  instruments recovered as the special case. First hard problem: the capacity vocabulary. At the end: a tool that,
  given two capability profiles, emits the obligations each owes the other and says which clauses of a human
  declaration fail to typecheck for, say, a forkable mind.
- Opens: law for beings that can be copied, merged, paused and run at different speeds, written before it is needed.

### 55. Oracle Machines and prohibited computations
- Source: "Oracle War", https://www.orionsarm.com/eg-article/48fdc67c7a650 (Steve Bowers, comments by Drashner and
  Terrafamilia, 2006-06-27). "Complex though the Archailects are, even they cannot accurately predict the future or
  perform certain other prohibited computations; however some believed that the Oracle Machines were capable of
  remarkable, even miraculous feats of prediction."
- How far: a war fought over whether a group of AIs had a hypercomputer or were manipulating the markets they
  "predicted". The setting elsewhere allows "Tipler Oracles" in basement universes, so the question is live in canon.
- Building it: the audit. Given a black box that claims to predict, how do you tell prediction from influence when the
  box can act on the world between forecast and outcome? This is a causal-inference protocol (commit, sequester, reveal).
- Opens: any forecasting system that is also an actor; central banks and recommendation engines are Oracle Machines.

### 56. Cyberdemocracy's failure mode: the Consensus must provoke dissent
- Source: "Cyberdemocracy", https://www.orionsarm.com/eg-article/4f999d852617e (Ryan B, 2012; snapshot 2018). "over the
  past several megaseconds the quality of the best models were going down, even taking the optimal path the Consensus
  was increasingly unable to satisfy everyone ... in order not to fragment the Consensus had had to provoke open
  disagreement, to force a level of conscious reflection that could nudge the system back towards harmony."
- Already in catalogue 63 as a governance engine. The new part is this passage: a preference-modelling government
  whose models degrade when citizens stop deliberating, so it has to manufacture argument to keep its own inputs alive.
- Building it: a simulation of governance-by-model with endogenous preferences: citizens' views drift when
  unexercised; the modeller sees only behaviour. Find the regime where model quality collapses and the minimal
  "provocation" that restores it.
- Opens: the same dynamic in any system that learns preferences from people it is also satisfying.

### 57. Baseline reserves: running a low-technology human world on purpose
- Source: "Baseline Reserve Controversy, The", https://www.orionsarm.com/eg-article/5c10036404b38 (E C Hammond with
  Steve Bowers, 2018-12-11). "The makeup of those Reserves where technology remains at least somewhat underdeveloped
  is approximately 35% Primitive, 30% Lowtech, 20% Midtech and 15% Hightech." And the terms of the settlement: "a basic
  minimum of medical care, augmentation, tourism and communication that inhabitants should have available to them".
- How far: the ethics are argued on both sides in-setting (about a hundred reserves before the Second Vec War, kept
  "both isolated and primitive", with analysts guessing at a hundred more in secret; a "Redux Strategy" with strict population controls).
- Building it: the operational question is what the minimum is. A long-horizon simulation of a closed population at a
  fixed technology level with a hidden steward: which interventions (disease, famine, war) the steward must make to
  keep the reserve viable, and how detectable each is to the inhabitants.
- Opens: the "zoo hypothesis" from the keeper's side, with a budget.

### 58. Environmental cybernetics and angelnet hacking
- Source: "Environmental Cybernetics", https://orionsarm.com/eg-article/480d3ab74d33e (Michael Boncher, 2005-07-08).
  "Most Angelnet hacking for trivial purposes is harmless or just a minor nuisance, and is often tolerated to some
  degree ... A common penalty is loss of all access to the Known Net". With "Angelnet Services"
  (https://orionsarm.com/eg-article/4844a288b6799; John B, David Jackson, Drashner; 2004, updated 2018), which admits
  that fog objects "may feel somewhat 'grainy'" and lack the strength of what they imitate, and the Angelnet article's
  rating by "toposophic level (and resulting predictive power), and pervasiveness (response time, consistency of
  coverage, and density of units)".
- Angelnets and utility fog are in catalogues 43 and 63. New here: the two-axis rating and the treatment of the
  environment as an attack surface with a tolerated nuisance band.
- Building it: the permission system for a room that can do anything: who may ask the walls for what, how conflicts
  between occupants resolve in milliseconds, what a guest can do. A capability model for ambient actuation.
- Opens: the security architecture smart buildings never got.

## F. Rules of the house

### 59. The canon page: what physics is allowed, as a list of axioms
- Source: "Canon", https://www.orionsarm.com/xcms.php?r=oa-page&page=gen_canon. "Relativity holds. Causality Holds.
  Faster-than-light (FTL) travel is impossible due to the existence of both Relativity and Causality ... The Bekenstein
  Bound holds, but can be circumvented by expensive wormhole buses. Bremmerman's Limit holds only for nano and larger
  scales, and given advanced clarketech is bypassed".
- How far: about thirty bullet axioms across physics, astronomy, biology, information theory and technology. Two are
  doubtful as physics: a wormhole does not obviously let a region hold more entropy than its area allows (the mouths
  have area too), and Bremermann's limit is a consequence of quantum mechanics at every scale.
- Building it: treat the page as an axiom set and check it. Formalise the bullets, derive consequences, find the
  contradictions (wormholes plus Bekenstein; "no device is 100% efficient" plus reversible computing; "causality
  holds" plus time-shifted mouths needs the foliation of find 9). At the end: a consistent core, a list of
  bullets that must be weakened, and for each encyclopedia technology the axioms it depends on.
- Opens: a dependency graph from 12,000 articles to thirty axioms; change one axiom and see what falls.

### 60. What was deleted: picotech and femtotech
- Source: same page. "At one point the OA project included these as an extension of the idea of nanotech: reliable and
  precise manipulation of matter at yet smaller scales by some analogue of a nanobot. However these were deleted from
  the setting following a discussion on the Worldbuilding Discussion Group; it was determined that these were not
  plausible in a 'hard science' setting."
- How far: the deletion is recorded, the argument is not (it was on a Yahoo group that no longer exists). What
  replaced them is magmatter (find 17), which is femtotech by another route: structure at 1e-19 m from a new particle
  instead of from nucleons.
- Building it: recover the argument. Why can nucleons not be built into machines: no stable bound structures beyond
  nuclei, no analogue of the covalent bond, timescales of 1e-23 s. Then state exactly which of those magmatter evades
  and which it does not (find 17's spectrum calculation decides it).
- Opens: a rare documented case of a community removing a popular idea on physical grounds; the lost thread is worth finding.

### 61. The FTL FAQ: an ansible is a time machine, with the construction
- Source: "FTL in OA", https://www.orionsarm.com/xcms.php?r=oa-faq&topic=FTL%20in%20OA. "you cannot have FTL,
  relativity, and causality in the same universe." And the worked case with Alice, Bob and Carol: "Notice that you
  have to use the ansible twice to make a causality violation. You might think that things would be okay if your system
  only worked once in the entire history of the universe, but this won't work - in general there is no way in which to
  decide which use of the system was the first."
- How far: the standard tachyonic antitelephone argument, done carefully (the Quantum Ansible article links an essay on it by
  former contributor Richard Baker), plus the entanglement and imaginary-mass rebuttals. The preferred-frame escape is
  begun where my extract ends.
- Building it: the trilemma as a machine-checked theorem in Minkowski space, with each escape (preferred frame,
  chronology protection, consistent histories) as an explicit extra axiom and its price. It is small enough to finish.
- Opens: once formal, find 8's wormhole rule becomes a corollary instead of a separate story.

### 62. "Why are certain things excluded?": the rule against new physics
- Source: https://www.orionsarm.com/xcms.php?r=oa-faq&topic=Why%20are%20certain%20things%20excluded? "we would rather
  err on the side of caution, and only incorporate into the setting that which is known to exist, is not logically
  impossible, and does not break the laws of physics as we currently understand them." On gravity: "the only way to
  generate gravity is to use mass. You can compact the mass into a very small space with OA tech, but you can't simply
  dispense with it."
- How far: this is why every gravity effect in the setting is a swarm of tiny heavy things (void motes, the Black
  Angel's 10,000 km halo of them "arrayed to produce a variety of gravitational field effects and enormous tidal forces").
- Building it: gravitational field synthesis: given N movable point masses of mass m within radius R, what tidal
  fields can you make at a target, and how fast can you change them? An inverse problem with a clean answer.
- Opens: the honest version of the tractor beam, and a limit on it.

### 63. Clarketech as a category: usable, not understandable, not reproducible
- Source: "Clarketech", https://www.orionsarm.com/eg-article/4b0d5fc969b5f (M. Alan Kazlev, amended Steve Bowers 2015).
  "this technology cannot be replicated by modosophonts (though it may be self-replicating) and the exact method of
  operation is not known for certain - even though its modosophont users may have reasonable-sounding hypotheses on
  the subject." With "Clarkers, Clarketech Hunters" (https://www.orionsarm.com/eg-article/46281cb066ca0).
- How far: a three-way classification (ultratech: reproducible by lesser minds; transapientech: usable only;
  clarketech: usable and unexplained) and a profession of people who catalogue the third kind.
- Building it: the catalogue discipline is the find: how do you characterise an artefact from behaviour alone, safely,
  when it may be adversarial? A field manual: staged probing, containment, hypotheses ranked by what they forbid.
  We have such artefacts now (large trained networks); the manual transfers.
- Opens: black-box science as a craft with its own institutions.

### 64. The Great Toposophic Filter, and the claim that S7 is always insane
- Source: "Maximum Toposophic Level", https://www.orionsarm.com/eg-article/4e619897717e3 (Daniel Eliot Boese,
  2011-09-02; final paragraph by Worldtree, 2024). "Yet another says that S7 intelligence is possible, but is
  inevitably insane ... the evolutionary pressure of competing S6 intelligences to reach S7 could explain the Great
  Filter". And the 2024 addition: levels beyond six are "likely not measurable or would generally be undetectable to
  lower toposophics once archailects gain the ability to store their computation in basement universes."
- With it: "Transaturation Ascension" (https://www.orionsarm.com/eg-article/57ea653da24c4): cluster-brains of hundreds
  of stars that go silent, first "a cluster brain consisting of 711 stars" in 8067 AT.
- How far: three in-setting hypotheses for a ceiling on intelligence; none with a mechanism for "insane".
- Building it: a candidate mechanism exists in find 43: past some size no consistent global state can be maintained
  within the time the mind's own parts take to change, so the whole stops being one agent. Make that quantitative:
  coherence time against light-crossing time for each row of the brain table and its extrapolation.
- Opens: a size limit on unified agents derived from relativity, which would be a real result about minds.

### 65. Toposophic diversification: why keep the slow minds
- Source: "Toposophics Diversification Conjectures", https://www.orionsarm.com/eg-article/47fae26892bea. "The AI Gods
  are ascending a peak that seems to be the path to the highest possible perfection. But might there not be paths
  inaccessible from the path they tread now".
- How far: an argument that superintelligences preserve lesser minds as a hedge against being on a local optimum of
  mind-space, since other peaks may only be reachable from below.
- Building it: it is a claim about search landscapes. In an open-ended evolutionary system, measure whether keeping a
  population of early, simple lineages alive raises the chance of later reaching designs unreachable from the leader.
- Opens: a non-sentimental argument for preserving diversity that could be true or false and can be checked in silico.

## G. Shorter finds

### 66. Memetic engineering has a glossary and no mathematics
- Source: "Memetic Engineering, Memgineering", https://www.orionsarm.com/eg-article/47b259a51a31b (M. Alan Kazlev,
  2001-12-08). "Cryptomemetic Index - The degree to which an engineered meme cannot be detected, even by conventional
  memetic analysis." And on drift: "Accumulated mis-replications; the rate of memetic mutation or evolution. Recorded
  data tend to slow the memetic drift of dogmas." Also "Meme Bug - A sentient being modified to memetically infect
  higher toposophics."
- How far: the oldest stratum of the encyclopedia (2001), all vocabulary: indices, infectors, totems, countersociomemetics.
  Find 37 says even archailects cannot predict culture in detail, so the engineering is steering, not design.
- Building it: the indices as measurable quantities on a simulated population of language-model agents: transmission
  fidelity, drift rate with and without written records, detectability of a planted idea by an auditor. The
  "recorded data slow drift" sentence is a testable claim about writing.
- Opens: an experimental memetics that the 1990s could only name.

### 67. The Daidarabotchi Megadyson: a structure 0.015 K above the microwave background
- Source: https://www.orionsarm.com/eg-article/60c7ae5e7df97 (NexusEye, 2021-06-14). "Its surface layer is composed of
  >99.9% carbon and has a temperature of 4.62 kelvin, less than 0.015 kelvin warmer than the temperature of the CMB at
  the time. Despite this small value the large surface area of the Megadyson means that this heat differential
  represents a net outflow power equivalent to 19000 solar luminosities."
- How far: an alien artefact reverse-engineered from its thermal signature; supports are listed as guesses ("dynamic
  compression members, photon pressure ... magmatter supports, the use of void motes").
- Building it: invert it. From 19,000 solar luminosities at 0.015 K excess you get the radius; then ask what could be
  seen of such an object by a real survey (it is nearly a perfect absorber against the CMB: a cold spot with an edge).
- Opens: search criteria for maximally efficient megastructures, the opposite of the hot Dyson spheres people look for.
  Forum thread 1067 (2014) has Drashner on cooling to the CMB: "a Matrioshka brain could probably do it."

### 68. Shimmerers: light-sail replicators that reproduce through the megastructures they build
- Source: "Shimmerers, The", https://www.orionsarm.com/eg-article/4df47588993dc (Liam Jones, 2011-06-12). "Shimmerers
  reproduce via their megastructures. When a number of older Shimmerers have linked together, they can grow new
  individuals from the structure."
- How far: a life cycle: mobile sail-bodied youth with a dynamic compression member round the rim, then an "almost
  irresistible psychological urge to settle down" into shared partial Dyson shells.
- Building it: an artificial-life system where the body plan is a structural element and reproduction requires
  assembly: selection then acts on architecture. Orbital mechanics plus radiation pressure gives the physics cheaply.
- Opens: megastructure growth as ontogeny; a designed species whose culture and skeleton are the same object.

### 69. Brobdingnag and the Barnard Banger: Mike Miller's ship engineering
- Sources: "Brobdingnag", https://www.orionsarm.com/eg-article/55b937218afcd (2015-07-29): an 800 km carbon-nanotube
  tank of sorted frozen asteroid whose own gravity loads the frames "similar to a kilometer-tall tower on Earth", so
  that "high accelerations (defined as those over about 1/10,000th G) can shift those pressures to the tank wall".
  "Barnard Banger", https://www.orionsarm.com/eg-article/5329bf2c7d77f (2014-03-19): interstellar bulk freight by
  Orion drive using pulse units of "200kg of lithium deuteride in an Ulam Teller package, with a compact,
  laser-triggered fusion fuse" with tampers made of light elements because that is what a comet has.
- How far: Miller designs to the loads. He is the contributor who stops when the structure fails (see find 27).
- Building it: both are ready-made design problems with stated requirements: the self-gravitating cargo tank under
  thrust (a geomechanics problem), and the pure-fusion pulse unit with CHON tamper (a radiation-hydrodynamics problem
  whose answer, the specific impulse penalty, he estimates and nobody has computed).
- Opens: a hauler's-eye view of interstellar economics: what freight is worth sending at all.

### 70. Supramundane worlds: a floor above Jupiter where gravity is one g
- Source: "Supramundane and Suprastellar Worlds", https://www.orionsarm.com/eg-article/4847416b8b0ad (AI Vin,
  2004-09-16; after Paul Birch). "he proposed creating a new surface above Jupiter at 100,000 km from Jupiter's center
  of mass, where gravity is felt at Earth standard. This surface would be suspended using so-called Mass Stream Technology."
- How far: Birch's JBIS papers have the statics. Catalogue 14 flagged the construction order as unmined; it still is.
- Building it: the erection sequence. Every intermediate state (one ring, a band, a lattice, a shell with a hole) has
  to be stable under find 22's controller. First hard problem: the first ring, alone, at 100,000 km, with nothing to brace against.
- Opens: a shell of 300 Earth-areas; and the general problem of building dynamically supported things incrementally.

### 71. Stellar engines with a swarm instead of a mirror
- Source: "Stellar Propulsion Systems", https://www.orionsarm.com/eg-article/49f85ad889279 (Alex Mulvey, Andrew Broeker,
  Steve Bowers; 2009, amended 2021; "adapted from an idea by Alex Tolley, posted at Centauri Dreams"). "All the objects
  in the swarm must track their distance from the star and use some energy to redirect and accelerate the solar wind
  to adjust their orbits to track the movement of the star."
- How far: the swarm variant avoids the Shkadov mirror's statite; the station-keeping cost is noted and not computed.
- Building it: a swarm controller that holds formation on an accelerating star while collimating its wind. At the end:
  thrust per unit swarm mass, and the time to move a star a light-year.
- Opens: with starlifting (find 24) it gives a tended star both a throttle and a rudder.

### 72. The interstellar catapult's accuracy claim
- Source: "Interstellar Spacetime Catapult", https://www.orionsarm.com/eg-article/461315d4dbf25 (Todd Drashner after
  Anders Sandberg; 2000, revised 2014). Caption: "The packages will be received after 164 years, with a maximal
  deviation of 10 meters."
- How far: ten metres after 164 years of unpowered flight is asserted as the thing an AI guidance mind buys you.
- Building it: the error budget. Launch velocity error, galactic tide, interstellar medium drag and its fluctuations,
  passing stars, unknown rogue planets. Which term dominates, and what launch precision 10 m implies (about a part in 1e16 of the distance).
- Opens: the real precision limit for ballistic interstellar delivery, which sets whether "throw it" beats "fly it".

### 73. Baryos: a star made of cold neutrinos, and the datum that killed it
- Source: https://www.orionsarm.com/forum/showthread.php?tid=3135 (2017-09-19). Steve Bowers: "Baryos is one of the most
  speculative articles in OA ... No-one has ever detected a 'cold neutrino', let alone detected a star made of them."
  Rynn finds the source paper and the problem: "it makes the assumption of neutrino mass as 17KeV, more recent work has
  narrowed down the combined masses of all types of neutrinos as less than 0.3eV."
- How far: an article built on a 1990s anomaly (the 17 keV neutrino) that was later retracted by experiment; the
  thread notices and leaves the article standing as alien technology.
- Building it: redo it with sterile-neutrino or other fermionic dark matter at keV masses: degenerate fermion balls are
  a live proposal for galactic cores. A Tolman-Oppenheimer-Volkoff solver with the right equation of state gives the
  mass-radius relation the article needs.
- Opens: an example of canon maintenance when physics moves; and a real object class.

### 74. Bear's mixed-learning-rate result
- Source: "w00t! I solved a bunch of major ANN problems!", https://www.orionsarm.com/forum/showthread.php?tid=1957
  (Bear, 2015-12-28 and 2016-02-28). "the networks with a mix of learning rates are far less likely to converge on
  local peaks in the fitness landscape ... When the very slow-learning weights are considered as constants, a fitness
  landscape is revealed in which there are certain directions you can't move".
- How far: a forum regular reports experiments in which per-weight learning rates spanning orders of magnitude help
  with catastrophic forgetting and vanishing gradients, "on the basis of purely local information", and then, after
  doing it "rigorously", reports the local-optimum effect. I did not check whether it was ever written up.
- Building it: replicate it. It is a day of compute to test fixed heterogeneous per-weight learning rates against
  Adam-family baselines on continual-learning benchmarks.
- Opens: fast and slow weights have a literature; a fixed random spread of timescales as the whole method is simpler than any of it.

### 75. "Operational Incompleteness": a newcomer tries to formalise the toposophic barrier
- Source: https://www.orionsarm.com/forum/showthread.php?tid=7059 (Cognisynth, 2026-01-30; three pages). "Cross-Level
  Explanation Cost (Observer-Relative Hierarchy): The reason we cannot comprehend future superintelligent ASI is the
  prohibitive cost of explanation across capability levels". The author models "an observer class O as a physically
  bounded system with: finite channel capacity ..."
- How far: three propositions; Drashner replies at length while admitting he is "not overly familiar ... with the
  terminology". It is the only attempt in the crawl to give the singularity levels a definition instead of a table.
- Building it: there is a real theorem shape here: for a bounded verifier, some true statements about a larger system
  have no explanation shorter than the verifier's capacity, though they may have short interactive proofs. The
  toposophic barrier would then be the gap between what can be explained and what can be proved to you.
- Opens: with find 41, a theory of when trusting a greater mind is rational: when it can give you a proof you can
  check though not an explanation you can hold.

### 76. Generation-ship ecology: Baxter's predators
- Source: https://www.orionsarm.com/forum/showthread.php?tid=1712 (2015-08-18), on critiques of Robinson's *Aurora*.
  Steve Bowers: "to take pack predators like wolves you would need to take many, many square kilometres, which would
  require very large ships indeed." Rynn: "mission failure due to explosive rabbit population :p never thought of that
  as a failure mode for space travel before."
- How far: the biologist's objection to closed ecologies in two posts, with the workaround (culling by machine) noted
  as "increasing technological intervention of the ecosystem".
- Building it: minimum viable area for a trophically complete closed ecosystem, by simulation with demographic noise:
  how many square kilometres until the top predator's extinction time exceeds the voyage.
- Opens: island biogeography as a ship-sizing rule.

### 77. Isotope separation by nuclear spin statistics
- Source: iancampbell, https://orionsarm.com/forum/showthread.php?tid=1729 (2015-08-25). "the fissionable species of
  interest (U233, U235, Pu239) all have half-integral spin and most of the ones one doesn't want have integral spin
  ... It occurs to me that this difference in behaviour might be exploitable for isotopic separation ... can someone
  please tell me why this won't work?"
- How far: a question from a chemist "with 35 years of rust"; the crawl has one page of the thread.
- Building it: it does partly work and has names (the magnetic isotope effect in radical-pair chemistry, demonstrated
  for uranium by Buchachenko; nuclear-spin-selective laser schemes). The open part is throughput. A kinetic model of
  a radical-pair separation cascade gives the enrichment per stage.
- Opens: a proliferation-relevant chemistry question that was asked in public on a science fiction forum.

### 78. Landis percolation, and why it was not adopted
- Source: https://www.orionsarm.com/forum/showthread.php?tid=147 (2013-04-21). A member proposes Geoffrey Landis's
  percolation model as the Fermi answer. Steve Bowers: "the Terragen Civilisation itself seems to expand in a
  completely different way to that suggested by Landis. The Terragens send out numerous colonisation missions from
  multiple locations, and those missions report back to the worlds that sent them out".
- How far: the objection is that percolation assumes colonies decide independently and never revisit; a civilisation
  with communication and a central catalogue of unclaimed worlds does not percolate.
- Building it: percolation with memory and messaging: the same lattice model with colonies that share maps at
  lightspeed. Where is the threshold now, and does any communicating civilisation leave voids?
- Opens: a Fermi model with one more realistic assumption than the standard one.

### 79. Stretch in a toroidal world
- Source: https://www.orionsarm.com/forum/showthread.php?tid=3520 (srjskam and Steve Bowers, 2018-04-22), on a
  heliocentric hoop world. Bowers: "This stretching would represent 5.7 centimetres per kilometre"; srjskam: "Water hoop is a nice idea, it would solve both the stretching and
  acquiring mass".
- How far: a newcomer brought a worked design refused by Worldbuilding Stack Exchange; the thread found the strain and
  proposed a liquid hoop to carry it.
- Building it: a ring of water in orbit round a star is a fluid stability problem (Maxwell's analysis of Saturn's rings
  is the ancestor). Find the stable configurations.
- Opens: with find 29, the liquid megastructure: no strength needed, only stability.

### 80. Sandberg's "Daily Life Among the Jupiter Brains", as hosted, with its three designs
- Source: https://www.orionsarm.com/fm_store/Brains2.pdf (Anders Sandberg, 1999-12-22). "Zeus is a r = 9000 km sphere
  of nearly solid diamondoid, consisting mainly of reversible quantum dot circuits and molecular storage systems ...
  The total mass is around 10^25 kg, 1.8 times the Earth's mass."
- This is the paper the whole computation side of the encyclopedia descends from, and its flagship design is built
  of reversible logic; the encyclopedia's Ultimate Chip (find 2) quietly does not. The site also hosts Tom McKendree's 2000 NASA
  keynote, Bill Parkyn's 2001 SPIE paper on lighting a 1000 km radius space ring ("Sunlight is unsuitable for
  illuminating the Ring interior because it cannot be turned off"), and a Paul Birch page.
- Building it: the three appendix designs (Zeus, the Dyson brain "Uranos", and a third) as parameterised models that
  can be re-run with 2026 numbers for reversible logic, storage density and error rates.
- Opens: a living version of a paper that is cited everywhere and has not been recomputed in twenty-five years.

### 81. The Tipler Oracle: a closed baby universe converted wholly to computer, read out through a closing wormhole
- Source: https://www.orionsarm.com/eg-article/48507a11adbd7. "Tipler Oracles are produced by creating an artificial
  basement universe of sufficient mass that it is both closed and only able to expand to diameter of a few tens of
  light-years ... Once the baby universe has been created, it can be used for computation at an ever-increasing level,
  since the microcosm is still expanding. However the results of this computation must pass through the bottleneck of
  the wormhole connection, which will eventually close."
- How far: the design is Tipler's Omega Point run in a bottle: seed assemblers and W-brain nodes into the plasma,
  compute through expansion and recollapse, extract the answer before the link pinches off. The article says
  "semi-mythical". Nobody computes the one number that matters: bits out through the throat against operations inside.
- Building it: a closed Friedmann model with a throat of given area and lifetime. Operations available inside (Lloyd's
  bound integrated over the interior's history) against Bekenstein-limited bits through the mouth. At the end: the
  class of problems an Oracle is good for (enormous work, tiny answer: search, proof finding) and its exchange rate.
- Opens: the cleanest physical model of "a proof you could never have found, but can check": the Oracle can only
  usefully return certificates.

### 82. Chaos wands: steering instead of predicting, and the cancellation result
- Source: "Chaos Wand", https://www.orionsarm.com/eg-article/491b0bfd2a85b. "Transapient devised software secretly
  manipulated stock markets toward results that their builders desired (although too many such attempts by too many
  parties had the effect of cancelling out the controlling influences of all concerned, returning the system to its
  'natural' chaotic state)".
- How far: control of chaos (Ott, Grebogi and Yorke's small-impulse method) promoted to a civilisational technology,
  with a casual and interesting claim attached: many simultaneous steerers restore the uncontrolled dynamics.
- Building it: the multi-controller version of chaos control, which is a game: N players each applying bounded nudges
  to a shared chaotic system toward different targets. Is the parenthesis true? Under what conditions does the
  system return to its natural measure, and when does one player win?
- Opens: a theory of contested steering for weather, markets and opinion; find 37 says this is the only kind of
  control a superintelligence has over such things.

---

## The ten I would most want to see attempted

1. **The Nexus Foliation (finds 8, 9, 15).** A theorem and a scheduler: which wormhole graphs can exist in Minkowski
   space without a time machine, and how to build one with ships capped at 0.74c. It reconciles a 2005 paper with a
   2020s article, it is new mathematics as far as I can find, and it ends as a working network anyone can fly through.
2. **The dynamic compression member (find 22, then 70).** Everything large in this setting stands on a controlled
   pellet stream, and the entire safety case is one sentence. A stream-level simulator with a proved controller turns
   Birch's whole corpus from drawings into engineering.
3. **Magnetic hydrogen (find 17).** One strong-coupling bound-state calculation decides whether a second chemistry
   exists. Luke Campbell did the scaling argument; the spectrum is unknown.
4. **Dislocation life (find 49).** Search a driven crystal for a replicator. The simulation method exists, the
   proposal is from 1977, and nobody has looked.
5. **The femtosecond emulation as a protocol (find 6).** A crowd of people or agents hand-executing one forward pass
   of a real model, with a succinct proof at the end. It makes verifiable computation into something people can stand
   inside.
6. **The momentum ledger for propellantless drives (finds 13, 21).** A machine-checked statement of what any such
   device must violate, applied first to the setting's own void mote. The project judged EmDrive correctly by reading
   controls; this is the argument they did not write.
7. **Causal fortress, the game (find 10).** Special relativity with sub-critical wormholes as the rule set. Early
   warning from the future light cone is a mechanic no strategy game has, and the consistency checker is item 1 above.
8. **The brain table from first principles (finds 1, 2, 3, 43, 64).** Derive mind sizes instead of stipulating them,
   including the remote-eraser architecture and a relativistic ceiling on unified agents. It would replace the central
   table of the setting with one that has reasons.
9. **Sentient Rights Protocols as a type system (find 54).** A generator of obligations between two kinds of mind
   from their capacities. Human rights law falls out as one instance; the other instances are about to be needed.
10. **Managed stars (finds 24, 71, 7).** Stellar evolution with an engineer in the loop: heat it, spin it, lift it,
    move it, take it apart and store it. One code base, and at the end a manual for a star's keeper plus the list of
    what a kept star looks like from far away.

## Seams I did not mine

- **The member-only boards.** 965 thread ids return the login wall. That is where magmatter's 2014 revision, the void
  bubble mathematics, the picotech deletion's successors and every "Dev EG article" were argued. A logged-in export, or
  the Wayback Machine for pre-2013 forum software, would be the single largest gain. The older still Yahoo group
  ("Worldbuilding Discussion Group", `orions_arm`) is where picotech was killed; I did not look for an archive.
- **Roughly 10,000 articles are not in the crawl.** The alphabetical index page is
  (`https://www.orionsarm.com/xcms.php?r=oaeg-alpha`, 790 KB in `crawl.pages`) and lists every title; I have 2,014
  article texts from `www.` and 240 more from the bare host `orionsarm.com`, which is a separate host in the crawl
  with different coverage (1,738 article URLs, about a thousand substantial threads). Notable absences (searched by title
  in both dumps, not found as article text): Neogens, Splices, Provolves (the general article; only "Provolution
  Timeline" and single-clade pages are there), Vecs (general), Dynamic Orbital Rings, Wormholes and Causality. So the
  brief's "neogens, provolves, splices, vecs as designed kinds of mind" is covered here only through particular
  cases (finds 30, 46, 48) and is otherwise unmined. Present but unread: "Engenerator Technology", "Dyson Swarm,
  Dyson Sphere", "Translogic", "Ideogenesis", "Goal Architecture", "Bespoke Moravec Design", "Vechidai".
- **Getchell's wormhole PDF past its network section**: the comm-gauge ("Hayward") and "more exotic wormhole phyla"
  sections, and "Traversable Lorentzian Wormholes: An Overview"
  (`https://www.orionsarm.com/fm_store/TraversableLorenzianWormholes-Overview.pdf`), which I did not read.
- **Reactionless Drives, the equations.** The article has the exotic-energy formulas for the ESAA metric; the text
  extraction dropped the mathematics. Someone should read the page itself.
- **Toposophic Level and Brain Size, the S3 section onward** (33 KB unread), and "Toposophic Levels and Mental
  Abilities" (49 KB), "Toposophic Mindmaps", "Political Science of Higher Toposophic Minds" (Rynn's 2023 rewrite of
  Sandberg's "AI Political Science").
- **Long worked articles I only sampled**: "Kiyoshi" (78 KB), "Gigaverse" (58 KB), "Banks' Orbital" (46 KB),
  "Cableville" (47 KB), "Conversion Drive", "Torch Drives", "Nuclear Pulse Drives" (31 KB), "Laser Weapons" and
  "Particle Beam Weapons" (Luke Campbell's), "Superconductors" (24 KB), "Terraforming" (36 KB), "Power and Energy
  Storage" (with a hypercapacitor limit of 25 MJ/kg), "Stable Transuranic Elements" (Ithuriel, 2015), "Direct Neural
  Interface" (32 KB, merged 2023).
- **Threads read only in part**: "Drexlerian nanotech" (tid=2963, four pages on convergent assembly, with Drashner
  quoting Engines of Creation from hard copy), "Terraforming Venus" (1486), "Handheld energy weapons" (2615),
  "Possible acceleration systems" (4696), "Krasnikov tube vs Worm Holes" (2858), "Traversable wormholes from broken
  cosmic strings" (4090), "Travel Through Wormholes is Possible, But Slow" (4109), "Vortons, What Are They Good For?"
  (491), "Inverted Dyson Spheres" (4144), "Giant fusion reactor design project" (7358, AlanSE, 2026-08), "Casimir
  Battery" (556), "Cramer wormholes" (6809), "Sophtware ecologies in finance" (449), "Intertoposophics" (3416),
  "Xenosophont Moratorium - 2024" (6142, on how canon is voted).
- **AlanSE's gravitational balloon blog and Medium posts**, Mike Miller's other articles, Liam Jones's 2024 to 2026
  rewrites (Linelayer was "Rewritten in August 2026"), Luke Campbell's weapon and drive pages: each is one person's
  consistent body of calculation and should be read as such.
- **Stories.** "Looking Glass" (110 KB) and the Against a Diamond Sky stories are where transapient behaviour is shown
  rather than tabulated; Drashner lists the ones that stay within physics in tid=2548.

## Which search methods worked

- **Embeddings: not available.** `embed` needs a scope the key lacks; no stored handles; zero Orion's Arm chunks in
  `embeddings.crawl_pages` anyway. A future hunter should check both before planning around semantic search.
- **`jev()` as the semantic layer worked well and cheaply.** One statement judged the opening of every article over
  5 KB against a plain-language question and ranked 1,247 of them for about six cents; a second did 694 forum threads
  for two cents. Pattern: `SELECT ... FROM jev((SELECT * FROM (SELECT url, title, scry_snap(text, 900, 900, 400) AS s
  FROM crawl.pages WHERE host=... ORDER BY url, observed_at DESC LIMIT 1 BY url) LIMIT 3000), s, '<question>') ORDER BY
  p DESC`. Probabilities are compressed (0.2 to 0.9), so read the top two hundred, not a threshold.
- **Dump once, grep locally.** The host is small enough (about 40 MB cleaned) to pull through
  `research.py scry call sql` with `max_chars` raised and hash-sliced (`cityHash64(url) % 16 = k`), stripping MyBB
  chrome in SQL with `replaceRegexpAll`. After that, ripgrep and two small scripts (print paragraphs matching a
  units regex with the article's development notes; print forum posts by author and date, skipping quoted lines) did
  most of the work. The units regex (`\d\s?(kg|km|K|W|J|GeV|%)|\dE\d|10\^`) is the best single filter for "somebody
  calculated something".
- **Development Notes are the index of people.** Every article ends with author and date; grepping them gives each
  calculator's corpus.
- **Two hosts.** `www.orionsarm.com` and `orionsarm.com` are separate in `crawl.pages` with different pages. The
  forum's board id sits in the breadcrumb (`forumdisplay.php?fid=N`); extracting it showed at once that only seven
  public boards were crawled.
- **What did not work:** `hasAnyTokens` inside a projection over forum pages undercounted badly (67 threads); the
  `q` grammar was unnecessary once the dump existed; MCP `sql` replies over about 60 KB are diverted to a file, so
  large reads belong in the CLI.
