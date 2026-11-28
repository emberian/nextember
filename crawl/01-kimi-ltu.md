# Languages that never were: an expansive LtU / c2 catalogue

Hunting date: 2026-11-27. Primary ground: Lambda the Ultimate (including the Classic archive), with c2 and linked personal sites where the archive reaches them.

This is a catalogue of research programmes and computational realities, not a feasibility-ranked product list. Dates below are the dates of the quoted posts/comments, not the 2026 crawl-observation dates. Quotations preserve the source's spelling and punctuation. A single long thread can supply several distinct finds when its replies propose genuinely different systems.

## Catalogue

### 1. Programs as result spaces; the machine chooses the data structure
A language specifies desired results, algebraic constraints, and performance objectives, while a profiler-driven runtime chooses and continuously changes representations and algorithms. The program is a search space of implementations, not a description of one.

- **Primary source:** [What will programming look like in 2020?, comment 73761](http://lambda-the-ultimate.org/node/4655#comment-73761), 2012-12-25. Ray Dillinger: “New programming languages, accordingly, will need to specify less of specific methods and more of desired results and performance requirements. When and as they do specify specific methods, they will do so behind a ‘choice point,’ where there are many possible implementations to choose from and the system is required to make an automated choice.”
- **Why it did not happen:** Autotuning stayed library-specific; general languages lacked a semantic contract rich enough to make representation changes invisible, and profiling infrastructures were not trusted to make algorithmic decisions.
- **What changed:** GPU/FPGA targets make one fixed representation obviously inadequate; Lean can state observational-equivalence contracts, and agent swarms can generate and differential-test thousands of candidates instead of a human writing a few tuning variants.
- **A real crack:** Extend obend with `choice` regions whose inhabitants include layouts, indices, distributed partitions, GPU kernels, and FPGA pipelines. A machine accepts a choice only after refinement proof plus binary/differential tests, and continuously submits measured Pareto frontiers for latency, energy, memory, and numerical error. The object is a living collection whose physical representation can change without changing its meaning.
- **What it opens:** Programs portable across machines not yet designed; automatic discovery of algorithms rather than mere instruction selection; a marketplace of proved implementation strategies.

### 2. Compilers that produce matter
The endpoint of compilation is a purpose-specific microscopic or mechanical artifact, not a binary. A language describes geometry, actuation, sensing, chemistry, and control as one compiled system.

- **Primary source:** [What will programming look like in 2020?, comment 73699](http://lambda-the-ultimate.org/node/4655#comment-73699), 2012-12-22. Mark Rendle: “We’ll be able to fabricate microscopic, purpose-specific machines, each hardware-programmed to perform its task. Compilers will produce things, not bits.”
- **Why it did not happen:** Design tools fragmented into mechanical CAD, device physics, embedded code, and manufacturing; none shared semantics, and fabrication was too slow for iterative language design.
- **What changed:** Obend already spans Lean, continuous-field physics, GPU kernels, RTL, and bitstreams; `spice-smt-bench` connects netlists to formal enclosures; swarm labor can build the missing cross-domain refinement chain.
- **A real crack:** A compiler from one interaction-combinator/PDE description to a microrobot or soft-machine design, emitting mechanical geometry, sensor/actuator electronics, RTL, control code, and a Lean theorem relating closed-loop behavior across all of them. Verification means the same disturbance scenario is checked symbolically, in high-fidelity simulation, and against measurements from the fabricated artifact.
- **What it opens:** Programmable materials, laboratory organisms built from verified mechanisms, self-redesigning instruments, and a literal computational reality rather than another virtual machine.

### 3. A calculus of interaction patterns
Infer a user’s data model from chosen interaction patterns, or compose a complete interface by backward-chaining from desired interactions. “Computed interaction” becomes the analogue of computed CSS style.

- **Primary source:** [What will programming look like in 2020?, comment 73773](http://lambda-the-ultimate.org/node/4655#comment-73773), 2012-12-26. Ross Judson: “A backwards-chaining language can fit interaction patterns to the data model, with easy specialization/refinement. You might even be able to infer the data model from the selected set of interaction patterns. … Roughly...abstract interpretation, at the level of user intent.”
- **Why it did not happen:** UI frameworks encoded widgets rather than intent, while logic programming and abstract interpretation were never given a serious shared semantics for interactive behavior.
- **What changed:** Swarms can mine and formalize huge corpora of interfaces; obend’s open objects and capabilities can represent interactions; Lean can check that synthesized interfaces preserve authorization, information flow, and domain invariants.
- **A real crack:** A relation library of interaction patterns—compare, negotiate, repair, explore, schedule, contest—compiled simultaneously into graphical, conversational, tactile, and game-world interfaces. A machine checks each against model coverage, capability non-escalation, and executable task suites, and reports counterexample interactions.
- **What it opens:** User interfaces synthesized from intent; a semantics of institutions and games; automatic translation of a tool into an entirely different sensory medium.

### 4. Software as an ecology, not a pile of artifacts
Large systems are organized by ecological and network principles: robust recombinable organisms, observed interactions, selection, and repair replace brittle source-text construction.

- **Primary source:** [What will programming look like in 2020?, comment 73703](http://lambda-the-ultimate.org/node/4655#comment-73703), 2012-12-22. Andrej Bauer: “Programs have to be made robust. They have to become more like auto-parts that can be thrown around, and less like delicate snow-flakes that melt when humans touch them.” He adds: “I think network analysis, machine learning and ecology will govern large-scale organization of software.”
- **Why it did not happen:** The analogy lacked an operational substrate: modules did not carry enough behavioral evidence, capabilities, or measurable fitness to support actual selection and ecosystem dynamics.
- **What changed:** Content-addressed obend objects can carry proofs and observed behavior; `cv` can record every agent interaction; cryptographic receipts make an ecosystem’s history inspectable; swarms supply a real population of competing constructors and repairers.
- **A real crack:** A persistent world of capability-secure software organisms with metabolic budgets, reproduction by variation, predation by adversarial tests, and ecological niches defined by tasks. Lean proves non-negotiable safety laws while selection is free to explore behavior. Success is measured by the evolution of novel compositions that survive unseen tasks and attacks without human patching.
- **What it opens:** Self-healing systems with genuine population dynamics; software biodiversity studies; selection pressure as a programming primitive.

### 5. A planetary code wiki with semantic blast radii
Edit any shared abstraction and immediately learn whose running systems break, why, and which repair preserves their contracts. Library discovery and social coordination become part of the language.

- **Primary source:** [What will programming look like in 2020?, comment 73767](http://lambda-the-ultimate.org/node/4655#comment-73767), 2012-12-26. Sean McDirmid: “What if I could change some code (in a code wiki perhaps) and then get feedback about whose code I broke with my change?”
- **Why it did not happen:** Package registries addressed files and versions, not behavior; builds were not reproducible or sufficiently shareable, and nobody could run the world’s dependents safely.
- **What changed:** Capability sandboxes, content-addressed worlds, cheap parallel compute, proof-carrying interfaces, and agent maintainers make a global executable dependency web conceivable. `cv` and `fn` provide cross-harness history and durable logs.
- **A real crack:** A Merkleized public world in which each definition exposes formal and executable contracts and every dependent is a live, revocable capability. An edit spawns swarm-maintained repair branches and returns a causally precise break graph. A machine verifies claimed repairs by replaying dependents’ traces and checking their proofs.
- **What it opens:** Software maintenance as a continuous planetary experiment; library evolution without version freeze; measurable moral and operational responsibility for upstream changes.

### 6. Declarative programs with commutative, associative, idempotent sentences
An essay-sized program has the composition laws of a logical set: reordering, regrouping, and repeating statements cannot change its meaning, yet it can still express data dependence and observer influence.

- **Primary source:** [What will programming look like in 2020?, comment 73810](http://lambda-the-ultimate.org/node/4655#comment-73810), 2012-12-31. David Barbour: “A language where sentences are commutative, associative, and idempotent could be quite declarative. … If we’re reducing complexity from permutations to combinations, it’s the composition of sentences that matters.”
- **Why it did not happen:** Constraint and temporal-logic languages had pieces of the algebra but did not become general, live, distributed programming environments.
- **What changed:** Lean can enforce the composition laws; interaction combinators and CRDT-like semantics offer implementation routes; GPUs can evaluate enormous unordered sentence populations; agents can help discover usable surface syntax.
- **A real crack:** An obend dialect whose source is a Merkle set of sentences and whose evaluator is proved insensitive to order, grouping, and duplication, with explicit causal/connective sentences where dependence is intended. The gate includes randomized permutation tests, proof of the three laws, and execution of substantial distributed worlds.
- **What it opens:** Programs collaboratively edited without merge conflicts; infinitely shardable evaluation; source code that behaves like a growing body of knowledge rather than a sequence of commands.

### 7. Time and latency as typed physical quantities
Static latency bounds belong in types, alongside explicit duration and buffering, so distributed and interactive programs expose time rather than hiding it behind asynchronous accidents.

- **Primary source:** [What will programming look like in 2020?, comment 73858](http://lambda-the-ultimate.org/node/4655#comment-73858), 2013-01-02. David Barbour: “It is easy to understand buffering - e.g. exactly how long a value hangs around - if you make static latencies part of the type system.”
- **Why it did not happen:** Type systems concentrated on shape and purity while timing was consigned to separate real-time analyses; open networks and interactive media did not fit those analyses.
- **What changed:** Dependent types can carry symbolic deadlines and uncertainty intervals; `fn` supplies durable temporal logs; obend can lower the same timed semantics to GPUs and hardware; simulation can adversarially warp time.
- **A real crack:** A temporal obend where every value has provenance, lifetime, latency envelope, and causal dependencies. Compilation allocates buffering and proves end-to-end response bounds across partitions; a virtual-time runner searches schedules and network delays for counterexamples, then replays the exact failing history.
- **What it opens:** Live programming across light-speed delays; honest distributed simulations; game rules and control laws that treat time as a first-class physical resource.

### 8. Universal, searchable provenance for computation
Every stored and computed value carries a secure, queryable account of what produced it, from what inputs, under which code and assumptions—and provenance search works globally.

- **Primary source:** [What will programming look like in 2020?, comment 73895](http://lambda-the-ultimate.org/node/4655#comment-73895), 2013-01-05. Robbert van Dalen: “Provenance is everywhere: … It’s part of every storage system meta-data. … It’s secure. … It’s queryable. … It’s searchable -- globally.”
- **Why it did not happen:** Provenance systems remained per-application databases; capture overhead, identity, access control, and cross-system semantics were unresolved.
- **What changed:** `fn` and the dregg lineage already provide Merkleized durable events and capabilities; succinct proofs can compress witnesses; agents can translate legacy operations into provenance records.
- **A real crack:** A world tree where every object has a cryptographic causal spine and a rich semantic query language: not merely “which file?” but “which assumption, sensor reading, inference, and person authorized this value?” Verification includes tamper-evident replay, non-omission proofs, and queries spanning independently operated nodes.
- **What it opens:** Auditable science and agent societies; counterfactual recomputation; responsibility and credit attached to ideas rather than commits; provenance-guided debugging of reality-scale systems.

### 9. A language of knobs: continuous program-space geometry
Seek a computational model where small source changes produce small result changes, allowing humans—and perhaps learning algorithms—to perform gradient descent through program structure without abandoning abstraction.

- **Primary source:** [The future of live programming, comment 90485](http://lambda-the-ultimate.org/node/5262#comment-90485), 2015-10-12. Sean McDirmid: “My hypothesis is that continuity in the encoding is key (small change in code = small change in result, basically, can we make something that is friendly to humans doing gradient descent manually?), but this is probably not achievable in practice (the use of an abstraction is never gradual).”
- **Why it did not happen:** Discrete syntax and discontinuous operational semantics offered no useful metric on programs; live programming mostly scrubbed numeric constants instead.
- **What changed:** Differentiable programming, program embeddings, GPUs, and large populations of agent-generated variants supply both continuous machinery and search labor; Lean can mark where discontinuity is semantically essential.
- **A real crack:** A resident calculus with continuous regions, typed discontinuities, and a computable program metric, where editing displays a local sensitivity field and abstractions can be smoothly generalized from examples. A machine maps the actual output response under source perturbations and rejects claims of smoothness where measured jumps contradict them.
- **What it opens:** Navigable program manifolds; direct manipulation of algorithms; hybrid symbolic/neural systems whose abstractions are learnable rather than merely their weights.

### 10. Project concrete executions onto abstract code
A live environment carries the full provenance and future use of a concrete value, then lets the programmer turn a specific execution into a general abstraction. Runtime context is projected onto source rather than confined to separate tests.

- **Primary source:** [The future of live programming, comment 90527](http://lambda-the-ultimate.org/node/5262#comment-90527), 2015-10-17. Sean McDirmid: “I see it more as a process of starting concrete, and then abstracting Bret Victor’s style. … Runtime context can be projected onto abstract code via the IDE.”
- **Why it did not happen:** Debuggers showed values but not semantic ancestry or counterfactual use; editors treated source and execution as separate worlds.
- **What changed:** Deterministic replay, content-addressed worlds, executable Lean contracts, and agents that can propose generalizations make concrete-to-abstract transformation practical to explore at scale.
- **A real crack:** An obend image where every displayed source node is overlaid with selected executions, and dragging a concrete result creates a candidate abstraction plus its inferred pre/postconditions. Swarms test generalizations against recorded and synthesized traces; Lean checks the resulting contract; the UI can always reveal which execution is being projected.
- **What it opens:** Programming by direct manipulation of causality; tests that grow into theories; a bridge from specific game-world events to general laws.

### 11. A declarative meta-compiler that plays the optimization game
Declare compiler passes, interpreters, intermediate forms, native backends, and stochastic cost models; a meta-translator constructs a runtime that searches among them while the program executes.

- **Primary source:** [Have tracing JIT compilers won?, comment 57639](http://lambda-the-ultimate.org/node/3851#comment-57639), 2010-03-09. Thomas Lord: “Perhaps someday people will have worked out enough of the math and done enough of the puzzle solving that you can just declare all of these passes in nice clear ways, let the system help identify the stochastic performance impacts of various passes, and let a meta-translator turn all of these nice clean declarations into static front-ends and gnarly code-generating run-time systems.”
- **Why it did not happen:** Compiler pipelines were hand-engineered, pass correctness was difficult to state compositionally, and online search was seen as unpredictable overhead.
- **What changed:** Obend has one proof spine across CPU, GPU, and RTL; agents can synthesize and prove pass compositions; modern sampling and succinct receipts make an online experimental compiler auditable.
- **A real crack:** A declarative pass algebra with semantic preservation proofs and a multi-objective bandit/search runtime that can rewrite both code and execution strategy. Every selected pipeline emits a proof plus performance distribution; adversarial workloads can force it to expose and escape pathological local optima.
- **What it opens:** Compiler design becomes a scientific search over semantics-preserving worlds; hardware-specific compilers are grown and certified on demand.

### 12. Safe native code as the universal portable bytecode
Constrain x86 or another real ISA enough for static safety, then dynamically translate it for performance. Untrusted native software becomes migratable without adopting a monocultural VM.

- **Primary source:** [Have tracing JIT compilers won?, comment 58219](http://lambda-the-ultimate.org/node/3851#comment-58219), 2010-03-29. Shap: “There is some reason to think that x86 assembler, when subjected to suitable constraints for static safety checking, may be just as portable and safe as Java bytecode. See, for example, MiSFIT. I continue to be surprised that nobody has combined MiSFIT with a suitable dynamic translation technology to recover performance.”
- **Why it did not happen:** Managed VMs won mindshare; binary translation and software fault isolation remained separate specialties, and proofs rarely crossed from checker to translator.
- **What changed:** `don` demonstrates exhaustive binary-oracle methodology; obend lowers to actual hardware; Lean/HOL4 can formalize the accepted ISA subset; agents can lift hostile legacy binaries into typed interaction graphs.
- **A real crack:** A capability-secure, proof-carrying native-object format with a checked translator to RDNA2, RISC cores, x86, and FPGA soft cores. Fuzzers attack the checker, while binary differential execution and Lean refinement proofs establish that translation preserves authority and behavior.
- **What it opens:** A universal executable archaeology format; mobile agents made from existing machine code; gradual liberation of legacy systems without source.

### 13. Extract the runtime itself from proofs
Garbage collectors, schedulers, and loaders are extracted from formal models into a low-level systems language, rather than remaining the unverified swamp beneath verified languages.

- **Primary source:** [HOPL III: Evolving a language in and for the real world, comment 34144](http://lambda-the-ultimate.org/node/2283#comment-34144), 2007-06-10. Paul Snively: “...we’ll be able to extract a garbage collector from something like this to a language suitable for use in developing a low-level runtime system, e.g. BitC.”
- **Why it did not happen:** Extraction produced inefficient or alien code; runtime invariants crossed allocator, compiler, assembly, concurrency, and hardware boundaries that proof tools treated separately.
- **What changed:** CakeML, Lean, HOL4, and obend’s hardware path can share one stack; `compiler-audit` supplies adversarial soundness testing; swarms can undertake the huge invariant library instead of a few PhD students.
- **A real crack:** A resident runtime whose collector, write barriers, stack maps, and concurrent scheduler are synthesized with machine-checked safety and liveness, then lowered to native and RTL implementations. Mutation tests must be caught by the proofs or model; performance is compared against hand-tuned collectors under adversarial live heaps.
- **What it opens:** A trustworthy foundation for self-modifying images; custom memory semantics per world; garbage collection as a verified distributed protocol rather than a runtime secret.

### 14. A grand unified theory of in-the-small and in-the-large reasoning
One formalism connects input/output correctness with emergence, competition, coordination, environmental effects, and system purpose. The local proof and the planetary behavior cease to be different intellectual worlds.

- **Primary source:** [seL4: Formal Verification of an Operating-System Kernel, comment 60447](http://lambda-the-ultimate.org/node/3916#comment-60447), 2010-06-25. David Barbour: “There is no consensus on any ‘unified’ theory for reasoning about both holistic or in-the-large properties ... and ... in-the-small properties.” Earlier, [comment 60445](http://lambda-the-ultimate.org/node/3916#comment-60445): “Someday we might have tools and models and ‘Grand Unified Theories’ that support both sorts of reasoning.”
- **Why it did not happen:** Program logics, process calculi, economics, control, and stochastic modeling each chose incompatible primitives; composition across scales remained labour-intensive.
- **What changed:** Lean can host the shared categorical semantics; `leanuweave` already studies invariance and confluence; agent swarms can construct the enormous example/theory corpus; simulation and proof can exchange counterexamples.
- **A real crack:** A two-level obend logic in which local refinements induce morphisms between open, interacting world models, with theorems identifying when local guarantees compose into global invariants or fail through feedback. Every purported bridge comes with executable worlds exhibiting both the theorem and its boundary cases.
- **What it opens:** Formal theories of ecosystems, markets, games, and societies with executable inhabitants; verification of emergence rather than its mere observation.

### 15. A program logic for concatenative, self-extending machines
Forth’s compiler, parsing state, quotation-like mechanisms, and self-modification receive a real compositional logic. Extreme metaprogramming becomes more provable, not less.

- **Primary source:** [seL4 thread, comment 59760](http://lambda-the-ultimate.org/node/3916#comment-59760), 2010-05-12. Neel Krishnaswami: “I don’t think anyone has given a program logic for Forth itself, but there has been a fair amount of work on program logics for self-modifying code. (At the low level, you need to understand it to verify things like bootloaders, and at the high level you need it to verify things like MVC frameworks.)”
- **Why it did not happen:** Proof researchers preferred languages whose syntax and phase structure were already tame; Forth’s tiny implementations hid an unusually large semantic surface.
- **What changed:** Modern separation logic, Iris-style higher-order reasoning, and machine-checked self-modifying-code models are stronger; `svenvs` gives a concrete self-upgrade setting; agents can mechanize the many small definitions.
- **A real crack:** A verified concatenative image whose parser, compiler, dictionary, and executing words all inhabit one higher-order logic. The machine must prove example programs involving immediate words and self-redefinition, compile the checker to a tiny native core, and survive `compiler-audit`-style attacks on phase confusion.
- **What it opens:** Trustworthy bootstrapping from nearly nothing; live systems whose extension mechanisms have mathematical laws; a viable foundation for resilient machines after software collapse.

### 16. Managed time as a general language feature
Rollback, reorder, replay, and incrementally revise execution under arbitrary edits, making state updates appear simultaneous and making program history as manageable as memory.

- **Primary source:** [Programming with Managed Time](http://lambda-the-ultimate.org/node/4910), 2014-03-26. Sean McDirmid quoting the Onward! abstract: “Just as many languages now manage memory to unburden us from properly freeing memory, they should also manage time to unburden us from properly ordering updates to memory.” The abstract adds: “Glitch is fully live: program executions can be replayed in an IDE and are incrementally revised under arbitrary code changes.”
- **Why it did not happen:** Glitch remained a specialized research prototype; arbitrary imperative effects, external I/O, performance, and code migration resisted a general implementation.
- **What changed:** `resequence-rs`, `don`, Merkle logs, deterministic binary replay, and obend’s live objects are exactly the missing pieces; GPU parallelism makes large replay searches cheaper.
- **A real crack:** A world where time is an editable data structure: causal alternatives, retroactive code edits, and physical I/O boundaries all have explicit semantics. The machine verifies glitch-freedom under arbitrary update orders and reproduces historical states bit-for-bit while measuring incremental recomputation.
- **What it opens:** Retrocausal games as programming environments; debuggers that negotiate alternate histories; simulations in which laws can evolve without erasing their past.

### 17. Partial failure as a geometry of lifetimes
Replace exception propagation with duration coupling, spatial idempotence, causal commutativity, and transparent failover. Programs are overlay networks whose regions can disappear, hand off, and heal without corrupting the whole.

- **Primary source:** [Exceptional syntax, comment 82835](http://lambda-the-ultimate.org/node/1193#comment-82835), 2014-11-01. David Barbour: “Programming in RDP is like programming with overlay networks as the main abstraction, with easy process control and transparent failover due to duration coupling, spatial idempotence, causal commutativity, and reactivity.”
- **Why it did not happen:** Mainstream languages made failure a control-flow event and distribution an library concern; the proposed invariants required redesigning both.
- **What changed:** Capability Merkle nodes, delay-tolerant `fn`, deterministic simulation, and formal confluence work provide a substrate; swarms can enumerate failure regimes far beyond handwritten chaos tests.
- **A real crack:** An RDP-flavoured obend world with formal lifetime regions and authority-aware handoff. A scheduler adversary partitions, duplicates, delays, and kills every region; Lean proves which observations remain stable, and the runtime must demonstrate live upgrade and failover under those schedules.
- **What it opens:** Systems with no global crash boundary; mobile worlds that survive hardware churn; graceful degradation as an algebraic property.

### 18. Events that persist, develop, and have aftermaths
Model weddings, fires, battles, and earthquakes as evolving intervals whose useful lifetime is informational, not instantaneous event packets. Demand-driven stream networks optimize dissemination of those living events.

- **Primary source:** [Seeking broad survey of wide range of concurrency idioms, comment 51476](http://lambda-the-ultimate.org/node/3637#comment-51476), 2009-10-15. David Barbour: “Most ‘events’ (weddings, forest fires, battles, earthquakes, toilet flushes) have lifetimes, and have a status that varies over this lifetime. … Or, put another way, the lifetime of an event is for as long as information about it remains interesting.”
- **Why it did not happen:** Complex-event processing inherited database tuples and message-queue instants; UIs and physical processes did not fit either.
- **What changed:** Incremental relational runtimes, GPU simulation, provenance logs, and typed time can represent evolving phenomena directly; agents can maintain semantic interest and retention policies.
- **A real crack:** A temporal world algebra in which every phenomenon has extent, phases, observers, provenance, and an aftermath relation, compiled to demand-driven multicast. Tests inject realistic processes and verify that every live view is consistent, every retention decision is justified, and no observer sees impossible orderings.
- **What it opens:** Simulation of social and physical reality without event-ification; game mechanics based on consequences unfolding over years; scientific observatories as living query worlds.

### 19. A metacircular zero-operand network computer
The instruction cache is the network; a tiny combinatorial instruction substrate bootstraps a decentralized, reconfigurable, redundant machine rather than another register-machine stack.

- **Primary source:** [I’ve run out of programming languages to study, comment 64250](http://lambda-the-ultimate.org/node/4186#comment-64250), 2011-01-22. Craig Overend: “I’d be interested to hear of anything like Nock or anything close to a metacircular zero-operand combinatorial instruction set computer.” He extends Henry Baker’s proposal to “view the instruction buffer cache as the network that bootstraps the network.”
- **Why it did not happen:** Minimalist esoteric machines and content-centric networking stayed separate; hardware was not dynamically reconfigurable enough and performance evaluation was primitive.
- **What changed:** Obend has interaction-combinator leaves and FPGA lowering; content-addressed dregg worlds supply distribution; large build boxes can evolve and formally compare implementations.
- **A real crack:** A network-native ISA whose only objects are combinators and capabilities, with the same reduction law implemented in Lean, Rust, GPU, RTL, and across physically partitioned nodes. It must self-host its checker and demonstrate computation migrating during execution without changing the reduction result.
- **What it opens:** Self-assembling computation, minimal trust roots, machines that grow by exchanging instructions rather than loading programs.

### 20. Typed open programming as a planetary image
Alice imagined one coherent ML extension for independently created components, dynamic import/export in running programs, untrusted-code safety, network distribution, and concurrency. The ambition is the union, not another feature checklist.

- **Primary source:** [Alice Through the Looking Glass](http://lambda-the-ultimate.org/node/440), 2004-12-22. The quoted Alice description: “Our understanding of open programming includes the following main characteristics: Modularity ... Dynamicity ... Safety ... Distribution ... Concurrency.” It explicitly includes the ability “to import and export software blocks in running programs” and “to safely deal with unknown or untrusted software blocks.”
- **Why it did not happen:** Alice’s custom SEAM VM consumed implementation effort, while typed module migration and secure open distribution each became separate ecosystems.
- **What changed:** Obend’s typed open objects, capability dregg nodes, verified storage, and hardware lowering can unify them; agents can port large bodies of components and prove compatibility.
- **A real crack:** A persistent typed image spanning machines, where every module can be inspected, revoked, migrated, upgraded, and invoked without stopping the world. Verification covers serialization fidelity, authority confinement, version refinement, and live execution across hostile nodes.
- **What it opens:** A real Smalltalk image at internet scale; markets in running behavior; software that circulates as safely as data was supposed to.

### 21. Interactive computation as a first-class mathematical reality
Instead of forcing a continuously observing, acting system into a function from all possible inputs to outputs, develop models whose native object is an ongoing protocol with an environment.

- **Primary source:** [The Church-Turing Thesis: Breaking the Myth](http://lambda-the-ultimate.org/node/1038), 2005-10-09. The submitted paper excerpt states: “The function-based behaviour of algorithms does not capture all forms of computation. For example, as explained in [Weg97], interactive protocols are not algorithmic.”
- **Why it did not happen:** The thread exposed both a real modeling gap and exaggerated extra-Turing claims; the controversy obscured the constructive programme of giving interaction precise, testable semantics.
- **What changed:** Modern process semantics, game semantics, coinduction, dependent types, and embodied simulation can make the useful distinction rigorous without claiming magical oracles.
- **A real crack:** A calculus of open persistent computation where an agent’s history, sensors, actuators, and partially observable environment are constitutive. Lean proves equivalences between interactive strategies; simulated worlds test whether those equivalences preserve behavior under unforeseen but admissible environment histories.
- **What it opens:** A foundation for embodied agents and open worlds; formal comparisons of protocols that cannot be expressed honestly as closed functions; computational models of scientific inquiry.

### 22. Intentional Programming without the text regime
A program is a graph of references to named intentions, parameterized into structures, with arbitrarily many editable projections and semantics-preserving transformations. No projection is privileged as “the source.”

- **Primary source:** [Intentional Programming Overview, LtU Classic message 3860](http://lambda-the-ultimate.org/classic/message3860.html), 2002-07-29. Quoted from the overview: “Every node in any source graph referring to this unique node is an instance of this intention. The three well-known sub-branches parameterize the instance. ... There are only two composition rules, namely referencing and parameterization.”
- **Why it did not happen:** The project was proprietary and patented, its ambitious environment never escaped, and later structured editors generally reproduced text-language limitations.
- **What changed:** Content addressing gives intentions stable identity; obend’s elaborator and proof spine can enforce transformation semantics; agents can construct domain projections on demand; GPUs can render enormous live graphs.
- **A real crack:** A public intentional world in which definitions are semantic nodes and every view—text, circuit, proof, game object, geometry—is bidirectional. The machine round-trips edits through all projections, detects ambiguous intent, and proves every lowering against the shared graph.
- **What it opens:** Programs viewed as mathematics by one inhabitant and as worlds by another; collaborative languages that evolve new notation without forking semantics.

### 23. Error-correcting source code
Treat fragility as a measurable language property: a small mutation should not silently produce a valid program with drastically different meaning. Deliberate redundancy and context can make notation robust like natural language.

- **Primary source:** [A Clockwork Orange: Nadsat, LtU Classic message 10255](http://lambda-the-ultimate.org/classic/message10255.html#10288), 2003-12-07. Peter Van Roy: “For programming languages, changing even a single character usually changes the meaning drastically. ... Explicitly reducing fragility has never been an explicit design goal as far as I know. By ‘fragility’ I mean that a simple change results in a legal program with different behavior.”
- **Why it did not happen:** Language design optimized terseness and parseability; error-correcting codes and human semantic context were not integrated into syntax and elaboration.
- **What changed:** Agents can infer likely intent but can be constrained by checked evidence; Lean can verify redundancy; large mutation campaigns can measure semantic distance instead of guessing.
- **A real crack:** An obend notation with embedded checks, semantic fingerprints, contextual repair proposals, and a formal metric relating edit distance to behavior distance. A machine exhaustively mutates small programs and larger sampled corpora, requiring silent drastic changes to become rare, visible events.
- **What it opens:** Robust transmission of software across noisy media; programming by approximate human expression without hidden hallucination; languages suitable for durable civilizational archives.

### 24. Typestate for whole worlds, not just files and locks
Protocols, resources, physical devices, agents, and distributed conversations carry evolving states whose legal transitions are checked and composed. Typestate becomes the central ontology of a living system.

- **Primary source:** [The Rust Language, comment 60887](http://lambda-the-ultimate.org/node/4009#comment-60887), 2010-07-19. Shap: “Rob Strom and Shaula Yemini ... would be the first to acknowledge that typestate has never been adequately explored as a core element of a programming language.”
- **Why it did not happen:** Rust moved toward ownership and borrowing; earlier typestate systems remained annotation layers, with little support for open distribution or dynamic worlds.
- **What changed:** Lean dependent states, obend open objects, capabilities, and persistent event logs can carry dynamic protocol evidence; synthesis agents can generate protocol implementations and counterexamples.
- **A real crack:** A world whose types are explicit state machines with spatial and temporal extent, supporting partial failure and live upgrade. Every transition lowers to executable code and a Lean proof; model checking and adversarial distributed replay establish that no composition reaches a forbidden state.
- **What it opens:** Verified institutions, scientific protocols, machines whose physical mode and authority cannot drift apart, games built from enforceable narrative logic.

### 25. Open distributed capabilities with no trusted center
Security spans distribution, integration, maintenance, retirement, human delegation, and mutually hostile administrative domains. No shared kernel or administrator is assumed—even for device drivers.

- **Primary source:** [Capability-based security; how does it work?, comment 59358](http://lambda-the-ultimate.org/node/3930#comment-59358), 2010-04-28. David Barbour: “We’ll never have in-the-large security without focusing on the open distributed systems case. We should not assume a common trusted kernel, or administrator... not for applications, and not even for device drivers.”
- **Why it did not happen:** Capability systems were usually evaluated inside one OS; distributed identity, revocation, resource accounting, and human authority transfer were treated as somebody else’s layer.
- **What changed:** Dregg/minidregg capabilities, threshold PQ signing, verified dataplanes, durable logs, and succinct receipts can compose the whole lifecycle rather than merely secure IPC.
- **A real crack:** An open world where capabilities cross humans, devices, organizations, and hardware enclaves, with explicit delegation and retirement histories. Machines attempt forgery, replay, confinement escape, and administrative compromise; global claims are checked by independent nodes without trusting a common root.
- **What it opens:** Houyhnhnm computing across actual institutions; secure agent commerce; physical actuators governed by transferable mathematical authority.

### 26. Xanadu completed: two-way, versioned, transclusive reality
Build the hypertext the Web deliberately did not: stable two-way links, quotations traceable to their origins, native version management, and rights management, all on a ZigZag-like nonhierarchical structure.

- **Primary source:** [Ted Nelson’s ZigZag, comment 1731](http://lambda-the-ultimate.org/node/233#comment-1731), 2004-09-01. Ted Nelson, quoted by Manu Simoni: “HTML is precisely what we were trying to PREVENT-- ever-breaking links, links going outward only, quotes you can’t follow to their origins, no version management, no rights management.”
- **Why it did not happen:** The passive, permissionless, one-way Web spread before Xanadu’s integrated design; later systems added pieces as overlays without changing the document substrate.
- **What changed:** Merkle logs, capabilities, PQ threshold signatures, and proof-carrying storage directly implement persistent identity and authority; agents can convert enormous legacy corpora while retaining provenance.
- **A real crack:** A `fn`-backed world in which every span is addressable, every quotation remains live to its source, every link is a capability with two ends, and every edit forms a queryable version manifold. A machine verifies transclusion fidelity, link persistence under hostile mirrors, and authorization without a central publisher.
- **What it opens:** Literature, code, science, and games sharing one historical medium; arguments that cannot silently lose their evidence; genuinely navigable computational memory.

### 27. A logic that is honestly its own metatheory
A self-representing logic can quote and evaluate its own provably total terms, while universe levels make the limits explicit; metaprogramming includes arbitrary folds and alternative semantics, not just a built-in `eval`.

- **Primary source:** [Self-Representation in Girard’s System U, comments 86890–86891](http://lambda-the-ultimate.org/node/5176#comment-86891), 2015-06-18. Matt M: “The logic is able to construct a model for any of its terms, but not able to quantify over all of them in one proposition.” He continues: “It lets my logic serve as its own meta-theory.” Blaisorblade’s adjacent comment stresses the need for “arbitrary folds on terms, not just evaluation.”
- **Why it did not happen:** Gödelian obstruction encouraged a single reflective tower or an unsafe builtin; the details of a sound, usable self-encoding were left unfinished.
- **What changed:** `svenvs` demonstrates frozen-checker self-upgrade; cubical and universe-polymorphic proof tools are stronger; agent swarms can mechanize the nested encodings and attack vacuity.
- **A real crack:** An obend reflective kernel that constructs internal models for its terms, computes arbitrary term folds, and emits the exact universe/termination evidence needed at every reflective depth. A machine tests reflection by comparing internal and external execution and proves no hidden `eval` axiom or circular justification exists.
- **What it opens:** Self-describing mathematical worlds; proof assistants that inspect and improve their own semantics; metacircular computation without an unexamined metalanguage.

### 28. Multiple dispatch across hostile distributed capabilities
Reconcile open multiple dispatch with object capabilities and distribution, rather than assuming a global type hierarchy or a trusted process.

- **Primary source:** [Clojure’s Solutions to the Expression Problem, comments 62973 and 63040](http://lambda-the-ultimate.org/node/4136#comment-63040), 2010-11-17. David Barbour: “MD has never been reconciled with the object capability model or distributed programming.” The follow-up is blunt: “I’ve not seen any papers on the subject specifically (MD + ocap or MD + distribution).”
- **Why it did not happen:** Dispatch research assumed shared runtime tables; capability systems emphasized explicit messages; no one built the semantics joining open extensibility to remote authority.
- **What changed:** Obend’s open-recursive prototypes and dregg capabilities can represent dispatch as a constrained protocol; Lean can prove non-escalation; agents can enumerate adversarial method combinations.
- **A real crack:** A distributed multimethod system where method discovery is itself capability-limited, specificity has deterministic cross-node semantics, and no added method silently changes another principal’s authority. Verification includes partition, version skew, malicious overlapping methods, and proof that dispatch remains confluent or explicitly negotiated.
- **What it opens:** Extensible protocols without global coordination; agent ecosystems where new behavior can be introduced without opening a security hole.

### 29. Curry–Howard–Montague: natural language joins the correspondence
Add natural-language semantics as a genuine column beside computation, logic, and topology, producing a translation calculus rather than vague English-like syntax.

- **Primary source:** [The Three Laws of Programming Language Design, comment 75533](http://lambda-the-ultimate.org/node/4754#comment-75533), 2013-06-02. Chris Oliver: “I’ve often hoped that Curry-Howard will someday have a ‘column’ based on natural language in addition to logic, computation, topology, etc - a ‘Curry-Howard-Montague’ if you will - that would provide all of us with a ‘true’ Rosetta Stone.”
- **Why it did not happen:** Formal semantics, type theory, and programming languages shared fragments but not a common executable account of context, presupposition, reference, and ambiguity.
- **What changed:** Dependent type theories can host Montague-style semantics; LLM agents can propose readings while Lean rejects unsupported ones; interactive worlds provide referents and speech-act effects.
- **A real crack:** A bidirectional calculus among natural-language discourse, dependent propositions, and executable world changes, with explicit ambiguity sets and discourse state. A machine tests paraphrase, entailment, presupposition, and action equivalence across a large annotated/adversarial corpus, never accepting a fluent but unproved reading.
- **What it opens:** Laws and specifications that are simultaneously human literature and executable mathematics; conversation as a precise programming operation; translation between human and machine ontologies.

### 30. Defeasible formal specifications for an open world
Specify software that scrapes, senses, and acts under missing information using temporal, probabilistic, and non-monotonic logic; revise the process when the world violates expectations instead of pretending the specification was closed.

- **Primary source:** [seL4 thread, comment 60405](http://lambda-the-ultimate.org/node/3916#comment-60405), 2010-06-24. Paul Snively: “The fact that we lack enough information about the outside world that our software interacts with doesn’t mean ... that that outside world can’t be modeled and contended with by a formal specification. It just means that that formal specification will need to rely on temporal logic or probability theory or some other defeasible/non-monotonic form of formal description.”
- **Why it did not happen:** Verification culture favored fixed closed specifications; probabilistic and defeasible logics lacked an executable refinement path to running systems.
- **What changed:** Measure-theoretic probability, modern probabilistic programming, sensor simulation, Lean, and agent-generated evidence can be combined; `fn` preserves revision history.
- **A real crack:** A living specification object containing beliefs, guarantees, surprise thresholds, and lawful revision operators. An embodied agent runs in open simulated worlds; the machine distinguishes proved invariants from probabilistic claims, calibrates predictions, and verifies that every revision follows the declared epistemic policy.
- **What it opens:** Verified exploration rather than verified obedience; robots and scientific agents whose specifications can learn without silently becoming different specifications.

### 31. The pluralistic substrate: document, database, language, and image at once
A complete persistent programming world has direct manipulation, live programming, and no hard user/programmer divide; its unresolved challenge is to be statically typed, database-founded, collaborative, and pluralistic without reintroducing the stack.

- **Primary source:** [Substrates vision statement](https://alarmingdevelopment.org/?p=1842), 2025-05-12. Jonathan Edwards defines a substrate as “a complete and self-sufficient programming system” with persistent state and direct manipulation, and summarizes it as “a WYSIWYG document, DB, & PL in one.” His research questions include: “Can a substrate be pluralistic?” and “Substrates have been built upon PLs ... How about building upon a DB instead?”
- **Why it did not happen:** Smalltalk, HyperCard, spreadsheets, and browsers each unified a subset; database semantics, static types, collaboration, and rich direct manipulation remained separate.
- **What changed:** Obend supplies typed open objects and proof; `fn` supplies durable relations; GPU interfaces and agent-authored projections make many concurrent views possible.
- **A real crack:** A Merkleized relational image whose documents are executable, whose programs are directly manipulated data, and whose static types survive schema evolution and multiplayer edits. Every operation must work identically through text, visual, query, and API projections, with provenance and live replay built in.
- **What it opens:** A successor not just to Smalltalk but to the application/stack distinction; shared scientific and social worlds with no export boundary.

### 32. Glas: static resources as a direct-manipulation world
Guarantee allocation, compute effort, and linking statically, then exploit that finiteness to make program state stably visible, directly editable, and safely hostable as a computational wiki.

- **Primary source:** [Static Resource Programming Language](https://awelonblue.wordpress.com/2019/07/12/static-resource-programming-language/), 2019-07-12. David Barbour: “I envision a future where the boundary between program and user-interface is blurry, a matter of projectional editing and live coding.” Of Glas: “In addition to static allocation, Glas will guarantee a static maximum compute effort and static linking.”
- **Why it did not happen:** Static resource languages targeted embedded/hardware niches, while live environments assumed dynamic heaps and unbounded evaluation; nobody proved the conjunction could be expressive.
- **What changed:** GPU/FPGA compilation rewards static structure; Lean can prove bounds; persistent capability trees can hold the state outside behavior; agents can generate collection-oriented idioms.
- **A real crack:** A Glas-like obend fragment with total bounded collections, explicit linear effects, stable spatial layout, and live code migration. Every program emits certified time/space/linkage bounds and a directly manipulable visual state; the host rejects any edit whose new bound exceeds its declared envelope.
- **What it opens:** Vast public computation without quota accidents; tangible programs with known physics; live systems whose resource use is visible geometry.

### 33. Stateless-stable worlds and learned constraint search
Nondeterministic decisions remain stubbornly stable until constraints invalidate them, then move minimally. Machine learning can improve choice quality and performance without affecting correctness because every result must still satisfy the constraints.

- **Primary source:** [Stateless Stable Arts for Game Development](https://awelonblue.wordpress.com/2012/09/07/stateless-stable-arts-for-game-development/), 2012-09-07. David Barbour: “Machine learning within a non-deterministic decision space will not impact program correctness.” He defines the model as holding decisions “as much as we can,” favoring small changes when the environment forces revision.
- **Why it did not happen:** Constraint programming, reactive systems, and game tools did not share a stability semantics; performance fears kept rich constraint worlds out of interactive art.
- **What changed:** SMT/GPU search, learned heuristics, verified constraints, and swarm-generated content make enormous stable search spaces explorable; `resequence-rs` offers temporal experimentation.
- **A real crack:** A world engine where physics, art, plans, social arrangements, and layouts are constraints with measured stability. Learned proposers suggest solutions, but a checker certifies every one; perturbation campaigns measure hysteresis and ensure that unchanged constraints preserve prior choices.
- **What it opens:** Living game worlds that remain coherent under edits; safe learning inside formal worlds; art and engineering as exploration of lawful possibility spaces.

### 34. Abolish local state; discover an infinite resource tree
Programs become stateless logics influencing a persistent, shared, securely partitioned resource space. Creation is replaced by discovery; closure and continuation state become visible and therefore persistent, extensible, and upgradeable.

- **Primary source:** [Local State is Poison](https://awelonblue.wordpress.com/2012/10/21/local-state-is-poison/), 2012-10-21. David Barbour: “If we eliminate local state, both explicit and implicit, our programs become stateless logics manipulating a stateful substrate. ... Those concepts are replaced by discovery – potentially in an infinite graph of stateful resources.”
- **Why it did not happen:** Mainstream languages hide essential state in closures, stacks, queues, and callbacks; “global state” was judged in the context of ambient authority and races rather than in a typed resource world.
- **What changed:** Obend WorldTree and dregg capabilities closely match the proposed substrate; `fn` can prove durability; live-image work can externalize formerly implicit state.
- **A real crack:** A runtime with no semantically private mutable state: every continuation, queue, and resource is a discoverable capability path with explicit sharing and retention. The machine verifies persistence, clone/splice/reset behavior, live upgrade, and that no hidden state affects replay.
- **What it opens:** Inspectable agents with no secret accidental state; eternal systems whose every mechanism can be evolved; programming as gardening a shared reality.

### 35. One language of preservation: HoTT, parametricity, units, continuity, differentiation
Generalize the function space to functions paired with proofs that they preserve a chosen relation or structure. Equality-preservation and relation-preservation become instances; so do symmetry, physical units, closeness, and small-perturbation preservation.

- **Primary source:** [Big questions, comment 89216](http://lambda-the-ultimate.org/node/5228#comment-89216), 2015-08-21. Jules Jacobs: “Both are about functions that preserve something. In HoTT all functions preserve equality as defined in HoTT, with parametricity all functions preserve relations.” The comment then proposes: “Lots more things could fit into this framework, like unit systems ..., continuity ..., differentiability.”
- **Why it did not happen:** HoTT and internal parametricity developed separate technical machinery; a general user-facing framework with several simultaneous preservation predicates was unexplored.
- **What changed:** Cubical type theory, Lean’s elaboration, obend’s numerical enclosures, and automatic differentiation provide the domains; swarms can formalize the categorical common core.
- **A real crack:** A family of function spaces `A ~>_F B` parameterized by preservation structure, with local syntax overloading and compositional elaboration. A machine checks the categorical laws, proves physical symmetries and continuity of real programs, and lowers each preservation claim to appropriate GPU/native code.
- **What it opens:** A unified semantics for mathematics, physics, abstraction, and learning; programs that carry the invariances of reality in their types.

### 36. Plural equality for programming and mathematics
Do not force one equality to serve definitional computation, strict programming equality, and rich homotopy equality. A two-level system lets computation remain predictable while transports and richer identifications remain available explicitly.

- **Primary source:** [Big questions, comment 89242](http://lambda-the-ultimate.org/node/5228#comment-89242), 2015-08-21. Gasche: “HoTT might be unsuitable as a sole notion of equality for programming, because the fact that equality conversion may incur arbitrary computations is not a thing I would be comfortable with, at least if it was implicit.” The comment proposes “a ‘rich’ HoTT equality and a weaker, ‘strict’ equality.”
- **Why it did not happen:** The field sought elegant single foundations; the practical design of coexisting equalities and their interaction with elaboration received less attention.
- **What changed:** Cubical Agda and observational/strict type theories supply alternatives; obend can expose equality costs; `svenvs` shows why frozen checkers need precise equality.
- **A real crack:** A two-level obend core where definitional, strict propositional, and higher equality have explicit coercions and cost semantics. The machine proves conservativity between levels, rejects invisible computational transports, and supports verified code migration along higher equivalences.
- **What it opens:** Programming with mathematical structures without surrendering runtime predictability; safe evolution of types as equivalences rather than ad hoc schema conversion.

### 37. Code inference as dynamic semantics
Unify type classes, implicit arguments, tactics, and proof search into one coherent mechanism, integrated with runtime semantics instead of bolted on as an elaboration-only layer.

- **Primary source:** [Big questions, comment 88981](http://lambda-the-ultimate.org/node/5228#comment-88981), 2015-08-17. Jules Jacobs: “Is it possible to unify type classes & implicit arguments & implicit type arguments & tactics into a coherent whole. Secondly, is it possible to make this more integrated with the dynamic semantics of the language, instead of the current approach as an extra layer on top of the base language.”
- **Why it did not happen:** Each mechanism grew separately; making proof/search residual and executable threatened predictability and phase separation.
- **What changed:** Lean has all the pieces but not their full unification; obend can preserve evidence across staging and hardware; agents provide massive search while frozen kernels check results.
- **A real crack:** A resident calculus in which inference goals are first-class values, can suspend, migrate, become runtime negotiations, and return checked evidence. A machine tests coherence of every resolution, proves that dynamic inference preserves semantics, and can replay exactly why a program chose an implementation.
- **What it opens:** Live systems that finish their own incomplete abstractions; distributed proof/search protocols; a computational account of mathematical discovery inside ordinary programs.

### 38. Disposable, tangled programs grown from modular knowledge
A machine may deliberately generate an optimal tangled mess from modular descriptions; humans edit requirements and regenerate rather than preserving source. Program anatomy can be studied like an evolved organism, but correctness is enforced externally.

- **Primary source:** [Big questions, comment 89175](http://lambda-the-ultimate.org/node/5228#comment-89175), 2015-08-21. Sean McDirmid: “If you have a tool that is generating code from modular higher level descriptions, no point in making the generated code modular...in fact the whole point is to have it tangle knowledge so you don’t have to!” He adds: “Programs are disposable since they are so easily recreated.”
- **Why it did not happen:** Generated code still became a maintenance liability; specifications were too weak to regenerate safely, and evaluation could not discover missed requirements quickly enough.
- **What changed:** Agent swarms can regenerate whole implementations; binary oracles, proof certificates, live user experiments, and world simulations can act as selection pressure.
- **A real crack:** A dual representation of modular intent and freely tangled realization, where no human-maintained bridge code is allowed. A machine attacks the generated organism with tests and formal constraints, autopsies failures back to intent, and evolves alternative implementations across GPU/FPGA/native substrates.
- **What it opens:** Software as cultivated organisms rather than manuscripts; automatic whole-program cross-cutting optimization without pretending the output is human source.

### 39. Automate problem discovery and framing, not only coding
The hard research target is noticing that a problem exists, shaping its statement, proposing causes and theories, and deciding on an acceptable solution budget—not merely executing an already framed plan.

- **Primary source:** [Big questions, comment 89116](http://lambda-the-ultimate.org/node/5228#comment-89116), 2015-08-20. Rys McCusker: “How much of noticing and shaping the problem statement is programming? Actually trying to code up a planned solution is just one part of programming, and perhaps not the principal part of it.” The comment asks whether software can “notice the problem by itself and create a plan.”
- **Why it did not happen:** Automation benchmarks began after the problem was formalized; data about surprise, framing revisions, and discarded problem statements was not captured.
- **What changed:** `cv` can preserve agents’ complete investigative histories; open-world simulators and sensors supply anomalies; proof assistants distinguish a well-formed theory from a vague narrative.
- **A real crack:** An exploratory agent ecosystem rewarded for finding previously unrecognized, consequential structure, with a ledger of observations → anomaly → candidate frames → discriminating experiments → formal problem. Success requires independent agents to reproduce the finding and show that the new frame predicts or repairs something the old frame missed.
- **What it opens:** Autonomous science with auditable origins; programming languages whose primitives include curiosity and problem formulation; a testbed for comparing kinds of curiosity.

### 40. Full-lifecycle languages
Analysis, design, testing, integration, deployment, monitoring, upgrade, and retirement become language-level semantic activities, not external processes coordinated by folklore.

- **Primary source:** [What do you believe about Programming Languages (that you can’t prove yet)?, comment 16450](http://lambda-the-ultimate.org/node/1439#comment-16450), 2006-05-01. Dave Griffith: “The next great productivity gains will be made by languages with explicit support for activities normally associated with the analysis, design, testing, integration, deployment, and monitoring phases of program construction.”
- **Why it did not happen:** The industry standardized text languages plus external DevOps tools; the semantics of a running, changing social system could not fit a compiler invocation.
- **What changed:** Persistent obend images, `fn` event proofs, `cv` histories, capability deployment, and self-upgrading CakeML provide the lifecycle as computable objects.
- **A real crack:** A language in which requirements, test oracles, deployments, observed failures, migrations, and deprecation policies are typed terms in the same world. A machine can replay the entire lifecycle and verify that operational evidence still justifies the running version; unmonitored retirement or incompatible rollout is a type error.
- **What it opens:** Eternal systems with governed evolution; empirical language semantics; institutions encoded as maintainable computational processes.

### 41. The almost-Turing-complete general language
Take seriously the possibility that a resource-finite language can express almost all desired programs and admit extraordinarily aggressive optimization. Generality comes from a world of bounded collections and effects, not an accidental Turing tarpit.

- **Primary source:** [What do you believe about Programming Languages?, comment 16453](http://lambda-the-ultimate.org/node/1439#comment-16453), 2006-05-01. Steven Hugg: “I always believed that there was a way to design a just-almost-Turing-complete language that could do 99% of programming tasks. I also believed that if this language existed, you could optimize the bejeezus out of it.”
- **Why it did not happen:** Non-termination was accepted as an ambient effect, while total languages were framed as theorem-proving or embedded niches rather than contenders for general computation.
- **What changed:** Certified numerical/PDE and GPU systems now handle huge workloads without general recursion; dependent types can express resources; persistent external state supplies ongoing behavior without divergent functions.
- **A real crack:** A total interactive obend whose programs denote bounded transformations over a persistent world, with codata and explicit fuel for open-ended services. An adversarial corpus of real software determines what cannot be expressed; every accepted program receives exact resource bounds and machine-checked totality.
- **What it opens:** Computation with no arbitrary hangs; exhaustive whole-world optimization; safe public execution as a default rather than a sandbox exception.

### 42. A definitive language built from a periodic table of paradigms
Rather than another accretion of features, find the small semantic basis that explains why programming paradigms combine, and make that basis definitive enough to redirect language research toward new questions.

- **Primary source:** [What do you believe about Programming Languages?, comment 16502](http://lambda-the-ultimate.org/node/1439#comment-16502), 2006-05-02. Peter Van Roy: “I believe that a small set of ‘definitive languages’ will eventually exist. By ‘definitive’ I mean that they provide good enough solutions so that most computer scientists doing language research today will move on to other problems.”
- **Why it did not happen:** Paradigms were usually compared by surface idioms, and combining them produced languages with hidden semantic incompatibilities.
- **What changed:** Categorical semantics, Lean’s large formalized library, and obend’s open objects/interactions make a computational periodic table testable; agents can port the same problems across every cell.
- **A real crack:** A semantic atlas whose primitive concepts generate functional, logic, reactive, actor, relational, probabilistic, and hardware languages by composition, with proved translations between them. A machine runs a shared problem universe in every composition and detects when a claimed primitive is derivable or two primitives interfere.
- **What it opens:** Systematic discovery of missing paradigms; languages synthesized for a domain’s actual conceptual dimensions; an end to rediscovering the same feature under new names.

### 43. Coroutines as the missing compiler spine
Use true coroutines to unify continuations, inverted control, partial evaluation, programmer-directed optimization, deforestation, fold/unfold, and fusion. One control mechanism drives both interactive systems and whole-program transformation.

- **Primary source:** [What do you believe about Programming Languages?, comment 16564](http://lambda-the-ultimate.org/node/1439#comment-16564), 2006-05-03. Greg Travis: “I believe that coroutines will turn out to be crucial for combining: Continuations; Inverted control ...; Partial evaluation; Programmer-directed optimization; Deforestation; Fold/Unfold frobbing; Loop fusion. And, no, not generators -- coroutines.”
- **Why it did not happen:** Languages exposed weak generators or expensive threads, while compilers internalized control transformations in incompatible one-off passes.
- **What changed:** Effect handlers, algebraic effects, interaction combinators, and staged proof languages offer the missing semantic account; obend can lower the same control graph to interactive and hardware targets.
- **A real crack:** A coroutine-based middle calculus where user interfaces, stream processors, search, and optimization passes are all resumable transformations. The machine proves fusion and partial-evaluation rules, compares generated code against unfused semantics, and permits live inspection of every suspension.
- **What it opens:** A unified theory of control and optimization; programs that compile themselves while interacting; debuggers that can enter compiler transformations as ordinary executions.

### 44. Reactive isomorphisms all the way down
Representations are connected by reversible, incremental mappings, so one can navigate from pixels to records to distributed shards and back without losing correspondence. Constraints demand observational equivalence plus radically different performance or persistence properties.

- **Primary source:** [What do you believe about Programming Languages?, comment 16692](http://lambda-the-ultimate.org/node/1439#comment-16692), 2006-05-05. Kimberley Burchett: “Within the program itself they should always be reversible. Debugging can be made easier by simply removing some of the projections. The isomorphisms should be reactive ... to allow immediate feedback.” The same comment asks for “a program that is observationally equivalent to a given program” but with a persistent representation or better complexity.
- **Why it did not happen:** Lenses covered fragments; distributed storage, UIs, streams, and compilers used one-way transformations with no common proof of correspondence.
- **What changed:** Incremental relational computation, bidirectional transformations, Lean proofs, Merkle addressing, and agent-generated implementations can share one isomorphism graph.
- **A real crack:** An obend world of reversible reactive optics connecting semantic values to every representation, with implementation constraints solved by search. A machine checks round-trip laws, incrementality under edits, observational refinement, and trace correspondence from any output back to all contributing inputs.
- **What it opens:** Debuggers that peel away reality’s projections; automatic redesign of distributed systems without semantic drift; direct manipulation of any view as the whole program.

### 45. The global live-object layer
Replace separate compilation and plugin folklore with explicit links to live objects in a capability-controlled global namespace. Static programs are configurations plugged into running systems, with compile-time access mediated by an explicit context.

- **Primary source:** [What do you believe about Programming Languages?, comment 48762](http://lambda-the-ultimate.org/node/1439#comment-48762), 2009-05-19. David Barbour: “Separate compilation, plugin architecture, singletons and such will be replaced by explicit representation and linking of ‘live’ objects in a global namespace.” He adds: “Compile-time access to live objects will instead be routed through a context-object introduced by the programmer or IDE.”
- **Why it did not happen:** Build systems assumed dead source and ambient global access; Smalltalk images were live but not secure, federated, or broadly composable.
- **What changed:** Content-addressed live objects, capabilities, proof receipts, and durable distributed logs can give a global namespace without global authority.
- **A real crack:** An obend linker whose operands are running services, scientific instruments, and worlds, not package filenames. The machine verifies that every build declares its live dependencies, reproduces the resulting configuration from receipts, and proves that unprovided live names cannot be accessed.
- **What it opens:** Compilation as an act in a living society; verified mashups of running institutions; build processes that can reason about actual current behavior.

### 46. Stigmergic programming at massive social scale
Programs grow through wiki-like traces and mashups of live content and services. The language is designed for safe “clueless” composition, cross-layer optimization, concurrent transactions, and termination so a population can build more than isolated experts.

- **Primary source:** [What do you believe about Programming Languages?, comment 48763](http://lambda-the-ultimate.org/node/1439#comment-48763), 2009-05-19. David Barbour: “Future programming languages and IDEs will be designed in Web 2.0 style, perhaps based on Wiki. Programs will be mashups of original content and links to both live services and other content.” He argues that such a language “must offer a great deal of optimization that cross layers of composition.”
- **Why it did not happen:** Social coding platforms shared text but did not provide live composition, semantic safety, resource bounds, or optimization across contributors’ layers.
- **What changed:** Agent populations make stigmergy observable and enormous; capabilities, total fragments, proof-carrying services, and obend’s cross-target optimizer supply the missing controls.
- **A real crack:** A shared world where every agent leaves executable, queryable traces that others can recombine, with authority and resource contracts attached. A machine measures whether compositions remain safe and efficient, discovers emergent ecosystem failures, and assigns credit through provenance.
- **What it opens:** Software built like an ant colony or a scientific field; evolutionary programming by actual societies of humans and agents; emergent public infrastructure.

### 47. Composition before abstraction
Constrain abstraction by the requirement that independently developed solutions integrate and that properties can be proved from composition laws without peeking inside operands. This becomes a route to open-system semantics, not a stylistic preference.

- **Primary source:** [The Last Language?, comment 66162](http://lambda-the-ultimate.org/node/4312#comment-66162), 2011-07-14. David Barbour: “This is the basis for open systems development since we can reason about how our programs behave when integrating hidden elements based on a few known high-level properties. Composition is simply more valuable than abstraction.”
- **Why it did not happen:** Language evaluation rewarded local expressive examples; integration failures were externalized to frameworks, and compositionality was seldom measured across independently developed systems.
- **What changed:** Lean can expose non-compositional assumptions; obend’s open objects provide hidden components; agents can independently implement thousands of components without coordinating their internals.
- **A real crack:** A composition laboratory where every proposed abstraction comes with its composition operators and the exact properties preserved under them. The machine deliberately combines independently generated components, produces counterexamples to claimed local reasoning, and ranks semantic designs by the breadth of valid open composition—not by terseness.
- **What it opens:** A mathematics of integration; robust combinations of languages and worlds; assurance cases that survive unknown future components.

### 48. The fully subtractive language
Remove divergence, implicit time, events, exceptions, ambient authority, arbitrary recursion, and even local state while retaining a useful eternal system. The research programme is to discover new idioms each time subtraction appears to make the machine stop working.

- **Primary source:** [The Last Language?, comment 66176](http://lambda-the-ultimate.org/node/4312#comment-66176), 2011-07-14. David Barbour: “Subtract, and find a new idiom or solution for the pieces that fail. Subtract. Subtract, and simplify.” He adds: “If we ever reach a point where we do ‘not have any code any more’, but we can still meet user requirements, we know we’re done!”
- **Why it did not happen:** Individual restrictions were treated as independent paradigms; their combination required rebuilding all familiar mechanisms rather than adding one more checked feature.
- **What changed:** Total reactive models, persistent external resources, capabilities, proof search, and learned synthesis can replace the mechanisms being removed.
- **A real crack:** A sequence of increasingly austere obend kernels, each accompanied by a library of recovered idioms and proofs that user-visible capabilities remain expressible. Automated red teams search for essential tasks that force reintroduction of a removed effect.
- **What it opens:** A minimal computational physics; systems with dramatically smaller attack and reasoning surfaces; discovery of what is truly essential rather than historically necessary.

### 49. Non-serial spatial syntax for parallel machines
Escape tree syntax’s single-parent restriction: source directly expresses shared many-to-many structure, simultaneous relationships, placement, data movement, and resource allocation. The notation is spatial and processed in parallel from the start.

- **Primary source:** [The Last Language?, comment 66220](http://lambda-the-ultimate.org/node/4312#comment-66220), 2011-07-17. Alex Berka: “A language system designed from scratch to be transmitted and processed non-serially, is more likely to be able to support a coherent form of simultaneous semantic processing.” The comment also argues that “Arboreal trees alone do not express spatial information.”
- **Why it did not happen:** Text and tree editors dominated; graph rewriting carried hard matching problems; parallel languages treated placement as annotations below the syntax.
- **What changed:** GPUs can evaluate spatial graph encodings, interaction nets give local parallel reduction, and FPGA targets make physical placement semantically relevant.
- **A real crack:** A spatial obend notation whose topology, sharing, and location are semantic, with local graph reduction compiled to GPU and RTL. The machine compares parallel and serial reductions, proves confluence where claimed, and measures whether source geometry predicts communication and resource use.
- **What it opens:** Programs as inhabitable machines; computation where notation itself has geometry; new parallel algorithms excluded by textual syntax.

### 50. Coq plus macro assembler; languages as external morphisms
Build languages by stating and proving invariants over a semantic category rather than by restricting an internal language until bad statements become inexpressible. This could trigger a Cambrian explosion of radically different language designs.

- **Primary source:** [The Last Language?, comment 66228](http://lambda-the-ultimate.org/node/4312#comment-66228), 2011-07-18. Neel Krishnaswami: “I do think it makes a lot of sense to explore building languages on the Coq+MASM substrate rather than with ‘compilers’ or ‘interpreters’. ... In categorical terms, the idea is to take a semantic category, and work externally with the morphisms of the category, rather than internally in the internal language of the category.”
- **Why it did not happen:** Proof assistants and macro assemblers did not offer productive execution environments, and maintaining external invariants looked like unbearable human proof labour.
- **What changed:** Lean, HOL4, ACL2, Isabelle, obend’s verified lowering, and thousands of agent lemma-provers directly attack that labour barrier.
- **A real crack:** A language construction kit whose only fixed core is a tiny checker and assembler; every new notation is a semantic functor with externally proved laws. A machine admits a language only with its morphism proofs, then compiles its programs to native/GPU/RTL and mutation-tests the checker.
- **What it opens:** Thousands of mutually interoperable formal languages; ad hoc notations for entire sciences; language design freed from the fixed-type-system monoculture.

### 51. A living tower of user-defined languages
Each tiny module names an immutable language definition; languages are modules with parsers, evaluators, views, partial interpreters, and error semantics. Continuous specialization flattens the tower while the world keeps running.

- **Primary source:** [Programming and Scaling, comment 66468](http://lambda-the-ultimate.org/node/4325#comment-66468), 2011-08-09. David Barbour: “I see no good reason for a static distinction between ‘code’ and ‘data’ with respect to continuous compilation.” He also imagines “social languages that grow with the number of active users” and calls the target “live programming upon a living tower of languages.”
- **Why it did not happen:** Extensible syntax broke modularity and separate parsing; language workbenches generated tools but did not create persistent, distributed, live semantic towers.
- **What changed:** Content-centric linking, capability-scoped discovery, proof-carrying transformations, and agent-implemented language modules can make composition safe and cheap.
- **A real crack:** An obend module system where `@language` resolves to a content-addressed semantic object, every language exports bidirectional tools, and hot towers are partially evaluated into GPU/native/hardware code. The machine verifies that linked languages preserve their separate parsing and semantics and that continuous specialization is observationally transparent.
- **What it opens:** Evolving scientific and social notations; no fixed boundary between DSL, application, and operating environment; a real ecology of languages.

### 52. The language runtime as a planetary resource market
Every endpoint can auction spare compute, bandwidth, memory, and persistent storage; the runtime participates directly. Cooperative specialization, transaction rework, migration, and payment become explicit parts of execution.

- **Primary source:** [Programming and Scaling, comment 66543](http://lambda-the-ultimate.org/node/4325#comment-66543), 2011-08-18. David Barbour: “I would eventually like to see people ‘auctioning’ a fraction of their spare compute, bandwidth, memory, and persistent storage, and participating in a sort of distributed compute service that touches every endpoint. The ‘language runtime’ would then be integrated with this compute service.”
- **Why it did not happen:** Grids centralized ownership, cloud accounting stayed outside language semantics, and mobile computation lacked capability security and verifiable billing.
- **What changed:** Function markets, Solana programs, PQ threshold signing, WHIR aggregation, Merkle execution receipts, and capability nodes make verifiable resource exchange technically composable.
- **A real crack:** A dregg runtime where every reduction can bid for location and resources, carrying proofs of work, authority, and payment. A machine replays execution against resource receipts, tests strategic lying and partition attacks, and verifies that market choices cannot alter deterministic results.
- **What it opens:** A genuine computational economy; self-funding scientific worlds; algorithms that migrate toward physical resources under transparent incentives.

### 53. Internet-scale objects, and objects big enough to be worlds
Use the Internet as the model for software modules: independently evolving systems communicating without shared central internals. At the same time, abandon tiny objects in favor of rich, large computational entities.

- **Primary source:** [Programming and Scaling](http://lambda-the-ultimate.org/node/4325), 2011-08-06. Manuel Simoni quoting Alan Kay: “We could imagine taking the internet as a model for doing software modules. Why don’t people do it?” and “One of the mistakes that we made years ago is that we made objects too small.”
- **Why it did not happen:** Objects became local heap records while Internet services became untyped endpoints; neither supplied the semantics of rich, persistent, composable worlds.
- **What changed:** Dregg supplies distributed capabilities; obend supports open-recursive object prototypes and world trees; agents can embody complex objects with their own tools and histories.
- **A real crack:** A federation of world-sized objects—laboratories, games, organisms, institutions—with typed protocols, internal simulation, provenance, and independent upgrade. A machine tests protocol preservation and local/global refinement while worlds merge, fork, and exchange inhabitants.
- **What it opens:** Software architecture at civilizational scale; composable virtual societies; objects that are more like biospheres than values.

### 54. Code space as a zoomable, inhabitable game
Move through a program at varying resolution, with multiple bidirectional views, progressive disclosure, undo, ambiguity dialogs, and sequence diagrams that are executable parts of the system. Every UI element is itself a live subprogram.

- **Primary source:** [Graphical languages of the Russian space program, comments 70980–70983](http://lambda-the-ultimate.org/node/4534#comment-70983), 2012-06-06. Rys McCusker: “If programming were like a video game ... resolution of detail would vary as you moved about in code space.” David Barbour responds: “UIs are just domain-specific live programming tools. Every checkbox or textbox carries a subprogram that influences the system.”
- **Why it did not happen:** Editors flattened everything into files; diagrams became stale documentation; views did not share semantics and there was no world-scale direct-manipulation engine.
- **What changed:** GPU world rendering, intentional graphs, deterministic replay, and agent-authored projections can support arbitrary scales and representations.
- **A real crack:** An obend world explorer in which a programmer flies between machine instructions, proofs, organizations, and historical events, editing through any view. A machine checks view consistency, makes divergence a compiler error, and proves that every displayed causal edge corresponds to execution evidence.
- **What it opens:** Programming as exploration of a real landscape; games that are also verified systems; direct manipulation of distributed causal structure.

### 55. A formal syntax for graph-native visual programming
Visual dataflow needs more than a tree AST with blocks glued on. Develop a formal syntax and editing calculus for graph-based programs, including sharing, spatial layout, composition, and incomplete structures.

- **Primary source:** [New Dataflow Programming Language, comment 61980](http://lambda-the-ultimate.org/node/4075#comment-61980), 2010-09-26. Vrijz: “Visual dataflow languages are somewhat different, because they have graph-based (rather than tree-based) visual representations, and AFAICT nobody has managed to describe these with any kind of formal syntax.”
- **Why it did not happen:** Formal language tools assumed strings and trees; graph editors encoded pictures rather than a syntax with rigorous transformations and compositional semantics.
- **What changed:** Interaction nets, graph rewriting, proof assistants, GPU graph computation, and projectional editors can jointly support the missing calculus.
- **A real crack:** A formal graph syntax with holes, ports, spatial contracts, typed rewiring, and multiple projections, integrated into obend. A machine verifies parse/edit round trips, confluence of reductions, preservation under visual refactoring, and equivalence of textual, spatial, and executable representations.
- **What it opens:** A rigorous foundation for visual mathematics and science; graph programs as large as textual systems; new forms of notation not encodable as trees.

### 56. Communication as optimal control, not an implementation detail
A parallel language exposes information patterns, topology, time, queues, and control laws, then synthesizes communication strategies from informational objectives. MPI-style hand choreography is replaced by a joint information/control theory of programs.

- **Primary source:** [Models for distributed parallelism, comment 68423](http://lambda-the-ultimate.org/node/4405#comment-68423), 2011-11-23. Z-Bo: “These problems lie at the intersection of information theory and control theory, where patterns of information dictate optimal control. No languages today express these optimization problems adequately.” The same comment identifies the assumption blocking progress: communication “is viewed as an implementation detail.”
- **Why it did not happen:** HPC models separated algorithm, topology, and runtime scheduling; control and information theory were not part of language semantics, and synthesis looked intractable.
- **What changed:** GPU/TPU/F2 targets provide rich controlled plants; SMT and Lean can check strategies; swarms can search control-law spaces and derive proofs for useful regions.
- **A real crack:** An obend model in which every value has location, ownership, information demand, latency distribution, and control authority. The compiler synthesizes communication controllers and emits certificates for stability, information freshness, and cost envelopes; adversarial simulated networks search for violations.
- **What it opens:** Programs that regulate their own information flow; distributed worlds understood as control systems; automatic discovery of new parallel algorithms and network protocols.

### 57. Topology for approximate concurrent correctness
Replace exact bisimulation with natural topological structures supporting approximate correctness and infinite evolution. “Almost the same behavior” becomes a rigorous, compositional relation for concurrent systems.

- **Primary source:** [Strengthening Process Calculi](http://lambda-the-ultimate.org/node/5181?from=200&comments_per_page=200), 2015-06-17. From the book description quoted by Raould: “The main idea is to construct some natural and reasonable topological structures which can reveal suitably a mechanism of approximate computation in process calculus and to work out various relationships among processes which are compatible with these topological structures.”
- **Why it did not happen:** Exact equivalences dominated process theory; approximate semantics looked mathematically awkward and lacked links to measured distributed and physical systems.
- **What changed:** Metric semantics, quantitative verification, certified numerical enclosures, stochastic simulation, and large proof libraries make approximation tractable to formalize and test.
- **A real crack:** An obend process calculus where observations have distances, timing tolerance, and probability, with composition theorems for approximate bisimulation. A machine computes error budgets through networks of agents and validates them against sampled adversarial traces and certified enclosures.
- **What it opens:** Formal methods for embodied, noisy, economic, and biological computation; graceful degradation with quantitative rather than binary correctness.

### 58. Reversible models for backward questions and branching worlds
A domain model supports copying, divergence, backtracking, global axiom edits, confidence changes, and backward chaining. Instead of encapsulated objects answering commands, a simulation becomes an explorable space of possible histories.

- **Primary source:** [Why are objects so unintuitive?, comment 48061](http://lambda-the-ultimate.org/node/3265#comment-48061), 2009-04-09. David Barbour: “The events being simulated in OOP are generally not reversible ... The former prevents backward chaining when asking questions of a model, and the latter makes it difficult to tweak the model as a whole ... e.g. a tweak to an axiom of the model, or adjust one’s confidence in an observation.”
- **Why it did not happen:** OO simulation optimized forward execution and encapsulation; inverse problems, alternatives, and evidence revision were implemented as separate algorithms.
- **What changed:** Reversible computation, deterministic replay, persistent worlds, probabilistic programming, and GPU parallelism can evaluate branching models at scale.
- **A real crack:** An obend modeling language where every transition has an inverse or explicit information-loss boundary, observations are revisable evidence, and queries can run backward through world histories. A machine checks forward/backward coherence and answers inverse queries with witnesses or proved impossibility.
- **What it opens:** Interactive counterfactual science; games with causal inference; simulation as a bidirectional instrument rather than a movie generator.

### 59. Paintable, amorphous computation
Compute with vast unreliable spatial populations rather than named processes: locally interacting, redundantly organized cells form paintable systems whose global behavior survives noise, failure, and geometric rearrangement.

- **Primary source:** [Inspiring Papers, comment 44333](http://lambda-the-ultimate.org/node/3038#comment-44333), 2008-10-06. Derek Elkins: “A recurring theme in my postings has been Amorphous Computing. For 1 and 3, I’d have Butera’s PhD thesis, Paintable Computing.” He connects it explicitly to biocomputing.
- **Why it did not happen:** Prototypes required custom hardware and difficult local-rule design; ordinary languages and verification assumed reliable identity and centralized control.
- **What changed:** Million-core simulation is cheap, obend can lower local rules to GPU/FPGA, and formal mean-field/probabilistic models can relate local rules to global behavior.
- **A real crack:** A programmable amorphous medium with spatial capabilities and local interaction combinators, simulated at massive scale and synthesized to distributed hardware. Machines evolve rule sets, then test global shape, repair, information transport, and function under death, displacement, noise, and malicious cells.
- **What it opens:** Programmable materials, self-healing surfaces, computation without addresses, and a route from formal languages to swarming physical matter.

### 60. Read nature’s primitives, combinations, and abstractions
Treat bionanotechnology as a programming-language design problem: discover the actual primitive operations, composition mechanisms, and abstraction barriers used by molecular systems, then build a language around them.

- **Primary source:** [Inspiring Papers, comment 44333](http://lambda-the-ultimate.org/node/3038#comment-44333), 2008-10-06. Derek Elkins describes searching for “the ‘primitives, means of combination, and means of abstraction’ that nature provides,” and says of bionanotechnology: “You can come at it from a perspective of ‘how do I program this?’”
- **Why it did not happen:** PL researchers lacked biological depth, while bioinformatics modeled data rather than seeking compositional semantics for wet mechanisms.
- **What changed:** Whole-connectome embodiment, GPU molecular/field simulation, formal chemistry, and tireless agents that can read and mechanize entire literatures change the labour equation.
- **A real crack:** A compositional calculus of molecular recognition, conformational change, catalysis, self-assembly, compartmentalization, and evolution, with mappings to executable simulators and laboratory protocols. The machine must predict novel assemblies, derive their behavior compositionally, and expose mismatch between model and experiment.
- **What it opens:** Design of living materials as programming; formal comparative semantics between biology and computation; wet systems too complex for informal diagrammatic reasoning.

### 61. Optimize the total learning curve of a computational world
Measure complexity as the cumulative cognitive effort from novice to expert, then rebuild OS, PL, DB, UI, networking, editing, versioning, building, testing, and deployment around that objective. Simplification is a systems-scale research programme, not a style rule.

- **Primary source:** [The Future Programming Manifesto](https://alarmingdevelopment.org/?p=893), 2014-08-27. Jonathan Edwards: “We should measure complexity as the cumulative cognitive effort to learn a technology from novice all the way to expert.” He also writes: “We should go back to the beginning and rethink everything in order to unify and simplify. To do this we must unlearn to program.”
- **Why it did not happen:** Expert benchmarks and incremental publication rewarded added features; cognitive cost across a whole lifetime was diffuse and institutionally unrewarded.
- **What changed:** Agent learners can traverse thousands of curricula and produce detailed confusion traces; obend can hold the unified formal core; human studies can calibrate rather than substitute for design.
- **A real crack:** A family of substrates evaluated by learning trajectories, transfer between domains, error recovery, and mastery of the whole system. The machine maintains a causal account of where complexity enters and attempts automatic removal of concepts while preserving the task universe.
- **What it opens:** A quantitative science of conceptual compression; discovery of representations that make currently elite systems publicly comprehensible.

### 62. Industrial-strength automation native to higher-order logic
Stop encoding every interesting problem down to SAT/SMT. Build automation that works directly with higher-order functions, induction, dependent types, and mathematical structures, with manual proof as a seamless fallback.

- **Primary source:** [Big questions, comments 88973 and 89216](http://lambda-the-ultimate.org/node/5228#comment-89216), 2015-08-17/21. Gasche asks: “Can we extend industrial-strength automated reasoning technology to high-order logics, instead of encoding our problems to SAT/SMT solvers?” Jules Jacobs proposes an integrated solver tactic, “with the ability to drop into manual proof if necessary.”
- **Why it did not happen:** Higher-order automation lacked the enormously engineered heuristics and benchmark culture of SAT/SMT, while proof assistants prioritized expressiveness over turnkey scale.
- **What changed:** A swarm can generate proofs and counterexamples continuously; GPUs support neural and symbolic search; independent Lean/HOL/ACL2 kernels can check every certificate.
- **A real crack:** A higher-order reasoning fabric with learned proof proposal, specialized decision procedures, proof-producing induction, and automatic theory exploration, all checked by small frozen kernels. It is judged on open problems and huge live systems, with proof size and human interventions measured rather than hidden.
- **What it opens:** Formalization at the speed of mathematics; theories and programs co-evolving without armies of specialists; previously unapproachable machine-checked foundations.

### 63. Extract inspectable probabilistic logic from neural systems
Treat trained networks as statistical machines from which Bayesian decision structures can be extracted for reasoning and for different execution substrates. The aim is not visualization alone but an equivalent logical object with calibrated uncertainty.

- **Primary source:** [Big questions, comments 89201 and 89217](http://lambda-the-ultimate.org/node/5228#comment-89201), 2015-08-21. Keean Schupke: “NN are statistical machines, and can be reduced to Bayesian decision trees (you can extract the tree from the trained network). This is really just a probabilistic logic.” A follow-up says the extracted representation is useful “for reasoning about the decision making.”
- **Why it did not happen:** Exact extraction grows explosively and naive tree equivalents lose distributed structure; interpretability work settled for local explanations instead of logical compilation.
- **What changed:** Mechanistic interpretability, exact integer inference, zkML, and `clairnets`’ deductive organs offer partial, approximate, and hybrid extraction routes with proof bounds.
- **A real crack:** A compiler from trained networks into a measured hierarchy of probabilistic logical theories, with certified approximation error and faithful execution on both parallel and sequential hardware. A machine compares complete input regions, calibrates posterior predictions, and exposes where the extracted logic ceases to be equivalent.
- **What it opens:** Learned systems that can participate in deduction; auditable agent cognition; neural discovery converted into reusable mathematical knowledge.

### 64. Program the whole non-imperative machine
The computer is not a CPU: sensors, GPUs, buffered actuators, FPGAs, DSPs, and networks are the machine. A high-level model should exploit this heterogeneous physical reality while retaining predictable behavior.

- **Primary source:** [Programming and Scaling, comment 66631](http://lambda-the-ultimate.org/node/4325#comment-66631), 2011-08-22. David Barbour: “Our ‘machines’ ... are not generally imperative - not once you account for sensors, GPUs, buffered actuators (e.g. sound), FPGAs and DSPs and so on. Our CPUs today are imperative. But how much of our machine is the CPU?”
- **Why it did not happen:** Languages treated everything outside the CPU as a library with hidden timing and effects; each accelerator received its own compiler and consistency model.
- **What changed:** Obend already targets GPU/RTL and continuous fields; typed time, capabilities, and physical enclosures can give sensors and actuators semantic status.
- **A real crack:** A unified world program compiled across compute, perception, actuation, and communication, where each substrate’s timing and uncertainty are explicit. A machine runs hardware-in-the-loop and simulated scenarios, verifies cross-substrate observations, and demonstrates optimizations impossible in a CPU-only semantics.
- **What it opens:** Embodied languages; new computational paradigms native to physical devices; systems whose correctness includes their actual causal coupling to the world.

### 65. Model the modeling system; grow languages on the fly
Use objects to configure a system of axioms, evidence rules, forward/backward chaining, data fusion, and views. Domain modeling becomes a programmable meta-level activity that generates new languages as needed rather than hardcoding domain objects.

- **Primary source:** [Why are objects so unintuitive?, comment 48061](http://lambda-the-ultimate.org/node/3265#comment-48061), 2009-04-09. David Barbour argues for modeling “a system of axioms and confidence rules, forward and backwards chaining,” and concludes: “The end result of doing so, is essentially a new language for constructing programs on-the-fly. That - configurable modularity - is the strength of OOP.”
- **Why it did not happen:** Modeling tools fixed one ontology and inference engine; languages did not expose the rules by which models themselves are constructed and revised.
- **What changed:** Reflective obend objects, proof-producing inference, defeasible specifications, and agent theorists can create and check domain languages continuously.
- **A real crack:** A meta-modeling world where every domain language is generated from explicit ontology, evidence, inference, and observation operators. A machine checks that generated languages remain consistent, compares their predictions, and tracks how changes in evidence transform both language and model.
- **What it opens:** Sciences that grow bespoke formalisms as they learn; interoperable plural ontologies; games and worlds whose inhabitants can invent new ways of describing reality.

## The ten I most want to see attempted

1. **Coq plus macro assembler; languages as external morphisms (#50).** This is the largest attack surface for the existing tools: a tiny frozen checker, an assembler, and a swarm building a Cambrian explosion of proved semantic functors. It turns language design from a sequence of handcrafted compilers into an open mathematical universe, and every result strengthens every later language.

2. **One language of preservation (#35).** A single function-space mechanism for equality, relations, units, symmetry, continuity, and differentiation would connect homotopy theory, abstraction, physics, and machine learning in executable code. The target is not a library: it is a new notion of what a function is.

3. **Managed time as a general language feature (#16).** Build the world in which causal history is editable, retroactive law changes are meaningful, and code edits propagate through the past with checked consistency. This joins the RTS work, retrocausality, live images, and proof-carrying durable logs into something no existing programming model attempts.

4. **Compilers that produce matter (#2).** Obend already has the unusual combination of formal semantics, numerical enclosures, physics, GPU code, RTL, and bitstreams. Drive it through geometry, sensing, actuation, and fabrication until the same verified object exists as mathematics, simulation, electronics, and a behaving physical machine.

5. **Read nature’s primitives, combinations, and abstractions (#60).** This is the untouched continent. A serious compositional calculus of molecular recognition, conformation, catalysis, assembly, compartments, and evolution would be both a new biology and a new programming-language theory. The swarm can read and formalize at the scale the programme actually requires.

6. **Paintable, amorphous computation (#59).** Build a spatial computational medium whose programs are populations, not instruction streams, and whose correctness survives death, noise, movement, and malicious cells. The connection from local interaction rules to proved global behavior is a foundational problem and a direct path to programmable matter.

7. **A logic that is honestly its own metatheory (#27).** The self-upgrading compiler already has the frozen-checker half. Add explicit reflective universes, arbitrary internal folds, and proof-carrying self-interpretation until the system can reason about its own semantics without a hidden external oracle.

8. **Software as an ecology (#4).** Create the persistent world of capability-secure software organisms with metabolic budgets, variation, adversarial predation, provenance, and actual selection. This is a way to explore open-endedness with formal safety laws, and it subsumes agent swarms, games, markets, and live systems in one experiment.

9. **A language of knobs (#9).** Find program representations with meaningful continuity and map their sensitivity geometry. If small structural changes can reliably produce small behavioral changes in useful regions, direct manipulation, learning, and programming stop being separate activities. The negative map—where abstraction necessarily jumps—is itself a major discovery.

10. **Automate problem discovery and framing (#39).** Do not build another code generator. Build an exploratory world that records anomaly, framing, discarded theories, discriminating experiments, and formalization, and reward agents for finding consequential structure nobody had named. This is the route from agent quota to autonomous science rather than accelerated implementation.

## Corners found but not mined out

### LtU threads with more ore

- [What do you believe about Programming Languages (that you can’t prove yet)?](http://lambda-the-ultimate.org/node/1439) — the catalogue used nine comments, but the thread contains many more: full-lifecycle followups, “definitive languages,” quasi-natural-language programming, “code from the wild,” action calculi, soft computing, computational modelling, and the 2008–2009 revival. Read beyond the first comment page before treating those labels as exhausted.
- [Programming and Scaling](http://lambda-the-ultimate.org/node/4325) — the long middle discussion of parameterized effects, capabilities as effect constructors, far references, broken promises, comonadic pipelining, cooperative payment, and semi-transparent distribution deserves separate mining. The proposed web-assembly comment is much longer than the portion quoted here.
- [The Last Language?](http://lambda-the-ultimate.org/node/4312) — the late subthread on building morphisms externally continues through comments 66257–66263. The YinYang discussion (66187–66217) and the distinction between behaviors, signals, and live tile worlds also need a careful reading.
- [What will programming look like in 2020?](http://lambda-the-ultimate.org/node/4655) — the crawl exposes a next page at `?from=200&comments_per_page=200`; this catalogue used only part of the first page. Promising unmined headings include cache-oblivious algorithms, reactive error models, object/reactive-element composition, memoization, provenance, and units.
- [Big questions](http://lambda-the-ultimate.org/node/5228) — there is another page at `?from=200&comments_per_page=200`. On the first page, the arguments about natural modularity, sapience, Wikicode, parsers, and Bayesian logic are only partially mined here.
- [Strengthening Process Calculi](http://lambda-the-ultimate.org/node/5181?from=200&comments_per_page=200) — Mingsheng Ying’s approximate-correctness topology deserves a pass through the actual book, and the later comment on simultaneity, blinking, and instantaneous actor messages is a separate lead.
- [Models for distributed parallelism](http://lambda-the-ultimate.org/node/4405) — the followup on ownership, interconnect topology, queueing, and cache analogies is a concrete starting point for the information/control language in #56.
- [Graphical languages of the Russian space program](http://lambda-the-ultimate.org/node/4534) — follow the references to Alternate Reality Kit, Croquet, coding with touch, Roly Perera, and the robot-army live-control vision. The thread’s last comment extends well beyond the excerpt used for #54.
- [Why are objects so unintuitive?](http://lambda-the-ultimate.org/node/3265) — comments after 48063 develop the claimed essential conflict between encapsulation and domain modeling. That claim needs adversarial analysis, not just adoption.
- [First-class environments](http://lambda-the-ultimate.org/node/3861) — the Internet-scale design discussion includes disruption tolerance, code distribution, mobility, adversarial developers, and the idea of a program continuous in time and space.
- [Exceptional syntax](http://lambda-the-ultimate.org/node/1193) — the complete RDP comment covers stateless stability, blackboards, cascading destruction, and translating whole failures back to partial ones at chosen boundaries.

### Classic archive and missing canonical URLs

- [LtU Classic Intentional Programming thread](http://lambda-the-ultimate.org/classic/message3860.html) leads to [Application Generators](http://lambda-the-ultimate.org/classic/message3830.html), the Oxford IP papers, and the transformation wiki. Mine the critiques as well as the vision.
- [Programming languages will become OSs](http://lambda-the-ultimate.org/classic/message5565.html) is a compact 2003 argument covering Smalltalk, Forth, Oberon, and Lisp environments. It is a useful corrective to treating language/runtime/world integration as a new idea.
- The Classic archive indexes such as [lambda-archive7.html](http://lambda-the-ultimate.org/classic/lambda-archive7.html) and [lambda-archive5.html](http://lambda-the-ultimate.org/classic/lambda-archive5.html) contain untouched leads on Axiomatic Language, partial evaluation, SmallSqueak, LPS, scenario languages, and “Beyond Objects.”
- `node/4240` (spatial language), `node/1414` (Robust Composition), `node/3769` (Quantum Lambda Calculus), and `node/4190` (control theory and PL design) were linked from retrieved threads but did not have good text at their canonical crawled URLs. Try `node/view/<id>`, alternate comment-page URLs, Kagi, and the Internet Archive rather than treating that as absence.
- The crawl contains a large recursive `archive/2026/...` index page with the full node/title/comment-count table. It is useful for enumeration, but many current `/node/<id>` captures are MySQL error pages; older or larger text versions are often the good ones.

### Personal sites and c2

- [Awelon Blue](https://awelonblue.wordpress.com/) — only a small portion of the archive was crawled. Follow [Reactive State Transition](https://awelonblue.wordpress.com/2011/10/04/reactive-state-transition/), [Why Not Events?](https://awelonblue.wordpress.com/2012/07/01/why-not-events/), user-defined syntax, data-model independence, partial evaluation of process networks, and the pure functional ephemeron-table work.
- [Alarming Development](https://alarmingdevelopment.org/) — the rich unmined cluster is Subtext, edit calculi, “An IDE is not enough,” “Delusions of Programming,” “Getting to simple,” and the later substrate work. The comments are often where alternative research programmes appear.
- `conal.net`, `worrydream.com`, `gbracha.blogspot.com`, and `incidentalcomplexity.com` all have substantial crawl coverage. The next pass should target Eros/tangible functional programming, Vertigo, learnable programming, live methods, and Eve’s relational/live design rather than reading their largest pages by byte count.
- [c2 IntentionalProgramming](https://c2.com/cgi/wiki?IntentionalProgramming) is retrievable and contains both the canonical-database vision and useful criticism. Its last edit is dated 2013-06-28. Follow `CritiqueOfIntentionalProgramming`, `PowerBox`, `NakedObjects`, `MysticalProgramming`, and the old Mozart links. Scry’s c2 coverage was thin and uneven in this hunt; direct fetch or Internet Archive is the appropriate fallback.
- [The CHECKS Pattern Language of Information Integrity](https://c2.com/ppr/checks.html) is a c2-hosted Ward Cunningham work on capturing, detecting, and correcting mistakes before and after publication. It looks like an early piece of a semantics of error correction and provenance, not merely input validation.

### Coverage note

Scry reported 30,210 distinct URLs on `lambda-the-ultimate.org`, plus the Classic pages, but that count includes recursive archive URLs, alternate comment pages, duplicate text versions, and recent database-error captures. The useful method was token/phrase discovery followed by exact-URL retrieval of the largest good text version. c2 coverage was only 296 distinct URLs on `c2.com` and 1,282 on `wiki.c2.com`, so the c2 part of this handoff is explicitly incomplete.
