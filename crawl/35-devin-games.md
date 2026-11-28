# Games whose worlds are not finished when their authors stop typing

Devin's independent games/worlds crawl · 2026-11-27 · 60 finds.

## Reading key and evidential limits

The target is not a better production engine. It is a different kind of playable reality: worlds whose inhabitants can discover laws, invent institutions, change their own substrates, and leave consequences that are neither a quest flag nor a reset timer.

**Source** gives actual retrieved discussion text; **Then** is my diagnosis unless explicitly attributed; **Now / Crack / Opens** are proposals, not claims that the original author requested this exact implementation. A machine gate checks a stated property, not whether a game is fun, whether a simulated society is human, or whether artificial life is conscious. Those require additional evidence. “Did not happen” means the expansive programme remained unresolved in the cited discussion—not that nobody subsequently built any related game. Existing partial realizations are not disqualifications.

Research uses `/Users/ember/swarm/research.py`: Scry schema/guide, bounded SQL over crawl, HN and Usenet, followed by primary-page retrieval and Kagi when an archive probe fails. The MUD-Dev mirror returned no rows in an initial host-scoped Scry probe; its web archive is directly readable. Archive URLs identify individual messages even though the page surrounds them with a whole month's thread tree. Dates for those messages are given at **archive-month precision** unless a body gives a more precise date. Quotations normalize HTML entities and line wrapping only. Public Usenet Message-IDs below are source identifiers, not accounts to contact.

A useful correction before the catalogue: the familiar “players killed all UO's animals, therefore ecology is impossible” story is not an adequate primary-source account. In HN item **18749793**, **2018-12-24**, original lead designer Raph Koster distinguishes AI runtime costs from closed-resource hoarding: “The AI was disabled because of the cost of doing radial searches followed by pathfinding.” Separately: “The result was the central bank ran out of wool, and then couldn't spawn more sheep.” These are different failures and lead to different experiments.

## I. The player is not the only species of intelligence

### 01. A civilization whose prejudice has an actual transmission history

NPC cultures acquire beliefs through witnessed events, mistaken identity, and reports—not a global reputation score. A disguise can work locally while an old accusation travels elsewhere.

**Source:** James Wilson, “npc memory and reactions,” **1998-09**, https://mud-dev.zer7.com/1998/9/7645/ : “If there is also a mechanism for transmitting memories from NPC to NPC (possibly distorting them along the way) this could be quite a nice system.”

**Then:** The post exposes the unresolved representation choice: perfect cookies attached to a person versus fallible records in observers; perception and memory costs grow together.

**Now / crack:** Build an inhabited epistemic world on `fn`'s event history, with capability-restricted perception, explicit belief provenance, and learned compression. The gate is an intervention suite: remove the sole witness or cut a communication route; downstream knowledge must change, and no NPC may cite an unobserved event without a traceable report chain. Model-check small populations against an epistemic reference semantics.

**Opens:** Espionage, historical revision, reconciliation, oral traditions, and evidence-based trials that actually depend on who knows what.

### 02. Identity is an inference, not an object pointer

Give inhabitants recognizers with false matches, forgetting, and competing hypotheses. Identity itself becomes a playable scientific and social problem.

**Source:** Wilson, same thread, **1998-09**, https://mud-dev.zer7.com/1998/9/7645/ : “‘Zeke saves’ has the advantage that the information Zeke retains might be imperfect; that is, he might mistake someone else for Tom later”.

**Then:** The easy implementation leaks perfect engine identity into cognition. Avoiding that requires separating simulation truth from every observer's accessible representation.

**Now / crack:** Construct a society of embodied recognizers that never receive entity IDs. Lean specifies the observation boundary; GPU agents learn recognition and carry uncertainty through dialogue and action. Gates include indistinguishable-observation tests, calibrated identification error, and counterfactual replay where swapping hidden IDs alone cannot change behavior.

**Opens:** Nontrivial detective games, impersonation, witnesses who can be wrong without arbitrary scripting, and an experimental platform for the origins of social categories.

### 03. Rear a culture instead of assigning an alignment

NPC generations learn behavioral dispositions from the environment and from one another. A player society's treatment of newcomers changes the next generation's culture.

**Source:** “NPCS,” **2001-11**, https://mud-dev.zer7.com/2001/11/21257/ : “A NPC is the target of aggressive players will become aggressive itself.” Later: “As I said its probably not possible in present day computational environment. Anyone want to comment?”

**Then:** The author explicitly names computation as the obstacle; the proposed neurobiology also mixes learning and selection and should not be accepted as established science.

**Now / crack:** Use `chreatures`-style embodied loops, but distinguish inheritance, individual adaptation, and cultural copying experimentally. Build many villages with controlled histories and common genomes. Gates are cross-fostering and ablation experiments separating these causal channels, plus audit traces proving that treatment never writes an “aggression” label directly.

**Opens:** Playable anthropology and societies whose hostility is a history the player can alter, rather than a species stereotype.

### 04. The dungeon evolves a response to its invaders

Not level scaling: a changing ecology develops counters because the player's interventions alter selection pressures and ecological niches.

**Source:** Howard, “Re: Preliminary Idea of Monster Generation,” **1999-11-21**, Usenet/Scry `mailing_lists.messages` key `rec.games.roguelike.development::APM3OFMKaT7Q7pXtzGCecHVrfQ96@4ax.com`: “Or conversely, by devastating worm mass populations, the player has opened up the ecological niche and allowed giant lice to flourish and produce more dangerous offshoots.”

**Then:** Persistent populations, heritable variation, and ecological coupling are much more work than respawn tables. Naive adaptation simply punishes whatever the player does.

**Now / crack:** Build a persistent subterranean biosphere in which monsters reproduce, migrate, engineer niches, and inherit executable traits. Compare player interventions against paired worlds sharing seeds. Gates require measured niche replacement and lineage-level adaptation absent from controls; forbid a player-level input to creature generation.

**Opens:** Arms races, conservation as strategy, domestication, biological diplomacy, and games whose endgame is a new ecosystem rather than a bigger boss.

### 05. A player species with no pre-priced stat budget

Let players specify organisms and discover viable niches. A creature's power is relational, not the sum of points spent in a character builder.

**Source:** “Re: Skill and stat systems - too similar?”, **2002-01-31**, Usenet key `rec.games.roguelike.development::1012484035.183806@warpfactor.dyndns.org`: “In this game, attributes are free. You can set them to any value you like. However, doing well in the game isn't a matter of having the biggest/smallest attributes, it's a matter of finding a niche for your creature in the food chain.” The author describes the existing play-by-mail *Food Chain*, then asks about adapting it to a roguelike.

**Then:** That abstraction existed; what remained open was an embodied world with the same nontrivial tradeoffs instead of a carefully balanced menu.

**Now / crack:** Compile player morphologies into locomotion, metabolism, sensing, and reproduction. Search adversarially for universal dominant designs; test invasion fitness across diverse ecologies and resource regimes. Conservation and geometry—not arbitrary purchase prices—must impose costs.

**Opens:** A multiplayer ecology in which speciation, symbiosis, and ecosystem engineering are the principal moves.

### 06. Open-ended life that can invent a new kind of gene

The prize is not breeding parameters in a fixed creature schema. It is descendants discovering heritable mechanisms their host language did not enumerate as traits.

**Source:** J. C. Lawrence, “MURKLE: Wot it is,” **1998-05**, https://mud-dev.zer7.com/1998/5/6173/ , quoting a report on David Jefferson's RAM: “Hence the system is incapable of evolving any previously unspecified behaviors, much less unspecified organisms.” The quoted report says no attendee could suggest a truly open-ended approach.

**Then:** The genotype–phenotype map predeclared the space of novelty. Faster evaluation alone does not remove that closure.

**Now / crack:** Build a resource-bounded artificial chemistry with self-constructing interpreters and hereditary programs, not named body-part alleles. GPU evolution, proof-checked resource accounting, and lineage replay make large searches inspectable. Gates demand new compositional mechanisms and sustained adaptive novelty against held-out environments; explicitly separate “new bit string” from “new function.”

**Opens:** A world where biology is a discoverable technology, and a serious experimental attack on open-ended evolution rather than a claim to have solved it.

### 07. The laws are alien; the consequences are not arbitrary

Construct a universe from local interactions that produces unfamiliar macroscopic regularities. Players become its experimental physicists rather than tourists in a reskinned Earth.

**Source:** Ola Fosheim Grøstad, “Simulation (Was Room descriptions),” **1998-09**, https://mud-dev.zer7.com/1998/9/8143/ : “In fact, I would say that this is the great potential of simulation, to actually generate something new, not to simply mimic the physical world by a statistical distribution model or whatever.”

**Then:** The thread could not even agree whether simulation meant reproducing reality or constructing coherent alternatives. Interesting stable laws are a search problem, not a graphics feature.

**Now / crack:** Evolve families of local rewriting laws with conserved quantities and discoverable instruments. Use `obend` to execute the same rules on GPU and in a small reference interpreter. Gates combine cross-backend equivalence with blind agent experiments recovering predictive macroscopic laws and exploiting them in previously unseen situations.

**Opens:** Experimental science as the core game, alien engineering, and worlds whose magic is somebody else's physics.

### 08. Dream worlds that other people can enter

An inhabitant's private generated space can become a shared place, with explicit rules for what survives waking and how incompatible dream logics meet.

**Source:** Velphane, “Inventive MU-FRP staff sought - coders/builders,” **2001-04-09**, Usenet key `rec.games.roguelike.development::090420011258181940%y@y.com`: “Players can dream, and summon others to dreams.” The post clarifies: “(dreams are realms outside the normal playspace and theme)”.

**Then:** Organelle was already testing parts of this vision; the recruitment post is not evidence it never shipped. The expansive unanswered version is dreams with causal and semantic connections to a persistent common world.

**Now / crack:** Make dreams executable world modules with local laws, memory imports, capability-scoped effects, and checked translations back to waking reality. Gates exercise nested dreams, independent participants, interruption, and attempts to smuggle permanent authority through a temporary realm.

**Opens:** Shared imagination as a programmable substrate, negotiated realities, and games where composing a world is an action inside another world.

### 09. Cities whose inhabitants inherit offices, grudges, and tools

Keep a civilization alive through individual deaths without replacing every person by an interchangeable spawn. Succession must carry specific obligations and discontinuities.

**Source:** Raph Koster, “Why don't our NPCs…,” **2006-06-09**, https://www.raphkoster.com/2006/06/09/why-dont-our-npcs/ : “Instead, you saw Sarah, who introduced herself as his niece and informed you that Bob was in fact killed by MasTaKillA, an actual other player.” Koster adds that he recalls a crude implementation but not whether it deployed.

**Then:** A useful shop terminal is operationally simpler than mortal people with family, memory, and replacement procedures.

**Now / crack:** Build a world with succession over property, skills, debts, offices, and relationships, implemented as separate transfer laws. Check conservation and authority transfer; run assassinations, disasters, and migration through centuries of accelerated history, verifying that institutions continue only where a lawful successor exists.

**Opens:** Dynastic stories without authored branches, intergenerational promises, and the possibility of destroying or founding a genuinely persistent institution.

### 10. NPCs with initiatives that are not fake quest hooks

A request for help should arise from another actor's ongoing plan, with consequences if the player ignores it. The object handed to the player has to be part of that plan.

**Source:** Koster, same post, **2006-06-09**, https://www.raphkoster.com/2006/06/09/why-dont-our-npcs/ : “Alas, the data disk did nothing, It was a tease.” On SWG's dynamic points of interest: “Eventually this, along with all the other ‘dynamic points of interest,’ were removed because of technical difficulties with spawning, primarily.”

**Then:** Distributed spawning, ownership, and incomplete chains broke the illusion at the exact moment it promised agency.

**Now / crack:** Build an executable plot ecology: planning agents create transferable evidence, pursue goals, and repair plans after interruptions. A checked causal ledger requires every hook to resolve to existing state and live agents. Gates systematically interrupt each step and verify continuation, failure, or abandonment with a causal explanation—never a silently inert quest object.

**Opens:** Adventures that are encounters with somebody else's life, not content dispensers waiting for a protagonist.

## II. Magic is a civilization's programming language

### 11. A magical research civilization with no spell catalogue

Players discover composable effects, publish named spells, teach apprentices, and inherit rival schools. The accumulated magical technology is authored in play, not unlocked from a designer's tree.

**Source:** Travis Casey quoting Vladimir Prelovac in “spell design systems,” **1998-09**, https://mud-dev.zer7.com/1998/9/7799/ : “ALL the other spells shall become to existance by the spellcasting players themselves”. The quoted proposal continues: “That way the new spell, carrying the name he gave it, would be tought in the lands for generations after.”

**Then:** General composition immediately raises cost, balance, persistence, and exploit questions. A list of preapproved combinations quietly retreats to the original catalogue.

**Now / crack:** An `obend` effect calculus whose programs consume real world resources and act through capabilities; player libraries compile to the same world transition semantics as ordinary actions. Gates include cost soundness, non-amplification of authority, interaction fuzzing, and autonomous discovery of useful spells absent from the starting library.

**Opens:** Magical industrial revolutions, proprietary traditions, lost techniques, research espionage, and education as an actual means of power.

### 12. The world as a vast field of dormant spells

All magic is contingent: covenants, traps, rituals, and defenses wait on future events. Cities become interlocking reactive programs written across centuries.

**Source:** Jon Leonard's “Request for ideas” reply, **archive 2001-09; body replies to 2001-10-01**, https://mud-dev.zer7.com/2001/9/20844/ , quoting his earlier proposal: “A game with a contingency-based spell system, where all magical effects are latent, and only happen in the future when some other event triggers them.”

**Then:** Event cycles, forgotten triggers, costly global matching, and causation attribution make an entire reactive world harder than a trap subsystem.

**Now / crack:** Build an incremental temporal-logic runtime with local subscriptions and mechanically bounded work per activation. Gates check trigger completeness against a slow interpreter, detect zero-cost cycles, and reconstruct the full causal chain when a centuries-old ward destroys a new bridge. Test negotiated disarmament between independently authored defenses.

**Opens:** Magical diplomacy, archaeology of executable intentions, cursed infrastructure, and wars fought by changing what future events mean.

### 13. Competing magical traditions compile to one metaphysics

Ritualists, elementalists, musicians, and geometers manipulate the same underlying world through radically different interfaces. Translation between traditions becomes a discovery rather than a lore assertion.

**Source:** Leonard, same reply, **2001-09 archive / October body**, https://mud-dev.zer7.com/2001/9/20844/ : “if you have an underlying [meta]physics, there's nothing to keep you from having different kinds of spell systems on top of it.”

**Then:** Most systems give different classes unrelated special cases. Shared semantics must account for every resource, timing, and side effect or the promised equivalence is false.

**Now / crack:** Implement several genuinely different calculi—spatial diagrams, temporal rituals, a linear spell language—lowering into one small world machine. Lean checks translations and explicitly records partial equivalences. Blind agents must infer cross-tradition substitutions and find circumstances where superficially similar spells differ.

**Opens:** Cross-cultural science, magical standards wars, recovered ancient interfaces, and a game where metaphysical unification is something players accomplish.

### 14. Alchemy that discovers substances instead of consulting recipes

Give matter a compositional reaction semantics with catalysts, stability, transport, and energy. Potions are manufactured processes, not a dictionary keyed by two inventory items.

**Source:** Bryan Helmkamp, “DGN: Chemistry based magic systems,” **2001-12**, https://mud-dev.zer7.com/2001/12/21504/ : “One idea that came to mind (I am not sure if this has ever been considered or implemented before) was a magic system based on the laws of chemistry.”

**Then:** The proposed charge arithmetic is an analogy, not accurate chemistry, and by itself cannot derive rich effects. The hard part is a generative material theory.

**Now / crack:** Create an explicitly fictional reaction network with thermodynamics-like constraints and spatial transport. Search for rich regimes on GPU, then embed that chemistry in production, bodies, and warfare. Gates check mass/energy accounting under chosen laws, reproduce discoveries from independent seeds, and require newly found catalysts or cycles to work in held-out apparatus.

**Opens:** Alchemical science, industrial ecology, contamination histories, and a material basis for completely new fantasy technologies.

### 15. Spells whose surroundings are part of their meaning

Fire underwater, in a grain store, or inside a living tree should be different because of shared material laws. Large-scale tactics become environmental engineering.

**Source:** Vadim Tkachenko, “let's call it a spellcraft,” **1998-09**, https://mud-dev.zer7.com/1998/9/7797/ : “Every component can influence the course of action, too - what happens if you cast a fireball underwater? Or in a presence of explosive gases?”

**Then:** Pairwise special cases explode combinatorially; separate combat, weather, material, and building systems fail at their boundaries.

**Now / crack:** Build a coupled field/structure/organism world in which spell effects inject into ordinary physical channels. Use GPU solvers with certified coarse bounds and a reference discrete model; gates compare predicted interaction envelopes and conservation through fire–water–gas–structure chains. The objective is a coherent destructive/constructive medium, not realistic weapons design.

**Opens:** Magical civil engineering, weather manipulation, siege ecology, and disasters with causes deeper than a damage radius.

### 16. Enchantments with understandable failure and counterspell semantics

A spell is an inspectable process with dependencies, interrupts, timing, and resource flows. Countering it means understanding its construction, not selecting a resistance percentage.

**Source:** Tkachenko, same thread, **1998-09**, https://mud-dev.zer7.com/1998/9/7797/ : “How about creating a complex spell by sequencing some simpler spells and setting a proper timing for them”.

**Then:** Temporal composition and cancellation need operational semantics; stat modifiers obscure why an effect survives or disappears.

**Now / crack:** Make magic a concurrent process calculus whose actions are visible through in-world instruments. Gates model-check representative duels for deadlocks, cancellation leaks, and illicit resource duplication; player and agent counterspells must exploit actual causal dependencies, including new programs not in the test set.

**Opens:** Reverse-engineering a rival's magic, surgical dispelling, programmable artifacts with repairable faults, and an arms race in understanding rather than bigger numbers.

### 17. Magical artifacts as opaque but accountable services

Players trade working enchantments without automatically revealing their implementation. Trust can be earned by proved behavioral contracts, while reverse engineering remains a separate in-world activity.

**Source:** Leonard, “Request for ideas,” **2001-09 archive / October body**, https://mud-dev.zer7.com/2001/9/20844/ : “Whether you allow players to disassemble the spells they trade each other is an separate design decision.”

**Then:** Hiding code generally means trusting the server or hiding a script inside an otherwise fully inspectable client. Guarantees about unknown effects are weak.

**Now / crack:** A capability VM runs artifacts against declared interfaces; succinct proofs certify selected properties without disclosing implementation. Prove bounded resource draw and forbidden-effect exclusion, not “this spell is harmless” in unrestricted contexts. Gates include malicious artifacts, composed contracts, and leakage measurements.

**Opens:** A technical culture of magical black boxes, certification guilds, repair markets, and meaningful choices between openness and secrecy inside the game.

### 18. A manufacturing civilization where the recipe graph itself evolves

Players invent new production pathways, making other professions newly useful or obsolete. The industrial graph is not frozen when the game ships.

**Source:** Leonard, same reply, **2001-09 archive / October body**, https://mud-dev.zer7.com/2001/9/20844/ : “You could also add addition resource->product paths over time, though that could have unpleasant game balance consequences.”

**Then:** New recipes can create perpetual-profit loops or invalidate entire roles. Fixed crafting trees avoid the research problem by forbidding industrial invention.

**Now / crack:** Represent processes as resource-transforming programs with provenance, capacities, and spatial requirements. Allow compositional invention and automated factories while proving accounting laws. The gate searches for free-energy/resource cycles and uses paired economy runs to measure whether an innovation changes logistics and labor rather than merely adding a new item tier.

**Opens:** Endogenous technological revolutions, industrial archaeology, supply-chain politics, and trade secrets whose practical value can be tested.

### 19. Synthetic biology that players must learn to raise

An organism's genome, brain, internal chemistry, and upbringing all matter. The player learns husbandry, medicine, and communication through experiments rather than by raising a “bond” meter.

**Source:** PinkMilkshake in “A Software Engineer's Guide to Cybernetics,” **2020-09-14**, https://news.ycombinator.com/item?id=24465170 : “As a result, each Norn (the name of the fictional species the game is about) has a genome, a neural network brain, a fairly complex biochemistry, sensors and actuators.” This is a discussion of Steve Grand's already-built *Creatures*, not evidence that embodied artificial life never existed.

**Then:** The partial realization is the starting point; scaling a living, learnable biosphere and keeping its mechanisms intelligible are still difficult.

**Now / crack:** Couple executable developmental genomes, body construction, metabolism, and embodied learning, borrowing `chreatures`' closed-loop discipline. Gates include lesion/intervention predictions, cross-fostering, inherited phenotype tests, and survival/generalization in novel habitats. No real-organism engineering is required.

**Opens:** Domestication of genuinely unfamiliar virtual species and an experimental ecology of minds with bodies.

### 20. The continuous path from body plan to civilization

Remove the phase reset between organism, society, industry, and spacefaring life. A morphology's sensing and manipulation constraints should shape architecture, tools, institutions, and later technology.

**Source:** setr, *Spore Prototypes* discussion, **2020-02-17**, HN item **22346365**: “Each minigame was supposed to impact the way your creature developed -- the constraints of your environment, your skill, your choices, etc, were supposed to guide your creature down a path such that your choices from minigame 1 would change what you'd have to work with by minigame 3.”

**Then:** This is a player's diagnosis, not a developer postmortem. Another reply, **22347304**, correctly notes that Spore did carry some choices forward; the unmet ambition is deep causal coupling, not literally zero continuity.

**Now / crack:** Build one multi-resolution world model, preserving manipulation, metabolism, ecology, and inheritance across scale transitions. Gates trace effects of controlled early morphology changes through tool affordances and settlement outcomes; no opaque stage-summary bonus may substitute for the causal chain.

**Opens:** Alternative industrial histories of nonhuman intelligence and a playable answer to how bodies constrain civilizations.

## III. Time, locality, and worlds without an owner

### 21. A common world paid for by its inhabitants' computers

A durable MMO should be able to outlive its operator and use player-contributed execution without trusting those machines to tell the truth.

**Source:** “[TECH DESIGN] Next Generation Infrastructure,” **2007-02 archive; body quotes 2007-03-01**, https://mud-dev.zer7.com/2007/2/33388/ : “I dream of the days of a distributed engine, too. Unfortunately, hardly anyone (anyone at all?) is working on it.” The author points to Crosbie Fitch and OpenCroquet.

**Then:** Untrusted execution, availability, hidden information, and shared authority were unsolved together; this is not just a bandwidth problem.

**Now / crack:** Build a migratable world process with local authority quorums, proof-checked simulation batches, and explicit data-availability obligations. `fn`, `qsag`, and `obend` supply relevant mechanisms, not a finished solution. Gates remove the founding server, inject equivocation and withheld state, and require honest participants to preserve safety and resume under the protocol's stated availability assumptions.

**Opens:** Worlds that cannot be killed merely by cancelling a subscription service, and player-founded places with actual computational sovereignty.

### 22. Local-first worlds whose latency boundary is a proved object

Small communities should act immediately when no remote party can interfere, then rejoin the wider world without rollbacks that invalidate their lives.

**Source:** Oliver Jowett, “distributed, _untrusted_ servers,” **1999-03**, https://mud-dev.zer7.com/1999/3/9690/ : “The catch is that I want _users_ to run these leaf servers - so they're ‘in the hands of the enemy’.” He distinguishes local, remote, and “dangerous” state.

**Then:** The “dangerous region” is precisely the hard dependency analysis. A leaf cannot safely assume remote noninterference merely because it has not heard about an event.

**Now / crack:** Derive causal exclusion leases from effect footprints and bounded propagation laws. Build a society spanning intermittent links, not just a faster proxy. Gates compare disconnected execution and reintegration against a serial reference, including adversarial boundary crossings and expired leases; explicitly block actions where the theorem's preconditions fail.

**Opens:** Expeditionary settlements, ships and distant planets that remain playable offline, with remoteness becoming a coherent law of the world.

### 23. A universe whose locality is enforced by its language

An object may influence distant matter only by sending a signal through space. Players can build communication systems, but neither scripts nor NPCs get invisible global reads.

**Source:** James Wilson, “cellular automata as universe models,” **1998-09**, https://mud-dev.zer7.com/1998/9/7719/ : “One would need to remove direct references and proxy all object accesses through the environment; how could this be done efficiently?”

**Then:** Ordinary object pointers defeat spatial causality and make distributed execution depend on arbitrary global reachability.

**Now / crack:** Develop a spatial effect system where regions, channels, and propagation bounds are types. Compile it through `obend` to GPU and distributed schedules. Prove observational noninterference outside causal cones, then test ships, radios, epidemics, and remote sensing against a global slow oracle.

**Opens:** Genuine fog of war, communication engineering, relativistic societies, and games where knowing at a distance requires building something that can carry knowledge.

### 24. Computation-induced gravity as a designed physical law

Make unequal simulation rates a coherent property of space rather than an accidental server slowdown. Explore what materials and societies do when clocks vary continuously.

**Source:** pfraze, **2018-02-22**, HN item **16439423**, in *Networked Physics in Virtual Reality*: “What this ended up doing is modulating the spring-force in such a way that there was a net force on the point-masses that ‘pulled’ them to the time-dilation center.”

**Then:** This reports a two-mass toy, not a derivation of relativity. Naive multi-rate integration can inject forces and energy without any coherent interpretation.

**Now / crack:** Construct an explicitly specified variable-clock mechanics with a discrete action principle and measured conservation laws. Compare integrators, continuum limits, and clock-boundary traversal. The gate rejects uncontrolled numerical artifacts and requires reproducible trajectories under refinement; the playable world then lets inhabitants exploit its peculiar mechanics.

**Opens:** Chronometric engineering, time-gradient machines, and alien physics that grows out of the architecture of simulation itself.

### 25. Large battles with no strategic advantage from the scheduler

If a battle slows, fleets outside it should not acquire magical strategic speed. Simulation load must not silently become a faction's weapon.

**Source:** cschneid, **2013-04-18**, reply under https://news.ycombinator.com/item?id=5571734 : “Big fights are magnets for others, and because at 10x time slowdown, they can take several real hours to resolve, everybody and their mom has time to travel across the galaxy and join in.”

**Then:** EVE's time dilation was a real achievement; the open problem is coupling local tactical time to external strategic time without rewarding overload.

**Now / crack:** Build a space-war universe with explicit causal time fronts, reservation of incoming actions, and enforceable budgets. Prove narrowly stated fairness properties about travel/arrival order under equivalent workload schedules; adversarial agents try to change military outcomes by creating irrelevant load. Compare against both uniform slow time and naive local dilation.

**Opens:** Truly enormous wars whose tactics arise from the game's laws rather than which server process happens to be saturated.

### 26. A planet where every building may run different laws

Walk through a door into somebody else's executable jurisdiction without abandoning identity, possessions, or the meaning of consent. This is federation of semantics, not merely portals between chat rooms.

**Source:** Philip Loguinov, “Seamlessly Distributed Online Environments,” **2003-09**, https://mud-dev.zer7.com/2003/9/28152/ : “If they enter a building in that city, they automaticly connect to the server that runs the node that is that building.” Then: “They then communicate with that server, obeying whatever rules the server's writer decides to implement.”

**Then:** Rendering arbitrary places is easier than reconciling authorities, imports, object meanings, and disagreements over the boundary.

**Now / crack:** A world-module protocol declares import/export laws, resource conversions, and revocable capabilities. A checked boundary translator admits only mappings whose stated invariants hold. Gates send objects through cycles of hostile and incompatible worlds and check no authority amplification, double ownership, or accidental declassification.

**Opens:** An archipelago of physically different cultures that can trade, negotiate treaties, and genuinely meet without one universal game operator.

### 27. A world fork you can physically visit

Alternative histories of a place coexist as traversable branches. Players can negotiate which changes to merge without pretending contradictory pasts have automatically reconciled.

**Source:** Crosbie Fitch, “Seamlessly Distributed Online Environments,” **2003-09**, https://mud-dev.zer7.com/2003/9/28219/ : “Anyone can produce a file to define a particular region. No one can delete that file except its creator, though people can choose to view it, copy/adopt it, and share it.”

**Then:** J. C. Lawrence's quoted objection on that very page is decisive: two friends crossing a boundary may receive different versions. Shared space needs explicit version identity.

**Now / crack:** Make Merkle-addressed timelines and visible branch commitments part of world navigation. `fn` carries histories; a semantic merge checker distinguishes commuting edits from incompatible transfers and deaths. Gates construct conflicting transactions, verify honest clients agree on the branch they occupy, and prohibit silent duplication when crossing or merging.

**Opens:** Political schisms made geographical, alternate-city archaeology, and collaborative worlds that can disagree without erasing one another.

### 28. The live image becomes a shared country

Inhabitants can inspect and reshape the working world while it runs. Changes are negotiated in-world and preserve agreed laws rather than requiring a server redeploy.

**Source:** Don Hopkins, Croquet discussion, **2023-12-26**, HN item **38769753**, quoting Vanessa Freudenberg's 2022 announcement: “Each microverse is ‘just’ a static web page that you can deploy anywhere, but it is fully 3D multiplayer, and can be live-coded. Portals show and link to other developer's worlds.”

**Then:** Croquet already realizes much of the live-world idea. What remains unresolved in this discussion is trust, shared governance, and durable sovereignty, not whether live coding is possible.

**Now / crack:** Combine Smalltalk-image-style reflection with `svenvs`' frozen-checker upgrade discipline and capability-local edits. Players carry proposed world-law changes as objects; acceptance runs compatibility proofs against live state. Gates apply updates during active interaction, restart from logs, and reject upgrades that counterfeit ownership or erase obligations.

**Opens:** World-making as collective play, resident software cultures, and institutions whose constitutions are executable and amendable by their inhabitants.

### 29. Private spatial collaboration that survives its sponsor

A workshop-world should preserve encrypted conversations, shared executable objects, and direct editing even after its founding team disbands.

**Source:** Arathorn, Croquet discussion, **2023-12-26**, HN item **38773575**: “The code and servers prevail though, and hopefully some day it may live again.” The author reports that the team disbanded in July after failing to secure long-term funding. The same firsthand reply describes end-to-end encryption, Wasm applications, glTF, direct manipulation, and a 20–30-player full-mesh limit.

**Then:** Here the recorded obstacle really was funding and continuity, not a missing rendering technique.

**Now / crack:** Revive the programme as migratable shared places with locally retained keys and world snapshots, encrypted group-state evolution, and capability-safe Wasm objects. Gates replace hosts, remove the original service, rotate membership, and verify both recoverability and exclusion of revoked readers under stated forward-secrecy limits.

**Opens:** Persistent private laboratories, spatial proof workshops, and communities that need not surrender their environment to a platform's business model.

### 30. Asynchronous lives without turning absent players into prey

Different groups should inhabit meaningful time without the world rewarding whoever can stay logged in longest. Time becomes a social resource that can be composed rather than a single wall-clock treadmill.

**Source:** Ling Lo, “Time Discontinuous MUD,” **1999-05**, https://mud-dev.zer7.com/1999/5/10057/ : “My main reason for having this thought was that it's annoying, as a casual player (when I do), to have other people with more time to sink doing lots of exciting things whilst I'm offline.”

**Then:** The proposal timeshared whole worlds. That preserves a cohort but sacrifices continuity between schedules; unattended scripts introduce a programming-skill advantage.

**Now / crack:** Build a world of local times, durable intentions, and explicit rendezvous contracts; absent characters delegate bounded policies rather than omnipotent bots. Gates check that equivalent declared commitments cannot be defeated solely by login timing, and model-check crossings between active and suspended regions. Human play studies must test whether the resulting social rhythms work.

**Opens:** Intermittently inhabited civilizations, long expeditions, and persistent games that do not demand employment-like attendance.

## IV. Institutions are machinery made out of people

### 31. The tailor problem solved without making the world inert

A player can be a tailor, physician, archivist, or engineer while intrigue and violence remain possible elsewhere. Safety is provided by a working institution, not a universal ban on interaction.

**Source:** Hal Black, “Marian's Tailor vs. Psychopaths,” **1998-09**, https://mud-dev.zer7.com/1998/9/7748/ : “The trick is to create an environment that prevents uninteresting psychopathic behavior, but allows intrigue and lots of interaction between characters.” He closes: “I haven't had a chance to implement any of this so it's all conjecture”.

**Then:** Intent is not inferable from an action name. Indirect harms defeat simple safe-zone checks, while perfect safety can erase the social stakes.

**Now / crack:** Make contracts of protection, scoped liability, insurance, guard perception, and workplace authority executable world institutions. Adversarial agent populations seek indirect grief paths while mechanized invariants protect specifically declared assets and roles. Gates distinguish physical prevention from compensation and never promise universal grief-freedom.

**Opens:** Noncombat lives that matter in a dangerous shared world, plus an experimental science of institutions under hostile participation.

### 32. Causal courts for indirect actions

Law should reason about who arranged an outcome, who knew what, and who delegated authority—not merely the last entity whose damage counter increased.

**Source:** Black, same thread, **1998-09**, https://mud-dev.zer7.com/1998/9/7748/ : “it is possible (yet nontrivial) to code an engine that can trace the flow back to the perpetrator for many cases.”

**Then:** Chained environmental effects, pets, hired agents, and omissions do not fit a single killer ID. Causation and culpability are also different relations.

**Now / crack:** Build a playable legal order over an explicit structural causal model and an independently specified code of responsibility. Preserve provenance through delegated actions and environmental transformations. Gates generate counterfactual cases, test evidence limitations separately from omniscient ground truth, and require judgments to expose which legal rule—not just which causal edge—establishes liability.

**Opens:** Detectives, advocates, bribery, institutional reform, and emergent crime plots whose resolution is more than choosing a dialogue option.

### 33. Companies that are real entities inside the world

A corporation can own ships, hire crews, incur liabilities, survive its founders, and fail without magically bankrupting every shareholder. Institutional identity is an actual game mechanism.

**Source:** Jon Leonard, “Request for ideas,” **2001-09 archive / October body**, https://mud-dev.zer7.com/2001/9/20844/ : “The joint-stock corporation is an example needing legal system support: In case the corporation can't meet it's oblications, only the corporation goes bankrupt, not all of the people who own stock in it.”

**Then:** Inventory transfers are easy; bankruptcy, priority claims, delegated control, and conflicting jurisdictions require a complete institutional substrate.

**Now / crack:** Compile in-world charters into capability and accounting machines, using `fn` histories and Lean transition models. Gates exercise dissolution, embezzlement attempts, insolvency cascades, split ownership/control, and inheritance, checking whose assets may be seized under the charter.

**Opens:** Merchant republics, cooperative enterprises, interstellar companies, and an economic game about organizing production rather than manipulating a shop price table.

### 34. Expeditions financed by negotiated risk

Players organize voyages whose risks and returns are divided through invented contracts. A civilization's capacity for exploration grows from its financial institutions and physical logistics.

**Source:** Leonard, same reply, **2001-09 archive / October body**, https://mud-dev.zer7.com/2001/9/20844/ : “A more sophisticated example would be assigning shares in the profit from a trade expidition. (Historical example: Renaissance Venice).”

**Then:** Without actual uncertainty, travel, destruction, and verifiable returns, finance becomes a decorative interface over a deterministic reward.

**Now / crack:** Build a dangerous transport economy with game-money-only contingent contracts, partial information, and auditable cargo provenance. A contract DSL defines risk waterfalls; the world supplies non-scripted outcomes. Gates reconcile all claims after loss, rerouting, piracy, and crew abandonment, with adversaries trying to count the same cargo or insurance claim twice.

**Opens:** Exploration as collective institutional engineering, insurance markets that react to history, and trade routes worth defending for reasons other than quest rewards.

### 35. Economies with endogenous taste and culture

A society consumes things because its members develop fashions, rituals, cuisine, and status relations—not because an invisible sink removes ten percent of gold each week.

**Source:** Christopher Allen replying to Adam Wiggins, “online economy behavior,” **1999-03**, https://mud-dev.zer7.com/1999/3/9811/ : “How about if eating good food not only makes you less hungry but also earns you savoir faire?” Wiggins' quoted example describes paying for Tarsis smoked hams “in the name of clan pride.”

**Then:** Player needs are unlike bodily needs, and arbitrary consumption chores are readily optimized away. Adding taxes does not create culture.

**Now / crack:** Simulate taste formation through social networks, material affordances, public performances, and remembered ceremonies. Players and NPCs create fashions rather than receiving designer-set luxury bonuses. Gates use controlled prestige shocks and transmission ablations to distinguish actual network-driven demand from hard-coded prices; report welfare and concentration rather than assuming “stable GDP” means success.

**Opens:** Patronage, art movements, culinary diplomacy, and economic histories whose goods have meanings as well as numbers.

### 36. The commons as an inventable institution, not a doomed resource pool

Players can discover governance mechanisms that keep a coupled ecology/economy alive under hoarding and adversarial extraction. Conservation is a political and technical achievement.

**Source:** Raph Koster, “Self-organizing worlds,” **1999-03**, https://mud-dev.zer7.com/1999/3/9793/ : “It wasn't very tolerant of typical player behavior, and basically blew up.” His 2018 clarification, HN **18749793**, identifies closed-pool wool hoarding as one concrete mechanism.

**Then:** Assuming players will close the resource loop confuses a conservation equation with an incentive-compatible society. “Tragedy of the commons” is a diagnosis to investigate, not an impossibility theorem.

**Now / crack:** Build linked biological stocks and manufactured inventories, then let inhabitants institute quotas, property, cooperatives, recycling obligations, or commons councils. Prove accounting; use adversarial policy search and historical replay to test survival envelopes without secret respawning. State clearly which ecological guarantees require coercive enforcement.

**Opens:** Playable institutional ecology, rival systems of stewardship, and worlds where economics cannot pretend matter disappears outside its ledger.

### 37. Virtual economists must model play, not miniature employees

Create an economic laboratory in which pleasure, collecting, faction loyalty, automation, and deliberate sabotage are legitimate motives. Stop assuming all agents maximize an externally assigned consumption utility.

**Source:** Koster, “Self-organizing worlds,” **1999-03**, https://mud-dev.zer7.com/1999/3/9800/ : “there's enough of a difference in the psychology online that people will not do the same things they do in the real world.”

**Then:** A plausible textbook economy failed against different participant motivations. More rational NPCs do not automatically predict humans playing a game.

**Now / crack:** Construct a multi-motive population with explicit, swappable utility and learning models, calibrated against voluntary player traces. A swarm searches for mechanisms that fail across motive families. Gates are preregistered out-of-sample predictions and intervention effects, not visual resemblance to a market or a smooth price curve.

**Opens:** A game laboratory for economic institutions with inspectable assumptions, and simulation tools that admit uncertainty about the people inside them.

### 38. A society with many games happening at once

The knight, collector, comedian, architect, spy, and saboteur are not all optimizing the designer's victory condition. Build a world capable of accommodating and negotiating among these incompatible projects.

**Source:** Adam Martin, “Meta-games (not META list ;)),” **2003-09**, https://mud-dev.zer7.com/2003/9/28234/ : “there are many different ‘games’ that people play with the same tool (computer game).”

**Then:** Balancing one official objective misses the actual strategic landscape, including griefing as a separate game rather than a failed attempt to play correctly.

**Now / crack:** Build a world that supports player-authored objectives, tournaments, exchange systems, and bounded conflict contracts. Use inverse planning only as a hypothesis generator, never mind reading. Gates stress populations with different goals and measure coexistence, exploit externalities, and the cost of exiting an imposed subgame.

**Opens:** A general civilization substrate where new genres are invented inside play, not separate executable products.

### 39. Constitutional separation between player, character, and institution

Let characters be mortal, transferable, or collectively controlled without confusing their rights with a player's account permissions. That separation can enable possessions, succession, and temporary embodiment far beyond the one-account/one-avatar model.

**Source:** Marian Griffith, “BIZ: Who owns my sword?”, **2003-09**, https://mud-dev.zer7.com/2003/9/28338/ : “It is quite reasonable to claim that game objects are owned by game characters, not by the players who control them.”

**Then:** The thread is a disputed legal discussion, not authoritative real-world law. Engine schemas often collapse account, controller, character, and property holder regardless.

**Now / crack:** Formalize these as different principals with explicit embodiment and delegation links. Build a world where ghosts, regencies, inherited bodies, and elected offices use the same permission calculus. Gates swap controllers, revoke possession, kill characters, and dissolve institutions without accidentally transferring the wrong principal's property.

**Opens:** Collective protagonists, reincarnation societies, dynastic play, and a precise substrate for asking what it means to inhabit rather than own a person.

### 40. A social world organized around consequential shared work

Not another beautiful chat lobby: a place with difficult non-social projects that generate real interdependence and reasons to meet repeatedly.

**Source:** Mike Sellers, “Meta-games,” **2003-09**, https://mud-dev.zer7.com/2003/9/28349/ : “Without an external set of in-world mechanics, in other words without something attractive and non-social to do, the whole social scene collapses.”

**Then:** This is Sellers' design thesis, not a universal theorem. His catalogue of expensive social-space failures challenges the assumption that better graphics create community.

**Now / crack:** Build an inhabited research/engineering world in which residents solve open-ended construction, navigation, biological, or legal problems using persistent shared instruments. Agent societies supply partners and rival methods, not filler dialogue. Gates test whether contributions are causally necessary, independently reproducible, and usable by other groups; human longitudinal evidence tests whether durable relationships actually emerge.

**Opens:** Games as collaborative laboratories and societies whose shared history is made of things they learned to do together.

## V. Generate meanings, not just terrain

### 41. Creation myths that compile into the world's actual laws

A world's origin story determines its materials, mortality, magic, geography, and species. Myth is executable cosmogenesis, and the inhabitants can discover which parts of their traditions are true.

**Source:** Tarn and Zach Adams' **2020 development notes**, retained on the development page **last updated 2025-12-18**, https://www.bay12games.com/dwarves/dev.html : “Bridge myth and recorded history by converting myth output to world generation start map”. The plan also calls for “Generated explanations for death, the afterlife and the origins of magic fully integrated into the myth”.

**Then:** This is a publicly articulated programme, not a claim it has all shipped. Generating a coherent ontology that remains meaningful in simulation requires far more than generating creation prose.

**Now / crack:** A myth compiler constructs types, world laws, regions, and historical initial conditions, with generated proof obligations about their compatibility. The machine gate traces every operative supernatural rule to a creation event and tests that interventions on that event alter later history consistently.

**Opens:** Comparative experimental mythology, worlds with genuinely different metaphysical assumptions, and theology as an in-world empirical science.

### 42. Killing a god changes physics instead of dropping loot

Divine beings are load-bearing participants in the world's causal structure. Removing, restoring, or replacing one changes the environment and the possibilities of life.

**Source:** Adams development notes, **2020**, https://www.bay12games.com/dwarves/dev.html : “Allow permanent changes to occur to myth-level landforms, magic, gods, etc. during regular world gen”. Under that heading: “Bringing back lost deities/titans”.

**Then:** Most games cannot afford to invalidate the rules their content assumes. A god battle is therefore a scripted set piece rather than a genuine ontological intervention.

**Now / crack:** Give divine functions explicit dependencies and replacement conditions. Build civilizations dependent on different divine infrastructures; let players sever and reconstruct them. Gates propagate changes through all dependents, detect stranded obligations and impossible states, and compare downstream effects against counterfactual histories. No universal safety theorem should prohibit the world's intended catastrophes.

**Opens:** Mythic engineering, ecological religion, and campaigns whose victory literally changes what future campaigns can be.

### 43. Artifacts that are inhabitants and institutions

An intelligent sword or ancient machine can possess memory, obligations, consent, and long-term projects. Its transfer is not just movement between inventories.

**Source:** Adams **2020** myth notes, https://www.bay12games.com/dwarves/dev.html : “Intelligent and semi-intelligent artifacts”. The adjacent plan includes “Automatons and magical prostheses”.

**Then:** Objects and agents are often separate engine categories. Making an artifact an actual participant exposes questions of control, testimony, persistence, and whose goals actions serve.

**Now / crack:** Unify embodied agents, tools, and delegated processes under a capability semantics without erasing their differences. An artifact can refuse a wielder, negotiate a treaty, preserve a culture, or control a prosthetic body. Gates test transfers and bodily reconfiguration while tracking distinct intentions, memories, and authority; compare behavior with a non-agent item baseline.

**Opens:** Inherited machine cultures, embodied archives, symbiotic protagonists, and a different account of technological continuity than “the same item ID survived.”

### 44. Conspiracies that really require conspirators

Plots are distributed plans held by fallible people with resources, secrets, communications, and rival loyalties. The player can disrupt a conspiracy by changing its actual dependencies.

**Source:** Adams **2020** notes, https://www.bay12games.com/dwarves/dev.html : “Work existing mechanics into conspiracy chains”. The same list names “Sending out dwarven agents/investigators”.

**Then:** Procedural villains often produce disconnected rumors and quest assignments. Consistent long-horizon covert coordination requires a social simulation and an information model.

**Now / crack:** Build a world of competing partially observable planners; secrets and plans are capabilities, communications take time, and execution consumes real inventories. Gates remove participants, intercept messages, and alter loyalties, requiring causally appropriate replanning. Investigation success is measured against hidden ground truth without giving the investigator access to it.

**Opens:** Intelligence services, counterintelligence, political thrillers, and mysteries whose answers are not generated only after the detective asks.

### 45. Languages with grammar, history, and concepts the player must learn

Generate language as a cultural system with semantic distinctions, sound change, dialects, inscriptions, and misunderstandings. Learning it grants access to thoughts and practices, not a percentage chance to decode random letters.

**Source:** Sharlin, Dwarf Fortress discussion, **2023-01-06**, HN item **34279186**: “And the current languages are pretty much just Markov-chain-based placeholders for an eventual much more complex system with, presumably, actual grammar and all.”

**Then:** This is a commenter's expectation, not a confirmed implementation specification. Generating grammatical strings is easier than making a society use the same generated meanings consistently.

**Now / crack:** Generate compositional grammars grounded in the world's actual ontology, then simulate historical divergence and contact. Gates use round-trip interpretation, held-out compositional utterances, recoverable sound correspondences, and agents learning from situational evidence rather than a supplied dictionary.

**Opens:** Linguistic fieldwork, diplomacy across genuinely different conceptual schemes, lost-language archaeology, and cultures that are not just differently named English speakers.

### 46. Archaeology as inverse simulation

Ruins, burial patterns, tools, names, and living political claims should support competing reconstructions of actual simulated histories. The player performs inference, not collectible-text assembly.

**Source:** tacticalmook, **2021-09-20**, HN item **28590087**, on *Ultima Ratio Regum*: “the main innovative feature is it's a mystery generator, with a focus on the intersection of lost history (ruins, artefacts) with contemporary politics inside and between empires.”

**Then:** URR is a real partial realization. The larger research problem is generating worlds whose evidence is causally produced, selectively preserved, and sufficient for nontrivial but uncertain inference.

**Now / crack:** Run material and social histories, then decay, destroy, forge, and preserve their traces. An inverse-history engine compares hypotheses using only surviving observations. Gates measure identifiability and calibration against withheld true histories, including deliberately ambiguous cases; never force one answer when the evidence cannot distinguish alternatives.

**Opens:** Playable historical science, contested national origins, forensic ecology, and worlds in which forgotten history is recoverable structure rather than authored exposition.

### 47. A world whose history you can inhabit at several scales

The same historical entities persist when viewed as a civilization, settlement, household, or individual. A player can found an institution in one game and encounter its distorted legacy in another.

**Source:** Adams development overview, page **last updated 2025-12-18**, https://www.bay12games.com/dwarves/dev.html : “The long-term goal is to create a fantasy world simulator in which it is possible to take part in a rich history, occupying a variety of roles through the course of several games.”

**Then:** DF already demonstrates multiple modes. The larger task is keeping causal identity and agency across resolution changes instead of maintaining loosely connected minigames.

**Now / crack:** Build refinement maps between demographic/institutional simulation and embodied encounters, retaining event commitments and persistent entities. Gates zoom repeatedly around the same event, checking inventories, casualties, authority, and family relations across views; disagreements must produce explicit uncertainty, not invented detail contradicting prior play.

**Opens:** A single chronicle playable as an RTS, an RPG, a court drama, or a scientific expedition without changing universes.

### 48. A procedural city with an architect's generative grammar

The artist specifies the logic of a culture's construction, not a thousand isolated assets. Its cities grow under geography, labor, materials, rituals, and historical accidents.

**Source:** Crosbie Fitch, “Player malleable worlds,” **2003-09**, https://mud-dev.zer7.com/2003/9/28136/ : “You can automatically build an entire city whilst still retaining control over its architectural style (Sim City in some ways), and have the rules work right down to where light switches should be placed in rooms.”

**Then:** Local placement rules easily produce global incoherence; a pleasant generated facade need not have accessible rooms, working services, or a historical reason to exist.

**Now / crack:** Compile architectural grammars with global constraints, then let the resulting city actually function and be remodeled. Gates verify reachability, structural/service invariants, material budgets, and preservation of designated style relations across growth and damage. Swarms inhabit the cities to expose functional failures.

**Opens:** Civilizations with recognizable but evolving design languages, urban archaeology, and city-building at a scale hand-authored content cannot reach.

### 49. A multilingual world rendered from a shared semantic state

Text, graphics, sound, accessibility interfaces, and different natural languages should reveal the same underlying events without quietly creating incompatible realities.

**Source:** Nathan Yospe, “Mass Creation OLC Functions,” **1999-03**, https://mud-dev.zer7.com/1999/3/9785/ : “I am hard at work on a far more advanced version of Physmud, based on a simulation server and a language/concept translation client.” He reports that preliminary descriptions sounded more human, but “it does take forever now”.

**Then:** The surviving examples already show context-sensitive narration. The stalled ambition combines semantic precision, responsiveness, and richly expressive presentation.

**Now / crack:** Build typed perceptual events and observer-relative descriptions; generative renderers may paraphrase only claims licensed by those events. Gates back-translate descriptions into propositions and compare against the observation model, while cross-modal agents perform the same tasks from text, scene geometry, and audio. Ambiguity and omission remain explicit.

**Opens:** Shared worlds across accessibility modalities, literary simulation that does not hallucinate its own state, and interfaces tuned to different minds.

### 50. Draw the desired game feel; synthesize the dynamics

An artist demonstrates trajectories, contacts, pauses, and responses. The system infers executable mechanics that reproduce the intended feel and generalize beyond the demonstration.

**Source:** hchasestevens, **2017-09-14**, https://news.ycombinator.com/item?id=15244098 : “the user hand-animates what they want the game movement/overall gameplay to look like, adjusting as necessary.” The reply **15246646** warns that the discussed paper's game family was narrow.

**Then:** Inferring a program from a trace is underdetermined. Fitting a few platformer clips does not recover arbitrary interactive laws or counterfactual behavior.

**Now / crack:** Combine differentiable simulation, typed program synthesis, and active queries: the editor asks for demonstrations that distinguish candidate mechanics. Produce inspectable controllers, not video hallucinations. Gates use withheld levels, perturbations, and new player inputs, checking both trajectory error and higher-level behavioral constraints.

**Opens:** Animation as executable world design, accessible authorship of unusual mechanics, and a route from imagined motion to playable reality without accepting a stock engine's default physics.

## VI. Places that break our assumptions about reality

### 51. An observer-dependent universe with consistent witnesses

Unobserved places can return to possibility and become different when revisited. Observation, memory, maps, and continuous guardianship are physical forces in this universe.

**Source:** J. C. Lawrence, “Mass Creation OLC Functions,” **1999-03**, https://mud-dev.zer7.com/1999/3/9767/ : “if it remains unseen for long enough, that section of reality will regress back into the primordial boil of endless permutation and probability, ready to be arbitrarily recreated afresh by a new viewer.”

**Then:** This supplies an in-world reason for changing generated terrain, but shared observation and remembered evidence make consistency much harder than reseeding a map.

**Now / crack:** Specify a constraint store of witnessed facts, observer scopes, and lawful forgetting; generate new states only from the remaining possibility space. Gates use adversarial overlapping observers, recordings, maps, and unattended cameras to expose contradictions. This is fictional observer physics, not a claim about quantum mechanics.

**Opens:** Cartographers who stabilize reality, inhabited islands in a sea of possibility, and political struggles over whose observation makes the world persist.

### 52. Superstition becomes an experimental science of luck

A deliberately designed probability field makes rituals, ordering of actions, and unresolved possibilities interact. Players can discover statistically valid practices without every successful anecdote becoming a law.

**Source:** Lawrence, same discussion, **1999-03**, https://mud-dev.zer7.com/1999/3/9783/ : “Voila! Ritual, practice and superstition instantly supported and encouraged by code in a non-deterministic manner.”

**Then:** The key-on-the-beach example delays deciding what a key opens. Without explicit probabilistic semantics this becomes arbitrary GM favoritism or a trivial luck-extraction exploit.

**Now / crack:** Build a compositional stochastic semantics in which unresolved objects share a finite, observable luck budget. Gates test conditional distributions, replay commitments, and exploit-resistant accounting; blind agents must distinguish real rituals from placebo through experiments. Exact discrete models come before measure-theoretic generalization.

**Opens:** A fantasy science in which ritualists can be right, fraudulent schools can be exposed, and statistical knowledge is a source of cultural power.

### 53. Cinematic time cuts inside a persistent multiplayer reality

Compress uneventful travel, preparation, and waiting while preserving the consequences and opportunities other participants care about. The world can move like fiction without becoming a cutscene queue.

**Source:** Shannon Appelcline, reprinted in “Why Marrach Isn't the Movies,” **2001-08 archive**, https://mud-dev.zer7.com/2001/8/20342/ : “Don't be afraid to introduce discontinuities into the middle of the story.”

**Then:** Human GMs can agree to skip boring intervals. A shared computational world must know whether someone else's meaningful action lies in the interval it proposes to erase.

**Now / crack:** A temporal abstraction engine offers certified summaries of intervals, retaining opportunities for intervention and explicitly negotiating contested cuts. Gates compare summarized and fully executed runs under an observation equivalence, inserting hostile interruptions at skipped boundaries. If equivalence cannot be established, the cut requires explicit participant agreement rather than a fake theorem.

**Opens:** Persistent political epics and expeditions with years of history but without years of dead time, and collaborative fiction with a real causal substrate.

### 54. Civilization in a hyperbolic universe

Build settlements, transportation, trade, borders, and memory in a space where room grows exponentially with distance. Its geography should force a different civilization, not just a different camera projection.

**Source:** nextaccountic, **2023-12-28**, HN item **38790714**, on HyperRogue: “a game like this but with a plot would be much harder and maybe require some sort of teleport or transport network”. Developer zenorogue's reply **9746699**, **2015-06-19**, gives a concrete scale: a radius-28 circle with 31,659,398 cells.

**Then:** HyperRogue already proves the geometry can make a good game. Persistent relations, wayfinding, and localized narrative are the additional challenge; claims in the comment about navigation being impossible are not mathematical impossibility results.

**Now / crack:** Construct an inhabited hyperbolic world with intrinsic coordinates, transport infrastructure, and constrained knowledge propagation. Gates check geometric identities, route validity, settlement growth, and agent navigation against Euclidean controls; measure how institutions change under the same resource laws.

**Opens:** Geometrically alien geopolitics, new urban forms, and societies in which maintaining a route home is a civilizational achievement.

### 55. Four-dimensional engineering, not only four-dimensional puzzles

Let players build, inhabit, and reason about machines and organisms in four spatial dimensions. Enclosure, linkage, anatomy, and security all need new meanings.

**Source:** Marc ten Bosch, **2016-03-10**, HN item **11260921**, in the Miegakure technology discussion: “Each puzzle is about doing some crazy thing that only a 4D being could do, such as binding two rings without breaking them, or stealing something from a building that is closed from all sides but not in the fourth dimension.”

**Then:** The designer demonstrated the central affordances. Sustained intuition, useful interfaces, and general construction remain harder than isolated spectacular puzzles.

**Now / crack:** Build a 4D material/constraint simulator with slices, swept-volume tools, tactile-style probes, and programmable instruments. Lean checks incidence and topology-sensitive operations; geometric reference tests validate collision and enclosure. Agent and human tests ask whether learned skills transfer to unseen mechanisms rather than memorized level solutions.

**Opens:** Alien anatomy, 4D factories, impossible architecture with consistent laws, and an experimental study of acquiring genuinely new spatial intuitions.

### 56. A protagonist who is a collaborator, not an empty puppet

The player inhabits a character with its own memory, preferences, plans, and right to refuse. Control is a negotiated relation between two agents, not automatically total possession.

**Source:** Arrath, **2023-01-06**, HN item **34280359**: “the character was effectively possessed by an out-of-context demon, the player.” **Evidence limit:** this is a secondhand Dwarf Fortress anecdote; I did not verify the alleged developer confirmation. It is a provocative design seed, not evidence of consciousness or a confirmed engine bug.

**Then:** Most control schemes suppress the character's own agency at takeover. Letting it continue creates hard questions of communication, legibility, conflict, and frustration.

**Now / crack:** Build embodied co-agency with negotiated goals, bounded motor delegation, and explicit vetoes. Gates compare the autonomous and inhabited policy, test that refusals arise from persistent preferences rather than random obstruction, and audit which actions were proposed, consented to, overridden, or independently initiated.

**Opens:** Symbiotic play, apprenticeship, unreliable embodiment, and protagonists whose relationship with the player is itself a developing story.

### 57. A world that maintains itself through its own inhabitants

Road repair, refuse collection, salvage, ecological succession, and rebuilding are activities of situated agents. “Cleanup” becomes economics and history rather than garbage collection disguised as a reset.

**Source:** B. Scott Boding, “Self-organizing worlds,” **1999-03**, https://mud-dev.zer7.com/1999/3/9726/ : “instead of resetting a room and removing the contents, have monsters that actually go around and clean up the areas. They could even collect the goods and sell them, or use them to re-equip their army.”

**Then:** Persistence grows the state indefinitely unless matter has a lifecycle. Simulating that lifecycle also requires incentives, transport, storage, and fallback behavior when maintenance fails.

**Now / crack:** Give all lasting debris physical transformations and uses; maintenance agents have finite budgets and workplaces. Gates strand labor, destroy routes, flood markets with waste, and verify visible causal degradation or recovery with no hidden item deletion. Use coarse aggregation only with explicit refinement obligations.

**Opens:** Ruins that genuinely accrete, scavenger civilizations, logistics-based ecological collapse, and landscapes that remember what inhabitants stopped doing.

### 58. Resurrect old worlds as executable civilizations, not screenshots

Preserve the ability to inhabit, inspect, modify, and share a lost world—including its programming model and social objects—not merely run a frozen video of it.

**Source:** Don Hopkins quoting Vanessa Freudenberg, **2023-12-26**, HN item **38769753**, on reviving Croquet Jasmine: “It's not perfect yet, but a lot of the old demos work (sans collaboration, so far).” The same discussion links the resurrection to Alan Kay's 2004 lecture.

**Then:** Lost runtimes, networking assumptions, object formats, and social context break preservation at different layers. This particular revival already works partly; restored collaboration is explicitly not claimed in that quote.

**Now / crack:** Create executable semantic capsules for historical world VMs, then recover network behavior, persistence, and live editing through reference traces and protocol models. `don`'s oracle discipline and `fn`'s durable logs fit this work. Gates run archived interaction scripts on old and restored systems, compare observable traces, and label irrecoverable server-side behavior rather than inventing it.

**Opens:** A living museum of computing cultures and the possibility of continuing abandoned research systems from their actual foundations.

### 59. A world communicated as a compact generative theory

Replace the asset pile with a small executable grammar that produces geometry, sound, motion, and meaningful material variation. The goal is not merely a tiny download; it is a world whose style is an editable theory.

**Source:** Don Hopkins quoting Will Wright, **2023-07-05**, HN item **36599415**: “You can take any piece of content in the game, and imagine an algorithmic solution to it.” The post also quotes Wright's **2005-03-11** GDC argument for algorithmic compression.

**Then:** Demoscene work already achieved remarkable compact generation. Coherent *interactive* content, editing, collision, and semantic persistence impose obligations a fixed audiovisual sequence need not meet.

**Now / crack:** Search for compact, typed world-generating programs with controllable latent structure and stable semantic identities. Gates measure description length alongside interaction fidelity, edit locality, reproducibility, and task performance; a tiny programme that emits meaningless noise does not win.

**Opens:** Worlds transported across low-bandwidth links, personal aesthetic laws rather than asset packs, and a bridge between scientific theory compression and playable creation.

### 60. A fantasy-world expressiveness laboratory

Treat “a world capable of supporting any fantasy story” as a research programme about ontologies, agency, and causal expressiveness—not a prompt for an LLM to narrate anything whatsoever.

**Source:** zhynn, **2023-01-06**, HN item **34279161**, describing Dwarf Fortress's north star: “they wanted this game engine to be able to generate any fantasy story that has ever been told. But that none of those stories would be explicitly coded in, the world was just capable of making it happen.” **Attribution limit:** this is a commenter's account; the developers' directly retrieved overview states the narrower rich-history/multiple-roles goal quoted in #47.

**Then:** A universal story claim has no useful gate until “possible,” “story,” and “explicitly coded” are made precise. Unrestricted prose generation satisfies a vacuous version instantly.

**Now / crack:** Build an extensible ontology-and-mechanics laboratory. Independently encode story situations and counterfactual interventions as constraints, synthesize world mechanisms that realize them, and require those mechanisms to compose on held-out situations without story-specific event IDs. Lean checks realizations and impossible combinations; adversarial audits reject mere reenactment scripts. No claim of literal universality is needed to make major discoveries here.

**Opens:** A science of what a world must contain for certain kinds of stories to be possible, and game engines organized around expressive causal power rather than feature checklists.

## The ten I most want to see attempted

This is a statement of appetite, not a feasibility ranking. Each item names the complete research object, not a reduced commercial deliverable.

1. **#41 — Executable cosmogenesis.** Generate a creation myth, compile it into a world, then let inhabitants perform experiments on its theology. This joins language design, procedural generation, proof, and myth in a way no ordinary engine feature roadmap does. I want to see a heresy turn out to be a better theory of the world's actual machinery.

2. **#20 — Body plan all the way to civilization.** The broken promise of Spore is worth confronting at full scale. Follow manipulation, metabolism, perception, and reproduction into architecture and institutions. A civilization of creatures without hands must not receive human tools wearing a different mesh.

3. **#06 — Heredity that can invent its own machinery.** This is the deepest boundary in the old artificial-life discussions: the programmer has already named everything that can evolve. Attack that boundary with self-constructing interpreters, material costs, and serious novelty tests. A failure with exact lineage evidence is more interesting than another thousand predesigned species.

4. **#51 — Reality maintained by observation.** Make maps and witnesses load-bearing. Let a city preserve itself because its residents keep seeing it, while abandoned roads dissolve into alternatives. This is strange enough to deserve a real operational semantics and a playable society, not a clever paragraph in a setting bible.

5. **#11 — A magical technical civilization.** Not “players can customize a fireball.” A culture builds libraries, schools, instruments, countermeasures, and industries atop discovered laws. Every new technique changes what other people can build. This gives `obend` a world in which its language-theoretic ideas are themselves the material of play.

6. **#46 — Archaeology as inverse simulation.** Build histories, let evidence decay, and make genuine inference possible. Let two nations possess incompatible but rational reconstructions of the same past. This creates a kind of game about knowledge that hand-placed lore fragments cannot supply.

7. **#26 — A federation of incompatible physical jurisdictions.** Walk between worlds with different laws and negotiate what objects and promises can cross. The hard problem is the semantic treaty, not the portal shader. This is a beautiful place to make capabilities, refinement, and resource semantics tangible.

8. **#54 — Hyperbolic civilization.** Take non-Euclidean space seriously enough that roads, capitals, borders, trade, and oral memory evolve differently. We already know hyperbolic geometry changes local tactics. I want to know what it does to a continent's political economy.

9. **#56 — A protagonist who collaborates with the player.** Keep the person's own policy alive when we enter their body. Make inhabiting someone a relationship with a history, not an implicit erasure. That opens unfamiliar play and connects directly to embodied-agent work without reducing an agent to a decorative chatbot.

10. **#60 — The expressiveness laboratory.** Stop arguing abstractly about whether simulation produces stories. Build a corpus of demanding situations, generate mechanisms rather than scripts, and test their counterfactuals and composition. This is how to turn the richest old MUD arguments into an accumulating science.

These can feed each other without becoming one mandatory megaproject. A myth compiler can generate the laws a magical civilization studies; its citizens can leave the evidence an archaeologist later interprets; the surviving world can be visited through another jurisdiction's treaty. The combination is a research frontier, not an instruction to postpone all play until every subsystem is complete.

## What specifically changed since these threads

The change is not “LLMs can write NPC dialogue.” It is the ability to spend large amounts of careful labor on **interfaces, semantics, adversarial cases, and alternative implementations**, while GPU execution makes controlled populations and paired counterfactual worlds practical. A swarm can implement competing models, build trace viewers, translate old designs, enumerate edge cases, and search for contradictions without the project relying on one person's memory of every seam.

For this workshop, the concrete leverage is unusually good: `obend` supplies a language/proof/GPU direction; `fn` supplies a durable-history direction; `qsag` supplies authentication and aggregation experience; `don` supplies binary-oracle reconstruction discipline; `chreatures` supplies embodied closed-loop experience; `svenvs` supplies an upgrade/checker architecture. **These are starting assets, not assertions that every existing theorem is complete or that their composition is already sound.** Their open obligations remain open. The new object in each entry requires its own end-to-end specification and independently checked gate.

Proofs belong at seams where the intended world has exact rules: who can know a fact, who can mutate an object, what a replay commits to, what survives a representation change. Experiments belong where the claim is about adaptation, novelty, culture, intelligibility, or enjoyment. Neither a green proof of an irrelevant invariant nor an entertaining anecdote establishes the other kind of claim.

## Threads and corners for the next hunter

### Rich seams opened here, not exhausted

- **MUD-Dev, March 1999:** https://mud-dev.zer7.com/1999/3/ . The month intertwines “Storytelling vs simulation,” “Elder Games,” “Mass Creation OLC Functions,” “Self-organizing worlds,” and “online economy behavior.” Read the entire reply trees against one another. Particularly useful continuations: https://mud-dev.zer7.com/1999/3/9626/ (Matthew Mihaly's long firsthand Achaea account of roleplayed gods and catastrophic events), https://mud-dev.zer7.com/1999/3/9642/ (Lawrence on “expressive fertility”), and https://mud-dev.zer7.com/1999/3/9780/ (ur-objects, serendipity, and the computational meaning of drama). I read those bodies but did not extract every distinct programme from them.

- **MUD-Dev, September 1998:** https://mud-dev.zer7.com/1998/9/ . The language experiment, local-causality universe, spellcraft, context-sensitive descriptions, intermud boundaries, and tailor debate form a remarkably connected design conversation. https://mud-dev.zer7.com/1998/9/7706/ describes players deciphering Ko'catanese and adopting it as guild identity; the originally planned language system was cut for programming time. That is an unusually good empirical lead for #45: a weaker implementation sometimes gives players more actual discovery.

- **MUD-Dev, September 2003:** https://mud-dev.zer7.com/2003/9/ . The “Player malleable worlds,” “Seamlessly Distributed Online Environments,” “Who owns my sword?”, “Meta-games,” and enormous “ghost mode” trees deserve a separate catalogue. https://mud-dev.zer7.com/2003/9/28306/ makes the semantic disagreement explicit: Fitch's mutable solo world/map browser is not the consistent shared MMO Lawrence is criticizing. Do not flatten their debate into a consensus or claim they solved the same problem.

- **Magic's missing middle:** https://mud-dev.zer7.com/1997/9/3018/ and https://mud-dev.zer7.com/1998/11/8926/ are Mage 2 Mage/SDL specifications surfaced by search; I did not mine their full bodies. https://mud-dev.zer7.com/1997/9/2898/ discusses effects, loops, interrupts, and charged execution. Follow the references to “Focus on Hocus Pocus” and “UggUgg's mana fight” in Leonard's https://mud-dev.zer7.com/2001/9/20844/ . The conceptual move from spell selection to programming was already explicit decades ago.

- **Open-ended ecology:** https://mud-dev.zer7.com/1998/5/6173/ points to RAM, Wa-Tor, Biomorphs, CoreWars, PolyWorld, and Tierra. Its quoted conference report should be followed to the original rather than treated as a direct transcript of Jefferson. https://mud-dev.zer7.com/2001/11/21437/ reports an attempt to evolve Pacman controllers, including object-count/memory limits and partial success. https://www.raphkoster.com/2006/05/31/way-cool/ surfaced John Arras' GenMUD, reportedly including migrating populations that built cities. I did not audit its code or establish its current state.

- **The UO primary-source chain:** https://www.raphkoster.com/2006/06/03/uos-resource-system/ , follow-ons linked from the NPC article, and HN item **18749793**. The latter is worth reading before repeating any UO ecology morality tale. https://www.raphkoster.com/2006/06/13/ambition/ directly addresses developers talking themselves out of attempting difficult world systems; its comment thread deserves a deeper pass.

- **Croquet/Third Room:** HN story **38769416**, especially **38773575**, **38773660**, and **38773711**. The last points to Brian Upton's “wide wide world” tiling experiments. Follow live-image and old-Jasmine preservation separately from trust/cheating discussions; they are different problems, and open-source frameworks do not imply an open or decentralized runtime.

- **HyperRogue's controls:** HN **38790636**, **38802867**, and **9746699** contain the developer's concrete comparisons with Euclidean mode. These are better experimental starting points than generic “non-Euclidean = weird dimensions” explanations. Miegakure discussion **11257071**, especially **11260921**, points toward general 4D manipulation rather than only projection tricks.

### Search leads whose bodies were blocked or not yet mined

- **Bay 12 myth-and-magic discussion:** https://www.bay12forums.com/smf/index.php?topic=169696.30 . Search returned dated March 2018 discussion about myth-derived magical costs and effects, but direct access returned an Anubis denial and the targeted Scry URL probe returned no rows. It is a lead, **not primary evidence used for a catalogue claim**. Related leads: https://www.bay12forums.com/smf/index.php?topic=181333.0 and https://www.bay12forums.com/smf/index.php?topic=159197.0 . The directly readable development notes supply the primary text used above.

- **TIGSource, Gaia Eternal:** https://forums.tigsource.com/index.php?topic=60756.0 — “infinite” procedural crafting/civilization. Direct fetch returned 403; targeted Scry lookup returned no rows. Mine development changes, not just its announcement.

- **TIGSource, Idem Flumen Bis:** https://forums.tigsource.com/index.php?topic=45457.0 . Search surfaced an ambitious multi-agent society spanning adventuring, trade, dynasties, and war, along with implementation updates. Direct fetch returned 403. The failure/success history is still unestablished here.

- **Ultima Ratio Regum's long development thread:** https://forums.tigsource.com/index.php?topic=22176.0&wap2= . Search surfaced culture, religion, architecture, and conversation generation. I used retrieved HN discussion as evidence for the research direction, not the blocked TIG thread as a secretly read source.

- **TASVideos as an experimental-method seam:** https://tasvideos.org/5384S and https://tasvideos.org/Forum/Topics/18987 surfaced community research on extreme game behaviors. I did not mine these bodies. For a next pass, emphasize reproducible execution, emulator correctness, input provenance, and the distinction between hardware behavior and an emulator's accidental affordances; this catalogue makes no claims from those search snippets.

### Still-dark corners

I did not substantially mine Gamasutra/Game Developer postmortems, dedicated GDC write-ups, EVE economic reports, LambdaMOO governance archives, LPMud implementation histories, the original `rec.games.mud.*` argument trees, or preservation/decompilation communities beyond the leads above. They remain open territory, not evidence of absence. The sourced catalogue is deliberately **MUD-Dev-heavy**, with HN, Usenet, and the DF development plan providing contrasting evidence. It is not a representative census of game technology.

## Evidence and completion check

- Sixty numbered finds, each with a retrieved quotation, date at its available precision, source URL or archival item key, historical obstacle, present attack, machine gate, and opening into other work.
- Directly read messages and reply context are distinguished from search-only leads. Development-plan bullets are quoted as bullets, not passed off as forum testimony. Secondhand anecdotes and attributed aspirations are marked.
- Initial Scry queries used LIMIT 20; later targeted reads used narrower IDs or small limits. The catalogue's evidence-bearing SQL reads returned `deadline_partial: false`. They were bounded samples, not exhaustive searches. One exploratory crawl snapshot reply was cell-truncated; its cut text was not used as the basis of the longer quotations, which came from direct message bodies. No missing row is treated as proof an idea was absent.
- Source wording retains historical spelling mistakes; line wraps and HTML entities are normalized. Ellipses in article titles are titles, not fabricated missing testimony. Interpretive extensions are explicitly mine.
- No other model family's catalogue was read. No builds, state-changing Git operations, remote jobs, or process termination were performed. The requested catalogue is the only deliberately written research artifact.
