# Expansive crawl: game technology and virtual worlds

Kimi's independent hunt, 2026-11-27. Sources are archived discussion rows, not retrospective summaries. Quotes preserve the source wording; dates are UTC where the archive supplies them. The proposals below deliberately do not prune for feasibility.

## Catalogue

### 1. A swamp that can actually die

A closed food web in which alligators eat snakes, snakes eat frogs, frogs eat flies, and player intervention propagates through the whole system. Not a cosmetic ecology: extinction, trophic cascades, migration, and recovery are all playable state.

- **Source:** [Steven J. Owens, “Idea of Heuristic MUDS,” rec.games.mud.admin, 1992-07-04](https://groups.google.com/g/rec.games.mud.admin/c/gIJ2Rf0nB8E/m/nD1LOZEDANQJ). “The main reason I never did this is, it takes a HELL of a lot of objects interacting constantly, which will probably kill just about any server...”
- **Why then:** A hosted MUD could not afford continuous interaction among that many entities.
- **Why now:** GPU population simulation, cheap durable logs, and swarm-authored experiments turn both compute and balancing into tractable work.
- **Real crack:** `obend` lowers a deterministic ecological kernel to GPU; `fn` stores every birth, meal, migration, and death. A machine replays scenarios, checks conservation and causal ancestry, and demonstrates both a trophic cascade and a genuine recovery without hidden restocking.
- **What opens:** A general laboratory for intervention in complex systems, and worlds whose nonhuman history matters.

### 2. The no-reset political ecology

A world combining combat, weather, ecology, military resolution, player law, and permanent consequences, explicitly rejecting area resets as the source of content.

- **Source:** [Geoff Tuffli, “Wizardhood on LPMuds,” rec.games.mud.admin, 1992-11-21](https://groups.google.com/g/rec.games.mud.admin/c/d0BVAzwtgsE/m/C-e7r2Dgh0kJ). “Within a couple of weeks, we will have combat, a full ecology (birth/hunt/death cycles), an economy, a military resolution system, weather and magic.” The same message calls resetting unnecessary on a MUSH.
- **Why then:** This was an ambitious volunteer MUSH built before cheap compute, robust persistence, or automated world testing.
- **Why now:** All those layers can share one proved event log and be exercised by thousands of agents continuously.
- **Real crack:** A persistent civilization simulator where no content respawns and every resource has provenance. Differential replay must show that removing a species changes prices, military supply, settlement survival, and later political choices.
- **What opens:** The transition from “game content” to a self-sustaining fictional political economy.

### 3. Extinction with accountable villains

The Ultima Online lesson, reopened rather than abandoned: allow ecological capture and extinction, but make manipulation legible, contestable, and reversible through play instead of silently deleting the system.

- **Source:** [Damion Schubert, “The Virtual Ecology,” MUD-Dev, 1999-07-26](https://mail.dworkin.nl/pipermail/mud-dev-archive/1999-July/010834.html). “They will kill all the newbie monsters just for spite, in between poaching animals to extinction.” Also: “Really wish the problems inherent in them had easy, pat answers.”
- **Why then:** The proposed safeguards destroyed the realism they were meant to protect, while a commercial game could not tolerate invisible systemic sabotage.
- **Why now:** Complete traces, counterfactual simulation, and agent economists can reveal who caused a collapse and what institutions prevent it.
- **Real crack:** A world with signed observations, ecological forecasts, bounties, protected commons, insurance, and enforceable conservation compacts. Tests prove both that extinction is possible and that specified governance mechanisms can stop named attack strategies.
- **What opens:** Experimental institutional design under adversarial pressure, not just prettier animals.

### 4. Shared dreaming inside an ecological world

Organelle proposed goal-seeking creatures, conversation, symbiotic ecologies, weather, and player-created dream realms that other players could be summoned into.

- **Source:** [Velphane, “Inventive MU-FRP staff sought,” rec.games.roguelike.development, 2001-04-09](https://groups.google.com/g/rec.games.roguelike.development/c/1bHhdehRkP8/m/-J_j-W6YeZwJ). “Players can dream, and summon others to dreams. (dreams are realms outside the normal playspace and theme)” and “Intelligent creatures that seek their own goals.”
- **Why then:** A small volunteer team was trying to build several unsolved systems at once in C.
- **Why now:** Agent swarms can author rule variants and tests; a verified base world can host foreign physics safely.
- **Real crack:** A shared main reality plus capability-isolated dream universes with import/export vows. A machine verifies that dream rules cannot mutate waking state except through explicitly consented channels, while NPC memory can carry a dream encounter back as an uncertain belief.
- **What opens:** Reliable shared hallucination, negotiated realities, and games about epistemology.

### 5. PhysMUD: replace the laws of the universe

A simulation engine intended to support arbitrary coherent laws: alternative gravities, black-hole time dilation, fluid environments, free fall, and deity-driven exceptions, rather than one hard-coded physics.

- **Source:** [Nathan Yospe, “Resets and repops,” MUD-Dev, 1997-03-19](https://mail.dworkin.nl/pipermail/mud-dev-archive/1997-March/000180.html). “The whole point of Physmud++ is that it can model any, _any_ set of laws to the universe.”
- **Why then:** Yospe was hand-building physics, persistence, networking, and tooling, and admitted the all-active simulation was too expensive.
- **Why now:** `obend` can make law definitions typed, GPU-resident, and mechanically checked; property tests can search for incoherence before players enter.
- **Real crack:** A “law compiler” producing CPU, GPU, and RTL worlds from the same semantics. Cross-backend traces must match exactly, and a proof catalogue establishes conservation, causal ordering, or deliberately chosen violations for each universe.
- **What opens:** A platform for explorable alternative mathematics and physics, not another physics sandbox.

### 6. Observation collapses coarse history

PhysMUD distinguished conscious, semiconscious, and unconscious objects; leaving a camera running forced hours of approximate history to become exact when someone requested the recording.

- **Source:** [Nathan Yospe, “Unique items,” MUD-Dev, 1998-03-03](https://mail.dworkin.nl/pipermail/mud-dev-archive/1998-March/005142.html). “Throw in the camera, and the time from one active state to the next _matters_.”
- **Why then:** This created an ugly dependency explosion and potentially enormous catch-up computation on a small server.
- **Why now:** Interval summaries, deterministic acceleration, lazy witnesses, and succinct proofs give a real implementation strategy.
- **Real crack:** Simulate unobserved regions statistically, but retain sufficient constraints to reconstruct every camera-visible event exactly. A checker compares replay against the recorded frames and proves no later player action altered an observed past.
- **What opens:** Planet-scale persistence with observation-sensitive resolution; also a computational metaphor worth exploring in its own right.

### 7. Bring Your Own Intelligence

Players were expected to write, buy, steal, and install AI code for bodies and objects, with all such code constrained by the same physics as human-controlled characters.

- **Source:** [Yospe, “Resets and repops,” 1997-03-19](https://mail.dworkin.nl/pipermail/mud-dev-archive/1997-March/000180.html). “I expect and encourage players to write AIs for whatever they feel an AI could handle better than they could...” and “the AI will have the same limits as a player.”
- **Why then:** Safe user programming, deterministic execution, resource accounting, and useful AI authoring were simultaneous barriers.
- **Why now:** Capability security, metered verified computation, and agent programmers are exactly the available strengths.
- **Real crack:** A capability-safe world VM where every avatar accepts signed behaviour modules. Sandboxed tournaments compare modules under identical sensory histories; proofs bound authority and resource use, while the actual world accepts only lawful inputs.
- **What opens:** An economy of autonomous bodies, reflexes, institutions, and delegated agency.

### 8. NPCs and players are the same kind of being

The server has one body model and one control path; a tag changes whether a body is driven by a network player, AI, computer control, or is switched out.

- **Source:** [Yospe, “Resets and repops,” 1997-03-19](https://mail.dworkin.nl/pipermail/mud-dev-archive/1997-March/000180.html). “My PCs and NPCs are not different classes... there is a single tag with enumerated values Player/AI/Comp Control/Switched Out...”
- **Why then:** Conventional engines privileged players everywhere, and running full NPCs continuously was costly.
- **Why now:** Uniform actor semantics makes agent occupancy, embodiment, and formal equivalence testing straightforward.
- **Real crack:** A body operating system in which any mind can inhabit any compatible body through a capability. Property tests prove identical action legality and sensory constraints across human and AI drivers; recorded bodies can later be audited by replaying their driver.
- **What opens:** Real artificial citizenship, transferable embodiment, and societies whose members can change implementation.

### 9. Gods are processes, not scripted events

Apollo controls sunrise and Artemis eclipses; sacrifices, prayers, and player quests change their decisions, so celestial mechanics become an ongoing agent-driven subsystem.

- **Source:** [Yospe quoting and extending Jon Lambert, “Resets and repops,” 1997-03-19](https://mail.dworkin.nl/pipermail/mud-dev-archive/1997-March/000180.html). “It may be that Apollo might wish to delay the sunrise to allow a favored player to gain advantage in an early morning attack...”
- **Why then:** This needed always-on agents coupled to global physical scheduling, with no obvious way to keep the world coherent.
- **Why now:** Agent gods can propose actions while a formal physics governor checks the resulting causal graph.
- **Real crack:** Generated pantheons whose portfolios are actual capabilities over simulation variables. Every miracle carries an auditable authorization and causal explanation; tests cover conflicting gods, delayed celestial events, and mortal countermeasures.
- **What opens:** Theology as distributed systems, and religions mechanically specific to each generated world.

### 10. A MUD that writes plots from the players’ pasts

KaVir’s generator assigns personalities and story hooks at character creation, weaves them into background histories, then combines hooks from different players into quests and recursively generated subplots.

- **Source:** [Richard Woolcock (KaVir), “Suggested theme,” MUD-Dev, 1998-06-25](https://mail.dworkin.nl/pipermail/mud-dev-archive/1998-June/006594.html). “I'm not talking about coding specific quests - that would be easy - I'm talking about coding a system that allows the mud to develop its OWN plots and quests...”
- **Why then:** The author explicitly called it a “*long* project”; plot coherence, world-state knowledge, and content validation were manual labour.
- **Why now:** Language agents can draft incidents while a formal world model rejects impossible or causally disconnected ones.
- **Real crack:** A plot algebra over actual relationships, places, objects, and unresolved goals. Generated quests must be executable by independent agents, change shared state, and preserve surviving hooks for later plots; a critic swarm scores coherence against full history.
- **What opens:** Infinite authored-feeling narrative with continuity no static content pipeline could supply.

### 11. The drama interpreter, not the dialogue tree

A writer distils a story’s essence and an AI interprets it around players’ self-motivated actions to produce a coherent dramatic arc.

- **Source:** [Joe Andrieu’s proposal quoted by Brandon Van Every, “narrative,” MUD-Dev, 2002-08-16](https://mail.dworkin.nl/pipermail/mud-dev-archive/2002-August/024613.html). “The goal here is to get a writer to distill the essence of a good story and use AI to interpret it given the context and actions of the player...”
- **Why then:** The objection was an explosion of endings and the absurdity of hand-writing for thousands of independent protagonists.
- **Why now:** Agents can maintain per-group story state, rehearse alternatives, and generate connective action instead of merely text.
- **Real crack:** A dramatic logic whose primitives are obligations, reveals, reversals, and irreversible world changes. A director controls hundreds of agents in simulation and must demonstrate arcs that remain coherent under unscripted player behaviour.
- **What opens:** Authorship of laws and tensions rather than branches; genuinely reusable dramatic works.

### 12. The multiplayer Super-Short-Story test

Bringsjord’s story test becomes a shared-world criterion: can machine game-masters produce in-world events and retellings indistinguishable from skilled human ones, without resetting the world to make the story work?

- **Source:** [Joe Andrieu, “A footnote to Procedural Storytelling,” MUD-Dev, 2000-05-04](https://mail.dworkin.nl/pipermail/mud-dev-archive/2000-May/013666.html). “Transforming this to MUDs is, shall we say, a challenge.” The message defines the SSS test as comparing 500-word human and computer stories from the same opening.
- **Why then:** Existing systems focused on one player, a tiny stage, or standalone text generation.
- **Why now:** Many interacting agents can generate both the events and the evidence used for blind comparison.
- **Real crack:** Paired human/agent campaigns run under identical world constraints; blinded judges compare traces and retrospectives, while a separate checker proves no hidden state edits occurred.
- **What opens:** A falsifiable target for computational drama, replacing vague claims of “emergent storytelling.”

### 13. Hide every number and let players invent science

Remove displayed RPG statistics so that players must build instruments, controlled experiments, units, and theories to quantify the world themselves.

- **Source:** [Derek Licciardi, “Why give the players all the numbers?”, MUD-Dev, 2003-09-15](https://mail.dworkin.nl/pipermail/mud-dev-archive/2003-September/028268.html). “Even if you hide the numbers completely, players will make up a science aimed at quantifying your world.”
- **Why then:** Designers debated this as presentation, not as an opportunity to implement a full epistemic instrument stack.
- **Why now:** Agent scientists can run millions of experiments, fit causal models, and expose reproducible discoveries without turning play into a wiki lookup.
- **Real crack:** A world with latent mechanics, craftable sensors, noisy observations, notebooks, and shared theory artefacts. Success is not guessing a hidden scalar but recovering predictive models, confidence intervals, and anomalies from archived experiments.
- **What opens:** Games whose technology tree is the actual growth of public knowledge.

### 14. Every artifact has a life story

Replace randomly statted loot with objects whose manufacture, ownership, damage, repairs, thefts, and role in events remain discoverable and affect later play.

- **Source:** [Derek Licciardi, “Logical MUD Areas,” MUD-Dev, 2001-05-07](https://mail.dworkin.nl/pipermail/mud-dev-archive/2001-May/018351.html). “The most fantastic thing about Excalibur was the tale that surrounded the swords existance and not the fact that it would protect from evil and had minor healing powers.”
- **Why then:** Most engines generated an item template and discarded the history that could make it meaningful.
- **Why now:** `fn`-style provenance logs and generated historical narrative make object biographies cheap to retain and query.
- **Real crack:** A content-addressed object lineage spanning multiple games and avatars. Machines answer provenance queries from raw events, detect forged histories, and test that later descriptions refer only to events the object actually participated in.
- **What opens:** Archaeology, relic markets, museums, authentication, and narrative inheritance across worlds.

### 15. Procedural places with reasons to exist

The response to endless random forest paths is not fewer generated places: it is generated geography, ecology, history, and story bound together so a place can be investigated rather than merely crossed.

- **Source:** [Adam Wiggins, “Mass Creation OLC Functions,” MUD-Dev, 1999-03-17](https://mail.dworkin.nl/pipermail/mud-dev-archive/1999-March/009744.html). “If you desire your areas to be ends in themselves, each one telling a story and with a specific history, which players can explore at leisure and soak up the atmosphere...”
- **Why then:** Generation produced room descriptions and encounters, not causes, evidence, and history.
- **Why now:** Swarms can generate candidate worlds while theorem-like consistency checks and explorer agents reject incoherent ones.
- **Real crack:** Generate a region backward from causal events and forward into physical remains. Agents must infer those events from ruins, fauna, documents, and witness disagreement; hidden ground truth remains replayable.
- **What opens:** Infinite worlds with investigative depth and geographically meaningful memory.

### 16. A MUD of MUDs

Administration becomes progression: as players learn, they receive larger authoring capabilities and eventually sub-worlds inside the shared universe.

- **Source:** [Matthew Fuller, “META: list ‘peerage’,” MUD-Dev, 1999-01-26](https://mail.dworkin.nl/pipermail/mud-dev-archive/1999-January/009410.html). “Interesting meta-approach; maybe a mud of muds, where higher 'level' players get more 'stuff' on their sub-muds...”
- **Why then:** The discussion assumed customization ultimately required arbitrary C, which made safe delegation all-or-nothing.
- **Why now:** Capabilities, resource proofs, live images, and frozen checkers support graduated authority without trusting everyone with the host.
- **Real crack:** Nested Smalltalk-like worlds with an escalating ladder from editing a description to defining physics. Each level has machine-checkable authority and resource budgets; migration between levels preserves state and cannot exceed granted capabilities.
- **What opens:** A self-teaching civilization of worldbuilders and a practical houyhnhnm-computing environment.

### 17. One war, many ontologies

Connect a strategic game like Federation & Empire to tactical battles in Star Fleet Battles: strategic moves instantiate playable tactical worlds, whose outcomes return to the strategic ledger.

- **Source:** [Travis Nixon, “DNA Game Patent,” MUD-Dev, 2001-08-01](https://mail.dworkin.nl/pipermail/mud-dev-archive/2001-August/020197.html). “An online version of Federation and Empire that interconnects with an online Star Fleet Battles. Battles would be set up in F&E and then played in SFB.”
- **Why then:** Licensing was one barrier, but so were incompatible engines, scales, timing, and state reconciliation.
- **Why now:** A proved cross-engine event protocol can make those boundaries explicit instead of improvising them.
- **Real crack:** A recursive game network where economic, strategic, tactical, and physical engines exchange certified state summaries. Cross-level invariants check forces, losses, territory, and time; agents can enter any battle at its native scale.
- **What opens:** Universes composed from independently authored games rather than one monolithic engine.

### 18. Edit the past, recompute civilization

A time-travelling roguelike in which small interventions alter terrain, towns, races, abilities, and genocides through long-horizon causal propagation rather than a few hard-coded switches.

- **Source:** [“Need help with roguelike,” rec.games.roguelike.development, 2010-08-31](https://groups.google.com/g/rec.games.roguelike.development/c/g7cVWHZC_SI/m/0gv37oE_rDIJ). “There is also the opportunity for something much more interesting - implementing procedurally-generated changes over a long-term time span.”
- **Why then:** The usual implementation was a handful of designer-authored links; arbitrary causal recomputation demanded an actual historical simulator.
- **Why now:** Deterministic worldgen, incremental recomputation, and `resequence-rs` provide exactly the right substrate.
- **Real crack:** A branching world history with causal dependencies from edited objects to future facts. Agents test interventions and machine-check both that affected descendants change and unrelated branches remain stable.
- **What opens:** Counterfactual history as a playable computational object.

### 19. Multiplayer genealogy across time zones

Players in different eras alter their shared descendants, personality, possessions, and probability of existing; one player’s intervention can erase the object another is carrying.

- **Source:** [Andy Mucho and reply, “Geneaology games!”, comp.games.development.design, 1999-05-31](https://archive.org/download/usenet-comp/comp.games.development.design.mbox.zip#43071). “I'm kinda imagining a huge multiplayer game with loads of peeps playing on different time zones, *all* affecting the future by their actions.”
- **Why then:** This was a vivid design without a consistency model for simultaneous edits and disappearing ancestry.
- **Why now:** Explicit temporal transactions, probabilistic worlds, and retrocausal scheduling can be explored systematically.
- **Real crack:** A many-era world where existence and inheritance are computed relations. Model checkers enumerate paradox policies, while live tests force two players to race for an ancestor, artifact, or bloodline and verify identical outcomes on every replica.
- **What opens:** Games about genealogy, identity, and contested causality rather than merely resetting a level.

### 20. Time travel with no designer exceptions

Loop Thesis aimed at a constantly running, internally consistent time simulation in which mechanics and even level storage emerge from the same rules; multiplayer lets one player remain in the future while another edits the past.

- **Source:** [danShumway, HN item 31505562, 2022-05-25](https://news.ycombinator.com/item?id=31505562). “All of the time travel mechanics are emergent from that simulation, nothing is faked...” and “when you understand the core mechanics... if you think of something that you should be able to do, it works even if I didn't pre-plan it...”
- **Why then:** The remaining problem was not only engine design but producing enough content and testing its strange consequences.
- **Why now:** Property-based agent exploration can find unplanned mechanics and convert them into levels automatically.
- **Real crack:** Combine the timeline engine with a Lean specification and a swarm of puzzle provers. Every shipped puzzle has a replayable solution; every rejected mechanic has a concrete counterexample; cross-player timeline convergence is checked.
- **What opens:** A general methodology for building games from deep, exception-free rules.


### 21. The particle-only game engine

Every apparent object is a stable arrangement of simulated particles; damage, construction, materials, creatures, and new mechanics emerge from composition rather than per-object scripts.

- **Source:** [AndrewKemendo, HN item 9396470, 2015-04-17](https://news.ycombinator.com/item?id=9396470). “Back in the 90s when I wanted to be a game developer I thought that the perfect game engine would be a scaled up particle emulator - making every ‘object’ just a complex of particles.”
- **Why then:** The author returned two decades later still convinced, but ordinary engines could not afford the scale or numerical rigour.
- **Why now:** GPU kernels, adaptive resolution, and certified multiscale approximations offer a route; agent physicists can discover useful stable structures.
- **Real crack:** A universe in which the same particles underpin a cog, a wound, and a ecosystem. Cross-scale equivalence tests prove coarse objects reproduce fine-grained behaviour within measured bounds, with fine simulation invoked on demand.
- **What opens:** A unified engine for games, materials research, and artificial chemistry.

### 22. The city that never forgets your parked car

A persistent urban world in which vehicles and pedestrians do not vanish when the camera turns away; prior actions remain physically present and later become evidence.

- **Source:** [“cars are disappearing. Someone to change this?”, comp.games.development.design, 2002-06-12](https://groups.google.com/g/comp.games.development.design/c/bFBJvOS9RnE/m/13K8wh9ihokJ). “GTA3 would be beter if it at least didn't make pedestrians and vehicles disappear simply because the camera isn't facing them...”
- **Why then:** Despawning was an accepted memory optimization and the reply called full persistence unnecessary.
- **Why now:** Tiered simulation, cheap storage, and deterministic catch-up make continuous identity affordable.
- **Real crack:** A city-scale persistent object graph with exact local state and proved distant approximations. A machine follows any object for days, compares its reconstructed history to observations, and checks that crimes, congestion, and abandoned property persist.
- **What opens:** Long-form urban stories, investigation, infrastructure, and consequences beyond player attention.

### 23. A city game accurate enough to settle arguments

A city builder whose mechanisms are sufficiently validated that infrastructure experiments in the game support conclusions outside it.

- **Source:** [mcv, HN item 35053113, 2023-03-07](https://news.ycombinator.com/item?id=35053113). “It would be great if a game like that was such an accurate city simulation that you could use it to experiment with different kinds of infrastructure and draw conclusions from that.”
- **Why then:** Entertainment models hid assumptions and were never instrumented or validated as scientific models.
- **Why now:** Agent swarms can curate empirical datasets, infer missing mechanisms, run calibration, and generate falsification suites at scale.
- **Real crack:** A playable model with versioned assumptions, uncertainty, source links, and counterfactual experiments. Every mechanic has held-out validation tests; policy outputs carry calibrated error and explicit sensitivity analyses rather than false precision.
- **What opens:** A bridge between simulation games and participatory public modelling.

### 24. Interview every citizen

Instead of reducing neighbourhood welfare to a police-station radius, interview individual simulated people about their lives, including concerns the mayor cannot fix.

- **Source:** [dagorenouf, HN item 35049830, 2023-03-07](https://news.ycombinator.com/item?id=35049830). “Would be cool if we could zoom-in to a specific person in the game, and ask them how they actually feel living here, what they like or dislike about it.”
- **Why then:** Citizens were aggregate inputs to global formulas, not persistent people with grounded experiences.
- **Why now:** Language interfaces can expose an existing simulation’s memories without needing canned dialogue.
- **Real crack:** Each citizen has a bounded autobiographical memory and social ties; answers cite actual events in the city log. Consistency tests compare testimony with witnessed history, and populations develop differing interpretations rather than one global happiness score.
- **What opens:** Ethnography as gameplay and a way to inspect simulation from inside.

### 25. Continuous integration for meaning

An end-to-end agent playthrough tests not just UI and crashes but pacing, comprehension, writing, and game flow, reporting changes such as a twenty-percent increase in time to chop the first tree.

- **Source:** [gsuuon, HN item 39696213, 2024-03-13](https://news.ycombinator.com/item?id=39696213). “This would be cool to see as a game dev CI tool, an end-to-end playthrough test which would validate not only UI but the writing and game flow.”
- **Why then:** Automated tests stopped at mechanical assertions because playing and interpreting a game required people.
- **Why now:** Multimodal agents can play builds, explain confusion, and generate minimal reproductions around regressions.
- **Real crack:** A population of differently skilled agents plays every commit under fixed seeds. It produces replayable traces, narrative-comprehension probes, difficulty distributions, and counterexamples to intended player knowledge.
- **What opens:** Systematic engineering of experience, and automatic discovery of mechanics nobody designed.

### 26. The non-stereoscopic panacea of education

A game that makes abstract concepts directly explorable, with the hard requirement that a learner can manipulate Hilbert spaces or intermediate values rather than merely watch an attractive visualization.

- **Source:** [Hydraulix989, HN item 11186401, 2016-02-27](https://news.ycombinator.com/item?id=11186401). “Why doesn't there yet exist the non-stereoscopic panacea computer game of education?” The same comment asks what to build to teach Hilbert space.
- **Why then:** “Educational VR” supplied presence without a general mechanics of abstraction or evidence of learning.
- **Why now:** Proof assistants, programmable simulations, and agent tutors can construct concept-specific worlds and verify understanding.
- **Real crack:** A mathematical multiverse where proofs unlock physical laws and learners build counterexamples as machines. Mastery is tested by transferring a concept to an unfamiliar world, not by repeating a demonstration.
- **What opens:** Explorable mathematics tied to the rest of this person’s proof and simulation stack.

### 27. Search the space of political economies

Input an economic or political system, observe monopolies and cartels emerge, then search policies and distributions rather than watching one hand-tuned scenario.

- **Source:** [simion314, HN item 29305901, 2021-11-22](https://news.ycombinator.com/item?id=29305901). “I wish there would be a game engine or program where we can input an economic/political system and see what happens... a search algorithm to find the best strategy to distribute money, healthcare, education...”
- **Why then:** This would have been one opaque model producing unjustified certainty.
- **Why now:** Swarms can instantiate many heterogeneous agent societies, search mechanisms, and explicitly map when conclusions fail.
- **Real crack:** A policy laboratory with executable constitutions, adversarial agents, distribution-sensitive objectives, and reproducible elections and markets. Every claimed policy win includes a machine-found regime where it loses and the evidence for both.
- **What opens:** Mechanism discovery, constitutional stress testing, and playable institutional science.

### 28. Multiplayer as a theorem about the language

Write a game once and obtain rollback networking because every program in the language is deterministic and snapshottable, rather than retrofitting authority and serialization per entity.

- **Source:** [BSTRhino, HN item 50419021, 2026-11-08](https://news.ycombinator.com/item?id=50419021). “For 4+ years I've been working on a game programming language which makes your game multiplayer automatically! Every program written in easel is guaranteed deterministic and snapshottable...”
- **Why then:** This is an ongoing counterexample to the usual engine architecture; the hard part has been years of language and latency work, not a missing product category.
- **Why now:** It can be combined with formal determinism proofs and large adversarial test fleets.
- **Real crack:** An `obend`-style language that emits identical CPU/GPU traces, incremental snapshots, and rollback proofs. Network fuzzers permute delay, duplication, and partitions while a checker compares every client’s canonical history.
- **What opens:** Persistent worlds, time travel, replay, and audit become the same primitive.

### 29. Byzantine consensus as the physics of a shared world

All match participants execute the simulation; a divergent client is caught because its economy, unit behaviour, and projectile history disagree with the other replicas.

- **Source:** [ZephyrSkies, HN item 46120455, 2025-12-02](https://news.ycombinator.com/item?id=46120455). “If 15 machines can agree on an event happening in the simulation, and 1 can't, why should the 1 be trusted?”
- **Why then:** Ordinary lockstep detects desync but does not by itself provide an auditable, long-lived world or a succinct portable certificate.
- **Why now:** Recursive proof experience makes it possible to compress replicated history into something an outside verifier can check.
- **Real crack:** A persistent world with quorum-signed checkpoints and STARK-backed simulation segments. A verifier rejects forged resources or impossible projectile paths without re-executing the entire match; disputes identify the first divergent instruction.
- **What opens:** Servers that cannot secretly rewrite history and trustworthy user-hosted worlds.

### 30. A planet with no shard boundaries

Dynamic worker regions and load-sensitive travel replace independent copies of the same world; crowds, battles, and migration remain in one causal simulation.

- **Source:** [bob1029, HN item 34507242, 2023-01-24](https://news.ycombinator.com/item?id=34507242). “Imagine flight routes in WoW. If the cost to take a flight was modulated by the system load in the desired target region, you could create a much more seamless way to make this work.”
- **Why then:** Dependent mutable state made horizontal scaling radically harder than adding servers, and commercial demand did not justify the mountain of work.
- **Why now:** Actor decomposition, deterministic regions, incremental state transfer, and agents generating stress scenarios make a real attack possible.
- **Real crack:** A single planetary simulation with migratory region ownership and formally specified cross-boundary interactions. Agents deliberately converge on one point while tests prove no duplicated objects, lost messages, or contradictory regional clocks.
- **What opens:** Shared geography at civilizational scale and computation-aware game design.

### 31. Every entity is an actor, including the physics

An actor language models both physical entities and NPC behaviour, avoiding separate bolted-on systems for mind, matter, and networking.

- **Source:** [techdragon, HN item 11906251, 2016-06-14](https://news.ycombinator.com/item?id=11906251). “Actor based modelling of physical entities and of ‘Ai’/NPC behaviour is reason enough I want to explore Erlang/Elixir for a video game engine.”
- **Why then:** The ecosystem lacked graphics and physics tooling, so the author was contemplating an awkward multi-runtime workaround.
- **Why now:** A compiled actor calculus can target GPU, CPU, and FPGA while preserving explicit message causality.
- **Real crack:** One verified actor semantics for cells, bodies, minds, institutions, and servers. Every observable trace decomposes into legal messages, and different backends must reproduce the same partial order.
- **What opens:** Massive simulation without hiding the hard concurrency inside a frame loop.

### 32. Replay equivalence for every reconstructed game

A reverse-engineered engine is accepted only when recorded original-hardware inputs drive it through the same playthrough, turning “seems accurate” into a growing corpus of executable evidence.

- **Source:** [Herdinger, HN item 45607786, 2025-10-16](https://news.ycombinator.com/item?id=45607786). “Dungeon Master... the developer recorded inputs on actual hardware and checked that the play through reaches the end of the game provided the same inputs.”
- **Why then:** A single engine has no broad validation corpus; reverse engineering remained painstaking manual labour.
- **Why now:** Swarms can lift functions, infer data structures, record traces, and repair divergences continuously.
- **Real crack:** A universal reconstruction pipeline that emits readable Lean/Rust, a matching binary, and per-frame state comparisons against original hardware. Coverage agents search inputs that reach untested states.
- **What opens:** Lossless resurrection of whole software ecosystems and moddable worlds with trustworthy semantics.

### 33. A fuzzer that holds a world record

Search tool-assisted speedruns as an automated programme: mutate inputs, execute deterministic emulators in parallel, and return a replay that beats the human record.

- **Source:** [bumbledraven, HN item 44999692, 2025-08-23](https://news.ycombinator.com/item?id=44999692). “It would be neat if a fuzzer could help set a new tool-assisted speedrun (TAS) record.”
- **Why then:** Most TAS work still depended on painstaking frame-by-frame human specification and game-specific insight.
- **Why now:** Large build boxes, learned value functions, coverage guidance, and agent-written game-specific mutators are available together.
- **Real crack:** A general TAS fuzzing service over emulator cores. Every submission contains ROM identity, input log, deterministic replay, and independently recomputed completion time; agents compete to produce verified improvements.
- **What opens:** Automated exploit discovery and a new empirical map of game possibility spaces.

### 34. Beat the best human TAS, not the best human player

The ambitious comparison is not an AI under a superficial actions-per-minute cap, but an agent outperforming the best frame-optimized human construction.

- **Source:** [rcxdude, HN item 39702601, 2024-03-14](https://news.ycombinator.com/item?id=39702601). “It would be very interesting if such an approach can beat human-created TAS.”
- **Why then:** AI comparisons hid machine micro behind averages and did not target the stronger human-plus-tools baseline.
- **Why now:** Search can be combined with reverse engineering and exact replay rather than evaluating only live agents.
- **Real crack:** Human and machine teams receive identical emulator tooling and unbounded offline analysis but no direct memory writes in the submitted inputs. Independent verification establishes the shortest known trace and publishes all discovered techniques.
- **What opens:** A genuine contest over optimal play and a source of strategies humans can subsequently learn.

### 35. Lift the game into a fast surrogate, then prove the surrogate

The Arkanoid TAS author disassembled gameplay into C++, compared replayed memory against the emulator until convergence, then spent roughly a core-year searching instead of emulating every irrelevant system.

- **Source:** [Chef_Stef, TASVideos submission 6347, 2019-04-01](https://tasvideos.org/6347S). “The next step was proving it was equivalent to the original... fed Baxter's TAS inputs into the engine and compared memory values against what BizHawk showed for any divergence.” Also: “I'd love to see this happen for more games.”
- **Why then:** One game required disassembly, a custom engine, search design, and a year of execution on six cores.
- **Why now:** `don`, agent reverse engineers, GPUs, and equivalence checking turn this into a repeatable research pipeline.
- **Real crack:** Automatically extract decision-relevant transition systems from ROMs, compile them to GPU, and search decision points rather than frames. Differential fuzzers must find no divergence; final inputs always run on the full original emulator and hardware.
- **What opens:** Fast scientific twins for legacy simulations and exhaustive exploration previously priced in lifetimes.

### 36. Symbolic execution as a game player

A Tetris run used reverse engineering, symbolic execution, SAT/SMT, and emulator search to remove six frames, while candidly leaving optimality and real-hardware verification open.

- **Source:** [ThorWeb, TASVideos submission 10790, 2026-10-16](https://tasvideos.org/10790S). “Using my AI-assisted optimization environment, I analyzed the original ROM, using methods including reverse engineering, symbolic execution, and SAT/SMT solvers.”
- **Why then:** This is a current hint of the larger programme, not its completion: the author says the result may not be optimal and was not hardware-tested.
- **Why now:** The missing piece is a solver-backed account of the whole game, not another local optimization.
- **Real crack:** Lift ROM and console timing into a combined transition model; synthesize inputs and produce either a shorter replay or a verified lower bound. Console verification closes the final semantic gap.
- **What opens:** Certified optimal play, puzzle completeness proofs, and automatic analysis of arbitrary small machines.

### 37. Turn every cartridge into an accidental general-purpose computer

Total-control runs use legitimate controller inputs to make a game execute attacker-chosen behaviour; the programme is to discover, program, and verify these strange machines systematically.

- **Source:** [Masterjun, TASVideos submission 4156, 2014-01-06](https://tasvideos.org/4156S). “My first submission of 2014 is a Total Control TAS... you can say that this was console verified.” The listed goal is “arbitrary code execution, playaround.”
- **Why then:** Each exploit demanded rare, highly specific manual knowledge of sprite state, memory layout, and timing.
- **Why now:** Symbolic search and agent reverse engineers can hunt whole classes of state-corruption routes.
- **Real crack:** An exploit compiler that takes a ROM and target computation, searches reachable memory corruptions, and emits a controller-only implementation. Original hardware must execute it; a proof maps game-visible actions to the resulting machine state.
- **What opens:** A new weird-computer taxonomy and games within games that no manufacturer shipped.

### 38. The hardware root of replay trust

TASBot-style replay validates emulated runs on original systems; extend that into a continuous hardware laboratory for emulators, reconstructions, and generated games.

- **Source:** [TASVideos, “Console Verification,” page last edited 2026-06-27](https://tasvideos.org/ConsoleVerification). “Console verification... is the process of playing a sequence of controller inputs, such as a TAS, on a real game system with super-human accuracy and precision.” Its primary use is validating emulator-created runs.
- **Why then:** Verification was a specialized event and hardware project, not a routine check attached to every tool.
- **Why now:** FPGA targets, automated input rigs, and swarms can turn disagreements into minimized hardware tests.
- **Real crack:** A rack abstraction for real and FPGA consoles with canonical input logs, video capture, and cycle traces. Every discovered divergence generates a reduced testcase and updates the relevant formal hardware model.
- **What opens:** Empirically grounded hardware semantics and trustworthy preservation of timing-sensitive works.

### 39. A universal, lawful tool layer for every game engine

TASVideos wanted per-game and per-engine tools with open source, portable playback, timing, documentation, determinism, and—crucially—no input capabilities unavailable to an ordinary player.

- **Source:** [Memory and feos, TASVideos topic 22894, 2021-11-11/12](https://tasvideos.org/Forum/Topics/22894). “Something that I have been wanting for a long time is support for single game/series/engine tasing tools.” Feos adds: “What regular player can not do, should not be possible in the input format either.”
- **Why then:** Encoding, determinism, movie formats, and engine-specific modifications made even experts’ setups fragile.
- **Why now:** Instrumented deterministic runtimes and generated adapters can share verification rather than each community rebuilding it.
- **Real crack:** A common input capability model spanning native PC games, emulators, Flash, and custom engines. Tools prove they cannot write coordinates or velocity directly; all runs replay from documented initial state.
- **What opens:** Search, CI, accessibility, and preservation for software that was never designed to expose an API.

### 40. Program-slice old games into composable engines

Automatically slice ROMs into isolated levels and subengines using input-movie control traces and memory watches, remove assets, synthesize initial state, then recombine them into playlists and new works.

- **Source:** [derefr, HN item 38194424, 2023-11-08](https://news.ycombinator.com/item?id=38194424). “That ‘cutting down’ of ROMs into game engines would be automatic/generalized, and would involve... ‘program-slicing’, applied to the domain-specific tooling of emulation.”
- **Why then:** This required generalized reverse engineering plus a new publishing and rights model, so it remained a “pie-in-the-sky” use case.
- **Why now:** Decompilation agents can infer boundaries and prove preserved behaviour; content-addressed assets can be supplied independently of local ROMs.
- **Real crack:** A compiler from recorded play into minimal executable subworlds. Differential tests prove each slice matches the original on its supported input envelope, while asset substitution and engine composition produce new replayable games.
- **What opens:** A universal museum where every mechanic, room, and minigame is addressable and buildable upon.

### 41. Generate the cosmology before the map

Dwarf Fortress’s unfinished myth programme generates creation chronologies, explanations of death and magic, primordial beings, magical landforms, and then forces subsequent world generation to respect them.

- **Source:** [Bay 12, Dwarf Fortress development page, updated 2025-12-18](https://www.bay12games.com/dwarves/dev.html), “Creation Myths and Magic Systems.” “Creative actions taken by gods and ancient races, cosmic eggs and primordial chaos, resulting in humans, dwarves, the land, and every other in-game object.”
- **Why then:** The page explicitly says maintaining and implementing the development material is enormously time-consuming; this is a programme measured in years.
- **Why now:** Agents can generate candidate cosmologies and compile their constraints into worldgen and tests in parallel.
- **Real crack:** A myth-to-universe compiler with a proof that every historical event and game rule descends from the myth. Explorers reconstruct the creation account from physical evidence, while a checker rejects contradictory terrain, species, and magic.
- **What opens:** Procedural metaphysics, comparative mythology, and worlds that are different all the way down.

### 42. Gods that participate in history

Generated deities, spirits, demons, wizards, covens, and their confused or imperfect agents become actors in civilization rather than names attached to bonuses.

- **Source:** [Bay 12 development page, updated 2025-12-18](https://www.bay12games.com/dwarves/dev.html). “Further involvement of deity-level beings and their servants in mortal affairs” includes divine law, integration with civilizations, and “Conflicts between deities or the confused/imperfect agents of a single deity.”
- **Why then:** This awaited the generated myth, law, villain, army, and magic frameworks rather than existing as an isolated feature.
- **Why now:** Agent societies can carry those frameworks together, with formal capabilities preventing miracles from becoming arbitrary server edits.
- **Real crack:** Divine agents with generated goals, incomplete information, worshipper networks, and bounded powers. Tests replay schisms and conflicting commands, proving that even gods learn through events and cannot exceed the authority their cosmology grants.
- **What opens:** Political theology, negotiated divine law, and religions with actual institutional behaviour.

### 43. Rewrite metaphysics while the world runs

Allow players and historical actors to resurrect dead gods, remove or restore magic, open portals, and permanently alter myth-level landforms during ordinary play.

- **Source:** [Bay 12 development page, updated 2025-12-18](https://www.bay12games.com/dwarves/dev.html). “Allow permanent changes to occur to myth-level landforms, magic, gods, etc. during regular world gen,” including “Removing or reawakening magic in the world.”
- **Why then:** Most game engines treat global rules as constants because changing them invalidates content and cached state.
- **Why now:** Dependently typed rule dependencies and incremental replay can identify exactly what a metaphysical edit invalidates.
- **Real crack:** A live world with a dependency graph from laws to objects and history. After each edit, a machine recomputes affected regions, preserves unrelated facts, and produces replayable before/after evidence for every changed capability.
- **What opens:** Civilizational projects to change reality and a testbed for live semantic migration.

### 44. Intelligent artifacts and magical prostheses

Objects can be intelligent, semi-intelligent, divine, or ancient; automatons and prostheses share the artifact framework, so bodies, tools, and persons form a continuum.

- **Source:** [Bay 12 development page, updated 2025-12-18](https://www.bay12games.com/dwarves/dev.html). “Intelligent and semi-intelligent artifacts” and “Automatons and magical prostheses.”
- **Why then:** Item, body, and NPC systems normally have incompatible representations.
- **Why now:** A common actor/body model and provenance log let objects acquire memory, goals, and control rights without special-case code.
- **Real crack:** A sword that remembers battles, negotiates with its wielder, and can become a historical person; a prosthesis whose capabilities can be transferred or revoked. Tests cover ownership, consent, death, repair, and mind migration.
- **What opens:** Artificial persons embedded in material culture and games about responsibility for created minds.

### 45. Oral history as a multiplayer mechanic

A dragon slayer returns with the head, gathers a crowd, narrates the historical events in order, and listeners interrupt while world time continues and new participants join.

- **Source:** [Tarn Adams, Dwarf Fortress Talk #1, posted 2009-08-06](http://www.bay12games.com/media/b12_call_1_transcript.html). “You could tell the story of how you killed the dragon; you could drop historical events one at a time and select them and so on; people could make little interjections.”
- **Why then:** Dialogue was a canned topic system; connecting it to event history, audiences, tone, and passing time was “a lot of work.”
- **Why now:** Language models can render events while a formal knowledge base constrains what each speaker knows or fabricates.
- **Real crack:** An oral-history engine over witnessed events, hearsay, and physical evidence. Machines test audience learning, contradiction, rumour propagation, and deliberate fraud; generated prose must cite a speaker-accessible evidence chain.
- **What opens:** Reputation, historiography, mythmaking, and deception as actual social computation.

### 46. Overlapping loyalties generate politics

Guilds, religions, families, philosophies, and civilizations overlap within the same person; a miner loyal to both a guild and a mineral deity becomes a source of conflict or mediation.

- **Source:** [Tarn Adams, Dwarf Fortress Talk #1, 2009-08-06](http://www.bay12games.com/media/b12_call_1_transcript.html). “What happens if a guy belongs to both movements... you basically can just draw a bunch of Venn diagrams and see how kind of weird configurations can lead to things splitting apart and tensions...”
- **Why then:** Hard-coded factions could not express the combinatorial space of partial memberships and ethical conflicts.
- **Why now:** Relational world models plus agent negotiation can explore those configurations at scale.
- **Real crack:** A polity engine in which institutions emerge from ethics and social ties rather than fixed faction IDs. Simulations must discover schisms, coalition brokers, reforms, and civil wars from initial memberships, with all decisions traceable to actual relationships.
- **What opens:** Bottom-up political identity and narrative conflict that belongs to particular people.

### 47. Never fake the history

Tarn Adams rejected faked historical references because they would require generating referenced objects later, introduce inconsistencies, and lose efficient world-wide causal links.

- **Source:** [Tarn Adams, “Dwarf Fortress,” rec.games.roguelike.development, 2006-08-17](https://groups.google.com/g/rec.games.roguelike.development/c/-r-w41XinJ0/m/0Xm7orEHhs0J). “Faking the histories seems like a lot of work, since you'd have to then generate the objects to which they are referring as they arise... maybe leading to inconsistencies...”
- **Why then:** Real world history took enough compute and disk that pregenerated maps were offered as a workaround.
- **Why now:** GPU worldgen and content-addressed persistence can carry the same commitment much further, across centuries and multiple play modes.
- **Real crack:** A generated world with bidirectional referential integrity among every person, object, site, and event. An independent crawler proves every citation resolves and every surviving ruin is the consequence of a prior event.
- **What opens:** A reusable computational history substrate for archaeology, counterfactuals, and shared worlds.

### 48. Conspiracies that have to do the work

Villainy is a chain of actual recruitment, bribery, theft, assassination, interrogation, rumours, and investigations across sites—not a quest flag saying a villain exists.

- **Source:** [Bay 12 development page, updated 2025-12-18](https://www.bay12games.com/dwarves/dev.html), “Villainous plots.” “Work existing mechanics into conspiracy chains,” including sending investigators and highlighting known plot elements in rumours.
- **Why then:** It depended on broad social, military, legal, and off-site simulation that had accumulated as an enormous multi-release arc.
- **Why now:** Swarms can play both conspiracy and investigation while provenance tools prevent omniscient shortcuts.
- **Real crack:** A distributed conspiracy engine where agents have incomplete evidence and can defect or be discovered. A checker validates every successful coup against resources and communications; detective agents must reconstruct the plot from admissible clues.
- **What opens:** Procedural mysteries that remain solvable because the underlying crime actually happened.

### 49. One world, many lives and modes

Fortress, adventurer, army commander, deity, scholar, and site builder are different interfaces to the same persistent history rather than separate games sharing a theme.

- **Source:** [Bay 12 development page, updated 2025-12-18](https://www.bay12games.com/dwarves/dev.html). “The long-term goal is to create a fantasy world simulator in which it is possible to take part in a rich history, occupying a variety of roles through the course of several games.”
- **Why then:** Two decades of development still leave major cross-mode features queued behind other rewrites.
- **Why now:** Agent teams can build each interface against one authoritative event protocol rather than duplicating world rules.
- **Real crack:** A role-agnostic world server with capabilities for embodiment, command, research, and authorship. Cross-mode tests have a player found a site, later attack it as an outsider, then excavate it as an archaeologist, all in one continuous state.
- **What opens:** Games with genuine biographical and historical scope.

### 50. A true non-Euclidean world compiler

Instead of hand-linking rooms into an impossible map, define geometry and topology directly: additional directions, curved spaces, loops, portals, and non-orientable regions all follow one coherent model.

- **Source:** [“Them wacky non-Euclidean mud areas,” rec.games.mud.admin, 1994-11-12](https://groups.google.com/g/rec.games.mud.admin/c/0tnDN-KyhsA/m/4pvNFot8_esJ). “Perhaps i will someday get around to creating a more true replica without using any specific mudeditor, just emacs :)” The author says six directions forced compromises.
- **Why then:** The available editor exposed named room exits, not a geometry engine.
- **Why now:** GPU geometry, formal topology, and property-based navigation tests can replace hand-placed tricks.
- **Real crack:** A compiler from charts, transition maps, and local metrics into a shared navigable world. Agents test path independence, holonomy, visibility, and conservation across portals; renderers and text interfaces consume identical topology.
- **What opens:** Explorable alien mathematics and games where spatial reasoning must be relearned.

### 51. Infer ethics from behaviour, not a good/evil button

An ethical inference engine watches unrestricted action and learns multidimensional moral patterns; societies, religions, powers, and plots respond to the inferred pattern rather than a designer-selected alignment.

- **Source:** [Simon Richard Clarkstone, “Ethics inference,” rec.games.roguelike.development, 2005-06-11](https://groups.google.com/g/rec.games.roguelike.development/c/NpudNvEvMsE/m/2ogtEKlUtMQJ). “Inference is used in the technical sense of finding a general pattern from specific examples.” The player should be free to act and have the game infer good or evil.
- **Why then:** Inference, long-term monitoring, and culturally different judgements were beyond the conventional alignment table.
- **Why now:** Learned models can propose interpretations while a symbolic evidence trail prevents invisible arbitrary scoring.
- **Real crack:** Multiple cultures fit different moral theories to the same recorded behaviour and act on them. Tests include deception, rehabilitation, conflicting norms, and deliberate manipulation; every judgement exposes examples and counterexamples.
- **What opens:** Pluralistic social simulation and a rigorous game about moral classification itself.

### 52. The living, programmable room

A MOO room can be a person, a sheep can inherit a snowball’s throw verb, and ordinary users can create and reprogram persistent shared objects without a deployment cycle.

- **Source:** [yoz, HN item 37343562, 2023-08-31](https://news.ycombinator.com/item?id=37343562). “I’ll never forget Tabitha the Living Room, who reacted to things being said and done by the players sitting in her.”
- **Why then:** The early environment worked, but weak security, limited scale, and no modern testing or versioning kept the paradigm a niche.
- **Why now:** `svenvs`-style frozen checking, live persistent images, and capability security can revive it without recreating the fragility.
- **Real crack:** A collaborative world-image in which code, bodies, places, and history are persistent objects. Every live edit has a reversible transaction, authority proof, and generated behavioural tests; agents and humans share the same authoring interface.
- **What opens:** The alternate branch of computing where software is a inhabited, shared material.

### 53. A virtual light switch that controls matter

Modern MOO cores can issue HTTP requests, so a virtual house’s switch can control a real bedroom light; the ambitious version is a general, safe bridge between programmable fictional and physical spaces.

- **Source:** [miki123211, HN item 34852776, 2023-02-19](https://news.ycombinator.com/item?id=34852776). “You could even build a virtual house where the light switches control real smart lightbulps in your real bedroom.”
- **Why then:** This possibility appeared inside a system with no version control, difficult migration, and commands that could mutate anything.
- **Why now:** Capability tokens, verified drivers, and audit logs can make actuation a narrowly granted object rather than ambient network authority.
- **Real crack:** A world where physical devices are embodied as virtual objects with signed commands and sensed feedback. Fault injection proves a compromised room cannot exceed its device, rate, location, or time capabilities.
- **What opens:** Persistent mixed-reality places and safe user programming beyond the screen.

### 54. A walkable archive of dead worlds

Preserve virtual spaces as explorable, queryable worlds, potentially read-only, so a future visitor can enter them as someone today might power on an old Apple II.

- **Source:** [toothbrush, HN item 10084197, 2015-08-19](https://news.ycombinator.com/item?id=10084197). “It would be really cool if a generation from now people could poke around in these way dated spaces...”
- **Why then:** Preservation usually saved screenshots or web pages while the authoritative object database and server semantics disappeared.
- **Why now:** `fn`, deterministic replay, emulators, and reconstruction agents can preserve both state and the means of interaction.
- **Real crack:** A self-describing world capsule containing object history, executable server, clients, media, and proofs of replay. A future machine verifies the capsule, enters any recorded date, and distinguishes reconstructed content from witnessed content.
- **What opens:** Archaeology of social worlds and permanent custody of collective creations.

### 55. One life, permanently inherited world

A player gets exactly one life; death removes them forever while every contribution remains for others. The research version turns this from a marketing rule into a provable social protocol.

- **Source:** [spiralganglion, HN item 2779286, 2011-07-19](https://news.ycombinator.com/item?id=2779286). “You only live once, and when you die you leave the world forever, with all of your contributions to it remaining for others to build upon.”
- **Why then:** As HN commenters noted elsewhere in such discussions, client-side rules cannot enforce one human life or prevent replica identities.
- **Why now:** Threshold signatures, attested registries, and privacy-preserving uniqueness proofs offer concrete mechanisms to test rather than hand-waving.
- **Real crack:** A persistent world with cryptographic birth, inheritance, death, and posthumous works. Tests cover coercion, lost keys, identity sale, recovery, and governance exceptions; a public verifier checks that no dead identity acted again.
- **What opens:** New game economics of legacy, mortality, trusteeship, and intergenerational construction.

### 56. Avatars with measured human capabilities

An MMO where character skills and physical stats substantially derive from the player’s real, authenticated capabilities, making the avatar a noisy digital body rather than an arbitrary allocation.

- **Source:** [rdl, HN item 6861028, 2013-12-06](https://news.ycombinator.com/item?id=6861028). “Also would be fun to have a second life /mmo type game where characters had substantially the same stats and skills as the players.”
- **Why then:** The immediate blocker was provenance and trustworthy measurement, with intrusive screening as the suggested route.
- **Why now:** On-device sensing and learning can estimate some capabilities privately, while zero-knowledge attestations reveal only game-relevant bands.
- **Real crack:** A skill embodiment system using consented local assessments and revocable proofs. Machines test repeatability and adversarial spoofing, and every avatar action exposes which measured capability authorized it without publishing raw sensor data.
- **What opens:** New mixed physical/virtual sports and a serious exploration of identity and embodiment.

### 57. Two-way windows between public and virtual places

Coin-operated public windows let people in a nightclub and people inside Second Life see and interact with one another, with a camera facing outward as well as a display facing inward.

- **Source:** [KiwiNige, HN item 151357, 2008-03-31](https://news.ycombinator.com/item?id=151357). “A window to it in public places and night clubs... would have a camera so that the virtual people could see out also.”
- **Why then:** This was a side comment before cheap edge vision, spatial displays, and mature low-latency streaming.
- **Why now:** A persistent world can host bidirectional sensor and actuator portals with explicit privacy boundaries.
- **Real crack:** Many linked physical rooms and virtual sites, each with delayed recorded presence and embodied avatars. Tests verify synchronized gesture/audio events, access control, and what an observer can infer from either side.
- **What opens:** Public mixed-reality geography rather than isolated headsets.

### 58. A fully mutable voxel planet with planetary physics

The dream combines a one-server planet, tunnelling through its core, ocean and magma flow, structural collapse, atmosphere-spanning mountains, spaceflight, finite resources, evolution, and player government.

- **Source:** [peoplearejustpeople9, Reddit post 2e1xy5, 2014-08-20](http://www.reddit.com/r/videogameideas/comments/2e1xy5/a_voxel_planet_with_every_player_on_one_server/). “Dig a hole THROUGH THE PLANET and jump down into it and come out the other side with the amazing gravity engine that takes into account EVERY piece of matter on the planet.”
- **Why then:** This explicitly combined Outerra, Kerbal, Planet Explorers, EVE, Spore, and Ultima Online before any common engine could carry their commitments.
- **Why now:** Multiscale GPU simulation and certified approximations make the composite worth attacking as one system rather than dismissing its scope.
- **Real crack:** A spherical, deformable world with material, atmosphere, fluid, ecology, and orbital layers. Machine tests include core tunnels, sea breaches, city undermining, atmospheric loss, and launching mined material into orbit without teleporting mass.
- **What opens:** A complete technological civilization from geology to space, with planetary consequences.

### 59. Medicine without a skill tree

Characters can practise medicine because the player has learned real in-world recipes and evidence; regional species have discoverable properties, including poisons learned by dangerous experiment.

- **Source:** [peoplearejustpeople9, Reddit post 2e1xy5, 2014-08-20](http://www.reddit.com/r/videogameideas/comments/2e1xy5/a_voxel_planet_with_every_player_on_one_server/). “NO SKILL TREES, your character's skills stems from the player's skill. So as long as you have the right ingredients and know what recipe cures a cold you can be a medic.”
- **Why then:** Crafting normally exposed recipes and success probabilities; a world of discoverable biology would require deep generated content and experimentation.
- **Why now:** Artificial chemistry plus agent researchers can generate organisms, assays, dosages, and toxicology as a coherent system.
- **Real crack:** A generated pharmacopoeia tied to species chemistry and physiology. Players build microscopes and trials; machine evaluation reproduces effects from underlying mechanisms and supports toxicity, resistance, misidentification, and folk theories.
- **What opens:** Player-written encyclopedias with real predictive content and transferable experimental skill.

### 60. Offline does not mean nonexistent

Logged-out bodies remain present and vulnerable; players can assign long journeys or construction tasks, coordinate with others, and build safe inns and institutions around the resulting risk.

- **Source:** [peoplearejustpeople9, Reddit post 2e1xy5, 2014-08-20](http://www.reddit.com/r/videogameideas/comments/2e1xy5/a_voxel_planet_with_every_player_on_one_server/). “But when you're logged out your character doesn't vanish; they stay in the game world and are vulnerable to other players and the environment and animals.”
- **Why then:** Removing offline players was a convenient way to avoid persistence, unattended behaviour, and security problems.
- **Why now:** The BYOI agent layer and deterministic world log can support constrained offline intentions and auditable harm.
- **Real crack:** Players delegate bounded plans rather than invulnerable logout. Agents execute only within sensory and capability limits; replay proves what an unattended body perceived and why it acted, and economic simulations test whether protection institutions emerge.
- **What opens:** Continuous societies, guard labour, insurance, roads, and genuine vulnerability across time.

### 61. Demoscene artists design the GPU too

Give demo artists a programmable graphics architecture rather than a fixed API: every production can invent the hardware best suited to its own visual mathematics.

- **Source:** [fpgaminer, HN item 13057698, 2016-11-28](https://news.ycombinator.com/item?id=13057698). “I can only imagine what demoscene artists would be able to accomplish if they could design their own GPUs on an FPGA!”
- **Why then:** Hand-building a working FPGA GPU and its MCU toolchain was already an exceptional engineering effort before artistic exploration began.
- **Why now:** `obend` already targets RTL and bitstreams; agents can generate shader/hardware pairs and formally verify timing and raster semantics.
- **Real crack:** A demo-to-silicon pipeline in which visuals, ISA, pipeline, memory, and output timing are co-designed. Each work ships a simulator, FPGA bitstream, timing proof, and pixel-exact comparison against its mathematical specification.
- **What opens:** A new demoscene category whose artefact is an entire computational universe, and immediate feedback for novel accelerators.

### 62. Law is executable, local, and player-run

Threshold proposed judges, attorneys, police, religions, businesses, nobility, and player government as real roles, while other MUD designs placed local law in coded objects rather than global alignment penalties.

- **Source:** [Threshold announcement, rec.games.mud.admin, 1998-01-13](https://groups.google.com/g/rec.games.mud.admin/c/21EfiblveGA/m/MhmQ9BQTJ0MJ). “LEGAL/JUSTICE system - Completely player run. Players serve in all the various roles including judge, ‘attorneys’, police, etc. No automatic NPC justice!”
- **Why then:** These systems depended on scarce trusted humans, inconsistent administration, and codebases that could not represent rich institutions.
- **Why now:** Agents can occupy missing roles, while capability-scoped legal code and evidence logs constrain them; humans can override only through declared procedures.
- **Real crack:** A federation of jurisdictions with executable statutes, player courts, warrants, evidence chains, and appeals. Agents attack loopholes and conflicts of interest; a machine checks each coercive act against jurisdiction, authority, and admissible evidence.
- **What opens:** A practical laboratory for law, governance, institutional corruption, and constitutional evolution.

## The ten I most want attempted

These are selected for depth and blast radius, not ease.

1. **PhysMUD: replace the laws of the universe (5), fused with permanent metaphysical edits (43).** This is the strongest direct fit: a law compiler producing identical GPU, CPU, RTL, and FPGA realities is a new computational object. Once laws can change mid-history, it becomes a research platform for alternative physics, semantic migration, and civilizations that intentionally alter their own universe.

2. **Observation collapses coarse history (6).** This attacks the central scale problem of virtual worlds without making distant events fake. The combination of coarse simulation, exact observation, deterministic reconstruction, and succinct proofs could support worlds orders of magnitude larger than naive engines while retaining a real past.

3. **Bring Your Own Intelligence (7), fused with identical human/NPC bodies (8).** This makes agency itself programmable and transferable. A safe world VM with metered capabilities and replayable drivers would join game AI, artificial life, personal automation, and digital citizenship in one system.

4. **A MUD that writes plots from the players’ pasts (10), tested by the multiplayer story test (12).** This is the route beyond both dialogue trees and interchangeable generated quests. The important object is not generated prose; it is a causal plot engine that reuses actual relationships and survives blind comparison with human-led campaigns.

5. **Hide every number and let players invent science (13), with discoverable medicine (59).** This turns science from a technology-tree animation into the main activity. A generated world with latent laws, noisy instruments, replicable experiments, public theories, and genuine anomalies would be endlessly productive and uniquely suited to agent swarms.

6. **One war, many ontologies (17), generalized to one world and many roles (49).** Certified state exchange among strategic, tactical, physical, social, and historical engines would let independently built games become places in the same universe. That is a much larger idea than a universal engine.

7. **Edit the past, recompute civilization (18), fused with multiplayer genealogy (19).** `resequence-rs` should grow into a full counterfactual-history machine. The goal is a shared world where ancestry, objects, languages, cities, and species change because an edit actually propagated through history, including conflicts between players in different eras.

8. **The particle-only game engine (21), with the voxel planet (58) as its most demanding inhabitant.** Build one multiscale substance model that can represent medicine, structural failure, fire, oceans, evolution, and spaceflight. Fine-grained reality appears where observations or interactions demand it; equivalence evidence ties it to the coarse world.

9. **Program-slice old games into composable engines (40), powered by replay-equivalent reconstruction (32).** This is a hundred-reverse-engineers problem now available to a swarm. Success yields a library of verified mechanics and subworlds that can be studied, searched, remixed, and preserved without pretending an MP4 is preservation.

10. **Generate the cosmology before the map (41), then put its gods and institutions into play (42, 46, 62).** This is the most artistically ambitious find. A generated myth should constrain geography, species, divine capabilities, ethics, law, and history; players should be able to expose contradictions, found heresies, and eventually change the mythic order.

## Threads and corners left for the next hunter

These are pointers to material I touched but did not exhaust, plus relevant corners whose coverage I established but did not mine deeply.

- **The whole MUD-Dev archive:** `https://mail.dworkin.nl/pipermail/mud-dev-archive/`. The 2000 FAQ at `https://mail.dworkin.nl/pipermail/mud-dev-archive/2000-July/014425.html` is a topic index: AI life/ecologies, virtual chemistry/alchemy, disease, hard science fiction, physics, and simulation. Follow each topic across months; the important design is often several replies past the page Kagi surfaces.
- **The Virtual Ecology:** begin at the cited 1999 thread and follow previous/next links beyond Damion Schubert’s response. There are more implementation lessons around Ultima Online, predator pressure, artificial restocking, and player control.
- **PhysMUD++:** mine all Nathan Yospe posts around 1997–1998, especially “Resets and repops,” “Unique items,” limb/component bodies, alternative laws, builder incentives, and user AI. I only extracted a fraction of the programme.
- **Heuristic MUDs:** `rec.games.mud.admin`, root thread “Idea of Heuristic MUDS Hmmmmm..” around 1992-06/07. The genetic-attribute and ecology replies deserve a complete read. Archive query: `list_key='rec.games.mud.admin' AND scry_lex('heuristic')`.
- **Mua’kaar / Wizardhood on LPMuds:** `rec.games.mud.admin`, 1992-11. Read the entire ecology/no-reset exchange; later replies discuss dynamic spaces, extinction, reproduction, and server slowdown.
- **Organelle:** search Usenet for `Organelle`, `Hrielith`, `Velphane`, and `MUFRP`. Its group dreaming, creature conversation, symbiotic ecosystem, weather, and room-position systems appear across recruiting posts from 1999–2001. Whether source or design documents survive is unresolved.
- **Roguelike time travel:** `rec.games.roguelike.development`, “Time travel/parallel worlds in roguelikes?” (thread `/c/n6EUP1L9XbA`) and “Need help with roguelike” (`/c/g7cVWHZC_SI`). Mine replies for paradox policies, time police, world branching, and long-term procedural consequences. T-Engine4’s Temporal Warden announcements are an implementation trail.
- **Ethics inference:** full thread at `rec.games.roguelike.development/c/NpudNvEvMsE`. The root contains many more moral axes and the parallel-universe dragon scenario; replies likely expose failure modes worth turning into tests.
- **Bay 12 Future of the Fortress:** `http://www.bay12forums.com/smf/index.php?topic=169696`. The crawl shows 414 pages and over three million reads. I sampled only a handful. Particularly promising: map rewrites, alternate planes, evolution, deity mode, procedural magic, mods, deterministic random functions, and cross-mode play.
- **The rest of the Dwarf Fortress development graph:** `https://www.bay12games.com/dwarves/dev.html` continues well past the quoted sections into research, sites, laws, maps, combat, boats, and moving equipment. The yearly logs under `dev_YYYY.html` contain the design’s actual compromises.
- **All Dwarf Fortress Talk transcripts:** `https://www.bay12games.com/dwarves/df_talk.html`. The first transcript alone yielded oral history, multi-party dialogue, overlapping affiliations, emergent guilds, and ethics-driven civilization structure. Twenty-seven more episodes remain.
- **TASVideos tool-assisted laboratory:** `https://tasvideos.org/Forum/Subforum/25`, plus `https://tasvideos.org/ListOfIdeas`. Search for automation, brute force, desync, ACE, symbolic execution, hardware replay, and new platforms. The submission comments are often better technical sources than the forum titles.
- **Per-game TAS tools:** `https://tasvideos.org/Forum/Topics/22894` has 48 posts; I read the opening and first replies only. Continue into determinism, encoding, custom movie formats, and the 2026 replacement proposal at `/Forum/Posts/542535`.
- **TASVideos console-verification hardware:** `https://tasvideos.org/ConsoleVerification/HardwareDesign`, `/Guide`, and the associated forum subforum 73. This is the natural empirical endpoint for solver-produced inputs.
- **Arkanoid’s full technical write-up:** `https://tasvideos.org/6347S`. Beyond the quoted lifting strategy are decision-point definitions, pruning, RNG, and search details. Treat it as a design document for a generic game-to-surrogate pipeline.
- **ROM slicing and engine composition:** HN item 38194424 is a long, unusually concrete architecture. Mine its parent story and sibling comments, then search for prior work on program slicing by input movies, memory-watch boundaries, and asset-free recompilation.
- **The Ideal MMORPG / emergent social gaming:** Usenet thread `comp.games.development.design/c/Z1nv_UfSc4E`. The cited reply contains NPC memory and language objections; earlier messages likely contain the full ideal-world design.
- **Another Online RPG concept:** `comp.games.development.design`, thread around `c/.../m/7v83l5...` and `/m/7v84nt...`; search the group for the title rather than relying on the message-local archive IDs. It covers shared quests, resets, parallel universes, learned conversational keywords, and GM workload.
- **Player kingdoms and justice:** Usenet `alt.mud.programming`, Crossfire post 2000-01-28; `rec.games.mud.admin`, Threshold announcements and “MISC: Admins putting themselves in their muds.” Mine for taxation, rebellion, local law, role coverage, and automatic versus human justice.
- **Gamasutra’s captured corpus:** Scry has 1,142 pages at `www.gamasutra.com`. My tightly conjoined probes for UO, EVE, and interactive-story titles returned zero and were not evidence of absence. Start with host plus one distinctive term, then follow URLs and older aliases. Postmortems for MMOs, Facade, Prom Week, Storybricks, Spore, and simulated worlds remain unmined.
- **GameDev.net’s immersive-world critique:** Kagi found `https://gamedev.net/forums/topic/718742-critique-of-muds-rpgs-dnd-mmorpgs-and-immersive-interactive-adventures/`, including page 5. It explicitly debates unlimited freedom, intelligent NPCs, and emergent interdependent systems. Read the whole multi-page thread.
- **Pouet and Nesdev:** Scry contains 15,889 `www.pouet.net` pages and 524 `www.nesdev.org` pages. I did not have time to mine custom hardware, size-constrained procedural worlds, weird video modes, emulator test ROMs, or impossible-effects discussions.
- **Reddit’s detailed dream-world posts:** query `reddit.posts` with a distinctive mechanism, not only “dream game.” The 2014 voxel-planet post is a rich composite; its comments and related posts may contain implementation proposals. Other useful subreddits are `gameideas`, `truegaming`, `gamedev`, `roguelikedev`, `dwarffortress`, `MUD`, `emulation`, and `speedrun`.
- **MUD preservation:** the 2005 MUDFARM plea appears at `rec.games.mud.admin/c/0ybFZH5mIyk/m/t9bVkfb_FZIJ`. It asks for WinMOO/Lambda sources, databases, and cores. Trace what was actually saved; those databases may be the missing substrate for walkable historical worlds.

### Query notes for continuation

The useful Scry pattern for Usenet was a narrow `list_key`, a bounded `word_count`, a date ceiling, and one or two distinctive `scry_lex` tokens. Sorting by descending `word_count` is counterproductive: giant crossposted lists and spam dominate. For long crawled threads, use `substring(text, greatest(1, positionCaseInsensitive(text, 'needle')-200), 5000)` to read around the relevant reply rather than hydrating the entire page.

The main relations used were `mailing_lists.messages`, `hackernews.items`, `reddit.posts`, and `crawl.pages`. Semantic embedding lookup was unavailable because this Scry key lacks the `embed` scope; that leaves a large semantic-search lane unexplored. All conclusions above are anchored to specific rows or fetched pages, not to claims that the searched archives are complete.
