# 44 — Practitioners outside software saying what they cannot get (Claude, wave 2)

Status: IN PROGRESS. Sources are Usenet and mailing lists via Scry (`mailing_lists.messages`, cited as
`list::message_key`), Stack Exchange, HN and crawl pages. Quotes are verbatim from the archived text
(Usenet line-wrapping collapsed).

---

## 1. Self-originating precision: a formal theory of bootstrapping accuracy from nothing

Every surface plate, gauge block and lead screw on earth descends from a chain of "make three, rub them
against each other" procedures (Whitworth's three-plate method, Maudslay's screw, Moore's jig borers). Moore's
*Foundations of Mechanical Accuracy* is the scripture. Nobody has written down *why* these procedures converge,
how fast, and what the error floor of a given chain is.

- Source: `rec.crafts.metalworking::_UY5LAAB2BIJ`, 1996-02-14, "Q: how to build a screw from scratch?":
  "I think there was then a method of correcting the inevitable errors in the resulting screw. I read about
  some of these in Moore's _Foundations of Mechanical Accuracy_, but I couldn't figure out his descriptions.
  One thing I know they did was to cast a lap with the screw as a mold and then run this lap by hand up and
  down the screw for probably eight million years in a temperature-controlled environment."
  Also `rec.crafts.metalworking::LkWgfoH2LHYJ` (1996-01-18): the Moore measuring machine "was guaranteed to
  measure accurately to 0.000 025" ... over its complete work envelope, with no error compensation."
- Why not then: the knowledge is craft, held in shops and in a $97 out-of-print book, and the mathematics
  (contact mechanics of lapping, the group-theoretic reason three plates force flatness where two only force
  conjugacy) was never assembled in one place.
- What changed: rigid-body and contact simulation on GPUs is cheap; a proof assistant can state "the
  three-plate procedure is a contraction on the space of surface-error functions" and check it.
- A real crack: a library of *origination procedures* (three-plate flatness, Whitworth squares, dividing a
  circle by closure, screw correction by lapping, Moore's ball-and-index autocalibration) each as a stochastic
  process on error fields, with machine-checked convergence theorems and simulated error floors. The object at
  the end is a "metrology compiler": given a target tolerance and a starting kit (rods, abrasive, a flame), it
  emits a sequence of craft operations whose composite error bound is a theorem. You know it works when its
  predicted floor matches a real lapping run measured on an interferometer, and when it rediscovers known
  procedures without being told them.
- What it opens: the self-replicating machine shop (Gingery, the NASA clanking replicator) needs exactly this
  missing piece: a proof that precision can be grown from imprecision, and a schedule for growing it.

## 2. Revive symbolic synthesis-planning: LHASA, SYNGEN and CAMEO as one search over chemistry

E.J. Corey's LHASA (1969 on), Hendrickson's SYNGEN (enumerate every skeletal construction of a target from
available starting materials), and Jorgensen's CAMEO (predict mechanisms from first principles) were the
original AI-for-chemistry programmes. They ran out of hands and funding; deep-learned retrosynthesis replaced
them with black boxes that cannot explain a step.

- Source: `sci.chem.organomet::5e2tmq$st7@senator-bedfellow.MIT.EDU`, 1997-02-14: "LHASA (Corey@Harvard)
  and Syngen (Hendrickson@Brandeis) do synthesis planning (Draw target; push button; get synthesis plans).
  Cameo (JOrgenson@Yale) does some mechanism stuff." And the field's own verdict,
  `sci.chem::36635149.2325C320@camsoft.com`, 1998-11-30, from a former Corey group member: few "have really
  achieved a commercially useful level, although in some cases, where a particular strategy such as the use
  of a specific ring-forming reaction, they can do quite well."
- Why not then: the transform knowledge base (LHASA's CHMTRN language) had to be hand-written one reaction at
  a time by PhD chemists; the search was too big for 1980s machines; mechanism prediction needed quantum
  chemistry nobody could afford per step.
- What changed: swarms can write transform rules at the scale of a reaction database; xTB/DFT on GPUs makes
  per-step barrier estimates cheap; a typed rewriting system over molecular graphs is an ordinary thing to
  build in a proof assistant.
- A real crack: a transform language whose rules are graph rewrites with stated preconditions (electronic,
  steric, stereochemical), each rule checked against a mechanism computed at semi-empirical level, and a
  planner that emits plans with a *derivation* per step (which rule, why it applies, the computed barrier).
  The object is SYNGEN's dream completed: an explainable, exhaustive enumeration of short routes. A machine
  tells it works by replaying published total syntheses as derivations and by finding the routes in
  literature that post-date its rule base.
- What it opens: provenance-carrying chemistry: every molecule with a proof-like certificate of how to make
  it; a substrate for the "chemputer" idea (Cronin's chemical programming language) that is a compiler
  rather than a script.

## 3. The violin as an inverse problem: carve to a target sound

Luthiers tune free plates by Chladni patterns and tap tones, then glue them into a box whose behaviour they
cannot predict from the plates. The wish is the reverse direction: state the radiated sound you want and get
the graduation map (thickness field) of top and back, given the measured stiffness tensor of *this* billet.

- Source: `rec.music.makers.builders::20030119084305.04135.00000067@mb-fr.aol.com`, 2003-01-19, Alan
  Carruth (luthier, Catgut Acoustical Society lineage): "It's very difficult to relate the 'free' modes to the
  ones on the completed instrument. Nor do we fully understand what the completed instrument 'ought' to be
  doing. It's fairly easy at this point to measure the differences between a 'poor' and a 'good' instrument,
  but the differeces between a 'good' one and a 'great' one are more ellusiv[e]". And from the same list
  (`rec.music.makers.builders::YfkW9.40138$hl1.4031@sccrnsc04`, 2003-01-18): "you really need poissions ratio
  ... which also varies in 6 directions I think, and is very hard to measure."
- Why not then: wood is an orthotropic, variable, moisture-dependent material; a coupled plate/air/string
  model with glue joints, f-holes, bass bar and soundpost is a large FEM-plus-acoustics problem per candidate,
  and design needs thousands of candidates.
- What changed: GPU FEM with adjoint gradients makes "optimise a thickness field against a radiated spectrum"
  a routine PDE-constrained optimisation; billet stiffness can be measured from tap spectra by the same
  inverse machinery; CNC carving is cheap.
- A real crack: a differentiable violin: orthotropic shell FEM for plates, a cavity air model, soundpost and
  bridge as lumped couplings, radiation by boundary elements; an inverse solver that from (billet tap
  spectra) plus (target bridge admittance curve, for example a measured 1715 Strad) emits a graduation map.
  The machine check is physical: carve two pairs of plates from one billet, one by the solver, one by
  traditional graduation, and compare measured bridge admittance with the predicted curve.
- What it opens: the "Strad question" becomes a question about a curve; any acoustic instrument (guitar,
  carillon bell profile, marimba bar undercut, trumpet bore) becomes a compile target.

## 4. Adaptive tuning and its inverse: retune every chord in real time, or make the timbre fit the scale

Fixed twelve-tone equal temperament is a 300-year compromise. Vicentino's 1555 36-key archicembalo, Paul
Erlich's "adaptive JI", and Bill Sethares's dissonance-curve work all point at a live instrument that shades
each sounding chord to pure intervals without drift, or that reshapes its partials so a chosen scale becomes
consonant.

- Source: `rec.music.makers.synth::g0jSsEPuyiMJ`, 1996-05-23 (ICMC workshop announcement): Sethares will
  show "methods of carrying out genuine "adaptive tunings," which do not fix a scale ... In addition, he will
  discuss some recent results on methods to solve the "inverse problem" of finding timbres to match a given
  scale." And `rec.music.theory::agmb1f$4b2$1@thorium.cix.co.uk`, 2002-07-12 (Graham Breed): adaptive tuning
  "means you use a flexible pitch set, so you can slightly adjust each chord to avoid comma problems ...
  There are adaptive tuning algorithms that use a fixed pitch set. The earliest is the apparent logic behind
  Vicentino's second archicembalo tuning of 1555."
- Why not then: retuning is an online optimisation with look-ahead (a chord's best tuning depends on what
  comes next, and comma pump drift is a global constraint); 1990s hardware and MIDI pitch-bend could not do it
  per voice with low latency, and timbre reshaping needed additive synthesis at scale.
- What changed: per-note pitch (MPE) is a standard; additive resynthesis of thousands of partials runs on a
  GPU in real time; the drift-bounded retuning problem can be stated as a constrained optimisation whose
  guarantees (bounded drift, bounded per-note deviation) are provable.
- A real crack: a real-time tuning engine whose invariants are theorems: drift over any passage bounded by
  epsilon cents, no note moves more than delta between onsets, every sounding dyad within a stated distance of
  its just ratio. Paired with a timbre compiler that takes a scale (Partch 43, Bohlen-Pierce, 19-EDO) and
  emits a partial structure minimising Sethares dissonance for that scale. A machine tells it works by
  analysing rendered audio: measured beat rates of sustained chords, measured pitch drift over a Bach
  chorale.
- What it opens: whole historical repertoires (Renaissance meantone, Gesualdo) heard as their tunings
  implied; new instruments whose timbre is designed for an unheard scale.

## 5. Machine decipherment of the undeciphered scripts (Linear A, Indus, Proto-Elamite, Rongorongo)

The forums' consensus was that computers could not touch an unknown language. The real obstacle was that
decipherment is joint inference over sign inventory, sign values, morphology, and a candidate related language,
with tiny corpora.

- Source: `sci.archaeology::416cadfa-d014-4cc3-8f04-e4cfb2c4564d@s9g2000prg.googlegroups.com`, 2009-02-13:
  "The computer analysis - which could be anything from very simple symbol counting to a Bayesian Filter - is
  a red-herring. Computers can barely process known natural languages in any useful way. Getting them to
  process an unknown language is an absurdity. No can do."
- Why not then: no model of sound change or morphology strong enough to score a hypothesised reading; corpora
  scattered across publications and photos; each hypothesis was one scholar's decade.
- What changed: Snyder, Barzilay and Knight's 2010 Ugaritic decipherment and Luo's Linear B work showed joint
  inference works when constraints are explicit; sign-image clustering from photographs is now easy; swarms
  can encode every published sign list and every proposed reading as data.
- A real crack: a probabilistic program over (sign identities from images, sign values, a phonotactic
  grammar, a sound-correspondence model to each candidate relative such as Luwian, Hurrian, Semitic, or
  pre-Greek substrate) with exact marginal posteriors computed over the whole Linear A corpus (about 7,400
  signs). The object at the end is a posterior over readings with each reading's support traced to specific
  tablets. A machine tells it works when the same program, run blind on Linear B with Greek as candidate,
  recovers Ventris's values, and on Linear A recovers the agreed values of the shared signs and the known
  word KU-RO "total" from the arithmetic of the tablets.
- What it opens: Proto-Elamite (whose numerical tablets constrain readings the way KU-RO does), the Indus
  seals, Rongorongo, Cypro-Minoan; a general tool for corpora that are "almost a language".

## 6. Boundary retracement as evidence inference: re-finding where a surveyor stood in 1894

Every property line in a public-lands state is legally where the *original* surveyor put it, not where the
record bearings say. Retracement surveyors weigh bearing trees, fences, historic magnetic declination, chain
blunders, and later deeds. It is a reasoning practice with case law, done by hand.

- Source: `sci.engr.surveying::_JQTeEtYaH4J`, 2000-09-01, "Measured v. Record": "Even though the corner is
  "off", it may point to the proper location of the "true" corner. I won't presume that I am better than the
  original surveyor. I just weigh the evidence and hopefully I make the right decision. It would be nice that
  retracement would be an exacting science. It isn't, it's more of an art." And Kent McMillan, RPLS
  (`sci.engr.surveying::ONWkAsr2msgJ`, 2000-01-15): "the historic declination analysis will in some cases
  offer a form of circumstantial evidence that a surveyor may weigh".
- Why not then: the evidence lives in county archives, field notes in longhand, and old declination models;
  the legal rules of evidence priority (monuments over courses over distances over area) were never formalised
  together with the physics of chains and compasses.
- What changed: field notes and plats are scanned in bulk (BLM GLO records); the secular variation of the
  geomagnetic field is modelled back centuries (gufm1); probabilistic programming can carry an individual
  surveyor's error profile.
- A real crack: a generative model of an original survey (this crew's chain stretch, their compass, the
  declination that year, their habit of blunders), conditioned on every recovered monument in the township,
  producing a posterior over each lost corner; with the legal priority rules as hard constraints. The object
  is a retracement engine that hands a surveyor a ranked map of where to dig. It works when it predicts
  corners later recovered on the ground.
- What it opens: the same machine applies to any reconstruction of where people were from their own
  imperfect records: old nautical charts, portolans, expedition logs, the pre-GPS world reconstructed.

## 7. DENDRAL finished: structure elucidation of an unknown from its spectra, exhaustively and with proof

DENDRAL (Lederberg, Feigenbaum, Djerassi, Stanford 1965 on) was the first expert system: generate every
molecular graph consistent with a formula and constraints, predict each candidate's mass spectrum, keep those
that match. It was abandoned when the candidate space exploded. Mass-spec practitioners kept asking for it.

- Source: `sci.techniques.mass-spec::f5esjf4-UJ4J`, 1996-12-31, "Software to interpret GC-MS spectra from
  first principles": "The idea was to generate all possible structures that suit the constraints for an
  unknown and then generate the most likely fragmentation pathways by using what is known about the
  fragmentation of various compound classes. The program enjoyed some success, but the number of possible
  structures that could be generated became unwi[eldy]". And `sci.techniques.mass-spec::QXQvKyWVY2QJ`,
  1998-10-02, to a student wanting computer analysis of mass spectra: "Do you hope to graduate one day?
  Seriously, you've bitten into a huge project, a PhD level effort which no one has yet to solve adequately."
- Why not then: isomer counts grow super-exponentially; fragmentation prediction was heuristic rules; no
  orthogonal data streams (NMR, IR, MS/MS, ion mobility) were combined in one solver.
- What changed: canonical augmentation (McKay) enumerates nonisomorphic graphs without duplicates at
  billions per hour on GPUs; quantum-chemical fragmentation (QCEIMS, CFM-ID) and NMR shift prediction are
  cheap per candidate; SAT/SMT can prune with hard constraints from 2D NMR correlations.
- A real crack: a constraint solver over molecular graphs that takes formula plus 1H/13C/HSQC/HMBC/MS-MS and
  returns the complete set of consistent structures with a certificate of completeness (every pruned branch
  carries the violated constraint). That certificate is the new thing: "these three structures and no others
  fit your data." A machine tells it works by solving the CASE (computer-assisted structure elucidation)
  challenge sets and natural-product misassignments: the literature has hundreds of published structures later
  revised, and the solver should flag them from the original papers' own spectra.
- What it opens: metabolomics "dark matter" (most LC-MS features in a human sample have no identity);
  forensic and environmental unknowns; a reverse of finding 2 so that analysis and synthesis share one graph
  rewriting core.

## 8. Recovering lost processes from the artefacts: wootz, Roman marine concrete, Maya blue, Egyptian blue

Crafts lose processes. Wootz Damascus was lost by about 1800 and recovered by Verhoeven and Pendray only
through years of trial melts once trace vanadium was identified as the carbide-banding agent. Each such
recovery was one scientist plus one craftsman for a decade.

- Source: `sci.engr.metallurgy::33273c69.3677335@newsserver.cc.monash.edu.au`, 1997-03-12, quoting: "I
  have heard the the process of forging "Damascus Steel" was a lost art." And `rec.crafts.metalworking::
  zXmztvNSdYkJ`, 2000-12-20: "the secret of making of true wootz Damascus steel has been rediscovered by a
  team composed of a distinguished materials science researcher and a traditional master bladesmith, A. H.
  Pendray. The technique is said to have been lost since the early 1800's."
- Why not then: the inverse map from a microstructure (what you can section and image) to a thermal and
  mechanical history (what the smith did) needed phase-field and diffusion simulations nobody could run in a
  search loop.
- What changed: CALPHAD thermodynamic databases are open (pycalphad); phase-field microstructure simulation
  runs on GPUs; electron backscatter and atom-probe data on museum pieces are published.
- A real crack: a process-inference engine: a forward model (composition, ingot cooling rate, forging
  temperature schedule, number of cycles) to microstructure (carbide band spacing, grain size) by coupled
  CALPHAD plus phase-field, and Bayesian inversion against micrographs of real blades. The object is a
  posterior over the smith's schedule. It works if, given only the micrographs Verhoeven started from, it
  recovers the vanadium window and the cycling temperature band he found empirically; then pointed at
  Roman *opus caementicium* (lime clasts, Al-tobermorite growth) and the Lycurgus cup's colloidal gold.
- What it opens: "craft archaeology" as computation: the lost recipes of glass, glaze, lacquer, varnish
  (including the Cremonese varnish argument) as inverse problems over measured artefacts.

## 9. The brass instrument bore as a compiled object

Trumpet makers design bores by inheritance and trial. The forum wish was that brass acoustics be understood
well enough to compute a design: wrap, bore taper, bell flare, wall thickness, from a target playing
behaviour.

- Source: `rec.music.makers.trumpet::38B554E2.A8052881@sdrc.com`, 2000-02-24, "Technology Advancements?",
  from an engineer at a CAE firm: "The acoustics of brass instruments are still largely mysterious. Once
  that's understood and described mathematically, finite-element vibro-acoustic analysis could lead to some
  radical new designs in terms of wrap, bore taper, and thickness. The biggest drawback there is the huge
  start-up costs (> $100K for software and equipment) and finding FE analysts who understand musical
  instrument design." And on why linear impedance is not enough (`rec.music.makers.trumpet::
  19990804162250.03787.00004800@ng-cs1.aol.com`, 1999-08-04): "Because of the nonlinear distortion of sound
  waves traveling in the very restricted bore, a trumpet's impedence changes drastically with the intensity
  of the sound wave."
- Why not then: the lip is a nonlinear self-sustained oscillator coupled to a bore with nonlinear wave
  steepening (the brassiness the poster describes); simulating a played note needs a coupled lip model plus
  nonlinear 1D-3D acoustics, and design needs that inside an optimiser.
- What changed: time-domain nonlinear acoustics in a bore is a cheap GPU simulation; adjoint methods give
  gradients through it; additive metal printing and hydroforming build arbitrary bores.
- A real crack: a played-note simulator (lip oscillator plus nonlinear bore plus radiation), an optimiser
  over the bore profile with targets stated as intonation of the harmonic series, slot centring, and
  spectral brightness at given dynamics; and a printed prototype. It works when the measured input impedance
  and the measured played spectra of the printed horn match the predictions, and when an inverse run on a
  famous horn's measured profile recovers its known quirks.
- What it opens: instruments that cannot be found by inheritance (in tune in every valve combination, no
  compensating systems), and the same machinery for organ pipes, woodwind tone holes, and the human vocal
  tract.

## 10. The self-replicating factory, taken seriously as an engineering closure problem

Von Neumann's kinematic replicator, the 1980 NASA/Freitas lunar factory study, RepRap, and Lipson's 2005
cube robots. Each forum thread ended at the same wall: nobody knew the closure set (which processes, which
materials, which vitamins) of a machine shop that makes itself.

- Source: `comp.robotics.misc::54mb28$6o2@news-e2d.gnn.com`, 1996-10-23, "Shape Changing Robots:
  Terraforming Systems": "To achieve what you are proposing would require figuring out how to package our
  entire manufacturing infrastrure in a single unit." Quoting the proposer: "I also believe the basic idea of
  self replicating machines is a sound one and is one which deserves much more attention than it is getting
  right now. I do believe it will take a national commitiment on the order ot the space race to put a man on
  the moon to succeed. Somewhere around the $300 billion dollar mark."
- Why not then: the closure problem is a giant bill-of-materials and process graph that had to be compiled by
  hand from thousands of trade manuals; without it, every proposal was a sketch.
- What changed: a swarm can read the trade literature (Gingery's charcoal-foundry series, Moore's book,
  machinery handbooks) and build the graph; process simulation per node is cheap; finding 1 supplies the
  precision-growth theory.
- A real crack: a typed process graph (inputs, outputs, tolerances, energy, tools consumed) of a complete
  bootstrapping shop, from ore or scrap to a lathe that can make its own lead screw and a furnace that can
  cast its own frame, with a solver that computes the minimum "vitamin" set (imported parts: chips, motors,
  bearings) and the bootstrapping order, and proves the cycle closes at stated tolerances. The object at the
  end is a closure certificate: for a given vitamin set, this graph reproduces every node. It works when a
  physical subset (the Gingery chain) is run and its measured tolerances match the graph's predictions.
- What it opens: off-world industry plans that are checkable; a measure of how much civilisation a box of
  vitamins buys; the input to finding 1's metrology compiler.

## 11. The glaze as a computed material: recipe and kiln schedule in, surface out

Potters work with "unity molecular formula" arithmetic and limit tables, and then fire test tiles by the
hundred, because the calculation predicts almost nothing a potter cares about: gloss, crystal growth,
crawling, crazing, colour from transition metals, leaching.

- Source: digitalfire.com (Tony Hansen's reference), quoting potter John Hesselberth,
  `https://digitalfire.com/article/are%2Byour%2Bglazes%2Bfood%2Bsafe%2Bor%2Bare%2Bthey%2Bleachable%253F`:
  "'You cannot predict leaching from limit formulas; although I believe a glaze within limits is more likely
  to be durable to leaching than one that is outside of limits--but being in limits is no guarantee.'" And
  `https://digitalfire.com/glossary/glaze+chemistry`: "Some oxides, like Li2O do not impose their expansions
  in a linear fashion ... The degree to which a glaze is completely melted determines the degree to which its
  expansion calculation is valid. -Crystallization: A melt that freezes to a crystalline solid has a very
  different thermal expansion than when it freezes to a glass." Usenet: `rec.crafts.pottery::CIORIqgqaLUJ`,
  2002-12-23: "The problem is that I would like to predict glaze fit so I don't have to run so many tests
  every time I make a change."
- Why not then: a glaze is a multicomponent silicate melt with dissolving particles, bubbles, reduction
  atmosphere and crystallisation during cooling; the thermodynamics (FactSage-class databases) were closed and
  the kinetics unmodelled.
- What changed: open oxide-melt thermodynamic models (MELTS, used by petrologists for magmas, is the same
  chemistry), glass-property ML from SciGlass's 400k compositions, phase-field crystal growth on GPUs, and
  Glazy.org's tens of thousands of photographed recipes with chemistry.
- A real crack: a firing simulator: particle dissolution, melt viscosity and surface tension, bubble
  escape, redox of Fe/Cu/Co by atmosphere schedule, nucleation and growth of wollastonite/willemite/rutile
  during the cooling ramp, and an optical model of the resulting surface (scattering from crystals and phase
  separation, absorption from ion coordination). The object predicts a rendered tile from recipe plus
  schedule. A machine tells it works by rendering Glazy recipes it was not fitted on and comparing to their
  photographs, and by predicting crystal size versus a measured hold temperature.
- What it opens: geology runs on the same melt physics (magma crystallisation, obsidian, slags); designed
  crystalline glazes; a renderer for the Song-dynasty Jun and Ru glazes from their analysed chemistry.

## 12. HumMod and the Guyton model: an executable human, and the proof obligations nobody has attached to it

Arthur Guyton's 1972 circulatory model (the first large systems model of physiology) grew through Coleman's
QCP into HumMod: more than ten thousand variables built from thousands of papers. It is the most complete
executable physiology, used for teaching. It is not used for decisions, because no one can say which of its
equations is trustworthy where.

- Source: `https://hummod.org/`: "The most complete, mathematical model of human physiology ever created.
  ... Over 10,000 variables ... Want to know what info we used to build the first version of HumMod? Well,
  here are the 5,000+ papers we used." Windows-only, with "QCP: HumMod's famous predecessor" offered as a zip.
  HN, 2010 (`hn 1727210`), to someone wanting to work on physiology simulation: "join one of the open source
  projects. http://sourceforge.net/projects/cmiss/ http://www.physiome.org/ ... Software skills along will
  not get you that far."
- Why not then: one lab's decades of hand-coded equations; each equation's provenance lives in a paper;
  there is no machine-readable link from a parameter to its evidence, units, valid range or the experiment that
  constrains it.
- What changed: swarms can read 5,000 papers and attach each parameter to its source table; dimensional
  analysis and interval bounds are mechanical; stiff-ODE integration with validated error enclosures exists.
- A real crack: HumMod rebuilt as a typed model where every variable carries units, a validity interval,
  and a citation, every equation carries the experiment it was fitted to, and the integrator produces
  enclosures, so a run says "mean arterial pressure after 2 L haemorrhage is in [x, y] given the stated
  parameter intervals" and names the parameters the bound is most sensitive to. A machine checks it by
  replaying the classic perturbation experiments (Guyton's own volume-loading curves, Starling responses)
  against the bounds, and by flagging every place where two cited sources disagree.
- What it opens: the Physiome's dream of composable organ models with interfaces that type-check (CellML
  modules whose units and ranges compose); a patient-specific twin whose claims are bounded rather than
  plausible.

## 13. Open instruments at the high end: a sequencer, a mass spectrometer, a cryo-EM, built by legions

DIYbio hardware stopped at thermocyclers, gel boxes and centrifuges because high-end instruments need many
coordinated specialists. The list said so.

- Source: `diybio::EgGPnyT32U0J`, 2012-02-09, "Webinar on open hardware in biology": "It takes a lot of
  people to design high-end instruments like an Illumina sequencer or an automated microscope. Maybe the
  sequencer is too big to even think about, but an automated microscope seems like a good project for a
  collaborative development effort. It's pretty easy to modularize the problem into distinct subsystems ...
  It took legions of programmers to make open-source software the juggernaut of innovation and wealth
  creation that it is today."
- Why not then: an instrument is optics plus fluidics plus electronics plus firmware plus chemistry plus
  signal processing, and each discipline was one rare volunteer.
- What changed: agent swarms are precisely "legions"; the subsystems the poster names (motion, optics,
  detector readout, base calling) are each a literature-backed design problem; nanopore sensing reduced the
  chemistry burden of sequencing to a membrane, a protein pore and a picoamp amplifier.
- A real crack: a fully open nanopore or Orbitrap-class instrument: the picoamp transimpedance front end
  designed and simulated to noise spec, the flow cell, the pore chemistry from published mutants, and the
  base caller trained on public raw-signal datasets. The object is a reproducible instrument with every
  subsystem's spec tied to the end-to-end figure of merit (read accuracy, mass resolution). It works when it
  reads lambda phage DNA, or when its mass resolution matches the simulated ion trajectory prediction.
- What it opens: a mass spectrometer that a school can build changes analytical chemistry the way the
  Arduino changed control; the same legions then build the expensive tools of finding 7.

## 14. Error-tolerant one-pot DNA synthesis for structures, not genes

A diybio poster observed that DNA origami does not need exact sequences, so a sloppy, massively parallel
synthesizer whose errors average out could build nanostructures at hobby cost.

- Source: `diybio::N8KTqukWVGMJ`, 2009-09-17, "DIY DNA synthesis and nanoscale structures": "Since we're not
  creating a protein from this sequence, the exact sequence doesn't matter as much. If there are a few
  mutations it's no big deal really, since the forces get averaged out over hundreds of base pairs ... So
  combining these ideas, you have a less-than-perfect massively parallel DNA synthesizer churning out a
  mixture of computer-designed sequences containing a small number of errors. These errors average out in the
  final folded structure".
- Why not then: no model of how an error distribution in staples maps to yield of a correctly folded shape;
  synthesis chemistry at home was phosphoramidite with toxic reagents.
- What changed: enzymatic (TdT) synthesis avoids most of the hazardous chemistry; oxDNA coarse-grained
  simulation of whole origami runs on GPUs; inkjet and electrode-array synthesis are documented.
- A real crack: a co-design loop: choose staple sequences and redundancy so that folding yield is robust to
  a stated per-base error rate, verified by oxDNA ensembles; a cheap parallel synthesizer whose measured
  error profile is the input. The object is a "sloppy-synthesis origami compiler": shape in, error-tolerant
  staple set and expected yield out. It works when AFM images of products made with deliberately bad
  synthesis match the predicted yield.
- What it opens: the general principle of designing molecular structures for the tolerances of a cheap
  fabricator, which is how macroscopic engineering already works.

## 15. A proto-language reconstruction machine that runs the comparative method end to end

The comparative method (regular sound correspondences, then reconstructed proto-forms, then the tree) is the
most successful inference procedure in the humanities, and it is done by hand. Lowe and Mazaudon's 1994
"Reconstruction Engine" for Tamang was a first try. The forums' line was that a reconstruction cannot be
checked.

- Source: `sci.lang::1192360853.091621.14560@e9g2000prf.googlegroups.com`, 2007-10-14: "There is no arbiter
  of whether a reconstructed PIE is correct; it's not possible to verify correctness." And the author of the
  GLOTTO package (`sci.lang::oKhFMufgSzMJ`, 2003-11-30), on Gray and Atkinson asking for his code: "GLOTSIM ...
  lets you grow a language family in vitro. I sent him the stuff, including an article of mine ...
  demonstrating that the basic tenets of glottochronology are rubbish, and that it is impossible to
  reconstruct the root of a phylogenetic tree, whatever the meth[od]".
- Why not then: the method needs every attested form of every daughter, aligned phonetically, plus a search
  over ordered sound-change rules (which interact and bleed each other), plus analogy and borrowing as
  exceptions. Too much for one person per family, and too combinatorial for 1990s machines.
- What changed: lexical databases (CLDF, Lexibank, IELex) cover thousands of languages; sound-change rules are
  finite-state transducers, so ordered-rule search and its composition are exact; GLOTSIM's own idea (grow
  a family in vitro) is now cheap at scale.
- A real crack: a reconstruction engine whose outputs are a proto-lexicon plus an ordered rule cascade per
  daughter, such that composing the cascades on the proto-forms regenerates every attested form, with every
  irregularity tagged as borrowing or analogy with its evidence. The checkable artefact is the derivation:
  each daughter word is a computed consequence. A machine tells it works by running blind on Romance (where
  Latin is attested) and recovering Latin, then on families where an ancient language surfaced later.
- What it opens: answers to the long-range questions (Nostratic, Dene-Yeniseian, Altaic) become "does a
  cascade exist with fewer than N exceptions", which is a search problem with an answer.

## 16. Reading the khipu

Inca knotted-cord records. The numerical code (Locke, 1912) is known; the narrative khipu are not. A few
"Rosetta" pairings with Spanish transcriptions exist (Urton and Brezine's Puruchuco set, Sabine Hyland's
Collata khipu).

- Source: `sci.archaeology.mesoamerican::29106-3F024D12-563@storefull-2136.public.lawson.webtv.net`,
  2003-07-02, "New Khipu decipherment theory": "Until now, khipu (also spelled quipu) were widely thought to
  be little more than accounting tools ... Because no one has ever been able to decipher the knot patterns,
  many scholars have said khipu were the haphazard concoctions of individuals, and were not ''recording
  machines'' designed to be read uni[versally]".
- Why not then: about a thousand surviving khipu scattered in museums, each a 3D object whose information is
  in fibre, spin direction, ply, colour, knot type, attachment and position; the Harvard Khipu Database
  recorded a fraction by hand.
- What changed: micro-CT and multispectral imaging can record a whole khipu non-destructively; fibre
  colour and ply are recoverable from images; the Open Khipu Repository exists; joint inference over
  structure (sum cords that total pendant cords, found by Urton) gives hard constraints like Linear A's KU-RO.
- A real crack: a full digital corpus (every cord's attributes as structured data from imaging), then a
  constraint and probabilistic model that treats arithmetic relations as known, the Spanish census
  transcriptions as aligned parallel text, and searches for the encoding of names (Hyland's hypothesis that
  colour and fibre encode syllables in lineage names). The object is a typed grammar of khipu with a fit to
  the corpus. It works when it predicts held-back numerical totals and when it reads the toponyms in the
  khipu that have colonial transcriptions.
- What it opens: the only known textile writing system; the same imaging-plus-inference stack for other
  object writing (Mesoamerican codices under overpainting, palimpsests).

## 17. Swiss-style relief shading and map generalisation by machine

Eduard Imhof's *Cartographic Relief Presentation* (1965) set a standard of hand-painted shaded relief that
machine hillshading still does not reach: local light directions per landform, aerial perspective,
generalised ridgelines. Generalisation (what to drop and simplify at a scale) is still mostly by hand.

- Source: `comp.infosystems.gis::J1SmuanKscEJ`, 1994-10-05, "Is Cartography an art ???", quoting Imhof:
  "Beauty is, to a large extent, irrational. Artistic talent, aesthetic sensitivity, sense of proportion, of
  harmony, of form and color, and of graphical interplay are indispensible to the creation of a beautiful map
  and thus to a clear expressive map." The same poster (Eugene Miya, NASA Ames) kept "Seeking Books to buy:
  ... Imhof, Cartographic Relief Presentation" in his signature for years (1992 on).
- Why not then: hillshading is a local Lambertian computation; Imhof's method is non-local (light rotates to
  model each landform, relief is generalised before shading) and was a skill held by a few dozen people at
  swisstopo.
- What changed: swisstopo's own hand-shaded sheets and their DEMs are available as aligned pairs (Jenny and
  colleagues trained networks on exactly this in 2020); differentiable rendering; global DEMs.
- A real crack: a relief-shading program that is not a black box: a generalisation operator on the DEM
  (scale-dependent ridge and valley extraction), a per-landform light field, aerial-perspective contrast,
  each a parameterised transform fitted to the Swiss pairs and then applied to the world. The object is an
  Imhof-quality relief of the whole Earth at every scale, plus a generalisation engine for vector features.
  It works when swisstopo cartographers cannot sort held-out machine sheets from hand sheets in a pile, and
  when its generalisation is topologically consistent (no river crosses a ridge) by construction.
- What it opens: Heinrich Berann's panoramic painted maps, Tanaka illuminated contours, and the art of
  bathymetric charts become programmable styles over any terrain, including Mars and Titan.

## 18. Tip-based mechanosynthesis from today's instruments: an STM that builds with bonds

Drexler and Merkle's diamondoid mechanosynthesis was dismissed as decades away. A sci.nanotech poster in
2002 argued the gap was ideas and hands, not instruments, quoting Binnig and Rohrer's Nobel lecture on the STM
as "a Feynman Machine".

- Source: `sci.nanotech::K8_IaW8h0S4J`, 2002-05-15, "Hi - Assembler simulation proposal" (John Michelsen):
  "It strikes me that probably a great number of inventions could have been made well before they were in
  history, if only people knew what they were doing a bit more ... Speculation: It's possible to build a
  hydrocarbon assembler with current instruments." The post lists "Potential problems with experiments: Long
  cycle times between experiments, dealing with UHV systems ... Insufficient control of commercial STM
  feedback and control loops. Slow construction rate if no custom control loop." The counter-view, same group
  (`sci.nanotech::n30cyd_J6V0J`, 2002-05-09): "the real nanorobot mechanosynthesis McCoy. I'd rather put such
  capabilities at +30 years".
- Why not then: every tip-chemistry step needs DFT to know whether a bond transfer is favourable, and UHV
  STM work is slow, manual, and one-atom-at-a-time; the poster's complaints are all about labour and control
  loops.
- What changed: single-atom manipulation is routine (IBM's atom movies, Si dangling-bond logic from the
  Wolkow group, hydrogen depassivation lithography at Zyvex); DFT on GPUs evaluates a candidate tip reaction in
  minutes; automated STM tip conditioning by learned control is published.
- A real crack: a reaction library of tip-surface transfers each validated by DFT barrier calculations, a
  planner that compiles a target structure on Si(100):H or diamond C(111) into a sequence of tip operations
  with error-recovery branches, and closed-loop STM control that executes and images after each step. The
  object at the end is an atomically precise product built by a program rather than a postdoc. It works when
  the imaged structure matches the planned one atom for atom over hundreds of steps.
- What it opens: the "assembler" as a compiler target; atomically precise dopant arrays for quantum devices;
  the first test of whether Merkle's tool tips do what his simulations said.

## 19. Navigation after GPS: position from the planet itself

GPS is a single point of failure, jammed and spoofed routinely. Practitioners have been saying so since
1996. The alternatives are physical: magnetic anomaly maps, gravity gradiometry, star trackers in daylight,
terrain matching, and signals of opportunity (broadcast TV, LEO constellations, cellular).

- Source: `sci.geo.satellite-nav::BUFJw6zXyU8J`, 1996-09-06, "LOST IN SPACE" (Jim Easton): "decided to take
  down LORAN and VORs which will leave you dead when GPS is jammed. In spite of the absolutely predictable loss
  of airplanes and lives that this decision will cause, it is apparently cast in concrete." And
  `sci.geo.satellite-nav::ESV4h6-m0uwJ`, 2011-10-23: "APNT, what APNT, there's not one alternative in sight."
- Why not then: each physical signal needs a global map at high resolution (crustal magnetic field, gravity),
  a sensor good enough to read it in a moving vehicle, and a filter that fuses everything with honest error.
- What changed: optically pumped and NV-diamond magnetometers are small; cold-atom gravimeters and
  accelerometers fly; global magnetic anomaly grids (EMAG2) and satellite gravity models exist; Starlink and
  OneWeb downlinks are documented enough to range against.
- A real crack: a navigation stack whose every input is a field of the world (magnetic, gravity, star field,
  RF of opportunity) with a map, a sensor model, and a fusion filter whose covariance is checked to be
  consistent, plus a mapping mode that improves the anomaly map as it flies. The object is a GPS-free
  position solution with stated error growth. It works when flown alongside GPS and the position error stays
  inside the filter's own bounds for hours.
- What it opens: navigation on Mars and the Moon (where the same anomaly-map approach applies); submarine
  and underground navigation; a planet-scale geophysical survey as a side effect of everyone navigating.

## 20. Refitting the Palaeolithic: reassemble every knapped nodule, and recover the knapper's sequence

When flakes from a site refit onto their core, archaeologists can read the order of blows, the knapper's
plan, the site's integrity and who moved what. Refitting is done by hand on tables over months. Frank
Hamilton Cushing's 19th-century experimental archaeology established the complementary programme: what can a
given toolkit make at all.

- Source: `sci.archaeology::1f63035c-abd5-463a-bef8-30db00ec07a9@d1g2000hsg.googlegroups.com`, 2008-04-07
  (35,000-year-old Western Australian site): "The most significant artefacts we found are a core (piece of
  stone) and two flakes (from it) at the site layer dated to 35,000 years ago ... The reason these are
  significant is because the flakes refit onto the core. This demonstrates the way early Aboriginal peoples
  manufactured stone artefacts." And `sci.archaeology::10b54v4ctko00fc@corp.supernews.com`, 2004-05-25, on
  Cushing: "he had never seen or heard of an Indian object in copper which he could not reproduce from native
  copper with primitive tools and methods."
- Why not then: a site has tens of thousands of flakes; matching ventral to dorsal scars is a 3D jigsaw with
  eroded edges; fracture mechanics of flint (Hertzian cones, bending initiations) were not simulated.
- What changed: photogrammetry and structured-light scanning are cheap per object; 3D shape matching on
  GPUs; brittle-fracture simulation (peridynamics, phase-field fracture) reproduces conchoidal flaking.
- A real crack: scan an entire assemblage, solve the global refitting problem (a constraint search over
  scar-surface complementarity, raw material and spatial provenance), and then solve the inverse knapping
  problem: the blow sequence, platform preparation and force vectors that produce the refitted volume, under a
  fracture simulator. The object is a digital reduction sequence for each nodule: a replayable record of what
  a person did 35,000 years ago. It works when the refits it proposes physically fit, and when its simulated
  blow sequences, executed by a modern knapper or a robot arm on matched flint, produce flakes of the predicted
  shape.
- What it opens: cognitive archaeology with data (planning depth, handedness, skill transmission across
  sites); the same pipeline for pottery sherds, frescoes (Thera, already begun), and the Forma Urbis Romae.

## 21. Morphogenesis as a compiler: from a gene network to a wing pattern, and back

Turing (1952) and Murray (1981) gave reaction-diffusion as the mechanism for spots and stripes. Developmental
biologists found the butterfly eyespot genes (Distal-less, Notch) a little later. Nobody can yet take a
measured gene network and compute the adult pattern, or take a desired pattern and compute the edits.

- Source: `sci.bio.misc::692q8p$fcp$1@alexander.INS.CWRU.Edu`, 1998-01-08, "morphogenesis and differential
  equations": citing "J. D. Murray, "On pattern formation mechanisms for lepidopteran wing patterns and
  mammalian coat markings" ... The paper builds on reaction-diffusion mechanisms/equations proposed by Alan
  Turing ... To the best of my knowledge (which is a little old), the proposed mechanism has not actually been
  observed in biological systems." And `sci.bio.entomology.lepidoptera::rYkNU-0eVucJ`, 2000-02-28, on
  eyespot genes: "Everything looks very fixed and conserved to a certain step, and then there's a little
  riot".
- Why not then: parameters of a real gene network are unknown, growth deforms the domain while the pattern
  forms, and the inverse problem (pattern to parameters) is ill-posed without many perturbation experiments.
- What changed: single-cell spatial transcriptomics measures the network state across a developing wing;
  CRISPR in butterflies (Bicyclus, Heliconius) gives perturbations at scale; differentiable PDE solvers on
  growing domains can fit parameters to time-lapse.
- A real crack: a growing-domain reaction-diffusion-plus-gene-regulation simulator fitted to spatial
  expression atlases of a developing Heliconius wing, inverted to give "which edit produces this pattern",
  then tested by making the edit. The object is a forward and inverse model of one organ's patterning. It
  works when a predicted CRISPR edit yields the predicted new pattern in the adult.
- What it opens: designed morphology in organoids and plants; a quantitative theory of why some patterns are
  evolvable and others never appear (the riot is a phase diagram).

## 22. Bios-3 and Biosphere 2, done right: a materially closed ecological life-support system

Krasnoyarsk's Bios-3 kept three people alive for six months on recycled air, water and partly recycled food
(1972 on). Biosphere 2 (1991) ran out of oxygen because concrete absorbed CO2 nobody had modelled. No one has
closed the loop since.

- Source: `alt.fishing::6457@blue.cis.pitt.edu` (cross-posted to rec.railroad), 1993-11-09: "The unique module
  Bios-3, a closed ecological system, is located in Krasnoyarsk, at the Institute of Biophysics. This closed
  ecological system supported three people for six months." And `sci.bio.ecology::bynZ2qjpuPwJ`, 1997-09-08
  (Dan Fiscus, ecology): "When we can run a Biosphere II, develop systems that use renewable energy AND have
  closed resource loops, colonize another planet (sustainably) ... we can talk about exchange value of
  ecosystems." From inside Biosphere 2 (`sci.space::tYQ9PHDEQrYJ`, 1992-12-27), a crew member's updates on why
  it ran on ambient light.
- Why not then: an ecosystem's element budget (C, N, P, S, trace metals) across soil microbes, plants,
  humans and materials was not measurable in real time, and nobody had a model good enough to predict the
  Biosphere 2 oxygen loss before it happened.
- What changed: metagenomic monitoring of soil and water communities; cheap online gas and isotope
  analysers; flux-balance models of microbial communities; the MELiSSA programme's compartment data.
- A real crack: a full mass-balance model of a sealed habitat (every element, every compartment, including
  the building materials), updated continuously from sensors, used both to design the system and to steer it.
  The object is a sealed facility (begin with a few cubic metres and a crop, not people) that runs for a year
  with element budgets closed to stated tolerances and every drift predicted before it is measured. It works
  when the model forecasts the next month's oxygen and nitrogen trajectories within its bands.
- What it opens: long-duration space habitats; a laboratory for Earth-system ecology at a scale where
  everything can be counted.

## 23. Weave and knit compilers: from an image or a 3D shape to a loom or machine program, and back

Weavers have wanted to weave Jacquard paisleys at home since computers met looms; machine knitters program
patterns by hand. The deep version is bidirectional: a 3D garment shape to a knitting program (CMU's work
began this), and a photograph of an old cloth to its weave draft and yarn specification.

- Source: `comp.periphs::0D85a96x12QJ`, 1987-10-23, "Computer Controlled Looms", after listing the specs
  of 16 to 20 harness computer looms: "Oh well, so much for the dream of weaving at home some of the complex
  Jacquard paisleys I have seen." And `comp.periphs::EX88ACJMm0MJ`, 1987-09-04: "I would like any leads to: a
  computer controlled multi-color embroidery system, a knitting machine or a multi-harness loom ... (Just
  imagine it, you tell Word to print," [and get cloth].
- Why not then: a weave or knit structure is a topological object (yarn paths with crossings) whose physical
  appearance depends on yarn mechanics; inverse design from an image was unthinkable, and loom control was
  proprietary.
- What changed: yarn-level cloth simulation (Kaldor and colleagues) on GPUs; knit structures formalised as
  stitch meshes and compiled to machine instructions (McCann's knitout); X-ray micro-CT of fabric shows
  every yarn path.
- A real crack: a typed intermediate representation for interlaced structures (weave, knit, braid, lace,
  sprang), a compiler to industrial knitting and Jacquard machines, and an inverse pipeline from micro-CT or
  photographs of historical textiles to the IR. The object reproduces museum textiles (a Coptic tapestry, a
  Shetland lace shawl) as machine programs. It works when the reproduced cloth's yarn paths match the CT of
  the original.
- What it opens: textiles as a fabrication medium for 3D shapes (seamless knitted structures, medical
  braids); recovery of lost textile techniques from fragments.

## 24. The portolan problem: geodetic forensics on charts that are too good

Thirteenth- and fourteenth-century portolan charts of the Mediterranean and Black Sea have coastline
accuracy that historians struggle to explain from compass and dead reckoning. Roel Nicolai's 2014 thesis
argued, from a geodetic analysis, that the charts encode a map projection and accuracy beyond any medieval
method. The question is open and mostly unanalysed by modern geodesy.

- Source: `sci.skeptic::PZHSM0UKBEsJ`, 1993-07-14: "High Medieval portolan charts, though quite accurate, are
  all local charts, showing very detailed information about the coasts but little information on their larger
  context." And `sci.archaeology::39FDA573.131FD3BA@mailbox.bellatlantic.net`, 2000-10-30, the standard
  explanation: "Eventually the averaging of the reports would give a pretty good picture. The old portolan
  maps are a good example. These used the magnetic compass and wind directions as the locators of features."
- Why not then: answering it needs every surviving chart digitised at high resolution, thousands of control
  points matched to modern coastlines, and a forward model of what the "averaging of reports" process would
  actually produce under the 13th-century magnetic declination field and sailing practice.
- What changed: the charts are digitised by their libraries; geomagnetic field models reach back to that
  era (archaeomagnetic models such as CALS); Monte Carlo voyage simulation with historical winds is cheap.
- A real crack: two models, compared quantitatively. First, a generative model of medieval chart-making
  (compass bearings with the era's declination, estimated distances, the known sailing routes, averaging and
  copying with error) that produces synthetic charts. Second, a geodetic fit of each real chart (projection,
  scale variation, local distortions). The question becomes whether real charts sit inside the distribution
  the medieval process can produce. The object is a quantitative history of how the charts were made, with a
  copying stemma for the whole corpus (which chart descends from which, by shared distortions).
- What it opens: the same stemmatics-by-distortion for any copied artefact (maps, star catalogues,
  manuscripts); a reconstruction of medieval magnetic declination from the charts themselves.

## 25. Organ banking: vitrify a human kidney, rewarm it, transplant it

Greg Fahy's vitrification programme (glass instead of ice) has been one technical step from banked organs
since the 1980s. Rabbit kidneys have been vitrified and transplanted with function. Human-scale organs fail on
cryoprotectant toxicity and on cracking and devitrification during rewarming.

- Source: `sci.cryonics::cFcsnm7pcjcJ`, 1994-09-04, "brain cryopreservation costs": "we understand them well
  enough to know that one likely way to avoid cryoinjury is to avoid freezing by vitrifying. So, the
  operational question becomes how close are we to vitrification of a kidney? What are the obstacles in the
  way of success? How much did it cost to get this far? How much will it cost to go the rest of the way for a
  kidney?" And Bob Ettinger's reply as quoted in `sci.cryonics::ktwATTCIal0J`, 1994-09-07: "Until whole
  kidneys have actually BEEN processed in the proposed way and proven viable,".
- Why not then: toxicity of cryoprotectant cocktails is combinatorial and poorly understood; heat transfer
  through a large organ during cooling and rewarming causes thermal stress cracking; uniform rapid rewarming
  was impossible until nanowarming (magnetic nanoparticles heated by RF, Bischof group, 2017 on).
- What changed: nanowarming; high-throughput toxicity assays; molecular dynamics of cryoprotectant mixtures
  (glass transition, ice nucleation suppression) on GPUs; perfusion machines that already keep human
  kidneys alive outside the body for days.
- A real crack: a coupled design loop: cocktail chemistry optimised against measured toxicity kinetics and
  simulated glass-forming ability; a thermo-mechanical FEM of the whole organ through the cooling and
  nanowarming cycle predicting cracking; a perfusion protocol computed to keep every voxel below its toxicity
  and stress budgets. The object is a protocol plus a banked pig kidney that functions after transplant. It
  works by the only measure that matters: creatinine clearance after months in the bank.
- What it opens: organ banks (matching instead of racing the clock), the end of transplant waiting lists as a
  logistics problem, banked tissue for regenerative medicine, and the first rigorous engineering of the
  cryonics question that the list was really asking.

## 26. The 30-neuron circuit, understood all the way down

The crustacean stomatogastric ganglion (STG): about 30 identified neurons, every connection mapped,
producing two rhythms. Eve Marder's lab showed that many very different parameter sets give the same rhythm
(degeneracy), and that the circuit stays robust across temperature. A full account of its parameter space
still does not exist.

- Source: `comp.ai.neural-nets::0xYm3Uz6N4UJ`, 1987-10-14 (William H. Calvin, neurobiologist): "we are taking
  collections of neurons called ganglia, such as the 30-cell crustacean stomatogastric ganglion, and getting
  to know each of their neurons as an individual, mapping the synaptic connections between neurons, and so
  beginning to understand how circuit properties emerge ... The lobster ganglion produces two entirely
  different rhythms".
- Why not then: each neuron has a dozen conductances, so the circuit has hundreds of parameters; mapping the
  set of parameters that produces a rhythm is a high-dimensional region-finding problem, and the 1990s could
  sample only small grids (Prinz's 2004 database had 20 million networks of three cells).
- What changed: GPUs integrate millions of conductance-based networks per hour; reachability and
  bifurcation-tracking tools can characterise regions rather than sample points; validated numerics can
  give guaranteed enclosures of periodic orbits.
- A real crack: a complete atlas of the STG model's parameter space: the region producing the pyloric
  rhythm, its topology (connected? how many components?), its boundaries as bifurcation surfaces, and its
  behaviour under temperature, with rigorous enclosures for the periodic orbits at sampled points. The
  object answers "is this circuit's robustness a property of a connected region, and how does
  neuromodulation move it". It works when predictions of which parameter perturbations crash the rhythm match
  dynamic-clamp experiments in a real crab ganglion.
- What it opens: a theory of degeneracy that applies to every nervous system; a method for asking the same
  question of larger connectomes once their single-cell parameters are measured.

