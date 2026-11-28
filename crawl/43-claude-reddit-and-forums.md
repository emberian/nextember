# 43 · Reddit, forums, Orion's Arm, the demoscene, SL4/extropians, and the semantic index

Hunter: Claude (second wave). Ground: `reddit.posts` / `reddit.comments`, `crawl.pages` for
`orionsarm.com`, `pouet.net`, `bay12games.com`, `dwarffortresswiki.org`, `sl4.org`, `extropians.weidai.com`,
`halfbakery.com`, `projectrho.com`, `forums.posts`, `mailing_lists.messages`, and `embeddings.chunks`.

Method note. Scry would not mint a text embedding for this key (no `embed` scope), so the semantic index was
used two ways that need no minted vector: (a) a stored chunk vector from `embeddings.chunks` as the query,
scored with `scry_cosine_similarity` over the chunks of one forum (LessWrong and DataSecretsLox answered;
stardestroyer.net has no rows in the usable family);
(b) the hosted reranker over lexically netted Reddit rows, which ranks by meaning. Finds that came from either
are marked `[semantic]`. Everything else is lexical or a direct page read.

Sources are given as Scry-resolvable ids: `reddit:<comment or post id>` (with subreddit and `link_id`),
crawl URLs, `forums.posts` post keys, mailing-list message keys. Quotes are verbatim from the query result.

---

Count: 79 finds, numbered 1 to 79, plus seven echoes that are not counted. Three forks of this hunter worked
sub-grounds in parallel (Reddit science and worlds: 19 to 38; demoscene, dead games and forums: 39 to 60; Orion's
Arm, Usenet nanotech, extropians, SL4 and Atomic Rockets: 61 to 79) and I merged their files. In every find the
quotes were read in a query result. The "why not then" and "what changed" lines draw on background knowledge
unless they quote; treat dates and figures there as claims to check. A ledger near the end lists the finds whose
topic also appears in a first-wave catalogue.

Known weak spots, so nobody has to find them the hard way:

- Quotes that are a commenter quoting something else, marked where they occur: finds 20 (the bbchallenge
  announcement), 33 (a magazine piece on OpenWorm), 31 (the Kenyon write-up on Biosphere 2), 46 (a 1997 Ultima
  Online design note) and 50 (the Chain World rules).
- Find 55's quote is link text and a moderator reminder from two quests, not a post describing the hidden
  mechanics. Find 24's quote is cut by the row.
- The Orion's Arm finds 68 to 71 and the Atomic Rockets finds 76 and 77 carry no publication date; none was read
  off those pages.
- DF Talk years in Part I are inferred from episode numbers (#1 is August 2009, #25 is early 2021); the
  character offsets into the combined transcript are exact.
- Six finds name this person's repositories, each with the part it would play: 44, 48 and 49 (hardware lowering,
  the chip, the frozen-checker upgrade), 69 (the delay-tolerant log), 73 (the function markets) and 79 (the fly
  connectome as a generator). Everything else stands without them.

A note on the shape of the yield. Token search over Reddit's large subreddits returns recommendation lists, not
wishes: forty probes on famous science-fiction ideas gave almost nothing usable. The finds came from four
places: one developer's long public record (Part I), niche subreddits where the post itself is the wish,
practitioners answering "why can't we" questions, and old forum pages where a maker says what the tools could
not do.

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

### 3. An economy that does not starve the towns

A whole-world economy in which every loaf, sword and coin is produced, moved and consumed by simulated agents,
stable enough to leave running for centuries of game time.

- Source: dev_single.html, "MERCHANT" arc: "I didn't want to mess around too much with having a real economy, or
  it would surely fall apart and all the towns would starve. Once I get up the nerve to tackle these problems, it
  would be a lot of fun to play a merchant or guild yourself." DF Talk #4: "the economy is so strangely developed
  in Dwarf Fortress; it really just needs to be rooted out and thrown in the gutter and then worked on again".
- Why not then: the first in-fortress economy (coins, rent, shops) was disabled long ago and has not returned. Agent economies have failure modes (hoarding, deflationary collapse, death spirals after one bad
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

### 4. The besieger that can always reach you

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

### 5. Knowledge that can be lost: a civilisation's epistemic state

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
- Opens: counterfactual history of science (find 8 asks for exactly this); a measure of how fragile a body
  of knowledge is to the loss of a few holders.

### 6. A world that repairs itself: heroes without extinction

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
- Opens: massively multiplayer worlds that players cannot strip-mine (the Ultima Online ecology problem, find 46);
  conservation biology's own question, asked of a system small enough to answer.

### 7. Cave-ins, floating fortresses and one framework for everything that moves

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

### 8. Calculus by another road: a generator of alternative histories of discovery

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

### 9. Following the dominoes: a planet whose map could pass for a real one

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

### 10. Profoundly self-sufficient habitats: the closure of a technological civilisation at 500 people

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
- Related: `04-claude-sf-and-untouched.md` #20 does the closure proof for NASA's 1980 lunar factory, and find 75
  here is McKendree's runnable enabling graph. This find differs in what is minimised (people and skills, on
  Earth, with culture loss as a failure mode) and in its source.

### 11. The Tippyverse theorem: the society a rulebook implies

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
  god, fall out as regression cases; the unknown ones are the prize); and an economy solver that,
  given the loops, computes what a rational society does with them. What exists at the end is a gazetteer of
  the forced setting, each claim linked to the rules derivation that forces it.
- Opens: the same pipeline over a tax code, a blockchain protocol or a game's item economy is an exploit finder
  with consequences attached; rule designers get a tool that says what world their rules make.

### 12. Spells from lawful blocks, all the way up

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

### 13. Oxyrhynchus: one percent in 125 years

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
- Related: `04-claude-sf-and-untouched.md` #55 names Oxyrhynchus in one line as a place its fragment solver
  could go. This entry is the papyrological problem itself: identification and restoration, not joining.

### 14. The unread mathematicians: Leibniz's Nachlass and Grothendieck's late manuscripts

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
- What changed: the scans are public (from memory, not from a row I read: Hannover has digitised the Leibniz
  papers and Montpellier put about 18,000 pages of Grothendieck online in 2017); handwriting models read both hands; and a formal library is now large enough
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

### 15. Magic: the Gathering as a machine, with a semantics

Players have built an open mathematical problem out of real cards: a board state whose outcome (does this player
ever lose) is the Antihydra question that currently blocks the sixth busy beaver. It loads and runs in the
open-source engine Forge. The game's rules are a natural-language document of several hundred pages and every
engine implements its more than 20,000 cards by hand.

- Source: `reddit:lrhk8iu`, r/BadMtgCombos, 2024-10-11 (`link_id t3_1g1mdz7`, "Is this game state a draw or a
  loss? Good luck finding that out! Presenting: The Antihydra, in Magic"): "We are looking at the Antihydra - a
  so far unsolved mathematical problem! ... Losing the game here corresponds to this program halting, a being the
  number of Zombies and b being the player's life total". `reddit:lrjlix1`, same thread, 2024-10-12: "Here is a
  working game state, which you can import into Forge".
- Why not then: the Comprehensive Rules are amended several times a year, cards are written in a controlled
  English that is almost but not quite a language, and the engines (Forge, XMage, Arena's) each encode cards one
  at a time; nobody owns a semantics the three could be compared against.
- What changed: the card text is regular enough that a parser for it is a bounded job for a swarm; the rules
  document has numbered clauses that map onto a transition system; and there is now a reason to care, since a
  game that embeds Turing machines and open Collatz-like problems is a programming language people play for
  money.
- A crack: the Comprehensive Rules as an executable transition system in a proof assistant, each clause a named
  rule; a compiler from Oracle card text to effects in that system; differential runs against Forge and XMage
  over generated game states to find where the engines and the rules disagree (each disagreement is a bug in an
  engine or a hole in the rules, and either is publishable); then the theory: which formats are decidable, the
  smallest deck that embeds a universal machine, a verified version of the Turing-completeness construction,
  and the Antihydra board as a formal statement. The machine check is agreement of three implementations on
  every reachable state explored, and the proofs.
- Opens: a judge that can rule on any board; the same treatment for any rules-heavy game (find 11); a
  population of several million people who would read a formal semantics if it settled their arguments.

### 16. The missing theory of Life: eaters, fillers and the small ships found decades late

Conway's Life has been searched by hobbyists for 55 years and still has elementary open questions that are about
theory, not compute, and small objects that turned up only when someone wrote the right search.

- Source: `reddit:dvc3k7m`, r/cellular_automata, 2018-03-07 (`link_id t3_82lj8j`): "is there a pattern that can
  clear any possible static pattern placed next to it? That is, the universal eater restricted to the static
  case. ... The theory of these things is missing." And: "the question is whether a 'non-simple' space filler
  exists, which can resist damage and go around obstacles." `reddit:i1ivfqt`, r/IAmA (Life researchers'
  thread), 2022-03-21: "We're *still* discovering tiny new spaceships that feel like they should have been found
  decades ago".
- Why not then: the community's instruments are search programs written for one object class each; negative
  results (there is no ship of this speed in this bounding box) are run once, by one person's program, and
  taken on trust; and nobody is paid to build theory.
- What changed: SAT-based search with proof logging makes a negative result a checkable certificate; a proof
  assistant can hold Life's semantics and state "universal static eater" precisely enough to prove or refute.
- A crack: a certified census. For every speed and bounding box up to a stated size, either the ships and
  oscillators that exist or a checked unsatisfiability proof that none do; the same for still-life eaters
  against a stated class of debris. On top of it, the theory the commenter asks for: a formal definition of
  damage-resistant growth and either a construction (a replicator-based filler that routes around obstacles,
  built from the known universal constructor parts) or an impossibility proof. The machine check is the
  certificates.
- Opens: the first cellular automaton whose small-object zoology is known and not merely explored; the method
  carries to the reversible and conservative rules that matter for physical computing.

### 17. Language families grown by people who are not allowed to cheat

A Minecraft server where players got a dozen words of a
proto-language, voice chat by proximity only, no writing, and a ban on discussing the language in any other
language. Tribes formed; dialects split into mutually unintelligible languages within months. Then recruitment
dried up and it stopped.

- Source: `reddit:ov4hlq`, r/conlangs, 2021-07-31 (score 273), "ClongCraft: Simulating Language Evolution in
  Minecraft": "people were no longer allowed to talk about the language in English, to imitate natural language
  evolution. In addition to that, chat was turned off, as well as signs, books and any other ways to write
  anything, and people could only talk in voice, using proximity chat." And: "the protolang got quickly divided
  into dialects, which then became different languages".
- Why not then: it needs hundreds of people for years, and nobody recorded it: the audio is gone, so the one
  observed case of language birth in a controlled world left no data.
- What changed: speech recognition trained on the fly can transcribe an emerging language; agents with voices
  can be the stable population that keeps a world alive between human sessions, and can be given exactly the
  memory and exposure limits a hypothesis requires.
- A crack: the experiment as an instrument. A persistent world with enforced acoustic locality, complete
  recording, automatic phonemic transcription and alignment to what speakers were doing when they spoke (so
  that meaning is recoverable from use), populated by humans and by speaking agents whose learning rules are
  declared. What exists at the end is the thing historical linguistics has never had: a language family with a
  full fossil record, every sound change dated to the conversation where it first occurred. The machine check
  on the instrument is that it reconstructs a planted change in a scripted population before it is trusted on
  an unscripted one.
- Opens: direct observation of creolisation, grammaticalisation and taboo; the generator of find 1 gets its
  parameters from data; a game people would play for its own sake.

### 18. The books of a Dyson swarm: debris, heat and the traffic of 10^15 objects

Megastructure discussion settles the swarm's hard problems with a sentence each. The sentences contain numbers
that someone could check and nobody has.

- Source: `reddit:jd3y2y1`, r/IsaacArthur, 2023-03-21 (`link_id t3_11xjotn`): "except we know there is: Brute
  Force. The less dense the swarm, the more shielding your satts have, & the more extensive or powerful the PD
  laser swarms the lower the probability of kessler syndrome." And: "if we did have to radiate all that waste
  heat at 300K it would only cost us 2 Mercuries, 9.2 Lunas, or a measly 11% of Earth's mass".
- Why not then: an N-body traffic problem with N around 10^12 to 10^15, radiation pressure comparable to
  gravity for thin collectors, mutual shadowing, and a collision cascade as the failure mode.
- What changed: GPU tree codes handle 10^9 to 10^10 bodies; collision-cascade kinetics can be treated as a
  kinetic equation with a proved bound instead of a Monte Carlo guess; orbit families can be designed by
  optimisation.
- A crack: a swarm design that closes its books: an explicit family of orbits (inclinations, phasing, statite
  shells where light pressure carries the load), a proved minimum separation under the perturbations modelled, a
  cascade analysis giving the debris density below which the swarm is self-clearing, a thermal ledger with view
  factors computed and not assumed, and the station-keeping budget. The machine check is conservation in the
  integrator, the separation proof, and agreement between the kinetic cascade bound and direct simulation of a
  10^9-body slice.
- Opens: the same ledger at 10^5 objects is the low-Earth-orbit megaconstellation problem, which is current and
  has no proof behind it either.

---

## Part III. Reddit: mathematics, artificial life, megastructures, worlds, first-principles simulation

### 19. The whole classification of finite simple groups, machine-checked
The proof that every finite simple group is cyclic, alternating, of Lie type or one of 26 sporadics: tens of thousands of journal pages by about a hundred authors, with a "second-generation" rewrite (Gorenstein, Lyons, Solomon, later Capdeboscq) that began in 1994 and is still not finished.
- Source: r/math, comment `eavhhel` in `t3_a23zwm`, 2018-12-01: "Frankly I wouldn't count the classification as finished either until someone formalizes the proof or at least finishes the dodecalogy". Comment `h957lj5` in `t3_p4wk1l`, 2021-08-16: "The ninth book came out this year, the first came out in 1994 ... and they aren't particularly close to finishing. I would expect formalising it to take longer than that rewriting project." Comment `jd0tl2e` in `t3_11wvj12`, 2023-03-21: "Sometime in the next 20-30 years it will be formalised in a theorem prover such as Lean. At that point, we will know for sure where the gaps are (there are probably some)."
- Why not then: the people who hold the proof in their heads are retiring or dead; the quasithin case alone is 1,200 pages (Aschbacher and Smith, 2004); formalizing one page of local group theory took Gonthier's team weeks during the odd-order theorem (six years for 255 pages).
- What changed: the odd-order theorem exists in Coq as a worked pattern; Lean's library has the group-theoretic basics; language models can now draft the thousands of small "by inspection of the character table" lemmas that are exactly what a human refuses to type; and the GLS volumes are a single connected text, where the first generation was 500 scattered papers.
- A real crack: take GLS volume by volume as the blueprint. The first hard problem is the uniqueness and existence of the sporadics and the "recognition theorems" (a group with these local subgroups is this known group), which lean on computer calculations with explicit matrices and need a verified computational group theory kernel (Schreier-Sims, coset enumeration, character tables produced with certificates). The object at the end is one Lean theorem `∀ G, IsSimpleGroup G → Finite G → …` with no axioms beyond the kernel's, and along the way a list of every place where the printed proof was wrong or silent. The kernel says whether it works.
- What it opens: every theorem "modulo CFSG" (there are thousands: in permutation groups, graph symmetry, the complexity of graph isomorphism) becomes unconditional in the machine; a certified atlas of finite groups that computer algebra systems can cite instead of trust.

### 20. Antihydra and the sixth busy beaver
BB(5) = 47,176,870 was proved in Coq in 2024 by a volunteer collective. BB(6) is blocked by a six-state machine, Antihydra, whose halting is a Collatz-like statement about iterating n → ⌊3n/2⌋ and counting parities.
- Source: r/learnmath, comment `mpd3yda` in `t3_1k9a2oc`, 2025-04-27: "To find BB(6), you need to understand the behaviour of the Antihydra recurrence relation. We currently don't, and indeed don't really have any approaches that look like they might get us there in the future." r/math `lbak05w` in `t3_1dtmzyb`, 2024-07-02, on BB(5): "the Coq proof compiles correctly (in roughly 10 hours on a standard laptop)".
- Why not then: for forty years BB(5) was thought to need a handful of experts; it fell instead to a swarm with deciders (programs that prove classes of machines non-halting) and one proof assistant. BB(6) has thousands of holdouts and a few "cryptids" that encode open number theory.
- What changed: the method is now known to scale with hands: each holdout is a small independent proof obligation, checkable in isolation; closed-form analysis of the remaining machines is the kind of pattern-finding followed by induction that agents can do all night. The BB(2,5), BB(3,3) and BB(2,6) domains have the same shape and far fewer eyes.
- A real crack: a decider farm that emits Lean or Rocq certificates for every non-halting 6-state machine it can settle, driving the holdout list toward only the genuine cryptids; then for each cryptid, the exact arithmetic statement it encodes, proved equivalent to halting. The object: a machine-checked theorem "BB(6) = N or one of these k named number-theoretic statements fails", with k as small as the swarm can make it. Then attack the cryptids as mathematics: Antihydra is a statement about the parity sequence of ⌊(3/2)^k · 8⌋, close to Mahler's 3/2 problem.
- What it opens: a census of the simplest open problems that exist, ordered by program size; a library of non-termination proof techniques with certificates, reusable for termination analysis of real programs. (Stray: someone built Antihydra as a Magic: the Gathering board state loadable in Forge, r/BadMtgCombos `lrjlix1`, `t3_1g1mdz7`, 2024-10-12.)

### 21. A proof assistant as the court for a disputed proof (IUT)
Mochizuki's inter-universal Teichmüller theory claims abc; Scholze and Stix say Corollary 3.12 fails; neither side has moved since 2018. In 2026 a Lean formalization was announced.
- Source: r/math, comment `odom6ua` in `t3_1s8zvwb` ("Announcement of Lean formalization of IUT in progress"), 2026-04-01: "I concur with his assessment that LEAN is very unlikely to resolve this issue: > Formalizing IUT in a manner consistent with the papers would require encoding labels to prevent data from being identified."
- Why not then: the dispute is about whether objects that are isomorphic may be treated as distinct copies; prose lets both sides keep their reading. Nobody outside Kyoto would spend years on it.
- What changed: type theory makes "is this the same object or a labelled copy" a question the checker forces you to answer on every line. The formalization can be done by people with no stake, and by machines with no career.
- A real crack: formalize the statement of Corollary 3.12 and the chain from it to the abc inequality (that chain is not disputed and is ordinary anabelian and Arakelov-flavoured mathematics), then formalize both readings of the Hodge-theatre "indeterminacies" as two different type-level structures. The object: a Lean development in which reading A makes the inequality trivial-and-useless (Scholze-Stix's claim) and reading B either yields the bound or exhibits the exact lemma that cannot be proved. The checker's refusal, at a named line, is the result.
- What it opens: a method for any stalled dispute where the disagreement is about identification of objects; and the anabelian geometry library (Frobenioids, mono-anabelian reconstruction) that nobody would otherwise build.

### 22. A real actively supported structure, and its control law
Orbital rings, launch loops and space fountains hold themselves up with momentum from a fast-moving internal stream deflected by magnets. Birch (1982) and Lofstrom (1985) did the statics. Nobody has built one at any scale or published full dynamics.
- Source: r/IsaacArthur, comment `iej5am2` in `t3_vpek5f`, 2022-07-02: "Unfortunately, information is very sparse. The main problem seems to me to be that on small scales, there's almost always no reason to build an active structure when a passive one will do. ... Consequently, there's been very little experimentation in this area". Comment `e5pgwl2` in `t3_9ej53t`, 2018-09-10, answering "you can't stably balance something like that with magnets": "Yes but as you point out, you can with active control, which was always the intent." Comment `gku1j6l` in `t3_l5a05c`, 2021-01-26: "Whenever you construct something radically different than what came before, you have to worry about completely unknown and unexpected modes of failure. Consider the lesson of the Tacoma Narrows Bridge."
- Why not then: there is no customer for a small one; the control problem (a flexible ring tens of thousands of kilometres long, with a supersonic rotor inside, tethers, wind, and a levitation gap of centimetres) was beyond anything one could simulate or certify in 1982.
- What changed: the whole thing is a distributed-parameter control problem with travelling-wave instabilities, and those are now tractable: GPU simulation of the coupled rotor/sheath/tether partial differential equations, and proof assistants that can carry a Lyapunov or contraction argument for a discretized controller.
- A real crack: the complete dynamical model of Birch's ring and Lofstrom's loop written once as a formal object (rotor as a moving string, sheath as a beam, magnetic bearings with delay and saturation, tethers, atmosphere), integrated with interval or validated arithmetic so that every claimed stable mode has an enclosure; a controller synthesized against it; and the catalogue of failure modes (rotor breach, section power loss, a tether cut) each run to its end state. The object is the first design that says what happens in the first ten seconds after a magnet section loses power, and a tabletop version: a closed loop of chain or ferrofluid levitating its own sheath under the same controller, which either hangs in the air or falls.
- What it opens: active support as an engineering discipline with a failure literature; the same mathematics governs maglev guideways, tokamak vertical stability and long flexible spacecraft.

### 23. Evolution that does not stop
Artificial life's central unmet goal: a system that keeps producing new kinds of organism, as biology has for four billion years. Tierra (1991) produced parasites and hyperparasites in a night and then nothing more, and every successor has plateaued the same way.
- Source: r/alife, comment `dveaxis` in `t3_82zdcr` (on Salis, a Tierra successor), 2018-03-08: "The Holy Grail of Alife! I'm sure original Tierra also hoped to see more interesting things evolving." r/compsci, comment `e6h5iik` in `t3_97s8dl`, 2018-09-23: "nobody has any good definition of open-endedness, and there is no convincing demonstration of any open-ended systems. So you set out solve a major open problem, that so far wasn't even clearly defined."
- Why not then: runs were small (Tierra: 60,000 instructions of soup), short, and in worlds where there is one niche: copy yourself faster. Nobody could afford a world with chemistry, space, development and a food web at once, for long enough.
- What changed: a consumer GPU runs 10^8 to 10^9 interacting agents; mass-conserving continuous automata (Flow-Lenia, 2022) showed that conservation laws alone create competition without a coded fitness function; and there is now the labour to examine a run: agents can read genomes, name lineages and write the natural history of a world too large for a person to watch.
- A real crack: a world with a conserved artificial chemistry (energy and matter budgets that cannot be cheated, proved as invariants of the update rule), bodies built from it, and inheritance carried in the same material; run for 10^12 organism-lifetimes with the complete phylogeny recorded. The first hard problem is physics design: which conservation laws and which locality make parasitism, predation and multicellularity payable. The object: a replayable, deterministic world and its fossil record; one can see whether major transitions (new units of selection) keep arriving in the tenth month as in the first.
- What it opens: an experimental science of macroevolution with replay; a generator of designs no one asked for.

### 24. A replicator small enough to arise by chance in a cellular automaton
In Conway's Life the smallest known non-trivial self-reproducing pattern is enormous, so Life cannot show the origin of replication from noise. Nobody has found a simple rule where replicators both arise spontaneously and evolve.
- Source: r/cellular_automata, comment `do6i6l9` in `t3_74bie8`, 2017-10-10: "on most current known rules, the *smallest known* self-reproducing system is still quite large. This makes this system extremely unlikely to just arise out of random initial conditions. Probably less one in 2^(minimum cell count), which is currently about 2^(200000)=10^(60000) in Game of Life for a non-trivial replicator". And: "Noiseless replicators are already difficult to build and large, wouldn't noise-res..." (the row is cut there).
- Why not then: the rule space is astronomically large and each rule must be searched for patterns; replicators were hand-engineered by a few dozen hobbyists.
- What changed: SAT and GPU pattern search; the 2024 result that self-replicating programs appear spontaneously in soups of random Brainfuck-like code suggests the right substrate is closer than Life; and rule search itself can be put on a GPU with a detector for "copies of a thing increasing".
- A real crack: search rule space (outer-totalistic, then small-neighbourhood multi-state, then conserved-quantity rules) for a rule in which a random soup of 10^9 cells yields a replicator within 10^6 steps and in which copies vary heritably under noise. The object: a named rule and a seed-free video of abiogenesis in it, plus a machine-checked proof that the found pattern is a replicator (its period, displacement and copy count are a finite computation). A stronger object: the minimum-size replicator for Life itself, with a SAT certificate that nothing smaller exists up to a bound.
- What it opens: the origin of life as a reproducible computer experiment; a substrate for find 23 with no designer in it.

### 25. Sorting the Italian school: which of the classical theorems on surfaces are true
From about 1885 to 1940 Castelnuovo, Enriques, Severi, Segre and Fano produced the classification of algebraic surfaces and hundreds of further theorems by geometric intuition. Some were false, nobody could tell which, and the school collapsed. Zariski, Weil and Grothendieck re-proved the famous results; the long tail was never audited.
- Source: r/math, comment `jknm5nc` in `t3_13l2g04`, 2023-05-18: "Unfortunately, intuition lept past formalism to the point that they started to prove a number of theorems that weren't, in fact, true. One famous such example, due to Severi, claimed that that a degree-6 surface in 3-dimensional projective space has at most 52 nodes, but the Barth sextic has 65 nodes—a counterexample. As it was sometimes hard to separate what was true from what was false in the work of the Italian School, the group essentially collapsed." Comment `kxv5p1e` in `t3_1butjge`, 2024-04-03: "its results either forgotten or salvaged by others who did more work."
- Why not then: the salvage needed scheme theory, which took thirty years to build, and afterwards nobody was paid to go back through Italian-language memoirs from 1900 checking minor claims; the people who could read both the old geometric language and the new one were few.
- What changed: machine translation of Italian mathematical prose is solved; computer algebra (Macaulay2, Singular, OSCAR) can test a claimed bound on explicit families in seconds; proof assistants now carry schemes and are starting on surfaces.
- A real crack: digitize the collected works (Severi's *Opere*, Enriques's *Memorie scelte*, the *Rendiconti*), extract every stated theorem into a modern formal statement, and triage each one three ways: a counterexample found by computer search over explicit equations; a modern proof located in the literature and linked; or still open. The object: a ledger of some thousands of classical claims with a status and a witness each, and a formal library of classical projective geometry of curves and surfaces built from the ones that survive. A counterexample is an explicit polynomial a machine can check; a survival is a kernel-checked proof.
- What it opens: a method for any pre-rigorous corpus (Schubert's enumerative calculus, Poincaré's topology, nineteenth-century invariant theory); a list of true forgotten theorems and of new counterexamples, both publishable.

### 26. The Russian-only mathematical literature, read and used
A large body of Soviet mathematics was published only in Russian, in journals and institute preprints that were never translated. One whole school in it, Markov's constructivists in Leningrad and Moscow, built analysis in which every real number is an algorithm.
- Source: r/math, comment `ctvfavv` in `t3_3g6jg8`, 2015-08-08: "in the soviet days there were a huge amount of math published in Russian that was never translated and not well known in the west." Comment `lfbttcl` in `t3_1ee3w05`, 2024-07-28, on computable analysis: "the one which was pioneered by the Russian constructivist school led by Andrej Andreevič Markov Junior ... the advantage is that one can consistently assume that *all real numbers are computable*".
- Why not then: the AMS cover-to-cover translation programme took the major journals and left the rest; the Cold War kept institute reports, dissertations and the deposited-manuscript system (VINITI) out of reach; results were rediscovered in the West decades later (Levin and Cook, Kolmogorov-Arnold-Moser, Vizing).
- What changed: the scans exist (Math-Net.Ru holds most of the journals); translation is cheap; and the constructivist corpus in particular (Markov, Shanin, Tseitin, Kushner, Zaslavsky) is mathematics written as if for a proof assistant: every existence claim is a normal algorithm.
- A real crack: a pipeline from Math-Net.Ru page images to translated, sectioned, cross-referenced text with every theorem statement extracted; then a search for statements with no later Western equivalent. In parallel, take Kushner's *Lectures on Constructive Mathematical Analysis* and Shanin's work on constructive real functions as a blueprint and formalize the school's analysis in a setting where Markov's principle and Church's thesis are axioms, so the theorems extract to running programs (Tseitin's continuity theorem, Specker sequences, the constructive failure of the intermediate value theorem). The object: a browsable English corpus with a list of un-rediscovered results, and an executable Markov-style analysis library.
- What it opens: the same for the Chinese and Japanese domestic literatures; a second foundation for certified numerics that owes nothing to the Bishop/Coq tradition; reading material for someone who wants Soviet mathematics in the original with a machine beside them.

### 27. The checked literature: every paper in one field, re-read by a checker
Referees do not verify proofs. The claim is that the body of published mathematics holds together because results get reused, not because anyone read them line by line.
- Source: r/math, comment `o69l511` in `t3_1r8y8sy`, 2026-02-19: "I'm fairly certain that the vast majority of published math papers of the last 40 years (at least) have not been checked carefully in any meaningful sense." Comment `i3vq9qy` in `t3_tywq3t`, 2022-04-08: "The math itself is of course extremely complicated, requiring 200+ page papers that _still_ will necessarily have gaps."
- Why not then: checking is unrewarded labour; a careful read of a 60-page paper is a month for an expert.
- What changed: the reading can be done by machines at the level of "does step n follow from steps before it and the cited results as stated", and the cited result can be opened and checked the same way, recursively, with formalization reserved for steps that fail the read.
- A real crack: pick one bounded area with a dependency structure (say, everything that the proof of some landmark theorem cites, to depth four). Build the citation-to-statement graph: for each use of a prior result, the exact statement used and the exact statement proved in the source, compared. The first hard problem is hypothesis drift: paper B uses paper A's theorem under weaker hypotheses than A proved. The object: the dependency graph with every edge marked "matches", "used beyond what was proved", or "source proof has a gap at line k", and formal proofs filling the edges that were broken but true.
- What it opens: an errata service for mathematics; a map of which famous theorems rest on which unchecked lemmas; the natural front end for find 19.

### 28. The comparative method as a program
Historical linguists reconstruct dead ancestor languages from living daughters by hand: line up cognates, posit proto-sounds, find regular sound laws. Conlangers run the same process forward with sound-change appliers. Nobody has the inverse.
- Source: r/conlangs, comment `lkqq1lk` in `t3_1f55d4r`, 2024-08-30: "There are a couple programs I can think of that would be useful and haven't been done yet, but the reason they haven't been done yet is that they're *really, really hard,* to the point of basically not being worth the effort. For example: - A program that automates the reconstruction of the proto-phonology for multiple daughter languages (and the sound changes that produce the daughters) given tagged cognate sets". r/linguistics, comment `fwtjxht` in `t3_hhzf04`, 2020-07-03: "the gold standard for reconstruction is still the Comparative Method, which isn't computational in the least - it basically *has* to be done by hand."
- Why not then: it is a search over ordered rule systems with conditioning environments, analogy and borrowing as noise; existing computational work (Bouchard-Côté 2013 on Austronesian) used stochastic edit models that give proto-forms but not the ordered laws a linguist can read.
- What changed: program synthesis over finite-state transducers is a live technique; a sound-change applier is a transducer cascade, so reconstruction is synthesis of a cascade per daughter plus a shared input lexicon; forward simulators give unlimited families with known truth to develop against; SAT/SMT handle rule ordering.
- A real crack: a synthesizer that takes cognate sets in IPA and returns a proto-lexicon and, per daughter, an ordered list of conditioned sound laws that derive every attested form, with the residue (irregular forms) listed and classed as borrowing or analogy. Run it first on generated families, then on Romance with Latin hidden, then on families where the answer is disputed (Proto-Uralic vowels, Altaic, Na-Dene). The object: reconstructions whose every form is mechanically derivable, so two rival reconstructions can be compared by the size of their residue.
- What it opens: reconstruction for the thousands of small families nobody has time for; dating and subgrouping from the law orderings; and the decipherment play described in find 1, since a generated world's dead languages become solvable by the same tool.

### 29. A uniform evolution simulator: anatomy, physiology and ecology from one substrate
Speculative-evolution hobbyists want a world where plants, animals and everything between emerge from one set of rules, with no hard-coded category of "creature" or "plant".
- Source: r/SpeculativeEvolution, comment `he4o31c` in `t3_puog3e`, 2021-09-24: "I've been trying to make a SIMPLIFIED evolution simulator since 2018, and sure, I suck, but I found out that it is REALLY hard, and performance will bully you into your grave." And: "no one has done a really 'fundamental' one. ... something that can create nature in a 'uniform' manner just isn't out there". Reply `he4wy0l`: "The only reason this hasn't already been done is that there's not enough people interested in doing it."
- Why not then: one hobbyist, one CPU thread; every simulator picks a body plan in advance (Species: ALRE's quadrupeds, the Bibites' circles) because free morphology needs soft-body physics for thousands of individuals.
- What changed: differentiable and GPU soft-body and fluid solvers run 10^5 articulated bodies; developmental encodings (neural cellular automata growing a body from one cell) give heritable morphology without a body-plan schema.
- A real crack: organisms as growing aggregates of cells with a handful of cell behaviours (divide, adhere, contract, photosynthesize, sense, signal), a physical world with light, fluid and diffusion, and energy accounting that closes. Sessile light-eaters and motile eaters of those must both arise from the same genome language. The first hard problem is making development robust enough that mutation usually yields a viable variant. The object: a persistent world whose taxonomy is written afterward by observers, with a field guide generated from the phylogeny.
- What it opens: Sagan 4 or Serina grown instead of drawn; alien ecologies under other physics (high gravity, dim red light) as runs with different constants; the body half of find 23.

### 30. The planet compiler: from mantle to ocean currents to biomes for a world that is not Earth
Worldbuilders hand-draw tectonic history in GPlates (a visualizer), then push topography through ExoPlaSim, a low-resolution research climate model with no dynamic ocean. Nothing computes a plausible planet forward from initial conditions.
- Source: r/worldbuilding, post `1j09ogq` ("Is there any physics simulator or something to simulate ocean currents in a earth-like planet?"), comment `mf9w6mr`, 2025-02-28: "A simulator we can play with doesn't exist because it wouldn't be accurate." Comment `mfa3wz1`: "ExoPlaSim is just about all there is that even comes close ... it's another piece of scientific software that we're using for non-scientific purposes ... and it runs at very low resolution". Comment `mfeg7aw`, 2025-03-01: "this is certainly a doable project for someone with a bit of skill if they really want to, but it'd be a big honking and possibly very tedious project". r/mapmaking `jenbfkx` in `t3_129em3w`, 2023-04-02, on GPlates: "you already need to know where the continents will go, the program is essentially only there to visualize".
- Why not then: each stage is its own scientific community's code (mantle convection, landscape evolution, coupled ocean-atmosphere general circulation) built for Earth's parameters and a supercomputer; nobody owns the chain.
- What changed: GPU ocean and atmosphere dynamical cores (Oceananigans, NeuralGCM, Veros) run eddy-permitting oceans on one card; landscape evolution models are fast; the coupling and the parameter generality are engineering that a swarm can do.
- A real crack: one deterministic pipeline: planetary parameters (mass, spin, obliquity, star, water inventory) → mantle convection with plates → uplift and erosion → coupled ocean and atmosphere to equilibrium → Köppen biomes and river networks, each stage with conservation laws stated and checked (mass, energy, angular momentum, water). First hard problem: plates that form and subduct on their own, which mantle codes still get only with tuned rheology. The object: give it Earth's parameters and a Pangaea start and compare the result to Earth; then give it anything.
- What it opens: habitability studies for real exoplanets with a full surface; paleoclimate with moving continents in one code; a physical stage for find 29 and for history simulators.

### 31. A sealed ecosystem that is designed, with its failure modes enumerated before it is closed
Biosphere 2 sealed eight people in for two years and lost its oxygen to soil microbes and its concrete. No materially closed ecosystem with animals has been shown to hold for a human generation.
- Source: r/askscience, comment `c3qjyda` in `t3_pmbbj`, 2012-02-12 (quoting the Kenyon write-up): "Biosphere II experienced a constant and puzzling decline in the percentage of oxygen in the atmosphere. ... Microbes were metabolizing this material at an abnormally high rate". r/space, comment `dr7am8z` in `t3_7jkzic`, 2017-12-13: "While it is probably possible to artificially build a stable closed fully-biological ecosystem, it vastly increases the complexity of the project, and instabilities that do occur tend to quickly spiral out of control."
- Why not then: it was built by enthusiasm, without a stoichiometric model of every sink (the curing concrete absorbed the carbon dioxide, hiding the oxygen loss); one experiment cost 200 million dollars and its failure ended the field.
- What changed: metagenomics gives the actual metabolic inventory of a soil; flux-balance models exist for thousands of species; sealed jars with sensors cost dollars, so thousands of small closed worlds can be run in parallel on a shelf.
- A real crack: an element-by-element ledger (C, O, N, P, S, water) for a closed system as a formal model in which every organism and material is a set of fluxes with bounds, and a proof or search over that model for sink states: where can oxygen go and not come back. Then the physical object: a rack of some hundreds of sealed, instrumented litre-scale ecospheres with designed species lists, logged gas composition and optical density for years, whose trajectories the model must have predicted. Scale up only designs whose jars survive.
- What it opens: life support for spin habitats that is biology and not plumbing; an experimental ecology with hundreds of replicate worlds; soil and gut microbiome engineering with mass balance.

### 32. The O'Neill cylinder falls over: attitude dynamics of a habitat with oceans inside
A long cylinder spinning about its long axis is at an energy maximum for its angular momentum. With any internal dissipation (water, air, people, flexing) it drifts to end-over-end tumbling, as Explorer 1 did in 1958.
- Source: r/IsaacArthur, comment `n4usss8` in `t3_1m7adjo` ("The stability of O'neil cylinders"), 2025-07-24: "Any flexibility in the system (including fluids) can transfer rotational momentum between the minor and major rotational axes. Over time, the structure switches to end-over-end rotation. ... Even O'Neill's full Island Three colony (paired counter-rotating cylinders) is *apparently* prone to this momentum-transfer instability (although I personally don't entirely grok the physics behind it, intuition says it shouldn't be.)"
- Why not then: the 1975 NASA summer studies did rigid-body estimates; the real problem couples kilometre-scale free-surface water, an atmosphere with weather, and a flexible shell, and nobody had a reason to compute it.
- What changed: sloshing-coupled spacecraft dynamics is now routine for upper stages; GPU fluid solvers can carry a habitat's lakes and air; validated integration can bound a slow secular drift over centuries, which ordinary simulation cannot.
- A real crack: the coupled model (flexible shell, counter-rotating pair with bearing torques, internal seas and atmosphere) and a rigorous statement of the nutation growth time as a function of geometry and water mass; then a controller (moving ballast, pumped water, bearing torque) with a proof that it holds the spin axis under bounded disturbances, including a failure of the link between the pair. The object: the stability map of rotating-habitat designs, saying which are passively stable (short drums), which need active control, and how fast each fails when control is lost.
- What it opens: the same treatment for Stanford tori, Bishop rings and Kalpana; weather inside a spinning world as a solved forward problem; a companion to find 22.

### 33. The 302-neuron animal that still cannot be run
The connectome of C. elegans has been known since 1986. OpenWorm has tried since 2011 to produce a simulated worm that behaves like the real one.
- Source: r/science, comment `cjk1bzv` in `t3_2cwnou`, 2014-08-08: "there's a nematode worm called *C. elegans*. It has an extremely simple nervous system with 302 neurons. We can't simulate it yet". r/askscience, comment `c1imf38` in `t3_ftvyf` ("Can we simulate the neural network of a C. elegans worm?"), 2011-02-28: "I think the true bottleneck will be the 'wet' research, to be honest". r/programming `mjv0fbo` in `t3_1jkgh2s`, 2025-03-26, quoting a magazine piece: "Unfortunately, they haven't managed it, even though scientists have been studying C. elegans for decades".
- Why not then: the wiring diagram has no weights, signs or dynamics; worm neurons are analogue (graded potentials), modulated by peptides that travel outside synapses; and whole-animal recordings did not exist to fit against.
- What changed: whole-brain calcium imaging of freely moving worms with every neuron identified (NeuroPAL, 2021); the 2023 signal-propagation atlas (stimulate each neuron, record all others); the neuropeptide wireless connectome; a gene-expression atlas per neuron. The missing parameters are now measured.
- A real crack: one model with body, muscle, cuticle and fluid (the worm swims and crawls in a simulated agar plate), each neuron a small conductance model constrained by its expressed channels, synaptic and peptide couplings fitted to the propagation atlas; then the published behavioural repertoire as targets: chemotaxis up a salt gradient, the omega turn, thermotaxis memory, the response to touch at head and tail, and the effect of each of the classic laser ablations. The object: a worm on which one can redo forty years of ablation papers in silico and get the published result.
- What it opens: the method for the larval zebrafish and the fly; a first organism where "what does this neuron do" is answered by intervention on a model that is known to be right.

### 34. A cell computed from its parts, not fitted to its behaviour
Whole-cell models exist (Mycoplasma genitalium 2012, the minimal cell JCVI-syn3A 2022 and 2026) but are assemblies of fitted rate equations.
- Source: r/biology, comment `o9n0rvk` in `t3_1rpj6y5` ("A Team Has Successfully Virtualized The Genetically Minimal Cell"), 2026-03-10: "A single enzyme at atomic level is incredibly hard if not impossible to fully model, with everything we know about quantum physics for example... So this model is obviously incredibly (!!!) simplified." r/askscience, comment `c7i2wn6` in `t3_14ztw3`, 2012-12-17: "Simulating even the most basic life form would be orders of magnitude more complex, and would involve many more unknowns."
- Why not then: 493 genes, about a third of unknown function when syn3A was made; rate constants unmeasured; atomistic dynamics of a 400 nm cell is 10^10 atoms for hours of biological time.
- What changed: structure prediction gives every protein and complex of syn3A; learned force fields at near-quantum accuracy run at molecular-dynamics cost; Anton-class and GPU clusters have done 10^9-atom cytoplasm for microseconds; cryo-electron tomograms of the real cell give the starting positions.
- A real crack: a strict multiscale chain in which each level's parameters are computed from the level below and nothing is fitted to cell-level data: quantum chemistry → force field → binding and catalytic rates for each of the ~450 proteins → reaction-diffusion in the tomogram geometry → growth and division. The first hard problem is rates: free-energy barriers for hundreds of enzymes to within a factor of a few. The object: a predicted doubling time, proteome and set of essential genes for syn3A from sequence and physics alone, to set beside the measured 105 minutes and the transposon essentiality map.
- What it opens: the function of the unknown-function genes read off as "what breaks"; minimal-genome design by computation; the same chain for a pathogen.

### 35. Auditing the constants: hidden structure in standardized S-boxes
The designers of Russia's Streebog hash and Kuznyechik cipher said their shared 8-bit S-box was random. Perrin and collaborators found, by years of reverse engineering, that it has a compact algebraic decomposition.
- Source: r/math, post `t0rnz5` (2022-02-25), comment `hydk8x0`: "They claim to have generated some function randomly that is used for encryption - With very very small chance, the generated function would have additional structure that makes it easier to break the encryption algorithm - Incidentally, the function that they have supposedly found randomly is exactly the one that has this additional structure". r/cybersecurity, comment `j1nqn6t` in `t3_zv5w8x`, 2022-12-25: "The 'thing you read online' most certainly is (or stems from) Léo Perrin's work".
- Why not then: finding a decomposition of an arbitrary 256-entry table is a search over compositions of field operations, permutations and smaller tables with no general algorithm; it took one group three papers (2016 to 2019) and visual pattern-spotting.
- What changed: SAT-based circuit minimization and equality saturation; program synthesis over finite-field vocabularies; enough compute to try every standardized table, not one.
- A real crack: a synthesizer that, given any lookup table or constant set in a standard (S-boxes of SM4, Skipjack, CSA, ZUC, BelT, Kalyna; round constants; curve parameters), searches for the shortest generating program in a vocabulary of field arithmetic, logs, permutations and sub-tables, and reports its length against the distribution of lengths for random tables of that size. A short program is its own evidence and is checked by running it. Second half: for each structure found, the search for a distinguisher or key-recovery that uses it.
- What it opens: a public ledger of how much unexplained structure each national standard carries; design rules for constants with machine-checkable provenance; the same tool reads obfuscated tables in firmware.

### 36. A conjecture engine that covers a field
Fajtlowicz's Graffiti (1980s) produced graph-theory conjectures that Erdős worked on. Its descendants still run on one invariant table in one area.
- Source: r/math, comment `gsxe1x3` in `t3_mfv2k6`, 2021-03-31, by the author of one: "TxGraffiti is a fully automated conjecturing program. This program stores around 500,000 instances of simple graphs ... and for each of these graphs it also has computed numerical values (called graph invariants) and boolean properties". Same author, `gt5wl09`, 2021-04-02, on one of its open outputs: "Maybe one day I will resolve it, or convince someone to work on it with me."
- Why not then: each engine needs a hand-built table of objects and invariants; filtering the trivial from the interesting was Fajtlowicz's "Dalmatian heuristic" plus a human; proving the output was someone else's job.
- What changed: the tables exist at scale (House of Graphs, LMFDB, OEIS, the knot and manifold censuses, GAP's small groups); a formal library tells the engine what is already known; and the engine's output can go straight to provers and counterexample searchers, closing the loop Graffiti left open.
- A real crack: for each census, compute every invariant the literature defines, mine relations (inequalities, congruences, equalities between invariants from different areas), delete those derivable from the formal library, attack the rest with exhaustive search for counterexamples and automated proof, and publish what resists both. The object: a standing list of machine-found, machine-unrefuted, machine-unproved statements per field, each with the evidence count, and the proofs of the ones that fell.
- What it opens: bridges nobody looked for (a knot invariant equal to a number-field invariant on all 10^6 instances); a steady supply of statements for find 20-style swarms.

### 37. History grown, with language and belief inside it
World-history generators draw borders that split and merge. Their authors and audience want the mechanism underneath: cultures that diverge for reasons, languages that change by real sound laws along migration routes, institutions that are invented.
- Source: r/proceduralgeneration, post `6sblky` ("Update on my world history generator"), 2017-08-08, comment `dlcin6g`: "this is probably something that has never been done before by anyone". Comment `dlc1wby`: "i'd love to see language development based on historical linguistics, and wider possibilities for cultures and races to evolve in potentially very alien ways". r/worldbuilding, post `a4ijur`, 2018-12-09, the author in `ebfsd2q`: "For tribe merges, the determining factor is the relationship value between adjacent tribes. This is more arbitrary and random than the splitting factors".
- Why not then: one author; and no quantitative theory of history to code. r/AskHistorians' reflex (comment `faa2yoc` in `t3_e85fel`, 2019-12-09): "history is not predictive."
- What changed: Seshat and D-PLACE give coded data on hundreds of past societies; cultural-evolution theory has explicit models (Turchin's secular cycles, Boyd and Richerson's transmission biases); agent populations in the millions fit on a GPU.
- A real crack: demography and subsistence on a find 30 planet at the level of villages; kinship, exchange and conflict as local rules; vocabulary and phonology carried per community and changed by the find 28 forward engine; beliefs and institutions as transmissible structures with costs. Start the run at the end of an ice age with foragers on Earth's own map. The object: many replayed histories of Earth, in which one can count how often agriculture starts in the Fertile Crescent, how often states appear within N millennia, whether the language-family map resembles ours.
- What it opens: counterfactual history as a computed distribution; settings with depth for games; a place where disputes between materialist and contingent readings of history meet numbers.

### 38. Abiogenesis in silico: from a soup of small molecules to something that copies itself
- Source: r/askscience, post `14ztw3` ("Do we possess the computational power to simulate the origin of a single celled organism from non-living material?"), 2012-12-17, comment `c7i2wn6`: "So we lack both the computational power and the scientific knowledge to simulate the origins of life." Reply `c7ifeja`, 2012-12-18: "we cannot simulated cell formation in that time period."
- Why not then: reactive molecular dynamics was either accurate (ab initio, hundreds of atoms, picoseconds) or large (classical, no bond breaking); the interesting chemistry takes years in a litre.
- What changed: the "ab initio nanoreactor" (2014) showed automated discovery of reaction networks from compressed hot simulations; machine-learned reactive potentials (2022 onward) give quantum accuracy at 10^6 atoms; automated network explorers enumerate formose, cyanide and thioester chemistry to millions of species with computed rates.
- A real crack: two coupled layers. Below, a reaction-network explorer that starts from a stated early-Earth inventory (HCN, formaldehyde, phosphate, iron-sulfur surfaces, wet-dry cycling) and computes products and rate constants, each barrier certified by a recomputation at higher theory. Above, a stochastic kinetics engine that runs the resulting network of 10^7 species for geological time in compartments, looking for autocatalytic sets and then for template copying. The object: a specific, synthesizable recipe (these feedstocks, this mineral, this cycle) predicted to yield a self-sustaining autocatalytic network, which a wet lab can run.
- What it opens: a ranking of origin scenarios by computed yield; the chemical floor under find 24's abstract replicators; prebiotic chemistry on Titan or in Enceladus's ocean by changing the inventory.

---

## Part IV. The demoscene, games that died young, and forum civilisations

### 39. The whole space of 256-byte programs, searched instead of written

A size-coded intro is a program of 32, 64, 128 or 256 bytes that draws or plays something a viewer calls beautiful. The scene writes them by hand over months and jokes that they were found by exhaustive search. Nobody has run the search.

- Source: pouet prod page for *Puls* by Řrřola (256 bytes, raymarched), https://www.pouet.net/prod.php?which=53816, comments of 2009-09-10. nonex: "My brain says it is not possible to code this in 256b. But there it is!" KammutierSpule, replying: "no way... it was created using brute force! there are only 256^256 possibilities and thats one of it". The same site carries prods titled "Bruteforce 256b" (Agenda, 2017) and "Brute force and ignorance" (g0blinish, 32 bytes, ZX Spectrum, 2022).
- Why not then: 2^2048 is not a number you enumerate, and nobody had a machine-readable definition of "this picture is the same effect", so superoptimizers (STOKE, Souper) stayed on straight-line integer kernels, not on self-modifying 16-bit DOS code that reads its own bytes as constants.
- What changed: an executable formal model of the 8086/x87 real-mode machine and of the Z80 is a few thousand lines in a proof assistant; SMT and equality saturation handle byte-level tricks (an opcode that is also a constant, a jump into the middle of an instruction); GPUs emulate millions of 256-byte candidates per second because each run is a few thousand instructions; language models propose candidate structure that stochastic search then tightens.
- A real crack: a superoptimizer whose input is an existing 256b or 128b intro and whose output is a strictly smaller binary with a machine-checked proof that it produces the same frame sequence (bit-identical video memory at each vblank on the modelled machine), plus a census: for every published 32b and 64b prod on one platform, either a proof of minimality or a smaller program. The machine tells it works by the equivalence proof and by running the bytes on real hardware.
- What it opens: the first measured upper bounds on the Kolmogorov complexity of human-made artefacts; a code generator that treats instruction encodings as overlapping resources, which no compiler does; the same machinery pointed at boot ROMs, bitstreams and shellcode.

### 40. A compiler whose objective is the compressed size

4k and 64k intros are stored compressed by a context-mixing packer (Crinkler, kkrunchy). Hand assembly that is smaller raw is often larger packed. The scene found that the thing to minimise is the cross-entropy of the code under the packer's model, and has no tool that does it.

- Source: pouet BBS, "Bad compression ratio for assembler code under crinkler?", https://www.pouet.net/topic.php?which=6408 (2009). The opening post: "even if in assembler you can get a 10-20% gain in unompressed size, the compressed size is sometimes only 5% more than the C++ version, and even in some case, is worse". A reply from a packer author: "packers don't compress bytes individually, it's all about context." And: "using a restricted instruction set is not nearly as effective as one would expect because the x86 instruction encoding is quite irregular". A 2026 thread on web 4k tooling (https://www.pouet.net/topic.php?which=13094) is still asking: "Could separating opcodes and operands into different streams be feasible?"
- Why not then: instruction selection, register allocation and layout would all have to be scored by a learned adaptive model that depends on everything emitted before; compilers have no such cost hook, and Crinkler already takes minutes to reorder sections by trial.
- What changed: the packer model is differentiable in spirit and cheap to evaluate on a GPU; e-graphs give the set of equivalent instruction sequences; and the decompressor (about 200 bytes) is small enough to verify outright.
- A real crack: a backend that takes a small typed IR and emits x86 (and WASM) by searching the e-graph for the encoding of least total code length under the packer's own predictor, together with a verified unpacker stub: a theorem that unpack(pack(x)) = x for the shipped 200-byte decoder against a machine model. It works when a known 4k intro rebuilt through it is smaller than the released binary and still bit-identical in behaviour.
- What it opens: code generation for any channel where bytes are priced after compression (firmware over radio, calldata on a chain, boot images in SPI flash); a route to joint source-and-model coding where the program and its decompressor are co-designed and proved.

### 41. The 64k game after .kkrieger

In 2004 .theprodukkt shipped a textured, lit, animated first-person shooter in 96 kilobytes by storing every asset as the history of operations that made it. The toolchain (werkkzeug) recorded the artist's operator graph and replayed it at load. One level was made. No one built the world.

- Source: pouet, *fr-08: .the .product* by Farbrausch, https://www.pouet.net/prod.php?which=1221, kb_ on 2001-07-28: "if XM was the ultimate compression technology, how come nobody has ever put an 11 minutes long near-studio sound quality tune into 4K of data using FT2?" reddit r/explainlikeimfive cl426v5 (2014-10-08) on .kkrieger: "the *full game download* is a *smaller filesize* (96KB) than the above *screenshot* (172KB)", with the cost stated in the same comment: "loading times can be absolutely horrendous if you have an older system." r/askscience cy3hzk5 (2015-12-18) on what became of the tool: the group "tried to sell a texture generation tool exactly for this (mobile) a few years back ... As far as I know it wasn't a success."
- Why not then: the generators were hand-written C++ operators with no inverse; an artist could only author forward, the load took minutes on 2004 CPUs, and the team went to work at game studios.
- What changed: generation runs on the GPU in milliseconds; program synthesis can go backwards from a target mesh or texture to a short operator program; and a 64k budget is now a meaningful constraint again because it fits in a single proof-carrying transaction or a mask ROM.
- A real crack: an open-ended explorable world (terrain, architecture, creatures, music, rules) whose entire description is a 64 KiB program in a small total language of procedural operators, with an inverse tool that compiles ordinary assets into that language. The machine check is the hash: any two conforming implementations must expand the 64 KiB to bit-identical gigabytes.
- What it opens: content-addressed worlds (the seed is the world); verifiable game state for anything that settles on a ledger; archival formats that outlive their toolchains because the generator is a specified machine.

### 42. Emulators that are exact enough to be the machine

Demos on the Mega Drive, the IBM PC/CGA, the NES and the Amiga are written against the analogue and cycle-level behaviour of one board revision. Each landmark release ships with a note that no emulator runs it.

- Source: pouet. *Overdrive* by Titan (Mega Drive), https://www.pouet.net/prod.php?which=61724, alk on 2013-08-18: "sorry no emulator plays this properly yet :)", and Defiance the same day on the Exodus emulator: "its aim is to be cycle exact and have 100% exact timing of all components (not very true yet but it's a good start)... you need a really beefy i7 to run most parts in full speed". *2A07: A Space Odyssey* by Desire (NES), https://www.pouet.net/prod.php?which=91816, neon on 2022-07-17: "No emulator will do PAL emulation to achieve the effects that rely on chroma subsampling". GoatTracker page, teel, 2004-09-04: "no emulator ever sounds the same as real sid".
- Why not then: exactness needs the netlist, and the netlist needs the die. Decapping and tracing a VDP or a SID by hand is years of one person's evenings (Visual6502 did a handful of chips); the analogue parts (the SID filter, composite artefact colour) have no digital truth at all.
- What changed: die photographs can be vectorised and traced by vision models with a human correcting; switch-level simulation of a few hundred thousand transistors runs in real time on a GPU; and a netlist is an object a proof assistant can hold, so "the emulator equals the chip" becomes a refinement statement instead of a test suite.
- A real crack: for one machine (the Mega Drive is the best documented), a transistor-level netlist extracted from die shots, a proved-equivalent RTL abstraction that synthesises to an FPGA, and a derived fast emulator, with the demo corpus (Overdrive 1 and 2, 8088 MPH for the PC) as the acceptance set. The machine check is frame-and-sample identity between captured real hardware and all three artefacts, and an equivalence proof between the three levels.
- What it opens: hostile legacy interop as a discipline (any undocumented chip becomes a specified one); preservation that does not rot; a library of real, weird, proven hardware models for teaching formal hardware verification on something people love.

### 43. A demo with no CPU: computing on the peripheral chips

An Amiga production that runs with the processor out of the loop: the copper (a three-instruction display coprocessor) and the blitter do everything. It is a demonstration that a "peripheral" is a computer.

- Source: pouet, *No-CPU Challenge* by Demostue Allst★rs, https://www.pouet.net/prod.php?which=104753 (2025), the author answering how to run it: "For the development, I used WinUAE 6.0.0 with cycle-exact chipset and cycle-exact CPU. FS-UAE apparently does not work." The thread refers throughout to "the no-CPU limitation".
- Why not then: it is a stunt on one chipset, found by people who know the hardware by heart; nobody has asked the general question of what each fixed-function chip in a system can compute when driven only by itself.
- What changed: with netlists and bounded model checking the question is mechanical: enumerate the reachable behaviours of a display list processor, a DMA engine, a sound chip's envelope generator, a NIC's offload engine.
- A real crack: a tool that takes the RTL or netlist of a fixed-function device and decides whether it is Turing-complete under self-feeding, and if so emits a compiler from a small language to its register programs. First targets: Amiga copper+blitter, the PC's 8237 DMA and 8253 timer pair, a modern GPU's fixed-function blend/stencil path. It works when a nontrivial program (a CA, a sort) compiled by the tool runs on the real chip with the CPU halted.
- What it opens: a census of accidental computers inside every SoC (which is also a security result: weird machines in peripherals); computation budgets for systems where the CPU is the untrusted part.

### 44. A demo platform designed from the gates up, and then proved

One person designed a CPU, a blitter with programmable pixel shading and an FM synthesiser, put them on an FPGA and wrote a demo for the machine. The idea is the demoscene's oldest wish turned around: design the hardware to make the demo possible.

- Source: pouet, *Parallelogram* by lft (Linus Akesson), https://www.pouet.net/prod.php?which=59100 (2012), scooper22: "Last year I was already hoping and speculating when Linus would show up with his own demo platform on an FPGA. Well this year he did!! ... I can not imagine how many hours of work you spend on developing your own building blocks like the CPU, Blitter (with pixel shader support) and the FM-synthesizer."
- Why not then: one author, one board, no second implementation, so the "platform" is a single bitstream and the demo cannot be a target for anyone else.
- What changed: open toolchains from RTL to bitstream and to open PDK silicon; proof-carrying hardware description; multi-project wafer runs that an individual can book.
- A real crack, specific to this owner: `obend` already lowers a Lean language to RTL and bitstreams and `qsag-chip` is a tapeout in progress, so the object is a complete fantasy computer whose ISA, video and audio chips are Lean definitions, with (a) the FPGA bitstream, (b) a cycle-exact software emulator extracted from the same definitions, and (c) a 4k intro for it whose every frame is a theorem about the definitions. Two independent artefacts from one source that agree on every pixel is the check.
- What it opens: a compo category where entries come with proofs; a teaching machine whose whole stack fits in one head and one repository; a retro platform that cannot have emulator bugs because the emulator is the specification.

### 45. Bytebeat as a search space with an ear

One C expression in `t`, cast to 8 bits and sent to the sound card, is a piece of music. The thread that started it is 35 pages long and still alive; people post formulas found by hand.

- Source: pouet BBS, "Experimental music from very short C programs", https://www.pouet.net/topic.php?which=8357 (opened 2011; the archived page is the newest, 2026). Troc8, 2026-07-10: "The 42 Melody using tan function! tan(t*(42&t>>10)/80.8)". juanp32, 2026-06-20, posting ten: "i have a whole list of these! i made all of em".
- Why not then: the space of 20 to 60 character expressions is astronomically large and almost all of it is noise or silence; the only fitness function was a person with headphones.
- What changed: audio embedding models give a usable prior for "sounds like music, has structure at several time scales"; expression enumeration with observational-equivalence pruning (the same trick as program synthesis) collapses the space by orders of magnitude; GPUs evaluate a formula for a minute of audio in microseconds.
- A real crack: an exhaustive atlas of all bytebeat expressions up to N tokens, quotiented by the equality of their output streams, with each class characterised (period, spectrum, self-similarity), and an inverse: given thirty seconds of audio, the shortest expression that reproduces it within a stated bound. The machine checks equality of streams exactly; it is integer arithmetic.
- What it opens: a concrete laboratory for algorithmic information theory with a perceptual side; music formats measured in bytes; a path to the same atlas for one-line shaders and one-line cellular automata.

### 46. Ultima Online's virtual ecology

In 1997 Origin built an MMO in which every creature and resource had needs and sought them: rabbits ate grass, wolves ate rabbits, dragons came down to the towns when the deer were gone. It was switched off within weeks of launch.

- Source: reddit r/X4Foundations, comment eev8m8l (2019-01-24), quoting the 1997 preview: "If the rabbit population suddenly drops (because some gung-ho adventurer was trying out his new mace) then wolves may have to find different food sources – say, deer." And r/MMORPG f2awwyx (2019-10-03), quoting Raph Koster to GameDaily: "You might remember the famous 'dragon example' from UO, where we had creatures that had little simulated lives ... Back then, we couldn't afford to keep it running". A 2026 comment (r/ultimaonline okbzoqr) from someone reconstructing it: "this doesn't implement the full resource/production system, because of the lack of precise data."
- Why not then: per-creature goal evaluation was too expensive for 1997 servers, and thousands of players are an apex predator that no closed food web was tuned for; everything was dead before the dynamics could be seen.
- What changed: millions of agents with needs run on one GPU; population dynamics with harvesting is a studied control problem; and Koster's three design posts on the resource system are a specification.
- A real crack: the UO resource system implemented as written (every object a bag of abstract resources with production, consumption and desire rules), run at the scale of a continent with simulated players as harvesters, and a proof or a counterexample for the question the designers could not answer: for which harvest pressures does the web have a non-extinct attractor. The object is a server whose world stays alive under a million greedy clients, and a phase diagram.
- What it opens: persistent worlds with real scarcity and real recovery; a testbed for commons governance with actual people in it; ecology as a shared substrate for the other dead ideas in this list (find 47, find 50).

### 47. Subversion: a city generated down to the wiring

Introversion spent six years on a heist game in a procedurally generated city in which every building had floor plans, lifts, cameras, locks and electrical circuits that the player could cut. They never found the game and shelved it in 2011.

- Source: reddit r/Games c6pmn3c (2012-10-21): "Subversion turned into this monumental project but even with all the technical features (procedural city generation, buildings simulated down to electrical wiring, etc) they couldn't find any actual *gameplay* to take advantage of it." r/InternetIsBeautiful d05kkwk (2016-02-19): "They got to the point where they had security cameras and elevators being generated in the buildings when they realized they had no idea where they were going". r/Games ib79wl8 (2022) names the unsolved generation problem: "attempting to solve the 'toilets in stairwells' problem."
- Why not then: generators produced buildings that looked right and were not functionally right (no guarantee a floor is reachable, a circuit closed, a vault guarded), so every heist needed hand repair; and a generated security system has no author who knows its hole.
- What changed: constraint solvers and model checkers can generate under functional invariants and can also find the hole. A building is a transition system; a heist is a counterexample trace.
- A real crack: a generator that emits a city block as a formal model (topology, sensors, power, guard schedules) with a certificate that each site satisfies its building code, and a planner that proves, per site, the minimum set of capabilities a crew needs to reach the vault unseen. The game is then the gap between what the checker knows and what the player can see. The machine check is the model checker's verdict on every generated site: secure against k tools, breakable with k+1.
- What it opens: generated worlds whose puzzles are guaranteed solvable and guaranteed hard; the same engine as a physical-security analysis tool for real floor plans; immersive sims without level designers.

### 48. 0x10c: a game whose computers are computers

Notch's unfinished space game put a fully specified 16-bit CPU, the DCPU-16, inside every ship. Within weeks of the spec there were dozens of assemblers, C compilers and operating systems. The game was cancelled in 2013; the idea that in-world machines should be real machines outlived it.

- Source: reddit r/0x10c c7cnind (2012-12-07), quoting the developer: "DCPU emulation will be done in separate threads on the server ... 100 DCPU at 100.2205734910768 khz, 15.49092783963964% cpu use". r/programming dp7p43q (2017-11-01), on fantasy consoles that came after: "I'd like to see foundations. An *actual* fictional CPU, with compilers and tools. Ideally something that could reasonably be implemented on an FPGA."
- Why not then: one server thread per few hundred CPUs at 100 kHz does not make a universe; untrusted player code on a shared server is a denial-of-service and cheating problem; and the designer could not find the game around the computer.
- What changed: a GPU steps millions of small cores per frame; a succinct proof of execution lets a player run their ship's computer on their own machine and send the server a proof instead of the work; and a formally specified core has no emulator disagreements for players to exploit.
- A real crack: a persistent world in which every ship, door and missile is driven by a small specified core, players' programs run client-side, and the server verifies STARK receipts of each core's trace (this owner has the pieces: recursive proof experience and an RTL path, so the same core can also be a physical cartridge). The object is a universe of a million running computers on one box; the check is that a forged trace never verifies and that the emulator, the prover's VM and the FPGA core agree bit for bit.
- What it opens: programming as the primary verb of a multiplayer game without trust in clients; in-world hardware that players can tape out; a population of adversarial users stress-testing a proved ISA.

Addendum to find 46, a second source on why "living ecosystem" games still cheat: reddit r/rainworld eerqkl1 (2019-01-23), on Rain World, whose TIGSource devlog (forums.tigsource.com topic 25183) sold the idea of a world indifferent to the player: "Every creatures are loaded in region-wide, but they are frozen until you enter their room. ... If lineage got triggered by offscreen deaths there'd be soon nothing but red lizards due to lack of variations". The offscreen world is still the unsolved part.

### 49. A Tale in the Desert: a legislature whose acts are compiled into the world

An MMO (2003 onward) with no combat, in which players draft laws, petition, vote, and the developers then hand-code the passed law into the running server. The game's physics is amended by its citizens.

- Source: reddit r/Games cn7a130 (2014-12-28): "they allow the players to create, vote for and enact "Laws" which are then coded into the game, and they can update the game and servers while they're live. There's rules regarding the laws, though, after one dude got a pony." r/Games c42kefq (2012-03-19): "Players can democratically pass laws that (if feasible) are then coded into the game."
- Why not then: every law went through one programmer's reading of a paragraph of English, so the legislature was limited by a human compiler, by "if feasible", and by the fear of a law that breaks the world (the pony).
- What changed: a law can be written in a small typed language whose terms are the world's own state and transitions; a checker can decide before the vote whether the amendment preserves the constitution's invariants; hot code upgrade behind a fixed checker is a solved shape (this owner's `svenvs` does exactly that for a compiler: new code is admitted only if a frozen checker accepts its certificate).
- A real crack: a persistent world whose rule set is a term in a proof assistant, with a constitutional core of invariants (conservation of goods, no entity gains admin power, liveness of the amendment process itself), and an amendment pipeline: players draft in constrained language, the system elaborates to a rule patch plus a proof that the invariants survive, a vote admits it, the server swaps it in live. The machine check is the kernel accepting the invariant proof for every enacted patch; a law that hands one dude a pony either typechecks against the constitution or is rejected with the violated clause named.
- What it opens: Nomic as an engineering discipline; on-chain governance where upgrades are proved safe against a stated constitution instead of trusted to a multisig; a laboratory for real constitutional design with thousands of motivated adversaries.

### 50. Worlds with exactly one copy, and games addressed to the year 4000

Jason Rohrer made two objects in 2011 and 2013: a world on a USB stick that each person may play once, until death, and must then pass on; and a board game no one has played, machined in titanium and buried in the Nevada desert for a finder millennia from now. The Boatmurdered succession fortress (one ruler per game-year, the save file handed on) is the folk version.

- Source: reddit r/todayilearned c8u298p (2013-03-12), quoting the Chain World rules: "He plays until his character dies. Following the character's death, the player must immediately save, quit to the main menu, and leave the game. ... The player can never play again and must pass the drive on to the next player." r/Nebula kwjbr74 (2024-03-25) on A Game for Someone: "it was built to be as durable as possible so that if someone a hundred or a thousand years from now happens to dig it up, they could learn the rules and play it themselves." LP Archive, Boatmurdered intro (https://lparchive.org/Dwarf-Fortress-Boatmurdered/Introduction/): "Each ruler was given a single year of gametime in which to manage the fortress, then they gave the reigns over to the next player in line."
- Why not then: Chain World's uniqueness rested on an honour system and a physical stick; it was auctioned and lost within weeks. A Game for Someone's rules are legible only if the finder can read a diagram.
- What changed: uniqueness and one-shot access are now enforceable cryptographically (a world state that can be advanced only by the current keyholder, a key that is provably destroyed on death, a successor chosen by the predecessor); and "an artefact a stranger can boot with no context" is a real design problem that formal semantics addresses: a self-describing machine whose specification is carved next to its program.
- A real crack: (a) a single canonical world with a proved one-life, one-holder rule: each tenure is a succinct proof of valid play from inherited state to death, and the chain of proofs is the world's history; (b) a time-capsule computer: a minimal specified machine, its semantics stated in a few pages of mathematics an intelligent reader could reconstruct, a program in it, and a mechanised proof that the pages define the machine uniquely. The machine check for (a) is verification of the tenure chain; for (b), an independent implementation written only from the pages runs the capsule program bit-identically.
- What it opens: inheritable worlds with real loss; long-term archives that carry their own interpreter with a proof of sufficiency; a serious answer to how to write to readers who share nothing with you.

### 51. Miegakure, and the playable geometry nobody finishes

A puzzle game in four spatial dimensions, in development since 2009, in which the player sees a 3D slice and swaps which three axes are visible. Its author published the mathematics along the way (4D meshes of tetrahedra, 4D rigid-body dynamics) and the game is still unreleased.

- Source: reddit r/todayilearned l5305ju (2024-05-21): "the original one miegakure, has been in development for 15 years, but he explained how to do 4d graphics, physics calculations etc." r/truegaming ghtuhmr (2021-01-02): "Miegakure only has translational shifts in 4d ... But rotations in 4d are so mind-bending that players would find it hard to make any sensible decisions." r/gamedev hjwaz93 (2021-11-09) on the representation: "making shapes out of tetrahedrons with each vertex having a 4D position the same way we make 3D meshes out of triangles".
- Why not then: one author; every tool (modeller, collision, level editor, renderer) had to be invented in 4D; and level design by human intuition in a space humans have no intuition for is the slow step.
- What changed: geometric algebra gives dimension-agnostic kernels for rotation, collision and dynamics that can be proved correct once for all n; puzzle levels in an unintuitive space are exactly what search and solvers design well; and GPUs slice tetrahedral meshes trivially.
- A real crack: a dimension-polymorphic geometry and physics kernel (mesh, CSG, contact, rigid and soft dynamics in n dimensions, proved for all n in a proof assistant), and on it a generator of puzzles that are solvable only by using the extra dimension: for each generated level a certificate that it has a solution in n dimensions and none in n-1. The game is 4D with full rotation; the same kernel does 5D, hyperbolic and spherical spaces by changing a parameter. The machine check is the pair of certificates per level.
- What it opens: a trainer for human spatial intuition in spaces we cannot visit, with measured transfer; simulation in configuration spaces (robot arms, molecules) treated as first-class places a person can walk around in; a formal library of n-dimensional computational geometry, which does not exist.

### 52. Limit Theory: one person's whole procedural universe, and the missing source

A space game (Kickstarter 2012) in which everything, ships, stations, factions, an economy with AI traders, missions as jobs emitted by the economy, was to be generated. Its author worked alone for six years, burned out, and released code in 2018.

- Source: reddit r/IrelandGaming lso0sjm (2024-10-19): "everything is procedural and quests are engineered as jobs towards other factions (versus mine x ore and come back, repeat). ... unfortunately when he burnt himself out (mental breakdown), when he released the code as open source, it didn't include the versions from his vids." r/NoMansSkyTheGame cv6rmuz (2015-09-19): "delayed for half a year because ONE GUY DOING EVERYTHING".
- Why not then: the design needs a closed, stable agent economy before any content exists, because every mission, price and war is a by-product of it; one unstable loop and the universe is empty or flooded. The author rewrote the engine several times chasing performance for that many agents.
- What changed: agent economies of millions of actors run on a GPU; mechanism design and mean-field theory say which market rules have equilibria; swarms can do the breadth (ship generators, UI, tooling) that killed a solo developer.
- A real crack: the economy first, as a specified dynamical system: firms, haulers, pirates and navies as agents with budgets, every job in the game a contract some agent actually posted, and a proved conservation law (no good or credit appears from nowhere) plus measured stationarity over simulated centuries. Then the galaxy grows around it. The machine check is the ledger: every credit and tonne in a ten-thousand-system universe accounted for at every tick, and price series that neither explode nor freeze.
- What it opens: quest content as an emergent property instead of authored text; a testbed for monetary and trade policy with closed accounting; the economic substrate that find 46, find 48 and find 49 all assume and none had.

### 53. Storytron, Versu, Facade: drama as a physics

Three attempts, 1991 to 2014, at a simulation in which characters have beliefs, relationships and social norms, and story is what happens when you perturb them. Crawford's Erasmatron/Storytron ran for two decades; Versu (Evans and Short) was shut by its owner the year it shipped; Facade (2005) is still the reference point.

- Source: reddit r/truegaming cauifxr (2013-07-02): "A story engine would be *incredibly* hard to put together. Chris Crawford has been working on it for at least two decades, and continues to be stymied by the complexity." r/artificial gzh5yy4 (2021-05-26), from a researcher in the field: "Facade remains, to this day, probably the most complete AI interactive narrative game of significant scope." r/Games cfrfbcs (2014-03-01): "he could not get investors for his prototype Erasmatron *text-based storytelling* engine unless he put in some 3D modelled faces".
- Why not then: authoring. Every verb needed hand-written reaction rules for every personality, the author burden grew as verbs times traits times relationships, and surface text was templated and wooden. Versu's exclusion-logic core (Praxis) was sound and nobody could write enough practices for it.
- What changed: language models write surface text and can draft practices; what they cannot do is keep a world consistent, and that is exactly what a formal social-state kernel does. The split that was impossible in 2005 (logic holds truth, a generator holds voice) is now natural.
- A real crack: a social physics kernel in the Versu mould: a deontic and epistemic logic of practices (who may, must, expects, believes) with a decidable consistency check, a library of several thousand practices written by swarm and admitted only if they typecheck against the kernel, and a language model confined to rendering kernel-approved acts as prose. The object is a long-form drama (a Regency house, a ship's crew, a soviet institute) that runs for a hundred hours without a character knowing what they could not know. The machine check is the kernel's: every uttered line is the rendering of a licensed act in a consistent state.
- What it opens: characters with guaranteed epistemic integrity for every simulation in this catalogue; a formal semantics of social norms usable outside games (protocol design, institutional modelling).

### 54. The canon as a constraint system: one man reads every Warhammer novel for the numbers

On stardestroyer.net a poster worked through hundreds of novels and rulebooks page by page, extracting every statement with a physical consequence and deriving energies, speeds and populations, noting where books contradict each other. Others did the same for Weber's Honorverse. It is a hand-built knowledge base of a fictional physics, with the derivations shown.

- Source: forums.posts `phpbb_bbs_stardestroyer_net::p3772910`, Connor MacLeod, 2013-04-27: "If we figure a 20 gram bullet with about 10-12 grams of explosive in it, and roughly torso blown apart (call it 500 kj) you'd maybe be talking 40-50 MJ per kg at least, which is at least an order of magnitude better than modern explosives." And `::p3760334`, 2013-03-04: "We can therefore conclude that (within an order of magnitude) the transport's warp speed was easily a good 40-50 thousand c." Posts run to 10,000 words each (word_count 9,400 to 10,166 on a dozen of them).
- Why not then: it is thousands of hours of one reader's labour per setting, the derivations are prose, and nobody can ask the corpus "what is the tightest interval on lasgun energy consistent with all 300 books, and which passages would have to be discarded to make it non-empty".
- What changed: extraction of quantitative claims from text is routine for language models; interval constraint solving and unsat-core extraction turn "the canon contradicts itself" into a computed minimal set of conflicting passages.
- A real crack: a system that ingests a large fictional corpus and produces a typed physical model of the setting: every quantity an interval, every interval justified by cited passages through explicit dimensional derivations, and for every inconsistency the minimal conflicting set. Then the inverse: a consistency checker for authors, which reads a new chapter and reports which established facts it breaks. The machine check is dimensional and interval soundness of each derivation, in a kernel.
- What it opens: the same engine on non-fiction corpora where the stakes are real: a field's literature as a constraint system whose unsat cores are the open controversies; engineering requirements documents; historical chronologies.

### 55. Plan quests: forum civilisations run on a game master's private spreadsheet

On Sufficient Velocity and SpaceBattles, hundreds of readers jointly govern a polity turn by turn (a dwarf hold, a planetary governorship, a Taurian republic) by writing and voting on plans, while one author runs the hidden simulation in spreadsheets and dice. Some have run for years and millions of words.

- Source: crawl, forums.sufficientvelocity.com. The Runelord quest (https://forums.sufficientvelocity.com/threads/rhunrikki-strollar-warhammer-fantasy-golden-age-dwarf-runelord-quest.63581/): "A friendly reminder to new questers to read the Informational threadmarks and FAQ specifically before asking a question", followed by a link titled "Here is the Detailed Rune List" to a spreadsheet. The Long Night (https://forums.sufficientvelocity.com/threads/the-long-night-part-three-bonfire-at-dawn-45k.136055/) lists a "Military Mechanics Datasheet" and a "Naval Mechanics Datasheet"; the site's quest index carries "spreadsheets" as a tag, and threadmarks in another quest are reader posts titled "Stats with multipliers" and "Spreadsheet Overdrive".
- Why not then: the rule engine lives in one person's head and sheets; players reverse-engineer it from outcomes; nobody can verify that a bad roll was a roll; when the author burns out the world dies with the sheets.
- What changed: commitments and zero-knowledge proofs let a referee keep state hidden and still prove each turn was computed by the committed rules from the committed state with fair randomness; the rule engines themselves are small enough to specify.
- A real crack: a referee machine for hidden-information collective play: the author writes the simulation as a program, commits to it and to the hidden state, and each turn publishes the visible outcome with a proof of correct execution and of unbiased dice; voters' plans are parsed into the program's input type. If the author leaves, a threshold of trustees can continue the same world without learning its secrets. The machine check is proof verification per turn.
- What it opens: honest hidden-state games at any scale (diplomacy, megagames, sealed-bid anything); provable game mastering as a service; a public record of how crowds govern under uncertainty that is clean enough to study.

### 56. YADS: the exact calculus of roguelike combat, scheduled for "version vaporware"

A RogueBasin entry describes a tool that computes, as exact matrices, the outcome distribution of a duel under a roguelike's combat rules, intended to cover Angband and Crawl. It stopped at the core calculator.

- Source: crawl, https://roguebasin.com/index.php/YADS: "Not a roguelike; rather, a tool for building intuition about roguelike combat systems. The core calculator is known-good (assuming that raw matrix output is legible), but helper modules are needed. Support for the following is scheduled for version vaporware: Angband SVN, Crawl".
- Why not then: each game's rules exist only as C source with decades of special cases; transcribing them into a Markov model by hand is the "helper modules" that never came.
- What changed: the rules can be lifted from the source mechanically (symbolic execution of the combat and monster code), and probabilistic model checkers handle the resulting chains exactly; whole-game analysis of NetHack and Crawl as Markov decision processes is within reach of abstraction plus GPU value iteration.
- A real crack: a verified semantic model of one complete classic roguelike (NetHack 3.6 is frozen and public), extracted from its C, on which a machine computes exact answers: the true death probability of a given character on a given level, the optimal policy for bounded subgames, and a proof of the long-standing folk claims (which starts are winnable with probability one under perfect play). The check is agreement between the model and the real binary on millions of seeded runs, then the model checker's certificates.
- What it opens: balance as a computed property for any rules-heavy game; the same lift-the-rules-from-legacy-C pipeline is hostile legacy interop in miniature; exact reference values for learning agents that today are only compared to each other.

### 57. Space Station 13: the simulation where "it should never happen" always does

A multiplayer station simulator (2003, BYOND engine) with gas mixing, chemistry, power, genetics, surgery and a hundred jobs, kept alive by forks of a codebase nobody fully understands. Its fame is the interactions the authors never considered.

- Source: crawl, forums.somethingawful.com. Thread title (threadid=3815807, 194 pages): "Space Station 13: there's basically no checks for it because it should never happen". The Griefing Thread (threadid=3764286): "there's another life-creating mad scientist chemistry recipe in Space Station 13. It's extremely hard to discover and make, but it has the effect of imbuing any object it touches with life. This creates, for instance, a Living Crowbar that floats around and attacks people. At some point a Chef got the brilliant (terrible) idea to combine the living object recipe with fractal cooking."
- Why not then: every subsystem was written by a different volunteer against global mutable state; remake attempts (there have been many) die reproducing twenty years of accreted behaviour on a new engine.
- What changed: a swarm can read the whole DM codebase; the right architecture for unanticipated interaction is known (every object a bundle of typed capabilities and conserved quantities, every interaction a morphism that must conserve them), and it can be enforced by a type system instead of by review.
- A real crack: a station simulator whose substances, machines and organisms are terms in a small calculus with conservation laws (mass, charge, energy, identity), so that any two things can be combined and the result is always defined and always lawful: the Living Crowbar and the recursive sandwich are theorems of the calculus, the server crash is not. Atmospherics and reactions run as GPU kernels. The machine check is totality and conservation proved for the interaction calculus, and a fuzzer that composes random pairs for a week without an undefined state.
- What it opens: emergent-interaction games without the bug surface; a pedagogical chemistry and thermodynamics that is wrong only where it says it is; the object model that the "inhabited world" projects need and usually fake.

### 58. Leaderboards that take the program, and the proof that a record is optimal

SpaceChem (2011) and its successors rank players by the cycles, symbols and reactors of their solution, and the server re-runs the submitted machine. Records have stood for a decade. Nobody knows which are optimal.

- Source: crawl, LP Archive, SpaceChem 2012 Tournament (https://lparchive.org/SpaceChem-2012-Tournament/Update%2001/): "What makes it great is that while everyone has the same goal in a mission, there are countless ways of actually solving it. Competition is encouraged with online leaderboards that take your solution instead of your results and calculates things itself."
- Why not then: the solution space of a two-waldo reactor is enormous and the community explores it by hand and by folklore; a lower bound needs an argument, not a search.
- What changed: the puzzle machines are tiny formal systems, ideal for bounded model checking and for proofs of lower bounds by invariant; the superoptimisation tooling of find 39 applies unchanged.
- A real crack: formal semantics for the SpaceChem, Opus Magnum and TIS-100 machines; for each published puzzle, either a certificate that the standing record is optimal in its metric or a better solution. The machine check is the game's own simulator accepting the new solution, and a kernel accepting the lower-bound proof.
- What it opens: a public corpus of small optimal-program theorems; a gentle on-ramp where a player's ingenuity is met by a proof; tooling that carries directly to real layout problems (PCB, FPGA placement) which these games caricature.

### 59. Ultima Ratio Regum: generated civilisations whose culture is a clue

A roguelike in development since 2011 that generates nations, religions, heraldry, architecture, dialects and histories, with no combat: the play is to solve a mystery whose clues are distributed through the generated culture itself.

- Source: reddit r/roguelikes nyvh27l (2026-01-10), the author: "My 15-years-and-counting project Ultima Ratio Regum has a similar _world_ although possibly not the gameplay you're after if you're combat-focused. I'm going much more into procedurally-generated mysteries, riddles, cryptic puzzles, and things of this sort." r/roguelikes g9pjmq9 (2020-10-23): "Whole world gem thing with cultures, races, religions, trade, economics, history, culture... crazy deep. And for a very long time unfinished and in alpha."
- Why not then: generating culture is breadth work (every altar, coin, book cover and idiom needs a generator), and generating a riddle that is fair requires knowing what a player can infer from what they have seen, which the generator had no model of.
- What changed: breadth is what swarms are for; fairness of a clue is an epistemic-logic statement that can be checked: the solution is entailed by the set of observations available on some reachable path and by no smaller set.
- A real crack: a culture generator in which every surface detail (a banner's colours, a dialect's vowel shift, a burial custom) is derived from a causal history, and a mystery generator that plants a question whose answer is provably deducible from observable artefacts and provably not guessable without them. The machine check is the entailment certificate for each generated mystery.
- What it opens: archaeology and historical inference as play, with ground truth; a generator of training worlds for abductive reasoning; the culture layer that every other world simulator here lacks.

### 60. Thrive, and the Spore that was shown in 2005

At GDC 2005 Will Wright showed a game that went from a cell to a galactic civilisation with procedural creatures, animation and ecosystems. What shipped in 2008 had the editors and little of the simulation. An open-source project started by disappointed teenagers has been building the real thing since 2009 and is in its second stage of seven.

- Source: reddit r/Spore hij2lfi (2021-10-29), quoting the engineer of Spore's effects system: "it was responsible for 70% of the original GDC 2005 Spore demo. (Thereby unfortunately fooling a lot of people into thinking the game had already been developed.)" r/todayilearned ffr8pj8 (2020-01-27) on Thrive: "it is made by a bunch of people in their free time and with a snails pace ... maybe we can play the final version before we die!" r/Spore p6tyk9y (2026-08-30), the Thrive team: "the Multicellular Stage is now about 60% completed."
- Why not then: each stage is a different simulator (chemistry, development, biomechanics, ecology, society) and the transitions between them have no theory: what in a cell colony determines the body plan, what in a body determines a culture. Spore cut the links and kept the costumes.
- What changed: differentiable and GPU simulation at every one of those levels exists separately; the missing piece is the same abstraction-and-refinement discipline between scales that the Dwarf Fortress time problem needs.
- A real crack: one continuous lineage simulated across scales: metabolic networks evolving under a real artificial chemistry, multicellular development by a gene-regulatory program, bodies whose locomotion is physically simulated and evolved, populations in an ecosystem with those bodies, with a stated and checked coarse-graining map between each adjacent pair of levels (what a population-level trait is as a function of the body level, and so on down). The machine check is commutation of those maps on sampled trajectories, and conservation of energy and matter at every level.
- What it opens: an evolution sandbox that is honest at every zoom; a concrete multi-scale modelling method that biology itself wants; the game millions of people thought they were promised twenty years ago.

---

## Part V. Orion's Arm, sci.nanotech, extropians, SL4, Atomic Rockets

### 61. Nano@Home: the catalogue of atomically exact machine parts that nobody finished

A distributed search for a standard library of diamondoid machine parts (beams, bearings, hinged arms, screws),
each with a data sheet: stiffness, operating temperature, corrosion resistance, lifetime under radiation damage.
Robert Bradbury proposed it in 2000 as the dry-nanotech sibling of Folding@Home.

- Source: `sci.nanotech`, Scott T. Jensen relaying Robert Bradbury, "Further explanations from Nano@home's
  creator", 2000-12-14, message key `sci.nanotech::t3i2ira5ot5n09@corp.supernews.com`
  (archive.org `usenet-sci/sci.nanotech.mbox.zip#7553`). "What Nano@Home is doing is trying to create a
  "library" of parts that allow people designing more complex machinery to be able to select from "known" part
  designs that meet their production requirements." And: "let the computer semi-randomly assemble atoms and test
  the result for fulfillment of the criteria of the specified part."
- Same seam, eight years earlier: Thomas McKendree, "A Standard Model of When Nanotechnology Might Be Developed",
  `sci.nanotech`, 1992-10-29, lists "Mechanochemical Design Software, Nanomechanical Component Library" as the
  two software prerequisites of an assembler; and the 1991 Foresight review reposted by the moderator
  (`sci.nanotech`, 1991-04-20, "Update 11: Chem3D Review") records Roger Gregory's prediction that desktop
  modelling "would enable widespread participation in nanomechanical design on a serious-hobby basis, years
  before advances in positional synthesis enable the designs to be built".
- Why it did not happen: it needed mechanical engineers, synthetic chemists and three kinds of programmer at once
  (Bradbury lists them in the post), force fields that could be trusted for strained sp3 carbon, and a heuristic
  for "is this a bearing" that nobody could write down. The hobbyists produced about a dozen hand-built parts
  (Drexler and Merkle's bearings and planetary gear) and stopped.
- What changed: machine-learned interatomic potentials at near-DFT accuracy that run on one GPU; generative
  search over atomic structures; agents that can read a mechanical engineering handbook and state what a part
  must do.
- A crack: a parts catalogue of some tens of thousands of entries, each a structure file, a stated mechanical
  function (which degrees of freedom are free, which are stiff, by how much), and a molecular-dynamics record at
  300 K showing it. A part is in the catalogue when a simulation that the catalogue did not author reproduces
  the data sheet and the structure survives a DFT relaxation. The first hard problem is the one Bradbury named:
  writing "bearing", "hinge", "ratchet" as predicates over a trajectory.
- Opens: assemblies. Once parts have data sheets, a mechanism is a graph of parts and its behaviour can be bounded
  compositionally, which is the step from molecular modelling to molecular engineering. It also gives the
  mechanosynthesis people a target list that is more than twelve items long.

### 62. Active cells and the Overtool: a universal assembler reached from the top down

Forrest Bishop's programme: build a space-filling cubic robot ("active cell") that can slide along its
neighbours, use an aggregate of them as a factory that builds the next generation at a smaller scale, and
repeat down to the nanometre. The aggregate is also a shape-changing material and, in his Starseed note, a
microgram interstellar probe of several million cells that rewires itself in flight.

- Source: Forrest Bishop, "A tpo down approach to a universal assembler" [sic], `sci.nanotech`, 1996-01-27,
  key `sci.nanotech::4ee5b5$mf5@foglet.rutgers.edu`. "This procedure (if possible) may take thousands of people
  many years to accomplish, or it just might be done by a dedicated team with the right equipment in a very
  short period. Much of the developed techniques and software can be reused at the next level down."
  Companion posts: "Active Mesostructures" (1995-12-11, "A general solution for transforming a large aggregate
  of cells from one arbitrary configuration to another is outlined") and "The Starseed/Launcher" (1996-05-06).
- Why it did not happen: one person, a patent application and a web page. The reconfiguration planner for an
  arbitrary aggregate was "outlined", never written; the generation-to-generation shrink was argued, never
  designed past the first step.
- What changed: modular self-reconfiguring robots exist at centimetre scale (sliding cubes, M-Blocks, Kilobots);
  reconfiguration planning for sliding-cube lattices has complexity results; MEMS foundries are open to
  individuals; proof assistants can carry an induction over generations.
- A crack: two objects. First, the reconfiguration theorem for Bishop's cell (complementary faces, slide without
  detaching): any connected aggregate to any other of equal size, with a certified plan and a bound on moves,
  mechanised. Second, the shrink step as a design: a generation-N aggregate that provably holds, positions and
  joins every component of a generation-N+1 cell at a stated scale ratio, with the tolerance stack worked out.
  A machine tells you it works when the plan checker accepts the assembly sequence in a rigid-body simulator
  with contact and the tolerances close.
- Opens: programmable matter with a correctness story; a design route to small machines that does not wait for
  mechanosynthesis; the probe-that-is-its-own-antenna as a worked spacecraft.

### 63. Utility Fog as written in 1989, before it was a metaphor

J. Storrs Hall's original post describes a specific machine: an air-filling lattice of arm-linking robots that
goes rigid on impact, renders any object "at a level too fine for human senses to detect", and carries the
user's computer as "some space-time-slice of the dynamic network".

- Source: "Utility Fog", `sci.nanotech`, 1989-08-18, key
  `sci.nanotech::Aug.17.20.53.42.1989.24513@athos.rutgers.edu`. "Suppose you have your car filled with
  molecular-sized robots, floating around in the air. *Lots* of them. Now when an accident occurs, they need
  only reach out and grab the assembler/robot next to them, forming a 3-dimensional interlocking structure."
  And: "Indeed, why build a house in the first place? Just have the gadgets hold hands in the places the walls
  are supposed to be."
- Why it did not happen: no foglet. But the part nobody attempted needs no foglet: the distributed control
  problem. A trillion twelve-armed nodes with local sensing must agree, inside a crash pulse, on a load path;
  must render a commanded shape and stiffness field; must route power and data through a lattice whose topology
  changes every millisecond.
- What changed: GPU simulation of 10^8 to 10^9 lattice nodes with contact is routine; distributed algorithms over
  dynamic graphs have a mature theory; metamaterial lattices with switchable links are being printed.
- A crack: Fog as a real distributed system running on a simulated substrate. The object is the foglet's local
  program plus a mechanised proof of a few global properties (a commanded rigid region carries a stated load
  within a stated time of the command; no arm is asked to exceed its strength; the lattice never partitions a
  breathing volume), and a 10^8-node simulation in which a dummy hits a wall at 45 m/s and the decelerations at
  the head stay under a number. Then the same program on a few thousand centimetre-scale units with
  electropermanent latches.
- Opens: the control stack for any programmable-matter hardware that arrives; haptics for real; a spec language
  for materials whose constitutive law is software.

### 64. molCAM: Leitl's wafer-scale cellular automaton machine

Eugene Leitl argued through the 1990s that the right computer is a three-dimensional cellular automaton built
without die boundaries, self-healing around defects, with molecular circuitry laid down by self-assembly, and
that physics simulation should be recast as integer lattice dynamics to run on it.

- Source: Eugene Leitl, "molCAM/quantum dot array", `sci.nanotech`, 1996-06-04, key
  `sci.nanotech::4p1bit$n2@foglet.rutgers.edu`, titled in the body "A Short Discussion of Concepts Relevant to
  the Molecular Cellular Automata Machine (molCAM), a Close Cousin to the Quantum Dot Array Computer". From his
  1997-03-24 follow-up (`sci.nanotech::5h7lhn$i7n@foglet.rutgers.edu`): "The best way to utilize current high
  integration densities ... would be to abandon die boundaries, and to use "self-healing", evolving circuitry
  (EHW) on the entire wafer surface." And from "protein folding / scientific simulation with CAs" (1995-08-19):
  "Both the time (steps/increments) and space (coordinates) have to be _quantized_, space even more roughly.
  This spells (scaled) integers instead of floats."
- Why it did not happen: Margolus and Toffoli's CAM-8 was the only hardware and it was a research rack; the
  industry went to GPUs; nobody wrote the compiler from a physical model to a CA rule with an error bound.
- What changed: wafer-scale integration shipped commercially; FPGAs hold millions of identical cells; lattice
  Boltzmann and lattice-gas methods are standard; reversible and partitioning CA have a clean theory.
- A crack: the missing compiler and its target. A small language for local, integer, exactly conservative
  lattice dynamics; a proof that a given rule's coarse-grained behaviour converges to a stated PDE with an
  explicit error term; and a cell design replicated across a whole FPGA or a multi-project-wafer die with
  defect-avoiding routing built into the rule set, so that knocking out cells at random degrades capacity and
  not correctness. It works when the same rule gives bit-identical state on the cell array and in software, and
  the array keeps computing after cells are disabled.
- Opens: physics engines that are exact in their conserved quantities by construction; a hardware style whose
  correctness argument is one cell plus one tiling lemma; Leitl's actual goal, simulation of molecules by
  machines built like molecules.

### 65. Flare: the language whose program state is a tree you can annotate

Flare was the Singularity Institute's 2001 language proposal: programs, data and ideally the running state are
all one extensible tree, every node can carry namespaced annotations with their own metadata, and the language
is built so a program can inspect and rewrite another program's live state. It got three overview documents and
a volunteer, then nothing.

- Source: Eliezer Yudkowsky, "PROJ: Flare", posted to extropians and SL4, 2001-07-17, keys
  `extropians::3B5334BD.C6BE1E4E@pobox.com`, `sl4::3B5334BD.C6BE1E4E@pobox.com`. "In Flare, the program, program
  data, and ideally the program state, are all represented as well-formed XML." And: "if you want to be the
  Larry Wall of Flare, or if you want to be in the running, please contact me." A 2001-09-24 SL4 post notes
  "There is a Flare team, but there is not yet an AI team."
- Why it did not happen: XML as the substrate, no funding, and the author's attention moved to the problem the
  language was for. Critics on the list said "that is Lisp"; the reply was that s-expressions are not
  extensible trees you can annotate without breaking the code that reads them.
- What changed: the idea that survived is "program state as first-class, annotated, persistent structure", which
  is now what debuggers with time travel, CRDT documents, e-graphs and proof-assistant environments each do in
  part. Nobody has done it as the semantics of one language.
- A crack: a small language whose operational semantics is rewriting on a persistent annotated tree, with the
  running continuation in the same tree; annotation channels that are provably non-interfering with the
  computation they decorate (a theorem: erasing any annotation namespace commutes with evaluation); and a
  reflective tower that can pause, transplant and resume a subcomputation. You know it works when a running
  program is serialised mid-call, edited as data by another program, and resumed, with the non-interference
  theorem covering the edit.
- Opens: Smalltalk-image liveness with a semantics; provenance that cannot be lost because it is carried in the
  state; agent harnesses where the transcript, the plan and the code are one inspectable object.

### 66. Muuh biochemistry: life at methane temperatures on solid catalytic surfaces

The Orion's Arm xenobiology group worked out a cell that cannot use polymers or bilayers because at its
temperature they are ices, and so runs its metabolism on microscopic solid surfaces that are locally melted and
resculpted, with acetylene as the energy carrier.

- Source: "Muuh Cellular Biology", Encyclopedia Galactica, text by Liam Jones, published 2024-09-29,
  https://www.orionsarm.com/eg-article/66f8deff93e69. "Nor are self-assembling bilayer membranes possible; the
  polar bonds involved are too strong, forming ices. Instead, Muuh biochemistry relies heavily on microscopic
  solid surfaces, portions of which can be briefly "melted" and re-sculpted using metabolic energy to provide
  useful catalytic sites." And: "Even if the methane solvent freezes, biochemical processes will simply pause."
- Why it did not happen: it is a worldbuilding article. Nobody has checked whether any reaction network of this
  kind closes: whether acetylene hydrogenation at 90 K on a re-sculptable surface can pay for the re-sculpting
  and copy the surface pattern.
- What changed: Titan chemistry is measured (Cassini, laboratory tholin work, the azotosome proposal of 2015);
  reaction-network enumeration with learned potentials makes cryogenic surface kinetics computable; autocatalytic
  set theory gives a definition of "closes".
- A crack: a computed proto-metabolism for Titan conditions. Enumerate reactions among the measured Titan
  inventory on candidate solid surfaces (water ice, nitrile ices, co-crystals), compute barriers, and search for
  a collectively autocatalytic set that includes a step which templates its own catalytic surface. The object is
  the network with its rate constants and a stochastic simulation that either grows or dies. It works if the set
  is closed, exergonic on acetylene plus hydrogen, and persists under the simulation's dilution.
- Opens: a concrete biosignature prediction for Dragonfly; the general tool, a searcher for self-sustaining
  chemistry under stated conditions, pointed next at ammonia-water, supercritical CO2, and sulphuric acid clouds.

### 67. Halogenic worlds: an ocean with hydrochloric acid and a chlorine atmosphere

A whole planetary class, designed with its geochemistry: water oceans carrying HCl, free chlorine in the air,
biota that emit Cl2 the way ours emit O2, and an account of why this never arises naturally and what happens to
356 seeded worlds over geological time.

- Source: "Halogenic Worlds", Encyclopedia Galactica, text by ProxCenBound, Antares, Andrew P. and Stephen
  Inniss, revised 2026-04-17, https://www.orionsarm.com/eg-article/48fe1a14962ff. "On an Earthlike planet, HCl
  and Cl2 are sequestered millions of times more readily than oxygen (O2); hence, even in the rare cases where
  organisms evolve to emit such molecules, they quickly react and cannot build up in the environment." And:
  "This is a common cause of mass extinction, although in some cases a few relict biota can adapt to the new
  conditions and in one case the biosphere evolved macrobiota anew."
- Why it did not happen: the article asserts a stability story (the crust must be pre-saturated, the biosphere
  must out-run sequestration) that needs a coupled geochemical and atmospheric model nobody on a volunteer wiki
  could run.
- What changed: open general circulation models for exoplanets (ExoPlaSim, ROCKE-3D), open aqueous geochemistry
  codes (PHREEQC, Reaktoro) with halide thermodynamics, photochemical kinetics networks that include chlorine
  because of ozone research.
- A crack: a planet you can run. Couple a GCM, a chlorine photochemistry network, an ocean speciation model and a
  crustal sink, and find the envelope of planets on which a Cl2 atmosphere persists for a billion years with
  and without a biological source. The object is the phase diagram and the time series: where the article's
  "mass extinction by sequestration" happens and how fast.
- Opens: a design tool for atmospheres as engineered objects; the same coupled model answers terraforming
  questions with numbers; a method for testing any proposed exotic biosphere against its own planet.

### 68. Machinecology: an ecology of machines with trophic levels, and a botworld that went feral

Orion's Arm treats self-replicating machinery as ecology: nanoscale "bacteria-analogs", machine autotrophs,
heterotrophs and decay organisms, mechmoss, synsects, with design information exchanged between components.
Whole "botworlds" (one is named Stanislaw) have mechospheres that evolved outside anyone's control.

- Source: "Machinecology", https://www.orionsarm.com/eg-article/46ae80459a0e7, and "Mechology, Mechosystem",
  https://www.orionsarm.com/eg-article/47aa8232b1c70. "The components of a machine ecology may include nanotech
  robotic bacteria-analogs and microscale and macroscale analogs to autotrophs, heterotrophs and decay
  organisms. In some cases such an ecology is capable of evolution by exchanging and self-modifying the design
  specifications of each independent component." From "Synsects" (Stephen Inniss, 2004-08-26,
  https://www.orionsarm.com/eg-article/48114cd37719c): "Evolved synsects play a prominent role in the mechosystem
  of the botworld Stanislaw, and these botforms show a number of novel designs and strategies."
- Why it did not happen: Lem imagined it (The Invincible), NASA's 1980 self-replicating lunar factory study costed
  one species of it, and artificial-life work kept the organisms and dropped the materials. Nobody has built an
  ecology in which replication is limited by mass, energy and part supply.
- What changed: enough compute to run physics-level worlds with millions of bodies; kinematic self-replication
  demonstrated in several lab systems; the bill of materials of real machines is data.
- A crack: a closed world with conservation laws (elements, energy, entropy export) in which machines are graphs
  of parts made from elements, every part must be fabricated by some machine from feedstock, and design files are
  heritable and mutable. Seed it with a minimal producer, a scavenger and a recycler and run. The object is the
  world plus the census. It works when the material cycle closes without an external source of parts and the
  census shows lineages no one wrote: parasites on fabrication, decomposers, armour.
- Opens: industrial ecology as an experimental science; the first honest estimate of what "closure" costs a
  self-replicating factory; a place to study containment of replicators that is not a thought experiment.

### 69. The Lightways and the Concord Ontology: a protocol stack for a network with year-long hops

OA specifies an interstellar laser network: membrane transceivers hundreds of kilometres across, frequencies
from ultraviolet to gamma depending on bandwidth, relays through polities that do not trust each other, and a
"Concord Ontology" so that a signal crosses three empires "without ever changing formats". The Known Net article
adds nodes that hold the whole net "fractally and holographically" and rebuild infrastructure with replicators.

- Source: "Lightways, The", text by Liam Jones, https://www.orionsarm.com/eg-article/5966168948bc9. "At this
  stage, the Lightways were less a cohesive system than a patchwork of laser emitters and receivers, using a
  wide variety of protocols, standards, and wavelengths. The Concord Ontology specified universal protocols, so
  a signal could be relayed from one empire, through another, to a third without ever changing formats." Also
  "Known Net, The", https://www.orionsarm.com/eg-article/4847348d6e46c: "exchanging packets of information over
  vast distances at the glacial speed of light, and sometimes even developing and evolving on its own."
- Why it did not happen: delay-tolerant networking was specified for minutes-to-hours (the Bundle Protocol); no
  one has designed for links where the round trip exceeds the lifetime of the software at either end, the peer
  has upgraded itself several times before your ack arrives, and the relay is an adversary with a civilisation's
  compute.
- What changed: post-quantum signatures and succinct proofs make "verify a message from a sender whose key
  material is decades stale" a design question with answers; formal protocol verification handles unbounded
  delay; self-describing formats with machine-checked decoders exist.
- A crack: write the stack. A physical layer budget (aperture, wavelength, pointing, photon-starved coding) for
  four light-years; a link layer with forward error correction sized for no retransmission; a bundle layer whose
  custody transfer is a signed, succinctly verifiable receipt; and the hard part, a versioning discipline in
  which every message carries a checkable interpreter for itself, so a receiver fifty years ahead or behind can
  still decode it. Mechanise the safety property: any message accepted was sent, under an adversarial relay and
  unbounded delay. Run it over a simulated ten-node stellar neighbourhood with realistic proper motion.
- Opens: archival formats that outlive their readers; deep-space DTN that is ready before the hardware; the
  METI/SETI question "what would a self-interpreting message look like" answered constructively. The owner's
  delay-tolerant log (`fn`) is the same problem at hour scale: its log-merge proofs are the custody layer's
  starting point.

### 70. Angelnets: a safety supervisor specified as a service catalogue

An angelnet is OA's all-pervasive supervision infrastructure: smart matter and utility fog plus every machine in
a region, run by a higher intelligence, which removes accidents and attacks "without restricting free will".
The articles break it into services and into two dials, capability and pervasiveness.

- Source: "Angelnet", https://www.orionsarm.com/eg-article/45f4886ae0d44. "An angelnet is any all-pervasive
  distributed processing supervision and safety infrastructure. They protect sapient populations or important
  local subsystems and other valued beings or objects by eliminating both accidents and deliberate attacks." And
  on the two dials: "a first toposophic angelnet of high pervasiveness may catch a problem that a low
  pervasiveness second toposophic angelnet might miss." Companion: "Angelnet Services",
  https://orionsarm.com/eg-article/4844a288b6799.
- Why it did not happen: it is godtech in the setting. But the sentence "without restricting free will" is a
  specification nobody has tried to write: a runtime monitor over a physical space that may veto any actuation,
  must never veto a harmless one, and must be explainable to the people inside it.
- What changed: runtime assurance (simplex architectures, shielded control) is real for single vehicles;
  reachability tools scale to hybrid systems with dozens of agents; capability security gives a vocabulary for
  "who may cause what".
- A crack: an angelnet for one room, done properly. A world model with rigid bodies, people as bounded-rational
  disturbances, and actuators (doors, a robot arm, a stove, a vehicle); a shield that intercepts every actuator
  command and passes it unless a reachability computation shows a harm set is reachable; and two mechanised
  theorems, one that no harm state is reachable under the shield, one that the shield is minimally restrictive
  (every command it blocks leads to harm under some allowed disturbance). Then scale pervasiveness: more
  sensors, more actuators, and watch what the second theorem costs.
- Opens: a definition of "safety without paternalism" that can be argued about because it is written down;
  building and factory safety that is proved rather than interlocked; the capability-security reading of
  physical space.

### 71. Virchworlds with other physics, and the bottleworld problem

OA's virtual worlds include "virtual environments with a wide variety of physical models" inhabited by minds
born there, and "bottleworlds" whose inhabitants do not know. "Virchbuilder Packages" are the setting's SDK for
this; "Ouroboros Virchspace Theory" and "PolyCubicSpace" are listed variants.

- Source: "Bottleworlds" section of the virch article, text by Steve Bowers, ProxCenBound, Ryan B, Todd Drashner,
  Rakuen07, https://www.orionsarm.com/eg-article/46100dde1b135. "Simulated environments and virchworlds where
  the inhabitants do not know their reality is an emulation, and may suffer considerable hardships and
  misfortunes, and eventually die without discovering the truth." And: "Historical environments, fantastical and
  complex adventure worlds and utopias, virtual environments with a wide variety of physical models, and
  simulations of possible futures abound."
- Why it did not happen: games fake physics per feature; scientific codes do one physics each; nobody ships a
  kit in which the laws themselves are the parameter and everything downstream (chemistry, materials, bodies,
  senses) is derived.
- What changed: differentiable and GPU physics; symbolic derivation of integrators from Lagrangians; Egan showed
  with Orthogonal and Dichronauts that one author can carry a changed metric signature through optics, chemistry
  and biology by hand.
- A crack: a virchbuilder. Input: a Lagrangian or a discrete local rule with its symmetries declared. Output: a
  structure-preserving integrator derived from it with its conserved quantities proved, a search for bound states
  ("atoms"), a table of what bonds to what, and a playable world in which an agent has senses built from that
  world's radiation. First target the published alien physics that has worked notes: a universe with four
  spacelike dimensions and no timelike one; a 2+1 world; a world with a different fine-structure constant.
- Opens: physics as a design space you can walk through; a teaching instrument with no equal; a home for
  artificial life whose chemistry was not chosen to make life easy.

### 72. PipeNet: the anonymity network that concedes nothing to a global observer

Wei Dai's 1996 design: every caller sends a constant stream of constant-size packets at a fixed rate; each
switch shuffles a time unit's packets and forwards them. Traffic analysis learns nothing because the traffic
never varies. He shelved it because Onion Routing had money.

- Source: Wei Dai, "PipeNet description", cypherpunks, 1998-01-20, key
  `cypherpunks::19980119235325.54120@eskimo.com`. "I haven't worked on it since then, mostly because the Onion
  Routing project is doing similar work and appears to be much better funded". The protocol: "After an anonymous
  connection is established, the originating node sends a constant stream of (constant size) packets to a second
  node at a fixed rate."
- Why it did not happen: constant-rate cover traffic was unaffordable on 1996 links, and one stalled node stalls
  every path through it, so any participant can halt the network. Tor chose low latency and gave up the global
  passive adversary; that concession has been the known hole ever since.
- What changed: bandwidth is cheap; mixnets (Loopix, Nym) brought cover traffic back but with probabilistic
  guarantees; verifiable shuffles and succinct proofs let a switch prove it forwarded what it received, which
  turns PipeNet's denial-of-service weakness into an attributable fault.
- A crack: PipeNet with accountability. Each switch publishes, per time unit, a succinct proof that its output
  batch is a permutation of its decrypted input batch; a stalled or dropping node is identified and routed
  around. The object is the protocol, a mechanised proof of the property Dai stated informally (the adversary's
  view is independent of who talks to whom, for any fixed set of corrupt nodes short of a whole path), and an
  implementation whose packet timing is fixed in hardware or in a constant-time kernel path. A machine tells you
  it works by the proof and by a wire capture whose timing series is identical under two different
  communication patterns.
- Opens: the first deployed channel with an information-theoretic traffic-analysis claim; a base layer for
  private payments and private agent-to-agent traffic; a reason to build constant-rate network hardware.

### 73. Selling code the buyer cannot read until he has paid

Hal Finney, answering a 2004 thread about stolen router source offered for sale, stated the fair-exchange
problem for software exactly: the buyer must be convinced the artefact is what is claimed without learning it.

- Source: Hal Finney, "RE: Your source code, for sale", cypherpunks, 2004-11-05, key
  `cypherpunks::20041104230115.6A1CD57E2A@finney.org`. "Only once you have inspected it and satisfied yourself
  that it will suit your needs would you be willing to pay. But attaining that assurance will require examing
  the code in such detail that maybe you will decide that you don't need to pay." He goes through a trusted
  third party, gradual release of secrets, and Jakobsson's ripped coins, and ends: "if the source code you are
  purchasing is bogus, or if the other side doesn't come through, you're screwed".
- Why it did not happen: in 2004 there was no way to prove a semantic property of a hidden program. Fair
  exchange without a third party is impossible in the plain model, and the escrow designs all needed someone to
  read the code.
- What changed: zero-knowledge virtual machines prove "this committed program, run on these inputs, gives these
  outputs"; proof-carrying code and verified compilers can attach a machine-checked specification; smart
  contracts make payment conditional on a proof verifying; witness encryption is approaching usable for narrow
  statements.
- A crack: a market in which the good is a commitment to a program plus a zero-knowledge proof that the committed
  program satisfies a public specification (it compiles, passes this hidden-input property, has a Lean proof of
  this theorem), and payment atomically releases the decryption key. The object is the exchange protocol and
  its proof of fairness, and a verifier anyone can run. It works when a buyer who has seen nothing but the
  commitment and the proof receives, after paying, source that hashes to the commitment and meets the
  specification. The owner's Solana function markets with Lean proofs are one half of this (specification and
  settlement); the missing half is the hidden-witness proof of conformance.
- Opens: trade in proofs, exploits, models and trade secrets without disclosure; bug bounties that pay on proof
  of exploit and reveal nothing; a price for a theorem.

### 74. Star Net: send a metre of seed, then send everything else by laser

A 1998 extropians project: put a small self-building receiver in every star system and thereafter travel and
ship as data. Anders Sandberg started the seed design.

- Source: Anders Sandberg, "Re: Project Star Net", extropians, 1998-04-23, key
  `extropians::b49ra2ovgef.fsf@void.nada.kth.se`
  (diyhpl.us extropians archive `9804/22972.html`). "Asteroids are seeded with nanomachines that build a
  receiver, which then recieves further instructions. My guess is that the whole seed would be fairly small,
  likely less than one meter or so (possibly much smaller). Maybe we could develop the draft together, hopefully
  with useful input from the list?" On the link: "Bandwidth, error correction and receipts will be important
  here. Assume a human mind takes around 10^15 bytes".
- Why it did not happen: the draft at his site stayed "not very finished or well planned"; the seed presumes
  assemblers; nobody worked the bootstrap sequence, which is the whole problem: what is the least a seed must
  carry so that everything else can arrive as instructions.
- What changed: Breakthrough Starshot did the sail and laser arithmetic; in-situ manufacturing studies give
  process chains from regolith; and "minimal seed plus transmitted instructions" is now a familiar software
  shape (a tiny trusted bootstrap that verifies and loads the rest).
- A crack: the bootstrap chain as a formal object. Stage 0 is what physically arrives; each later stage is built
  by the previous one from local feedstock under instructions it can authenticate. Write the chain against a
  stated asteroid composition, with a mass and energy ledger per stage and a proof that stage N can verify and
  execute stage N+1's instructions without trusting the channel. The object is the smallest stage 0 for which
  the chain closes, found by search. A machine tells you it works when a process-level simulation of the chain
  reaches a receiver of stated aperture from the seed and nothing else.
- Opens: the same minimal-seed search for lunar and Martian industry; a rigorous version of "self-replicating
  probe"; a link between trusted-computing bootstrap and physical bootstrap that nobody has drawn.

### 75. The enabling graph: a technology roadmap you can run

In 1992 Thomas McKendree turned Drexler's flowchart of prerequisites into a model: nodes are capabilities,
arrows are "enables", some nodes have alternative enabler sets, each transition has a duration distribution
solicited from the newsgroup, and the output is when the terminal node arrives and with what spread.

- Source: Thomas McKendree, "A Standard Model of When Nanotechnology Might Be Developed", `sci.nanotech`,
  1992-10-29, key `sci.nanotech::Oct.29.16.56.06.1992.25824@planchet.rutgers.edu`. "To develop Flexible,
  High-Speed Assemblers, for example, requires Mechanochemical Design Software, Nanomechanical Component Library,
  and one of the Positional Synthesis Systems." And his own list of gaps: "There is no prevision for considering
  when design-ahead begins, and how much effort is put into such efforts".
- Why it did not happen: the inputs were guesses mailed in by readers; the graph was one page; nobody refined a
  node into the experiments and designs that would discharge it.
- What changed: a node can now be refined until its leaves are things a machine can check (a structure that
  relaxes, a reaction with a computed barrier, a controller with a proof), and agents can do the refining.
- A crack: the enabling graph as a dependency-typed artefact, in the way a proof assistant's library is one.
  Each capability is a statement; "enables" is a construction that consumes the enablers' artefacts and produces
  the capability's; an unbuilt node is an explicit hole with a type. Do it for one real target (an atomically
  precise positioner, or a closed-loop chemical factory) down to leaves that are simulations or lab protocols.
  The object is the graph with every edge either discharged by an artefact or open with a stated obligation;
  the machine check is that no discharged node depends on an open one.
- Opens: roadmaps that cannot quietly rot; a way to point a swarm at a physical technology the way one points it
  at a formalisation; the "design-ahead" programme with bookkeeping.

### 76. Torchships: the three engines everyone wants and no one has run end to end

Atomic Rockets keeps the catalogue of propulsion that would give both high thrust and high exhaust velocity.
The short list of buildable ones has been the same for decades and none has a full coupled simulation.

- Source: Winchell Chung, "Engine Intro", Atomic Rockets,
  https://www.projectrho.com/public_html/rocket/engineintro.php. "Everybody wants 'em but nobody has 'em. The only
  candidates on the horizon that might actually be built some day are the Orion Drive, Zubrin's Nuclear Salt
  Water Rocket, and maybe Medusa."
- Why it did not happen: Orion stopped at the 1963 treaty; the salt water rocket is one 1991 paper whose central
  claim (a standing detonation of moderated uranium salt solution held outside the nozzle by flow velocity) was
  never put through coupled neutronics and hydrodynamics; Medusa (a pulse unit pulling on a parachute-like
  canopy) has a handful of JBIS papers.
- What changed: open Monte Carlo neutron transport (OpenMC), open radiation hydrodynamics, GPU clusters; the
  criticality-in-flowing-fuel problem is now the daily business of molten salt reactor codes.
- A crack: the salt water rocket as a time-dependent coupled problem: neutron transport with delayed and prompt
  kinetics in a moving, expanding, boiling fissile fluid, with the wall heat load as output. The object is a
  stability map over enrichment, concentration, flow speed and geometry: where the reaction zone stands off the
  nozzle, where it walks upstream into the tanks, where it blows out. Then the same machinery for Medusa's canopy
  dynamics under repeated pulses. A machine tells you by conservation checks, agreement with criticality
  benchmarks on the static limits, and convergence under refinement.
- Opens: a real answer to a thirty-year argument; reusable code for any fission-fragment or pulsed engine; the
  first torchship design whose failure modes are known.

### 77. Space warfare from first principles, where the two best models disagree

- Source: Winchell Chung, "Space War Intro", Atomic Rockets,
  https://www.projectrho.com/public_html/rocket/spacewarintro.php. Of Attack Vector: Tactical and Children of a
  Dead Earth: "Yes, they make conflicting predictions about how space combat will be. This is because the
  designers cannot know what are realistic technological assumptions to use."
- What it is: the rec.arts.sf.science arguments of the 1990s (lasers against missiles against kinetics, whether
  stealth exists, whether armour pays, purple against green) frozen into two simulations with different
  constants. The underlying question is a design-space one: given a technology vector (specific power, radiator
  temperature, mirror diameter, wavelength, delta-v), what force structure is in equilibrium.
- Why it did not happen: Children of a Dead Earth was one programmer deriving every component from materials
  data; he fixed the technology at near-term and stopped. Nobody swept the assumptions.
- What changed: differentiable physics and population-based search make co-evolving ship designs and doctrines
  over a parameterised technology vector an overnight computation.
- A crack: a combat model in which every module is derived from physics with explicit parameters (diffraction
  limit, Stefan-Boltzmann radiators, rocket equation, ablation energies, n-body orbits), a ship is a point in a
  design space, and an outer loop finds equilibrium fleets for each technology vector. The object is the atlas:
  which regions of technology space give laser dominance, missile saturation, kinetic clouds, or stand-off. It
  works when the atlas reproduces both existing games at their own constants and the equilibria are stable under
  restart.
- Opens: hard science fiction with its tactics derived; the same outer loop for any engineered conflict
  (satellite defence, drone swarms); a public replacement for the "classified study" Chung says is the only way
  to know.

### 78. The Sysop Scenario as a specification: arbitrating volitions, including volitions about arbitration

SL4's recurring design for a post-singularity operating system for matter: an underlying layer that does what
each person wants with their own resources and prevents non-consensual interference, with the conflict rule
itself drawn from what people want the rule to be.

- Source: Eliezer Yudkowsky, "Re: How To Live In A Simulation", SL4, 2001-03-20, key
  `sl4::3AB72AD0.E9F50A17@pobox.com`. "In a compromise solution... what happens next will be whatever least
  violates Earth's massed volitions, including our volitions about how conflicting volitions should be dealt
  with, and what is or isn't fair methods of persuasion during the Transition period." Threads continue through
  2001 ("Sysops, volition, and opting out", "Sysop yet again").
- Why it did not happen: it was a scenario in an argument about AI, and the list moved on. The sentence quoted is
  a fixed-point definition (preferences over the aggregation rule feed the aggregation rule) that nobody
  formalised, and "least violates" was never given a metric.
- What changed: social choice has mechanised impossibility theorems (Arrow, Gibbard-Satterthwaite in Isabelle and
  Lean); object-capability systems give a precise model of "your own resources" and "non-consensual effect";
  reflective fixed points are routine in proof assistants.
- A crack: the kernel. A capability model of a shared world in which every effect is attributable to a holder;
  a language of volitions over effects; an arbitration operator; and the reflective clause, volitions whose
  subject is the arbitration operator. Find which arbitration operators are fixed points of their own
  population's meta-preferences and prove what they can and cannot guarantee (where the classical impossibility
  theorems bite and where capabilities sidestep them by making most conflicts not arise). Run it as the
  governance layer of a persistent multiplayer world.
- Opens: constitutions as verified software; a design for agent societies that share resources; the opt-out and
  exit questions from those 2001 threads become theorems or counterexamples.

### 79. Brain backup by resident recorders: a logger on every neuron

The 1994 sci.nanotech "Brain Backup" threads proposed instrumenting a living brain with one recorder per neuron
and reading the logs out, as the non-destructive alternative to sectioning.

- Source: Joseph Strout, "Re: Brain Backup? Is this for real?", `sci.nanotech`, 1994-11-21, key
  `sci.nanotech::3ap8mb$fjb@planchet.rutgers.edu`. Asked how a recorder could keep up: "Keep in mind that 100Hz
  is about as fast as your typical neuron fires, and this is very slow to a nanocomputer." On timing: "I'd say on
  the order of a century; a decade is too soon, and a millenium is way too long." Companion thread: James Graves,
  "Brain Backup & n-Immune systems", 1994-11-29.
- Why it did not happen: no recorder. The threads also skipped the inverse problem: a spike log per cell is not a
  brain; you need to recover connectivity and plasticity state from activity plus whatever structure you can get.
- What changed: molecular recorders exist in first form (DNA "ticker tape" polymerase recorders, CRISPR lineage
  and activity recording, protein-fibre recorders that grow and incorporate activity-dependent labels); whole
  connectomes with cell types exist for the fly, so the inverse problem has ground truth to work against.
- A crack: two halves. The recorder half is molecular design: a self-assembling intracellular fibre or a
  template-free polymerase whose error or incorporation statistics encode calcium over time, designed and
  simulated at reaction-kinetics level to a stated temporal resolution and capacity in bits per cell per day.
  The inference half is mathematics: given simulated logs from every neuron of the fly connectome driving a
  body, with the recorder's noise model, recover the weight matrix; prove identifiability conditions and give
  the estimator. The owner's fly-connectome-in-a-body (`chreatures`) is exactly the generator needed for the
  second half: it supplies activity with known wiring.
- Opens: a wet-lab target with a computed specification; connectomics by recording instead of slicing; a measure
  of how much of a brain's function is recoverable from activity alone, which is the question under every
  uploading argument on those lists.

---

## Echoes: seven finds an earlier catalogue already has (new source, not counted)

I reached these independently and wrote them up before reading the first wave, then found each in
`04-claude-sf-and-untouched.md` or `25-kimi-games.md` with the same object and nearly the same crack. They are
kept short and are not in the count. Each line gives the new primary source and the one thing it adds.

- **The Autoverse** (04 #1). New source: `reddit:cc5rvll`, r/printSF, 2013-09-10: "the Autoverse is described as
  (IIRC) a three-dimensional CA with 255 states and a transition rule which is a function of the current cell and
  its neighbours. I don't think such a CA can implement gravity (except by implementing some other computational
  device, which I don't think is what's happening)." Adds a design constraint the earlier entry does not state: a
  nearest-neighbour rule gives no long-range force, so a planet in the Autoverse needs a mediating field in the
  rule (a lattice-gas pressure or a diffusing potential), and that field has to be in the conservation proofs.
- **The programmer-archaeologist** (04 #14). New source: `reddit:gudh55j`, r/printSF, 2021-04-13: "software
  becoming so monstrously deep, idiosyncratic and inter-dependent that it has become impossible to just re-write
  much of it without wrecking all of civilisation." Adds a different object: where 04 asks for byte-identical
  recovered source for one dead platform, the dig report here is a stack of interface contracts proved against a
  lifted binary of a system still in service (a mainframe banking core, a MUMPS hospital system, a switch
  generic), so that layers can be replaced one at a time with the contract as the hand-over.
- **Orthogonal as an engine** (04 #3). New source: `reddit:kz5utpy`, r/AskScienceFiction, 2024-04-12: "He starts
  with one minor adjustment at a fundamental level (changing our Minkowski metric to a Euclidean metric) and then
  works his way up tracing the consequences from particle physics to chemistry to biology." Adds the upper rungs:
  two-body bound states with certified eigenvalue enclosures, a shell structure and first periodic table, and
  stability of bulk matter, for his universe and then for signatures he did not work out.
- **Dragon's Egg in nuclear pasta** (04 #21). New source: `reddit:fj48mce`, r/scifi, 2020-02-29: "there is no
  chemistry in the normal sense; instead, there is nuclear chemistry." Adds the instrument as the deliverable: a
  detector for heredity (template effects, autocatalytic sets among cluster rearrangements) that attaches to any
  many-body simulation and runs unchanged on dusty plasmas, vortex matter and skyrmion lattices.
- **Sixteen thousand sacks** (04 #55). New source: `reddit:h8vf6mk`, r/worldnews, 2021-08-14: "after 25 years
  they've only managed to reconstruct the contents of about 550 of those bags (about 1.7 million pages) so far."
  Adds a later count (350 bags by 2007, 550 by about 2020) and a verifier design: an assembly is accepted only
  when edge contour, fibre direction, print registration and text continuity agree, each as a stated residual.
- **Half a million tablets** (04 #52). New source: `reddit:pewfe0c`, r/AskHistorians, 2026-10-09: "The British
  Museum's collection alone has around 130,000 cuneiform tablets, the vast majority of which are unpublished."
  And `reddit:hsijlkf`, 2022-01-13: "Various groups also hoard tablets to that only their lineage of students
  can access them. For example, good luck accessing most unpublished tablets from Mari if you're not French."
  Adds the access problem (the obstacle is custody as much as labour) and recomputation of the mathematical and
  astronomical tablets as a check that also pins sign readings.
- **The creation-myth compiler** (25 #41). New source: DF Talk #24 (2020), combined transcript near character
  1,628,900, Tarn Adams: "It's meant to build a coherent and consistent magic system for each world that you
  generate, or each universe, so that things make more sense. So it isn't just generating another fireball
  spell". Adds a check the earlier entry lacks: exhaustive search of the generated spell calculus for resource
  loops, the infinite-power exploit that every hand-written rule set turns out to contain (find 11).

---

## The ten I would most want to see attempted

1. **The unread mathematicians, read by formalising them (14).** Leibniz's papers and Grothendieck's 20,000 late
   pages are scanned and public, and the reading method (state each page's claims against a formal library and
   check them) did not exist five years ago. The output is new mathematics history and a list of open problems
   nobody has seen, and it is the most direct use of a thousand careful lemma-provers that I found.
2. **Sorting the Italian school (25).** Fifty years of theorems on algebraic surfaces, some false, never audited.
   A ledger with a status and a witness for each claim settles a question the field gave up on in 1950 and
   produces counterexamples by computer search on the way.
3. **A language family with a complete theory (1), with the comparative method as a program (28) and the
   ClongCraft instrument (17).** Generated languages with proved parse round trips, a reconstructor that recovers
   the proto-language, and a recorded world where real speakers grow real daughters. This is linguistics getting
   its first controlled experiment and games getting languages that can be learned and deciphered.
4. **Calculus by another road (8), on top of knowledge that can be lost (5).** Derivation orders through real
   mathematics for a species with other senses, every step checked. It answers which of our mathematics is
   forced. Nothing like it exists and everybody the asker consulted told them not to bother.
5. **The society a rulebook implies (11) and Magic with a semantics (15).** Two large natural-language rule
   systems with millions of expert users, both known to contain universal computation and unbounded loops,
   neither ever formalised. The exploit search finds things on day one and the method transfers to tax codes and
   protocols.
6. **The demoscene trio: the 256-byte space searched (39), emulators exact enough to be the machine (42), a
   platform proved from the gates up (44).** The scene has spent forty years producing the hardest known tests
   of whether a model of a machine is the machine. Proved minimality of a size-coded intro and a netlist-derived
   emulator that runs Overdrive are both things that community will check for you, in public, with enthusiasm.
7. **Abstracting time (2).** A world kernel whose coarse step is derived from its fine step with a refinement
   theorem. Every large simulation, game or scientific, fakes this. Doing it once properly is the piece that
   makes a planet-sized persistent world possible on one machine.
8. **The closure of a technological civilisation (10), run as an enabling graph (75).** The minimum headcount at
   which industrial society reproduces itself is a computable number and nobody has computed it. The answer is
   the specification for every settlement proposal and every recovery plan.
9. **The O'Neill cylinder falls over (32).** The most famous habitat design is at an energy maximum and tumbles
   under internal dissipation. A coupled shell, sea and atmosphere model with a proved controller is real
   mathematics, real physics, and overturns or rescues fifty years of space-settlement art.
10. **Selling code the buyer cannot read until he pays (73), and PipeNet with accountability (72).** Two
    cypherpunk designs that were complete as ideas in 1996 to 2004 and lacked only succinct proofs. Both are now
    buildable end to end, and the first is a market mechanism this person's function markets are already half of.

---

## Overlap ledger

Finds whose topic also appears in a first-wave catalogue. Each has a different primary source here; I compared
crack against crack only for my own seven (the Echoes above), not for the forks' finds, so read these as
"go and look", not as a judgment.

| Find | Topic | Also in |
|---|---|---|
| 1 | Dwarf Fortress languages | 35-devin-games (from an HN comment; this one is Adams's own account) |
| 10 | closure of a self-sufficient technology set | 04 #20 (lunar seed) |
| 13 | Oxyrhynchus | 04 #55 (one line) |
| 19 | classification of finite simple groups | 04 |
| 20 | Antihydra, BB(6) | 04 #37 |
| 22 | active support structures | 04 #9 (launch loop), 24-kimi-sf |
| 23 | open-ended evolution | 04 #27, 22-kimi-hn, 23-kimi-lists, 35-devin-games |
| 28 | sound change, comparative method | 11-astra-ltu, 12-astra-hn, 15-astra-games, 35-devin-games |
| 30 | plate tectonics to climate | 12-astra-hn |
| 31 | sealed ecosystems | 04 #34 (BIOS-3), 24-kimi-sf |
| 33 | C. elegans | 02-grok-hn, 04 #60, 22-kimi-hn, 24-kimi-sf |
| 34 | whole-cell model | 04 #61, 24-kimi-sf |
| 38 | abiogenesis in silico | 23-kimi-lists |
| 46 | Ultima Online ecology | 15-astra-games, 25-kimi-games |
| 49 | A Tale in the Desert | 15-astra-games |
| 50 | Chain World | 15-astra-games |
| 51 | Miegakure | 12-astra-hn, 15-astra-games, 35-devin-games |
| 53 | Storytron | 02-grok-hn, 11-astra-ltu |
| 59 | Ultima Ratio Regum | 02-grok-hn, 15-astra-games, 35-devin-games |
| 60 | Thrive, Spore | 02-grok-hn, 25-kimi-games, 35-devin-games |
| 61 | Bradbury's parts catalogue | 02-grok-hn, 04, 23-kimi-lists |
| 62 | Forrest Bishop | 04 |
| 63 | Utility Fog | 02, 04 #10, 14, 22, 23, 24 |
| 64 | Leitl's CA machine | 03-astra-lists |
| 70 | angelnets | 24-kimi-sf |
| 76 | nuclear salt-water rocket | 04 #7 |

That leaves 53 finds with no counterpart I could detect by title and keyword in the twelve first-wave files.

---

## Threads and corners found and not mined

### The instrument nobody has used yet

- **Nearest-neighbour search over Reddit, Hacker News, the mailing lists and the crawl needs an `embed`-scoped
  Scry key.** `embeddings.reddit_comments` (65.8M comments: r/Futurology 850K, r/math 733K, r/space 722K,
  r/gamedev 326K, r/compsci 100K, r/rational 67K), `embeddings.hackernews_items`,
  `embeddings.mailing_list_messages` and host-scoped `embeddings.crawl_pages` all answer
  `scry_vector_topk_distance(embedding_voyage4, @handle)`, and a handle can only be minted with that scope. This
  key has `scry, read`. With the scope, one sentence of wish-language ("nobody will ever build this because it
  would take a thousand people") can be run against every corpus in the brief. I could not do that. What I did
  instead: stored chunk vectors as queries over `embeddings.chunks` (works for LessWrong and DataSecretsLox,
  about 9 s per forum when restricted to `family = 'voyage4lite_2048' AND chunk_index = 0`), and the reranker
  over lexical nets. The first is limited to forums in `embeddings.sources`; stardestroyer.net has no rows in
  that family.
- Seeds that worked as stored-vector queries: `lesswrong::griR32wpGGXs7LtpB` (moonshots),
  `lesswrong::pCf2WcqFiAXieyD2j` (find 10), `lesswrong::zPtqrZBEiaJfpR727` (knowledge representation for
  humans; its neighbours are a thread on why KR tools for people were never built, unread beyond snippets:
  `lesswrong::8LsPRzavibLgQ53fB`, `lesswrong::JDSnCs2FukNA6bCBt`, `lesswrong::69FqjhjArp5BfA6DQ` on Cyc).
- The LessWrong thread that find 10 answers (`gtwhEaZuJfX5uXtP2`, 2011: what to do with unlimited resources) has
  other long answers I did not read. The DataSecretsLox megaproject thread starts at
  `datasecretslox::msg:379809` (2023-04-18).

### Dwarf Fortress

- The combined DF Talk transcript is 1.7 MB and I keyword-probed it. Unread by topic: "Entity populations" (named
  beside time as the other wall), the DF Talk #22 segment list (procedurally generated songs, planar travel,
  scrapped goals, over-randomization, soil and stone layer modelling, steam power), DF Talk #8 on multiple
  liquids and sand, DF Talk #10 on writing systems.
- `http://www.bay12games.com/dwarves/dev_single.html` (243 KB) holds about 150 PowerGoals, each a one-line story
  the simulation must be able to produce without scripting ("PowerGoal21, THERE ARE WOMEN UPRIVER!", "PowerGoal42,
  THE BLACK CAPS"), and several hundred Bloat items. Nobody has treated the PowerGoal list as what it is, a
  specification of emergent narrative by example.
- Threetoe's stories (`/dwarves/story/tt_*.html`, a dozen in the crawl) each end with an analysis of the
  mechanics the story demands. Unread.
- Future of the Fortress reply posts (`bay12forums.com/smf//index.php?topic=169696.msg…` and `topic=183066.msg…`,
  about 100 pages in the crawl, 25 to 60 KB each): Tarn Adams answering design questions monthly since 2017.
  Unread. The rest of the Bay 12 forum is not in the crawl (148 pages total).
- `dwarffortresswiki.org` (19K pages) has the DF computing pages (logic gates from fluids, minecarts and
  creatures) and was not opened.

### Reddit posts surfaced by the reranker and not followed

- `reddit:3v4t5j` (r/truegaming, 2015) and `reddit:3v0t2t` (r/gameideas): a colonisation game with randomised
  chemistry and materials per world, "a game that can't be solved" from a wiki. Procedural chemistry as the
  thing the player does science on. Worth a find.
- `reddit:1t2y36v` (r/gamedesign, 2026-05-03, 22 comments): "Is it possible to build a hyper-realistic
  civilization simulation beyond Dwarf Fortress?"; `reddit:p8exba` (r/gameideas, 2021, "Story of Civilizations":
  "a dream game that I will always try to make but probably never will"); `reddit:1sunjrd`
  (r/proceduralgeneration, 2026-04-24, "I stopped scripting events and started programming laws").
- r/rational `t3_4oj95h` (2016): readers recompute a serial's invented physics ("gliminance", inverse-cube) and
  catch the author's error; the Munchkinry threads (`reddit:dh6d4xc`, 2017) on rules-as-written exploits.
- `reddit:e83n2kl` (r/scifi, 2018): the Honor Harrington missile-pod arithmetic "is wrong"; `reddit:c5ndjjf`
  (r/AskScienceFiction, 2012, score 89): a worked relativistic trip planner for Card's universe;
  `reddit:dp6y8f3` (r/threebodyproblem, 2017): pointers into the numerical three-body literature starting from
  Standish's 1968 Yale thesis.
- `reddit:i1lca8s` (r/IAmA, 2022-03-21, a Life researcher): "There's a point where it seems like you start
  getting out only what you put in; that point comes after you find a lot of really amazing things". The claim
  that emergent complexity in cellular automata saturates at the complexity of the rule is a theorem waiting to
  be stated.
- r/math `gig5u9` (2020, 53 comments): false statements whose counterexamples cannot be constructed.
- r/AskHistorians `t3_s2m9r9` (2022-01-13): a long practitioner thread on why cuneiform cannot simply be
  crowdsourced; `t3_11oyqc0` (2023) on untranslated archives generally. The same question is unasked for the
  Cairo Genizah, Ottoman defters, the Vatican registers and the Mari archive.

### Ground in the brief that I did not reach

- r/HFY and r/AskScienceFiction returned authors' afterwords and versus arithmetic, no unbuilt systems; one
  rerank pass each is not a verdict.
- r/roguelikedev's FAQ Friday series, r/proceduralgeneration's top threads by score, and r/printSF were only
  touched through token probes, which return recommendation lists. They need the embedding search above.
- TIGSource is not in `crawl.pages` under any host I tried. 4chan /tg/, /sci/ and /qst/ are in `forums.posts`
  (576K, 81K and 83K rows) and were not probed.
- Halfbakery (5,512 pages) resisted substring probes and needs a rerank pass.

### From the fork on Reddit science and worlds

- **r/IAmA `t3_tjast0`** (2022-03-21), the Life researchers' thread: 120 long comments on search programs,
  spaceships found decades late and the pi calculator. Find 16 used two of them.
- **r/math threads listed and not read through:** `9bhquj` (the 100-theorems list with 7 unformalised), `k7ffqr`
  (Scholze's liquid tensor challenge), `gmawfx` (the Manifold Atlas), `brgp5z` (an abandoned approach to the
  Riemann Hypothesis revived). "The Lean bottleneck is trusted reviewers, not provers": `ohpf4z9` in `t3_1ssv10q`.
- **r/IsaacArthur:** "Repairing active support" `t3_11peghy` and "A self-lifting orbital ring" `t3_e5cxhf`, both
  listed only.
- **Glushkov and OGAS:** only pop-history hits in gaming and political subreddits (`idlqc54` in r/imaginarymaps
  is the cleanest). No technical thread found on Reddit; r/AskHistorians was not probed with `ogas`, `kitov` or
  `cybernetics` alone.
- **Russian-only literature:** one comment netted (`ctvfavv`). The tokens `viniti`, `uspekhi`, `doklady`,
  `deposited` in r/math and r/AskHistorians are untried.
- **Community language-evolution experiments besides ClongCraft:** r/conlangs `ixq7hh` (a cooperative effort),
  `5irhsg` and `5rqnfs` (the Onset simulator), `1t7rba6`.
- **Tectonics hobby codes:** r/proceduralgeneration `dudauc`, `1jqese5`, `k42kqo`; r/worldbuilding `rsofh5`
  (Rock 3, on GPU); `efkair` (Songs of the Eons, with soil science).
- **First-principles chemistry and turbulence:** r/chemistry `16v2vhs` (43 comments) and r/compsci `e82bl` (a
  bucket of water atom by atom) were skimmed. Turbulence and lattice QCD probes returned explainers; weather was
  never probed.
- **Not probed:** r/Physics, r/neuroscience and r/bioinformatics beyond titles; BIOS-3 (the token `bios-3` timed
  out; try `krasnoyarsk`); the Serina and Sagan 4 project threads beyond one hit.

### From the fork on the demoscene, dead games and forums

- pouet BBS in the crawl is thin (106 topic URLs, 191 rows) but prod pages are rich (2,459 prod URLs): comment threads are where the technique talk is. Not read: "Some thoughts on 4k competition rules" (topic 9093), "Re: mesh encoding for 4k intros" (topic 4679), "Raymarching idea: Invertible Surfaces" (topic 7926), "So, what do distance field equations look like? And how do we solve them?" (topic 6675), "The JPEG XL image format has demo potential" (topic 12091, an image format used as a program), "Mashi - A compressor for JS/WASM 64k intros" (topic 12973), "A Brief History of (disappeared) Demoscene in China" (topic 11891), "Boxplorer: an interactive intro" (topic 7627), "ST-NICCC Competition" (topic 11559: the same 3D sequence reimplemented on every platform, a ready-made cross-platform conformance target). Host LIKE scans on pouet cost about 0.1 dollars each; read single URLs with getpage instead.
- pouet prods worth their own find: *8088 MPH* (which=65371; 1,024 colours from CGA by composite artefacts), *We Were @* (which=66702; Atari ST fullscreen by cycle-exact video writes), *Overdrive 2* (which=69648; an FPGA Mega Drive team asking the authors for help debugging missing FM sound), Řrřola's group page (which=7125 mentions an FPGA).
- reddit out/ files pulled and not used: creatures (Steve Grand's norns), blackwhite, facade, promweek, noita, voxelquest (a billion voxels a second, open-sourced to backers), spore2005. `python3 show.py 7 1600 NAME`.
- TIGSource: nothing under forums.tigsource.com in crawl.pages. Reddit carries the topic ids: Rain World devlog topic=25183, Moonman topic=21997 ("143 page devlog"), In The Shadows topic=42246. A Kagi fetch of topic 25183 would give the primary quote on the offscreen creature simulation that find 46's addendum needs. No Kagi searches were spent.
- stardestroyer.net (forums.posts site_key `phpbb_bbs_stardestroyer_net`, 104K posts): besides Connor MacLeod's 40K analysis threads, Ahriman238's Honorverse and Dahak read-throughs (posts p3679462, p3864158), and EarthScorpion's long engineering-flavoured fiction. The site's "Science, Logic and Morality" and versus boards were not probed with physics tokens (try joules, delta-v, radiator, waste heat).
- Sufficient Velocity crawl (10.6K pages): boards "Game System Discussions", "Playtesting and Experimental Games", "Grand Strategy Roleplaying", "Research & History", "Weird History"; quests "Death and Taxes - 40k Planetary Governor", "The Taurian Republic (BattleTech PlanQuest)", "Refine Everything (Incremental Quest)", "Vox Vitae: Warhammer AI quest". SpaceBattles crawl (3K pages): "Technical Analysis", "The War Room", "Vs. Debates". Only link text was read; a full read of one plan quest's mechanics posts would improve find 55's quote.
- Something Awful crawl is mostly television and politics. Real material: the four "FATAL & Friends" threads (threadids 3541453, 3601035, 3758962, 3898332: about 435 archived pages of close readings of tabletop rulebooks, i.e. people informally finding the inconsistencies in rule systems; a formal-rules project could mine them for known contradictions), the SS13 thread 3815807, the Dwarf Fortress thread 3616403, the roguelikes thread 3563643, "Alternative Economies" 3462638. No Aurora 4X or Dominions LP is in the crawl.
- LP Archive (805 pages): King of Dragon Pass and Six Ages (a clan simulation driven by 500 authored scenes over a hidden model), Birthright: The Gorgon's Alliance, Star Dynasties (generated feudal politics), Princess Maker 2, Ultima VII "Magic in Britannia". Not read.
- RogueBasin (1.4K pages): GenRogue ("over-ambitious roguelike 9 years in the making", Kornel Kisielewicz), "Abstract Dungeons", "Tree of roguelike evolution" and "List of Angband variants" (about a hundred forks of one C codebase, each with features never merged: a semantic-merge problem with a living community), "Dungeon persistence", "A Better Monster AI".
- 4chan /tg/ and /sci/ in forums.posts (site_keys 4chan_tg 576K, 4chan_sci 81K, 4chan_qst 83K): not probed at all.

### From the fork on Orion's Arm, Usenet and the lists

- `sci.nanotech` (32,495 messages, 1989 on) is far richer than extropians for designs: every Forrest Bishop post
  (key prefix `sci.nanotech::4`), Leitl's 1995 to 1997 essays, the moderator's (josh@cs.rutgers.edu, J. Storrs
  Hall) own posts, Keith Henson's "MegaScale Engineering" serial (1989-06-12,
  `sci.nanotech::8906130723.AA21625@athos.rutgers.edu`, multi-part, only part 1 read), Chris Phoenix
  "Diamondoid vs. Self-Assembly" (1997-06-24), Merkle's Scientific American rebuttal (1996-04).
- `comp.theory.cell-automata` (21,389): Harold McIntosh's long historical posts (1992 to 1996) on reversible
  automata, Garden of Eden theorems, von Neumann's 29-state constructor; Don Hopkins on fast CA (1992-11-21).
  Not read past headers. `comp.ai.alife` (47,084) untouched.
- `rec.arts.sf.science` (434,246 messages): only two probes. The 2013 "Ringworld Torus..." thread and Erik Max
  Francis's Niven FAQ are there. This is the largest unmined body of worked-out SF engineering in the corpus.
  Also present and untouched: `sci.space.tech` (156,823), `sci.astro.seti` (137,501), `sci.cryonics` (38,482),
  `alt.cyberpunk.tech` (21,353).
- `cypherpunks` (125,246): Wei Dai's b-money replies (1998-12-07/08), Finney's 2005 "Help with demo" (the RPOW
  transparent-server demo) on both cypherpunks and extropy_chat. Not mined.
- Extropians: Sandberg's seed draft (http://www.nada.kth.se/~asa/Hx/seed, not in the crawl as far as checked),
  Bradbury's "MBrains: living longer" (2002-10-22, star-merging to extend Matrioshka brain life), Leitl's
  "Re: Let's hear Eugene's ideas" (2000-10-06, automata-network critters), Mitchell Porter's "Topics of current
  personal interest" (1998-01-28).
- SL4: Michael Wilson's 2004-04-07 confession post about building a "last-ditch takeoff seed" on a 40-gigaflop
  cluster (`sl4::20040407080315.50204.qmail@web25103.mail.ukl.yahoo.com`): a primary source on an attempted
  seed AI that nobody cites.
- Orion's Arm: the forum is in the crawl (`https://www.orionsarm.com/forum/showthread.php?tid=...`, e.g. tid 4819
  "Why We Do Not Evolve Software?", tid 911 luminosity-distance calculator) and is where the numerical arguments
  behind articles live; not mined. Articles listed but unread: "Toposophic Level and Brain Size"
  (`eg-article/4a53a8f690f09`, 42 KB, has numbers), "Bicameral von Neumann Machine Architecture"
  (`55eaeffea8a81`), "Interstellar Trade Mechanisms" (`56758a236b14f`), "Tohul" (`48f71d38d2c56`, 77 KB planet
  and biosphere design), "Sentient Rights Protocols", "Biont Encoding Protocol", "Ouroboros Virchspace Theory",
  "Ultimate Chip". No article on "translation" of transapient proofs was found by title; the lead is unverified.
- Halfbakery: 5,512 pages in the crawl, overwhelmingly jokes; title and substring probes ("self-replicat",
  "cellular automat", "proof of concept") returned nothing worth a find. Low yield; would need a rerank pass.
- Atomic Rockets: pages are 600 to 800 KB each and a substring scan costs a few cents; `alienbody.php`,
  `realdesigns.php`, `enginelist3.php`, `macguffinite.php`, `telecommunication.php` are unread. Hal Clement's
  and Poul Anderson's worldbuilding essays are quoted there at length.
- Not found: Moravec bush-robot posts (author token `moravec` returned nothing on these lists), any
  serial-sectioning upload design thread (tokens `sectioning`, `microtome`, `vitrif` near `upload` were thin),
  Hanson's combinatorial-market posts (only 2005 betting threads surfaced).
