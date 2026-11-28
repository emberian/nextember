# Expansive crawl: Hacker News, things worth a real crack

*Hunted 2026-11-27. Primary sources are Hacker News item IDs and permalinks; quotations are verbatim from the archived item text. This is a catalogue of openings, not a feasibility ranking.*

## Catalogue

### 1. A predicate-database universe for software

Replace text-file-oriented programming with one queryable, theorem-proving model of code, requirements, data, and optimization. The point is not another IDE: it is a computational world in which every software artifact is already a logical object.

- **Source:** [HN 5288337](https://news.ycombinator.com/item?id=5288337), 2013-02-26. “A soup-to-nuts software development and production environment based on a predicate database supported by automated theorem proving with ranged domains capable of reasoning about optimization.Why: streams of ASCII characters are no way to program yet every single piece of the software development puzzle requires them.”
- **Why not then:** Every tool assumed files and text; replacing the whole stack exceeded an individual's available time.
- **What changed:** `obend` already supplies a Lean spine and heterogeneous lowering; agent swarms can populate the enormous schema and translation surface.
- **A real crack:** A persistent predicate store whose objects include functions, proofs, tests, GPU kernels, RTL, builds, and running processes, all editable through logical queries. A machine accepts a change only when its proofs replay and all generated artifacts agree with their semantic definitions.
- **What it opens:** Program transformations as inference, automatic cross-layer optimization, and a common memory for `obend`, `fn`, `svenvs`, and agent-generated mathematics.

### 2. A live typed dataspace instead of applications

Make GUIs composable like Unix filters: shared hierarchical typed values, not serialized documents trapped inside applications. Editors subscribe to the same live scene, texture, mesh, or simulation state and can be replaced independently.

- **Source:** [HN 10036920](https://news.ycombinator.com/item?id=10036920), 2015-08-10. “I'm imagining a state synchronized pseudo filesystem. Instead of storing files, it stores hierarchical C data types. A folder, with an array of vertexes and faces, inside another folder that contains textures and metadata.”
- **Why not then:** GUI platforms standardized windows and file formats, not shared live semantics; building protocols, storage, and every adapter was too large a part-time project.
- **What changed:** CRDTs, content-addressed storage, Rust, and cheap agents make the protocol and legacy adapters attackable; `fn` can supply the durable log.
- **A real crack:** A capability-secure, typed, versioned dataspace running native, GPU, and remote subscribers. Round-trip an image editor, a 3-D editor, and an untrusted plug-in through the same object while a model checker verifies synchronization and access-control invariants.
- **What it opens:** A real shared virtual workbench, application-independent worlds, live reverse engineering, and user interfaces assembled out of small computational organisms.

### 3. Recursive Smalltalk spaces for whole distributed systems

Generalize the Smalltalk image from one flat object heap into nested, distributed spaces, each containing its own objects, messaging rules, and computation. Programming would finally describe an entire running system rather than one Unix process.

- **Source:** [HN 16409888](https://news.ycombinator.com/item?id=16409888), 2018-02-19. “But the usual ST model is too 'flat' - all objects and classes live in the same space. This could be extended such that each object is a space in itself, with it's own inner objects - this model can then recursively scale up or down to multiple levels and also work for large systems.”
- **Why not then:** Smalltalk's liveness stopped at a VM, while distributed-systems tooling grew around static deployment artifacts and process boundaries.
- **What changed:** Capability systems, deterministic logs, WebAssembly, and agents able to implement reflective machinery make a clean restart plausible.
- **A real crack:** An image containing machines, networks, services, and their development tools as recursively inspectable objects. Kill and migrate nodes while a checker proves that message ordering, persistence, and authority match the specification.
- **What it opens:** Operating systems and games made of inspectable living worlds, self-hosting agent societies, and distributed debugging by direct manipulation.

### 4. Croquet rebuilt as a verifiable shared world

Croquet offered peer-to-peer VR, mobile Smalltalk bytecode, live editing, and portals between worlds before modern VR. The real unfinished object is not a VR chat room but a decentralized, programmable reality with a precise theory of time.

- **Source:** [HN 16777980](https://news.ycombinator.com/item?id=16777980), 2018-04-06. “The latter seems to be way more developed, with P2P networking, "3D hyperlinks", integration with XMPP/VNC/etc., integrated IDE for live-editing, etc.”
- **Why not then:** Smalltalk scared off contributors, VR hardware was immature, and deployment meant joining a separate universe rather than interoperating with the existing one.
- **What changed:** Modern GPUs/headsets, Wasm, `resequence-rs`'s time machinery, `fn`'s delay-tolerant log, and swarm-built compatibility layers all attack different old bottlenecks.
- **A real crack:** A world whose simulation history, code, and capabilities are portable and whose replicas converge under network partition. Machine tests replay identical input across heterogeneous nodes and compare canonical world hashes and authority decisions.
- **What it opens:** Distributed games with real causality, collaborative laboratories, persistent places owned by their inhabitants, and executable science-fiction environments.

### 5. Nomic with a machine-checkable constitution

Turn Nomic from an archiving burden into a computational polity: every rule change is a patch, every dispute is a formal interpretation problem, and the game can revise its own implementation without losing its history.

- **Source:** [HN 4890109](https://news.ycombinator.com/item?id=4890109), 2012-12-08. “Tracking the constitution changes was clearly the biggest technical challenge back in 1990s, and now we have tools to solve this problem totally.GitHub makes Nomic awesome.”
- **Why not then:** Human judges spent their effort tracking scores and reconciling contradictory English rules; version control alone did not supply semantics.
- **What changed:** Lean can model rules and authority, agents can translate proposals and search exploits, and succinct proofs can make public state transitions auditable.
- **A real crack:** A Nomic engine with a small frozen kernel, versioned natural-language/formal rule pairs, voting, courts, assets, and executable amendments. It accepts a dynasty only when every transition has a machine-checkable authority proof and reports remaining semantic ambiguity explicitly.
- **What it opens:** Experimental governments, self-amending games, formal contract ecosystems, and a safe arena for studying institutional exploits.

### 6. Verified Powerplay: an agent that invents its own curriculum

Build a self-improving system that searches for the simplest task it still cannot solve, learns to solve it, and retains the old skills. Unlike pure Powerplay, require a proof that each proposed solver really satisfies its new task and does not erase prior capabilities.

- **Source:** [HN 11404680](https://news.ycombinator.com/item?id=11404680), 2016-04-01. “In fact, we can also make another architecture in between these two, which optimises greedily but uses verification instead of regression tests. I've implemented this in Coq at http://chriswarbo.net/essays/powerplay”
- **Why not then:** Gödel-machine self-improvement demanded impractical global proofs, while regression-tested Powerplay could only test what its designers had anticipated.
- **What changed:** Lean automation, GPU search, large agent quotas, and `obend`/`svenvs` make a library of small verified learners and tasks feasible to grow.
- **A real crack:** A population of task proposers and solvers sharing a proof library and executable environments. Every accepted skill carries a checker-verified theorem; independent replay demonstrates continual learning and non-regression across thousands of generated tasks.
- **What it opens:** Open-ended curricula, verified self-extension, new games invented around an agent's present ignorance, and empirical theories of learnability.

### 7. A distilling supercompiler that discovers algorithms

Go beyond inlining: observe symbolic executions and transform quadratic or multi-pass programs into linear or one-pass equivalents. Treat compiler optimization as automated algorithm discovery with an equivalence proof attached.

- **Source:** [HN 2356259](https://news.ycombinator.com/item?id=2356259), 2011-03-22. “I recently discovered distillation [1], which could transform quadratic and even more complex programs into linear ones (ie, perform non-linear complexity reduction).So there's more in supercompilation that partial evaluation.”
- **Why not then:** Driving can diverge, transformation search was slow and memory-hungry, and proof-producing compiler infrastructure was immature.
- **What changed:** GPU search, equality saturation, SMT, Lean, and agents that can patiently construct generalization and termination arguments.
- **A real crack:** A whole-program supercompiler for a pure intermediate language that emits optimized GPU/RTL implementations plus equivalence certificates. A checker validates the certificate, while semantic fuzzing and complexity benchmarks confirm both behavior and the claimed asymptotic improvement.
- **What it opens:** Programs written as obvious specifications and automatically distilled into high-performance reality; new links between proof search, partial evaluation, and hardware synthesis.

### 8. Intentional programming with genuinely independent notations

Keep a program as a semantic model, with textual, mathematical, visual, and domain-specific projections as editable views. One person edits a circuit diagram while another edits the equivalent proof or code, without one notation becoming the privileged serialization.

- **Source:** [HN 420406](https://news.ycombinator.com/item?id=420406), 2009-01-05. “so that I can have Syntax X, and you Syntax Y, and your modifications are seen as in Syntax X to me, my modifications seen as Syntax Y to you. The language is the model and the syntax (graphical, textual, etc.) is just the view/controller.”
- **Why not then:** The prototype spiraled into building an OS; conventional parsers and editors assumed that source text owned the truth.
- **What changed:** `obend` already has semantic lowering targets, and agents can construct the huge collection of bidirectional projections and repair ambiguous edits.
- **A real crack:** A canonical typed term graph with transactional, notation-independent edits and explicit unresolved semantics. Machine round-trip tests check that every accepted view edit denotes the same term and that every target still satisfies its proofs.
- **What it opens:** Domain experts and proof engineers working on the same living object, and mathematical/software notations tailored per person without fragmentation.

### 9. A search engine whose core algorithms are an evolving public marketplace

Open search itself: users contribute domain-specific query languages, ranking algorithms, and result interfaces, which compete on measured usefulness. Search becomes a programmable research instrument rather than one ranking policy for humanity.

- **Source:** [HN 1408](https://news.ycombinator.com/item?id=1408), 2007-02-27. “The idea is to open up your search engine so that anyone can submit code for domain specific query entry, search, ranking, and presentation of results. Moreover, such code submissions would compete with each other, with more effective ones rising in popularity in their respective domains.”
- **Why not then:** Safe execution, evaluation, anti-gaming, and a useful shared corpus were too much for a small search startup.
- **What changed:** Wasm capabilities, reproducible benchmarks, cheap agents, and proof-carrying execution can contain and compare thousands of experimental search machines.
- **A real crack:** A versioned corpus and sandbox where researchers install composable retrievers and reasoners, with privacy-preserving evaluation on hidden tasks. Reproducible scores measure discovery quality, calibration, cost, and robustness to adversarial documents.
- **What it opens:** Literature engines that prove their answers, formula search, research agents with novel retrieval policies, and a living laboratory for epistemic tools.

### 10. The machine-checkable mathematical multiverse

Formalize the existing mathematical canon, but do not force it into one falsely uniform foundation: retain a landscape of axioms, translations, models, and explicit consistency assumptions. The object is a navigable mathematical reality, not merely a pile of Lean files.

- **Source:** [HN 50120694](https://news.ycombinator.com/item?id=50120694), 2026-10-16. “The incompleteness theorem doesn’t mean it’s impossible to formalize all of mathematics.”
- **Why not then:** The obstacle was always the labour of elaboration and cross-referencing, miscast for decades as a philosophical impossibility.
- **What changed:** Thousands of agents can auto-formalize in parallel, while Lean/HOL4/ACL2/Isabelle kernels check their output and `obend` can relate definitions computationally.
- **A real crack:** A global graph of definitions, theorems, proofs, foundations, and interpretations with provenance back to papers. Independent kernels validate every edge; alignment tests detect when an auto-formalized statement silently differs from its source.
- **What it opens:** Automatic analogy discovery between fields, machine-generated research problems, semantic formula search, and new foundations explored as executable worlds.

### 11. Chemlambda: chemistry as decentralized computation

Use graph-rewrite molecules inspired by lambda calculus as both an artificial chemistry and a possible real molecular computer. Computation happens locally in a soup, without a clock, central scheduler, or controlling runtime.

- **Source:** [HN 9907554](https://news.ycombinator.com/item?id=9907554), 2015-07-18. “Project 1 says that if this chemlambda can be done by real chemistry then it may help to build or understand biochemistry. […] Project 2 is about decentralized computing, without any higher layer of control.”
- **Why not then:** The researcher had animations and graph rewriting, not a large simulation team, molecular-fabrication pipeline, or proof-oriented implementation.
- **What changed:** GPU graph simulation, formal rewrite semantics, agent swarms, and `obend`'s code generation can explore the virtual and physical designs together.
- **A real crack:** A formally specified Chemlambda engine with stochastic reaction kinetics, massive GPU execution, and a search for molecular motifs implementing stable rewrite rules. Machine tests check confluence where claimed, conservation laws, fault tolerance, and equivalence to reference lambda terms.
- **What it opens:** Chemical computation, spatially distributed algorithms, artificial metabolisms, and a bridge from rewriting theory to wet molecular machines.

### 12. Build the Autoverse and force open-ended evolution

Implement the deterministic artificial chemistry from *Permutation City* as a serious experimental platform, then evolve organisms whose complexity keeps increasing rather than settling into a trivial attractor.

- **Source:** [HN 27473064](https://news.ycombinator.com/item?id=27473064), 2021-06-11. “The Autoverse is an artificial life simulator based on a cellular automaton complex enough to represent the substratum of an artificial chemistry. It is deterministic, internally consistent and vaguely resembles real chemistry.”
- **Why not then:** Artificial-life systems usually offered too little compute and too crude a genotype/environment; interesting evolution took patient tuning that no product incentive supported.
- **What changed:** Large GPU boxes, deterministic replay, agent-designed experiments, and succinct execution proofs permit billions of audited evolutionary years.
- **A real crack:** A bit-exact Autoverse kernel plus instruments for novelty, ecological memory, heredity, and major transitions. A machine validates replay and searches for lineage trees with sustained new capabilities, not merely population growth or fitness-score inflation.
- **What it opens:** Empirical theories of open-endedness, new substrates for intelligence, and games in which evolution is genuinely the author.

### 13. An ecology that does not collapse into one winning genotype

Create a simulated three-or-more-layer food chain with enough evolutionary freedom to keep surprising its observers. The hard scientific target is durable ecological and evolutionary dynamics, not pretty procedural creatures.

- **Source:** [HN 31507092](https://news.ycombinator.com/item?id=31507092), 2022-05-25. “An evolution simulator that can simulate a 3+ layer food chain, both animals and plants. With enough degrees of evolutionary freedom for evolved organisms to surprise and delight.”
- **Why not then:** A prior attempt reached two layers for a few simulated hours, then homogeneity; one person had to discover both suitable genetics and stable ecological rules.
- **What changed:** Swarms can run thousands of controlled ablations, GPU populations can be enormous, and formal state logs make rare transitions inspectable.
- **A real crack:** A distributed evolutionary world with independent replicates and a battery of complexity, diversity, and innovation metrics. Success requires long-running, statistically significant multi-trophic persistence and repeated novelty across seeds.
- **What it opens:** Artificial ecology as a laboratory, richer game worlds, and selection pressures capable of teaching embodiment and cooperation.

### 14. Molecular soup to galactic intelligence

Take the artificial-life premise to its absurd but logically consistent end: one continuous simulation in which chemistry, cells, ecosystems, minds, and technological civilizations emerge at different levels rather than being separately scripted.

- **Source:** [HN 31510459](https://news.ycombinator.com/item?id=31510459), 2022-05-25. “An evolution simulator that goes from molecular soup to galactic intelligence”
- **Why not then:** No one had the compute, hierarchical simulation methods, or patience; existing evolution games generally simulated one shallow phenotype.
- **What changed:** GPU/TPU fleets, learned surrogates with certified error bounds, proof-carrying checkpoints, and agents that can invent and operate levels of abstraction.
- **A real crack:** A multiscale universe that promotes frequently used dynamics into new compositional laws without losing an audit trail to the lower layer. Machine validation compares promoted dynamics against held-out fine-grained runs and detects emergent replicators, lineages, and tool users.
- **What it opens:** A computational origin-of-life programme, evolutionary philosophy made executable, and the deepest possible game of discovery.

### 15. Evolve neuronal programs with alien senses

Treat a connectome as a portable executable format, then place evolved nervous systems in new robotic bodies with senses no animal has had. This is not chatbot AI: it is the creation and education of embodied hybrid organisms.

- **Source:** [HN 8745639](https://news.ycombinator.com/item?id=8745639), 2014-12-13. “Going a step further, what if we caused neuronal programs to evolve according to some fitness function, and gave them new kinds of sensors (senses?) and environmental challenges? We could end up with a complex brain, and some very curious emergent properties indeed...”
- **Why not then:** Robotic sensors, neural simulators, and evolution frameworks were disconnected research prototypes; the worm body exposed only a tiny subset of its biology.
- **What changed:** `chreatures` supplies a 165,122-neuron starting point; cheap simulation, FPGA acceleration, and agent-built body/sensor adapters enable broad experiments.
- **A real crack:** A neuronal intermediate representation with pluggable connectomes, bodies, developmental rules, and sensory modalities. Machine benchmarks test learning, transfer, plasticity, and behavior under sensor substitution against fixed physical and simulated tasks.
- **What it opens:** New kinds of minds, empirical comparative cognition, connectome-derived robots, and a menagerie whose inhabitants genuinely differ from us.

### 16. A game whose economy grows out of an evolved ecology

Build a space game where the economy is downstream of artificial life, procedural technologies, and player-created artifacts, rather than designer-authored loot tables. Exploration reaches unknown space because the world generator itself supports novel structure.

- **Source:** [HN 14253280](https://news.ycombinator.com/item?id=14253280), 2017-05-03. “I want to implement an artificial life simulation system to produce an ecology/ecosystem on which the economic system will be based. […] I want to let users craft and script everything, then sell/license those to other players.”
- **Why not then:** The demo had a universe and combat, but one developer still had to solve ecology, scripting safety, economics, networking, and content generation simultaneously.
- **What changed:** Agent swarms can build the interacting simulators, `fn` can preserve history, and formal capabilities can make player scripting safe.
- **A real crack:** A persistent world with reproducible ecological settlement, resource flows, technology graphs, and player-authored machines. Auditors replay economies from logs, test conservation and causality, and measure whether novel viable niches and industries actually emerge.
- **What it opens:** Economies with genuine ecology, player-led industrial revolutions, and games that generate explanations rather than just terrain.

### 17. Restore the original D&D campaign as a planetary persistent world

The earliest role-playing campaigns were closer to MMOs: dozens of players, multiple parties, one shared history, and game time advancing one-to-one while nobody was present. Build the computational version with no central Dungeon Master bottleneck.

- **Source:** [HN 41560664](https://news.ycombinator.com/item?id=41560664), 2024-09-16. “Both of them were running persistent worlds where 30-50 players were dropping in and out constantly, often with multiple characters involved in different things, multiple parties, etc. Time ingame ran linearly with time in the real world (thus Gygax's repeated insistence that strict time records must be kept), things happened in-world even when no one was playing, etc.”
- **Why not then:** Human referees could not continuously simulate every unattended region; commercial MMOs instead optimized repeatable quests and synchronized player progression.
- **What changed:** Agent referees, deterministic simulation, verifiable event logs, and retrocausal scheduling can keep an entire world moving.
- **A real crack:** A persistent campaign where independent parties affect one causal history and the off-screen world acts autonomously. Machine checks enforce temporal consistency, information hiding, fair resolution, and replayability from public events plus private secrets.
- **What it opens:** Living fantasy history, generative politics and warfare, and a genuine alternative to the static-theme-park MMO.

### 18. An atlas of the global state space of cellular automata

Do not merely run cellular automata forward. Map predecessor graphs, Garden-of-Eden states, attractor basins, and backward reachable histories so that a rule becomes a mathematical landscape to explore.

- **Source:** [HN 14468707](https://news.ycombinator.com/item?id=14468707), 2017-06-02. “There is a way of graphically visualizing that global rule state space, which gives insight into the behavior of the rule and the texture and complexity of its state space!”
- **Why not then:** Computing global graphs is exponentially expensive and the best-known work lived in a specialized book and software package.
- **What changed:** GPUs, SAT/SMT, succinct proofs, and swarms can classify rules and construct certified predecessor or non-predecessor witnesses at scale.
- **A real crack:** An interactive atlas combining exact small-state enumeration with certified symbolic fragments of larger automata. Every Garden-of-Eden claim includes an independently checkable unsatisfiability or exhaustive-search certificate; every basin links to reproducible trajectories.
- **What it opens:** Reverse-time exploration, new classification schemes for computation, and a visual mathematics of possible and impossible histories.

### 19. An augmented-reality apprenticeship with a model of the whole task

Model geometry, objects, procedures, and intent together so that a wearable system can teach real work in context. The ambitious object is an externalized practical understanding of the world, not floating labels.

- **Source:** [HN 5288684](https://news.ycombinator.com/item?id=5288684), 2013-02-26. “Start by modelling lots of the world, both the geometry and also object categorization (the latter, admittedly, is still evolving fuzzily). Then build an app framework, for apps to help people execute tasks.”
- **Why not then:** Mobile reconstruction, object recognition, battery life, and wearable input were all limiting; each demo encoded one narrow procedure.
- **What changed:** Agents can generate task models from manuals and video, modern vision can ground them, and formal planners can check preconditions and safety constraints.
- **A real crack:** An open world/task graph with live sensor alignment, executable procedures, and explicit uncertainty. A machine scores completion and calibration on unseen physical tasks, including recovery when its model is wrong.
- **What it opens:** A universal apprenticeship layer, inspectable tacit knowledge, and embodied agents that learn by helping rather than by watching text.

### 20. Erase the distinction between using and programming

Awelon's target was a world in which ordinary workflow casually produces reusable programs. The unfinished challenge is to unify programmer and user experience without sacrificing either power or approachability.

- **Source:** [HN 8868677](https://news.ycombinator.com/item?id=8868677), 2015-01-11. “To me, the unification of PX and UX means that programming becomes a casual effort, such that users make it part of their normal workflow and don't even think about it as programming.”
- **Why not then:** Smalltalk, Croquet, HyperCard, and Emacs each required joining a particular environment; GUI applications elsewhere remained sealed objects.
- **What changed:** A live typed dataspace, capable agents, and proof-carrying transformations can expose behavior incrementally rather than demand a new operating system.
- **A real crack:** Every user action produces an inspectable, composable procedure; every procedure can be immediately executed, edited, shared, or reverted. Property tests and sandboxed capabilities verify that generalizations preserve the demonstrated behavior and authority.
- **What it opens:** End-user automation without a separate coding class, evolving personal software, and applications whose interiors remain alive after installation.

### 21. A cell simulator built upward from genes and protein domains

Simulate a living cell with genetic expression, protein domains, compartments, membranes, and chemical concentrations as explicit interacting structures. The original attempt crashed after consuming 6 GB; the right response is to build the multiscale engine it was asking for.

- **Source:** [HN 831768](https://news.ycombinator.com/item?id=831768), 2009-09-19. “Building a cell simulator -- a biological, in-your-tissues cell, where the lowest simulated elements are exons (E), introns (I), expressed exons (Ee) and protein domains (PD), with cube-wise compartmentalization of membranes and intracellular space”
- **Why not then:** A downsized C++ version exhausted memory, and the author explicitly postponed it until hundreds of GB were affordable.
- **What changed:** Memory and GPUs are abundant, cell atlases supply constraints, and agents can construct the cross-scale models and validation harnesses.
- **A real crack:** A compositional cell engine that switches between molecular, pathway, compartment, and tissue resolutions without losing conservation or provenance. It survives perturbation tests, reproduces held-out expression and metabolic data, and certifies numerical invariants at every scale transition.
- **What it opens:** Executable developmental biology, in-silico disease, designed tissues, and a necessary foundation for whole-organism simulation.

### 22. Finish the virtual *C. elegans*, body and all

The embarrassing open problem is not uploading a human; it is making the best-mapped 302-neuron worm live as a complete virtual organism, including cells, development, body, environment, and behavior.

- **Source:** [HN 36628566](https://news.ycombinator.com/item?id=36628566), 2023-07-07. “I think it is very interesting how we still struggle to simulate a 302 cell worm, while some people expect an artificial superintelligence in the next ten years.”
- **Why not then:** Connectomics, biomechanics, cell biology, and neural dynamics were separate partial models, and funding rewarded brain-only milestones rather than closure of the organism.
- **What changed:** `chreatures` already drives a body from a much larger fly connectome; agent swarms can integrate the missing worm physiology and run ruthless comparisons.
- **A real crack:** An open worm with a shared clock, mutable physiology, muscular actuation, sensory transduction, learning, and damage response. Blind behavioral assays compare its complete response distribution—not a few chosen traces—against real worms under identical stimuli.
- **What it opens:** A testbed for the meaning of neural equivalence, regenerative biology, and progressively larger virtual organisms.

### 23. A verified compiler from biological intent to a real laboratory

Compile high-level experimental protocols into robot instructions, technician steps, schedules, resource allocations, and data schemas. Carry uncertainty and provenance through the entire experiment so that wet biology becomes programmable without pretending biology is deterministic software.

- **Source:** [HN 19549911](https://news.ycombinator.com/item?id=19549911), 2019-04-02. “We are building the future of the biotechnology development process with a first-principles approach, developing a programming language, compiler, and distributed runtime to automatically turn lab protocols into robot or lab technician instructions.”
- **Why not then:** Lab hardware was heterogeneous, protocols hid tacit assumptions, and compiler/runtime work did not remove the need for patient biological calibration.
- **What changed:** Agent swarms can write hostile legacy adapters, SMT can schedule resources, and formal provenance plus probabilistic models can represent noisy execution honestly.
- **A real crack:** A capability-secure lab intermediate language with typed materials, doses, units, stochastic observations, and rollback/recovery semantics. Simulation and instrument-in-the-loop tests verify schedules, units, contamination constraints, and exact reconstruction of each result from its executed protocol.
- **What it opens:** Reproducible biology, distributed autonomous laboratories, biological program markets, and high-throughput experiments designed by proof-aware agents.

### 24. A digestive system counterfactual engine

Given a person's biomarkers, activity, and a meal, simulate absorption, glucose, storage, and downstream consequences as distributions rather than diet slogans. Make nutrition an inspectable dynamical system that can be interrogated with counterfactuals.

- **Source:** [HN 5288231](https://news.ycombinator.com/item?id=5288231), 2013-02-26. “A digestive system simulator. Input your biomarkers and some other statistics about yourself and your level of activity. Select a food and quantity. It will tell you how your body would process it.”
- **Why not then:** Continuous sensing was rare, personal parameters were difficult to identify, and no one had enough data or modelling labour to close the loop.
- **What changed:** Wearables, metabolic models, GPU inference, and agents capable of reading and implementing entire literatures make a calibrated twin attackable.
- **A real crack:** A hierarchical physiological model with explicit posteriors over unobserved organs and microbiome state. Held-out meals and interrupted time-series tests score calibrated predictions, while conservation and physiological invariants rule out curve-fit nonsense.
- **What it opens:** Personal experimental medicine, diet games grounded in physiology, and an approachable entry into whole-body inverse problems.

### 25. A self-updating antibiotic foundry

Connect sequencing, resistance prediction, molecular design, synthesis, and assays in one loop: identify the actual pathogen, choose an existing agent or design a new one, and feed measured outcomes back into a global library.

- **Source:** [HN 10038239](https://news.ycombinator.com/item?id=10038239), 2015-08-10. “If it can't find an antibiotic that will do the job, it sends the DNA sequence to the US CDC. They hand it to a supercomputer, which solves the protein folding problem, and therefore can determine what the surface of that bacteria exposes.”
- **Why not then:** The author correctly identified folding and target-to-drug derivation as the hard links; sequencing and laboratory systems were not integrated into a rapid adaptive pipeline.
- **What changed:** Structure prediction, generative chemistry, lab automation, and agents can now close parts of the loop; formal uncertainty can prevent a convincing molecule from masquerading as evidence.
- **A real crack:** A distributed design–build–test–learn organism and drug model with cryptographically signed experimental provenance. Blinded prospective assays, calibration tests, and independent replication—not retrospective benchmarks—decide whether it works.
- **What it opens:** Programmable countermeasures, continuously updated pharmacology, and an adversarial evolutionary laboratory for outrunning resistance.

### 26. A surgical simulator with real tissue, fluids, and consequences

Build a human-body simulator that can answer what happens when this surgeon cuts here: layered material properties, fluids, organ response, damage, and repair. It should model interventions, not just render anatomy.

- **Source:** [HN 31991126](https://news.ycombinator.com/item?id=31991126), 2022-07-05. “To simulate a human body, you need to be able to capture the material properties of different layers, some of which are fluids, and then also the interaction between them and how different organs react to a surgical operation.”
- **Why not then:** Data-driven models could make images but not causally correct tissue, and measuring the needed properties was a separate research programme.
- **What changed:** GPU multiphysics, differentiable identification, surgical video/logs, and swarms can construct organ-specific validated models and combine them.
- **A real crack:** A procedural, patient-specific body with registered anatomy and probabilistic tissue mechanics. Mechanical success is prospective prediction of deformation, bleeding, and physiological trajectories on withheld procedures, with calibrated failure outside validated regimes.
- **What it opens:** Surgical rehearsal, robotic operation research, new procedures explored before human use, and an integration target for the cell and digestive simulators.

### 27. A universal inverse-physics workbench

Build simulation and inference as one system: discretization, forward dynamics, derivatives, posterior exploration, and experimental data all share a representation. The ambition is to infer physical worlds from noisy observations rather than optimize opaque simulator outputs.

- **Source:** [HN 43198028](https://news.ycombinator.com/item?id=43198028), 2025-02-27. “Generally speaking, the whole system works very, very poorly if one just takes an existing simulator and slaps an optimizer on it. Care must be taken to do it right.”
- **Why not then:** Each field hand-built its discretization and optimization, and probabilistic inference over millions of physical parameters was computationally out of reach.
- **What changed:** Automatic differentiation, GPU/TPU solvers, probabilistic programming, and formal numerical analysis can be combined by large specialist swarms.
- **A real crack:** A language for PDE-constrained inverse problems with mesh-aware derivatives, measure-theoretic posteriors, and certificates where theory permits. Benchmarks recover withheld material fields under noise and report coverage, calibration, conservation error, and convergence independently.
- **What it opens:** Tomography, geophysics, sensor fusion, experimental design, and a principled path from the physical world into computational models.

### 28. A self-replicating asteroid industry

Design robots that reproduce from local material, mine the asteroid belt, and return products to Earth. Treat self-replication, industrial ecology, orbital logistics, and containment as one system rather than as independent science-fiction props.

- **Source:** [HN 8224137](https://news.ycombinator.com/item?id=8224137), 2014-08-25. “I would fund research into self-reproducing robots. I would then launch them into space where I would use them to mine the asteroid belt, shooting materials back towards earth where they would trapped in earth's orbit and safely dropped into the atmosphere.”
- **Why not then:** The programme required decades of robotics, manufacturing closure, and space capital before any single demonstration could pay.
- **What changed:** Agents can manage the thousands of coupled designs, high-fidelity simulation can precede fabrication, and formal resource accounting can expose fake closure early.
- **A real crack:** An executable industrial ecology with a parts/process graph, energy and material balances, replication controller, and orbital return simulation. A machine proves no hidden terrestrial inputs in each claimed generation and stress-tests failure containment and trajectory safety.
- **What it opens:** Non-terrestrial manufacturing, autonomous infrastructure, real closure metrics for robotics, and eventually a materially larger civilization.

### 29. A carbohydrate assembler chip

Build a device that assembles carbohydrate molecules from electricity and simple feedstocks, turning chemistry into addressable manufacturing for food, fuels, and lubricants. The key challenge is programmable selectivity, not merely another fixed chemical reactor.

- **Source:** [HN 8223725](https://news.ycombinator.com/item?id=8223725), 2014-08-25. “Chip that assembled carbohydrate molecules. Make fuel, lubricants, food out of electricity. From thin air. Change the world, circumvent expensive and fragile economies of farming, drilling, refining and shipping.”
- **Why not then:** Catalyst design, carbon fixation, molecular control, and process intensification each belonged to different disciplines and capital-intensive facilities.
- **What changed:** Structure models, high-throughput screening, microfluidics, and agent-directed search make the catalyst/process space explorable in parallel.
- **A real crack:** A programmable reactive surface or microfluidic array with a compiler from target pathways to voltage, temperature, and reagent sequences. Online spectroscopy verifies identity, yield, energy balance, and selectivity against blind target molecules.
- **What it opens:** Local production of chemical feedstocks, electrically driven food systems, and a practical bridge toward general molecular manufacturing.

### 30. An undersea closed-ecology laboratory for other worlds

Build a deep underwater research habitat whose biological and technical closure is itself the experiment: air, water, food, waste, ecology, and human factors under long isolation. Use Earth's ocean as a hostile-space analogue rather than confining habitat research to desktop models.

- **Source:** [HN 10037743](https://news.ycombinator.com/item?id=10037743), 2015-08-10. “A deep underwater research living facility for testing closed eco-systems for space/the moon/mars.”
- **Why not then:** Habitats were expensive one-off engineering projects, while ecological closure demanded long experiments and interdisciplinary maintenance with no immediate product.
- **What changed:** Cheap sensors, autonomous control, simulation, modular fabrication, and agent monitoring can make the habitat a continuously queried scientific instrument.
- **A real crack:** A digital twin coupled to a physical habitat, with explicit mass/energy ledgers and capability-controlled actuation. Closed-loop runs are scored on survival, stability, recovery from injected faults, and agreement between predicted and measured ecological dynamics.
- **What it opens:** Regenerative life support, underwater settlements, planetary habitats, and empirical ecology under genuine physical constraints.

### 31. Robots with anatomically mimetic artificial muscle

Replace the gearbox-and-rigid-link body with multilayered, multibraided electroactive-polymer muscles arranged like anatomy. The target is a new class of compliant, high-degree-of-freedom organisms, not a humanoid shell around conventional servos.

- **Source:** [HN 10037743](https://news.ycombinator.com/item?id=10037743), 2015-08-10. “Robots based on mulitlayered-multibraided electroactive-polymer muscles with anatomical mimicry.”
- **Why not then:** Artificial muscles lacked repeatable manufacturing, models, drivers, and control methods; robotics platforms optimized for easier rigid actuation.
- **What changed:** Printable materials, GPU soft-body simulation, system identification, and swarm-designed experiments can co-design muscle, body, and controller.
- **A real crack:** A differentiable anatomical body model linked to fabricated muscle bundles and a learned-but-bounded controller. Machine tests compare force curves, fatigue, efficiency, and closed-loop movement against the calibrated digital twin across damage and load.
- **What it opens:** Soft organisms, safer physical agents, prosthetics with real musculature, and bodies evolved alongside their nervous systems.

### 32. Human-enhancement BCIs with a writable sensory universe

Combine mesh and optogenetic interfaces not merely to treat deficits but to add new senses, memory channels, and computational peripherals. The scientific object is a safe bidirectional protocol between nervous tissue and synthetic environments.

- **Source:** [HN 10037743](https://news.ycombinator.com/item?id=10037743), 2015-08-10. “Mesh and optogenetic BCIs explicitly for human enhancement.”
- **Why not then:** Neural interfaces had low channel counts and poor longevity, while enhancement research lacked a safe experimental substrate and interpretable neural code.
- **What changed:** `chreatures` supplies embodied neural dynamics; simulation, optical models, and agent-driven analysis can explore interfaces before any biological deployment.
- **A real crack:** A virtual cortex and body with precise spatial optical stimulation, adaptive decoders, and new sensory channels. Machine evaluation tests information throughput, learning, stability, tissue-heating constraints, and reversible ablation in simulation before any physical protocol is considered.
- **What it opens:** Augmented perception, direct skill interfaces, neuroprosthetic ecosystems, and empirical investigation of what a mind can become.

### 33. A Forth-native path-tracing processor

Build silicon whose native language is procedural light transport: a small Forth-like control core feeding a path tracer, with scenes generated procedurally inside the chip. Explore graphics hardware as a general computational reality engine rather than a triangle rasterizer.

- **Source:** [HN 10037743](https://news.ycombinator.com/item?id=10037743), 2015-08-10. “A digital circuit IP or maybe separate USB dongle that does path tracing in hardware, maybe based on procedural generation from a built-in Forth.”
- **Why not then:** Path tracing was too expensive for consumer hardware, and custom silicon required a team and fabrication budget before the interesting software could exist.
- **What changed:** `obend` already lowers proof-connected code to RTL/FPGAs; agent swarms can build the ISA, compiler, reference model, and verification together.
- **A real crack:** An FPGA/ASIC design with deterministic procedural scene generation and verifiable sampling arithmetic. A machine compares images and statistical estimators against a reference renderer, checks energy/variance convergence, and proves key memory and capability properties.
- **What it opens:** New rendering architectures, verified graphics, hardware-accelerated inverse rendering, and programmable physical simulation at the edge.

### 34. A Lisp environment for designing big, smart molecules

Treat molecular materials as programmable matter and give their designers the most expressive live programming environment possible. The vision links Common Lisp's incremental symbolic manipulation with actual molecular synthesis and simulation.

- **Source:** [HN 11175512](https://news.ycombinator.com/item?id=11175512), 2016-02-25. “I'm using Common Lisp as the basis for a programming environment for developing programmable matter (big, smart molecules and materials). I'll be announcing it soon - stay tuned. Designing molecules is one of the hardest problems in the world and it needs the most expressive, powerful language - Common Lisp.”
- **Why not then:** Molecular CAD required deep chemistry, scarce experimental feedback, and special-purpose solvers; expressive language design alone could not supply those.
- **What changed:** Modern structure/property models, GPU chemistry, automated laboratories, and agents can connect symbolic designs to executable synthesis and measurement.
- **A real crack:** A live molecular image where every object has geometry, dynamics, synthesis provenance, and queries in Lisp/Lean. Round-trip benchmarks compare predicted and measured structure/property distributions, and each claimed design carries a feasible synthesis plan.
- **What it opens:** Programmable catalysts, molecular machines, smart materials, and a genuinely interactive language of chemistry.

### 35. Utility fog: walls as running software

Make physical shape a temporary state of countless cooperating robots. Walls, tools, and furniture become three-dimensional pixels whose geometry is the output of a program and can change in seconds.

- **Source:** [HN 3877093](https://news.ycombinator.com/item?id=3877093), 2012-04-23. “Think of Utility Fog: your walls could be made of hundreds of little robots linked together, and can be reconfigured to a different shape in seconds under the control of software. The robots are sort of like three-dimensional pixels; the shape they assume at any given moment is just the shape that the currently running software gives them.”
- **Why not then:** Actuation, adhesion, power, localization, and control were each unsolved at the required scale and cost.
- **What changed:** Modular robotics, swarm control, embedded sensing, and large simulation permit a serious coarse-grained ancestor rather than another speculative rendering.
- **A real crack:** A programmable lattice of mechanically bonding cells with distributed capabilities, local power accounting, and a shape compiler. Machine tests verify formation accuracy, load paths, collision safety, recovery after cell failure, and stable operation under noisy localization.
- **What it opens:** Reconfigurable habitats, physical rapid prototyping, morphing instruments, and a runtime for ordinary matter.

### 36. Actually engineer the launch loop

A moving rotor supports an evacuated track above the atmosphere and flings payloads toward orbit, using materials already available rather than waiting for a space-elevator tether. The unbuilt object is a full dynamic, thermal, failure, construction, and control design credible enough to attack in hardware.

- **Source:** [HN 5797212](https://news.ycombinator.com/item?id=5797212), 2013-05-31. “What's interesting is that while there are several engineering challenges, unlike a space elevator, this wouldn't require any materials technologies that don't already exist today. The iron cable could be made by existing forges that make the cabling for bridges, and the electromagnetic sheath could borrow a lot of existing technologies from the hard drive manufacturing industry.”
- **Why not then:** The concept lived in papers and speculative discussion; its scale, stored energy, and construction bootstrap frightened away ordinary aerospace programmes.
- **What changed:** High-fidelity multiphysics, formal control, agent-generated design studies, and automated component-level testing can retire coupled uncertainties before committing civil-engineering capital.
- **A real crack:** A complete parameterized reference design with rotor dynamics, sheath stability, electromagnetic drive, thermal model, staged construction, and catastrophic-failure containment. Independent solvers reproduce all margins and adversarial fault injection tests every claimed safe mode.
- **What it opens:** Very cheap bulk access to orbit, high-energy transportation research, and a testbed for active structures far beyond static engineering.

### 37. Close the industrial loop from Mercury to a Dyson swarm

Take self-replication seriously enough to calculate the whole chain: mining Mercury, refining, fabrication, assembly, launch, replication, and deployment. The crack is a validated industrial closure model and robotics programme, not an artist's sphere.

- **Source:** [HN 23124047](https://news.ycombinator.com/item?id=23124047), 2020-05-09. “The first thing most people suggest when they hear about 3D printers is printing another 3D printer. It is definitely possible because that’s what every living cell does; while nobody knows how to do this now, if we can make it happen with the rocks of Mercury, it only takes four decades to build a Dyson swarm.”
- **Why not then:** Nobody knew how to make a self-replicating industrial machine, and space projects externalized almost all manufacturing to Earth.
- **What changed:** Agent swarms can enumerate process closure at extraordinary detail, while simulation and formal resource proofs can reject hand-waving before launch design begins.
- **A real crack:** A generation-by-generation mass, energy, reliability, and trajectory model backed by a parts-level self-replication demonstrator in simulation. The machine refuses closure claims with unaccounted feedstock, tools, spares, or control dependencies.
- **What it opens:** Solar-scale energy collection, space-based computation, autonomous planetary industry, and realistic expansion models for SETI.

### 38. An observatory for engineering at stellar scale

Turn the Fermi paradox into an instrument-design and inference problem: search for waste heat, obscured stars, moving stars, and industrial byproducts while quantifying selection effects and natural confounders.

- **Source:** [HN 9364338](https://news.ycombinator.com/item?id=9364338), 2015-04-12. “A Matrioshka Brain has a perfectly recognizable emission spectrum, we'd have recognized a few already if they were common. If they use plain style Von Neumann probes, why aren't they here, and why don't we see their reproduction remains?”
- **Why not then:** Surveys were not built around technosignature models, and arguments about what we would recognize substituted for systematic calibrated search.
- **What changed:** Enormous archival sky surveys, GPU inference, agent literature mining, and physical simulations can evaluate many artifact classes and their detectability jointly.
- **A real crack:** A calibrated technosignature pipeline with synthetic artifact populations injected into real observations and explicit posterior selection functions. Success is measured by recovery rates, false-positive discipline, and reproducible candidate provenance—not by declaring an anomaly alien.
- **What it opens:** Astronomy of industry and computation, tighter expansion models, and a real empirical map of the imaginable cosmic future.

### 39. Fork, merge, back up, and extend minds

Whole-brain emulation becomes interesting when minds cease to be singletons: fork individuals, exchange memories between forks, restore backups, and attach commodity skills or personality components. Build the semantics and ethics before treating a connectome as a file.

- **Source:** [HN 10807285](https://news.ycombinator.com/item?id=10807285), 2015-12-29. “It will be possible to copy and alter an individual's mind: we are at root just data and operations on that data. It will be possible for a mind to run on computing hardware rather than in our present biology, for minds to be copied from a biological brain, and for arbitrary alterations of memory to be made near-immediately.”
- **Why not then:** Even a worm was not closed as an organism, and human scanning, neural dynamics, memory representation, and identity protocols were missing.
- **What changed:** `chreatures`, large-scale neural simulation, versioned deterministic logs, and proof-aware memory models allow the virtual precursor to be built now.
- **A real crack:** A mind-state format for artificial organisms with fork, branch, merge, replay, consent, and capability metadata. Machine tests establish behavioral equivalence, provenance, non-forgeability, and whether merged agents retain declared episodic and procedural memories.
- **What it opens:** Digital-person law, non-singleton identity, new forms of education, and an experimental science of subjective continuity.

### 40. A shared observatory for brain reconstruction

Treat brain imaging like telescope time: centralized expensive infrastructure, competitive research proposals, and a growing public atlas rather than dozens of incompatible one-lab datasets. Couple each imaging request to a simulation or scientific question.

- **Source:** [HN 17544774](https://news.ycombinator.com/item?id=17544774), 2018-07-16. “With telescope time, it's not economical for any specific lab to totally own the entire observatory, as the equipment is really expensive to create and maintain, and any given project may only utilize the equipment for a tiny fraction of the time. So instead, you get a model similar to cloud computing: some consortium will build and operate the infrastructure and different labs would bid on actual scope time to dedicate some devices for their specific research needs.”
- **Why not then:** Reconstruction pipelines were bespoke and slow, and no shared market or atlas connected imaging allocation to executable neural models.
- **What changed:** Agents can automate segmentation, alignment, provenance, and model fitting; cloud/GPU infrastructure and connectome simulators already exist to consume the data.
- **A real crack:** A versioned neural atlas whose observations, uncertainty, and reconstructions feed directly into `chreatures`-style bodies. Blind held-out tissue benchmarks score reconstruction, and downstream behavioral models must identify where additional resolution changes a scientific conclusion.
- **What it opens:** Demand-driven connectomics, comparable nervous-system models, and a cumulative route from partial maps to complete virtual organisms.

### 41. A proof assistant that is also a real game

Turn proving into exploration, tactics, discovery, and authored worlds, while every successful move constructs a genuine kernel-checked proof. The goal is not a skin over tutorials: it is a game whose deepest puzzles are new mathematics.

- **Source:** [HN 32844214](https://news.ycombinator.com/item?id=32844214), 2022-09-14. “Also, has anyone tried building a puzzle game using a proof assistant?”
- **Why not then:** Proof interfaces exposed administrative tactic state rather than good game mechanics, and the existing learning games mostly covered fixed introductory material.
- **What changed:** Lean 4 is embeddable, agents can generate and test thousands of levels, and GPUs can search proof spaces ahead of the player.
- **A real crack:** A game engine whose rules are dependent type theory, with player constructions compiled into definitions, algorithms, and hardware. The kernel validates every victory; a separate evaluator checks that puzzles teach transferable skill and that generated levels are non-degenerate.
- **What it opens:** Mathematics as play, player-created research libraries, verified game mechanics, and a mass labour force for formalization that does not feel like one.

### 42. A semantic search engine for all mathematical formulae

Search mathematics by structure, substitution, equivalence, and meaning—not by typing the same symbol names an author happened to use. Connect the informal formula corpus to formal libraries and numerical or sequence oracles.

- **Source:** [HN 9072026](https://news.ycombinator.com/item?id=9072026), 2015-02-19. “I have long dreamt of a reasonable open source math search engine. My wife is getting a graduate degree in computational linguistics, and whenever she or one of her friends doesn't know what project to do, I try to convince them that mathematicians would love to have one.”
- **Why not then:** Formula parsing, two-dimensional structure, equivalence, and corpus cleaning demanded specialist labour, while existing prototypes and datasets remained isolated.
- **What changed:** Agents can normalize millions of expressions, Lean can check proposed equivalences, and modern embedding plus symbolic search can share an index.
- **A real crack:** A global formula graph accepting LaTeX, MathML, proof terms, plots, and integer sequences. Hidden-corpus retrieval benchmarks measure structural and semantic recall, and every claimed theorem-level equivalence links to a proof or counterexample.
- **What it opens:** Instant identification of rediscovered results, cross-field analogy mining, automatic premise retrieval, and a front door to the mathematical multiverse.

### 43. A tree of knowledge with semantic citations

Replace citation counts with a queryable graph of support, refutation, extension, derivation, and assumed context. Literature review becomes traversal of arguments and evidence, with disagreements preserved rather than flattened into sentiment.

- **Source:** [HN 32045653](https://news.ycombinator.com/item?id=32045653), 2022-07-10. “Imagine what it would do to literature review to draw from a 'tree of knowledge' of all the supporting texts of a work, or to see all the work that claims to derive particular meaning from some seminal work.”
- **Why not then:** Authors would not perform the extra annotation labour, PDFs resisted linking, and one imposed ontology could not represent every field or controversy.
- **What changed:** Agents can extract candidate relations at corpus scale, proofs and replication data can ground them, and an ontological forest can retain competing readings.
- **A real crack:** A versioned claim/evidence graph with exact source spans, extractor identity, confidence, and links to formal statements or datasets. Mechanical audits score span fidelity, relation accuracy, and calibration on blinded papers; contradiction is first-class state.
- **What it opens:** Automatic literature review, discovery of unsupported load-bearing results, adversarial maps of science, and executable research provenance.

### 44. Procedural cities that remain real at street level

Generate not just skylines but detailed, inhabitable cities whose transport, utilities, architecture, economies, and histories explain every street and room. The hard part is coherent ground-level causality across scales.

- **Source:** [HN 9491051](https://news.ycombinator.com/item?id=9491051), 2015-05-05. “So far, nobody has built a procedural city generator good enough to generate a detailed city at ground level. This is one of the better ones, but the result comes out looking like a modern prison.”
- **Why not then:** Procedural systems optimized macro geometry and art assets; coherent detail required urban knowledge and content labour that grew faster than the map.
- **What changed:** Agents can generate and reconcile millions of local histories, while constraint solvers and fast simulation can test the whole city.
- **A real crack:** A causal city compiler producing geometry, infrastructure, land use, inhabitants, and past events from one evolving model. Machines audit reachability, utilities, building rules, resource flows, and local-to-global consistency, with agents searching for incoherent places.
- **What it opens:** Entire playable civilizations, urban counterfactuals, synthetic training worlds, and historical settings generated with reasons rather than noise.

### 45. A reliable world simulator for counterfactual history

Build a world model in which controlled changes to policy, technology, climate, and economics can be run as repeatable experiments, with uncertainty rather than a single confident narrative.

- **Source:** [HN 3641722](https://news.ycombinator.com/item?id=3641722), 2012-02-28. “Your inferences from history might have value if we had a reliable World Simulator, where we could change and control variables at will and observe the results. But we don't; extrapolating any kind of simple narrative from history pretty much guarantees you're at least partially wrong.”
- **Why not then:** Data was sparse, models encoded disciplinary narratives, and there was no practical way to test counterfactual causal validity.
- **What changed:** Planetary data, agent-built multiscale models, probabilistic programming, and huge parallel compute can at least expose and calibrate disagreement.
- **A real crack:** A compositional world engine whose agents, institutions, resources, and environment retain provenance and posterior uncertainty. Machines run hindcasts on withheld eras, test causal invariances across interventions that did occur, and report calibrated predictive coverage.
- **What it opens:** Executable policy research, synthetic civilizations, empirical institutional design, and a bridge between games and the scientific study of history.

### 46. A thinking machine that learns how you learn

Construct a persistent cognitive twin that models a person's changing understanding and invents individualized educational experiences. It should discover the learner's latent structures and misconceptions rather than optimize lesson clicks.

- **Source:** [HN 5288278](https://news.ycombinator.com/item?id=5288278), 2013-02-26. “Thinking machine, software that learns how I learn.”
- **Why not then:** Educational software had static item models and little longitudinal data, while a genuinely adaptive model required years of personal interaction.
- **What changed:** Agents can conduct dialogue, construct exercises, inspect work, and maintain rich longitudinal models across any subject.
- **A real crack:** A learner model backed by an executable knowledge graph and explicit posteriors over skills and misconceptions. Machine experiments test transfer to withheld problems and new domains, calibration of predicted failure, and long-term retention against a fixed protocol.
- **What it opens:** Personal research mentors, new forms of apprenticeship, cognitive prostheses, and an empirical science of individual learning trajectories.

### 47. A persistent secondary hive mind for the internet

Fuse services and learned models into a continuous shared memory accessible from anywhere, rather than a collection of isolated accounts and feeds. The important piece is durable collective cognition with provenance, not another aggregator.

- **Source:** [HN 5288053](https://news.ycombinator.com/item?id=5288053), 2013-02-26. “This is really an extension of what I'm already working on in the social+news realm @ Streamified.com, but ultimately would be much larger in scope, incorporating learning algorithms and neural networks to ultimately transform the internet into a sort of persistant secondary-hive-mind accessible from anywhere.”
- **Why not then:** APIs and identities were siloed, models were shallow, and nobody could continuously reconcile the world's changing information.
- **What changed:** Agents can operate hostile interfaces, local models can maintain private memory, and cryptographic logs can preserve attribution and consent.
- **A real crack:** A capability-owned cognitive layer that ingests personal and public streams, forms claims and predictions, and supports counterfactual queries. Machine tests measure source traceability, temporal consistency, calibration, and whether private capabilities are respected.
- **What it opens:** Shared research organisms, personal and collective memory, new social games, and an internet that can think in histories rather than pages.

### 48. A compiler from authorial intent to entire RPGs

Let an author define dialogue, quests, objects, rules, and art direction in a declarative language, then compile either turn-based or real-time games from the same world semantics. The work is to make interaction itself reusable, not to make another map editor.

- **Source:** [HN 5288324](https://news.ycombinator.com/item?id=5288324), 2013-02-26. “The idea would be that no coding would be required, and weather you are creating a turn based game like fallout, or action game like Diablo it would all fit together.So the author would provide their dialog, their quests, their item definitions and rules, and be able to generate a game playable on multiple platforms.”
- **Why not then:** Engines coupled rules to presentation and input loops, while asset creation and systemic interaction still required a full studio.
- **What changed:** Agents can author assets and adapters, `obend` can target multiple runtimes, and formal world rules can be checked independently of rendering.
- **A real crack:** A semantic RPG IR with capabilities, quests as temporal logic, generative art pipelines, and multiple execution backends. Automated players verify completability, invariants, cross-backend equivalence, and meaningful behavioral differences between authored rules.
- **What it opens:** A literature of playable worlds, games generated from legal or scientific systems, and rapid exploration of entirely new mechanics.

### 49. Programming while walking around

Make computation a mobile, spatial, spoken, and gestural activity rather than something done while seated before text. A program could be assembled while moving through the physical objects and places it concerns.

- **Source:** [HN 5288327](https://news.ycombinator.com/item?id=5288327), 2013-02-26. “A programming language you could program in while walking around.”
- **Why not then:** Voice input, spatial tracking, wearable displays, and structured editing were each too weak; language designers still assumed a keyboard.
- **What changed:** Wearables, multimodal agents, semantic term graphs, and capability-safe execution make mobile programming an interface and language-design problem worth solving together.
- **A real crack:** A spatial language whose editable terms attach to places and objects, with speech/gesture projections and immediate simulation. Machine tests compare task correctness, error recovery, and semantic fidelity against keyboard implementations across real movement and noisy input.
- **What it opens:** Embodied end-user programming, field science as live coding, and programs written in the environment they control.

### 50. A participatory machine for policies, budgets, and law

Make policy an inspectable computational object: single-source definitions, linked legislation, explicit rationale, evidence, budgets, and measurable outcomes. Citizens should be able to simulate and amend the system, not merely leave comments beneath it.

- **Source:** [HN 5288410](https://news.ycombinator.com/item?id=5288410), 2013-02-26. “As another extension, existing bills would be hyper-linked and have embedded content. Embedded content entails "single-source" definitions. For example, a bill that includes the text "age of majority", should have "age of majority" readily defined (from one source location).”
- **Why not then:** Political platforms stopped at discussion and voting; law, budgets, evidence, and execution lived in incompatible institutions and documents.
- **What changed:** Agents can maintain cross-references and formal interpretations, Lean can express constraints, and public simulations can make consequences inspectable.
- **A real crack:** A versioned polity kernel linking text, definitions, fiscal constraints, predictions, votes, and actual outcome data. Machines verify referential integrity and budget conservation, test formal amendments, and score whether declared intentions are subsequently evaluated.
- **What it opens:** Executable legislation, auditable public choice, experimental constitutions, and a shared backend for Nomic and modern Cybersyn.

### 51. One computational environment for everything

Unify spreadsheets, plotting, interactive Lisp, shell automation, and encyclopedic knowledge in a single live environment. The goal is a common semantic workspace for any question, not a notebook that merely puts several panes on one screen.

- **Source:** [HN 5288762](https://news.ycombinator.com/item?id=5288762), 2013-02-26. “A more unified computing environment: I love the simplicity of spreadsheets, the plotting of Matlab, the interactivity of SLIME, the pragmatism of bash scripting, the breadth of knowledge of Wolfram Alpha (and Wikipedia), so on and so forth, but I hate having to choose one environment.”
- **Why not then:** Each paradigm owned its data model and runtime; integration meant export/import rather than shared living values.
- **What changed:** Typed dataspaces, content-addressed computation, agents, and `obend` provide a route to one substrate with many projections.
- **A real crack:** A live environment where every cell, shell pipeline, proof, plot, simulation, and web fact denotes a value in the same dependency graph. Machines reproduce every result from capabilities and inputs, verify units/types, and replay the complete derivation.
- **What it opens:** Interactive research without format boundaries, executable encyclopedias, and a humane interface to the predicate-database universe.

### 52. Omniscient record/replay for the whole browser

Build time travel across JavaScript, DOM, workers, network events, graphics, storage, and user interaction, with cheap enough capture that every bug can become a permanent executable artifact. Then make the recording portable and independently verifiable.

- **Source:** [HN 19601347](https://news.ycombinator.com/item?id=19601347), 2019-04-08. “I've never used TTD before personally but it seems like a game changer. Is this just a really hard feature to make or is it incredibly resource intensive?”
- **Why not then:** Browser subsystems were too numerous and nondeterministic, recording overhead was feared, and debugger projects remained attached to particular engines.
- **What changed:** Deterministic Wasm sandboxes, fast storage, agents for subsystem instrumentation, and succinct proofs can turn a trace into a compact certified object.
- **A real crack:** A browser runtime that records external inputs and permits arbitrary backward/forward exploration, state diffing, and counterfactual edits. A separate player reproduces the exact DOM, pixels, storage, and network-visible behavior from the trace.
- **What it opens:** Bug reports as complete worlds, browser archaeology, reversible web games, and an execution substrate for verified user agents.

### 53. A tested second supply chain for civilization

Document and rehearse an alternative way to make every essential tool and material, including the tools needed to make the tools. Robustness comes from an executable industrial graph with proven fallback processes, not a warehouse of stockpiles.

- **Source:** [HN 44506828](https://news.ycombinator.com/item?id=44506828), 2025-07-09. “The Supply Chain - We need to have a publicly documented and tested second supply chain for everything in our society. Less efficient, and more robust ways to make every essential tool and material required for a modern society should be developed.”
- **Why not then:** Industrial knowledge was proprietary and tacit, and testing alternative production routes looked like pure overhead before a disaster.
- **What changed:** Agent swarms can mine manuals and construct process graphs, while simulation and distributed fabrication can continuously test closure.
- **A real crack:** A civilization-scale bill of processes with substitutions, tool dependencies, energy/material balances, skill requirements, and test evidence. A machine detects orphan dependencies and schedules real drills whose measured products decide whether each fallback edge remains valid.
- **What it opens:** Resilient settlements, open industrial design, self-replicating machines, and a concrete answer to “how would you rebuild this?”

### 54. Rebuild computing around energy, not idle transistors

Review the entire stack from algorithms to silicon under the hypothesis that current-fab computation could use one percent of today's energy. Pursue spatial architectures, data locality, approximate/stochastic models where justified, and formal elimination of waste rather than waiting for a process node.

- **Source:** [HN 44506828](https://news.ycombinator.com/item?id=44506828), 2025-07-09. “A first principles review of what is actually possible leads me to suspect we can run LLMs and other large compute loads for 1% (or less) of the current energy requirements without new process nodes, using current fabs.”
- **Why not then:** General-purpose platforms optimized flexibility and time-to-market, with energy costs hidden behind abundant power and accelerator incumbency.
- **What changed:** `obend` can lower the same semantics to GPU and RTL, agent swarms can search architecture/compiler combinations, and FPGA/ASIC flows can test radical data paths quickly.
- **A real crack:** An energy-accounted compiler and spatial processor with per-operation physical calibration. A machine verifies output equivalence or explicit error bounds and independently measures joules per completed workload against strong baselines.
- **What it opens:** Vast local simulations, planetary-scale inference without planetary power use, and architectures discovered from physical first principles.

### 55. Cybersyn as a decentralized learning economy

Rebuild Beer's vision as a closed feedback loop rather than an omniscient control room: workers, factories, and public institutions exchange local models and interventions, with uncertainty and dissent built into the system.

- **Source:** [HN 4684859](https://news.ycombinator.com/item?id=4684859), 2012-10-22. “Beer saw the economy as a closed loop rather than a top down hierarchy, and he knew about and was hostile towards the Soviet GOSPLAN type economy.”
- **Why not then:** One computer and telex links could not support the intended variety; later descriptions often confused the interface with actual understanding and control.
- **What changed:** Distributed sensors, local-first models, secure logs, agent facilitation, and world simulation can implement feedback without centralizing every decision.
- **A real crack:** A federation of executable organizational models with capability-controlled observations, local autonomy, and explicit viability constraints. Machines evaluate forecast calibration, response to injected shocks, information latency, and whether local units can contest or override central recommendations.
- **What it opens:** New economic institutions, cooperative logistics, real-time experimental governance, and a counterpoint to both markets-as-dashboard and central planning.

### 56. Laws that carry their own experiments

Require every law to declare its intent, review horizon, evidence pipeline, and mechanism for discovering unintended consequences. Make amendment and sunset computational processes driven by observed outcomes rather than by institutional amnesia.

- **Source:** [HN 44508292](https://news.ycombinator.com/item?id=44508292), 2025-07-09. “All laws must have a stated intention, a review period, and a mechanism to report and review unintended consequences.”
- **Why not then:** Legislation was static prose, evaluation was a separate political act, and no shared data model tied wording to measured effects.
- **What changed:** Agents can maintain indicators and causal evaluations, formal rules can expose ambiguity, and public provenance logs can prevent silent reinterpretation.
- **A real crack:** A statutory runtime linking clauses to predictions, preregistered metrics, datasets, exceptions, and automatic review proposals. Machines verify that reviews occur and that reported data satisfy the declared measurement protocol; causal claims remain explicit and contestable.
- **What it opens:** Self-revising constitutions, evidence-driven games, regulatory simulation, and institutions with an inspectable memory.

### 57. A worldwide Bionet of drones, roots, and living infrastructure

Grow a global read/write network from semi-self-sustaining solar-powered organics, electronics, radio, insect-like drones, and fiber-like fungal connections. The ambition is ecological communications infrastructure, not a few more towers.

- **Source:** [HN 19450071](https://news.ycombinator.com/item?id=19450071), 2019-03-21. “A swarm of insect-like drones maintaining a mesh network for client devices to tap into, and tree-shaped data storage towers connected with each other via fiber-optic roots (or a fungus-like substrate [0]) in a global network with a standard protocol for everyone to query/read/write.”
- **Why not then:** Mesh networking assumed fixed radios and grid power; biological growth, swarm maintenance, and networked storage were separate fields.
- **What changed:** Autonomous drones, energy harvesting, delay-tolerant logs like `fn`, printable sensors, and agent-controlled ecology make a hybrid prototype imaginable.
- **A real crack:** A self-deploying mesh with biological and synthetic nodes, local energy budgets, capability-addressed storage, and repair behavior. Machines measure coverage, partition recovery, energy closure, data durability, and ecological effects across seasons and injected failures.
- **What it opens:** Living networks, restorative infrastructure, autonomous environmental observatories, and communications that become part of an ecosystem.

### 58. N-modular computers that vote on reality itself

Run independent implementations on different languages and stacks, compare every network-visible action, and treat disagreement as evidence about either code or specification. Extend N-version programming into a small, formally guarded protocol for collective computational truth.

- **Source:** [HN 50234078](https://news.ycombinator.com/item?id=50234078), 2026-10-25. “And any network packet emitted by one of the implementation that won't match the others shall be suspicious and cause for an inquiry.”
- **Why not then:** Independent implementations were prohibitively expensive, and ordinary voting hid specification errors or tolerated correlated implementations.
- **What changed:** Agent swarms can generate genuinely different implementations; Lean and `compiler-audit` can attack shared assumptions; succinct receipts can expose every divergence.
- **A real crack:** A deterministic replica network with semantic differencing, quarantine, forensic replay, and a minimal verified voter. Machines inject faults and ambiguous inputs, requiring detection of behavioral divergence and explicit classification of spec gaps rather than silent majority rule.
- **What it opens:** Self-auditing infrastructure, executable specification discovery, robust agent-built systems, and distributed worlds with no single privileged implementation.

### 59. A universal reverse-engineering layer for all running software

Make every proprietary system inspectable and modifiable enough that undocumented behavior cannot hold its users hostage. Combine binary analysis, UI observation, protocol inference, and reimplementation into a general hostile-legacy instrument.

- **Source:** [HN 50228916](https://news.ycombinator.com/item?id=50228916), 2026-10-25. “I look forward to the world where all software is either open source, or at least reverse engineerable to the point where you no longer have nonsense like this.”
- **Why not then:** Reverse engineering was artisanal, every target needed a specialist, and vendors could change opaque interfaces faster than volunteers could understand them.
- **What changed:** Patient agent swarms, `don`'s bit-exact methodology, `compiler-audit`, and cheap emulation can make analysis cumulative and continuous.
- **A real crack:** A living corpus of executables, traces, inferred state machines, and compatible replacements with proof/test evidence. Machines run differential campaigns against original binaries and devices, localize every mismatch, and regenerate analyses when versions change.
- **What it opens:** Liberated devices, permanent software preservation, protocol archaeology, and user-controlled computational environments.

### 60. A safe evolutionary ecology of mutating programs

Turn the old self-copying-script experiment into a real digital biosphere: mutation, reproduction, resource limits, ecological interaction, and environmental perturbation inside a capability sandbox. The target is open-ended behavioral evolution, not an accidental fork bomb.

- **Source:** [HN 830928](https://news.ycombinator.com/item?id=830928), 2009-09-18. “I made a Python script that copied itself and launched the copies (It had the ability to mutate too though by randomly changing the copies). I thought eventually it would evolve into a sentient being. But it would just tie up all my resources and freeze the computer.”
- **Why not then:** Arbitrary source mutation almost always broke programs, there was no fitness landscape or ecology, and the host had no resource containment.
- **What changed:** Structured genetic operators, capability sandboxes, GPU populations, and automated behavioral phenotyping can make code evolution scientifically searchable.
- **A real crack:** An isolated evolutionary runtime with typed mutations, metabolic compute budgets, predation/cooperation, and complete lineage capture. Machines detect heritable novel capabilities across independent runs and verify that no organism can exceed its authority or resource niche.
- **What it opens:** New algorithms, artificial immune ecologies, evolutionary games, and a substrate between neural networks and hand-written logic.

### 61. A temporal compatibility machine for the entire web

Run modern sites in a controlled remote browser and project their behavior into the poorest possible client—even Netscape 2 through screenshots and image maps. Then generalize the trick into a verified compatibility layer across eras, devices, and interfaces.

- **Source:** [HN 77853](https://news.ycombinator.com/item?id=77853), 2007-11-09. “We can take a URL in from a web form, and spit out a jpeg of the screen, as an Imagemap. The browser gets back something simple which it understands, and which works everywhere.”
- **Why not then:** It was an abandoned side project, remote rendering was costly, and compatibility was treated as the page author's burden rather than infrastructure.
- **What changed:** Cheap browser farms, agents, Wasm, and deterministic replay can maintain a whole matrix of ancient and future interfaces.
- **A real crack:** A semantic remote-session compiler that emits image maps, HTML, voice, terminal, or agent APIs from the same live web state. Machines drive equivalent journeys through old and modern clients and compare resulting server-visible actions and information availability.
- **What it opens:** Universal digital preservation, browsers on arbitrary devices, adversarial legacy interoperability, and a web whose past never becomes unusable.

### 62. Map the entire ocean floor as an inverse problem

Build a planetary observatory that fuses sonar, satellite gravity, autonomous vehicles, tides, and sparse physical samples into a continuously updated three-dimensional ocean model. The output should include uncertainty and revisit priorities, not a deceptively complete-looking map.

- **Source:** [HN 8222351](https://news.ycombinator.com/item?id=8222351), 2014-08-25. “Map the ocean floor.”
- **Why not then:** Survey vessels were expensive, data remained fragmented, and autonomous underwater sensing lacked endurance and coordination.
- **What changed:** Long-lived drones, cheap satellite data, GPU tomography, and agent-operated fleet planning can combine indirect and direct observations globally.
- **A real crack:** A public bathymetric posterior and an active-learning fleet scheduler. Machines inject synthetic terrain into real measurement pipelines, score held-out transects and calibration, and choose missions by expected information gained per unit energy.
- **What it opens:** New geology and biology, habitat models, navigation independent of satellites, and an enormous physical environment for autonomous exploration.

### 63. Aquaponic farms managed like server fleets

Treat food production as a living distributed system: warehouses full of instrumented aquaponic racks, declarative crop environments, automated interventions, and continuous scientific experiments. Keep the biology stochastic and make every recipe evidence-producing.

- **Source:** [HN 5288177](https://news.ycombinator.com/item?id=5288177), 2013-02-26. “Food (all aspects):- use warehouses to build automated aquaponics food farms managed like servers (the info available on this stuff is not exactly scientific)”
- **Why not then:** Sensors, biological knowledge, and control systems were immature, while each farm encoded local tacit practice rather than reproducible experiments.
- **What changed:** Cheap sensing, robotic handling, probabilistic digital twins, and agent operators can run statistically designed crop experiments continuously.
- **A real crack:** A capability-safe farm runtime where crop programs specify light, nutrients, water, microbiome, and harvest policies. Machines reconcile mass/energy flows, detect sensor drift, and score prospective yield, nutrition, resilience, and resource use across independent racks.
- **What it opens:** Closed-ecology research, local biological manufacturing, autonomous habitats, and agriculture as an open experimental science.

### 64. A scalable due-process machine

Apply computational reasoning to legal claims, evidence, precedent, and procedure so that seeking justice is not orders of magnitude slower and more expensive than publishing an accusation. Build support for proof and contestation, not automatic punishment.

- **Source:** [HN 942438](https://news.ycombinator.com/item?id=942438), 2009-11-15. “Now, imagine a world where you can find all the people retweeting 'illegal' information just as easilry as searching on Google and the cost of suing was just as marginal as retweeting itself. Maybe the system was aided by artificial intelligence (one of my college professors was researching the subject of application of AI in legal reasoning).”
- **Why not then:** Courts scaled through human labour, legal data was inaccessible, and legal reasoning tools could not manage evidence and contested interpretation.
- **What changed:** Agents can parse entire corpora, formal rules can expose procedure, and cryptographic evidence logs can preserve provenance across jurisdictions.
- **A real crack:** An adversarial legal workbench that constructs the strongest case for each side, tracks authority and evidence, and forces every procedural right into the executable workflow. Machines test citation validity, consistent treatment of synthetic precedents, deadline compliance, and detection of contrary authority.
- **What it opens:** Affordable defense, experimental courts, formal regulatory systems, and a societal-scale application for semantic law.

### 65. A completely open, executable automobile

Build a car whose mechanical, electrical, firmware, diagnostic, and manufacturing knowledge is public and linked into one living model. The object is not just open-source drawings; it is an inspectable vehicle that can explain and verify its own behavior.

- **Source:** [HN 10046414](https://news.ycombinator.com/item?id=10046414), 2015-08-12. “A bit more realistically, I would build an open source car company. I mean, a car which is 100% documented and documentation publicly available. with all the diagnostic tools and information how to use them available publicly.”
- **Why not then:** Automotive knowledge was partitioned among suppliers, certification artifacts were static, and open hardware stopped at scattered CAD files.
- **What changed:** Agents can reverse engineer and document every subsystem, `obend` can verify controllers and RTL, and simulation can connect design to physical tests.
- **A real crack:** A vehicle digital twin linking every observed sensor and actuator to source, models, diagnostics, and manufacturing provenance. Machine-in-the-loop tests compare predicted and physical responses, while proof checks cover safety invariants and every fault code explains its evidence.
- **What it opens:** Repairable physical computing, open mobility platforms, certified vehicle experimentation, and a model for other complex machinery.

### 66. A programmable radio commons with enforceable etiquette

Create spectrum where arbitrary applications can coexist under public, machine-enforced rules for identity, rates, interference, and listening. Treat wireless capacity as a computational commons rather than a collection of fixed-purpose allocations.

- **Source:** [HN 8222699](https://news.ycombinator.com/item?id=8222699), 2014-08-25. “The current lack of freely usable spectrum is a huge bottleneck to lots of innovation. You often see WiFi get abused since it is the closest thing we have to a "use for anything" spectrum, BlueTooth and NFC both have too many inherent limitations.”
- **Why not then:** Radios had hard-coded protocols, regulation assumed static uses, and nobody had the distributed measurement needed to police a flexible commons.
- **What changed:** Software-defined radio, capability-secure runtimes, zero-knowledge compliance receipts, and agent-designed protocols can make etiquette executable.
- **A real crack:** A sandboxed radio stack with verifiable duty-cycle, power, routing, and coexistence policies plus a public interference map. Machines attest protocol compliance, measure hidden-node and jamming behavior, and prove that low-priority delay-tolerant traffic yields correctly.
- **What it opens:** Community networks, novel vehicle and sensor protocols, resilient emergency communication, and a physical layer for the Bionet.

### 67. Authenticated planetary navigation without GPS

Design a redundant worldwide positioning system from independent terrestrial beacons, local inertial/visual measurements, and authenticated time/range signals. It should degrade gracefully under spoofing, war, constellation loss, and foreign control rather than inherit GPS's central assumptions.

- **Source:** [HN 6123190](https://news.ycombinator.com/item?id=6123190), 2013-07-29. “You probably could design a redundant, tough, reliable, world wide (or at least, wide range) autonomous navigation system. It would not look anything like GPS. It would probably look a heck of a lot like a weird cross between the VOR system and authenticated LORAN.”
- **Why not then:** GPS was good enough to suppress alternatives, while a new beacon infrastructure and cryptographic protocol demanded coordinated public investment.
- **What changed:** Software radio, cheap precision clocks, open maps, sensor fusion, and formal protocol verification make a federated alternative buildable and testable.
- **A real crack:** A navigation protocol and simulator combining authenticated LORAN-like ranges, visual terrain, inertial data, and independent clocks. Machines run spoofing/jamming campaigns and measure position-error distributions, time-to-alert, coverage, and continuity during total satellite loss.
- **What it opens:** Resilient robotics, trustworthy geolocation, independent regional infrastructure, and a physical foundation for verified world models.

## The ten I most want attempted

These are chosen for the size of the new territory they open, not for tidiness of execution.

1. **#14 — Molecular soup to galactic intelligence.** This is the largest executable question in the catalogue: can complexity create its own levels? The combination of multiscale simulation, formal replay, and agent-directed experiment design is exactly the machinery needed to make open-ended evolution observable.
2. **#1 — A predicate-database universe for software.** This turns `obend`, `fn`, `svenvs`, and the agent swarms into one cumulative scientific instrument. Once code, proofs, execution, and optimization share a logical memory, every later project gets a different kind of computer.
3. **#22 — Finish the virtual worm.** Closure on *C. elegans* would expose what is actually missing from brain emulation and cell biology instead of letting both fields hide behind future human uploads. `chreatures` makes the behavioral side unusually ready for a serious assault.
4. **#23 — A verified laboratory compiler.** This points formal methods at wet reality without denying noise, human handling, or hostile equipment. It turns biology into a domain where agents can design experiments whose results remain computationally meaningful.
5. **#6 — Verified Powerplay.** An agent that invents the next problem at the edge of its competence and proves each acquired skill is a concrete path into open-ended machine development. It also forces self-improvement to produce artifacts that other machines can inspect.
6. **#27 — A universal inverse-physics workbench.** This is the missing bridge from simulation to noisy reality. A common calculus for forward models, discretization, posterior inference, and experimental evidence would unlock dozens of physical fields at once.
7. **#28 — A self-replicating asteroid industry.** Industrial closure is a hard, measurable claim and therefore the right way to attack a seemingly astronomical vision. The parts/process/accounting system would be valuable even before the first off-world deployment.
8. **#36 — Actually engineer the launch loop.** It promises orbital economics without waiting for a magical material, and its known dangers are precise enough to simulate and falsify. A complete independently checked reference design would be a real object where discussion currently stands.
9. **#5 — Machine-checkable Nomic.** This combines games, law, proof, self-modification, and adversarial institution design in one perfectly suited arena. It can discover general principles of self-amending systems long before anyone trusts those systems with a state.
10. **#10 — The machine-checkable mathematical multiverse.** The labour barrier has fallen, and the result should be a landscape of foundations and translations rather than a monolithic library. It becomes a discovery engine for analogies, missing lemmas, and executable Soviet mathematics as well as a correctness archive.

## Threads and corners left for the next hunter

- **[HN 50225695 — “We should be more ambitious with the software we build”](https://news.ycombinator.com/item?id=50225695):** 780-comment thread. I read the longest comments and mined N-modular computation and universal reverse engineering; most shorter proposals and the full proof-sharding subthread remain.
- **[HN 5287729 — five uninterrupted years](https://news.ycombinator.com/item?id=5287729):** full 81-row archived tree read. Remaining veins include LFTR and waste processing, a Selectric-feeling modern keyswitch, historical-language LLVM backends, and a cross-system browser.
- **[HN 44506493 — unlimited resources](https://news.ycombinator.com/item?id=44506493):** full archived tree read. Longevity, global rail, reputation without state identity, intentional learning institutions, and the political proposals deserve more development.
- **[HN 10036803 — build anything](https://news.ycombinator.com/item?id=10036803):** full archived tree read. The dense idea comment also proposes distributed AGI, VR operating systems, decentralized institutions, and backyard aeroponic networks.
- **[HN 8190394 — abandoned side projects](https://news.ycombinator.com/item?id=8190394):** 59-comment abandoned-project thread. `story_hn_id` linkage was absent in my query; the next hunter should walk `parent_hn_id` from the root instead of treating that as an empty thread.
- **[HN 4889988 — Nomic](https://news.ycombinator.com/item?id=4889988):** the full discussion includes Agora Nomic, BlogNomic, PerlNomic, courts, assets, privileges, and historical failure modes. Mine the actual rulesets and old judgement calls for formal semantics.
- **[HN 1071913 — Matrioshka brains](https://news.ycombinator.com/item?id=1071913):** resource limits, bandwidth, uploads, and dissemination of megastructure ideas; useful for turning #37–39 into one coherent research programme.
- **[HN 4806059](https://news.ycombinator.com/item?id=4806059) and [HN 4804962](https://news.ycombinator.com/item?id=4804962) — launch loops:** construction bootstrapping, rotor failure energy, and whether the same active structure could transform terrestrial transport.
- **[HN 11444830 — math-aware search](https://news.ycombinator.com/item?id=11444830):** the argument over LaTeX versus MathML, 350-million-formula arXiv conversion, NTCIR corpora, OPMES, Tangent, and structural formula representations is a concrete foundation for #42.
- **[HN 4682951 — Cybersyn](https://news.ycombinator.com/item?id=4682951):** contains both the decentralized Beer interpretation and the warning that the control room manufactured an illusion of understanding. A real implementation should mine both sides.
- **[HN 27472224 — *Permutation City*](https://news.ycombinator.com/item?id=27472224):** Autoverse chemistry, simulated autonomy, self-replicating Life patterns, and simulation escape are still mostly unmined.
- **[HN 31503201 — game wishes](https://news.ycombinator.com/item?id=31503201):** the evolution-simulator finds came from this thread; the rest of the game proposals were not exhaustively read.
- **[HN 48787886 — formula search, 2026 state of the art](https://news.ycombinator.com/item?id=48787886):** pointers to TheoremSearch, its informal/formal theorem graph, ProofSouq, LeanExplore, and Loogle provide current comparison targets rather than reasons to stop.
- **Twitter was not mined.** The next pass should identify public accounts linked from the authors of the strongest HN comments, then search their timelines for longer versions of the same abandoned systems. Use Scry's Twitter-specific timeline relations rather than scanning the whole archive.

