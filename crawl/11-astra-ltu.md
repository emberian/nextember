# What a program could have been

A Lambda the Ultimate and C2 field catalogue for Ember • 27 November 2026

I went looking for changes in what people could *do* with a computer. My favorite threads have an awkward observation in the replies, often by someone who had already built enough of the idea to know where it hurt. Each quotation dates the particular post, or identifies the revision of a collectively written wiki page. The account of the remaining obstacle and the experiment that follows are my engineering reading. Many of these people shipped extraordinary systems. The proposed objects begin where those systems left a question alive.

I searched the 2,456 discussions in the downloadable Classic archive and a Drupal index with 5,346 entries. The live Drupal pages I tried returned database errors, so their citations include Wayback copies. C2’s “Page text” links open the stored wiki revisions. [Classic index](http://lambda-the-ultimate.org/classic/lambda-archive.html) · [Classic archive ZIP](http://lambda-the-ultimate.org/classic/ltu-archive.zip)

## Games with something at stake

<a id="find-1"></a>

### 01. A town with something to talk about

Give people in a Russian-language game private histories, hearsay and reasons to disagree. A learner can live through an incident, then hear three incompatible but defensible accounts of it.

> One of the main problems language teachers face is bringing reality into the classroom and providing their students with something to talk about.

[A Declarative Model for Simple Narratives · jon fernquest, 2002-08-07](http://lambda-the-ultimate.org/classic/message3932.html#3954)

Lang's Prolog world could sequence episodes. Supplying enough situated dialogue and keeping each speaker inside their own evidence were separate authoring jobs. Ember already has an on-device Russian phoneme recognizer, and language models can now supply rival renditions of the same witnessed event.

Couple fn event histories to a belief calculus and a speech renderer. Erase one witness's encounter, replay the next day's conversations, and have an independent checker follow every factual assertion to perception, testimony, inference or a recorded lie. A blind listener gets to identify the missing witness from the dialogue alone. This gives procedural fiction a test for whether an event mattered to somebody.

### 02. The network transmits intentions

Build multiplayer physics in which another player receives a maneuver, a tolerance and the conditions under which your machine will revise it. Observation distance becomes part of the semantics of a game.

> So instead of transmitting simple positional data, you attempt to transmit intent.

[Croquet: A Collaboration Architecture · Dan Shappir, 2003-06-18](http://lambda-the-ultimate.org/classic/message7345.html#7352)

A developer in the thread had seen flight outperform a 2D fighter on the same network. Each game owned its own unspoken definition of how wrong a prediction could be. The binary oracle for don and the branching-time work make it possible to measure what a remote player could actually notice at a particular tick.

Use resequence-rs to compile movement intentions into local predictors. Introduce packet delay, let players approach from opposite sides of a visibility boundary, and compare adjudicated contacts against an authoritative run. Measure bytes per player at equal error and equal contact verdicts. The same language could choreograph a distributed orchestra or let two simulation engines negotiate a shared patch of ocean.

### 03. A desktop where unfinished actions are possessions

Give an unfinished action a visible shape. A player can put tomorrow's half-played move in a drawer, lend a branch to a friend, or install a recovery choice in a room.

> Functionally, they're first class objects that can be bookmarked for completion later, or even executed multiple times.

[Continuations as UI elements · Kimberley Burchett, 2003-06-04](http://lambda-the-ultimate.org/classic/message7170.html#7170)

Haystack had interface continuations. The Slate reply adds parameterized restarts. Durable identity, authority and duplicate effects become difficult the instant a continuation crosses people and years. A resident image, a delay-tolerant event log and capability machinery now coexist in one workshop.

Build a Smalltalk-like image over fn with typed resumptions and named effects. Freeze it across an upgrade, duplicate a continuation that spends a unique ticket, and have an independent log checker accept both hypothetical branches and exactly one committed spend. A saved game, an unfinished agreement and a paused computation can become the same manipulable object.

### 04. A game in which ‘here’ can be taken to another universe

Make the situation of an utterance and the possible world where it is evaluated separately navigable. An archivist can ask what a promise made here would have picked out if history had gone differently.

> Second, the counterfactual extension of an expression depends on the character of the counterfactual world in which the expression is evaluated.

[The Foundations of Two-Dimensional Semantics · Ehud Lamm, 2002-09-29](http://lambda-the-ultimate.org/classic/message4488.html#4488)

Chalmers's two-dimensional semantics supplied the distinction. Games usually bury identity across possible histories in the save format. Cheap replay of divergent histories makes the two axes practical to expose at once, including histories outside the canonical playthrough.

Build a playable modal language atop resequence-rs. The machine evaluates a grid of utterance worlds against evaluation worlds. Swap two indistinguishable objects before naming one and predict which rows change, then compare against an independently enumerated finite model. This gives philosophers, translators and mystery writers the same experimental apparatus for studying reference.

### 05. A playable prehistory of a language family

Make a game whose inhabitants inherit, borrow, forget and regularize words. Hand a second group only the surviving forms and let them build rival histories.

> While this may have been an interesting demonstration of the ASP method, it is a lousy example of the _successful_ application of the method.

[Evolution of Indo-European Languages using ASP · Marc Hamann, 2003-02-17](http://lambda-the-ultimate.org/classic/message5812.html#5813)

The actual Indo-European experiment generated candidate histories and used linguistic judgment to discard many. The reply objects precisely to that external filter. Agent populations can now generate independent contact histories cheaply enough to reserve entire language families for evaluation.

Construct recorded contact worlds with regular sound changes and incomplete evidence. Feed rival reconstruction algorithms identical cognate tables. Score held-out sound correspondences, recovery of planted loans and coverage of the true history by sets of admissible histories. Use Russian and related forms later as a blind external challenge. It makes historical underdetermination something you can experience from both sides of the dig.

### 06. A campaign you win by changing what everyone knows

Compile missions out of distinctions between private knowledge, public evidence and common knowledge. A victory might require two people to know that the other could have known something yesterday.

> The Haskell code is a straightforward encoding of the puzzle, using Haskell's functional programming facilities (including lists and comprehehnsions) to encode a brute force search.

[Oleg: Formalization of two Puzzles Involving Knowledge · Ehud Lamm, 2003-01-27](http://lambda-the-ultimate.org/classic/message5617.html#5617)

McCarthy's epistemic puzzle fits a small enumerated space. Nested observation histories explode in a running campaign with imperfect witnesses. With inspectable agent transcripts and a game-state oracle, private observations and actual events can be reconstructed separately.

Use symbolic partitions in Lean and explicit finite runs in Rust as independent semantics. Generate playable puzzles with a shortest public announcement, hand agents partial transcripts, and verify that every indistinguishable world satisfies the declared victory condition. A pair of surviving counterworlds defeats the win. This opens game design around diplomacy, tacit coordination and discovery without omniscient narration.

### 07. Evolve the alphabet an architect builds with

Run an artificial architectural tradition in which a population inherits the operations for making buildings. Useful inventions change which later buildings are cheap to imagine.

> A large scale application, included in the presentation, concerns the development in GENETICA of a novel architectural design language named G-CAD.

[Genetic Evolution of Novel Entities Through Composite Abstractions · Patrick Logan, 2003-10-18](http://lambda-the-ultimate.org/classic/message9223.html#9223)

GENETICA already evolved generation scenarios and had G-CAD. A convincing cumulative culture needs a way to tell whether an inherited operator genuinely enlarges reachable designs under a budget. GPU search plus cheap persistent lineage storage changes the viable unit of experiment from one design to several generations of a design language.

Let GPU populations design bridges, vaults and settlements against load and access models. Freeze one generation, remove one invented primitive and rerun descendants with matched search budgets. Compare feasible new forms and transfer to unseen terrain. Keep ancestry and the mechanical counterexamples in fn. One could study cultural ratchets in a medium where every artifact and every design lesson survives.

### 08. An executable score for seeing time

Invent a two-dimensional notation for concurrent behavior with the discipline of music engraving. Spacing, grouping and alignment can carry executable meaning, including where a performer has freedom.

> Correctly-sized and justified symbols tell deeper logical connections between parts of music.

[Children’s Understanding of Process and Robot Behaviors · Oleg, 2001-10-30](http://lambda-the-ultimate.org/classic/message1926.html#1944)

The Flogo discussion began with children's robots. Oleg's reply caught a harder issue in Max diagrams and MIDI: spatial arrangement itself communicates relationships a linear event stream loses. Ember can drive the same timing experiments through a simulated body and a hardware-oriented language, with recorded event times on both sides.

Design a score for a robot ensemble and a polyrhythmic game. Give the parser a semantics in timed partial orders. Move a mark, engrave again, inject bounded clock error, and compare the admissible performances with a reference enumerator. A blind reading trial measures whether people can predict the changed synchronization. This would give spatial programming a literacy with its own compositional rules.

### 09. A mathematical instrument you can take apart while playing

Make every visual object in a live mathematical atlas simultaneously a diagram, a numerical experiment and an inspectable typed expression. A geometer could change a construction by dragging its singularity.

> The languages are there but not the combination, not yet.

[Vital: A Visual Interactive Typed Applicative Language · Mark Evans, 2003-11-13](http://lambda-the-ultimate.org/classic/message9858.html#9880)

Vital offered a live applicative sheet. The thread identified the hard combination of graphics, numerics, symbolic algebra and typography, and noted missing types in the Haskell dialect. Obend already has certified numerical enclosures, and a resident image can keep an object alive while its notation changes.

Fuse an obend geometry kernel, a symbolic term graph and an editor preserving stable subterm identities. Drag a conic across degeneracy. A second evaluator checks the symbolic classification and numerical enclosure before and after, then verifies that editing the printed construction round-trips to the same object. Mathematicians could publish instruments with knobs that find the limits of their own claims.

### 10. An apprenticeship that asks for the missing demonstration

Teach a fictional machine a craft by doing it in front of it. When two plausible learned procedures disagree, it builds the workpiece on which a demonstration will settle the matter.

> Henry Lieberman ported his classic Tinker system to the Macintosh so that he could give a live demonstration at the workshop.

[Programming by Demonstration · Ehud Lamm, 2001-07-29](http://lambda-the-ultimate.org/classic/message1600.html#1600)

Pygmalion and Tinker had live examples. The long tail is knowing which unspoken conditions distinguish a technique from a lucky sequence of hand movements. A simulator can now manufacture thousands of discriminating examples on demand and reset the workpiece to precisely the point of disagreement.

Make a workshop with observable tolerances, reversible tools and hidden test pieces. Synthesize competing interpretable procedures from traces, search for a separating workpiece, and count demonstrations to successful transfer into a differently laid-out workshop. The checker replays both hypothesized procedures on every challenge. It could let players transmit skills between cultures whose tools and vocabularies differ.

## Libraries you can enter

<a id="find-11"></a>

### 11. Greek Clangs, the language you navigate by turning

Resurrect the unbuilt programming-language sketches inside ZigZag. Here a program's storage, paths of evaluation and the dimensions along which its author walks are all part of the same cell space.

> You could have a standard spreadsheet, or you could have a cube, a ring, strips that stuck out away from everything else, or whatever.

[Ted Nelson's ZigZag · shapr, 2004-09-01](http://lambda-the-ultimate.org/node/233#comment-1704) · [Archived thread](https://web.archive.org/web/20230928085532/http://lambda-the-ultimate.org/node/233#comment-1704)

A contributor describes designing cursors and historical access, then leaving as the project fractured. The proposed Greek Clangs are explicitly identified as sketches. A persistent object image and enough agents to implement independent visualizers make the neglected language sketches tractable on their own terms.

Build a dimensional evaluator in obend. Rotate from the call chain to the genealogy of values, then to version ancestry. Let two visitors splice different dimensions concurrently. Compare every traversable rank and step of execution with a slow graph interpreter, including cycles and deleted cells. An operating environment could let a programmer navigate a computation with the dexterity of playing a spatial instrument.

### 12. A hypertext machine that can host a civilization of tools

Finish the Tektronix experiment at the scale of an entire workshop. Give a debugger, score editor, simulator and proof assistant the same persistent objects, links, versions and contexts.

> I can remember reviewing Smalltalk primitives with Norm as we searched for a way to get Smalltalk to talk to that server.

[HypertextAbstractMachine · C2 revision, September 24, 2003](https://wiki.c2.com/?HypertextAbstractMachine) · [Page text](https://c2.com/wiki/remodel/pages/HypertextAbstractMachine)

Ward Cunningham remembers getting across the Magnolia image boundary through file I/O. A research server and a beloved workstation made an awkward inheritance for product teams. The existing event log and multiple language runtimes give each client a durable shared history and a genuinely independent implementation.

Give fn a hypertext instruction set, then build independently implemented clients with incompatible local representations. Suspend a diagram mid-edit, edit its linked theorem from another image, partition the network, and compare the reachable anchors and versions against a reference transition system. It would be possible to preserve a working intellectual environment after its last workstation dies.

### 13. An argument with two incompatible, editable reading orders

C2 editors actually took the same Singleton debate apart and put it back together differently. Build a medium in which a threaded exchange, a continuous essay and a counterargument can all remain live views of the same material.

> Since I not-so-humbly disagreed with using hypertext, I turned SingletonPattern into DocumentMode by glomming together what Jon did and removing the signatures.

[HyperHyperTextWiki · C2 revision, June 25, 2004](https://wiki.c2.com/?HyperHyperTextWiki) · [Page text](https://c2.com/wiki/remodel/pages/HyperHyperTextWiki)

Splitting the page lost the experience of reading the whole. Merging it back removed signatures. The concrete failure was an editorial choice that destroyed another person's work in a different dimension. Fine-grained event histories and inexpensive text alignment make competing editorial editions recoverable down to the level of a claim.

Assign durable identities to claims, replies, editorial joins and attributions. Have independent editors reshape a corpus offline. A checker reconstructs each prior edition, detects an assertion moved under the wrong speaker, and verifies which claims have disappeared from a chosen reading path. A research community could publish rival syntheses without forking its evidence or surrendering its disagreements.

### 14. A quotation that remembers its way home

Implement the stronger wish in the exchange with the CvWiki author. A span of a document knows where it is used, which edition each use meant, and where the reader stood on departure.

> The trick is to add the backlink (or count on the browser's Back feature).

[CommentOnTransclusion · C2 revision, May 4, 2010](https://wiki.c2.com/?CommentOnTransclusion) · [Page text](https://c2.com/wiki/remodel/pages/CommentOnTransclusion)

CvWiki could include whole pages. Anchoring a moving paragraph and supporting reverse discovery across independently edited documents require a history model and an explicit policy for revealing links. Content-addressed versions and scoped capabilities supply the two missing ingredients for stable quotations with selective discovery.

Use fn range identities and capability-scoped inverse indexes. Split a paragraph, move its second half, redact an edition and disconnect a replica. Tests follow each quotation through every permitted version and check that a private annotation does not surface in public backlink queries. This gives scholars a way to ask what depended on a sentence before someone corrected it.

### 15. A counterpoint score for reading novels

Alec Singer actually wrote down the introduction of Pierre using nested operators for viewpoint, tension and character development. Build an instrument for rereading long fiction through recurrent transformations.

> WarAndPeace is my source text, but I have looked at TheTaleOfGenji with similar eyes.

[PatternLanguageForWritingFiction · C2 revision, May 19, 2013](https://wiki.c2.com/?PatternLanguageForWritingFiction) · [Page text](https://c2.com/wiki/remodel/pages/PatternLanguageForWritingFiction)

The notebook had a shorthand and proposed a shorthand for its repetitions. Canonical encoding and the danger of making every book look alike were open problems in the author's own account. Long-context models make proposed encodings cheap to generate. Public-domain editions and independent readers make their predictions possible to contest.

Give independent readers editable rival scores for public-domain passages. Change viewpoint or move an introduction. Test whether a score predicts which previously annotated callbacks become unintelligible on held-out chapters, and compare against shuffled annotations. Preserve differences between readers as data. Authors could improvise on another novel's large-scale form while writing utterly different sentences.

### 16. A field guide to moves mathematicians make before the proof

Let someone browse a mathematical argument by the decision that made it possible: passing to the dual, adding a ghost variable, choosing a better invariant, or changing the space. Record the false starts too.

> Can math be refactored?

[MathPatternLanguage · C2 revision, April 1, 2006](https://wiki.c2.com/?MathPatternLanguage) · [Page text](https://c2.com/wiki/remodel/pages/MathPatternLanguage)

The discussion splits between a HOL-Light proof browser and a catalogue of mathematical judgment. A finished formal proof systematically loses evidence of why one representation was chosen. Proof assistants record partial goals, while cv can recover the alternatives discussed before a successful formalization.

Instrument Lean elaboration histories, then ask swarms to solve matched families via different representations. Hold out a family entirely. Measure whether selecting a named move improves proof discovery at fixed search cost, and use mutants where its hypotheses fail to see if it predicts its own limits. Read a Soviet problem book as a reproducible school of invention, with a working example for every move.

### 17. An artificial ecology that can dispute its unit of individuality

Run organisms, colonies and overlapping institutions as competing coarse-grainings of one digital ecology. Ask when treating a group as a single persistent agent improves prediction under intervention.

> Is an entire school of fish a MetacellularOrganism ?

[MetacellularOrganism · C2 revision, November 9, 2014](https://wiki.c2.com/?MetacellularOrganism) · [Page text](https://c2.com/wiki/remodel/pages/MetacellularOrganism)

The thread could offer incompatible candidate criteria such as common interest, reproduction and persistence. Its fish-and-snail example exposes how little merely sharing a boundary says. Parallel ecological simulations now make member-swapping and lineage-level control experiments affordable on the same initial population.

Evolve purely digital creatures with communication, fission and partner choice. Fit causal models at individual and group scales, intervene by exchanging members, then measure out-of-sample predictive gain after charging for model complexity. Use an uncoupled aquarium as a negative control. You get experimental grounds for deciding whether a software swarm, a guild or a symbiosis has acquired a history of its own.

### 18. A geometry lab for worlds made of links

Treat a hypertext's navigability as a geometric observable. Construct two libraries with the same page count and mean outdegree, one a good place to think and the other a maze.

> In 1997 LeoEgghe (LEgghe) wrote an article on the "FractalAndInformetricAspectsOfHypertextSystems".

[FractalDimensionOfaHypertextSpace · C2 revision, September 19, 2014](https://wiki.c2.com/?FractalDimensionOfaHypertextSpace) · [Page text](https://c2.com/wiki/remodel/pages/FractalDimensionOfaHypertextSpace)

The C2 discussion asks which links count. Its proposed statistic depends on only two global quantities, so it gives an identical score to deeply different neighborhoods. C2's downloadable page graph and historical crawl snapshots supply a navigable specimen far larger than a hand-built example.

Generate degree-matched graph families, then rebuild actual wiki revisions. Compare growth of metric balls, cover times and success at blind concept-finding with human path traces. A permutation test asks whether any metric predicts navigation after controlling for word clues. This could make the design of an intellectual neighborhood as experimentally tangible as the design of a game map.

### 19. An operating system with a movable hole in it

Take Oleg Kiselyov and Chung-chieh Shan's zipper OS literally. A user can select a suspended process together with just the environment it needs, move the whole context, and plug a different computation into its hole.

> Systems programmers do use contexts whether they are aware of that or not.

[CONTEXT07. Delimited contexts in OS · Oleg, 2007-06-02](http://lambda-the-ultimate.org/node/2276) · [Archived thread](https://web.archive.org/web/20250215235646/http://lambda-the-ultimate.org/node/2276) · [Kiselyov’s zipper file server](https://okmij.org/ftp/continuations/zipper.html)

The paper recognized a common structure in checkpointing and filesystem snapshots. Open devices, shared names and pending interactions complicate cutting a real computation free. Fn supplies resumable histories and svenvs supplies an independent checker boundary one can carry between images.

Make a persistent image in which directory, evaluator and device-model contexts implement the same typed plug operation. Cut out a running editor during a file exchange, transport it, and compare the resumed visible trace with an uncut run. The contract must identify each external endpoint needed to make that comparison valid. It offers an account of what it means to transplant an activity, including its unfinished world.

### 20. A language family capable of losing organs

Build a language ecology where whole features can disappear while old experiments keep running. One fork can give up mutation, another can discard call stacks, and a third can import a discovery from both.

> Do programming languages really need to have life spans?

[TinkerType · jon fernquest, 2002-09-30](http://lambda-the-ultimate.org/classic/message4493.html#4494)

A TinkerType reply points out that shrinking a language with users incurs permanent interoperability costs. Another recalls the labor involved in reviving SHRDLU after MacLisp. A swarm can maintain many related interpreters while the binary-oracle techniques from don measure whether an old specimen still behaves the same way.

Use a family of small interpreters with explicit common fragments. For a shared historical application, automatically find its smallest inhabited dialect, transport it across a deletion and replay a historical experiment. When transport fails, emit the minimal program that distinguishes the two languages. Programming-language evolution would gain fossils, viable descendants and observable extinction events.

## Mathematics with a running interior

### 21. A microscope for singularities that declines impossible observations

Program with what can be observed about a continuum. Paul Taylor's Abstract Stone Duality makes an equation's solution interrogable even when returning a particular floating-point root would misrepresent the mathematics.

> The zeroes are captured, not as a set, but by higher-type modal operators.

[A Lambda Calculus for Real Analysis · Paul Snively, 2010-02-16](http://lambda-the-ultimate.org/node/3831) · [Archived thread](https://web.archive.org/web/20181226130737/http://lambda-the-ultimate.org/node/3831) · [Taylor on stable zeroes](https://paultaylor.eu/ASD/lamcra/stabzero.html)

In Taylor's example a function may hover near zero, or touch the axis without crossing. Faster root finding leaves that distinction intact. The missing instrument is a usable language of observations over families of such functions. Ember has an interval-proof pipeline and hardware targets that make the cost of each additional bit of evidence measurable.

Build an ASD fragment with an exact-real oracle and an obend interval back end. Sweep a family through a tangency. For each emitted existence or exclusion claim, check its finite witness, then adversarially extend the still-unread input digits. Compare with analytic cases having known stable and unstable zeroes. A scientific plot could say exactly which change in topology the measurements entitle you to see.

### 22. Discover conservation laws of software

Take the reply to Atkey seriously in the reverse direction. Treat live storage, work or information flow as a discrete field over configurations and search for a potential whose changes explain resource use.

> Is anyone aware of work in the opposite (generating program invariants via traditionally physical means) direction?

[Conservation laws for free! · Dave, 2014-10-28](http://lambda-the-ultimate.org/node/5078#comment-82806) · [Archived thread](https://web.archive.org/web/20240225160850/http://lambda-the-ultimate.org/node/5078#comment-82806)

The paper derives physical laws from types. The commenter offers an allocation-field intuition for mutual recursion. Ordinary profilers show individual trajectories and rarely identify when a local potential can exist globally. Obend supplies inspectable local rewrite rules and a concrete target cost, so an alleged physical analogy can be tested on every permitted transition.

Make a symbolic laboratory for interaction nets. On finite rule families derive candidate potentials from the nullspace of the transition matrix, lift them to Lean statements about all reductions, and feed back a cycle with nonzero circulation when lifting fails. Test whether certified potentials predict space under schedules withheld from induction. It could turn compiler space analysis into a source of new mathematics about computation.

### 23. A microscope whose lenses are themselves patterns

Join Barry Jay's two lines of work. A running system discovers an unfamiliar object's structure, writes a pattern for it, and can then inspect and transform the structure of that pattern.

> The biggest criticism of FISh was that its shapes were static.

[Pattern Calculus · Barry Jay, 2009-12-01](http://lambda-the-ultimate.org/node/3695#comment-52603) · [Archived thread](https://web.archive.org/web/20231209182516/http://lambda-the-ultimate.org/node/3695#comment-52603)

The author explicitly proposes dynamic shape analysis with bondi. A later reply identifies variable capture as a difficulty in matching cases against cases and points to the S/F factorisation calculus. An existing interaction-net reducer and GPU backend make it affordable to test dynamic shapes on data that really changes representation.

Compile adaptive operations over ragged meshes, sparse tensors and program fragments. Make a Rust factoriser and a Lean evaluator agree on generated structures up to renaming. Try structurally distinct extensionally equal functions and require the test to preserve precisely the observations the language publishes. A simulation could invent an efficient representation for a new species of data while it is still running.

### 24. A language whose equivalence proofs are playable opponents

Inhabit Eriskay's game semantics. A proposed optimization becomes a two-player arena where an opponent tries to tell two objects apart through legal conversations.

> What kind of code could I expect to write with the language?

[Eriskay: a Programming Language Based on Game Semantics · Sean McDirmid, 2008-03-12](http://lambda-the-ultimate.org/node/2716#comment-40658) · [Archived thread](https://web.archive.org/web/20220120235150/http://lambda-the-ultimate.org/node/2716#comment-40658)

A reply supplied a tiny cyclic mutable list. The author explained why even ground store cells do not license arbitrary first-order references. That exchange locates exactly where the game's rules acquire teeth. Finite strategy search, a mechanized metalanguage and cheap synthesis of rival clients now fit in one experiment.

Build a higher-order object fragment and a game engine that can synthesize a distinguishing client for inequivalent implementations in a finite arena. Try allocation hoisting with callbacks and shared state. Replay an alleged winning trace in both interpreters, or check a bisimulation for the bounded arena. One could teach observational equivalence by playing against it and discover language features by extending the opponent's moves.

### 25. Select a pixel and ask for the least world that explains it

Turn trace slicing into a scientific instrument for a simulated nervous system. Select a foot slip in a fly video and obtain the least fragment of a recorded computation sufficient for that observation under the chosen semantics.

> The key to the algebraic characterization is to recognize two order structures, one on source program fragment, and the other on traces.

[Imperative Functional Programs that Explain their Work · gasche, 2017-05-25](http://lambda-the-ultimate.org/node/5436) · [Archived thread](https://web.archive.org/web/20230524234814/http://lambda-the-ultimate.org/node/5436)

The cited work reached mutable references and exceptions. Moving to contact events, numerical kernels and feedback requires precise meanings for a hole in the input and a hole in the observed movie. The fly simulation already puts a full connectome behind a moving body. That supplies a concrete effect whose ancestry crosses an unusually deep stack.

Instrument chreatures at event and neural-block boundaries. Supply a forward partial evaluator and a backward slicer. Exhaustively check their adjunction on finite circuits and replay complete slices on larger runs. A retained edge that can be removed without changing the partial observation defeats a minimality claim. The viewer could distinguish an explanation of this run from a causal hypothesis, then design the perturbation that tests the latter.

### 26. An observatory for mutually alien sciences

Give an ecologist, an archivist and a player three incompatible ontologies of one simulated estuary. Make the available translations executable and let people discover facts that disappear in transit.

> We also show that ologs can be aligned or connected together into a larger network using functors.

[Databases from finite categories · Charles Stewart, 2017-05-24](http://lambda-the-ultimate.org/node/5435) · [Archived thread](https://web.archive.org/web/20230524150429/http://lambda-the-ultimate.org/node/5435)

The olog paper supplies mappings between conceptual schemes. A scientist still has to decide what the mappings mean when one vocabulary distinguishes two things another collapses. Machine-checkable functors and a shared simulated world let independent language designers disagree about their ontology while consulting the same events.

Use finite categories with executable data migrations. Plant a phenomenon detectable only by combining a tide record with a creature's observations. Check commuting diagrams, exhibit the fiber of ambiguous inverse translations, and predict which new measurement would distinguish the alternatives. It makes the formation of a shared scientific vocabulary into a game with real epistemic consequences.

### 27. A machine that invents memory out of recomputation

Accept an optimization problem and a hard memory budget. Discover the moving frontier of a dynamic program and the cheapest way to reconstruct the discarded past for an actual witness.

> Calculating dependencies between matrices and matrix-cells is what I am currently working on.

[DPROG · Thomas Mailund, 2003-04-11](http://lambda-the-ultimate.org/classic/message6437.html#6493)

In reply to several one-screen macro implementations, DPROG's author explained the real constraint: the square or cubic tables would not fit and the path still mattered. That is a pebbling problem hidden inside algorithm design. A GPU with a fixed memory ceiling and an independent high-level evaluator give the search a meaningful cost and a correctness oracle.

Search over decompositions, checkpoints and Hirschberg-style path recovery. Use GPU kernels for the candidate schedules. Independently check the peak live set, optimal value and witness against full tables on small instances, then require solvable instances larger than device memory. The same economics applies to reconstructing huge proof searches, differentiating simulations and recovering a creature's developmental history.

### 28. A reversible machine that issues a receipt for forgetting

Give a live image an explicit budget for erasure. A process can reverse a computation, keep history, recompute, or discard information through a named boundary. A user can inspect which choice paid for each forgotten fact.

> You'd have to get rid of DUP and DROP.

[Reversible Garbage Collection (and more) · Michael Vanier, 2003-09-12](http://lambda-the-ultimate.org/classic/message8696.html#8717)

Psi-Lisp, Janus and reversible specification languages already existed. The Forth reply exposed the everyday design problem of what an ordinary stack operation promises. Linearity alone does not settle reversibility. A linear source calculus and an RTL target let the experiment follow an erased value all the way down to a wire.

Compile obend nets to reversible gates with explicit clean ancillas. Run a persistent game economy forward, uncompute private intermediates and verify restoration of all designated wires. Compare history size, recomputation and erased bits on equivalent algorithms. These are logical costs; measuring dissipation requires a physical device. One could design software whose trade between memory, time and irreversible loss is visible at the language level.

### 29. A geography that emerges from linear names

Make the sole outstanding use of an object a place where its computation can live. Moving computation toward a name then becomes a change of geography with a semantic explanation.

> This (beautifully written) thesis describes a novel way to represent programs for automatic distributed execution.

[Implementing Distributed Systems Using Linear Naming · Luke Gorrie, 2004-03-26](http://lambda-the-ultimate.org/classic/message11649.html#11649)

Bawden's thesis offered a representation, while the readers were still asking for implementations. Replication, locality and a failed move all put pressure on the meaning of a unique use. Fn's disconnected histories and obend's linear rewriting provide two ways to account for where ownership went during migration.

Construct a live distributed graph reducer. Move a task, cut its connection, and let replicas encounter both old and new locations. A reference calculus checks uniqueness and trace equivalence under explicit delivery assumptions. Charge actual messages against stationary and ordinary work-stealing baselines. A program could acquire the space-time shape of the machine it inhabits without having its author assign every actor to a host.

### 30. An object can negotiate its own future species

Take Agora's reifying messages and the reply's exclusive dynamic inheritance. Objects can acquire new behavior under laws about future combinations, including extensions invented after the object was born.

> Basically, you can specify that two mixins cannot be extended together.

[Agora: The Story of the Simplest MOP in the World - or - The Scheme of Object-Orientation · Sean McDirmid, 2011-04-03](http://lambda-the-ultimate.org/node/4219#comment-65219) · [Archived thread](https://web.archive.org/web/20160304084316/http://lambda-the-ultimate.org/node/4219#comment-65219)

Prototype systems made extension easy. Interacting extensions could invalidate assumptions inside an object whose author never saw the combination. Open-recursive prototypes already exist in obend, and agents can supply genuinely unanticipated extensions to a frozen base.

Build a population of obend objects carrying executable extension protocols. Agents invent mixins for movement, observation and reproduction in a digital ecosystem. The checker constructs a permitted extension or returns a minimal incompatible pedigree, then validates encapsulation across all admitted chains for a bounded community. Open worlds could acquire new kinds of inhabitants while retaining meaningful laws about their ancestry.

## Things to discover with bodies, instruments and signals

<a id="find-31"></a>

### 31. Recover the missing workshop of a violin maker

Run the historical luthier's straightedge-and-compass language backwards from outlines of instruments. Search for plausible *families of construction practices* and for places where two workshops made indistinguishable choices.

> The programming metaphor is entirely Euclidean, involving straightedge and compass constructions, with few (if any) numbers, and no Cartesian equations or grid.

[Functional Geometry and the Traité de Lutherie · bashyal, 2014-04-03](http://lambda-the-ultimate.org/node/4915) · [Archived thread](https://web.archive.org/web/20221205110942/http://lambda-the-ultimate.org/node/4915) · [Mairson’s construction language](https://www.cs.brandeis.edu/~mairson/Papers/ICFP062-mairson.pdf)

Mairson already encoded Denis's constructions. A finished outline rarely singles out one construction, and digitization error can make a seductive geometric fit meaningless. Digitized outlines, exact geometric predicates and a swarm that can search many candidate constructions make blind attribution a realistic experiment.

Give the swarm period-appropriate primitives and blinded scans. Infer construction families from part of each outline, check every claimed incidence by exact geometry, predict withheld arcs and compare errors to a flexible spline with the same description budget. Carry ambiguities forward into a playable virtual workshop. One could recover executable traditions from surviving objects, and compose new instruments in a historically intelligible idiom.

### 32. Build a spacecraft whose manual is its imagination

A simulated research vessel runs a model of its hidden machinery. Its crew issues intentions over possible internal states, and the craft designs an observation when two diagnoses imply different next actions.

> Whereas reactive languages like Esterel focus on manipulating signals, RMPL works by manipulating (potentially hidden) system states.

[A Reactive Model-based Programming Language for Robotic Space Explorers · Allan McInnes, 2009-07-07](http://lambda-the-ultimate.org/node/3480) · [Archived thread](https://web.archive.org/web/20230605231631/http://lambda-the-ultimate.org/node/3480)

RMPL already compiled models to hierarchical constraint automata. The thread mentions an embedding rewrite and a shift toward applications. Shared interpreters for dynamics, diagnosis and mission design still have to agree about what a state means. The same machine can now run a fleet of counterfactual ships, while obend's numerical enclosures can distinguish an impossible reading from a rare one.

Construct a long-duration ice-moon observatory game. Secretly degrade one thermal path or bias a sensor, let the craft propose a reversible diagnostic, and check whether its predicted observation branches separate the hidden states. Score science returned per unit of heat and time against a clairvoyant planner and a fixed checklist. A player could discover genuinely new diagnostic maneuvers and publish them as programs other crews can run.

<a id="find-33"></a>

### 33. An inverse planetarium for things that almost never happen

Point at an observation and explore the measure of whole histories that could have produced it. A world with deterministic reflections, discrete choices and continuous latent variables needs more than a table of likelihoods.

> Preimage functions are generally uncomputable, so we derive an abstract semantics.

[Running Probabilistic Programs Backwards · gasche, 2015-08-01](http://lambda-the-ultimate.org/node/5215) · [Archived thread](https://web.archive.org/web/20231203213644/http://lambda-the-ultimate.org/node/5215)

Dr. Bayes already rendered photons constrained to an aperture. The reply about HANSEI pinpoints the scaling question: how to steer inference when many bounces separate the choices from the evidence. Measure theory in a proof assistant and parallel interval evaluation give complementary tools for checking a rare-event sampler.

Use obend interval kernels to bound preimages for a hidden light source, then an astronomical occultation with a partially observed clock. Compare posterior masses against exact low-dimensional integrals, test frequentist coverage on synthetic scenes, and measure work to resolve equal-mass rival explanations. Specify the observation kernel for zero-measure readings. A hard-SF game could make the discovery of an unseen object a reproducible inverse problem.

### 34. A compiler that chooses what a camera should illuminate

Dan Piponi read a playing card outside a light sensor's direct line of sight. In the comments he asks how many independent illumination patterns a camera needs. Make the choice of the next pattern a programmable question about identifiability.

> You can probably do it with fewer frames.

[Dual Photography Part II · sigfpe, 2005-07-19](https://blog.sigfpe.com/2005/05/dual-photography-part-ii.html)

His setup worked. Compressing the measurement basis requires assumptions about spatial coherence that fail on some scenes, and ambient light matters in the follow-up exchange. A programmable renderer can produce pairs of scenes known to differ in exactly one respect, a control unavailable from the two photographs alone.

Build an optical bench in a renderer with calibrated public light-transport captures as a second oracle. Compile a desired scene distinction to an illumination sequence. A matrix-rank or interval certificate demonstrates identifiability in the stated model. Matched scenes hiding different cards test which claimed reconstructions exceed the evidence. One could author a measuring instrument by describing which pairs of worlds it must tell apart.

### 35. A paleontology of creatures evolved under the wrong laws of physics

Run the same lineage through a family of worlds with different contact solvers, limb budgets and gravity. Study whether a gait is a genuine adaptation or an artifact of its world's numerical physics.

> Similarly, what if impact on landing could cause damage?

[breve: a 3D simulation environment · Frank Atanassow, 2004-08-07](http://lambda-the-ultimate.org/node/165#comment-1122) · [Archived thread](https://web.archive.org/web/20240221103306/http://lambda-the-ultimate.org/node/165#comment-1122)

A breve user watched low gravity select spectacular long-legged cartwheels and immediately suspected free torque. A single simulator cannot settle that suspicion. Ember already has closed-loop body simulation and a second engineering tradition of differential testing against an independent oracle.

Run digital organisms across GPU worlds and independent integrators, charging actuator work. Freeze genomes at branching points and transplant parents and descendants into blind physics variants. Measure which locomotor inventions retain advantage under refinement and which vanish with a particular contact law. You could excavate a lineage and discover a bug in an extinct universe from its descendants' anatomy.

### 36. Program the moving forest, including what went unheard

Write a program over a geographical phenomenon such as a dawn chorus or a moving fog bank. The runtime selects where to listen, tracks its changing region and represents missing observations.

> A region stream might represent the set of sensor values across all nodes in an area or the aggregation of sensor values within that area.

[Region Streams: Functional Macroprogramming for Sensor Networks · Ehud Lamm, 2005-02-03](http://lambda-the-ultimate.org/node/517) · [Archived thread](https://web.archive.org/web/20250915045708/http://lambda-the-ultimate.org/node/517)

Regiment's announcement described a restricted implementation. A fold over a region has no obvious physical meaning if instruments sleep, migrate, disagree about time or never receive a message. Recorded sensor fields and delay-tolerant histories let a language implementation be evaluated against data it was never permitted to see.

Build a virtual field station against recorded soundscapes or weather fields. Hand implementations the same sparse, asynchronous observations and radio budget. Require a support map for each aggregate, evaluate area and timing errors against withheld instruments, and compare with a centralized observer charged for the same samples. That is a language in which scientific sampling strategy itself can be distributed, edited and replayed.

### 37. A laboratory with a switch for the logic of observation

Implement a finite fragment of Döring and Isham's proposal that a physical theory interprets a language in a topos. The same question can be evaluated against classical states or against a family of compatible measurement contexts.

> Also, one of the key ideas of their papers is that translation between different local languages of different toposes is central to understand physical systems.

[A Topos Foundation for Theories of Physics · renaud, 2007-03-21](http://lambda-the-ultimate.org/node/2143#comment-27042) · [Archived thread](https://web.archive.org/web/20221207212154/http://lambda-the-ultimate.org/node/2143#comment-27042)

The thread saw the PL connection in translation between local languages. Internal truth varies with the context, so a conventional simulator that quietly chooses one global assignment erases the interesting result. Finite exact linear algebra and machine-checked categorical constructions make small contextual experiments possible without a quantum device.

Use a finite contextuality scenario with a known obstruction to global assignment. Construct its presheaf of local outcomes, implement restriction maps, then exhaustively check local consistency and search for a global section. Run the same source queries on a classical control where the section exists. A physicist could step through a failure of global description as concretely as a programmer steps through evaluation.

### 38. An observatory programmed by the demands made of it

A request for information can cause an instrument to attend, refocus or move. David Barbour worked his way from lazy webcam access to paired observation and demand facets in the middle of a reply.

> I don't need to turn on that webcam until someone is asking for its value.

[Universal Temporal Concurrent Constraint Programming · dmbarbour, 2010-05-08](http://lambda-the-ultimate.org/node/3941#comment-59700) · [Archived thread](https://web.archive.org/web/20240302032207/http://lambda-the-ultimate.org/node/3941#comment-59700)

A pure data stream can conceal dependencies. Sharing an actuator among demands with incompatible focus and timing requires explicit semantics for whose request affects whom. A capability runtime and deterministic replay can now expose which participant's demand changed a shared instrument.

Build a public telescope simulation whose visitors issue typed demands over fields of view, cadence and exposure. Compile them into schedules, disconnect observers, and check energy use, privacy of requests and satisfaction per visitor against a finite optimal scheduler. Replay counterfactual queues to expose who displaced whose observation. A network of scientific instruments could be programmed through the observations it is collectively trying to make.

<a id="find-39"></a>

### 39. A conservatory for Smullyan's birds

A DX7 owner in the replies connects FM synthesis, Smullyan's combinator birds and competitive creature teams. Take it literally: breed ensembles of audible combinators whose calls transform other calls and whose composition is the music.

> I bought a DX7 a while back, and I can interact with it both like a musical instrument and like a scientific instrument.

[Beyond FRP: physics-inspired programming abstractions? · Rabi Alam, 2009-03-18](http://lambda-the-ultimate.org/node/2913#comment-47726) · [Archived thread](https://web.archive.org/web/20240301080254/http://lambda-the-ultimate.org/node/2913#comment-47726)

A synth supports embodied exploration, a term reducer supports equational reasoning, and a game gives the combinations ecological consequences. The thread has all three and no shared semantics. An interaction-combinator runtime and sample-level digital synthesis can give every bird both an executable reduction rule and an audible signature.

Build a typed sound-and-reduction engine with a finite performance clock. Breed a bird that imitates another for eight bars, then write a challenger that distinguishes them by supplying a different partner. Check reduction traces and sample-aligned audio, then test blind human recognition of the planted difference. You get an original musical instrument and a competitive scene where a discovered musical trick can also be a theorem.

### 40. An orchestra that can negotiate a missed beat

Start from the correction in the ChucK thread. Explicit musical time and the time an implementation takes to produce the next sample are two different contracts. Make both available to composers.

> I don't see any static analysis discussed.

[ChucK : A Strongly timed language · Matt M, 2009-12-10](http://lambda-the-ultimate.org/node/3710#comment-52956) · [Archived thread](https://web.archive.org/web/20240224202901/http://lambda-the-ultimate.org/node/3710#comment-52956)

The original poster had mistaken strong timing for static real-time bounds. A deadline also depends on hardware, other voices and what a performer is willing to sacrifice under overload. Timing traces from generated kernels and explicit device cost models provide a way to compare logical time with the wall clock that serves it.

Give each musical voice a family of perceptually motivated degradations. On obend GPU and reference audio engines, schedule a score under shrinking budgets. Check sample deadlines, enforce allowed substitutions, and measure deviation against the composer's rhythmic and spectral tolerances. Include a score for which simultaneous demands are provably impossible. A score could say which parts of its identity survive contact with a struggling instrument.

## Games in which the rules are discoveries

<a id="find-41"></a>

### 41. An arcade cabinet with uncountably many possible controllers

A challenge quantifies over every infinite stream of button presses. For a total continuous Boolean referee on Cantor space, exhaustive search really can finish. Escardó gives working Haskell examples and timings on a laptop.

> Can this possibly be done algorithmically, in finite time?

[Seemingly impossible functional programs · Martín Escardó, guest of Andrej Bauer, 2007-09-28](https://math.andrej.com/2007/09/28/seemingly-impossible-functional-programs/)

Compactness makes the result possible. The post's successive algorithms show how badly performance can depend on representation and the order in which a referee demands input. Today's proof assistants can express a total referee language, and a GPU can compare competing representations on families of deliberately pathological games.

Give players a total referee language and an adversarial stream interpreter. Return a winning controller or a finite cover proving none exists, and have Lean check the cover. Plant games that inspect bits at enormous, data-dependent indices to punish any implementation that just tries longer prefixes. Build a puzzle whose solution covers infinitely many plays and which can show the player the finite reason why.

### 42. An opera of incompatible victory conditions

Use Escardó and Oliva's product of selection functions to compose players who disagree on what counts as winning. A conductor can replace one character's valuation and hear the strategy for the whole work change.

> I can't help but feel that this could be used as the basis for a course called "Foundations of Mathematics through Computation".

[What Sequential Games, the Tychonoff Theorem and the Double-Negation Shift have in Common · Marc Hamann, 2010-08-30](http://lambda-the-ultimate.org/node/4037#comment-61569) · [Archived thread](https://web.archive.org/web/20230923105205/http://lambda-the-ultimate.org/node/4037#comment-61569) · [Wadler’s implementation note](https://web.archive.org/web/20230923105205/http://lambda-the-ultimate.org/node/4037#comment-61566)

The tutorial and Wadler's follow-up provide working functionals. Game engines generally wire a fixed utility into a solver and discard the continuation that explains why a local choice was rational. Game oracles and inexpensive synthesis make it practical to try several incompatible valuation functions and test the continuation each one relies on.

Compose a finite campaign of bargaining, musical timing and resource decisions. Independently enumerate the strategy tree and check each chosen move against that player's valuation of its continuation, including ties. Give endless variants continuous finite-observation payoffs and measure how far ahead they actually inspect. A game could make a change of values mechanically audible without reducing its characters to a common score.

### 43. A society whose citizens can invent verbs

Deikto let a player build a sentence from the choices the story understood. Remove the fixed boundary between the writers who define verbs and the characters who need a new one. Let a guild invent a new social act and teach another guild its use.

> Authors use other tools like the Scrypt Editor to specify the behaviour of verbs.

[Deikto user interface in Erasmatron storytelling engine · Neil Madden, 2005-08-27](http://lambda-the-ultimate.org/node/928#comment-9081) · [Archived thread](https://web.archive.org/web/20240416110713/http://lambda-the-ultimate.org/node/928#comment-9081)

The thread corrects its own confusion about player and author interfaces. Putting those together makes verb meaning, permissible participants and consequences all mutable while a story is in flight. Agent populations can acquire conventions independently, and persistent histories preserve the first use and every subsequent reinterpretation of a verb.

Run isolated player communities starting from a tiny social lexicon. Allow a new verb only with executable preconditions, observable effects and a teachable example. Transfer it to a fresh population and score successful coordination on withheld situations, including an intentionally misleading demonstration. A game could accumulate a history of institutions whose vocabulary its original writers never anticipated.

### 44. An academy for inventing games that invalidate their own engine

Make invention of a new card or move a first-class alteration to the language of games. Players gain the power to create a mechanic the original engine could not express, then negotiate its interaction with existing rules.

> So you sometimes have to rewrite the game engine, even without a rule change.

[Multigame A Very High Level Language for Describing Board Games · Felicia Li Svilling, 2005-10-20](http://lambda-the-ultimate.org/node/1061#comment-11171) · [Archived thread](https://web.archive.org/web/20230924202629/http://lambda-the-ultimate.org/node/1061#comment-11171)

Multigame handled a family of board games. The reply about Magic Online explains the frontier: a new card could force the executable substrate to change while the rulebook stayed still. Rule-generating agents give a formal engine a living supply of extensions its implementer did not design.

Let swarms and humans propose operational extensions and adversarial old/new card combinations. Ask an independent finite interpreter for a distinguishing play, ambiguity or loop. For conservatively extended rule fragments prove that every pre-extension play retains its old adjudication. It could support Nomic-like communities that grow mechanics with the precision with which mathematicians grow theories.

### 45. The level designer is on trial too

Build a verification game in which players may repair the specification, prove a theorem, or demonstrate that the entire level is unfair. Reaction time, eyesight and available information become parameters of the claim.

> Further, if there is no solution, i.e. when the program is incorrect, there can be no proof of correctness.

[Verification games: Making verification fun · dmbarbour, 2014-02-07](http://lambda-the-ultimate.org/node/4882#comment-78554) · [Archived thread](https://web.archive.org/web/20240810011409/http://lambda-the-ultimate.org/node/4882#comment-78554)

Pipe Jam made verification obligations playable. A commenter saw that an unsatisfiable puzzle silently punishes the player for a defect in the source problem and proposed turning the machinery on games themselves. A bit-exact RTS oracle and calibrated simulated input delays make claims about a player's abilities independently checkable.

Generate RTS micro-scenarios with observation delays. Have one team synthesize a bounded policy and another generate indistinguishable states requiring different moves. Check both witness forms against the actual game transition function. Blindly mix solvable, impossible and merely mistuned levels. A player could report an accessibility bug with a machine-checkable explanation of why no strategy under their constraints can win.

### 46. A machine shop that learns how you imagine a machine

Hegarty used eye fixations and response time to distinguish accounts of reasoning about pulleys. Turn that around: generate a mechanism and a view of it that separates two hypotheses about what its reader thinks is moving.

> The mental animation process reflects both capacity limitations and limitations of mechanical knowledge.

[Mental animation: Inferring motion from static diagrams of mechanical systems. · Ehud Lamm, 2009-06-18](http://lambda-the-ultimate.org/node/3462) · [Archived thread](https://web.archive.org/web/20220525194610/http://lambda-the-ultimate.org/node/3462)

Mechanical simulation predicts motion. It says little about the order in which a person infers that motion, especially when asked to work backward from an effect. Procedurally generated mechanisms and cheap behavioral instrumentation now allow the stimulus to be chosen to separate hypotheses, trial by trial.

Construct virtual mechanisms and rival cognitive interpreters. Optimize new diagrams for disagreement between models, preregister predicted error patterns, and test predictions on blinded human traces. A reference kinematics solver labels physical answers separately from inferred reasoning paths. This would let notation design draw on experimentally distinguishable models of readers, with applications from sheet music to debugging.

### 47. A geometry book that supplies the drawing that breaks your proof

Read Euclid with a diagram that can move through every admissible order type. When a reader infers that B lies before C, the book either licenses the inference or draws an admissible counterfigure.

> The geometrical relations of interest aren't captured by any particular diagram.

[A Formal System For Euclid's Elements · Matt M, 2010-04-05](http://lambda-the-ultimate.org/node/3899#comment-58390) · [Archived thread](https://web.archive.org/web/20230923113755/http://lambda-the-ultimate.org/node/3899#comment-58390)

System E already modeled diagrammatic inference. A commenter identified the trap of seeing one ordering of collinear points and importing it into the proof when the construction leaves it open. Ember's Euclidean proof-complexity work and exact algebraic checking give both a corpus of contested steps and a way to realize counterfigures.

Encode construction histories as exact orientation and incidence constraints. Let a student mark an apparently obvious fact. The checker validates its licensed role in the proof or emits a second realization that reverses it. Measure how often it catches false steps hidden by the textbook figure. Old geometry books become executable experiments in which seeing and knowing can be systematically pulled apart.

### 48. A population that can explain how it invented a language

Follow the Malice thread sideways to Luc Steels. Let embodied agents invent words for objects and actions, then give them Pitrat-style metaknowledge to inspect and revise the learning procedures that formed their lexicon.

> Producing theoretical results take less coding (and coding is painful) than coding reflective systems.

[Malice: J.Pitrat's constraint satisfaction problem solver. · Basile Starynkevitch, 2009-06-22](http://lambda-the-ultimate.org/node/3449#comment-49540) · [Archived thread](https://web.archive.org/web/20190722222925/http://lambda-the-ultimate.org/node/3449#comment-49540) · [The reply about Steels’s robots](https://web.archive.org/web/20190722222925/http://lambda-the-ultimate.org/node/3449#comment-49535)

Naming games and reflective solvers existed separately. A successful exchange alone cannot tell you whether an agent learned a word, exploited a shared camera bias, or silently coordinated on order of presentation. Embodied simulation, language-capable agents and inspectable multigenerational histories make the word, the body and the learning rule separately transplantable.

Give populations different bodies, partial views and changing tools in a shared game. Preserve language and learning-rule pedigrees. Swap partners and sensors, hold out referents, and compare communication success after transplanting just a word versus transplanting the rule that produced it. This could produce an experimental linguistics of communities capable of becoming their own linguists.

### 49. A shared stage where nobody holds the master script

Build the language the Westworld-tablet thread wanted for negotiating a live performance. Each participant can state which outcomes they promise, which they permit and which choices they reserve for themselves.

> I would like it if programs were represented as a series of independent choices you've made.

[Programming Languages for a Programmable World (what's on those tablets in Westworld, anyway?) · Anders Horn, 2023-01-06](http://lambda-the-ultimate.org/node/5656#comment-96944) · [Archived thread](https://web.archive.org/web/20231203213724/http://lambda-the-ultimate.org/node/5656#comment-96944)

The thread's sharpest reply asks how a system can distinguish a design choice from a background assumption and show the consequences when two choices depend on one another. Capability systems, online ensemble play and model checking make it possible to enforce a reservation of agency even when the script changes.

Run a distributed festival in simulation, then as a multiplayer performance. Give actors private commitments and the audience limited moves. A protocol checker exhibits deadlocked promises, computes the minimum commitments whose revision would reopen a scene, and verifies that reserved decisions stay with their owner. A troupe could compose a playable social institution with negotiated freedom inside the score.

### 50. A signal analyzer for alien cellular matter

Test exactly where signal-processing ideas survive in nonlinear cellular automata. Search for observables whose evolution closes under a simple linear filter even when the microscopic rule is fiercely nonlinear.

> Can you think of a "CA step" as a filter/convolution of the state signal?

[General Purpose Cellular Automata Programming · Michael Walter, 2005-07-14](http://lambda-the-ultimate.org/node/840#comment-7722) · [Archived thread](https://web.archive.org/web/20240628193522/http://lambda-the-ultimate.org/node/840#comment-7722)

The first reply suggested convolution. The next pointed out that most interesting rules defeat a direct linear treatment. Changing what you observe, rather than linearizing the cells themselves, makes a different experiment possible. Enumerating finite neighborhoods on a GPU makes candidate macroscopic laws cheap to kill, while Lean can lift a surviving local identity to arbitrary lattice size.

Use the GPU to discover candidate local observables, then exhaustively check their one-step intertwining relation on the full finite dependency neighborhood. Reject the constant observable and rank surviving factors by information retained. Compare predicted wave propagation against long runs at unseen sizes. An alien material might carry a clean communication channel or conservation law invisible in its raw state.

## Computers with different laws of nature

<a id="find-51"></a>

### 51. An experimental geometry of computational history

Gács and Levin ask what the geometry of a computation can tell us before we choose a machine that performs it. Make histories the objects you can sculpt, compare and race.

> Causal nets are restricted only by determinism (causality) and locality of interaction.

[Causal Nets · Andris Birkmanis, 2005-08-02](http://lambda-the-ultimate.org/node/888) · [Archived thread](https://web.archive.org/web/20230922121347/http://lambda-the-ultimate.org/node/888) · [Gács and Levin’s 1981 paper](https://cs-web.bu.edu/faculty/gacs/papers/causal-nets.pdf)

Their 1981 result includes an obstruction from symmetry. An implementation can accidentally break that symmetry by handing every site an address or imposing a global update order. A GPU graph reducer and an RTL lowering path now allow the same causal history to be measured against physically different notions of cost.

Build a workbench for anonymous local machines. Given a symmetric initial configuration and a requested asymmetric outcome, find an automorphism obstruction or a locally executable net. Compile viable histories to obend and compare depth, cross-section and events across embeddings on different substrates. This could expose hidden clocks and coordinates in alleged distributed algorithms, and turn a Soviet-era line of complexity theory into an experimental science.

<a id="find-52"></a>

### 52. A computer that grows the shape of the computation

Follow the forgotten Blob Machine link. Program a division, movement and reunion of computational regions on an irregular digital sheet. Geometry participates in allocation, communication and recovery.

> Certainly opened my mind to alternate ways of constructing programs.

[Salon des Refusés -- Dialectics for new computer science · naasking, 2016-11-24](http://lambda-the-ultimate.org/node/5392#comment-93536) · [Archived thread](https://web.archive.org/web/20230922152417/http://lambda-the-ultimate.org/node/5392#comment-93536) · [The Blob project](https://blob.lisn.upsaclay.fr/texte/overview.htm)

The Blob work already specified an abstract machine and spatial implementations. A convincing medium must let independent programs inhabit the same sheet and price their collisions, detours and loss of substrate. A commodity GPU can host enough cells to make crowding a real phenomenon, and local-rule kernels let one price every movement.

Run virtual blobs on a GPU with local ports and no global coordinate oracle. Grow a sorter and a routing tree simultaneously, punch moving holes in the fabric, and compare functional results plus latency against undamaged runs. Charge messages by distance and count compaction work. A digital machine could develop organs suited to the problem it has been given and regrow them somewhere else.

### 53. A republic of mutually correcting partial knowledges

Make intervals, assertions with provenance, Boolean choices and perceptual guesses all inhabitants of a propagator language. Any participant can add evidence and later discover precisely which prior conclusions depended on it.

> It overlooks almost three decades of work by the constraint community.

[The Art of the Propagator · Peter Van Roy, 2009-03-25](http://lambda-the-ultimate.org/node/3250#comment-47804) · [Archived thread](https://web.archive.org/web/20240228152523/http://lambda-the-ultimate.org/node/3250#comment-47804) · [Radul and Sussman’s propagators](https://groups.csail.mit.edu/mac/users/gjs/propagators/)

The argument in the thread matters. Constraint researchers already had concurrency, confluence and solvers. Radul and Sussman wanted to know what happens when propagators form the whole language. Their experimental platform existed. Incremental logs supply provenance and retraction, while mature finite-domain solvers supply a strong comparison for the propagation semantics.

Build a distributed star-identification workshop where telescopes, catalogs and lens calibrations constrain one another. For monotone finite domains, compare arbitrary fair schedules with the same least closure. For retraction, compare dependency-directed repair with recomputation from the surviving premises. Plant a wrong catalog star and demand two minimal incompatible evidence sets. The result could be an operating environment for joint inquiry where uncertainty and disagreement are first-class executable data.

### 54. A fractal atlas of the price of randomness

Kozen changes a few branches in a coin simulator and its expected cost becomes a fractal function of the bias. Build a language for designing and exploring the geometry of whole families of random algorithms.

> The principle applies to any closed property, not just equality, and works even when solutions are not unique.

[Coinductive proof principles for stochastic processes · neelk, 2008-09-11](http://lambda-the-ultimate.org/node/2983) · [Archived thread](https://web.archive.org/web/20240419051831/http://lambda-the-ultimate.org/node/2983) · [Kozen’s paper](https://www.cs.cornell.edu/~kozen/Papers/coinduction.pdf)

The paper separates the stochastic process's bounded solution from spurious solutions of its recurrence. Fitting a pretty plot through Monte Carlo averages skips exactly that obligation. Exact rational computation, a proof checker and interactive rendering make it possible to inspect one point on the cost surface down to the argument establishing its value.

Let a player invent entropy-conversion protocols over rational biases. Extract their recurrences and seek the hypotheses for a metric coinduction proof. Check certified bounds against exact truncation plus tail bounds, and paint the parameter regions where a proposed improvement costs more flips. Keep real-arithmetic costs visible. Probability theory could have an experimental instrument in which changing one instruction creates an entirely new mathematical landscape.

### 55. A world computed only where an observer asks a question

Resurrect eduction in pLucid as a medium for exploring a history with several dimensions. A value lives at a context such as place, year and hypothesis. Evaluation follows the demands needed to answer just that question.

> pLucid was the first interpreter for Lucid.

[pLucid original interpreter available. · Rahul Gopinath, 2008-03-24](http://lambda-the-ultimate.org/node/2735) · [Archived thread](https://web.archive.org/web/20240414071612/http://lambda-the-ultimate.org/node/2735) · [The pLucid restoration](https://github.com/mpw/pLucid-osx)

Faustini's interpreter survived and a reader repaired it. Bringing the idea to a shared world requires representing and sharing irregular demand regions, including queries that induce nonproductive recursion. A preserved pLucid implementation gives a historical oracle, while memoized persistent storage can share answers among many visitors to the same context.

Make an intensional atlas over an invented archipelago's weather and trade histories. Compile queries into demand graphs over contexts, compare every finite answer with eager full-grid evaluation, and record exactly which cells were forced. Construct queries with the same numerical answer but radically different dependency cones. A researcher could visit counterfactuals with the same interface used to visit places, paying only for the parts of a world a question touches.

### 56. A colony where every function is computable from the inside

Give a colony of mathematical agents a synthetic computability theory and let outsiders inspect its realizers. A statement can be meaningful internally while an outsider needs a different account of how a witness computes.

> It just states that the effective topos is a model of what I am doing.

[Synthetic Computability · andrejbauer, 2007-05-24](http://lambda-the-ultimate.org/node/2265#comment-33606) · [Archived thread](https://web.archive.org/web/20240528203101/http://lambda-the-ultimate.org/node/2265#comment-33606)

Bauer corrected the thread's description of his tutorial. A model, an internal theory and a slide exposition are different things. Maintaining those layers simultaneously in a working environment requires unusual metatheory labor. Independent proof kernels and executable realizers can now be run side by side. That makes the difference between an internal proof and an external witness observable.

Build a small internal language and a realizability interpretation in Lean or HOL. Residents can formulate enumerability and choice problems. Export closed constructive proofs to machines, execute witnesses and compare internal answers with an external semantics on finite cases. Mark the exact axiom at which extraction ceases to promise a realizer. A player could visit alternate mathematical foundations and observe changes in which claims carry computational content.

### 57. The catalogue of all possible toys, modulo renaming

Give combinatorial species an actual design studio. A creator specifies a family by how its structures transport along relabelings, then counts, enumerates, samples and edits its inhabitants at chosen sizes.

> It would be nice to have more results on expressive power.

[Functional Pearl: Species and Functors and Types, Oh My! · Andris Birkmanis, 2010-07-02](http://lambda-the-ultimate.org/node/3962#comment-60674) · [Archived thread](https://web.archive.org/web/20240222071523/http://lambda-the-ultimate.org/node/3962#comment-60674)

The thread asks whether a k-permutation is expressible and why the primitives were chosen. Even atomic versus molecular species tripped experienced participants. Type declarations alone conceal automorphisms and sampling bias. Group-action enumeration on small objects is cheap enough to serve as a second oracle for much faster symbolic counting on large objects.

Build an object language for species, with generators for game maps and modular machines. For small sizes compare labelled counts, cycle indices and unlabelled enumeration against direct group actions. Sample larger toys and test orbit frequencies against the specified distribution. Exhibit any design missing from the grammar. Designers could ask whether a procedural generator has truly explored a family or merely renamed the same object many times.

### 58. A particle chamber for the internal motion of proofs

Follow the recommendation of Guglielmi's deep-inference problems to atomic flows. Trace atomic occurrences through a proof and let a swarm change the flow topology while preserving the theorem.

> This is sad because I've talked about a lot of programs that I'd really like to have written.

[Open problems in category theory and computing science · Luke Gorrie, 2005-03-09](http://lambda-the-ultimate.org/node/562#comment-4572) · [Archived thread](https://web.archive.org/web/20250213103235/http://lambda-the-ultimate.org/node/562#comment-4572) · [Stewart’s pointer to deep inference](https://web.archive.org/web/20250213103235/http://lambda-the-ultimate.org/node/562#comment-4566) · [Guglielmi and Gundersen on atomic flows](https://arxiv.org/abs/0709.1205)

Deep inference already had normalization theory. The labor-intensive question is which cuts and duplications give real compression on a family of arguments and which are removable bureaucracy. Ember has a geometric proof-complexity corpus, four prover ecosystems and the agent quota to explore many local normalizations of the same proof.

Run proof-search tournaments over encodings of Ember's geometry tautologies. Extract atomic flows, try local surgeries, replay each lifted proof in an independent checker, and record sizes with and without sharing. A proposed family-wide speedup must come with a parameterized construction. Finite races yield candidates. It could give proof complexity a working analogue of experimental knot theory, complete with specimens that resist the available moves.

### 59. A bench where you can pick up a higher-order function

Elliott's tangible values let gestures compose pure values, including functions nested inside other functions. Build a workshop of instruments that can be physically handed one another as arguments.

> The citation trail is cold on this work even though it is so awesome.

[Tangible Functional Programming · Sean McDirmid, 2015-10-07](http://lambda-the-ultimate.org/node/2159#comment-90441) · [Archived thread](https://web.archive.org/web/20240721172248/http://lambda-the-ultimate.org/node/2159#comment-90441) · [Elliott’s diagrams and implementation](https://conal.net/papers/Eros/)

The early reply reports sliders, text fields and checkboxes. The algebra was substantially richer than that vocabulary. Picking the right visible manipulators for higher-order values is a research problem in its own right. Inexpensive motion input and an already live typed image make a gesture at a higher-order value a practical interface experiment.

Give a choreographer a gesture recognizer, a transformation of recognizers and a simulator of groups of dancers. Compose them entirely through their live manifestations. The checker reconstructs the typed term from the gesture history and compares observations against textual reference compositions. Test whether independent artists can invent operations absent from the palette. People could learn higher-order programming through the transfer of a practiced physical gesture between instruments.

### 60. A walkable program whose distant landscape tells the truth

A discussion of Soviet graphical languages turned into an account of an actual NeXT financial editor and then a proposal for video-game level of detail in code. Build a world in which walking toward a diagram changes which semantics you see.

> Then a compiler could say if two views were consistent.

[Graphical languages of the Russian space program · Rys McCusker, 2012-06-06](http://lambda-the-ultimate.org/node/4534#comment-70980) · [Archived thread](https://web.archive.org/web/20190824042243/http://lambda-the-ultimate.org/node/4534#comment-70980)

Users of earlier graphic systems found that relationships per screen area collapsed. Hiding an edge at low resolution can make a false independence appear true. Large game traces and clickable proof terms can supply both the distant overview and the independently checkable detail beneath a disputed edge.

Create independently editable views of a distributed RTS engine: protocol, unit behavior, local timeline and heap. At each zoom boundary state which trace properties the coarse view preserves. Inject a cross-region callback that violates an apparent independence. The renderer must show the dependency or produce a checked reason it cannot matter at that level. A team could explore a million-state system at different scales and know exactly what each participant could legitimately infer.

## Old words for machines we still lack

<a id="find-61"></a>

### 61. The ballet that survives the invention of a new body

Make a Labanotation score executable over bodies with different joints, balances and sizes. Ask which relations make a phrase remain the same dance when performed by an unfamiliar body.

> Mainly it is used at theatres to archive ballets.

[Labanotation · Ehud Lamm, 2001-03-29](http://lambda-the-ultimate.org/classic/message1040.html#1040)

Dance notation already preserves works across casts. A notation leaves legitimate choices open, while motion-capture data fixes one person's choices and anatomy. Crossing body plans forces those distinctions into the open. The workshop already has a simulated fly and a body-mechanics pipeline. A radical change of morphology is an executable test case.

Build a compiler from a score fragment to contact, timing, effort and spatial constraints. Have morphologically different avatars perform it. A score reader recovers its mandatory relations from held-out motion traces, while dancers judge blinded whether the phrasing survived. Include scores that a given body genuinely cannot realize. This could give a simulated nonhuman species a repertoire one could teach, reinterpret and archive.

### 62. A computing laboratory in which a hypothesis is a value

Take VMλ's hypothetical views into experimental science. Two numerically equal observations with different derivations can travel through the same computation and disagree on what would happen after an intervention.

> Operationally, a hypothetical view is a value with a representation that indicates how the value was created.

[VMlambda: A Functional Calculus for Scientific Discovery · Ehud Lamm, 2001-08-14](http://lambda-the-ultimate.org/classic/message1673.html#1673)

The original VML was informal and problematic. VMλ already provided a Camlp4 implementation. Provenance must become systematically usable by experiments that import other experiments and mix observations with assumptions. Versioned event histories and an independent prover can retain derivations long enough for another researcher to dispute them by executing an intervention.

Implement competing optical explanations for the same image as first-class values. Compose them with an independently authored instrument and select an intervention on which they diverge. Check each reported dependency and prediction by replaying the recorded constructors and testing on a withheld scene. Researchers could exchange a specimen, a hypothesis and the experiment that distinguishes it from its rival in the same executable form.

### 63. An evolutionary drum school with pupils who can surprise their teacher

A reader evolved rhythms from logic circuits, tried physical drum synthesis and left the experiment when they got a job. Resume it as a culture in which rhythms, instruments and listeners can all change.

> i went on to write code for physical synthesis of drums, but the results didn't sounds very good and then i got a job.

[Fractal Music (and a Personal Introduction) · andrew cooke, 2004-04-17](http://lambda-the-ultimate.org/classic/message11886.html#11908)

Entropy gave the earlier evolution a fitness proxy. A maximally irregular sequence can score well and still be musically inert. A virtual drum with poor acoustics makes even a good rhythm hard to hear. Physical synthesis, GPU evaluation and agent listeners now allow a lineage of instruments to coevolve with a lineage of performers.

Give digital musicians a learnable meter, a physical resonator and a social game of imitation with variation. Track transmitted motifs across generations. Compare against entropy-matched shuffled rhythms and fixed-synth controls using beat prediction, listener recognition and novelty sustained after the originator is removed. The artifact would be a musical tradition with an audible genealogy and experiments about why one of its inventions endured.

### 64. Viron's compiler can ask for the discovery it is missing

Revisit Vaughan Pratt's 1982 shift from computable to definable. Start with a precise definition the machine cannot execute, and let a community progressively discover methods for answering particular observations of it.

> Our position is that exactly this situation holds for effectiveness as well as for performance.

[Five Paradigm Shifts in Programming Language Design and their Realization in Viron, a Dataflow Programming Environment · Vaughan Pratt, 2015-05-10](http://lambda-the-ultimate.org/node/5141#comment-85403) · [Archived thread](https://web.archive.org/web/20241118205752/http://lambda-the-ultimate.org/node/5141#comment-85403)

Pratt returned in the replies and explicitly left part of the burden of effectiveness with the programmer. A theorem prover, a numerical bound and a constructive witness each have a different relationship to execution. A swarm can search for effective refinements while a small frozen checker prevents the search procedure from granting itself an oracle.

Build an image of geometric and combinatorial objects defined by predicates. For each query accept a certified algorithm, a pair of converging bounds or a proof that the current observations cannot distinguish two answers. Benchmark previously stuck queries after a new method is installed. The checker must reject a classical existence proof offered as an executable witness. A mathematics library could get faster and more observable as people discover mathematics, without rewriting its definitions.

### 65. Four ways to break confluence and four kinds of universe

The paper modifies interaction nets in four ways, including competing rules and multiple principal ports. Turn those into four experimental universes in which the source of choice differs.

> INs are a refinement of graph rewriting which keeps only the essential features in the system.

[Non-Deterministic Interaction Nets · Andris Birkmanis, 2005-01-06](http://lambda-the-ultimate.org/node/465) · [Archived thread](https://web.archive.org/web/20220522012849/http://lambda-the-ultimate.org/node/465)

The exchange distinguishes mutual encodability from a formalism feeling natural. Compilers tend to erase the distinction in an expressivity theorem, although the locality, branching cost and causal record of a simulation can be wildly different. Ember's existing interaction combinators remove the cost of building a graph machine before the interesting comparative experiment can begin.

Implement all four calculi side by side in obend. Put the same negotiation or rendezvous game into each. Exhaustively compare possible observation traces on bounded nets, then measure causal depth, forced synchronizations and graph growth of cross-encodings on the GPU. A missing or extra play is a concrete refutation. It would give distributed-world designers a choice of primitives grounded in what their worlds can afford to do.

<a id="find-66"></a>

### 66. A multiplayer mystery in which the author cannot read the solution

Give players private memories and separately held clues. Compile rules such as ‘two independent witnesses could have known this by dusk’ into a public statement with a private proof. The host can adjudicate a discovery without learning who saw what.

> The analysis is modular and compositional, and provides security proofs for an unbounded number of protocol executions.

[Type-Checking Zero Knowledge · Paul Snively, 2008-11-18](http://lambda-the-ultimate.org/node/3099) · [Archived thread](https://web.archive.org/web/20230925201818/http://lambda-the-ultimate.org/node/3099)

The DAA work analyzed symbolic protocols. The reply correctly separates a type-checked communication policy from the security of its cryptographic realization. A game additionally leaks through its public choices and timing. Threshold custody, commitments and recursive aggregation are already available in the workshop, making the relation between game knowledge and proof-system assumptions the central work.

Build a finite epistemic game, a language of permitted public deductions and a zero-knowledge backend with explicit commitments and freshness assumptions. Compare two different secret histories with exactly the same permitted public observations. Check circuit/public-input correspondence, use a simulator for transcript privacy under the stated assumptions, and test which later moves distinguish the histories. Use threshold signatures where a group actually attests an event. A collectively authored game could contain a genuine, verifiable secret held by no single narrator.

### 67. A billion citizens until somebody becomes a person

Create a social simulator whose interchangeable citizens can remain a symbolic population until an observation distinguishes someone. Choosing a protagonist refines the population partition while preserving probability mass.

> Running such loops symbolically takes time sublinear in the domain size.

[Lifted inference: normalizing loops by evaluation · Ehud Lamm, 2009-08-14](http://lambda-the-ultimate.org/node/3566) · [Archived thread](https://web.archive.org/web/20230605230034/http://lambda-the-ultimate.org/node/3566)

Kiselyov and Shan showed how to lift certain probabilistic loops through normalization by evaluation. Relationships, private observations and changing identities can destroy the symmetry on which that speedup depends. Parallel simulation and proof-checked rewrites make it possible to validate each transition between a symbolic population and individually named inhabitants.

Build a city of rumor, migration and elections over relational population types. Derive orbit partitions before and after a named witness acts. Compare exact marginals against enumeration in small cities, and measure time and memory against the number of distinguishable classes as the population grows. A game or social-science lab could treat individuality as an experimentally observable computational expense.

### 68. A live image whose past inhabitants can disagree about the present

A Scheme/Erlang experiment died on the right to redefine a function. Preserve both goods that killed it: immutable environments that processes can share, and patches that a programmer can make take effect in already-running activity.

> The problem is that single assignment prevents the user from redefining functions at the REPL.

[Publishing negative results: single-assignment Lisp · John Stracke, 2008-09-15](http://lambda-the-ultimate.org/node/2986) · [Archived thread](https://web.archive.org/web/20190825152630/http://lambda-the-ultimate.org/node/2986)

Rebinding a name in a new environment left old closures untouched. An ordinary mutable hook gives up the premise that allowed safe sharing. Debugging from outside the language also changes what the experiment establishes. A resident calculus and append-only event histories make distinct generations of the same running image cheap enough to keep around.

Build evolving, explicitly adopted binding worlds. Let old and new agents share a value while disagreeing about which interpretation of a protocol they inhabit. The runtime must compute the adoption boundary, reproduce an old session after a patch and exhibit an interaction that requires a negotiated migration. Patching becomes a model of generations living together, with an experiment for what it means to change a language while people are speaking it.

### 69. An atlas of things that could not happen

Give a simulation an explorable negative history. Ask why two cultures never met, why a theorem is unavailable in this foundation, or why a species never reached an island. Different failures can support the same empty answer.

> The capacity to explain failures and guide the user to a successful query seems awfully useful.

[Explaining database query or constraint-satisfaction failures · Will Benton, 2009-07-02](http://lambda-the-ultimate.org/node/3476) · [Archived thread](https://web.archive.org/web/20240222075633/http://lambda-the-ultimate.org/node/3476)

Database work already produced minimal failing subqueries and constraint explanations. A history with incomplete observations needs to distinguish a contradiction, a barrier in its dynamics and a hole in its records. Modern constraint solvers can return cores, while a replayable game can test whether an alleged repair actually produces the missing history.

Compile finite-world questions to tagged constraints over rules, evidence and observation coverage. Produce minimal obstructions and minimal edits that restore a witness. Replay each witness independently and remove each alleged essential constraint in turn. Deliberately hide a journey to test whether the system confuses absence of a record with impossibility. The medium could let historians and players explore near-misses as carefully as events that occurred.

### 70. An economy of possible effects

Make Warth and Kay's first-class worlds objects of exchange. Participants can lend the consequences of an experiment, take them home and commit a negotiated subset of their interactions.

> It wouldn't surprise me if different worlds could be executed in parallel and synchronized only via STM-like commits.

[Worlds: Controlling the Scope of Side Effects · Carlos Scheidegger, 2008-10-06](http://lambda-the-ultimate.org/node/3040#comment-44336) · [Archived thread](https://web.archive.org/web/20240112031243/http://lambda-the-ultimate.org/node/3040#comment-44336)

Worlds already provided scoped effects. Users immediately asked what a world actually contains. Leaving the machine adds external promises and observers whose knowledge persists after a branch is discarded. Fn and the function-market work provide a concrete economy with durable identities against which proposed cross-world settlements can be tried.

Build a league where rivals temporarily exchange possible game economies. A commit protocol states which resource transfers and observations cross the boundary. Compare replay with a reference model, test joint commits that would create resources, and produce a witness when two experiments cannot coexist after either has been observed. One could play at institutional design by importing a consequence from another polity without importing its entire history.

### 71. An atlas of continuous paths between discrete inventions

Look for spaces in which moving continuously corresponds to an interpretable series of algorithmic inventions. A useful interpolation between two sorts, parsers or controllers would deserve a better explanation than proximity between opcodes.

> To achieve a differentiable system it's necessary to be able to interpolate between things.

[Programming with a Differentiable Forth Interpreter · Ray Dillinger, 2016-06-06](http://lambda-the-ultimate.org/node/5342#comment-92790) · [Archived thread](https://web.archive.org/web/20260313173649/http://lambda-the-ultimate.org/node/5342#comment-92790)

Differentiable Forth already trained slots in program sketches. The reply points out that a jump and an arithmetic instruction have no evident meaningful halfway point. Smooth training can hide discrete mistakes. GPU training can propose paths and obend can evaluate their exact intermediate programs. The search and the verdict can use independent semantics.

Specify a family of programs by typed elementary transformations and observable costs. Let a differentiable search propose paths, decode every milestone to an exact program, then use independent semantics to decide whether it preserves a chosen invariant or crosses a genuine behavior boundary. Compare discoveries with discrete search at equal evaluation budgets. The result could be an experimental topology of algorithms, complete with disconnected regions and surprising paths between known methods.

### 72. A continuation whose shape is an archipelago

Crystal Scheme investigated the meaning of a continuation when argument evaluations are running on different processors. Revive that question for a computation dispersed among machines with wildly different clocks, memory and connectivity.

> Migration across the different processors is achieved through a remote evaluation mechanism.

[Crystal Scheme: A Language for Massively Parallel Machines · Andris Birkmanis, 2005-06-22](http://lambda-the-ultimate.org/node/790) · [Archived thread](https://web.archive.org/web/20260505022905/http://lambda-the-ultimate.org/node/790)

The 1991 work simulated migration strategies. The LtU reply compares the CM-5, Cell and systolic machines. Neither a sequential stack nor a bag of unrelated remote jobs captures an in-flight parallel continuation. A physical processor mesh can now be emulated on the GPU, and three build hosts can exercise the physical migration and latency assumptions.

Make a distributed evaluator with an explicit cut across partially completed branches. Move that cut from a simulated mesh to the build boxes, resume against a new topology and compare completed effects and values with an event-structure interpreter. Inject a slow branch and check which captures require synchronization across the ocean. A person could carry away an unfinished parallel thought, including the obligations binding its separated pieces.

## The ten I most want to see attempted

1. [The missing violin workshop](#find-31). Hide an arc of a real instrument before anyone sees the scan. If a short construction in the maker’s vocabulary predicts the missing wood across several instruments, we will have learned something about a workshop from people who can no longer explain their hands. Even two surviving, incompatible recipes are a discovery if they disagree about where to look next.
2. [The geometry of computational history](#find-51). I want to see a purported leader-election algorithm lose its leader when somebody takes away the addresses the simulator silently supplied. Gács and Levin offer a way to ask which features belong to the computation itself. That question reaches all the way from a symmetry proof to a physical layout.
3. [A town with something to talk about](#find-1). Russian aspect, hearsay and evasive testimony have a reason to matter when you are trying to find out who saw someone leave. Change who was present yesterday and listen for the difference today. I would spend time in that town for the people, and learn the language because I needed it.
4. [The computer that grows its own shape](#find-52). Give two programs the same sheet of local computing cells and let them grow into one another’s way. A sorter that reorganizes around a moving hole while its neighbor continues to route messages would make allocation, anatomy and computation observable in the same experiment.
5. [The Cantor-space arcade](#find-41). An opponent gets infinitely many buttons and the referee asks only finitely many questions on any play. Hand me a game I believe I can win, then hand me a small, independently checkable cover explaining why every possible controller loses. I want compactness to become a move a player learns to recognize.
6. [The ballet that survives a new body](#find-61). A fly and a human can keep the same appointment in musical time. Whether they can perform the same phrase is a much better question. A choreographer, a constraint solver and the movement traces can each identify a different part of what survived the translation.
7. [The mystery whose author cannot read the solution](#find-66). Collective authorship gets interesting when no participant can spoil the story and the players can still demand proof that the reveal was earned. A game makes even a small leak consequential. A player who infers the culprit from the host’s public choices has discovered something both the playwright and the protocol designer need to know.
8. [Smullyan’s bird conservatory](#find-39). Two ensembles sound identical until you add one bird, at which point the challenger can *play* a distinguishing context for the audience. That gives an abstract equivalence problem the repertoire, rivalries and performance practice of a real instrument. The DX7 owner in the thread heard the connection first.
9. [The inverse planetarium](#find-33). A brief disappearance of starlight could be an unseen body or an error in the observer’s clock. I want to fly the second observation that divides those explanations. A planetarium that can account for the probability mass it still cannot resolve gives the player a real scientific decision.
10. [Greek Clangs](#find-11). I want to turn sideways from a running instruction into the history of the very cell I am standing on, make an edit there, and walk back into execution. ZigZag contributors knew what it felt like to program in that space. Reconstructing its lost language sketches would put a genuinely foreign style of thought back within reach.

## Trails for the next hunter

- **Subtext and the cases an editor refuses to let you forget.** The 2007 video prompted an argument about what was actually new. Brandon Moore makes a concrete comparison with Epigram’s case analysis. Recover the two historical interfaces and watch what happens to the rest of a live program when you split one case. The differences in editing behavior are better evidence than stills from either demo. [Subtext 2, Moore’s reply](https://web.archive.org/web/20201109004746/http://lambda-the-ultimate.org/node/2556#comment-38787)
- **Probabilistic programming before it had settled on an interface.** In 2008 Daniel Roy asked whether a Coq library could reason through a loop that halts with probability one. The same thread woke up in 2013 with an argument about retrieving a hundred likely worlds under modular constraints. A next hunter could trace where the almost-sure loop and the bounded interactive query ended up in actual language implementations. [Roy’s question](https://web.archive.org/web/20160428165705/http://lambda-the-ultimate.org/node/3022#comment-44193) · [The 2013 exchange](https://web.archive.org/web/20160428165705/http://lambda-the-ultimate.org/node/3022#comment-74123)
- **The future history of logic programming, written before its fictional past.** Van Emden’s 2008 paper imagined a book review looking back from 2020. The replies go into rational trees, unification and the small interpreter changes that distinguish several execution models. Reconstruct the prediction in its original terms, then look for the dialects where one of those futures actually happened. [The future history](https://web.archive.org/web/20190825165214/http://lambda-the-ultimate.org/node/2745) · [The interpreter reply](https://web.archive.org/web/20190825165214/http://lambda-the-ultimate.org/node/2745#comment-40992)
- **Things an observer can refuse.** In the branching-time debate, a reader immediately brings up CSP’s refusals and asks why the proposed criteria overlook them. Collect the smallest pairs of processes whose equivalence changes when an observer can decline an action. Those would make an unusually good playable museum of competing notions of observation. [The CSP objection](https://web.archive.org/web/20201109032002/http://lambda-the-ultimate.org/node/3291#comment-48319)
- **A 1993 fold that communicates in both directions.** The replies turn O’Donnell’s bidirectional scan into a puzzle about pairing one list with another in reverse order, under a strict bound on recursive calls. Read the offered programs beside their accounts of where the waiting data lives. Is it the stack, a dataflow variable, laziness, or the problem specification that is paying? [The symbolic-convolution challenge](https://web.archive.org/web/20160423192425/http://lambda-the-ultimate.org/node/755#comment-6875)
- **Actually following the TYPES list back through LtU.** A reader asks where the Sangiorgi history of bisimulation came from, and another reader identifies the announcement list. Follow that route into parallel discoveries in modal logic, set theory and computing. Recover examples that the three communities independently considered decisive. [Sangiorgi and the provenance of the link](https://web.archive.org/web/20190721132038/http://lambda-the-ultimate.org/node/2522#comment-37965)
- **Private names across a living federation of interpreters.** Rys McCusker’s closed-worlds thread ran from alpha-renaming through shell pipelines to an implementer who had tried first-class macros for translating Blender scripts and R. The distance between those two ends is the attraction. Look for the point at which an application has to know what kind of interpreter its neighbor is. [McCusker’s thread](https://web.archive.org/web/20190718215616/http://lambda-the-ultimate.org/node/5082) · [Dillinger’s failed design](https://web.archive.org/web/20190718215616/http://lambda-the-ultimate.org/node/5082#comment-83755)
- **An executable publication that can print itself.** A 2003 Neal Stephenson keynote thread contains Luke Gorrie’s Elit, written using itself and printed in the style of Steele’s RABBIT thesis. C2’s John Fletcher independently records where exchanging information through CubicWeb fell over and why he turned to Nepomuk. Follow the surviving source and page layouts beside the failed interchange. What could an executable publication still do after leaving its author’s editor? [Gorrie’s Elit](http://lambda-the-ultimate.org/classic/message7628.html#7663) · [Fletcher’s C2 account](https://c2.com/wiki/remodel/pages/LiterateProgrammingAndTheSemanticWeb)
- **The program committees for other possible disciplines.** A follow-up in the Salon des Refusés thread identifies the five tracks of Unconventional Programming Paradigms 2004. The chemical, amorphous and musical papers invite a search for surviving interpreters, example programs and former users. I followed the Blob reference and left the rest of that workshop on the table. [The proceedings pointer](https://web.archive.org/web/20230922152417/http://lambda-the-ultimate.org/node/5392#comment-93582)
- **Problems that changed shape while their authors were watching.** Gasche’s 2015 list groups open, solved and hard-to-formulate language questions, and already records one change of status involving dependent pattern matching without K. Follow a single question through its subsequent papers and implementations, preserving the counterexamples that forced people to change the question. The live-update and configuration-variation item would be my first trail. [Gasche’s list](https://web.archive.org/web/20190718134148/http://lambda-the-ultimate.org/node/5228#comment-88973)
