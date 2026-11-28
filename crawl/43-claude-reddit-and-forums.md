# 43 · Reddit, forums, Orion's Arm, the demoscene, SL4/extropians, and the semantic index

Hunter: Claude (second wave). Ground: `reddit.posts` / `reddit.comments`, `crawl.pages` for
`orionsarm.com`, `pouet.net`, `bay12games.com`, `dwarffortresswiki.org`, `sl4.org`, `extropians.weidai.com`,
`halfbakery.com`, `projectrho.com`, `forums.posts`, `mailing_lists.messages`, and `embeddings.chunks`.

(work in progress: finds are appended as they are confirmed against a primary source)

Method note. Scry would not mint a text embedding for this key (no `embed` scope), so the semantic index was
used two ways that need no minted vector: (a) a stored chunk vector from `embeddings.chunks` as the query,
scored with `scry_cosine_similarity` over every chunk of one forum (LessWrong, DataSecretsLox, stardestroyer);
(b) the hosted reranker over lexically netted Reddit rows, which ranks by meaning. Finds that came from either
are marked `[semantic]`. Everything else is lexical or a direct page read.

Sources are given as Scry-resolvable ids: `reddit:<comment or post id>` (with subreddit and `link_id`),
crawl URLs, `forums.posts` post keys, mailing-list message keys. Quotes are verbatim from the query result.

---

## Part I. The Dwarf Fortress papers (dev notes, DF Talk transcripts)

Tarn Adams has kept a public list of what a fantasy world simulator must eventually do since 2006. Most of it is
still marked `(Future)`. The transcripts are 1.7 MB of a working simulationist saying which walls he expects to
hit. Source pages: `https://www.bay12games.com/dwarves/dev.html` (last updated 2025-12-18),
`http://www.bay12games.com/dwarves/dev_single.html` (the old Core/Req/Bloat/PowerGoal list),
`https://www.bay12games.com/media/df_talk_combined_transcript.html` (DF Talk #1 to #25, 2009 to 2021).

### 1. A language family with a complete theory

Every in-world language gets real phonology, morphology and syntax, generated per civilisation; every sentence
any character or book can utter exists first as a syntax tree, and each language realises the tree by its own
rules. A player learns a language by degrees and reads a tablet with the words they know filled in.

- Source: DF Talk #10 (2010), combined transcript near character 685,900. Toady One: "It's nowhere near as
  complicated as an actual language where you just need all these little rules that modify them, and people
  don't even have a complete theory; but the game can have a complete theory, because I know what sentences are
  allowed to be in the books." Also dev list: "Core98, BASIC GRAMMAR, (Future): The abstract phrases can be
  realized by each of the in-game languages in vastly different ways".
- Why not then: "It would be pretty easy to do overall, except for the part where you actually build the sentence
  trees for everything you want to say." One programmer, and every line of dialogue in the game would need a
  semantic representation before it had a surface form.
- What changed: grammar formalisms with machine-checked metatheory (minimalist grammars, abstract categorial
  grammars, Grammatical Framework's 40-language resource library) exist; a swarm can write the semantic trees
  for a closed world's whole utterance inventory; diachronic sound-change engines exist to derive daughter
  languages from a proto-language.
- A crack: a generator that emits, per world, a tree of related languages from one proto-language (regular sound
  change, analogy, borrowing along the simulated trade and conquest history), each a total function from the
  world's semantic trees to strings, with a proved inverse on its own output (every generated sentence parses
  back to exactly the tree it came from) and proved regularity of each sound law. The machine check is that
  round trip, plus a comparative-method reconstructor run on the daughters that must recover the proto-forms
  the generator started from.
- Opens: decipherment as play (a dead language known only from tablets is solvable because the history that
  produced it is causal); a constructed-language workbench where typological universals are theorems about the
  generator; a clean testbed for historical linguistics, where for once the true tree is known.

### 2. The world that keeps running when you look away: abstracting time

A simulation with one clock cannot hold both a dwarf carving a chair and a caravan crossing a continent. The
wanted object is a world whose regions run at different temporal resolutions and stay mutually consistent when a
coarse region is refined or a fine one is let go.

- Source: DF Talk #4 (2009), near character 269,100: "The whole Dwarf Fortress time dilation is always going to
  be one of these big thorns in the side of the game." DF Talk #9 Extra (2010), near 631,800: "you have to be able
  to skip a season and let the world deal with itself. ... Entity populations is one of the ones that'll take a
  while, abstracting time is another one".
- Why not then: there was no theory to lean on; the game has two hand-written simulators (world generation's
  yearly history and the fortress's tick loop) that disagree, and the seam shows.
- What changed: abstraction/refinement is now ordinary proof engineering (simulation relations, Galois
  connections between a fine and a coarse transition system); parallel discrete-event simulation with optimistic
  rollback is mature; and there is cheap compute to check a coarse step against many fine ones.
- A crack: a world kernel in which every subsystem is written once, as a fine-grained step, and its coarse
  season-step is *derived* with a theorem that the coarse step lands inside the set of states the fine step can
  reach (for stochastic systems, that the coarse step's distribution is the pushforward of the fine one up to a
  stated bound). Regions carry a resolution and can be promoted or demoted at any tick. The machine check is the
  refinement proof plus replay: demote a region, run a year, promote it, and the promoted state must be one the
  fine simulator accepts as reachable.
- Opens: level-of-detail for causality, not just for geometry; planet-scale persistent worlds on one machine;
  the same construction is what multi-scale physics codes (molecular to continuum) do by hand without proofs.

### 3. A creation myth compiler: from cosmogony to a consistent magic and a starting map

Generate a universe's origin story, then make it binding: the myth determines what planes, forces, materials and
species exist, what magic is possible and what it costs, and the first terrain. No fireball list; the magic is
whatever that cosmos entails.

- Source: DF Talk #24 (2020), near character 1,628,900: "It's meant to build a coherent and consistent magic
  system for each world that you generate, or each universe, so that things make more sense. So it isn't just
  generating another fireball spell". Dev page 2025: "Bridge myth and recorded history by converting myth output
  to world generation start map" and "Generated skills and attributes to support diverse magic systems".
- Why not then: the prototype was shown in 2016 and is still not in the game in 2025; every existing system
  (materials, interactions, creatures, sites) has to become parametric in the myth's output.
- What changed: a generated rule system can now be checked for consistency and explored automatically: model
  checkers and solvers find the degenerate loops, a swarm writes the consequences.
- A crack: a small logic of cosmogonies (entities, acts, substances, debts, taboos) whose models are generated,
  and a compiler from a model to (i) a typed spell calculus with conservation laws read off the myth, (ii) a
  terrain and ecology seed, (iii) the rites that societies in that world will discover. A machine tells whether
  it works by exhaustive search for resource loops in the generated calculus (the infinite-power exploit every
  tabletop rule set has) and by checking that every generated rite is derivable from the cosmogony and no
  underivable effect occurs anywhere in play.
- Opens: procedural physics more generally (the same compiler pointed at toy Lagrangians gives alternative
  chemistries); settings where theology is an empirical science for the inhabitants.

### 4. An economy that does not starve the towns

A whole-world economy in which every loaf, sword and coin is produced, moved and consumed by simulated agents,
stable enough to leave running for centuries of game time.

- Source: dev_single.html, "MERCHANT" arc: "I didn't want to mess around too much with having a real economy, or
  it would surely fall apart and all the towns would starve. Once I get up the nerve to tackle these problems, it
  would be a lot of fun to play a merchant or guild yourself." DF Talk #4: "the economy is so strangely developed
  in Dwarf Fortress; it really just needs to be rooted out and thrown in the gutter and then worked on again".
- Why not then: the first in-fortress economy (coins, rent, shops) was switched off in 2008 and has been off ever
  since. Agent economies have failure modes (hoarding, deflationary collapse, death spirals after one bad
  harvest) that only show after long runs, and one developer cannot run enough of them.
- What changed: large parallel runs are cheap; mechanism design is formalised well enough to state what a market
  rule guarantees; reinforcement-learned agents can stress a rule set far harder than scripted ones.
- A crack: a production-and-exchange kernel with conservation of goods proved, a family of market institutions
  (barter, fairs, guild price-fixing, coinage with debasement) as swappable modules with their guarantees stated
  as theorems, and a search that finds the parameter regions where a world of ten thousand agents survives a
  thousand years of harvests, plagues and sieges. The machine check is conservation (nothing appears or vanishes
  outside declared sources and sinks) and survival of settlements across the whole run ensemble.
- Opens: playable economic history; a laboratory for monetary questions where the counterfactual can be run; the
  merchant, the guild and the tax collector as roles.

### 5. The besieger that can always reach you

An attacker planner for a fully editable 3D world: whatever the player digs, floods, bridges or walls, the
attacker finds a sequence of bridging, tunnelling, climbing, damming and demolition that gets in, or proves
there is none.

- Source: DF Talk #2 (2009), near character 76,300: "from the edges of the map, whatever edge of the map they
  enter in, the game ultimately should be able to make a goblin be able to reach any other part of the map,
  through various devices. That could include bashing down a door, placing a bridge, piling up dirt, using a
  tower, using a rope". First delivered, in part, sixteen years later (Siege Update, November 2025).
- Why not then: it is planning in a state space the opponent rewrites, with fluids, machines and collapse; the
  community's standing joke is that any fortress can be made invulnerable with one raised drawbridge.
- What changed: planning as satisfiability, counterexample-guided synthesis and GPU-batched simulation; game
  agents that learn in editable voxel worlds.
- A crack: a siege engineer that takes the fortress as a program (its geometry, its mechanisms, its fluid logic)
  and synthesises an assault plan, with a certificate when it claims impregnability (a cut in the reachability
  graph that no available action removes). The machine check is the certificate, or the executed plan.
- Opens: the same engine is a red team for any physical-layout security problem; and the defender's side, a
  fortress with a proof that only starvation can take it.

### 6. Knowledge that can be lost: a civilisation's epistemic state

Track what each culture knows (how to make steel, what a vampire is, a point of law, a theorem) as a structured
object that is taught, written down, mistranslated, forgotten when the last holder dies, and rediscovered.

- Source: dev_single.html: "Bloat27, ABSTRACT KNOWLEDGE SYSTEM, (Future): Implement a more abstract 'knowledge'
  system. Right now it tracks what items a civilization uses and what creatures it has seen, but there could be
  general things like how good their crossbow making knowledge is or even points of philosophy and law, etc.
  Knowledge could be transferred, lost and rediscovered."
- Why not then: knowledge had no representation other than a flag; a later version added scholars who "discover"
  named topics from a fixed list, with no content.
- What changed: there are now large dependency graphs of actual knowledge (formal mathematics libraries with
  hundreds of thousands of statements and their prerequisite edges; chemical reaction databases; patent
  citation graphs) that can serve as the thing being transmitted.
- A crack: give simulated cultures real fragments of a real dependency graph. A scholar can only prove what her
  library's lemmas allow; a burned library removes edges; two cultures in contact merge graphs through a lossy
  translation. What exists at the end is a world whose intellectual history is checkable: every discovery in the
  chronicle is a derivation a proof checker accepts from what that culture held at that date.
- Opens: counterfactual history of science (find 9 below asks for exactly this); a measure of how fragile a body
  of knowledge is to the loss of a few holders.

### 7. A world that repairs itself: heroes without extinction

Let thousands of non-player adventurers live the same life the player does (hunting monsters, robbing tombs,
founding orders) without the world running out of monsters, tombs or peasants.

- Source: DF Talk #22 (2014), near character 1,526,300: "The trick with expanding AI adventure activity is the
  'repair of the world' issue. If you have a bunch of monster hunters, and night creature slayers running around
  slaying night creatures and killing monsters, they will quickly depopulate the world if there are too many of
  them, or if their job is a little too easy or if the night creatures don't replenish themselves".
- Why not then: this is population ecology with intelligent predators, and no one had the run budget to find
  where the stable regimes are.
- What changed: the mathematics is known (predator-prey with adaptive foraging, source-sink dynamics) and can be
  attached to the simulation as stated invariants; compute for ensembles.
- A crack: the narrative world as an ecosystem with a proved persistence property: every kind of story-bearing
  thing (a monster lineage, a ruin, a feud) has a renewal process, and the system is shown (by a Lyapunov-style
  argument checked in a proof assistant for the mean-field model, by ensemble runs for the full one) to keep
  each above a floor under any admissible population of adventurers.
- Opens: massively multiplayer worlds that players cannot strip-mine (the Ultima Online ecology problem);
  conservation biology's own question, asked of a system small enough to answer.

### 8. Cave-ins, floating fortresses and one framework for everything that moves

Structural integrity for arbitrary player-built structures, and multi-tile bodies (boats, lifts, siege towers,
moving fortress sections) that float, sink, tip and break by the same rules.

- Source: DF Talk #8 (2010), near characters 495,000 and 499,600: "when it comes to the larger structures I'm
  still not sure how or even ultimately if I'm going to handle that, because it is a difficult problem" and
  "boats are important once you get to fluids. Then you've almost got like a cave-in problem; does this
  multi-tile thing that you've built, perhaps tile by tile, and in whatever shape; does it float?" Dev page 2025:
  "Siege engine improvements depend on state of boats, lifts/moving fortress sections, since these should all use
  the same framework".
- Why not then: real statics on a mutable voxel grid at interactive rates, with rules a player can predict; the
  ship idea has been on the list since 2006.
- What changed: GPU voxel physics; verified numerics for linear elasticity are within reach of interval methods;
  the player-legibility problem can be attacked by generating the explanation with the answer.
- A crack: a voxel statics and buoyancy engine that returns, with every verdict, a certificate a player can read
  (the load path that fails, the metacentre that is too low) and that a checker validates with interval
  arithmetic, so that the engine's fast approximate solve is never trusted, only its certificate.
- Opens: destructible worlds where engineering is a real skill; the same certificates are what a building
  inspector would want from a structural solver.

---

## Part II. Reddit, by meaning and by token

### 9. Calculus by another road: a generator of alternative histories of discovery

`[semantic]` A worldbuilder wants an invented species to reach the same mathematics and physics by a different
path, with different notation, different motivating problems and a different order, and wants it to be right.

- Source: `reddit:1ktbx1b`, r/worldbuilding, 2025-05-23, "Is it possible to simulate important discoveries as
  someone with little experience in those fields?": "Say, if I wanted to reproduce the invention of calculus with
  the same end result (calculus) but with a different approach. And don't even get me started on different
  counting systems in a conlang." The top reply (`reddit:mtseqi5`): "You're overthinking it."
- Why not then: it needs someone who knows the whole dependency structure of early mathematics and physics well
  enough to re-derive it along another route, for a species with other senses and other practical needs.
- What changed: formal libraries make "what depends on what" an explicit graph; provers can be asked to derive a
  target from a restricted starting kit; language models can write the period prose.
- A crack: a system that takes a species sheet (senses, environment, economy, number system) and a target body
  of results, and searches the space of derivation orders for routes that are valid (each step machine-checked
  from what precedes it) and motivated (each step answers a problem that species would have). Output: a history
  of science with treatises, false starts, notations and priority disputes. For example, a people who navigate
  by sonar on a water world arriving at Fourier analysis before Euclidean geometry, with every theorem in their
  textbooks checked.
- Opens: an answer to which parts of our mathematics are forced and which are accidents of route; first-contact
  fiction with content; a way to teach a subject along a path nobody was ever taught.

### 10. Following the dominoes: a planet whose map could pass for a real one

`[semantic]` A geologist and historical sociologist says no invented world is coherent because nobody derives it:
geology to rivers to cradles of civilisation to symbols, each step caused by the last.

- Source: `reddit:1tuzor2`, r/worldbuilding, 2026-06-02, "A critique on the realism of fantasy": "You will never
  see a fantasy map that could be indistinguishable from a real world map, because it's absurdly hard to make,
  and there are no resources available to make one". And: "There's so many aspects that go into this that you
  can't really just do it yourself, but when I looked there is no project out there that you can just join".
  Earlier, `reddit:3gbyg4`, r/proceduralgeneration, 2015-08-09, "A World Map Generator (and some far-fetched
  plans)": "This is part of a more ambitious project in which I want to simulate the development of alternate
  histories."
- Why not then: the author is doing it by hand, four million years of hominin prehistory forward, alone, and is
  at "a 500 AD equivalent" after three years.
- What changed: mantle convection and plate codes, landscape evolution models, general circulation models that
  run on a desktop GPU, and agent models of settlement are all open; what is missing is the chain.
- A crack: one causal pipeline, deterministic from a seed: mantle and plates, orogeny and erosion, ocean and
  atmosphere circulation, soils and biomes, domesticable species, then settlement, state formation and the
  diffusion of crops, scripts and cults along the routes the terrain allows. The object at the end is an atlas
  with a provenance graph: click a border, a pilgrimage route or a word for "bread" and get the chain of causes
  back to a subduction zone. A machine tells whether a stage works by conservation and by the physical laws the
  stage claims (mass balance in erosion, energy balance in climate, Hack's and Horton's laws emerging in the
  drainage networks without being put in).
- Opens: counterfactual Earths (move one craton and rerun); a geography for every other find in this part.

### 11. Profoundly self-sufficient habitats: the closure of a technological civilisation at 500 people

`[semantic]` Found as the nearest neighbour, in the LessWrong chunk index, of a "what are the biggest moonshots"
seed. A space programme run on Earth: the full kit of machines, practices and culture by which fewer than 500
people keep a technological civilisation going for centuries, anywhere, from ambient resources.

- Source: `forums.posts` key `lesswrong::pCf2WcqFiAXieyD2j` (JenniferRM, 2011-11-09,
  `https://www.lesswrong.com/posts/gtwhEaZuJfX5uXtP2?commentId=pCf2WcqFiAXieyD2j`): "The goal would be to develop
  a suite of technologies and practices to enable small groups of humans (less than 500) to survive and thrive
  with a technological civilization for centuries in extreme environments and cultural isolation." And: "it would
  have to be relatively simple and self supporting, like 3D printers that can print their own components, highly
  efficient recycling systems, expertise in managing closed ecologies, cultural awareness of the dangers of
  culture loss/drift in small communities".
- Why not then: it was offered under "assuming arbitrary political/resource requisitioning powers". Nobody knows
  the answer to the prior question: what is the smallest set of processes that can remake every one of its own
  tools, and how many skilled people does it take to run it.
- What changed: that prior question is computable now. Process chemistry, machine-tool genealogy, semiconductor
  process flows and crop requirements are all written down; the closure of "what do you need to make this" can
  be chased by a swarm to a fixed point and the fixed point can be checked.
- A crack: the bill of materials of civilisation as a formal object: a typed graph of processes (inputs, tools,
  energy, labour-hours, skill, failure rate) closed under "every tool is itself an output", with a solver that
  minimises population and mass for a chosen ambient environment (regolith, seawater, desert air). The result is
  a design document for a seed, and a number: the minimum headcount at which the graph closes, with the
  bottleneck processes named. A machine tells whether it works by checking closure (no input without a producer
  inside the graph or in the declared environment) and by running the schedule forward for centuries of
  simulated breakage and deaths without any capability becoming unrecoverable.
- Opens: the real specification for a lunar or Martian settlement; a recovery manual that is complete by
  construction; the first quantitative answer to how fragile industrial knowledge is.

### 12. Build the Autoverse

Egan's Permutation City describes a cellular automaton with its own chemistry (32 atoms, bonds, no quantum
mechanics), a designed bacterium for it, a hobbyist community trying to make that bacterium evolve, and finally a
seeded planet. The book gives enough detail that readers have argued about whether its rule set could do what the
plot needs. Nobody has built it to find out.

- Source: `reddit:cc5rvll`, r/printSF, 2013-09-10 (`link_id t3_1m4fqt`): "the Autoverse is described as (IIRC) a
  three-dimensional CA with 255 states and a transition rule which is a function of the current cell and its
  neighbours. I don't think such a CA can implement gravity (except by implementing some other computational
  device, which I don't think is what's happening)." The premise, quoted at `reddit:neidzr5` (r/artificial,
  2025-09-16): "populations of a simple, designed lifeform, Autobacterium lamberti, are maintained by a community
  of enthusiasts obsessed with getting A. lamberti to evolve".
- Why not then: designing a discrete chemistry rich enough for metabolism and heredity is a search over rule
  space with a very expensive objective, and designing an organism in it by hand is the plot of the novel.
- What changed: GPUs run 3D automata with 10^10 cells; rule search can be driven by differentiable relaxations
  (the Lenia and neural-CA line showed this for patterns, not yet for chemistry); and a discrete chemistry's
  conservation laws can be proved once, for the rule, instead of hoped for.
- A crack: (i) a reversible, conservative 3D automaton with a small periodic table and bond rules, with mass,
  charge-like and energy-like invariants proved for the transition function; (ii) a compiler from reaction
  networks to arrangements of atoms; (iii) a hand-and-search-designed cell: membrane, a few enzymes, a template
  polymer, division; (iv) the long run. The first hard problem is (iii), getting a template polymer copied with
  an error rate under the threshold for the genome length. The machine check for the substrate is the invariant
  proofs; for the organism it is division with heritable variation counted directly from the lattice.
- Opens: a universe small enough to hold entirely in a proof assistant and big enough to have biology; Egan's
  actual question, whether such a world's inhabitants could infer their own physics.

### 13. The Tippyverse theorem: the society a rulebook implies

Take a tabletop rule system as physics, with nothing waved away, and derive the civilisation its rules force:
teleportation circles abolish geography, self-resetting food traps abolish farming, and so on. The forum
original was argued in prose over years.

- Source: `reddit:fo8v02n`, r/dndnext, 2020-04-23 (`link_id t3_g69l8y`, score 200): "there was a theorycrafted
  homebrew setting called Tippyverse that tried to realistically apply what some of the impacts of the high power
  and consistent magic in d&d 3.5 would be. Some of the concepts thrown around were self-resetting traps of
  Create Food and Water being used to end the need for farmlands." Readers of rational fiction do the same to
  novels in the comments; `reddit:d4e0fyl`, r/rational, 2016-06-18: "On the other hand, drat, someone actually did
  the math."
- Why not then: a rule corpus of thousands of pages in natural language, interactions quadratic in its size, and
  no way to know an argument had not missed a cheaper exploit.
- What changed: the corpus can be formalised by a swarm (the 3.5 SRD is open content; so are Pathfinder's and
  Magic's comprehensive rules); bounded model checking and planning find the exploits exhaustively up to a
  depth; economic equilibrium over a formal production set is a solved computation.
- A crack: the SRD as an executable semantics in a proof assistant, with every spell, feat and item a typed
  transition; a planner that finds every positive-sum loop (the known ones, such as the kobold who becomes a
  god at level 1, fall out as regression cases; the unknown ones are the prize); and an economy solver that,
  given the loops, computes what a rational society does with them. What exists at the end is a gazetteer of
  the forced setting, each claim linked to the rules derivation that forces it.
- Opens: the same pipeline over a tax code, a blockchain protocol or a game's item economy is an exploit finder
  with consequences attached; rule designers get a tool that says what world their rules make.

### 14. Spells from lawful blocks, all the way up

A magic that is a programming language over a small lawful substrate, where every spell anyone casts is actually
a program that runs, and the reader or player can predict it.

- Source: `reddit:cvm8oid`, r/rational, 2015-10-02 (`link_id t3_3n8ktn`): "They all seem to run into the same
  problem in my mind, namely that it would take an *enormous* amount of work to be at all realistic about what
  sort of spells could or would be built out of low-level lawful blocks."
- Why not then: an author would have to write the standard library of a civilisation: thousands of spells, the
  abstractions over them, the failure modes, the industrial ones.
- What changed: writing a large standard library against a small core, with tests, is the thing agent swarms are
  best at; and a small core can have its metatheory (conservation, termination where claimed, cost bounds)
  machine-checked.
- A crack: a core calculus of "mana" with a real cost semantics (energy, attention, material), a compiler to a
  simulated physical substrate (a rigid-body and thermal world is enough), and a library grown the way real
  engineering grows: guild standards, deprecated idioms, exploits and the patches for them, each spell
  certified for its resource bound. The machine check is the type and cost soundness theorem and execution in
  the simulated world.
- Opens: fiction and games in which cleverness transfers (a trick that works in the story works in the
  artefact); a teaching language whose programs visibly move matter.

### 15. Programmer-archaeology as a discipline with instruments

Vinge's Qeng Ho keep a fleet running on software thousands of years deep, and the prized trade is knowing what is
buried in it. The wanted thing is the instrument set for that trade.

- Source: `reddit:gudh55j`, r/printSF, 2021-04-13 (`link_id t3_mq1g2u`, score 120): "The idea of software becoming
  so monstrously deep, idiosyncratic and inter-dependent that it has become impossible to just re-write much of
  it without wrecking all of civilisation. The Programmer-archaeologist churns through the nest of ancient
  languages and forgotten tools to repair existing programs". `reddit:d7yvqhh`, r/AskReddit, 2016-09-23 (score
  263): "Over time there will be more and more really old systems with lost documentation and forgotten API's
  that will gradually run more and more of our infrastructure."
- Why not then: reverse engineering is paid by the hour and nothing accumulates; each excavation is thrown away.
- What changed: lifting binaries to a checked semantics is routine for the common architectures; agents can read
  a million lines of COBOL, JCL, MUMPS or ladder logic without boredom; and a recovered specification can be
  proved against the binary instead of trusted.
- A crack: pick a real stratified system whose sources are public or leaked and whose builders are gone (a 1970s
  mainframe banking core, a hospital system in MUMPS, a telephone switch's generic, a planetary probe's flight
  software) and produce the dig report: every layer dated, every interface given a formal contract, every
  contract proved against the code as it runs, and the fossils catalogued (dead code, epoch assumptions,
  workarounds for hardware that no longer exists). The machine check is the proof that the recovered contracts
  hold of the lifted binary.
- Opens: replacement of legacy systems layer by layer with the contract as the hand-over document; a stratigraphy
  of software as a field.

### 16. Counterfactual physics, mechanised: Orthogonal's universe computed to its chemistry

Egan changed one sign in the spacetime metric and derived, by hand and with his own programs, the wave
equation, the optics, the thermodynamics, an account of atoms and a biology. The wanted thing is a machine that
does this for any such change and carries it further than one author can.

- Source: `reddit:kz5utpy`, r/AskScienceFiction, 2024-04-12 (`link_id t3_1c1tyzq`): "He starts with one minor
  adjustment at a fundamental level (changing our Minkowski metric to a Euclidean metric) and then works his way
  up tracing the consequences from particle physics to chemistry to biology." `reddit:of6s2k3`, r/printSF,
  2026-04-09, notes the author's research papers with Baez and Christensen on Riemannian 10j symbols.
- Why not then: each rung (field theory, bound states, many-body, bulk matter) is a research project in our own
  universe, where the answers are at least known in advance.
- What changed: formalised differential geometry and analysis exist; validated numerics can certify spectra of
  the modified Schrodinger-like operators; a swarm can redo a textbook's worth of derivations under changed
  axioms and a checker can keep them honest.
- A crack: a "physics under hypothesis" library: state the kinematic group and the field content, and derive
  mechanically the dispersion relations, the two-body bound states with certified eigenvalue enclosures, the
  shell structure and a first periodic table, then the stability of bulk matter. Run it on Egan's Riemannian
  case first because his 80,000 words of notes are a published answer sheet for the lower rungs, then on
  signatures and dimensions nobody has worked out (his Dichronauts has two time-like dimensions). The machine
  check is the proofs and the interval enclosures.
- Opens: a map of which universes have chemistry at all, as theorems instead of anthropic folklore; a derivation
  engine that also runs on our own physics, where the textbook chain from Lagrangian to periodic table has never
  been formalised end to end.

### 17. Life from nuclear chemistry: looking for the cheela in nuclear pasta

Forward's Dragon's Egg puts a biosphere on a neutron star's crust, with nuclei playing the part of atoms and
everything a million times faster. He asserted the chemistry. The crust is now simulated for real.

- Source: `reddit:fj48mce`, r/scifi, 2020-02-29 (`link_id t3_fbcu4n`): "They live on a neutron star, so there are
  no electrons. Therefore there is no chemistry in the normal sense; instead, there is nuclear chemistry.
  Reactions in nuclear chemistry take place millions of times faster than comparable reactions in garden-variety
  chemistry".
- Why not then: in 1980 nobody could compute the phases of matter at nuclear density.
- What changed: astrophysicists run molecular dynamics of the inner crust with hundreds of thousands to millions
  of nucleons and find a zoo of self-organised structures (the "pasta" phases: gnocchi, spaghetti, lasagna,
  defects, helicoidal ramps like those in cell membranes). Nobody has asked the artificial-life question of
  those simulations: is there a regime with long-lived, information-bearing, copyable structure.
- A crack: a GPU nucleon-dynamics code with the standard semi-classical pasta potentials, and around it the
  apparatus of origin-of-life searches: sweep density, proton fraction, temperature and strain; detect
  metastable motifs; look for template effects (a defect pattern that biases the formation of its copy) and for
  autocatalytic sets among cluster rearrangements. The first hard problem is timescale: pasta relaxes slowly on
  the simulation clock. What exists at the end is either a catalogue of replicating motifs in nuclear matter or a
  quantitative reason the cheela cannot be.
- Opens: the general instrument (a detector for heredity in any many-body simulation) is the thing origin-of-life
  work lacks; it would run unchanged on dusty plasmas, vortex matter and magnetic skyrmion lattices, where the
  same "could something live here" stories are told.

### 18. Sixteen thousand sacks: finish the Stasi puzzle

In 1989 and 1990 the East German secret police tore up files faster than they could burn them. The pieces were
saved. Reassembly has been under way for thirty years and has barely started.

- Source: `reddit:h8vf6mk`, r/worldnews, 2021-08-14 (`link_id t3_p3uelz`): "Members of the Peaceful Revolution
  managed to save about 16,000 bags of hand-shredded paper, each one containing the shreds of about 3000 pages
  ... after 25 years they've only managed to reconstruct the contents of about 550 of those bags (about 1.7
  million pages) so far." `reddit:owu9eaw`, r/europe, 2026-07-11: "There are still shredded papers sitting in a
  basement in Berlin".
- Why not then: by hand it is a few bags a year; the Fraunhofer "ePuzzler" worked on a pilot and stalled on
  scanning throughput and on matching at scale.
- What changed: matching torn edges, paper texture, ruling, typewriter face and content jointly is now a learned
  problem with strong priors (language models know what a plausible German bureaucratic sentence is on both
  sides of a tear); the search is embarrassingly parallel.
- A crack: an open reconstruction engine developed on synthetic tears of period paper and typewriters, with a
  geometric verifier that accepts an assembly only when edge contours, fibre direction, print registration and
  text continuity all agree, so that every proposed page comes with a checkable residual instead of a score.
  The same engine is then pointed at archives that have published fragment scans. The hard first problem is the
  scanner: double-sided, registered, at a rate of millions of fragments.
- Opens: the Cairo Genizah's 300,000 fragments, burned and torn papyri, shredded corporate and state archives
  everywhere; a history of the GDR that currently sits in sacks.

### 19. Half a million tablets nobody has read

The bulk of the surviving writing of the ancient Near East is excavated, catalogued, in drawers, and unread,
because reading cuneiform is a skill held by a few hundred people and the tablets are guarded by the teams that
dug them.

- Source: `reddit:pewfe0c`, r/AskHistorians, 2026-10-09 (`link_id t3_1x1nomo`, score 163): "There are hundreds of
  thousands of Mesopotamian clay tablets housed in museum and university storerooms around the world that have
  never been published. The British Museum's collection alone has around 130,000 cuneiform tablets, the vast
  majority of which are unpublished." `reddit:hsijlkf`, r/AskHistorians, 2022-01-13: "Various groups also hoard
  tablets to that only their lineage of students can access them. For example, good luck accessing most
  unpublished tablets from Mari if you're not French."
- Why not then: labour and access. An edition of one archive is a career.
- What changed: photographs and 3D scans of several hundred thousand tablets are public (the CDLI and museum
  catalogues); sign recognition and Akkadian and Sumerian translation models exist; what has not been done is
  the whole pipeline at corpus scale with a philologist-grade apparatus.
- A crack: from image to edition for everything photographed: sign segmentation on the 3D surface,
  transliteration with per-sign uncertainty, lemmatisation, translation, and then the part only scale allows:
  joins between fragments in different museums, prosopography across archives (the same merchant in ten
  thousand receipts), reconstructed price series for barley and silver over two millennia, and the mathematical
  and astronomical texts checked by recomputation (a table of reciprocals or a lunar ephemeris is either right
  or it is a scribal error at a known sign, which also pins the reading). The machine check available here is
  unusual for the humanities: arithmetic, astronomy and accounting totals must come out.
- Opens: the economic history of the Bronze Age as a dataset; the same pipeline for Linear B, Old Chinese
  bamboo slips, Ottoman defters and every other archive where the readers are fewer than the documents.

### 20. Oxyrhynchus: one percent in 125 years

A rubbish dump of a Greek-speaking Egyptian town, excavated from 1896, yielded several hundred thousand papyrus
fragments. They are in boxes in Oxford.

- Source: `reddit:ipo0sfr`, r/classics, 2022-09-24 (`link_id t3_xmdg5e`): "They're sitting on half a million pieces
  of papyri discovered well over a century ago, about 1% of which has been published in 125 years, the contents of
  the unpublished part of the collection seem to remain top secret".
- Why not then: each fragment needs a papyrologist to read a difficult hand, identify the text if it is literary,
  and place it; and the collection has been closed.
- What changed: for the literary fragments, identification is a search against the whole of surviving Greek, and
  for unknown texts a language model can propose and bound restorations; for the documentary ones the formulas
  are regular. The Herculaneum scroll work showed that an open prize and open data move a papyrological problem
  a century in two years.
- A crack: the engine without waiting for the boxes: train and prove out on the roughly 5,000 published
  Oxyrhynchus items and on the other open papyrus collections (Michigan, Berlin, Duke): hand recognition,
  fragment joining, identification against the Thesaurus Linguae Graecae, and restoration with the constraint
  system made explicit (line length, metre for verse, letter traces as a set of admissible glyphs), so that a
  proposed supplement is a solution to stated constraints and can be enumerated exhaustively. Then make the case,
  with the tool in hand, for imaging the rest.
- Opens: lost Greek literature, which is in those boxes if it is anywhere; an administrative history of a
  provincial town across six centuries at the level of individual households.

### 21. The unread mathematicians: Leibniz's Nachlass and Grothendieck's late manuscripts

Two of the largest bodies of mathematical writing by first-rank mathematicians are mostly unread: Leibniz's
papers (the academy edition began in 1923 and is not expected to finish for decades) and Grothendieck's late
manuscripts, tens of thousands of pages.

- Source: `reddit:idjdsl0`, r/tolkienfans, 2022-06-24: "The philosopher Gottfried Wilhelm Leibniz died like 300
  years ago and they're still working through and publishing the unpublished works he left behind at his death."
  `reddit:e1hdxsy`, r/france, 2018-06-29, quoting the Notices biography: "À la Poursuite des Champs (Pursuing
  Stacks), which runs 1,500 pages ... During the 1990s he wrote a 2,000-page mathematical work on the foundations
  of homotopy theory called Les Dérivateurs".
- Why not then: an editor of Leibniz must read seventeenth-century Latin, French and German shorthand and know
  the mathematics; a reader of late Grothendieck must reconstruct definitions he never fixed.
- What changed: the scans are public (Hannover has digitised the Leibniz papers; Montpellier put 18,000 pages of
  Grothendieck online in 2017); handwriting models read both hands; and a formal library is now large enough
  that "say precisely what this page claims and check it" is a feasible reading method.
- A crack: read them by formalising them. For Leibniz: transcribe, translate, and reconstruct each calculation
  (his determinant and elimination work, the binary arithmetic, the characteristica sketches, the series
  manipulations) as checked mathematics, flagging where he errs and where he anticipates. For Grothendieck:
  turn Pursuing Stacks and Les Dérivateurs into a dependency graph of definitions, conjectures and sketched
  proofs, each stated formally against a modern library, each marked proved since (with the reference),
  refuted, or open. What exists at the end is an edition in which every mathematical sentence has a formal
  twin.
- Opens: the same for Euler's notebooks, Gauss's Nachlass, Ramanujan's notebooks, Galois's papers, Riemann's
  Göttingen fragments; a list of open problems mined from manuscripts nobody has read closely.

