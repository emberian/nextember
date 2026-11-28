# 44 — Practitioners outside software saying what they cannot get (Claude, wave 2)

Status: complete (60 finds, ten most wanted, unmined seams). Sources are Usenet and mailing lists via Scry (`mailing_lists.messages`, cited as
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
  It works when its output on Swiss terrain reproduces the light-direction and generalisation choices
  of the hand sheets landform by landform, and when its generalisation is topologically consistent (no river
  crosses a ridge) by construction.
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

## 27. Low-energy defibrillation by steering spiral waves: control the heart's topology

Arthur Winfree showed that fibrillation is rotating spiral (in 3D, scroll) waves of excitation, organised
around topological defects (filaments), and that their existence depends on tissue size. Defibrillation today
is a brute-force shock that resets everything. The alternative is to unpin and annihilate the filaments with
small, well-timed, spatially patterned stimuli.

- Source: `sci.nonlinear::3131EF77.41C67EA6@colorado.edu`, 1996-02-26, "mathematical modelling of the heart":
  "one author to check up on is Arthur Winfree. He gave a fascinating talk at the recent SIAM conference on
  nonlinear systems on the topic of spreading activation models of the heart. I remember a couple of details
  -- one is that there is apparently a smallest heart size which will sustain fibrillation. A human heart is
  big enough, a mouse is too small, a dog is just big enough."
- Why not then: realistic 3D ventricular models with anisotropic fibres were supercomputer jobs per beat;
  filaments could not be imaged in a living heart; implantable electrodes delivered only one global shock.
- What changed: cardiac electrophysiology (openCARP, monodomain/bidomain) runs in real time on a GPU;
  optical mapping and (in experiments) optogenetic pacing let patterned stimulation be tested; low-energy
  anti-fibrillation pacing (Fenton, Luther 2011 in Nature) showed a 80-90% energy reduction in animals.
- A real crack: a patient-specific heart model from MRI fibre maps, a filament tracker that infers the
  current scroll-wave topology from a sparse set of electrodes (an inverse problem on the excitable medium),
  and a controller that plans a sequence of low-energy pulses that drive filaments to boundaries and
  annihilate them, with the plan checked in the model before it is delivered. The object is a defibrillation
  strategy as a control law on topology. It works in perfused animal hearts under optical mapping, when the
  filaments move where the plan says and the rhythm terminates at a fraction of shock energy.
- What it opens: painless implantable defibrillators; control of other excitable media (brain spreading
  depolarisation, Belousov-Zhabotinsky chemistry, cortical seizures).

## 28. Speaking bee: a robot that joins the colony's conversation

Von Frisch decoded the waggle dance; Adrian Wenner argued for decades that recruits use odour, not the dance.
A robot dancer (Michelsen, 1992) recruited bees, but only with odour added. The controversy and the dream
(a two-way interface to a superorganism) persist.

- Source: `sci.agriculture.beekeeping::950830072828619@beenet.com`, 1995-08-30, Adrian Wenner replying on the
  bee list: "No, from our perspective, the "robot bee" did not settle the issue". And `sci.bio.misc::
  dyanega-1412951225420001@catalpa.inhs.uiuc.edu`, 1995-12-14: "They've even gotten reasonable results using
  a robot "dancer", as long as some odors were added to it (since odor is pretty much ubiquitous in a natural
  situation, the bees don't respond quite properly without it".
- Why not then: you cannot steer a robot inside a dark hive using the cues bees use (vibration through the
  comb, airflow from wings, contact, odour), and you cannot track every bee to see whom the robot recruited.
- What changed: marker-based tracking of every bee in an observation hive over a season (BeesBook, Wario and
  Landgraf); laser-vibrometry of comb signals; micro-actuated robotic dancers (Landgraf's RoboBee recruited
  followers in 2018).
- A real crack: a complete model of the dance as a signal (waggle angle, duration, sound pulses at 280 Hz,
  comb vibration, odour, trophallaxis) learned from tracked colonies, a robot that produces each channel
  separately, and experiments that switch channels on and off with every follower tracked to its landing site.
  The object is a channel-by-channel dictionary of the dance and a robot that can send bees to an arbitrary
  coordinate. It works when the robot sends foragers to an unscented feeder in a direction no natural dancer
  has advertised.
- What it opens: precision pollination by request; the method for every animal communication system with a
  physical code (ant trails, cuttlefish skin, cetacean clicks, which the dolphin threads of the 1990s asked
  for: `alt.animals.dolphins::39AA4AAB.4CC20FFD@mic.ericsson.se`, 2000: "They may even be to fine for us ever
  to decode without a computer since we do not have e.g. the temporal resolution of a dolphin").

## 29. Synthetic torpor: inducing hibernation in a non-hibernator

Bears, ground squirrels and lemurs drop metabolism by 90% or more and wake without tissue damage. Humans
cannot. Space agencies want it for Mars transit, trauma medicine wants it for the golden hour, transplant
medicine for organs and patients.

- Source: `sci.life-extension::morphy.476.2E98DE3F@alumni.caltech.edu`, 1994-10-10, on Hayflick's *How And
  Why We Age*: "The suspended animation section basically examines hibernation and its impact on
  longevity(a positive impact). However, Hayflick points out that there's no known way to induce hibernation
  in humans."
- Why not then: the control circuit for torpor was unknown; hypothermia in non-hibernators causes arrhythmia
  and coagulopathy; no model connected the neural trigger to the whole-body physiology of a cooled human.
- What changed: hypothalamic "Q neurons" (2020, Takahashi and Hrvatin) whose activation induces torpor-like
  states in mice, ultrasound-induced torpor in rats (2023); genome comparisons of hibernators; whole-body
  physiology models (finding 12) that can include temperature dependence.
- A real crack: a temperature-dependent whole-body model (cardiac electrophysiology at 30 and 20 C,
  coagulation kinetics, renal function, metabolism) that predicts which interventions keep a cooled
  non-hibernator stable, combined with the neural trigger route; the first step is a pig held at reduced
  metabolism for days and recovered without injury. It works when the model's predicted failure modes (the
  arrhythmia threshold, the coagulation shift) appear where it said, and the intervention that it proposes
  prevents them.
- What it opens: Mars missions with smaller habitats; trauma care that buys hours; the physiology needed for
  any long human spaceflight Forward-style.

## 30. METAFONT's dream: one parametric description of every script

Knuth's METAFONT (1979) describes letters as programs with parameters (pen, weight, contrast, serif) so a
family is a function. Hermann Zapf's hz-program added optical micro-adjustment. Type designers never adopted
METAFONT because writing it was harder than drawing; variable fonts (OpenType 1.8) are interpolation, not
programs.

- Source: `comp.fonts::1993Dec24.155046.55055@ucl.ac.uk`, 1993-12-24, "Re: metafont editor": "well written
  METAFONT code is too flexible to be adequately generated by a screen-driven front end. Still, it would be a
  very nice starting point, wouldn't it, to have a visual package that saved native METAFONT code which could
  then be tweaked by hand. Dream on, Bassam." And `comp.text.tex::3AE21480.1B4CB0B0@x0.org`, 2001-04-21, on
  extending METAFONT to all of Unicode: "cyrilic component, greek component, chinese component(s?) ... (Yes, I
  live in a dream world :-) )".
- Why not then: writing a parametric program for a glyph from a drawing is program synthesis; for CJK it is
  tens of thousands of glyphs built from strokes and components.
- What changed: program synthesis from examples is practical; CJK glyphs decompose into stroke and component
  graphs (the Hanzi decomposition databases); differentiable vector rendering lets parameters be fitted to
  drawings.
- A real crack: a synthesiser that takes a drawn font and emits a METAFONT-like parametric program per glyph
  sharing a small set of global parameters (pen model, stroke contrast, terminal shapes), then a component
  grammar for Han characters so the whole CJK repertoire is generated from a few hundred stroke programs.
  The object is a meta-family: a few dozen parameters that produce every script coherently. It works when the
  programs reproduce the source font within a stated outline tolerance and then extrapolate to glyphs the
  designer never drew (a Cyrillic or Devanagari companion that a type designer accepts).
- What it opens: typefaces as programs again; optical sizes and micro-typography computed rather than drawn;
  revival of historical types from printed samples by inverse rendering.

## 31. Electronics from rocks: the minimum path from raw materials to a device with gain

A recurring thread: you can make resistors, capacitors, inductors and a galena diode at home, but what about
gain? It runs from crystal-set builders through home vacuum tubes to Jeri Ellsworth's and Sam Zeloof's garage
ICs. The serious version is a technology tree: the shortest bootstrapping path from ore and sand to
transistors, and then to the tools that make better transistors.

- Source: `sci.electronics::4bd35f61.20b6d@apollo.HP.COM`, 1990-07-26, "Has anyone made any homemade valves
  (tubes), semiconductors ...", quoting the original question: "You can make resistors out of pencil leads,
  capacitors and inductors are easy, headphones are possible (not easy) and you can use Galena ... for a
  diode, but what about things with GAIN. I can't be the only one who has these thoughts ..." Reply: "You
  aren't; you're following the footsteps of a long string of hobbyists ... Remember, the first point-contact
  transistors were made by hand in the lab." And 2008 (`sci.electronics.design::e865d013-f8a0-49a7-9b3a-
  e3f85a9c1d8b@c36g2000prc.googlegroups.com`): "it's a garage project of mine ... The goal is to build a few
  custom transistors. Perhaps a small circuit eventually."
- Why not then: every route (tubes need vacuum and getters; semiconductors need purity and doping control)
  hides a dozen sub-processes, each documented in a different era's literature, and nobody had assembled the
  dependency graph.
- What changed: TCAD process and device simulation is open (DEVSIM, Charon); the old literature is scanned;
  the same closure analysis as finding 10 applies.
- A real crack: a process graph from raw inputs (quartz sand, a vacuum pump you can make, salts) to working
  devices along three branches (vacuum tubes, point-contact germanium, a polysilicon thin-film transistor),
  each step simulated for yield and parameter spread, and the device models that result fed into a circuit
  simulator to show which computing machines each branch can support (a relay-free tube computer, a TFT logic
  family). The object is a costed tech tree with physics behind each edge. It works when one branch is
  physically walked and its devices measure as predicted.
- What it opens: an "electronics after collapse" or "electronics on Mars" plan that is checkable; the
  bridge from finding 10's self-replicating shop to its control system.

## 32. Ancient music performed from its own acoustics: the aulos, the enharmonic genus, the lost sound

About sixty fragments of ancient Greek music survive with notation. The diatonic pieces can be read; the
chromatic and enharmonic genera share notation, and the instruments (aulos double pipes with reeds, kithara)
survive only as fragments and depictions.

- Source: `sci.classics::3gnb3e$6fb@wally.uofport.edu`, 1995-02-01, "Ancient Greek Music": "A piece in
  perfect condition like the Epitaph of Seikilos can be performed melodically and rhythmically exactly the way
  the composer intended, although the pitch level might have been a step or so higher or lower. The only
  instances where there is any ambiguity in the pitch notation comes if the piece is written either in the
  chromatic genus or the enharmonic genus, for the notation for these two tunings is the same."
- Why not then: the aulos is a reed instrument whose pitch depends on bore, finger-hole placement, reed and
  breath; recovering what a surviving bone or bronze aulos (Pydna, Megara, Louvre) actually played needs a
  reed-bore physical model, and the theorists (Aristoxenus, Ptolemy) describe tunings in terms that must be
  reconciled with real instruments.
- What changed: micro-CT of surviving auloi gives exact bores; reed-bore physical modelling is standard in
  woodwind acoustics; Ptolemy's tetrachord catalogue can be enumerated.
- A real crack: simulate each surviving aulos from its CT bore under a range of reeds and fingerings, map the
  playable pitch sets, and intersect them with Aristoxenian and Ptolemaic genus definitions to decide which
  tunings each instrument could produce; then disambiguate chromatic and enharmonic readings of the fragments
  by playability on period instruments. The object is a set of reconstructions in which every pitch is
  justified by an instrument and a theorist. It works when 3D-printed replicas of the CT bores, played by a
  modern aulete, produce the simulated pitch sets.
- What it opens: the same method for any musical culture with surviving instruments and theory but lost
  practice (Sumerian lyres, Chinese bianzhong bells whose two-tone design is known from Zeng Hou Yi).

## 33. Circuit-exact emulation: a digital twin of one particular Minimoog, CS-80 or Fairchild

"Virtual analog" synthesisers and amp modellers approximate the sound of classic circuits. Musicians argue
endlessly about whether they get it right. The ambitious version is a twin of a specific unit: its schematic,
its measured component values and tolerances, its transistor mismatches, its temperature drift, solved as the
circuit it is.

- Source: `rec.music.makers.synth::1066148886.94971.0@dyke.uk.clara.net`, 2003-10-14, "CS80 - softsynth":
  "that *is* precisely what the programmers are trying to do. The idea is to look at the waveform of a
  classic synth and emulate it - not to produce any arbitrary 'square' wave. Listen to the saw of Oddity and
  then a saw from Moog Modular to hear the difference. Whether the programmers get it right is less clear."
- Why not then: real-time solution of a nonlinear circuit with dozens of transistors and diodes needs stiff
  implicit integration per sample; component parameters of a given unit were never measured.
- What changed: wave-digital-filter and nodal-DK methods solve nonlinear circuits in real time; GPU and SIMD
  make whole-instrument solution per sample feasible; automated in-circuit measurement can extract the
  parameters of a specific unit's parts.
- A real crack: a pipeline from schematic plus a measurement session on a physical unit (sweep inputs, record
  internal test points) to a real-time solver of that exact circuit with fitted component values and
  temperature model. The object is "your Minimoog, number 10432" as a plugin. It works when the twin's output
  and the hardware's output, driven by the same control signals, agree sample-for-sample within a stated
  error, including oscillator drift over a warm-up.
- What it opens: preservation of every analogue instrument and studio device as an executable artefact;
  the same method for any analogue control electronics that must be replaced (old industrial controllers,
  aircraft avionics) without changing behaviour.

## 34. Earthquake control instead of prediction

A 1999 post after the Izmit earthquake asked the forbidden question: if prediction is impossible, why not
trigger the quake on our schedule? Induced seismicity from wastewater injection and reservoirs shows that
fluid pressure does trigger earthquakes. Whether stress can be released in small events rather than one big
one is an open and dangerous question.

- Source: `sci.geo.earthquakes::0wtvaC4J71sJ`, 1999-09-10, "Izmit Turkish quake ... WHY NOT CONTROL??": "HOW'S
  ABOUT EARTHQUAKE *CONTROL*, INSTEAD OF PREDICTION!!!???? It seems quite obvious to us all that this
  treacherous bastard is impossible to exactly predict, pinpointing the time and location. It seems, AGAIN,
  quite obvious, that the monster *will* strike though, as the plate underneath is moving in some direction,
  the land doesn't follow, and tectonic pressures build up. WHY NOT INDUCE THE QUAKE ?" The professional
  register (`sci.geo.earthquakes::21i1lCjjmDAJ`, 2006-06-18): those who think prediction is possible "are
  forced to confront a long and dreary history of failure."
- Why not then: rate-and-state friction on a real fault with heterogeneous stress was not simulated at scale;
  the stress field at depth is unobserved; a mistake kills people.
- What changed: 3D dynamic-rupture and earthquake-cycle simulations on GPUs (SeisSol); dense geodesy and
  fibre-optic seismology (DAS) observe fault slip; the Rangely, Colorado experiment (1969-73) turned
  earthquakes on and off by injection; enhanced-geothermal operators now manage induced seismicity with
  traffic-light protocols.
- A real crack: begin where the stakes are small and the physics is the same: a well-instrumented geothermal
  reservoir or laboratory fault. Build a data-assimilating earthquake-cycle model of it; design injection
  schedules that the model says keep event magnitudes below a bound while releasing stress; run the schedule
  and compare the observed magnitude-frequency distribution with the prediction. The object is a controller
  for a fault, first in the lab and a reservoir. It works when observed largest events stay under the
  model's bound across a campaign.
- What it opens: safe geothermal energy at scale (the real near-term prize), and a quantitative answer to
  whether controlled release on plate-boundary faults is ever possible.

## 35. The whole minimal cell, every molecule, from genome to division

A 1994 alife thread laid out the programme exactly: skip the zygote, take Mycoplasma, a few hundred genes,
and simulate everything. Karr and Covert's 2012 whole-cell M. genitalium model and Luthey-Schulten's 2022
JCVI-syn3A minimal-cell simulation are partial realisations (ODE and stochastic modules, a coarse spatial
model). No one has a model that starts from the genome sequence and the measured parts and divides.

- Source: `comp.ai.alife::Iah3dfLBjSgJ`, 1994-07-30, "Modelling Zygotes": "Why not start with E. coli or even
  simpler an organism that imports all amino acids, sugars, nucleotides etc. like mycoplasma? ... there would
  still be several hundred genes and gene products to be simulated. Question is, on what level of detail
  should the simulation be run ? Molecular dynamics for every molecule is a dream today, however one could
  study the interaction of all the molecules with one another and plug the results in rate constants ... I
  have read about a project called CYBERCELL at Santa Fe institute."
- Why not then: kinetic parameters for hundreds of enzymes unmeasured; no structure for most proteins; MD of
  a cell (about 10^10 atoms for syn3A including water) was beyond any machine.
- What changed: JCVI-syn3A exists (473 genes, every one knowable); AlphaFold-class structures for every
  protein; cryo-electron tomography images whole syn3A cells at near-molecular resolution; coarse-grained
  Martini models of a whole minimal cell were built (Stevens et al. 2023); exascale GPU machines.
- A real crack: a multiscale model where the coarse-grained physical cell (membrane, chromosome, ribosomes,
  metabolite pools) is coupled to stochastic reaction kinetics whose rates are computed or fitted, with
  each parameter tied to a measurement or a calculation, running a full cell cycle including chromosome
  replication and division. The object is a computational syn3A that grows and divides. It works when its
  doubling time, metabolite pools, proteome and the cryo-ET spatial organisation match measurements, and when
  it predicts the growth phenotype of gene knockouts it was not fitted on.
- What it opens: the first organism whose behaviour is derivable; designed minimal cells for
  biomanufacturing; the substrate for testing origin-of-life hypotheses by subtraction.

## 36. Extinct animals as running simulations: sauropod necks, hearts, gaits and blood pressure

Can a Brachiosaurus raise its head without fainting? What heart does that need? Could Myhrvold's sauropod
tail crack like a whip? Paleontology forums argued these by analogy; musculoskeletal simulation has begun
answering parts (Hutchinson's T. rex running speed), but nobody has a whole physiological animal.

- Source: `sci.bio.paleontology::41eu2s$fnq@nic.cc.ruu.nl`, 1995-08-23: "Could sauropod really lift their
  necks (as they are portrayed so often) without dying of lack of blood (oxygen) in the brain? There are all
  kinds of answers about this. That they had more hearts then one in order to be able to do this (maybe "sub
  hearts" *in* the neck at different height?)". And `sci.bio.paleontology::longrich-2801952225110001@
  longrich.student.princeton.edu`, 1995-01-29: "sauropods could not hold thier heads upright for grazing
  because the blood pressure gradient would blow out capillaries and require a heart too big for the chest
  cavity."
- Why not then: soft tissue does not fossilise; musculoskeletal models need muscle attachment and mass
  estimates; cardiovascular models need vessel geometry; each piece was a separate subdiscipline.
- What changed: CT-scanned fossils; extant phylogenetic bracketing (birds and crocodiles) gives soft-tissue
  priors; trajectory optimisation finds feasible gaits for arbitrary skeletons; air-sac respiration is modelled
  from birds; whole-body 1D haemodynamics is standard in human medicine.
- A real crack: a whole-animal model per taxon, skeleton from CT, muscles and air sacs from bracketing
  priors with explicit uncertainty, a 1D cardiovascular tree, a respiratory model, and a controller found by
  optimisation; then ask the questions as feasibility problems over the uncertainty set ("for what heart
  masses and neck postures is cerebral perfusion maintained?"). The object is a set of animals whose
  physiology is computed and whose uncertainty is carried through. It works when the same pipeline, given
  only the skeletons of living giraffes, ostriches and crocodiles, recovers their measured blood pressures,
  gaits and speeds.
- What it opens: palaeobiology as engineering; the design space of animals that physics allows (Forward-style
  biology for other gravities).

## 37. Instrument families by scaling law: Hutchins's violin octet and its successors

Carleen Hutchins and the Catgut Acoustical Society designed eight violins spanning the range, each scaled so
its main air and wood resonances sit where the violin's do relative to its strings. The idea is right and
general: an instrument family is a function of size with resonance placement as the invariant. It never
caught on, partly because the scaling was done by trial with a few instruments.

- Source: `rec.music.progressive::4w3FDgu3A08J`, 1998-02-06, quoting *Gravikords, Whirlies & Pyrophones*: "In
  1956, the composer Henry Brant approached the violin maker Dr. Carleen Hutchins with a question. He asked if
  it would be possible to create a family of bowed string instruments similar to the traditional quartet ...
  but with the characteristic singing tone of the violin in all instruments of the family." And
  `rec.music.early::EARLYM-L%94091416044120@AEARN.EDVZ.UNIVIE.AC.AT`, 1994-09-14: "Apparently, instrument
  makers tried the same thing in the 16th century but it never caught on".
- Why not then: scaling a violin is not geometric (wood stiffness and air cavity scale differently), so each
  octet member was designed by building and measuring.
- What changed: finding 3's differentiable violin solves the scaling as an optimisation: find the shape and
  graduation at each size that preserves the violin's normalised admittance curve.
- A real crack: compute an octet (and families no one has built, such as a bowed instrument an octave below
  the double bass with violin-like signature modes) from a single reference violin's measured response, then
  build two members. The object is a family whose acoustic similarity is designed in. It works when the
  built instruments' measured signature-mode positions relative to their open strings match the reference.
- What it opens: designed families for every instrument type (guitars, brass, percussion), and a quantitative
  answer to what "the same voice at another size" means.

## 38. The computational optician: diffraction-limited optics figured by closed-loop measurement and simulation

Amateur telescope makers figure mirrors by Foucault and Ronchi tests read by eye, a craft from *Amateur
Telescope Making* (1926). Professional optics moved to interferometry and computer-controlled polishing (and
Hubble showed what a wrong null test costs). The wish on the amateur lists was a computed bridge between the
two.

- Source: `sci.astro::jPylVMCbe7EJ`, 1992-12-10, "Mirror Testing": "How can I obtain quantitative readings of
  the shadows the test produces? Are there computer programs that can generate/predict Ronchi-grams for a
  given mirror?" And `sci.astro::P_ClcJ3xE54J`, 1993-07-09: "how would a speculum 72" mirror figured with the
  technology of the mid 19th century hold up against modern aluminized glass mirrors figured with current
  computer-controlled grinding & polishing techniques?"
- Why not then: polishing is a contact-mechanics and wear process (Preston's law with pitch-lap viscoelasticity)
  whose outcome per stroke pattern was predicted by experience; amateur test readings were qualitative.
- What changed: phone cameras and cheap lasers make quantitative Foucault and Bath interferometry possible
  (the DFTFringe community does this); polishing simulation with removal functions is standard in
  industry; small robot polishers are cheap.
- A real crack: a closed loop of measure (interferometric or quantitative Ronchi), simulate (removal function
  of the lap under a candidate stroke program), plan (stroke program that drives the surface to target), and
  execute (robot or guided human), extended to freeform and off-axis surfaces amateurs never attempt. The
  object is a workshop that produces off-axis paraboloids and Schmidt correctors at lambda/20. It works when
  the measured surface converges as the simulation predicted, stroke by stroke. As a side product, simulate
  the Leviathan of Parsonstown's speculum figure from Rosse's documented procedure and compare with his
  recorded observations.
- What it opens: precision optics as a home craft, which feeds finding 13's instruments and finding 1's
  metrology.

## 39. Etruscan granulation and the lost microjoining techniques of antiquity

Etruscan goldsmiths fused gold granules as small as about 0.14 mm in patterns ("looks like dust") with no
visible solder. The method was lost; Littledale's 1930s colloidal hard-soldering (copper salt plus glue,
reduced in firing) is a modern reinvention that may or may not be the ancient process.

- Source: `rec.crafts.metalworking::L0M7nDsvPL4J`, 1995-06-14, "Silver Granulation": "granulation iss probably
  one of the most difficult things in silversmithing or goldsmithing that one can do. There were virtually no
  records of the way it was done originally by the Etruscans in 600 B.C. so unless an Ancient Etruscan can be
  found, today it has come down to how it was thought it was done." And `rec.org.sca::6ur5fgHCpnoJ`,
  1994-12-22: "I associate the really fine granulation with pre-Roman work--Greek and Etruscan. Some of that
  goes to 1/300 th of an inch, and looks like dust."
- Why not then: the joint is a few microns of interdiffused copper-gold; reading what process made it needs
  sub-micron composition profiles of museum pieces and a diffusion model that maps a firing history to a
  profile.
- What changed: non-destructive micro-XRF and synchrotron mapping of jewellery; atom-probe and FIB sections
  on fragments; thermodynamic and diffusion databases for Au-Cu-Ag; the inverse-process framework of
  finding 8.
- A real crack: forward-model candidate processes (colloidal copper, eutectic fusion, chrysocolla flux,
  direct sintering) as diffusion and wetting simulations, predict each one's interface profile, and compare
  with measured profiles of excavated pieces; then reproduce the winning process and section the result. The
  object is an identified ancient process, with the evidence chain from artefact profile to firing history.
  It works when a modern piece made by the inferred process is indistinguishable from the ancient one under
  the same micro-analysis.
- What it opens: a general method for archaeometallurgy at the scale of joints and surfaces: Chinese
  bronze-casting moulds, mercury gilding, Moche electrochemical gilding, Damascene inlay.

## 40. An acoustic atlas of the world's tuning systems, measured from the instruments

Theory books describe gamelan, maqam, raga, Thai and Ugandan amadinda tunings with idealised numbers.
Measurements show each gamelan is tuned to itself, often matched to its own inharmonic partials.

- Source: `comp.music::6534@merlin.usc.edu`, 1989-11-17, "gamelan tunings", quoting: "There are no in-print
  trustworthy references to gamelan tunings ... Jaap Kunst's famous MUSIC IN JAVA (1930's) is untrustworthy:
  he rationalizes everything to a 1200-cent octave." And `rec.music.theory::a6kr7f$o74$1@thorium.cix.co.uk`,
  2002-03-12: gamelan metallophones "being tuned to each other's overtones, which are presumably _not_ related
  by small integers ... This is covered by Sethares. He went to Indonesia and measured some gamelan scales.
  The result was that they were close to some optimal scale".
- Why not then: measuring a tradition means recording every key of hundreds of ensembles, extracting partials,
  and relating scale to timbre; each study was one ethnomusicologist with a strobe tuner.
- What changed: ethnographic sound archives are digitised (the British Library, Smithsonian Folkways,
  Berlin Phonogramm-Archiv); partial tracking is automatic; Sethares's dissonance model can be fitted at scale.
- A real crack: an atlas in which each recorded instrument has measured partials per key, each ensemble a
  measured scale, and each tradition a distribution of scales, with the scale-timbre relation tested
  ensemble by ensemble (is this gamelan's pelog a dissonance minimum for its own bronze?). The object is a
  measured, queryable map of human tuning practice. It works as a scientific instrument when it reproduces
  known results (Javanese octave stretching, Ugandan equipentatonic amadinda) and finds ensembles that break
  them.
- What it opens: input to finding 4's timbre compiler; a test of claims about universals in music
  perception with real data instead of Western idealisations.

## 41. Fermentation from the genome up: predicting a beer's flavour from yeast, wort and schedule

Brewers control flavour by recipe, pitch rate and temperature. Charlie Papazian's widely read guide said of
overpitching's "yeast bite": "Scientific explanations have not been found." A homebrewer wrote a nonlinear
three-variable model in 1994. The real model is a genome-scale metabolic network with ester and fusel
pathways coupled to growth, temperature and CO2 stripping.

- Source: `rec.crafts.brewing::OhESAtxGetMJ`, 1994-08-27, "Overpitching, yeast bite, and nonlinear
  equations": "Our grand leader, Charlie Papazian says "There is a subtle flavor called 'yeast bite'
  associated with overpitching. Scientific explanations have not been found." I humbly submit this little
  argument on the cause and effect of overpitching and yeast bite. My model has three variables... s for
  sugar, a for alcohol, and y for yeast."
- Why not then: yeast genome-scale models arrived in 2003 (iFF708) and could not predict secondary
  metabolites; flavour-active compounds are at ppm levels and depend on strain-specific regulation.
- What changed: thousands of sequenced brewing strains (Gallone et al. 2016); dynamic flux-balance models;
  cheap GC-MS for esters and fusels; the sensory thresholds of the main compounds are tabulated.
- A real crack: a dynamic, strain-specific metabolic model of fermentation that predicts the time course
  of sugars, ethanol, isoamyl acetate, ethyl hexanoate, diacetyl and fusel alcohols from wort composition,
  pitch rate, oxygen and temperature profile; inverted to design schedules for target profiles. The object
  is a flavour compiler for fermentation. It works when predicted GC-MS profiles of brews it was not fitted
  on match the measured ones.
- What it opens: designed strains and schedules for wine, sake, cacao and coffee fermentation; the same
  model class for industrial biomanufacturing where by-products matter.

## 42. Palaeolithic sea crossings computed: was the voyage possible, and how?

Homo sapiens reached Sahul (Australia) by at least 50,000 years ago and the Ryukyus about 30,000 years ago,
crossing straits against strong currents. Experimental voyages (Kaifu's 2019 dugout crossing from Taiwan to
Yonaguni) test single scenarios.

- Source: `sci.archaeology::103l6lu$3unkd$1@dont-email.me`, 2025-06-27, "Scientists Retrace 30,000-Year-Old Sea
  Voyage in a Hollowed-Out Log": "After calculating that crossing the Kuroshio would require a speed of at
  least two nautical miles per hour, Dr. Kaifu searched for heavier materials. A large Japanese cedar was
  felled and carved using stone axes modeled after tools from about 28,000 B.C. "The idea was to replicate
  the canoe-building methods that prehistoric seafarers may have used,"". Earlier on the same list
  (`sci.archaeology::_1NVYjIzaL4J`, 1998-10-23), the experimental-voyage tradition: Hokule'a, Tai Ki,
  St Brendan.
- Why not then: palaeo-ocean currents and sea levels for a given millennium were unknown; craft
  hydrodynamics and human endurance were guesses; one physical voyage is one sample.
- What changed: palaeoclimate model runs give ocean circulation at glacial maxima; drift and paddling
  simulation over those fields is cheap at millions of runs (Bird et al. 2019 did this for Sahul); craft
  performance can be measured from replicas.
- A real crack: a computed feasibility atlas: for each candidate crossing and epoch, the probability of
  success as a function of craft (raft, dugout, reed), crew size, departure season and navigation strategy,
  with the ocean model's uncertainty carried. The object tells archaeologists which crossings required
  planning (deliberate, provisioned, sighted) versus accident. It works when its predicted success rates for
  the experimental voyages match what happened to them.
- What it opens: the same machinery for Polynesian settlement order, the Norse, and the Lapita expansion;
  a quantitative history of human seafaring capability.

## 43. Construction archaeology as a planning problem: how the Great Pyramid and Brunelleschi's dome were built

Every few years a new ramp theory for the Great Pyramid appears (Houdin's internal spiral ramp, 2007, with
a 3D simulation). Brunelleschi raised the Florence dome without centering by a herringbone brick method
still argued over. These are planning problems with physics: logistics, structural stability during
construction, and labour.

- Source: `sci.archaeology::1177009849.307928.82840@o5g2000hsb.googlegroups.com`, 2007-04-19, "New Ramp
  Theory For Great Pyramid": "3-D simulation of proposed spiral ramp system. <http://khufu.3ds.com/
  introduction/>". And on buttresses and thrust (`sci.engr.civil::44ca1h$1qd@s02.pavilion.co.uk`,
  1995-09-27): "Some cases exist of flying butresseses ... where they were added to the building after it was
  built and the outward movement of the walls was noticed."
- Why not then: each theory was argued from plausibility; checking one means simulating thousands of
  blocks' logistics with period technology and the structure's stability at every intermediate state.
- What changed: discrete-element simulation of masonry (every block, contact friction) runs on GPUs; muon
  tomography (ScanPyramids, 2017 and 2023) gives internal voids; Wadi al-Jarf papyri (Merer's diary) give
  actual logistics data; scheduling solvers handle million-task plans.
- A real crack: a construction simulator in which each theory is a plan (ramps, levers, sledges on wetted
  sand, crew sizes, block delivery from the quarry), evaluated for duration, labour and stability of each
  intermediate state, and constrained by the muon voids and the papyri. The object is a ranked set of
  construction plans with their physics, for the pyramid, the dome (with herringbone courses as a stability
  mechanism checked block by block) and the Gothic choirs that collapsed (Beauvais 1284). It works when the
  simulator predicts the known failures (Beauvais, the Meidum pyramid collapse) from their documented
  geometry and sequence.
- What it opens: construction history as a computed science; the same tools for planning construction on
  the Moon with regolith blocks.

## 44. FeMoco solved classically: the nitrogenase cofactor's electronic structure without a quantum computer

The iron-molybdenum cofactor of nitrogenase reduces N2 at room temperature; Haber-Bosch needs 400 C and 200
bar and burns about one percent of world energy. FeMoco's electronic structure is the standard example given
for why chemistry needs quantum computers. Matter-modelling practitioners call it one of the hardest problems
in quantum chemistry.

- Source: mattermodeling.stackexchange answer 9643, 2022-09-08: open-shell singlets "arise (for example) in
  studies of one of the most difficult problems in all of quantum chemistry, which is to accurately study the
  electronic structure of FeMoco (arguably the most complicated enzyme known)". And answer 9503, 2022-08-09
  (https://mattermodeling.stackexchange.com/questions/9495#answer-9503): "the most I ever used in FCIQMC was 130
  billion determinants for a (54e,54o) calculation on FeMoco but I never published it ... The calculation with
  about 130 billion determinants gave an energy of about -13482.174 Hartree which is 2-3 mH higher than with
  FCIQMC-PT2".
- Why not then: the active space grows combinatorially; reaching chemical accuracy (1.6 mH) across the whole
  catalytic cycle (E0 to E4 states, N2 binding, the belt sulphur question) needs many such calculations, each a
  supercomputer allocation.
- What changed: GPU DMRG and selected-CI codes; tensor-network methods with better orbital ordering; the
  Reiher and Li active-space Hamiltonians are public; agent swarms can run, cross-check and extrapolate
  hundreds of variants.
- A real crack: converged, cross-validated energies (DMRG, SHCI, FCIQMC, AFQMC agreeing within stated error
  bars) for the Reiher and Li Hamiltonians, then the full set of intermediates along the proposed catalytic
  cycles, producing the first quantitatively trustworthy mechanism. The object is a public benchmark table
  with error bars and a mechanism. It works when independent methods agree within their stated errors and the
  computed spectroscopic signatures (Mossbauer, EPR g-values) match experiment for the resting state.
- What it opens: a design target for a room-temperature ammonia catalyst; a precise statement of what
  quantum computers would have to beat; the same pipeline for the oxygen-evolving complex of photosystem II.

## 45. Read the unexcavated library: the Villa of the Papyri without digging it up

The Villa of the Papyri at Herculaneum yielded about 1,800 carbonised scrolls in the 18th century; the
Vesuvius Challenge (2023-24) showed that virtual unwrapping by CT and machine learning can read them. Most of
the villa, and possibly a Latin library, is still under 20 metres of volcanic rock and a modern town.

- Source: `alt.religion.asatru::1108743432.545595.32450@o13g2000cwo.googlegroups.com`, 2005-02-18, "Millionaire
  to fund dig for lost Roman library" (quoting press): "The villa is regarded as one of the most important
  unexcavated sites in Italy. Previous exploratory digs unearthed 1,800 charred manuscripts, many of them
  unknown or known only through references in other works. The scrolls were in crates and it appears that
  slaves were removing them from the libraries when they were inundated with ash from the eruption." And
  `sci.archaeology::6lgN28Q5PNoJ`, 1997-10-07: "Most of Herculaneum is unexcavated because it is under a modern
  city."
- Why not then: excavation destroys papyri on exposure (humidity, handling) and is politically and
  structurally blocked; reading even excavated scrolls was impossible before 2023.
- What changed: muon tomography maps voids in rock; borehole and robotic micro-excavation exist in mining
  and nuclear decommissioning; lab CT reads ink in carbonised scrolls; the Vesuvius pipeline is open source.
- A real crack: map the buried villa by muon and seismic imaging, locate rooms and voids, then a robotic
  micro-tunnelling system that reaches a room, encapsulates scrolls in situ in controlled atmosphere, and
  scans them by portable CT without unrolling; reading by the Vesuvius pipeline. The object is text from a
  library no one has seen since 79 AD. It works when the first recovered scroll yields readable Greek or Latin.
- What it opens: the lost works of antiquity (Epicurean, possibly Ennius or Livy); the same robotic
  conservation for other sealed sites (the tomb of Qin Shi Huang, which China will not open).

## 46. The Dead Sea Scrolls and the Cairo Genizah as one global jigsaw: ink, skin DNA and text together

Tens of thousands of fragments from Qumran and some 400,000 from the Cairo Genizah sit in collections
scattered across continents. Joining them by hand took the 20th century. DNA of the parchment (Anava et al.
2020) and ink chemistry add constraints that text matching alone lacks.

- Source: `rec.games.frp.gurps::-MlN2ySD_WsJ`, 1998-05-13: "the reason the Scrolls have been so slow coming to
  light is simply that what remains is mainly in jumbled fragments. Rest has been published. World's largest
  jigsaw puzzle to put the rest together." The Genizah as discovered (`comp.misc::5v74lq$su2@winter.news.erols.
  com`, 1997-09-10): "the Cairo genizah (a dry attic where unusable scrolls and books were put and then, as it
  happens, forgotten."
- Why not then: fragments are in dozens of institutions; physical joins need the pieces side by side; the
  combinatorics of 400,000 fragments defeats manual comparison.
- What changed: the Friedberg Genizah Project and Leon Levy Dead Sea Scrolls Digital Library have imaged
  nearly everything multispectrally; parchment species and herd DNA can be sequenced from tiny samples;
  handwriting embeddings identify scribes; language models trained on Hebrew and Aramaic can propose
  continuations across a gap.
- A real crack: a joint-inference engine over every fragment: edge shape, physical damage pattern continuity
  across layers, hand, ink, parchment DNA where sampled, ruling and margin geometry, and textual continuity
  under a language model, solved as a global assignment. The object is a virtual reconstruction of the
  manuscripts each collection holds pieces of. It works when proposed joins are confirmed by bringing the
  physical fragments together, and when reconstructed texts match known parallel witnesses.
- What it opens: a method for every fragmented archive (Egyptian papyri in Oxyrhynchus boxes, Tocharian
  manuscripts in Berlin, the Dunhuang library).

## 47. Bulk metallic glass from aluminium: designing a glass that the TTT curve forbids

Bulk metallic glasses (Zr-based Vitreloy, 1993) are amorphous metals with near-theoretical strength and no
grain boundaries. The long-wanted prize is a bulk amorphous aluminium alloy; Al-based glasses exist only as
ribbons and thin sections because crystallisation is too fast.

- Source: `sci.engr.metallurgy::E3hUrWuJmNUJ`, 2002-12-23, "Amorphous Alloys Made in Bulk": "It seems to work by
  alloying the bejeezus out of the base metal (6-8 constituent solid solutions) so that the nose of the TTT
  curve is pushed so far right that normal cooling misses the crystallization start point. I think they have
  alloys worked out based on Zr, but the holy grail that the military is interested in is amorph Al."
- Why not then: glass-forming ability was found by alloy trial with empirical rules; the composition space of
  six to eight elements is astronomically large; nucleation rates were not computable.
- What changed: machine-learned interatomic potentials let molecular dynamics estimate critical cooling rates;
  CALPHAD gives liquidus and competing phases; combinatorial sputtering makes thousands of compositions per
  wafer, measured by high-throughput XRD (Ren et al. 2018 closed such a loop for other systems).
- A real crack: an active-learning loop over Al-rich compositions: MD-estimated nucleation barriers and
  CALPHAD competing-phase energies propose compositions, combinatorial libraries test them, the model updates.
  The object is a castable amorphous aluminium alloy with a critical thickness of millimetres. It works when a
  cast rod of the predicted composition is X-ray amorphous at the predicted diameter.
- What it opens: metallic glasses as lightweight structural materials; a general inverse-design method for
  kinetically stabilised materials (glasses, quasicrystals, high-entropy alloys).

## 48. Methane to methanol in one step at mild conditions

Methane monooxygenase enzymes oxidise methane to methanol at ambient temperature. Industry goes through
syngas at high temperature. Direct partial oxidation stalls at low yield because methanol oxidises faster than
methane does.

- Source: `sci.engr.chem::1fghBdeF1bwJ`, "DIRECT conversion of Natural Gas to Methanol": "There are two chemists
  at the University of Minnesota working on direct conversion of methane to methanol. But it definately
  requires a catalyst ... The conventional route is via synthesis gas (CH4 + H2O --> CO + 3H2), which requires a
  catalyst and quite a bit of energy ... I would take this eastern European claim with a great deal of salt."
  An earlier reply in the same list (`sci.engr.chem::3abunm$kan@pipe1.pipeline.com`) called a methane-to-methanol
  shortcut "one of the many examples of a chemical version of a perpetual motion machine" (true of the CO2 plus
  water version asked about, not of partial oxidation).
- Why not then: the copper active site of particulate MMO was disputed for decades; selectivity is a kinetic
  problem (protect methanol after it forms); computed heterogeneous catalysis was crude.
- What changed: pMMO's copper site resolved by cryo-EM and spectroscopy (2019-2022); copper-zeolite stepwise
  conversion works; microkinetic modelling on DFT energetics; high-throughput catalyst synthesis.
- A real crack: a computed reaction network for candidate Cu and Fe sites in zeolites and MOFs (activation,
  C-H abstraction, methanol release, overoxidation), microkinetic models that predict selectivity-conversion
  curves, and a design loop over site and pore environment, ending in a continuous catalytic process. It works
  when the synthesised catalyst's measured selectivity-conversion curve matches the prediction.
- What it opens: flared and stranded gas turned into liquid fuel at the wellhead; the same method for the
  other famous C-H activations.

## 49. The Mohole, finished: drill through the crust to the mantle

Project Mohole (1958-66) was the first big-science project in Earth science, cancelled for cost and politics.
Japan's Chikyu was built partly to finish the job and has not reached the Moho. No one has sampled in-situ
mantle.

- Source: `sci.geo.geology::0YVfwXy7UXIJ`, 1993-06-05, "Earth and Sky": "Scientists have been wanting to drill
  down to it since the late 1950s. That's when oceanographers conceived of "Mohole" -- a big-science project
  aimed at drilling straight through the ocean crust. This project was short-lived. It turned out to cost too
  much -- and there were political problems ... So no one has drilled through to the Moho to this day". The
  engineering question (`rec.models.rockets::QIDlWZR0e40J`, 1997-09-25): "I wondered how exactly they'd keep
  from melting their drill bits ... or for that matter keep the borehole from collapsing due to the combination
  of heat softening and pressure".
- Why not then: at 6 km of rock under 4 km of water temperatures pass 250 C; drill-string dynamics, bit wear and
  borehole stability were beyond tools; each attempt costs on the order of a billion dollars.
- What changed: superhot-rock geothermal drilling programmes (millimetre-wave ablation, hot-rock PDC bits);
  downhole electronics rated past 300 C; simulation of drill-string dynamics and borehole mechanics.
- A real crack: a full drilling simulation (string dynamics, bit-rock interaction at temperature, borehole
  stability, mud thermal management) used to pick the thinnest crust (the Atlantis Massif or a Pacific site)
  and to choose rotary versus ablation; then a campaign. The object is a mantle sample from below the Moho. It
  works when the hole reaches the seismic Moho at the planned depth.
- What it opens: mantle composition measured rather than inferred; superhot geothermal energy anywhere;
  drilling on other worlds (Europa's ice shell is the analogue).

## 50. The piano as one coupled machine: tune each instrument from its own physics

Piano tuners stretch octaves to fit string inharmonicity; electronic tuning devices (Reyburn CyberTuner) fit a
stretch curve from a few measured notes. Gabriel Weinreich showed that the unison strings of a note couple
through the bridge and soundboard, which is why a slightly detuned unison sustains longer. Nobody tunes a piano
from a model of that whole coupled system.

- Source: `rec.music.makers.piano::taWMJmtBk4IJ`, 2003-12-11: "many machine assisted tunings fail in this
  regard because computer programs can measure precision but not musicality ... Google "The Weinriech Effect".
  His theory predicts that two strings can sustain longer than one string, if they are tuned to different
  natural frequencies but are constrained by their coupling to the soundboard". And `rec.music.makers.piano::
  QymvHYZ1AEYJ`, 2001-08-29: "programs sometimes are less accurate, because the reality of a given piano might
  not match up to it's theoretical stretch curves."
- Why not then: the model needs every string's stiffness and the soundboard's modal impedance at every
  bridge point; tuning by model needs an optimiser with a perceptual objective (beat rates, sustain, partial
  coincidence across the compass).
- What changed: a phone records every partial of every note in minutes; soundboard admittance can be
  measured by tap and microphone; physical piano synthesis (Bank, Chabassier's full piano model) is real-time.
- A real crack: measure a specific piano, fit a coupled string-bridge-soundboard model, then compute the
  tuning (per-string, including deliberate unison detunings) that optimises stated objectives: beat-rate
  progressions of chosen intervals, unison sustain via the Weinreich mechanism, octave partial matches chosen
  register by register. The object is a tuning plan for one instrument derived from its physics. It works when
  measured beat rates and decay times after tuning match the plan's predictions.
- What it opens: voicing and regulation by model; physical twins of historical pianos (Graf, Erard) from
  measurement; finding 4's tuning engine on an acoustic instrument.

## 51. Zadeh's bargain repealed: stability and robustness for adaptive and learned controllers near oscillation

In 1995 a control theorist reported that he and Zadeh had agreed fuzzy control is reasonable only for systems
far from oscillation that need no precision, and that the same held for adaptive and neural controllers.
Learned controllers are now everywhere and the theorem he expected not to see "for a long time" is still
mostly missing for the hard cases.

- Source: `sci.engr.control::3mn516$d5v@newra.src.umd.edu`, 1995-04-14, David L. Elliott (Institute for
  Systems Research, Maryland): "There is no general theory for either Item 2 or Item 3 [stability and
  robustness] at this time, either from nonlinear-system theory or fuzzy theory, and I don't expect one for a
  long time. For some special class of fuzzy controllers, probably stability and robustness could be
  established by some hard work. Zadeh and I after a long dialog agreed that fuzzy control is reasonable for
  system which are (a) far from oscillatory (passive) and (b) don't require precision control. The same
  comments apply to adaptive and neural controllers, IMHO."
- Why not then: a learned controller is a high-dimensional nonlinear map; Lyapunov functions for it had to be
  found by hand; the verification tools for neural networks did not exist.
- What changed: sum-of-squares programming, neural Lyapunov function synthesis with SMT or branch-and-bound
  verification (alpha-beta-CROWN), reachability for neural feedback loops, and validated integration.
- A real crack: Elliott's "hard work" done at scale on exactly the excluded class: lightly damped, oscillatory
  plants needing precision (flexible structures, legged locomotion limit cycles, power-electronics converters,
  the bow-string system). For each, a learned controller together with a machine-checked certificate (region
  of attraction, robustness margin to stated parameter variations). The object is a library of controllers that
  carry proofs on plants that matter. It works when hardware runs inside the certified region and the
  certificate's margins match measured disturbance rejection.
- What it opens: the end of the trade between performance and assurance in control; the robot that can be
  trusted near people because its controller came with its proof.

## 52. An amateur aperture-synthesis array the size of a continent

Amateur radio astronomers build dishes to detect the 1420 MHz hydrogen line. Professional VLBI links dishes
across the planet with atomic clocks and correlates recordings. Cheap SDRs, GPS-disciplined oscillators and the
internet make a citizen array possible; the hard parts are calibration and correlation of heterogeneous,
badly characterised stations.

- Source: `sci.astro::4eDdIumWwgMJ`, 1997-07-14, "radio astronomers?": "build your first radiometer as I did
  by following the Sky and Telescope article march 94 p91 ... Also the detection of neutral hydrogen line width
  with an amateur radio telescope ... If you want to be more adventurous then a simple dipole then get yourself
  at least a 3m dish (2 dishes for an interferometer) for 1420.5 and 1425.5 Mhz H1 detection."
- Why not then: an interferometer needs phase-stable timing (nanoseconds), recorded baseband at high rate,
  and a correlator; amateur stations had none of these.
- What changed: GPS-disciplined oscillators cost tens of dollars, SDRs record baseband, GPU correlators (the
  CASPER and DiFX software lineage) run on a desktop; self-calibration and closure-phase methods handle unknown
  station gains.
- A real crack: hundreds of amateur dishes with GPSDOs streaming to a cloud GPU correlator, each station's
  instrumental response solved jointly by self-calibration, producing H I maps of the Milky Way and pulsar
  timing. The object is a working synthesis array whose resolution is set by intercontinental baselines. It works
  when it recovers the known H I rotation curve and resolves a bright compact source to the predicted size.
- What it opens: a global sensor network for transients (fast radio bursts); the same correlation-of-
  strangers architecture for seismic, infrasound and geomagnetic amateur networks.

## 53. The machine tool as a self-measuring object: geometric and thermal error twins

Moore's measuring machine held 0.6 micrometres over its envelope by mechanical perfection. Modern CMMs and
machine tools store error maps. The ambitious version: every machine continuously identifies its own
geometric, thermal and dynamic errors from built-in measurements, and its accuracy becomes a computed,
certified quantity.

- Source: `rec.crafts.metalworking::LkWgfoH2LHYJ`, 1996-01-18, "Accurate measurement (0.001mm accuracy)":
  "Coordinate Measuring Machine (CMMs) makers typically calibrate each machine and store the machine errors in
  computer memory. When parts are measured, the computer corrects the measurements by subtracting this machine
  error value. This might be a possibility, but depending on what types of errors are built into the machine,
  the software can get very complicated ... A temperature change of 1.0C would change the length of the lead
  screw by 0.005mm".
- Why not then: 21 geometric error functions of a 3-axis machine plus thermal drift fields need laser
  trackers and days of measurement; models were per-machine and static.
- What changed: cheap embedded temperature arrays, capacitive and interferometric sensors; FEM thermal
  models run in real time; ball-bar and self-calibration methods (reversal, closure) identify errors without
  external standards.
- A real crack: a machine with a live error twin: kinematic error model, thermal FEM driven by embedded
  sensors, periodic self-calibration by reversal and closure artefacts it carries, and a running uncertainty
  budget attached to every part it cuts. The object is a hobby-scale mill that cuts to micrometres because it
  knows its errors, with the uncertainty statement as output. It works when parts measured on an independent
  CMM fall within their stated uncertainties.
- What it opens: finding 1's self-originated precision made continuous; cheap machines doing precision work,
  which finding 10's self-replicating shop needs.

## 54. The Voynich manuscript as a generative object

A 15th-century illustrated codex in an unknown script, carbon-dated to 1404-1438. Every decipherment claim
fails. The question that can be answered: what process could have produced text with its statistics (low
second-order entropy, rigid word structure, line-position effects, Currier's two "languages").

- Source: `sci.archaeology::6ZNOgt5a4b4J`, 1991-11-13, "The Voynich Manuscript": "It is a 232-page illuminated
  manuscript written in a cipher that has never been cracked." John Baez's 1992 bibliography circulated on
  Usenet (`alt.horror.cthulhu::1992Oct26.044559.25037@galois.mit.edu`) compiled from "members of the Voynich
  mailing list".
- Why not then: candidate generators (natural language in an unknown script, verbose ciphers, Cardan grilles
  as Rugg proposed, glossolalia) were argued qualitatively; statistics were computed on inconsistent
  transcriptions.
- What changed: complete consistent transliterations (Takahashi, the ZL transliteration); probabilistic
  programming can fit each candidate generator; multispectral images of the vellum.
- A real crack: a family of explicit generative models, each a program (a language with a given morphology
  under a verbose cipher; a table-and-grille procedure with period tools; a constrained-improvisation model of
  a scribe), each fitted to the corpus, with posterior predictive comparisons on held statistics (line-initial
  effects, word-length distributions, section-specific vocabularies). This is a find about measurement, so
  that is the point. The object is a ranked set of mechanisms. It works when the best mechanism generates text
  whose full statistical profile matches the manuscript's, page section by section.
- What it opens: a method for any "is this a language?" question (Rohonc Codex, Codex Seraphinianus as a
  known-fake control, proto-writing sign systems).

## 55. Continuous semi-solid metal forming: casting with the microstructure of forging

Semi-solid metal processing (rheocasting, thixoforming) shapes alloys as a slurry of globular solid in liquid,
giving forged-quality microstructures at casting cost. Practitioners named the goal: a continuous process.

- Source: `sci.engr.metallurgy::hkjSfKrG340J`, 2003-08-29, "liquid mixing", from an M.Sc. who built a lab
  rheocasting rig: "We're simply trying to agitate a crystallizing aluminum melt in a new way, to replicate the
  conditions that suppress dendritic growth in classicial rheocasting approaches like mechanical stirring. The
  holy grail of the field is to devise a continuous SSM process, and I really think this project is going in
  that direction...but it needs a shot of adrenaline into the heart, or perhaps 3."
- Why not then: slurry rheology is thixotropic and depends on the solid fraction and morphology history;
  dendrite suppression by mixing was understood only empirically; process windows were found by trial.
- What changed: phase-field solidification under flow on GPUs; rheology models fitted from in-situ X-ray
  imaging of semi-solid alloys at synchrotrons; additive and continuous casting machines with fine thermal
  control.
- A real crack: a coupled flow-solidification model predicting globule size and solid fraction from mixing
  geometry and cooling, used to design a continuous mixer-caster, built and run. The object is a continuous
  semi-solid line producing billet with predicted microstructure. It works when sectioned billet shows the
  predicted globule size distribution along its length.
- What it opens: forged-strength cast parts at low cost; the same microstructure-by-design for printed metals.

## 56. Designed surfaces that hold heat-transfer at its limit: stable dropwise condensation

Steam condensers run with filmwise condensation; a surface that keeps condensation dropwise would raise heat
transfer coefficients several-fold in every power plant and desalination unit. Coatings that do it degrade
within weeks.

- Source: `sci.engr.heat-vent-ac::qGAbc.25178$nr4.3089@twister.nyroc.rr.com`, 2004-04-03, "Supercritical
  Fossil Plants": "it discusses that the 'Holy Grail' of condenser performance is to develop surfaces for
  promoting stable 'drop-wise' condensation. No film against tube surface means heat transfer coefficients
  can be on the order of 3X to 8X better."
- Why not then: hydrophobic promoters (oils, thin polymers, noble metals) wear off or add thermal resistance;
  the nucleation-growth-coalescence-shedding cycle on textured surfaces was not modelled.
- What changed: lubricant-infused and rare-earth-oxide surfaces, molecular dynamics of wetting, lattice
  Boltzmann simulation of droplet populations on textured surfaces, accelerated durability testing.
- A real crack: a multiscale model from surface chemistry (contact angle hysteresis from MD) to droplet
  population dynamics (lattice Boltzmann on the texture) to condenser heat transfer, used to search surface
  chemistry and texture jointly for durability and performance; then condenser-tube trials. The object is a
  coating whose measured heat-transfer coefficient after a year matches the predicted one.
- What it opens: a few percent of world thermal power efficiency; anti-icing and water-harvesting surfaces from
  the same model.

## 57. A theory of decipherability: how much text does a script need before it can be read?

Epigraphers list conditions for decipherment (a large corpus, a known related language, a bilingual, cultural
context). Ventris read Linear B without a bilingual. Nobody can say, for a given corpus size and script type,
whether decipherment is possible at all, which decides whether Linear A, Indus or Rongorongo deserve the effort
of finding 5. This one is itself about measurement.

- Source: `sci.archaeology::bortiz-3107011436400001@dialup-64.154.146.67.dial1.austin1.level3.net`,
  2001-07-31, "epigraphy": "1. A large and well-published data base: there should be many texts, and most of
  these should encode complete sentences. 2. A known language which is encoded by the script, preferably
  reconstructed in phonology, grammar, and syntax ... 3. One or more bilingual texts". The reply
  (`sci.archaeology::9421101.0108010048.6260d59f@posting.google.com`): "Condition n3 is *not needed* ! See the
  historical example of Ventris' decipherment of Linear B".
- Why not then: there was no formal model of decipherment to compute limits from; the argument was by
  historical anecdote.
- What changed: the unicity-distance idea from cryptanalysis (Shannon, 1949) applies once a decipherment is a
  model with a hypothesis space; known scripts can be subsampled to simulate small corpora.
- A real crack: take deciphered scripts (Linear B, Ugaritic, Maya, Luwian hieroglyphs), subsample their
  corpora to the sizes of the undeciphered ones, and run finding 5's decipherment program on each, mapping
  recovery against corpus size, sign inventory size and prior strength. The object is a decipherability curve
  with the undeciphered scripts placed on it. It works when the curve's predictions for scripts deciphered
  after it was drawn hold.
- What it opens: an allocation rule for decades of scholarly effort; the same theory applies to animal
  communication corpora (finding 28).

## 58. The marble plan of Rome and the frescoes of Thera: reassembly of the large broken artefacts

The Forma Urbis Romae, a 3rd-century marble map of Rome 18 by 13 metres, survives as 1,186 fragments, about
ten percent of the whole; Stanford's project matched a few dozen new joins by computer. Akrotiri's wall
paintings fill storerooms in thousands of pieces; Princeton's 2008 system began matching them.

- Source: `sci.archaeology::vr2LBseHA-4J`, 2008-09-26, "'Virtual archaeologist' reconnects fragments of the
  Thera wall paintings": "Reconstructing an excavated fresco, mosaic or similar archaeological object is like
  solving a giant jigsaw puzzle, only far more difficult. The original object often has broken into thousands
  of tiny pieces -- many of which lack any distinctive color, pattern or texture and possess edges that have
  eroded over the centuries. As a result, the task of reassembling artifacts often requires a lot of human
  effort".
- Why not then: eroded edges defeat geometric matching alone; the missing ninety percent means most pieces
  have no neighbour; the scoring needs content priors (what a Roman street plan or a Minoan painting looks
  like).
- What changed: high-resolution 3D scans exist for the Forma Urbis; the marble's veining and the back-face
  tool marks give orientation and slab identity; the modern street plan and excavated building footprints give
  location priors; generative image models give content priors for frescoes.
- A real crack: a global placement solver over all fragments using slab identity (marble veining, thickness,
  back working), edge geometry, incised-line continuity and geographic priors from known Roman topography,
  placing pieces even without neighbours. The object is a map of Rome with each fragment placed and a stated
  probability. It works when proposed placements agree with new excavation findings of the buildings drawn.
- What it opens: shattered sculpture, stained glass windows destroyed in wars, and the Bamiyan Buddhas'
  fragments reassembled.

## 59. Parallel-kinematic machine tools from cheap parts, made accurate by calibration

Hexapod and parallel-link machines are stiff and simple mechanically but need heavy computation and
calibration; they never became the cheap small machine tool a 1999 poster imagined.

- Source: `rec.crafts.metalworking::P0VFB2ShALUJ`, 1999-09-08, "5 th axis machining": "A simple, numerically
  controlled gantry that can be mounted to a drill press would be a great aid ... I sure wish someone would
  release such a gantry. I'd hate to build one. But once, done, the computer calculations requried are so
  complex, and yet so easily handled by even an old laptop computer, that the device could, if priced right,
  utterly take over the market for small machine tools."
- Why not then: kinematic calibration of a parallel machine (dozens of geometric parameters) needed a laser
  tracker; forward kinematics was iterative; struts from cheap parts drift thermally.
- What changed: self-calibration from redundant sensors; real-time forward kinematics on a microcontroller;
  finding 53's error twins.
- A real crack: a hexapod or tripod machine of commodity linear actuators with redundant length sensing, an
  identified kinematic and thermal model, and closed-loop compensation, reaching stated accuracy over its
  workspace. The object is a five-axis machine at hobby cost with a measured accuracy map. It works when cut
  test artefacts measure within the predicted error.
- What it opens: five-axis machining for anyone; the cheap precision positioner that finding 18's STM and
  finding 38's polisher need.

## 60. Every voice in the archive: source separation and transcription of field recordings

Ethnographic and linguistic archives hold hundreds of thousands of hours of recordings, many of languages now
without speakers, most never transcribed: the "transcription bottleneck" of documentary linguistics. The
recordings overlap speakers, music and noise.

- Source: `comp.dsp::0e105072-e203-496e-b200-3bb106c26421@s50g2000hsb.googlegroups.com`, 2008-05-05,
  "Separation of speech from multiple speakers": "I would expect that slow convergence of ICA would be a
  problem because the acoustic environment (head orientation, etc) often changes pretty quickly." And on the
  limits of the field's sources, from linguistics (`sci.lang::ij0higcXLQUJ`, 1995-11-08): "As far as I know,
  no one since has done a comparable cross-linguistic study."
- Why not then: single-channel separation of overlapping speech was unsolved; recognisers needed hundreds of
  hours of transcribed speech per language.
- What changed: neural separation works on single-channel audio; multilingual speech models transfer to
  languages with minutes of data; phone-level recognisers (Allosaurus) produce IPA for any language.
- A real crack: run every archived recording through separation, diarisation and universal phone
  recognition, align the output with whatever transcriptions and word lists exist for the language, and
  bootstrap language-specific recognisers language by language, with the uncertainty of every transcribed
  segment recorded. The object is a searchable phonetic and (where possible) word-level transcription of an
  archive such as the Berlin Phonogramm-Archiv or PARADISEC. It works when a linguist checking random segments
  finds the stated error rates.
- What it opens: the input finding 15's reconstruction engine needs for under-documented families; language
  revival material for communities whose last speakers were recorded.

---

## The ten I would most want to see attempted

1. **Self-originating precision (1) with the self-replicating shop (10) and its error twins (53).** One programme:
   a theory of how accuracy grows from imprecision, a closure certificate for a shop that makes itself, and
   machines that know their own errors. Each part makes the others real. Nobody has written the mathematics down.
2. **Machine decipherment (5) with a decipherability curve (57) and khipu (16).** The curve says which scripts
   can be read at all. The program reads the ones that can. Linear B is the built-in control.
3. **The proto-language reconstruction engine (15).** The comparative method becomes a computed derivation:
   every daughter word is a consequence. That changes historical linguistics from argument to search.
4. **DENDRAL finished with a completeness certificate (7), sharing a graph-rewriting core with revived SYNGEN (2).**
   "These three structures and no others fit your spectra" does not exist anywhere, and it is reachable.
5. **The differentiable violin (3), carried through to instrument families (37), brass bores (9) and ancient auloi (32).**
   One acoustic inverse-design stack. It ends centuries of argument about Stradivari by turning it into a curve,
   and it builds instruments nobody could find by trial.
6. **FeMoco solved classically (44).** A cross-validated table with error bars for the most cited "needs a quantum
   computer" problem in chemistry. If classical methods get there, that rewrites a standard argument for quantum
   advantage. If they do not, the gap gets measured.
7. **Steering spiral waves to defibrillate (27).** Control of topology in a living excitable medium, with an
   animal-heart result and a path to painless implants. Winfree's mathematics is ready. The real-time models now
   exist.
8. **The whole minimal cell that divides (35).** JCVI-syn3A has 473 genes, cryo-ET pictures and a published
   coarse-grained model. This is the closest any organism has come to being derivable from its parts.
9. **Recovering lost processes from artefacts (8, 39), with the glaze simulator (11).** A single inverse-process
   engine (CALPHAD, phase-field, diffusion) recovers how wootz, granulation, Jun glazes and Roman concrete were
   made, using measured artefacts as the data.
10. **The Villa of the Papyri read without excavation (45).** Robots, muon imaging and the Vesuvius reading
    pipeline go after a library sealed since 79 AD. It would be one of the largest recoveries of lost text ever
    made.

## Threads and corners found and not mined

- `sci.nanotech::K8_IaW8h0S4J` (2002, "Assembler simulation proposal") is long and concrete, and its follow-ups
  may hold the design debate behind finding 18. The same group has Merkle's tool-tip abstracts from Foresight
  2002 (`sci.nanotech::25AttPRyEfwJ`).
- `sci.engr.control`, 1995, David L. Elliott's threads: the source of finding 51. His other posts on nonlinear
  controllability and Lie-algebraic control are unread.
- `rec.music.makers.builders`, 2000 to 2003, Alan Carruth's posts on tap tones and free-plate modes: a deep vein
  of practitioner acoustics. The 2003 "Chladni patterns" thread quotes a luthier mailing list that is not in Scry.
- The `rec.music.theory` Intonation FAQ (`rec.music.theory::wwUwCSdVhr8J`, 1999, 8,500 words, Margo Schulter) and
  Graham Breed's adaptive-tuning posts. The Yahoo "tuning" list itself is not in the archive; tonalsoft.com (581
  pages) and huygens-fokker.org (350 pages) are in `crawl.pages` and unread.
- `digitalfire.com` (1,158 pages in `crawl.pages`): Tony Hansen's whole glaze-chemistry reference, all of it a
  practitioner's account of what calculation cannot predict.
- `sci.techniques.mass-spec` 1996 to 2001: the DENDRAL lineage threads, plus Tobias Kind's pointers to
  structure-prediction tools.
- `sci.engr.surveying`: Kent McMillan's long posts on Texas retracement, historic declination and old fences. Each
  one is a case study for finding 6.
- `sci.cryonics` 1994: Mike Darwin's and Bob Ettinger's exchange on Fahy's kidney vitrification, with costs and
  obstacles listed (finding 25).
- `comp.ai.alife` 1994, "Modelling Zygotes": the CYBERCELL thread has more replies.
- `sci.agriculture.beekeeping` and the bee-l list: Adrian Wenner's posts on the dance-language controversy.
- `sci.archaeology` 2001, the "epigraphy" thread on decipherment criteria. `sci.archaeology.mesoamerican` holds
  khipu and Olmec-script arguments.
- `sci.bio.paleontology` 1995: the sauropod neck and blood-pressure threads. There are many replies with numbers.
- `alt.horology`: hunting for John Harrison's late claims and the Burgess Clock B trial found nothing. Try "Clock
  B", "grasshopper" and "Martin Burgess". Precision-pendulum (Shortt, Littlemore) threads are also unmined.
- `sci.geo.satellite-nav` from 1996 on: Jim Easton's posts on GPS vulnerability, plus eLoran and pseudolite debates.
- `comp.periphs` 1987: computer-controlled looms and embroidery as wished for before they existed.
- The mattermodeling.stackexchange FeMoco answers (9503, 9643) cite unpublished FCIQMC runs and the HPQC-LABS
  GitHub data.
- Not reached at all: `sci.med.dentistry` (tooth regeneration), `sci.lang.japan`, `rec.music.makers.bagpipe`
  acoustics, `rec.crafts.woodturning`, `sci.engr.lighting` (nonimaging optics), `sci.geo.oceanography` (seafloor
  mapping), `sci.chem.electrochem.battery` (degradation physics), `bionet.organisms.urodeles` (the axolotl
  regeneration community's 2000 genome-resource push), OpenWetWare (272 pages in crawl), biostars (not in crawl
  under its host), Physiome/CellML (13 pages).
- Probing method that worked: distinctive proper nouns (LHASA, DENDRAL, Chladni, Imhof, Winfree, Mohole,
  stomatogastric) across all `sci.*`/`rec.*`/`bionet.*` lists hit at once. Generic wish words ("wish", "someday",
  "holy grail") mostly produced noise, except "holy grail" restricted to engineering lists.
