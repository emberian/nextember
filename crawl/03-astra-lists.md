# Things worth taking a real crack at

**Astra’s mailing-list and Usenet catalogue · 27 November 2026 · 102 finds**

A Usenet reader found errors in a message meant for aliens. Another solver recovered the gates and missed the clue that the senders counted in base twelve. On another list, a game designer left a supposedly reproducing machine alone long enough to watch it run out of parts. The experiments below carry forward questions like these, where a second observer could discover something the inventor missed.

Each entry pairs an archived discussion with a proposed research object, a way to put it in jeopardy, and what it could make possible. Some of the original machines worked. In those cases the unfinished business starts with what their builders or users could already do. The modern designs and tests are proposals from this hunt. Dates follow the post or its archive timestamp, which can differ by a day across time zones.

[The ten I would most want to see attempted](#ten-bets) · [Fifteen trails for the next hunter](#more-trails)

| Finds | Territory | A question inside |
|---|---|---|
| 1–6 | [Surviving machines and the people who used them](#section-01) | Could you walk off the edge of the Aspen Moviemap and tell which buildings the footage actually constrains? |
| 7–14 | [Soviet machines and schools](#section-02) | What would a ministry have to gain from telling the centre that its plan is failing? |
| 15–24 | [Experimental mathematics](#section-03) | Can a wrinkle in a physical weave settle a question about hyperbolic geometry? |
| 25–32 | [Worked science fiction](#section-04) | What could a tool be made of in five spatial dimensions? |
| 33–37 | [Observatories and first contact](#section-05) | Can you tell a distant stranger how to build an instrument before you share the concept of memory? |
| 38–45 | [Molecular machinery and statistical mechanics](#section-06) | What happens when the factory’s last conveyor has to become part of the thing it is making? |
| 46–54 | [Artificial life and changeable games](#section-07) | Which ancestors could a fossil identify in a universe that can literally run backward? |
| 55–63 | [Mechanical discovery and common sense](#section-08) | Can an animal invent the physical quantity it needs to perceive? |
| 64–71 | [Languages as media](#section-09) | Could an image teach another image how to teach by demonstration? |
| 72–79 | [Fifth-generation computing and its descendants](#section-10) | What would select for an inference machine with a radically different architecture? |
| 80–88 | [Engelbart, Xanadu and collective intellect](#section-11) | Can a performed line of code preserve two incompatible, intentional meanings? |
| 89–95 | [Extropians and SL4](#section-12) | Which skills and obligations survive when two divergent copies of a person reunite? |
| 96–102 | [Cryptographic institutions](#section-13) | Can the privacy of a digital computation be understood by playing it with a deck of cards? |

**Reading the archives.** A Google Groups link identifies a single post. For Internet Archive Usenet files, the number after `#` is an archive record number. A browser may download the entire mailbox. In Scry, look up that exact URL in `mailing_lists.messages.uri` or use the printed `message_key`. Gmane’s `nntp://` links are also exact Scry URIs. Some mirrors omit quoted or surviving reply text that the mailbox retains. The scope here is the archived exchange we could recover.

<a id="section-01"></a>

## Surviving machines and the people who used them

<a id="find-1"></a>

### 1. A film you can cross-examine by leaving the camera track

In a 7 April 1991 argument on sci.virtual-worlds, Michael Naimark explained how the Aspen Moviemap team shot by distance and lined up intersections, and how students later constructed a 3-D Aspen by hand. “Consequently, the end-user can never travel where the camera didn't shoot.” The raw laserdisc transfer survives, complete with reported disc rot. Today's inverse graphics can synthesize the missing views. The strange question is whether the viewer can discover which parts of the reconstructed town history actually determines. [Naimark's reply](https://groups.google.com/g/sci.virtual-worlds/c/ogIvmUkiRMs/m/jOxboL0oGksJ) · [Aspen disk 4, including a 3.1 GB transfer](https://archive.org/details/ASPEN4)

Build two navigable Aspens compatible with the same camera observations. A player walks to a spot where they disagree, asks for the missing photograph that would distinguish them, or asks for a proof that all admissible scenes agree on a particular sightline. GPU inverse rendering proposes scenes. A small checker projects both into the original footage under declared lens, occlusion and noise models. Withhold entire stretches of road and score predictions there. Reject ambiguity witnesses whose supposed disagreement is invisible from the nominated spot. This would give historians a way to publish multiple possible pasts in the same space and experimentalists a way to ask exactly where to place the next camera.

<a id="find-2"></a>

### 2. A town whose public categories can secede and reunite

At WorldCon in 1993, Community Memory offered a kiosk where the author could put one message into many locally created forums. “Anyone can create a forum as a defined area, but messages can be placed into any number of forums by their authors...” In replies, two people could connect but saw nothing, a third succeeded, and he remembered the same software fading at his university. The project also advertised a traveling terminal for nonprofits. Access, ongoing participation and who would pay were already live issues. [Lee Felsenstein, posted by Allen Baum, 31 August 1993](https://groups.google.com/g/alt.fandom.misc/c/JuRuLqGNvhQ/m/B-tVjuh72zkJ) · [Contemporary flyers, workshop material and statement of values](https://archive.org/details/community_memory_various)

Give two towns copies of the same public memory and let each develop its own vocabulary, custodians and rules for showing a notice. Months later they exchange archives. Can a query cross the boundary while each town retains a genuinely different account of what its own words mean? Build the kiosks, a translation game, and a corpus where independent groups classify the same ambiguous notices. Use `fn` to replay partitions and reunion, and Lean to check that a successful cross-town answer has both a source notice and a locally accepted chain of interpretation. On held-out notices, measure whether strangers actually find what the other town posted and whether the system abstains on contested mappings. It would make the history of how a community came to recognize an issue navigable alongside the issue itself.

<a id="find-3"></a>

### 3. Port the party in the dungeon

A player asked for a PC port of PLATO's *Avatar*. Coauthor Felix Ortony answered on 3 November 1990, “On good nights, we sometimes have 30-40 people all running in big parties on level 15.” Other replies reconstruct positional damage, conversations across terminals, and the anxious experience of following a party leader. The TUTOR program was tied to PLATO. Even a perfect solo PC port could preserve the map and lose the activity those players came back for. Scry item `rec.games.misc::1990Nov3.092912.24194@ux1.cso.uiuc.edu`. [Usenet mbox, archive record 51968](https://archive.org/download/usenet-rec/rec.games.misc.mbox.zip#51968) · [1973 PLATO system design](https://archive.org/details/bitsavers_univOfIllieDesignOfAnEconomicallyViableLargeScaleC_5668126)

Build a migration system that takes a running multiplayer society into a game with different clocks, controls and bodies. Let veteran parties teach new inhabitants a practice through play, then change the engine beneath them. Use `don`-style differential runs for the mechanics. The stronger test is whether parties can still rescue a lost player, coordinate at a blind corner and teach the practice to a third cohort. Compare against isolated imitation agents, shuffled message histories and human groups learning from scratch. The tests can rule out a successful transfer even when both executables produce identical canonical solo replays. That would make the continued playability of abandoned network worlds an experimental question about the transmission of culture.

<a id="find-4"></a>

### 4. Can an instrument learn something that lives only in its duet?

Discussing Pask's *Musicolour*, Karen Martin wrote on 6 November 2007, “This modified input becomes the output, which then acts as the input for another participant, who will transform it in turn.” The apparatus was built. The design problem was whether the interaction depended on the *particular pair*. What would change when the performer exchanged partners? A performance recording alone gives little purchase on how the pair would respond to an interruption. Scry item `gmane.culture.media.idc::20071106093638.05e8khs21s0c0kco@www.webmail.ucl.ac.uk`, “how long is a piece of string?” [Pask’s case history of Musicolour](https://www.pangaro.com/pask/Pask%20Cybernetic%20Serendipity%20Musicolour%20and%20Colloquy%20of%20Mobiles.pdf) · [1968 exhibition catalogue](https://archive.org/details/cybernetic-serendipity)

Build a repertory of playable duets in which musician and adaptive instrument develop private timing, recovery gestures and conventions for handing over a phrase. Save both sides' histories, then compare the original pairs with exchanged instruments, frozen instruments and open-loop recordings. At unexpected bars, perturb tempo or blank the visual signal. Have the machine score recovery time, whether the other partner correctly anticipates a new ending and whether matched pairs retain a measurable advantage on unpracticed material. MIDI and instrumentable agents make each side independently replaceable. The resulting archive could preserve the *relationship* that made an instrument playable and let a visitor learn it, as one learns a part in chamber music.

<a id="find-5"></a>

### 5. A notebook in which a discipline can invent its own executable handwriting

When the OLPC list argued over the mouse, Alan Kay recalled the RAND GRAIL pen interface on 2 April 2006 UTC. “The problem was that tablets in those days were really expensive.” He described a Smalltalk version at PARC and the significance of being able to draw fluently. RAND's surviving manual specifies a whole language of freehand flow diagrams. The hardware bottleneck has largely disappeared. The research opportunity is to give a community the right to invent a *new* written notation and attach a machine interpretation to it while continuing to work in ink. Scry item `gmane.linux.redhat.olpc.software::6.1.2.0.2.20060401172533.04c1d400@mail.squeakland.org`. [GRAIL language manual](https://archive.org/details/DTIC_AD0698729) · [Kay's recorded demonstration commentary](https://archive.org/details/grail-system-rand-corporation)

Give a choreographer, a circuit designer and a geometer blank notebooks. Each introduces glyphs, relations, correction strokes and spatial conventions by demonstration and executable examples. The notebook compiles an inspectable grammar plus an interpreter in obend. It must show competing readings of ambiguous marks and allow later glyph definitions to reinterpret old pages with a precise diff. Hold out entire writers and scores, execute their pages, compare actions against independently transcribed meanings, and demand counterexamples for near-identical marks with divergent effects. This would make inventing a notation a way to invent a computing medium, including for practices whose vocabulary has never fit a keyboard.

<a id="find-6"></a>

### 6. Build a universe whose inhabitants can measure the order of two instructions

A fight about credit for computer algebra on sci.math.symbolic wandered into a C64 trick for drawing circles. Dominique Bernardi replied on 20 October 1996, “the amusing part is that if you do this exactly, you have something stable.” Updating the second coordinate with the *new* first coordinate gives two shears. Reading both old coordinates instead makes the figure expand. Henry Baker recognized the trick from the Sketchpad era. Over the reals, with step `h`, the sequential map preserves `x² + y² + hxy` exactly, while the parallel update multiplies squared radius by `1 + h²`. The C64's discarded bits introduce a separate question. [Bernardi's reply, item 44016](https://archive.org/download/usenet-sci/sci.math.symbolic.mbox.zip#44016) · Scry `sci.math.symbolic::bernardi-ya023180002010961130590001@news.jussieu.fr` · [Sketchpad technical report](https://archive.org/details/bitsavers_mittx2Sket_4340129)

Turn the two updates into the founding experiment for comparative physics *inside* digital worlds. Give each world the same particles and instruments, vary only the scheduler and arithmetic, then ask an inhabitant with a fixed number of ticks to devise a physical apparatus that identifies its universe. The original discussion settled a hand-sized example. GPU search and obend now allow a population of possible laws, inhabited by experiment designers who can build clocks and interferometers out of the same imperfect stuff they are measuring. Demand either an executable discriminating experiment or a checked finite-budget equivalence for a specified class of instruments. Repeat with the clock itself subject to the change and forbid access to implementation time. An inhabitant could hand back a list of implementation choices that became measurable laws of nature, with an apparatus for testing each one.

<a id="section-02"></a>

## Soviet machines and schools

<a id="find-7"></a>

### 7. OGAS with ministries that can say no

What would a national production network have to offer its participants for them to *keep supplying it with truthful news*? Benjamin Peters, historian of the unbuilt Soviet civilian network, joined the discussion of his book and corrected the assumption that connecting computers automatically distributes power. “Networks do not necessarily embody our values.” He describes institutional competition and failed state sponsorship alongside substantial Soviet technical capability. [Peters in the thread, 2016-05-02](https://news.ycombinator.com/item?id=11611693) · [His account of the failure](https://news.ycombinator.com/item?id=11613371) · [Glushkov’s own account in Russian, recorded by his daughter Olga in January 1982](https://www.computer-museum.ru/books/vt_face/4_glushkov_4.htm)

Make OGAS a multiplayer economic experiment. Each ministry controls actual inventories inside an RTS, its reports, and whether to join. Give consumers independent observations of deliveries. Run the same harvest failures under several rules for rewarding early disclosures, protecting local knowledge, and paying for shared infrastructure. `fn` records who learned what when. A checker reconciles physical stocks and deliveries and searches for individually profitable lies or withdrawals that overturn a plan. A protocol survives only the coalition sizes, observation limits and shock distributions it actually withstood. This opens a way to measure which institutions can afford to know what is happening to them.

<a id="find-8"></a>

### 8. Kantorovich's economy after the factory disappears

Suppose an island’s only plywood mill floods. Which of yesterday’s prices would still guide an efficient plan? A discussion of Soviet mathematical planning turned on this problem of robustness. “I don't see why robustness can't, at least in theory, be included as part of the optimization process.” The exchange also raises two difficulties that survive faster solvers. Some production choices are all-or-nothing, and people disagree about how to weight outcomes. Kantorovich's linear programmes are working mathematics. The experiment asks where those prices cease to coordinate an economy. [Discussion, 2018-11-04](https://news.ycombinator.com/item?id=18374711)

Build a playable industrial archipelago whose islands have startup costs, substitute recipes, inventory buffers and separate objectives. Let factories negotiate with prices, quantity contracts or contingency rights. `don`-style replays put each institution through identical surprise losses. For finite economies a Lean checker verifies a feasible allocation, its worst-case shortfall on a published shock set, and any positive gap between achievable output and a price relaxation. Give an island the missing bridge in a counterfactual replay and check whether the gap vanishes. The result would be an atlas of precisely which physical dependencies require which forms of coordination.

<a id="find-9"></a>

### 9. A MIR for the many-valued functions

An operator who rebuilt a MIR-1 from two machines’ parts corrects another poster's recollection of the family. “The Mir-3 i saw was actually able to solve all integrals from our University calculus textbook.” The MIR-2 already had hardware support for analytical computations, a vector display and a plotter. Another contributor to a computer-algebra history thread describes how memory and incompatible machines made portable systems pressing. [comp.society.folklore, 1994-02-26, IA collection](https://archive.org/details/usenet-comp), message key `comp.society.folklore::1994Feb25.153638.17032@beech.csis.gvsu.edu`. [sci.math.symbolic, 2001-11-08](https://groups.google.com/g/sci.math.symbolic/c/chLpDKeKgOA/m/b2E_1gpjsY4J)

Build the mathematical instrument those vector displays suggest. Draw a loop around two singularities and *play* the analytic continuation of an integral as an operation on its branches. Compose loops with a stylus and watch their order matter. Start with families of algebraic curves and periods. An obend GPU kernel tracks candidate continuations. A second implementation encloses the path away from the discriminant, checks endpoint enclosures and basis changes, and refuses a branch permutation unless the enclosures distinguish it. Composing a loop with its reverse must recover the starting branch. This opens an executable atlas of monodromy in which a student can discover a relation by hand and a mathematician can independently check it.

<a id="find-10"></a>

### 10. Evolution of radices

“Someday, sometime, somewhere, someone may invent a method for making multivalue circuits which reverses this conventional wisdom.” Setun actually ran. The reply puts the enduring difficulty at each signal-restoring stage, where fitting more distinct values into a device's range costs noise margin. A later reply asks what balanced trits buy at the arithmetic level. [alt.folklore.computers, 1996-09-05](https://groups.google.com/g/alt.folklore.computers/c/sTiw4tc9jqk/m/xYToFhwQEhcJ) · [Balanced-trit reply](https://groups.google.com/g/alt.folklore.computers/c/sTiw4tc9jqk/m/4G-rJNow-xUJ)

Breed machine families that choose which paths count in signed trits, which store more levels, and where to regenerate or translate signals. obend supplies equal-workload binary controls. `spice-smt-bench` bounds noise over declared device and temperature ranges. A winning region must pay for conversions, wiring and memory, meet the same timing and error budget, and win in an independent circuit simulation. A proof that a favourite ternary primitive cannot win under those assumptions belongs in the atlas too. This opens a search for physical environments and workloads in which the best number system changes *inside a running machine*.

<a id="find-11"></a>

### 11. A school that invents mechanisms

In a firsthand account of Altshuller's TRIZ distance school, the engineering instructors apply their own invention method to the shortage of instructors. “The existing software also cannot help, because the computer programs were designed for people already being able to use TRIZ [1,2].” Their course used expert correspondence to help learners translate contradictions into mechanisms. [sci.engr.chem, 1998-03-29](https://groups.google.com/g/sci.engr.chem/c/GaEAWSJmtcg/m/ErDg7XPrQpEJ)

Put a population of engineering pupils in an `intmat2` and SPICE workshop. A second population invents the teaching method by selecting cases, choosing what to conceal, and deciding when to switch physical domains. Score the school on what its graduates can build. Freeze unknown friction, shocks and material budgets before teaching. Retest unseen mechanisms in a second solver against pupils who received the same examples without the invented curriculum. This turns the claimed transfer of inventive principles from a clutch to a circuit into an experiment, and gives a successful school the chance to produce a better generation of teachers.

<a id="find-12"></a>

### 12. Bongard's pupil gets a new sense

Harry Foundalis described his Bongard-problem program in a debate about adding new concepts to a Copycat-style network. “By watching what its tutor draws, the program "learns" such patterns as "angle", "triangle", "rectangle", etc.” The tutor began with selected visual primitives. Participants argued about how an invention should earn a permanent place among those primitives. [comp.ai.alife, 1999-01-27, Internet Archive collection](https://archive.org/details/usenet-comp), message key `comp.ai.alife::36AFE2D9.6C38@delete.this.indiana.edu`.

Give the two sides of a Bongard problem to animals with motion, eyes and proprioception in `chreatures`. One animal must teach another an unnamed relation by staging examples. The pupil can acquire an operator and use it as a primitive in the next lesson. The examiner changes the shapes, lighting, camera and actions and asks the animals to construct counterexamples. Disable the learned operator and check whether the corresponding transfer disappears while unrelated skills survive. The reward is a collection of sensory concepts that humans can manipulate experimentally before anyone can name them.

<a id="find-13"></a>

### 13. When a society becomes an individual

In a 1995 exchange, a reader of Turchin's Principia Cybernetica asks how anyone could measure a “metasystem transition.” Fifteen years later a second thread is still debating what separates a collection from something capable of controlling itself. “Another important part was the existence of loops which enables self regulation and goal seeking behaviors.” The participants needed an observation that could distinguish a synchronized crowd, a feedback controller and a new unit of selection. All three can look like one thing moving across a screen. [1995 challenge](https://groups.google.com/g/comp.ai.alife/c/Zk7prtvodCc/m/DSeppGDkDJ0J) · [comp.ai.philosophy, 2010-07-11, IA collection](https://archive.org/details/usenet-comp.ai), message key `comp.ai.philosophy::42e556b9-4da7-473a-8451-7f6b6564fa59@x24g2000pro.googlegroups.com`.

Give a digital ecology the ability to birth and dissolve groups, pass parts between them, and reproduce at either scale. Preserve the entire genealogy in `fn`. A proposed individual must transmit a group-level trait across replacement of its members, restore it after perturbation, and lose that capacity when a specified feedback channel is cut. Identical replay with shuffled membership tests whether the detector simply likes correlations. Competing definitions can predict different transitions on the same histories. The prize is an experimental distinction between coordination, organismhood and inheritance, with histories from which a skeptic can derive a rival account.

<a id="find-14"></a>

### 14. The rover that decides what Earth ought to know

A Lunokhod discussion turns when a member of CMU's field robotics team reports what their walking machine could already do and what was missing. “We have not yet integrated a mission planner, that is a high level planner that decides what should be examined and when to move, etc.” The preceding poster simulated lunar delay and proposed sending predicted observations alongside commands so the vehicle could stop on surprise. Ambler's walking miles and later advances in rover autonomy make *choosing the next scientific question* the interesting inheritance. [comp.robotics, 1991-07-28, IA collection](https://archive.org/details/usenet-comp), message key `comp.robotics::GERRY.91Jul28150608@onion.frc.ri.cmu.edu`, following `comp.robotics::1405@sousa.ltn.dec.com`.

Run an interplanetary geology game. One team generates worlds in which two geological histories agree on all orbital observations. Another sends an instrument-limited rover and then goes silent. Its onboard scientist must choose a destructive sample, log the predicted readings for each history before taking it, and send an argument home under a strict bit budget. `resequence-rs`-style branching lets a judge reveal the untaken samples afterward and measure missed opportunities, calibrated uncertainty and the value of each bit. For observationally indistinguishable histories the winning answer includes both. This would let people design instruments by asking which scientific disagreements they make decidable.

<a id="section-03"></a>

## Experimental mathematics

<a id="find-15"></a>

### 15. A fishnet for Klein’s quartic

Gerard Westendorp built a heptagonal model, asked for a smooth constant-negative-curvature version, got Hilbert’s obstruction to complete regular immersion in three-space, then returned months later with pictures and a different idea. “Allowing ripple points seems to me to open up quite an interesting range of surfaces, that are worth studying.” One respondent proposed a Chebyshev net made of fishnet stocking. Later work gives branch points of hyperbolic sheets a measurable topological index. [Westendorp, sci.math.research, 14 December 2007](https://groups.google.com/g/sci.math.research/c/l0I6TdOVnpo/m/GkWOz2o8RVoJ) · [Shearman and Venkataramani, 2020](https://arxiv.org/abs/2006.14461)

Build an inverse designer that takes a finite hyperbolic metric and boundary, chooses the branching, and outputs a weave plus its predicted family of shapes. Fit the manufactured sheet from calibrated views, with uncertainty on edge lengths, patch curvature and the index around each predicted defect. A fit requiring undeclared stretching fails even if the silhouette is perfect. The reward is a material vocabulary for physically encoding non-Euclidean geometry, including the cost of each extra patch of intrinsic world.

<a id="find-16"></a>

### 16. A mechanics lab with the momenta erased

“Even worse, suppose you only observe, one planet and use delay co-ordinates.” Jaroslav Stark wrote that he, Jim Meiss and Robert MacKay had tried the question even for area-preserving maps. Replies distinguished finding a Hamiltonian for a supplied symplectic form from finding the form itself, and pointed out that local Hamiltonians need not glue on a torus. Those are substantially different experiments once the camera sees only position. [Stark, sci.nonlinear, 19 January 1996](https://groups.google.com/g/sci.nonlinear/c/TPdlDXxI7GI/m/2uoPpGvIR2AJ)

Create a playable observatory whose experimental currency is the right to vary one initial condition or fit one extra sensor. Under a declared state dimension, topology, observation law and noise envelope, search for a closed nondegenerate two-form and Hamiltonian compatible with the data. The strong finding could equally be two inequivalent models with identical allowed observations and a new intervention that separates them. Check symbolic closure, nondegeneracy, periods around noncontractible loops and a prediction under withheld interventions. This would make the cost of discovering an invisible physical degree of freedom experimentally legible.

<a id="find-17"></a>

### 17. A glider made of knot

A Life glider could be a succession of planar cuts through a moving knot. Replies to Christoph Schiller offered an old Atari implementation of three-dimensional Life and a reminder about Turing universality. Neither supplied the missing geometric correspondence. “The idea would be that somehow a glider is something akin to a closed defect in a lattice that evolves in time.” [Schiller, sci.math.research, 3 March 2005](https://groups.google.com/g/sci.math.research/c/CXExmKPfT54/m/7_-b0pJnmhQJ)

Search for local moves on closed lattice curves and a bounded-radius rule for reading one plane. Specify an infinite family of initial configurations, including separated gliders and a collision. Have obend check that slicing after the three-dimensional move equals taking a Life step after slicing, and that each claimed isotopy decomposes into legal moves. A rule that hides a whole board in the decoder fails the locality condition. Such a world would give game designers a particle alphabet in which identity survives arbitrary deformation and collisions have a geometric explanation.

<a id="find-18"></a>

### 18. An algebraic observatory for limit cycles

“Can I convert this linear subspace, rang(T), to an Ideal?” Ali Taghavi wanted the cokernel of a polynomial Lie derivative to say something about closed orbits of a Liénard system. A respondent constructed a basis bijection. When asked how to compute the desired codimension, the respondent explained that the construction already required knowing the dimensions. [Taghavi, sci.math.research, 19 November 2005](https://groups.google.com/g/sci.math.research/c/6fq19x8e3WE/m/iyBCr1l8Dn8J) · [Taghavi’s index paper](https://arxiv.org/abs/math/0408037)

Give a swarm the parametrized operator `T(u) = (y−F(x))∂ₓu − x∂ᵧu`. Search for normal forms, exceptional coefficients and degree recurrences, then require a Lean proof that each reduction covers all polynomial degrees. Independently isolate cycles with interval return maps. Any claimed upper bound must prove the link on its stated function space and parameter domain. Disagreement between the two calculations would locate exactly where the algebra stopped seeing the dynamics. Success would produce a browsable geography of where polynomial oscillators acquire or lose cycles.

<a id="find-19"></a>

### 19. A seven-dimensional vector engineer’s bench

“So what are the symmetries of above 7D  identities?” Joachim Hagemann’s follow-up to John McKay’s request for century-scale problems led from an octonionic analogue of vector calculus to Malcev’s school, the Fano plane and a practical question. In ordinary electrodynamics the choice of algebra does much of the bookkeeping invisibly. Which identities would an engineer in seven dimensions be entitled to use? Hagemann could write identities on paper and explicitly lacked their geometric interpretation. [Hagemann, sci.math.research, 24 April 1997, Usenet item 25047](https://archive.org/download/usenet-sci/sci.math.research.mbox.zip#25047) · Scry `sci.math.research::335F6055.2FA8@horus.mch.sni.de` · [Karigiannis on the algebra of G₂ geometry](https://cmsa.fas.harvard.edu/new-publication-by-spiro-karigiannis/)

Build a field laboratory whose tensors, cross products and discrete fluxes live on a seven-manifold carrying a specified G₂ structure. Make torsion an input. Compile proposed conservation laws into component identities. Compare two independently chosen frames related by G₂, run octonion associator counterexamples against illegal reassociations, and check discrete integral identities on meshes with boundary. Sparse forms and GPU kernels let a player probe slices of a genuinely seven-dimensional field. This would turn exceptional geometry into a medium where people can discover which engineering intuitions survive changing dimension.

<a id="find-20"></a>

### 20. A universal field chip made of one-dimensional functions

“The theorem states, roughly, that a continuous function of n variables can be represented as a (finite?) sum of compositions of functions of 1 variable.” The 1996 Arnold–Kolmogorov thread led readers to Sprecher’s constructions and to neural computation. The theorem leaves the memory budget open. Poorly behaved constituent functions can consume the entire saving. A later constructive algorithm computes Lipschitz inner functions. [sci.math.research, 18 July 1996](https://groups.google.com/g/sci.math.research/c/2ysrXjeLHMw/m/pPpCPkupQjUJ) · [Actor and Knepley, 2017](https://arxiv.org/abs/1712.08286)

Take continuous constitutive laws on compact boxes, supplied with a modulus of continuity. Compile whole families into shared univariate inner tables, field-specific outer tables, adders and fixed-point arithmetic. Ask the FPGA to execute the actual pipeline. Require an end-to-end uniform error bound, count every table bit and memory fetch, and publish fields for which the outer tables explode. A successful family gives a physical machine whose material law changes when you exchange a handful of curves. A family whose tables get larger with every new field exposes the cost of that representation.

<a id="find-21"></a>

### 21. Which clock could have made this game tick?

“Is it true, that in every neighborhood of identity there exists a non-embedable diffeomorphism ?” Pavel Pokorny asked whether discrete dynamics could arise by taking snapshots of an autonomous flow. A disagreement about homoclinic intersections came down to which dimension each respondent assumed. A suspended map acquires a clock coordinate. Its return map can look just like a process that never had that coordinate. [Pokorny, sci.nonlinear, 7 May 1999](https://groups.google.com/g/sci.nonlinear/c/pMFlshIqVvc/m/rvmStg7tBusJ)

Build a compiler that takes a symbolic game update and searches for continuous physics with exactly that stroboscopic action. For a chosen regularity class and domain it must return a same-dimensional flow, an explicit suspension with accounted-for extra state, or a checkable obstruction to the former. A map with an isolated non-fixed point of period two makes a sharp test because an autonomous flow would supply a continuum of nearby points on that periodic orbit sharing its discrete period. obend can check explicit examples and a proof assistant can replay topological obstructions. This opens a game mechanic where discovering a hidden clock is a mathematical consequence of the laws you can observe.

<a id="find-22"></a>

### 22. A generator for the genus of space

“However, there ought to be a much better reason why the thing is true.” In 1998 Dylan Thurston gave a proof and numerical counts. Pair the edges of a 4n-gon uniformly in the orientable convention and the probability of attaining maximal genus is 1/(2n+1). What he wanted was a direct reason. Later bijections via decorated trees gave unified combinatorial explanations of polygon-gluing formulae, so the interesting target has moved. [Thurston, sci.math.research, 11 November 1998](https://groups.google.com/g/sci.math.research/c/knZJRGRwXWk/m/Y1lXMYY4E-4J) · [Chapuy, Féray and Fusy, 2012](https://arxiv.org/abs/1202.3252)

Build a language of random spaces in which a designer can condition on genus, boundary data and marked local motifs. Its compiler seeks a reversible combinatorial decomposition, accounts for rootedness and multiplicity, and emits an exact sampler. For each supported specification, prove forward/inverse laws and the sampling measure. At small sizes compare every coefficient to independent enumeration of edge pairings. An infinite family with verified laws would let world generators and statistical-mechanics experiments specify a topology distribution directly and know precisely which geometries they were oversampling.

<a id="find-23"></a>

### 23. A phase diagram for universality constants

“What would be the space L(r) and what would be its norm?” Steven Finch’s 2001 question about the Feigenbaum operator exposed a trap still worth engineering around. The local critical order r changes the class of admissible functions. Years later replies supplied closed-form solutions to the bare functional equation, while the desired solution also had shape and normalization conditions. Modern computer-assisted analysis can rigorously enclose fixed points, eigenfunctions and universal constants. [Finch, sci.math.research, 28 March 2001](https://groups.google.com/g/sci.math.research/c/V0tnLiPoJdQ/m/gKlSLpCq7OwJ) · [Computer-assisted renormalization bounds, AMS, 2024](https://meetings.ams.org/math/spring2024e/meetingapp.cgi/Paper/34990)

Build an explorer in which a class of maps, a critical exponent and a period define a renormalization experiment. For covered parameter cells it must produce an actual function-space ball, a verified tail bound and a contracting operator, then isolate the relevant unstable eigenvalue after normalization. Use the GPU to seek transitions across fractional exponents and the prover to identify where the choice of norm or the claimed contraction breaks down. This would give a researcher a way to move between universality classes and ask exactly which features of a class survive deformation.

<a id="find-24"></a>

### 24. A probability language in which whole paths exist

“So one wonders whether such matters call for axiomatics or for something else.” In the 1997 exchange about problems for the next century, Ilias explained a snag in building Brownian motion from finite-dimensional marginals. On the unrestricted product of real coordinates indexed by continuous time, continuity of the whole path need not be measurable in the cylinder σ-algebra. Starting with rational times and constructing a continuous modification requires real work. [Ilias, sci.math.research, 12 April 1997, Usenet item 25224](https://archive.org/download/usenet-sci/sci.math.research.mbox.zip#25224) · Scry `sci.math.research::5iovf6$5o2@gap.cco.caltech.edu`

Make a language where specifying a stochastic world includes the space and σ-algebra in which an observer’s question lives. Have it compile consistent rational-time marginals plus proved increment bounds into a law on continuous paths when a continuity theorem applies. A query such as hitting a closed obstacle by time T must carry a measurable functional and, where supported, converging quantitative bounds from finite observations. Check Brownian motion, a process with jumps and a family with inconsistent marginals. A correct compiler must distinguish all three. This opens games and inverse experiments whose bets on an entire future history have an actual denotation.

<a id="section-04"></a>

## Worked science fiction

<a id="find-25"></a>

### 25. Materials for a relativistic civilization

Greg Egan stretched a rotating elastic hoop until his equations sent it to its maximum radius with nonzero outward velocity. A correspondent suspected a missing state variable. Egan found a subtler culprit. “All the impossible behaviour of the elastic hoop appears with stretch factors higher than this critical factor.” His threshold came from sound in a *straight* stretched string. He explicitly left signal propagation on the curved hoop unresolved. [Egan, “Why is this model of relativistic elasticity flawed?”, 14 July 2007](https://groups.google.com/g/sci.physics.research/c/36KYwM9itMU/m/CxbeRD191y8J)

Build a catalogue of materials from which inhabitants of a relativistic world could construct habitats, clocks and measuring instruments. Let each material supply its stress–energy law. Compile its equations to an obend GPU solver and use Lean to check characteristic speeds over declared strain ranges. The entrance exam is Egan’s hoop. Recover its bad branch, distinguish a coordinate singularity from a disturbance outside the light cone, then find a competing law that passes a spinning-ring pulse experiment under mesh refinement. This would give a construction game a reason to support experimental materials science. A design that looks fine at rest might be impossible to signal through once it spins.

<a id="find-26"></a>

### 26. A periodic table for five-space

“All those cross products are really just exterior products of differential forms and generalize to higher dimensions.” In a discussion of the chemistry in Egan’s *Diaspora*, Aaron Bergman challenged a presumed obstacle. A later reply separated the exceptional seven-dimensional cross product from the ordinary use of differential forms. Another participant found a bigger problem. A Gauss-law force in four spatial dimensions already loses ordinary radial stability for circular orbits. The thread had sharp local objections and no census of which alternative laws actually bind matter. [Bergman, “5-space atomic physics”, 8 June 2003](https://groups.google.com/g/rec.arts.sf.science/c/JuXO2UfbZcM/m/7yHSkhcFvykJ)

Build a dimension-parameterized field language and make a periodic table of *invented* atoms. Explicit choices include the dimension, force law at short distances and allowed particle species. GPU spectral search proposes bound states. An independent enclosure calculation must place each accepted energy below its dissociation threshold and control both discretization and the tail outside the box. Recover ordinary hydrogen in three dimensions and demonstrate a supposed atom that collapses into the grid as resolution increases. The prize is a way to ask what another universe can make a tool out of.

<a id="find-27"></a>

### 27. An observatory between incompatible vacua

“If the destruction had expanded at lightspeed, no character could have learned it was happening, much less reacted to it.” Andrew Plotkin gave the operational answer to a reader disputing the half-light-speed front in *Schild’s Ladder*. Other replies distinguished the trigger's rest frame, a wall with surface energy, and the book's invented microscopic laws. None of those considerations selects a unique field equation. [Plotkin, “Relativity, Schild's Ladder”, 18 June 2008](https://groups.google.com/g/rec.arts.sf.science/c/rfejD6i3KT4/m/m_iO6Bi3LZMJ)

Build rival toy field theories that admit interfaces. Place observers equipped with clocks, spectrometers and light-limited channels on either side. A swarm designs experiments for discriminating the laws before the wall arrives. A checker transforms the entire apparatus into a boosted frame, verifies the interface accounting for energy and momentum, and tests whether the observation records really diverge before the wall crosses their instruments. This opens a multiplayer experimental science in which an instrument crossing the frontier can cease to obey the physics used to build it.

<a id="find-28"></a>

### 28. Weather between two Earths

“What you really want here is the angular acceleration due to the tides.” Frank Crary made a crucial correction in a discussion of Robert Forward's *Rocheworld*. The torque history of a close pair matters even after the planets have receded. An earlier reader independently worried a shared atmosphere would escape. Simple scaling arguments gave answers to different questions. Neither exchange coupled the solids, ocean and gas through their common gravitational saddle. [Crary, “Double Planets”, 28 March 2000](https://groups.google.com/g/sci.space.science/c/9l5n0Zmn3J0/m/u_IO5we3rLYJ) · [Bilson-Thompson, “Rocheworld's and atmosphere”, 2 June 1994](https://groups.google.com/g/rec.arts.sf.science/c/Mm5e-MQ1jk4/m/dgDgagW6j18J)

Make the two planets a single laboratory. Let their interiors deform and dissipate, evolve the orbit, and resolve gas and liquid transport across the neck. Vary the histories until a shared-weather state persists or the pair transfers mass and separates from it. The GPU earns its keep resolving the neck. Have an independent code recover the no-flow Roche surfaces, then demand convergence of signed flux through all three collinear saddles and a closed angular-momentum budget. A player on either shore could learn from the wind whether two oceans will eventually meet. The same experiment would expose which of Forward’s environmental assumptions can coexist.

<a id="find-29"></a>

### 29. First contact when a minute lasts generations

“The Prophet Pink-Eyes, who gets titillated by the Dragon Slayer's mapping beam and starts a new religion.” A reader of Forward’s *Dragon’s Egg* singled out the precise difficulty. What one species experiences as an instrument sweep, another interprets and passes down. Another discussion traced a bottleneck all the way from a cheela optical signal to the human console’s storage interface. The books supplied both civilizations' meanings through narration. Their inhabitants did not enjoy that privilege. [Tim Bruening, 14 July 2004](https://groups.google.com/g/rec.arts.sf.written/c/T4OlEhO0DHY/m/jY3Wer6IRsEJ) · [Tom Hardy, “Computers in Science Fiction”, 23 March 2002, message 117739 in the IA mbox](https://archive.org/download/usenet-rec/rec.arts.sf.science.mbox.zip#117739)

Stage a mission in which separate agent populations inherit different clocks, bodies and channels. A human-rate group can move its surveying beam. A fast group has to preserve what the sweep meant across generations. Give each group private calibration objects that only the other side can manipulate, and no shared character encoding, event log or clock. The external judge replays both causal histories and tests whether the groups can specify, identify and move a previously unseen object together despite delay and succession. Comparing a successful protocol to a failed religion under the same physics would turn first contact into an experiment in communication and collective memory.

<a id="find-30"></a>

### 30. The observatory that forgets astronomy

“They just perform maintaince as require in accordance with the standard procedures and there is no research of any kind.” That is a reader’s proposed ending to Egan’s *Incandescence*, spelling as posted. The aliens may have built an enduring network during a brief period of curiosity and come to maintain it by tradition. A rival reading in the thread gave the ending a different history. Neither had to implement the transmission of knowledge that would distinguish them. [raphfrk, “Re: Incandescence by Greg Egan”, 21 August 2008](https://groups.google.com/g/rec.arts.sf.written/c/cN6DVLWuN3k/m/BVAQUUbs-TAJ)

Build a civilization machine in which the cost of apprenticeship, the copying of a custom, an instrument’s wear and an astronomer's life all draw on the same finite economy. A designer may leave artifacts and institutions. Each new generation starts without the designers' transcripts. Over long succession runs, test whether the instruments stay calibrated against a hidden sky. Separately test whether a generation can recover an explanation when the sky departs from precedent. A functioning network whose inhabitants can no longer tell why it functions is a positive and interesting outcome. This opens experiments in how a scientific civilization dies, persists, or rediscovers itself while its machinery keeps working.

<a id="find-31"></a>

### 31. Go and live in a phase space

“Someone told me that in Egan's new &lt;Schild's Ladder&gt; there's a character who studies differential equations by living in their phase spaces.” Anton Sherwood offered this as hearsay while replying to a question about people moving bodily into higher dimensions. Take the reader's wish literally. An arbitrary 3-D projection suppresses precisely the folds that determine where you can go. [Sherwood, “Greg Egans Diaspora and the Fermi Paradox”, 29 September 2003](https://groups.google.com/g/rec.arts.sf.science/c/Ni0jwSCqr9Q/m/llJYAqxlg9wJ)

Give an inhabitant coordinates, sensory organs and a body *inside* a many-dimensional flow. Time evolution carries them. A physical intervention corresponds to one of the actual control vector fields. They can learn a bifurcation by encountering it, mark a Poincaré section, or recruit another observer at a distant return point. obend supplies the dynamics and a swarm tries successive perceptual encodings. Withhold coordinates, randomize chart transitions and score whether inhabitants can locate an unstable periodic orbit and return a section whose certified return map contains it. This could make a new instrument for doing mathematics, including a way for humans and embodied agents to discover which extra senses make a high-dimensional structure intelligible.

<a id="find-32"></a>

### 32. Teach a quantum lattice to contract itself

“If you have some reason to constrain the g\_ij there might be further shortcuts.” In response to an undergraduate asking how to evaluate a large spin network, Greg Egan described angular-momentum selection rules, basis choices, contraction order and an algorithm he had already co-written for a particular 10j symbol. Igor Khavkine proposed integrating the group elements out. The questioner clarified that he needed their gauge-equivalence class to survive. That distinction changes the problem a fast implementation has to solve. [Egan, “Evaluating Spin Network States”, 20 August 2006](https://groups.google.com/g/sci.physics.research/c/yc-82jfDNRY/m/sImvhM5MGScJ) · [McBreen's clarification, 25 August](https://groups.google.com/g/sci.physics.research/c/yc-82jfDNRY/m/CJNzRuv_Fp4J) · [Christensen and Egan’s earlier algorithm](https://arxiv.org/abs/gr-qc/0110045)

Build a compiler whose input is a finite labelled spin network with specified link variables and whose output is a machine-discovered contraction algorithm for a *family* of networks. Swarms search recouplings and elimination schedules. Lean checks each identity, while a GPU tests time and peak memory on increasing lattice widths. Match exact low-spin answers on small graphs. Conjugating link assignments by independent vertex gauges must preserve the answer. Inequivalent assignments with known distinct answers must stay distinct. Require a measured improvement over a strong contraction planner on withheld networks. This opens a genuine algorithm-discovery programme in lattice physics, with theorems one can carry from one spacetime discretization to another.

<a id="section-05"></a>

## Observatories and first contact

<a id="find-33"></a>

### 33. The first-contact message that has to teach you what memory is

In 1991 a Usenet poster sent a pulse puzzle that taught counting, gates, an adder and a latch. A reader spotted erroneous truth-table entries. Others could follow the arithmetic but stumbled when the same pair of inputs produced two different outputs. The author, signing as Martin C. Martin, asked how a receiver could get from a circuit on paper to an experiment. “How do you indicate transducers, effectors and I/O?” 1991-09-12. [Puzzle, annotated solution, and discussion](https://groups.google.com/g/sci.astro/c/7EY-2cvEye8/m/i6HXdh5VOK0J) · [Peter Tattam’s account of solving it](https://groups.google.com/g/sci.astro/c/7EY-2cvEye8/m/ECl9lpBfEbsJ)

Nine years later Yvan Dutil, co-designer of an actual interstellar message, answered a related objection. His picture frame left a recognizable signature in frequency space. Teaching a mathematical notation still left the problem of giving it physical referents. “Otherwise, you cannot describe the physical world.” 2000-07-16, in reply to Erik Max Francis. [Dutil, sci.astro.seti, message `8ksjdr$1a1$1@nnrp1.deja.com`](https://archive.org/download/usenet-sci/sci.astro.seti.mbox.zip#49246)

Build a first-contact tournament. One population gets an unfamiliar physical world, a pulse channel, and enough airtime to teach a stranger how to build a functioning instrument for that world. The receivers have independently evolved sensory encodings. The referee scores whether the receiver’s apparatus predicts and changes a hidden process after the sender falls silent. Vary clock, polarity, morphology and available actuators between rounds. Include pairs of equally good decodings that disagree on an untried intervention. The 1991 solvers shared electronics and human bodies. Today obend can give each team alien transducers and a machine evaluator that understands both worlds without disclosing the dictionary. The prize is a working account of how experimental instructions travel between species.

<a id="find-34"></a>

### 34. Write in the alphabet of shadows

In 2005 Luc Arnold proposed artificial transit signals. Rob Dekker asked what these enormous objects could *say*. “And how do they transmit a message (anything more than "here is something that looks artificial") with that system ?” 2005-04-12. The calculation already included cases confusable with rings. Later, Sandford and Kipping identified different shapes and speeds that produce the same signal and published an inversion program. [Dekker’s reply](https://groups.google.com/g/sci.astro.seti/c/UqQYVASnuMw/m/DVtg0kZqViYJ) · [Arnold’s paper](https://arxiv.org/abs/astro-ph/0503580) · [Shadow Imaging of Transiting Objects](https://arxiv.org/abs/1812.01618)

Build a coding theory for eclipses. The letters are families of occulting objects with indistinguishable shadows. The channel includes uncertain star brightness across the disk, viewing angle, finite cadence and missed visits. Have the GPU search for physically consistent orbital alphabets and a second team infer bit strings from synthetic signals injected into real survey noise. Measure bits recoverable per observation season, false decodes on natural systems and orientations from which the alphabet collapses. For a small alphabet, use interval bounds to exhibit two codewords that every allowed observer can distinguish, or an explicit pair of observing geometries that defeats that claim. This would say what information can survive in a passive astronomical monument long after its authors stop transmitting.

<a id="find-35"></a>

### 35. Borrow a telescope from the seventeenth century

“We find that Type-II supernovae spectra do not fit the observation.” Armin Rest described the result in an observatory release forwarded to *sci.astro*, 2006-01-11. The team had taken a spectrum of light delayed by interstellar dust from an explosion hundreds of years earlier. Different dust sheets can see the same outburst from different directions. That possibility became observational practice at Cas A, with dust thickness, slit geometry and time integration complicating the interpretation. [Forwarded primary announcement](https://groups.google.com/g/sci.astro/c/I60juBgwlJc/m/Mz8Bcvtt1wcJ) · [Rest et al., interpretation of light echoes](https://arxiv.org/abs/1004.3783) · [SpectAcLE, tested on Tycho’s supernova](https://doi.org/10.3847/1538-4357/ad4886)

Construct an observatory whose observation plan can be executed centuries after the event. Its sky editor couples an angular and temporal model of a stellar outburst to moving echo arcs, dust geometry, polarization and telescope response. Ask it to find two incompatible explosion histories that agree on every exposure already taken and predict *where and when* a new exposure would separate them. Train on one set of historical images, freeze a proposal, then open later images or spectra. Track predictive coverage even when a selected field contains no detectable echo. GPU radiative transport and dated public observations let a swarm play both inverse theorist and telescope scheduler. It opens a way to make experimentally vulnerable claims about views of a dead star that nobody saw directly.

<a id="find-36"></a>

### 36. The Earths that neutrino astronomy cannot tell apart

“Perhaps the underground based detectors would be better than satellites.” Paul Schrum’s 1998-02-25 reply followed objections about low interaction probability and a discussion of whether a known solar direction could compensate. The atmospheric-neutrino version subsequently succeeded. One year of IceCube data supported estimates of core and total mass, and a later collaboration analysis fitted radial shells to 10.7 years of data. [Schrum’s reply](https://groups.google.com/g/sci.astro/c/npGYDRiuVo0/m/mcZ-niTygLwJ) · [First data-based tomography](https://arxiv.org/abs/1803.05901) · [IceCube collaboration’s 2026 analysis](https://arxiv.org/abs/2607.02644)

Build an atlas of mutually incompatible Earth interiors that a particular observatory could mistake for one another. Let independent teams choose density fields, neutrino flux and detector-response nuisances within published bounds. Seek pairs with maximally different deep structure and statistically indistinguishable event distributions, then price a measurement that separates them. A checker reproduces expected counts from each witness, tests coverage on unseen Monte Carlo data and reruns the published radial fit before a team gets to claim a new degeneracy. Compare the surviving interiors to a seismic channel withheld from the search. This brings measure-theoretic inference into contact with real detector data and makes the capabilities of a proposed future observatory inspectable.

<a id="find-37"></a>

### 37. A cartography of impostor Earths

A group announced its Earthshine measurements on Usenet. “They found clear signs of water and an oxygen atmosphere, as well as tentative signs of plant life.” Harvard-Smithsonian Center for Astrophysics release, forwarded 2002-10-30. The measurement covered two nights. Later work used time-resolved, disk-integrated measurements from DSCOVR to reconstruct a coarse Earth map. A genuine image of the sunlit face exists on the spacecraft side of that experiment, which makes it possible to test an alien astronomer’s inferences. [Archived announcement](https://groups.google.com/g/sci.space.science/c/RGKszWbuL2M/m/pkUMWLtcD00J) · [Fan et al., Earth as an Exoplanet](https://web.gps.caltech.edu/~yly/yly_mac/ReprintsYLY/N370%20Fan%202019%20dscovr%20.pdf) · [NASA’s instruments](https://epic.gsfc.nasa.gov/about/epic)

Make a world builder whose job is to impersonate Earth when viewed as one point. One team designs continents, clouds, surface spectra and seasons. Another requests bands, phases and polarization measurements under an observing budget. Test the entire contest against withheld, disk-integrated *real* Earth days, then use resolved imagery to reveal which geographical features the observers hallucinated. On synthetic matched pairs the referee knows whether the same signals came from oceans, clouds or differently arranged terrain. Compare the information gained by each scheduled observation against a fixed-cadence telescope. It opens planetary geography as a game in which telling two worlds apart can be a measurable scientific discovery.

<a id="section-06"></a>

## Molecular machinery and statistical mechanics

<a id="find-38"></a>

### 38. The bearing whose answer changed by twelve orders of magnitude

“If this happens, then as the ring rotates atoms will "pop" (Drexler's term) from one inter-atomic space to the next.” Hal Finney worked through a disagreement on the Extropians list by doing the arithmetic on a 19-atom ring inside a 27-atom ring. With both rings rigid, the forces nearly cancel. If the inner ring can deform, one atom at a time might have to climb a barrier. His estimates for the two scenarios were below 10⁻³² J and about 1.5 × 10⁻²⁰ J. The stiffness needed to decide between them was missing. [Hal Finney, sci.nanotech, 1993-07-26, Internet Archive message #17916](https://archive.org/download/usenet-sci/sci.nanotech.mbox.zip#17916) · `sci.nanotech::Jul.26.00.00.42.1993.27440@planchet.rutgers.edu`

Write the handbook of **when a mechanism ceases to be a mechanism**. Start with Finney’s two rings and follow a family of bearings through slip, lock, deformation and loss of load transfer. GPU continuation can trace the energy landscape while obend checks enclosures for competing minima in the reduced model. Reserve deformable geometries for an independently implemented microscopic solver. A single omitted coordinate that opens a low-energy route around a certified barrier forces the handbook to narrow the claim. The prize is a way to read a molecular machine drawing and point to the exact joint on which its mechanical interpretation depends.

<a id="find-39"></a>

### 39. A computer made of its own moving rooms

“This hierarchy continues all the way up the entire Fog, so that the Fog is a VM made up of the entire conglomerate.” Jim Baird’s proposed virtual machines aggregated into bigger machines. Replies debated the speed of messages crossing a room, whether optical paths would scatter, and how a lost set of keys would describe its own location. Reshaping a wall could move both the computer’s memory and the communication path executing the reshape. That coupling was absent from the proposed OS. [Jim Baird, sci.nanotech, 1995-12-04, Internet Archive message #15355](https://archive.org/download/usenet-sci/sci.nanotech.mbox.zip#15355) · `sci.nanotech::49vujs$mfa@foglet.rutgers.edu`

Build a simulated theatre in which the same cells become stage, seats and scenery during a performance. Give each cell local contacts, finite force, memory and bandwidth. Compile the stage directions into obend actors and run them in a GPU material model. At any pause, an independent replay must account for every supported load, recover the VM’s state from the cells that still exist, and trace each command along a link present at that instant. A stage that can change shape only by receiving a message through a vanished wall fails. It opens a language for works that are simultaneously architecture, choreography and running programs.

<a id="find-40"></a>

### 40. The factory that becomes its own product

“Alternately, if the final space-filling tree is strong enough, it could simply \_be\_ the final product.” Phil Goetz was replying to Malcolm McMahon’s proposal to turn convergent assembly inside out. Grow a branched supply system through the work, feed construction at its surface, then retract or fill the branches. McMahon even proposed local prices for material and factory space. Their sketches left a savage scheduling problem. Closing the wrong last passage could strand feedstock, trap a tool or cut off the only exit for heat. [Phil Goetz, sci.nanotech, 1993-03-05, Internet Archive message #18102](https://archive.org/download/usenet-sci/sci.nanotech.mbox.zip#18102) · `sci.nanotech::Mar.4.22.55.29.1993.14208@planchet.rutgers.edu`

Make an inside-out construction game with inert material on a 3-D lattice. Give the same cathedral vault, sealed vessel and porous heat exchanger to competing construction economies. Each must grow its own supply tree, meet a finite heat-removal budget and explain what every conveyor becomes. A Rust replay checks local moves and mass balance. An independent graph checker can refute an apparently finished build by exhibiting a cut that stranded a required part before it arrived. Exact small instances give lower bounds against which to compare decentralized strategies at scale. It opens the possibility of compiling an object into the history of the factory that was expended to make it. The lattice result would establish a construction principle under explicit rules, leaving molecular realizability as a separate experiment.

<a id="find-41"></a>

### 41. A computer whose clock is a flywheel you can draw work from

“One could even use a single flywheel for the whole system.” In this five-post thread, Finney wanted to know where the heat of register erasure actually went. Merkle answered a routing objection by coupling all registers to a common mechanical clock that could take energy back. The paper register lacked a whole-machine account of the transmission, the drive, wasted work, readout and reset. Later feedback-trap experiments made an important distinction measurable. Even slightly different protocols for erasing a bit in an asymmetric well can have different limiting work costs. [Ralph Merkle, sci.nanotech, 1993-04-23, Internet Archive message #17946](https://archive.org/download/usenet-sci/sci.nanotech.mbox.zip#17946) · `sci.nanotech::Apr.23.17.03.59.1993.29221@planchet.rutgers.edu` · [Gavrilov and Bechhoefer’s erasure experiment](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.117.200601)

Build an executable instruction set in which every instruction has a mechanical cycle and each cycle settles a work account with a shared oscillator and thermal bath. Compile the same reversible game turn under two uncomputation schedules. A stochastic dynamics implementation measures the distributions of work, heat, bit errors and returned clock energy at matched rates. An independent checker reconstructs the first-law balance from trajectories and verifies restoration of scratch storage and control state before the next turn. Fit the single-bit benchmark before interpreting the multi-register prediction. This opens compiler experiments in which the better schedule depends on the phase at which a bit gives its energy back.

<a id="find-42"></a>

### 42. Wellstone’s actual periodic table

“Thus, the mechanical properties of the material would be comparable to those of the semiconductor.” Wil McCarthy intervened after a long argument about whether artificial atoms with weak bonds would make a building crumble. His proposal used electrostatically maintained quantum dots as dopants inside a load-bearing substrate. The outstanding question is more interesting than the disputed building. Which electronic and optical responses can one *piece* of host material emulate by changing its controls? A later experiment assembled molecular graphene with tunable electronic states on a copper surface, providing a measured point of contact with the vision. [McCarthy, sci.nanotech, 2001-11-15](https://groups.google.com/g/sci.nanotech/c/gIiNUHKofNo/m/xknW1_3yEZwJ) · [full archived reply #5353](https://archive.org/download/usenet-sci/sci.nanotech.mbox.zip#5353), `sci.nanotech::9svgua01agm@enews1.newsguy.com` · [Gomes et al., molecular graphene](https://www.nature.com/articles/nature10941)

Build a periodic table indexed by *reachable responses*. A player asks the same simulated patch to emulate one material’s local density of states, switch to another material’s band gap, and hold the response as individual virtual dopants fail. The search outputs electrode settings, a tolerance and temperature range, or a bound excluding the request for a stated Hamiltonian. Independently diagonalize small patches, check withheld spatial spectra and report degeneracies where two proposed “elements” are indistinguishable to the available instruments. The result would let science-fiction materials acquire a precise range of meanings, experiment by experiment.

<a id="find-43"></a>

### 43. The bicycle that gets better as you ride it

“Read "The Practice Effect" by David Brin. He didn't use nanobots, but the effect was much the same as what you describe.” Ian Woollard imagined a bicycle that grows with its rider and becomes lighter where material goes unused. Chris Phoenix recognized Brin’s fictional world in the proposal. The 1994 exchange offered a local rule for testing stress and redistributing matter. It had no way to tell whether a frame optimized by yesterday’s rides would survive an unfamiliar load tomorrow. [Chris Phoenix replying to Woollard, sci.nanotech, 1994-08-02, Internet Archive message #17027](https://archive.org/download/usenet-sci/sci.nanotech.mbox.zip#17027) · `sci.nanotech::31m5gl$pcs@planchet.rutgers.edu`

Give a simulated population of bicycles, bridges and musical instruments the same inert material that can remember loading by moving its struts. Their owners ride trails, carry traffic or play scales. Rust agents propose local changes based only on what their part of the object experienced. An independent mechanics solver charges for each transfer and tests fatigue, resonance and buckling on undisclosed load sequences. Compare with designs optimized once using the same total material and test whether two objects of identical initial shape become detectably specialized for different owners. The game would make a material’s biography an engineering quantity, with repair and forgetting as meaningful as growth.

<a id="find-44"></a>

### 44. The castle in the desert economy

“What if each nanite requires a relativly rare element in order to function?” A Dallas game designer asked for a nanotech role-playing setting. The replies worked their way from one-room homes made of reconfigurable furniture to a dispute over whether a desert hermit could actually build a furnished castle from sunlight and sand. Jay Lewis pointed to elemental scarcity, power collection, and who would write the program. The participants had no common world in which to try their conflicting economies. [Jay Lewis, sci.nanotech, 1994-05-02, Internet Archive message #17413](https://archive.org/download/usenet-sci/sci.nanotech.mbox.zip#17413) · `sci.nanotech::May.2.12.23.52.1994.428@planchet.rutgers.edu`

Make the setting a multiplayer experiment. Let players share replicable designs freely, then vary the geography of minerals, seasonal sunlight, transport capacity and rights to designs independently. A castle is a reachable world state. Its construction must pay for every prerequisite, including the equipment that gathers the energy. The game engine issues a replayable construction history or, when a resource cut suffices, a lower-bound certificate on the earliest possible completion. Run the *same* geography and technology under rival institutions, then change one resource and replay the divergence. It opens a way to test which scarcities a hypothetical manufacturing revolution would actually abolish and which its designers quietly assumed away.

<a id="find-45"></a>

### 45. A microscope that can name the two things it cannot tell apart

“As far as I know nobody has seen anything like atomic resolution -- 10nm would be considered good.” Kevin Purcell was answering a 1991 sketch of an optical nanoscope. One reply pointed out that light spreads after passing through a small hole. Another identified actual tapered-fibre instruments. The old resolution estimate belongs to that instrument and moment. A later cryogenic tip-enhanced Raman experiment resolved individual molecular vibrations at ångström scales under specific conditions. A reconstructed picture can still conceal ambiguity between sample geometry and the shape or position of the tip. [Kevin Purcell, sci.nanotech, 1991-09-26, Internet Archive message #19059](https://archive.org/download/usenet-sci/sci.nanotech.mbox.zip#19059) · `sci.nanotech::Sep.26.17.48.05.1991.17826@planchet.rutgers.edu` · [Ångström-scale vibrational imaging](https://www.nature.com/articles/s41586-019-1059-9)

Build a virtual surface-science instrument that can answer a structural question with two different samples and tip configurations producing indistinguishable readings. Give the operator a finite photon budget and let it choose a new wavelength, height or position to separate the pair. Use GPU forward models to find candidate ambiguities and interval arithmetic on small systems to check the witness at the declared noise level. Evaluate suggested scans against independent synthetic optics, then hide channels of published experimental maps and ask whether the retained channels predict them with calibrated uncertainty. The payoff is an instrument language in which “we saw this bond” comes with the alternative geometries a particular measurement actually excluded.

<a id="section-07"></a>

## Artificial life and changeable games

<a id="find-46"></a>

### 46. Fossils in a universe where reproduction runs backward

“Recently, I designed a "reversible" cellular automaton in which various objects can self-reproduce in a very simple fashion.” Kenichi Morita announced working constructions with Katsunobu Imai on 1995-04-06, down to movies of the process. An inhabitant looking at two descendants faces a different question. Which facts about their ancestor can it possibly learn if the rest of the universe, including debris carried beyond its horizon, participates in reversing the computation? [Morita’s announcement](https://groups.google.com/g/comp.theory.cell-automata/c/lzmMAH3LiXI/m/9adL2-mJKTkJ)

Build a palaeontology for reversible worlds. Swarms can search for paired histories whose ancestors differ and whose surviving fossils agree under a specified observation, while obend runs the local bijections forward and backward on the GPU. A checker verifies both histories, bit-for-bit reversal of the *whole* world, and equality of the observer’s entire accessible record. For positive results it checks a decoder proof on a declared family of ancestors. The outcome is a map of what history survives dispersal, with explicit indistinguishable pasts where inference fails.

<a id="find-47"></a>

### 47. Organisms that inherit the way they invent

“The most important difference from Tierra, is that I do not want to use external mutation but have the mutation operators internally defined.” On 2003-06-24 Will Pearson solicited help turning dissertation work into CodeSoup. Once a population can change its own mechanism for producing variation, a successful lineage does little by itself to show whether that mechanism helped. [Pearson’s project call](https://groups.google.com/g/comp.ai.alife/c/AMwktEcf2HA/m/u9hA0Yhw484J)

Build an archipelago of instruction worlds in which replication, copying errors, and changes to the copier have explicit semantics. Today the same lineage can be replayed thousands of times against environments its ancestors never encountered. Transplant its variation mechanism into matched starting populations, freeze it in another arm, and compare both with a randomized operator matched for edit rate and edit size. Register the environmental switches and adaptation statistic before running the RX. A reproducible transfer of adaptation speed would make a *way of inventing* an experimental object one can extract, exchange, and trace through history.

<a id="find-48"></a>

### 48. A parliament with three playable pasts

“Prescriptive rules can be broken.” On 1994-12-14 Chris Monsour distinguished an Agora player’s duty to post from a vototron that casts a vote by definition. Actual disputes had exposed a gap among the published, pragmatic, and Platonic game states. A reply described passing a rule that makes one change and immediately repeals itself. Those distinctions mattered to people who still had to decide whose turn it was. [Monsour’s proposal](https://groups.google.com/g/alt.games.nomic/c/GGp_mnp-FEE/m/qDciZLURkksJ) · [Kelly Martin’s reply](https://groups.google.com/g/alt.games.nomic/c/GGp_mnp-FEE/m/6jDTfiqyvAwJ)

Turn the archived game into three playable histories. Let an absent post incur a breach, let an automatic vote happen unseen, and let a published score stand until corrected. Use fn to retain the messages everyone could have seen at each date. Agents seat rival tribunals in the branches and play through amendments that change who can amend. Hold out real judgments, test which branches predict them, and have a checker exhibit the first clause and event on which predictions diverge. This would give comparative jurisprudence something rare, past institutions that can still be played under the interpretations their participants fought over.

<a id="find-49"></a>

### 49. Would digital organisms invent weather reports?

“Would the hardware-generated random data be considered data weather?” Robert Bynum asked on 1999-11-21. Lars Olsson wanted communication registers for a Tierra-like world. A reply distinguished data addressed to another creature from asking it to execute the sender’s code. The joke exposes a harder design question. Why would a message acquire a reference to something outside either machine? [Bynum’s reply](https://groups.google.com/g/comp.ai.alife/c/d9vcn21Qd7s/m/Lq5uqyrQoqIJ) · [the proposed mailbox](https://groups.google.com/g/comp.ai.alife/c/d9vcn21Qd7s/m/3sisI-_IwOUJ)

Give far-apart instruction organisms noisy partial views of a *correlated* weather field, local mailboxes, and choices whose consequences arrive after the weather travels. No weather vocabulary enters the rules. GPU populations and replayable game traces now make causal interventions cheap. Swap a sender’s observation between two worlds while fixing the recipient’s sensory history, inject the resulting message, and score the recipient’s decisions against a blinded forecast target. Shuffling messages within weather regimes and severing the channel test for accidental common causes. Success would let one date the appearance of a public fact inside a machine society and translate its first reports.

<a id="find-50"></a>

### 50. A bestiary of creatures that need the universe’s clock

“Also, if anyone knows why random updates don't normally affect the qualitative behaviour of CA's, I'd love to hear it.” Marc Roussel, 1991-08-01, specified an ensemble statistic in a postscript. Bill Mayne’s question distinguished random cell selection, stale reads, and neighbors read at different instants. The replies show why a single comparison of pictures could never settle the issue. A later thread supplied prior work on mutual simulation and on changes to evolutionary games. [Roussel’s reply](https://groups.google.com/g/comp.theory.cell-automata/c/IuGjP4OXxQY/m/3VjATNhrxXMJ) · [the references supplied in 1995](https://groups.google.com/g/comp.theory.cell-automata/c/JZo9TsTOydw/m/fNGUTFklU40J)

Give synthetic universes several legal notions of simultaneity. For each glider, replicator, or cooperative colony, ask whether it persists under bounded clock drift, independent Poisson updates, or adversarial fair schedules. obend can generate the variants from the same local rule and a swarm can search for a smallest schedule that kills a structure. Separate a finite replay witness from a population statistic and from a Lean proof under a stated fairness bound. The bestiary becomes a guide to which forms of organization could outlive the physical machine whose clock first made them visible.

<a id="find-51"></a>

### 51. The game level that reproduced only while somebody watched

“It doesn't check that the imported atom is of the type it needs.” On 2009-05-28 Ralph Hartley spotted a flaw in a 59-rule solution to Organic Builder’s level 19. Tim Hutton later left the simulated cell alone and saw it take in two unwanted particles until the outside lacked material to complete its boundary. An earlier 112-rule solution had already been posted in 2006. The surviving conversation records a successful construction, its attempted simplification, a human intervention that mattered, and an evaluator bug. [Hartley’s reply](https://groups.google.com/g/organicbuilder/c/YsT4OKxXTxc/m/44XHGOkXT0YJ) · [Hutton’s unattended run](https://groups.google.com/g/organicbuilder/c/YsT4OKxXTxc/m/VOOxUbifr5kJ) · [earlier solution](https://groups.google.com/g/organicbuilder/c/B4TF1RReADc/m/yPTMKRLNfnYJ)

Make this the seed of a world championship for designing the local laws of abstract particles. Players submit a law and the class of initial arrangements in which it promises recurring manufacture, sorting, or repair. The game itself searches for a legal collision history that starves the proposed factory. A reference interpreter checks counterexamples and conserved inventories, and an independent proof checker accepts inductive invariants for families of arbitrarily large factories. The original game supplied human ingenuity and ingenious successes. Modern parallel search can turn the exceptional *failed* histories into a public physics curriculum and give every rival a chance to overturn a law’s advertised guarantees.

<a id="find-52"></a>

### 52. Specialize an interpreter by letting its pieces collide

“An interpreter is a program that obeys passive data.” On 2011-10-29 Johnicholas proposed bringing Hartmann, Jones, and Simonsen’s self-interpreter into Organic Builder. Their blob language had a self-interpreter. The game had binary interactions and a constructor demonstration, and Hutton explained that it lacked a way for players to supply their own arrangements. How much of a language implementation can be manufactured inside the same symbolic world as the language? [Johnicholas’s reply](https://groups.google.com/g/organicbuilder/c/mrU5NdMPcyY/m/W0YRciRstDQJ) · [Hutton’s response](https://groups.google.com/g/organicbuilder/c/mrU5NdMPcyY/m/FCQu9yNRnQ8J)

Build a game whose pieces encode a program, its input, an interpreter, and a partial evaluator as ordinary trees of colored symbols. Realize the Futamura projections as constructions in the game. Specializing the interpreter on a program produces a new population of pieces that runs that program on fresh data. Then specialize the specializer. obend supplies an external evaluator and HOL4 can check a simulation relation for terminating programs under specified collision scheduling. Count collisions, transient pieces, and substrate steps saved against interpretation on held-out inputs. A successful projection would give programming-language semantics an experimentally observable cost in a universe with its own laws of motion.

<a id="find-53"></a>

### 53. Geometry that must earn its pixels

“It's nice when such projections arise naturally from the connectivity of the graph.” Tim Tyler replied on 2003-04-27 to a proposal for moving particles represented only by pairwise distances. The original author had a Newtonian sketch, an all-pairs table, and no relativistic construction. Tyler’s reply points to an experiment one can run without settling a claim about our universe. [Original sketch](https://groups.google.com/g/comp.theory.cell-automata/c/RTSgk4bCMQg/m/Et3kv2TcsywJ) · [Tyler’s reply](https://groups.google.com/g/comp.theory.cell-automata/c/RTSgk4bCMQg/m/97VZIHPdm14J)

Build a graph world where surveyors may exchange pulses and remember encounters, while the renderer has no privileged coordinates to reveal. Let swarms invent surveying instruments and geometries for families of local rewrite rules. Relabel every vertex between experiments. Check Euclidean embedding certificates by positive semidefiniteness and rank of the centered squared-distance Gram matrix on finite exact observations. For incompatible geometries, demand a finite obstruction or measurements on unseen vertices that distinguish their predictions. A player could discover that a map has a dimension only at some scales, and another could reproduce the survey entirely from inside.

<a id="find-54"></a>

### 54. Two alien languages discovered through their accents

“Does anyone know of any research into learning or evolutionary systems that develop phone patterns as as result of listening to speech?” C.J. Beyer, 2000-01-27. The doubled “as” is in the post. Replies suggested self-organizing maps and a network that grows during learning. The unanswered distinction is between an acoustic regularity and a contrast that changes what a listener does. [Beyer’s question and replies](https://groups.google.com/g/comp.ai.alife/c/zDo_c8W4hL4/m/0snopNH0A_UJ)

Make two populations with different simulated vocal tracts, microphones, and backgrounds invent ways to communicate in a cooperative game with no supplied syllables. Give a third population only recordings and witnessed actions. A waveform model and Ember’s phoneme-recognition experience supply competing analyses. Test the inferred sound inventories by substituting minimal acoustic contrasts on unheard speakers, predicting which listener actions change, and passing messages across the two communities using only the discovered correspondences. Hold out new combinations of meanings so memorizing whole recordings cannot win. It opens a comparative phonology of languages whose complete social histories and sensory equipment are available for replay.

<a id="section-08"></a>

## Mechanical discovery and common sense

<a id="find-55"></a>

### 55. An animal that invents a sense

On 23 March 1990 Peter Cariani joined a comp.ai argument about whether a machine could possibly know which new sensor to build. He described Gordon Pask's electrochemical apparatus acquiring sensitivity to sound and discriminating two sounds. “We thus have the evolution of a rudimentary ear within a day.” That is Cariani's retrospective report of a particular demonstration. He described the difficulty of recruiting people to investigate its generality. The question he left is larger than sensor design. Can an agent discover that what it already measures is insufficient, then physically change what counts as an observation? [Cariani's reply and references](https://groups.google.com/g/comp.ai/c/mktN4aTM5qE/m/FTgJqQ9ILVcJ) · [1995 discussion of the simulated-sensor loophole](https://groups.google.com/g/comp.ai.alife/c/qldaOixsBYI/m/nO_Mx_5nw3QJ) · [Pask's *An Approach to Cybernetics*](https://archive.org/details/AnApproachToCybernetics_gordon_pask)

Build an embodied game whose controller initially cannot distinguish two situations requiring opposite actions. Give it actuators that can reshape a passive resonant structure, with no menu of candidate senses. Use `spice-smt-bench` and a mechanical model to propose instruments, then have an independently instrumented physical rig play concealed stimuli. The checker demands an initial pair of observationally identical states, a fabricated modification that separates them, and successful decisions under randomized stimulus order, altered coupling and unfamiliar amplitudes. Disconnect the new structure and the distinction must vanish. A win establishes a machine-generated experimental observable and a physical account of what that observable measures. It opens a route to comparative physiology in which the animal can be the inventor of a scientific instrument.

<a id="find-56"></a>

### 56. A republic of locally true worlds

Cyc's microtheories let contradictory accounts coexist. When someone on *comp.ai* asked whether a reasoner should load only the rules for the subject at hand, Sergio Navega caught the cost in one sentence. “The bad side is that this turns analogical reasoning almost useless.” Another respondent described temporary contexts that pull rules from several others, then disappear. The outstanding problem is how to find and justify a useful crossing. [Sergio Navega, 12 September 1998, Scry `comp.ai::35fa802f.0@news2.ibm.net`, Internet Archive mbox](https://archive.org/download/usenet-comp/comp.ai.mbox.zip#15745)

Cliff Joslyn’s *Principia Cybernetica* proposal approached the same difficulty from the other side in 1989. He proposed collaboratively building a philosophy whose changing representational language was itself part of the work. “The form and content of linguistic systems evolve together, and such a tool will evolve with the system of philosophy itself.” He proposed connecting probability, Shannon entropy, thermodynamic entropy and irreversible processes. He also set out the work he could do using TeX, RCS and manual coordination. The project produced a public web of ideas. The original post leaves the mathematical force of each cross-disciplinary link to the reader. [alt.hypertext, 1989-12-23, message `2755@bingvaxu.cc.binghamton.edu`](https://archive.org/download/usenet-alt/alt.hypertext.mbox.zip#14558)

Let mutually inconsistent worlds trade theorems. A physics engine with friction, a game with reversible moves and a ledger with irreversible settlement each publish what an operation means locally. Agents propose dictionaries between two worlds. Lean checks precisely which conclusions travel under each dictionary. Change a time convention or a quantifier and demand a finite countermodel for invalid transports in a fragment with the finite-model property, and an explicit obstruction or open obligation outside it. The interesting score is how many *previously unlinked* problems a borrowed argument solves under a fixed search budget. Success would turn a disagreement between scientific or fictional laws into an occasion to discover their common mathematics.

<a id="find-57"></a>

### 57. Teach a stranger a new kind of resemblance

A student wanted Copycat to grow fresh nodes in its network of concepts. John Rehling, working on Letter Spirit, pointed out that replacing one occurrence of “successor” in a double successor can turn a good analogy into nonsense. “What things are more easily decomposed (like "double successor") and what things are not (like "apple")?” The original system could reinterpret a problem using a prearranged vocabulary. A growing vocabulary must decide which substitutions remain meaningful. [Rehling replying on comp.ai, 27 January 1999](https://groups.google.com/g/comp.ai/c/WZ3zX-5QpzQ/m/TgIWWCuBIYcJ)

Give a population three unrelated playgrounds, such as letters, knot diagrams and two-player games. One member invents a relation and communicates its rules of substitution to a stranger who has never visited the first playground. Typed programs can express those rules. Procedural generation supplies secret families of valid transformations and tempting near misses. Measure the recipient's new abilities, then remove the relation and replay at equal compute. A transferable concept should change both which analogies the stranger accepts and which it rejects. This would let us watch a culture acquire an expressive power its designers never named.

<a id="find-58"></a>

### 58. A mathematical discovery with a receipt from its future user

“Has any of them come up with a proof strategy subsequently used in a real mathematical paper?” Jack Campin asked this about early discovery machines. John Nagle's reply pointed to how unusually well Lisp mutation fit AM's initial mathematics. Another reply explained that Simon's group had set out to model how a scientist could discover something already known. Lenat’s EURISKO made the parts of heuristics editable in a language designed for that purpose. Campin’s demand supplies an independent test of whether such a representational choice helps a stranger. [Campin in comp.ai, 28 February 1989, Scry `comp.ai::2493@crete.cs.glasgow.ac.uk`, Internet Archive mbox](https://archive.org/download/usenet-comp/comp.ai.mbox.zip#68526) · [Lenat’s original EURISKO paper, 1983](https://users.cs.northwestern.edu/~mek802/papers/not-mine/Lenat_EURISKO.pdf)

Build a league of mathematicians whose only currency is a representation, tactic or proof strategy *used successfully by a future stranger*. Agents search for ideas in one formal library and freeze their inventions. Independent agents spend equal search budgets in a sealed, disjoint domain, once with the new idea and once without. Replay accepted proof terms and measure which held-out families now yield, including the time spent translating the invention. Reusable proof libraries and independent workers make Campin's challenge an experiment. This could distinguish a mathematical language that changes what others can discover from one that merely redescribes its training examples.

<a id="find-59"></a>

### 59. What shape is this object to a fly?

“Maybe the shape of an object is best construed as a collection of potential functional and causal interactions between that object and others.” A question about how a line on a map becomes a street led Aaron Sloman to a much larger answer. A retinal image samples an optic array, and the same array can serve balance, fine control or explanation. The historical difficulty lay in specifying the body, intervention and purpose that make a visual distinction count. [Sloman replying on sci.cognitive, 8 January 1994, Scry `sci.cognitive::2gmtcn$g3p@percy.cs.bham.ac.uk`, Internet Archive mbox](https://archive.org/download/usenet-sci/sci.cognitive.mbox.zip#62108) · [Sloman’s reply in a browser-readable copy](https://groups.google.com/g/sci.cognitive/c/cq3KAg4p0j4/m/oUPgE6-V7o0J)

Build a museum in which an object acquires a different geometry for each visitor. A fly, a rolling body and a hand see the same rendered assembly. Each must partition objects by physically attainable acts such as perching, rolling through or unlatching. Generate visually dissimilar objects with equivalent affordances and look-alikes whose hidden joints differ. Compare each animal's predictions against intervention and reachability in the mechanical model, including cases where the evidence is genuinely ambiguous until it moves. Chreatures provides one concrete body and GPU physics can supply the others. A CAD user could ask for a shape that preserves the world of one animal while making a previously impossible world available to another.

<a id="find-60"></a>

### 60. A playwright who must surrender the ending

“We want our interactive fiction to be more like movies or plays, and less like puzzle-fests.” Oz already had a cat who could grow hungry enough to approach a player it feared. Its researchers wanted to author a dramatic destination and give the player the freedom to spoil it. Paul Snively, who had led *Déjà Vu II*, replied that he wanted to join Oz's characters' language to their emotional and physical worlds. Weyhrauch described a year and a half of work on the physical model alone. [Peter Weyhrauch, 28 October 1992](https://groups.google.com/g/rec.arts.int-fiction/c/-l4PSRWrr9M/m/9yE9QGA7XcAJ) · [Snively's reply, 30 October](https://groups.google.com/g/rec.arts.int-fiction/c/-l4PSRWrr9M/m/NXqSQQtiPNYJ)

Write a play as a family of freedoms the audience must retain. The author asks for a moment at which the player understands the cost of betrayal, with a real chance to betray, forgive or leave. Swarms write actors with private histories and intentions. A drama manager can arrange meetings and accidents through ordinary world actions. Use a branching game engine to search for places where one choice secretly leads to the same consequence as every other, or where a character acts on information it never learned. The checker exhibits the distinct endings still reachable from a scene. Players decide whether those scenes move them. This would give a playwright the power to author a dilemma whose resolution genuinely belongs to someone else.

<a id="find-61"></a>

### 61. One mind that has to keep all its appointments

“The resulting algorithm is not always efficient.” Steve Minton was answering a reader who noticed that compiling away Soar's search into learned rules says little about the eventual cost of matching all those rules. Allen Newell wanted one architecture to account for typing, reasoning, taking instructions and developmental changes. Minton’s observation makes that ambition harder. The same compiled knowledge has to earn its keep over a lifetime of different tasks. [Minton, 1 May 1995, Scry `comp.ai::1995May1.213943.2189@ptolemy-ethernet.arc.nasa.gov`, Internet Archive mbox](https://archive.org/download/usenet-comp/comp.ai.mbox.zip#43688) · [Newell's book abstract posted on comp.ai, 14 October 1991](https://groups.google.com/g/comp.ai/c/I0JyRBp5IO4/m/4A04eUQMRtAJ)

Give each candidate theory of cognition one clock, one body, one store of learned rules and an uninterrupted working life. It has to type, reason under interruption, acquire a language and retain old skills. Lock its parameters after measuring it on isolated tasks. Make it predict *before the data are revealed* how a new task changes error distributions and reaction times on an old one. Exact execution traces expose the cost of each learned rule. GPU cohorts and published behavioral data make many rival architectures affordable. The prize would be a model with a falsifiable account of which habits interfere, which skills transfer, and what a mind ought to forget.

<a id="find-62"></a>

### 62. A seminar whose students can prove they understood each other

“The theory tries to explain how meaning is communicated between two or more intelligent entities.” This reply about Gordon Pask's Conversation Theory came from a thread asking what makes the participants in a good graduate seminar leave wiser. Pask's project already existed. The difficulty for a computational experiment is that two speakers can agree on every word while attaching incompatible operations to those words. [Reply to Theory of Conversation, 19 February 1995, Scry `sci.cognitive::D49nz4.70J@demon.co.uk`, Internet Archive mbox](https://archive.org/download/usenet-sci/sci.cognitive.mbox.zip#58476) · [Dik Gregory’s reply](https://groups.google.com/g/sci.cognitive/c/oApCyIBDyOA/m/0a0cwLFDNzoJ)

Create a school in which agents arrive with different private mathematical languages. One knows knots by diagrams, another by braids, and a third can manipulate a virtual cord. Teachers and students may exchange examples, arguments and counterexamples. After class, take away the transcript. In private, each must solve new tasks in the other's language and teach a fresh student to do the same. Generate forgotten cases with a checker, blind the alphabets, cap the communication budget and compare with a no-seminar control. The distribution of successes and counterexamples gives a measurable answer to what was communicated. It would make teaching across incompatible machine representations a reproducible experiment.

<a id="find-63"></a>

### 63. A creature that can feel its own learning go wrong

“The latter argues that a certain type of feeling is the self-monitoring of a process of adaptation.” Ian Wright described this idea in reply to an educator asking how accounts of learning could set emotion aside. Birmingham's Sim_agent toolkit let designers vary resources for planning and perception, and investigate loss of control of attention. The open causal question is whether monitoring the *act of changing* yields a distinctive behavioral capacity. [Wright, 17 April 1996](https://groups.google.com/g/sci.cognitive/c/ri5etd1DhwE/m/T5zFVMno4QAJ) · [Sloman describing the toolkit, 28 July 1996](https://groups.google.com/g/comp.ai/c/OIrHueZVs3U/m/1Bapn3JSGPMJ)

Create animals that perceive the rate at which their own habits are changing. Give two populations identical bodies, rewards and outside observations, and give only one a readout of its internal adaptation. Arrange a body change, a tool change and a briefly interfering habit to produce the same initial sensory error. Have each creature choose whether to persist, switch tools or rehearse. Cross-wire the readouts between matched agents and preregister which choice errors and recovery times should swap. An instrumented simulator permits these transplants without guessing what a human subject meant. The payoff would be a causal vocabulary for animating characters with something at stake internally, and an experiment about adaptation whose outcomes can contradict its designers.

<a id="section-09"></a>

## Languages as media

<a id="find-64"></a>

### 64. Pac-Man’s peas get to define space

In Etoys the peas could detect being eaten. A job that looked like Pac-Man’s became easier when the scenery did it. The obstacle surfaced when Bert Freudenberg tried to carry the trick beyond a maze. “However, this seems to be only applicable to geometrical problems, you need a certain topology to find the collaborating agents.” Joshua Gargus’s next reply proposed Linda tuplespaces as a place to look. [Freudenberg, FONC, 2008-10-21, article 872](nntp://news.gmane.io/gmane.comp.lang.smalltalk.fonc/872) · [Thread index mirror](https://fonc.vpri.narkive.com/Q3RITMvf/particles-fields)

Give ordinary software a geometry it can change while it runs. In a city game a strike changes who can deliver goods to whom. In a proof editor a lemma changes which conjectures can borrow evidence from each other. Both could use the same language for creating neighborhoods and propagating influence. obend’s interaction nets and GPU graph kernels supply a way to update those neighborhoods locally, while `fn` can record their history. Against a slow whole-graph interpreter, compare the field after edge additions, deletions and concurrent rewrites. Specify when it must converge, then make the engine exhibit a history when it can oscillate. A programmer could write down how influence travels through a community without appointing an object to know the whole community.

<a id="find-65"></a>

### 65. Teach a gesture how to teach gestures

“Has anyone see programming by demonstration environment that is extensible in demonstration mode?” John Carlson’s question contains the useful extra level. Dan Cook replied that Lively made its surroundings mutable while the language of that mutation remained JavaScript. Another participant proposed teaching people to build Frank as one might teach compiler construction. The VPRI STEPS team’s KSWorld paper describes an editor assembled from the same graphical components as its documents. [Carlson, FONC, 2017-03-01, article 4969](nntp://news.gmane.io/gmane.comp.lang.smalltalk.fonc/4969) · [The team’s report, p. 21](https://tinlizzie.org/VPRIPapers/tr2012001_steps.pdf#page=21) · [Thread index mirror](https://fonc.vpri.narkive.com/xM3QPD2u/extensible-programming-by-demonstration)

Build an image in which two people can demonstrate an editing gesture, then use the same interface to change what the demonstrator understands by repetition, selection or analogy. Typed program synthesis can enumerate rival readings of a demonstration. For a bounded language, the machine can produce a scene on which two readings disagree or prove they agree throughout that domain. The decisive experiment is transmission. Have one image teach an independently booted one a new demonstration language, let the second teach a third a skill unavailable in the original vocabulary, and score all three on previously unseen scenes. A community could pass on its ways of inventing tools as executable practices.

<a id="find-66"></a>

### 66. Do field science inside a three-manifold

“Thus it allows to run complex time-based simulations and achieve a very deep level of collaborative interactions.” Nikolay Suslov was announcing working software. Collaborative Curved Space Explorer 1.0a brought Jeff Weeks’s renderer into Smalltalk and Croquet, and the replies establish that there was even an experimental Open Cobalt port. The supplied geometry was known to the people building the explorer. What could its *inhabitants* discover? [Suslov, Croquet-devel, 2009-12-14, article 4267](nntp://news.gmane.io/gmane.comp.lang.smalltalk.croquet.devel/4267) · [Illustrated release](https://nsuslovi.blogspot.com/2009/12/collaborative-curved-space-explorer-v10.html)

Give a team clocks, light signals and portable frames. Hide the quotient used to construct their universe. They can send explorers around loops, bring their frames back together, infer holonomy and propose a fundamental domain or a family of spaces consistent with the data. GPU clients make observations in real time and commit their instrument readings to a shared log. Check proposed group relations, predicted loop closures and interval-enclosed measurements along unseen paths. Include pairs that look identical throughout the region a finite expedition can reach. Success opens multiplayer experimental topology in which the discovery, and the limits of discovery, belong to the inhabitants.

<a id="find-67"></a>

### 67. Give Arrow’s universe a memory geography

TUNES participants compared Brian Rice’s Arrow system with Pile. In both, an arrow can have other arrows as its endpoints, so one relation can represent the objects, their definitions and the acts of redefining them. Kyle Lahnakoski wanted to know where the related pieces landed in memory. “This usually turns out to be main memory speeds which is an order of magnitude slower the the L1 cache.” Ordinary heaps sometimes obtained spatial locality by accident. A relational image could scatter one object across the store. [Lahnakoski, TUNES, 2007-06-18, article 4079](http://lists.tunes.org/archives/tunes/2007-June/004096.html)

Run a parser, its optimizing rewrites and the game they compile inside one mutable graph of arrows. A hot neighborhood gets a dense array, an object layout or a GPU tile while keeping its persistent arrow identities. obend provides compiled alternatives and `fn` can retain earlier graph versions. After every migration compare arbitrary graph queries and identities against a literal graph interpreter. Count bytes moved, cache misses and wall time, including relocation, on workloads that switch from playing the game to debugging the compiler. Beating each static layout somewhere is easy. Adapting across workload changes cheaply enough to win over the whole run would let a debugger query code, optimization history and yesterday’s world through one representation.

<a id="find-68"></a>

### 68. Two objects can disagree about what “self” means

Sideways composition can require both the identity that received a message and the fragment supplying its state. Piumarta explained why a method-lookup hook alone could not create the extra hidden argument in an existing calling convention. “(Controlling the scope of customised ABIs is probably a much harder problem than providing the customisation itself.)” COLA had already demonstrated extensible object machinery. The unanswered part was letting different pieces of a running image govern the meaning of a send without corrupting each other’s calls. [Ian Piumarta, FONC, 2008-06-13, article 671](nntp://news.gmane.io/gmane.comp.lang.smalltalk.fonc/671) · [Thread index mirror](https://fonc.vpri.narkive.com/YKIxnJ2A/sideways-composition-and-metacircularity)

Build a colony of object languages in one live image. A prototype keeps receiver and fragment distinct, a historical Smalltalk guest expects one self, and a debugger installs a temporary third interpretation for a single dynamic extent. obend can describe the callee’s semantics while a CakeML checker validates generated calling adapters. Exercise nested callbacks, nonlocal exits, suspended continuations and methods already active when the convention changes. Compare every send and resumption to an explicit interpreter for each participating language. If two conventions cannot compose, produce the callback and the two different receivers a caller could observe. Independent communities could evolve the meaning of objecthood in a shared image and discover precisely where translation ceases to be faithful.

<a id="find-69"></a>

### 69. A lambda reactor that has to pay for forgetting

“Chemistry is already a functional language, so I'm not so sure that there's any more baked in than what chemical reaction rules give you.” The following day a respondent identified a particular gift Fontana’s artificial chemistry gives its inhabitants. Applying one lambda term to another can discard the history that would let the product fall apart again. This was a disagreement about what a computational experiment had silently assumed. [Wesley Smith, FONC, 2011-09-20, article 2565](nntp://news.gmane.io/gmane.comp.lang.smalltalk.fonc/2565) · [Reply, 2011-09-21, article 2566](nntp://news.gmane.io/gmane.comp.lang.smalltalk.fonc/2566) · [Thread index mirror](https://fonc.vpri.narkive.com/wXZ6xMKK/making-matter-come-alive)

Use obend interaction nets to run two universes of terms. One admits ordinary irreversible application. In the other, local rewrites retain or explicitly export enough information for an inverse, consuming a limited supply of clean storage. Give neither a host instruction to reproduce or a fitness reward. Search for self-maintaining families of expressions as storage and information exchange vary. A small checker must undo recorded microscopic histories exactly, balance the resource account and reproduce the statistical comparison against random rewrites with the same budget. Then isolate a family, delete its most frequent term, and measure which organization regenerates across fresh seeds. Even failure could locate the step where an artificial world had been borrowing its apparent organization from the evaluator.

<a id="find-70"></a>

### 70. Let a sleeping city live through Tuesday

“We had this problem in WiscWorlds.” Howard Stearns was explaining why an island saved on Friday could take ages to return on Monday. Each sky-box update scheduled the next one. While the island slept there was just one pending event, however much time elapsed. The team froze world time on disk. Persisting a queue preserved the problem exactly. [Stearns, Croquet-devel, 2006-08-23, article 1762](nntp://news.gmane.io/gmane.comp.lang.smalltalk.croquet.devel/1762) · [Worked queue example, article 1764](nntp://news.gmane.io/gmane.comp.lang.smalltalk.croquet.devel/1764)

Can a world continue to have a falsifiable history while nobody pays to step it? Write an algebra of skip-ahead operators for recurring behavior, then let obligations between districts interrupt a skip. A closed railway timetable, a periodic market and a crop counter might each jump a week alone. A delivery due on Wednesday couples them. `fn` can keep the incoming event boundaries, and a swarm can synthesize and prove skip laws for obend components. Have an independent simulator replay every tick for randomly chosen shorter intervals and witness intermediate deliveries. Certify composition at the boundaries, count events actually evaluated, and include an unpredictable component for which the engine has to fall back to stepping. This opens persistent games where an absent city can acquire debts, miss a rendezvous and audit what happened on Tuesday.

<a id="find-71"></a>

### 71. Copy a behavior out of a running world

“I'm thinking more about copying behavior between different address spaces.” John Carlson was replying to the example of moving Scratch blocks between sprites. Yoshiki Ohshima pushed the issue further. If the languages differ, what executes the copied code, and how does the recipient recognize what it has brought along? [Carlson, FONC, 2013-03-30 UTC, article 3985](nntp://news.gmane.io/gmane.comp.lang.smalltalk.fonc/3985) · [Ohshima’s reply, article 3986](nntp://news.gmane.io/gmane.comp.lang.smalltalk.fonc/3986) · [Thread index mirror](https://fonc.vpri.narkive.com/vw6seU7e/behavior-reuse-through-copy-and-paste-between-applications)

Allow a player to pick up a mechanic from a running game, including its timing and state, and paste it into a world with a different engine. Select a formation maneuver from a reconstructed RTS while it is already in progress. Let the destination bind its own movement and collision primitives. Using `don` as a behavioral oracle and obend as the destination, package a state relation, an event adapter and a description of the environmental powers the mechanic needs. At a cut in mid-maneuver, fork both engines and vary the upcoming commands and collisions. Check trace correspondence over the declared interface and construct a distinguishing play sequence for rejected bindings. This would give players an experimental language of mechanics whose vocabulary comes from games they can actually play.

<a id="section-10"></a>

## Fifth-generation computing and its descendants

<a id="find-72"></a>

### 72. Put five extinct computer architectures under natural selection

“What kind of hardware architecture can support such an efficient parallel execution?” ICOT's Keiji Hirata asked in 1991, quoted in David Kahaner's 28 February 1992 report, posted 29 February. Five teams built different Parallel Inference Machines for the same KL1 language. They varied the memory and interconnection structures. The project also produced an operating system and applications. Its participants could compare five expensive physical answers to Hirata's question. [The KL1 engine report](https://groups.google.com/g/comp.ai/c/pfqpz-o2SMA/m/UCTR4tCSFEcJ) · [Specifications posted in reply to a high-school student](https://groups.google.com/g/comp.ai/c/n5rehNB3qXI/m/m6_mtATSEvEJ)

Reconstruct those architectures as the founders of an evolving population. Give machines a fixed budget of wire, storage and energy. Let a second population invent logic programs that defeat the prevailing architecture, and permit tools, allocation policies and topologies to breed together. Run candidate designs against an independent emulator and reject any observable answer the KL1 semantics excludes. Periodically synthesize descendants through obend’s RTL backend and see whether predicted latency and traffic survive physical implementation on previously unseen clause families. The object would be a fossil record of when a workload selects for a cache, a network, a scheduler, or something with no counterpart in the original five.

<a id="find-73"></a>

### 73. Generate the case that makes two civilizations’ courts disagree

Shunichi Uchida reported what HELIC-II actually did. “To analyse a given case and predict all the possible judgements, Helic-II used two knowledge bases and two inference engines.” One searched precedents. The other used MGTP, a parallel model-generation theorem prover. The follow-on group attempted prosecutor–lawyer debate. Uchida describes the difficulty of obtaining the necessary background knowledge from legal specialists. 15 December 1994. [Uchida’s report posted on comp.ai](https://groups.google.com/g/comp.ai/c/1Qg1_vJqeeg/m/McsvSpXUMFsJ)

Start with two game civilizations sharing the same statute and let them accumulate different precedents over centuries of replayable history. Build a *case generator* that finds the smallest dispute that legally distinguishes them, including the point where they once could have reconciled. Swarms can construct histories and adversarial interpretations while model finders search finite legal universes in both directions. Require a derivation for each admissible judgment, a checkable finite exclusion argument for any allegedly impossible judgment, and an exhaustive small-world oracle for the proposed distinction and minimality. A treaty negotiation could then be played by exchanging concrete counterexamples and observing which differences the parties elect to preserve.

<a id="find-74"></a>

### 74. Build a chamber ensemble that can invent a feeling together

In Osaka, Seiji Inokuchi's laboratory demonstrated a score-to-performance system and its converse. “Another experiment goes in the other direction, from sound to score automatically.” David Kahaner, writing after visiting the lab, described the larger *kansei* ambition as a robot responsive to music and a model of the listener as well. 29 June 1992. Their demonstrations established two transformations. The open question was how independent bodies could acquire a shared expressive convention. [The visit to the Laboratory for Image Science and Technology](https://groups.google.com/g/comp.ai/c/zrLsh9XDhMc/m/oO2_agDeco0J)

Give several embodied synthetic performers and human guests instruments with different affordances, partial hearing, finite breath or inertia, and no agreed score. Let them invent a musical signal for yielding the lead, asking for delay, or recovering after an unexpected entrance. Learn each participant's model of the others from the sessions. Swap players, vary the instrument mechanics, edit one candidate cue, and have a blinded evaluator predict both who responds and *how* from genuinely held-out performances. A shuffled-cue ensemble and a tempo-only accompanist supply controls. The measurable object is a convention that transfers and can be counterfactually broken. This opens a way to study how two perceptual worlds build an aesthetic in common.

<a id="find-75"></a>

### 75. When can a parliament of possible histories close the vote?

Bo-Ming Tong asked what happens when a concurrent computation collects *all* answers from an activity still receiving messages. Should a local deadlock trigger a choice, or must the entire system stop? The reply included working Andorra Kernel Language code for a stream merger whose inputs can split while it runs. “Solutions collected by aggregates have to be quiet in the sense that they do not restrict variables external to the aggregate.” 23 June 1993. [The AKL reply and its executable example](https://groups.google.com/g/comp.lang.prolog/c/IyHK2hVcXGY/m/dcN1VJbPhWwJ)

AKL could inspect dependencies in its execution configuration. A branch of history on a disconnected machine has no such view. Combine `fn`'s delay-tolerant replicas with the branches of `resequence-rs` to build a universe in which inhabitants can ask which pasts remain possible while evidence is still arriving. A branch may publish a final answer if it supplies a proof that no permitted future binding can change it. In a bounded world, deliver facts on both sides of every partition and compare each certified answer set with exhaustive execution. A single prematurely sealed branch refutes the implementation. A permanently open input should remain visibly unresolved. This gives players and distributed scientists a way to distinguish an empty set of explanations from an unfinished search.

<a id="find-76"></a>

### 76. Teach a city to program by living in it

Ken Kahn described concurrent logic through the actions of a child inside ToonTalk. “You train robots, give birds messages to deliver, load up trucks that construct new houses, and more.” 30 November 1998. The product shipped with Java applet generation. Its clauses, communication rights and spawned processes already had physical counterparts. [Kahn’s release announcement](https://groups.google.com/g/comp.lang.prolog/c/M8TCDhY74Gw/m/iJsmfkbBnNQJ)

The designers supplied this vocabulary. Give the residents of a shared game the power to invent new *public* operations by demonstrating them to one another. A market can invent an escrow practice using birds and houses, then another generation can reimplement it using entirely different objects. An obend elaborator would translate demonstrations into concurrent clauses and explicit transfers of authority. Remove the founders, ask fresh residents to resolve held-out disputes using only what survives in the city, and construct a distinguishing client whenever two purportedly equivalent institutions disagree. The result would make cultural transmission of actual computation observable, right down to the lawsuit that exposes the difference between two implementations.

<a id="find-77"></a>

### 77. A civilization with a material account for computation

Saumya Debray answered a claim about Janus and compile-time memory recycling from experience implementing it. “Unfortunately, the two-occurrence restriction isn't as much of an advantage as it's made out to be.” 26 May 1994. Array alias checks crossed into undecidability, matrix multiplication became awkward to express, and the extra bookkeeping made ordinary loads and stores expensive. The team dropped the restriction. [Debray’s reply](https://groups.google.com/g/comp.lang.prolog/c/WygtrLLgOrQ/m/DlD3-juKYPEJ)

Give a civilization a genuinely finite stock of cells from which to build working memory, buildings and offspring. An obend interaction-net implementation could choose proven reuse for fragments whose access patterns admit it, charge cells for copies elsewhere, and expose those costs to the inhabitants. Compare candidate representations against a conventional collector on the same memory budget, including irregular arrays and wide fan-out. Independently replay the cell account and compare completed work and load/store traffic across generations. One double-spent cell invalidates the economy, and a slow representation loses in the game. Space, lineage and computation would then compete for the same physical resource under rules other residents can inspect.

<a id="find-78"></a>

### 78. A world whose inhabitants can discover where its physics changes resolution

In a discussion of concurrent constraints and hybrid models, Thomas Kiehl explained that his simulator assigned different reactions to continuous or stochastic engines. “Also this allows us to run various experiments by changing the set of reactions assigned to each method.” His message survives inside Vijay Saraswat's reply, 15 June 2003. The assignment lived in a configuration file, and the participants worried about synchronizing both clocks and state variables. [The SBML working-group exchange](https://groups.google.com/g/sbml-discuss/c/qf02mrslYwc/m/QnRYTL0w32EJ)

Build an experimental world whose materials can be simulated as individual grains, continuous flows, or stochastic jumps. Its inhabitants design instruments to catch the simulator switching descriptions. The world gets a compute budget and tries to coarsen regions while preserving a specified family of observations. The experimenters get the same intervention rights before and after each switch. GPU ensembles and exact small-system enumerations can check advertised bounds on event probabilities. Experimenters earn resources by proposing a reproducible observation outside the bound. A rare-event experiment that distinguishes two descriptions where their mean trajectories coincide is a win. The resulting atlas would tell a physicist exactly *which instrument makes a continuum stop being a continuum*.

<a id="find-79"></a>

### 79. Preserve a science through the extinction of its medium

Toshio Yokoi's Knowledge Archives program counted circuit diagrams, musical scores, sound and equations as knowledge-bearing media. Its inventory went well beyond writing. “Knowledge representation media consist of natural languages, formal languages, picture languages, images, and sounds.” Yokoi's 1993 article was reproduced on comp.ai on 10 October 1994. The plan initially relied on natural and formal language as common media. [Yokoi’s program in the archived posting](https://groups.google.com/g/comp.ai/c/r8TyBUx-yvU/m/U82RFPWgFwIJ)

Construct an archive that can lose its native medium entirely. Begin with a small science of acoustics encoded in paper diagrams, equations, executable instrument models, and performances. Isolate four teams, remove a different medium and all direct copies of it in each branch, then ask each team to reconstruct instruments or experiments using only the surviving representations. Modern transcription models can propose translations, physical simulation can execute them, and theorem provers can track which claims survive. Seal the exam first. It should contain novel interventions and pairs of theories that agree on the archived demonstrations but disagree on an untried performance. The output is a dependency map of what a civilization must transmit for another civilization to recover a piece of science.

<a id="section-11"></a>

## Engelbart, Xanadu and collective intellect

<a id="find-80"></a>

### 80. An experiment on Engelbart's third activity

Can a research community acquire the ability to improve *how it learns to improve*? In Engelbart's ABC model a lab does research at A, changes its research methods at B, and learns how to discover and evaluate better methods at C. An actual practitioner, Bernie DeKoven, wrote on 2000-01-23, “My interest is in nurturing a dialog about new human roles and skillsets that will need to coevolve with the evolution of the DKR.” He described the technographer who synthesized a meeting in front of its participants. This role existed. The difficulty for an experiment was that you could neither fork its human practitioners nor hold research conditions constant across generations. [UnRev-II exchange](https://dougengelbart.org/colloquium/forum/discussion/0093.html) · [1991 seminar announcement](https://groups.google.com/g/comp.groupware/c/PsBmsp6VZ8w/m/hCLznu7jJkIJ) · [Institute account of the ABC model](https://dougengelbart.org/content/view/192/)

Make competing research institutes out of swarms. Supply each with the same starting image, compute budget and technical problems. One can change its methods, another can also invent roles, experiments and selection procedures for changing methods. Give their descendants unfamiliar problem families and allow each institute to export its methods to another. Use `cv` to replay lineage, and independent kernels and binary oracles to measure valid discoveries per unit of total expenditure, including C work. The strongest result would be a transferable improvement in the *rate of adaptation* after domain changes, one that survives removal of the original workers. A laboratory constitution could be passed from one research community to another and judged by the changes it made possible there.

<a id="find-81"></a>

### 81. The republic of editions

Imagine publishing a counter-edition of a book, film or playable world, with the contributors to the borrowed parts still able to collect their terms. Someone who met the Xanadu team during its Autodesk period recalled on 2015-11-29, “Readers of the new document paid to view it, and payments were apportioned between the contributors.” The same participant identified synchronized bidirectional links and settlement beyond one machine as sticking points. [Roads to Xanadu, participant's reply](https://news.ycombinator.com/item?id=10646481)

Let a publisher select signed spans, performances and executable scenes from independent archives, then publish an edition that can itself be quoted. Persistent logs, threshold commitments and proofs of conserved balances make a federation with bounded offline spending worth trying. Partition the publishers, create nested editions with repeated occurrences, reconnect in different orders and compare the cents owed to every contributor against an independent interpreter of the terms. Give the mint two purchases of the same price and measure whether its transcript reveals the reading choice. The ambition is a medium in which changing somebody else's published work and paying its contributors are both native operations.

<a id="find-82"></a>

### 82. What is a document after you abolish files?

A company working in hypertext asked what it could possibly hand an outsider as a working paper, or treat as the unit of configuration control. Bob Weiner's reply on 1992-01-22 gets to the heart of it. “The open questions are where to start the search and how to limit its fan-out.” His answer included a traversal of bounded depth. Depth alone cannot tell you whether the unvisited node supplies the hypothesis on which the whole paper turns. [alt.hypertext, “What's a document?”, message `RSW.92Jan22014806@icarus.cs.brown.EDU`](https://archive.org/download/usenet-alt/alt.hypertext.mbox.zip#13776)

Build an edition compiler for a mesh of experimental observations, proofs and runnable artifacts. State a question and a bounded language of permissible interventions, then extract an independent publication that answers them exactly as the full mesh did at a named event cut. The Lean dependency graph and an `fn` snapshot give two different kinds of evidence about what can be omitted. Take the source network offline, compare every intervention in finite cases, and exhibit a discriminating query when deleting one more dependency changes an answer. This gives a scientific dispute, or the reasoning behind an extinct game's rule, a way to survive the disappearance of its parent institution.

<a id="find-83"></a>

### 83. An encyclopedia with competing editorial constitutions

Before Wikipedia, Interpedia contributors worked out how rival reviewers could attach seals, register disapproval and link the study that overturned a result. On 1994-02-28 Paul Crowley asked, “What should happen when you try and follow a hyperlink for which you don't have a SOAP?” SOAP was a Seal of Approval. By May one of the infrastructure developers reported that discussion had stalled while he tried to find uninterrupted time to implement it. [Crowley's three open questions](https://groups.google.com/g/comp.infosystems.interpedia/c/hor9BZ-UkEo/m/yPVVXv-pLVgJ) · [seals of disapproval](https://groups.google.com/g/comp.infosystems.interpedia/c/jL2hrtnr4ek/m/0niQ1ghem9QJ) · [developer's status report](https://groups.google.com/g/comp.infosystems.interpedia/c/cfvS1vtpeR8/m/noWRJs242S4J)

Build the same encyclopedia a thousand incompatible ways. Readers choose organizations, delegation rules and standards of evidence. Reviews live outside the author's control and specify exactly which claims, assumptions and editions they cover. Swarms can check formal components and collect negative reviews. Introduce a valid signature over a passage whose surrounding quantifier has changed, a later retraction, a circular chain of endorsements and two honestly disagreeing reviewers. Require each edition to explain inclusion and rejection from its declared rules, terminate on cycles and expose precisely where its answer diverges from a rival's. An independent editor could publish a whole school of interpretation, and another could locate the smallest substantive disagreement between them.

<a id="find-84"></a>

### 84. A historian can run the decision backward

“Then, a historian could play the discussion back like a movie, or play it backwards.” Alexander Shapiro, 2001-08-23. The thread on “Maleable Archives” distinguishes the record an investigator needs after an aircraft failure from the corrected account an engineer needs to learn the design. Participants proposed freezes, forks, editorial authority and a wiki beside an argument map. None of these by itself recovers what a participant could have known when a decision was made. [Shapiro's reply](https://dougengelbart.org/colloquium/forum/discussion/2983.html) · [the investigator's objection](https://dougengelbart.org/colloquium/forum/discussion/2882.html)

Make a history engine with two time coordinates. One records when a claim was supposed to hold, the other when a particular participant could first see it. Editors can rewrite an explanation while preserving the evidence available at each vote, including dissent and corrections not yet delivered. Use `fn` to reconstruct per-observer causal cuts and replay simulated design reviews in both directions. Insert an accurately backdated postmortem into the archive, then ask a blinded replay agent to diagnose the failure one day before the decision. The checker must exclude the late information, reproduce the contemporary view, and still let today's reader benefit from the correction. This would allow controlled experiments on hindsight and institutional memory.

<a id="find-85"></a>

### 85. A programming language in which a pun can be correct twice

Engelbart's colloquium ran into a difficulty with assigning each fine-grained fragment one meaning. A poet replied, “The potential for ambiguity came not only from the different meanings a word could have, but from sound-alike words, as well.” Eric Armstrong, 2000-10-27. He illustrated the problem with a line that unfolds into three different utterances when spoken. Paul Fernhout's earlier example was a gesture towards a tree that might indicate food, shelter or a trail marker. A hyperlink could pick a referent. It had no contract for preserving several *intended* readings through performance or translation. [Armstrong's response](https://dougengelbart.org/colloquium/forum/discussion/1885.html) · [Fernhout's argument](https://dougengelbart.org/colloquium/forum/discussion/1881.html)

Build a game whose laws are a performed poem. Its author supplies a finite sound grammar, scene semantics and the several interpretations essential to each line. Players change context, rhythm or punctuation to make different readings actionable. Weighted phoneme recognition and proof-checked world transitions make it possible to author all three layers together. For the declared grammar, enumerate readings of the *same audio* and produce distinct playable witnesses. Reject a translation that preserves the literal sense but loses a required path. Held-out speakers test the acoustic implementation independently. The result would give playwrights and language learners an instrument for composing deliberate ambiguity and hearing exactly what breaks in translation.

<a id="find-86"></a>

### 86. The reef that defeated a universal knowledge repository

Dewain Delp asked how people with incompatible views of ownership could use a shared knowledge repository when a visitor emptied an island reef. Eric Armstrong answered on 2000-06-22, “I don't think that any mechanism in the world will help people resolve issues that stem from fundamentally disparate goals.” Jack Park proposed that federated repositories detect depletion. What happened to the fish? Which settlements would the parties accept? The two questions call for different evidence. The original discussion had neither a common experimental reef nor executable accounts of the competing interests. [Delp's scenario](https://dougengelbart.org/colloquium/forum/discussion/1383.html) · [Armstrong's reply](https://dougengelbart.org/colloquium/forum/discussion/1385.html) · [Park's proposal](https://dougengelbart.org/colloquium/forum/discussion/1386.html)

Build a persistent archipelago game where agents observe different samples of the same fishery and can actually reject a treaty. Communities specify their own minimal survival and livelihood conditions. GPU population ensembles model uncertain recovery. A solver searches for treaties surviving observational uncertainty and self-interested deviations. Publish either a feasible policy with explicit ecological assumptions or, for the finite policy class, a checked certificate naming an incompatible subset of demands. Run rival treaties against previously unseen seasons and private fleet strategies. This makes it possible to see when an extra sensor, a side payment or a different decision rule would truly change the political possibilities.

<a id="find-87"></a>

### 87. A newsgroup that acquires a past on the day it is founded

In a 1992 exchange about an Autodesk Xanadu newsreader, Edward Vielmetti proposed that an agent's search results could become a group's shared prehistory. Tuning a standing query, scheduling it and storing its results could constitute a new community. His contemporary ingredients were WAIS, cron and a disk budget. Participants could navigate article IDs and still lose the earlier conversation to expiration. “You then work with this set of text as if it were a newsgroup, applying your normal news software or mail reading stuff to it.” [alt.hypertext, 1992-03-26, message `1992Mar26.223820.9851@msen.com`](https://archive.org/download/usenet-alt/alt.hypertext.mbox.zip#13760)

Found a research society around a question no original group shared. Reconstruct its conversations across changed terminology, languages, missing parents and independent rediscoveries, identifying retrospective associations separately from actual historical replies. Today archived threads, semantic retrieval and `fn`'s NNTP model let the derived society become a continuing, forkable public forum. On old time cuts withhold a later field name. Measure whether its emerging school recovers independently documented antecedents, beats a keyword baseline, and never attributes a response to a paper the respondent could not have seen. New contributors would enter a conversation older than its name and could dispute every editorial inclusion.

<a id="find-88"></a>

### 88. Walk through the quasar the catalogues actually permit

“What would it look to be inside the jet?” Brent Turcotte asked on sci.astro, 2001-01-14. Turcotte wanted the radiation spectrum and dynamical conditions at the observer’s location. A picture and a source catalogue each supplied only part of the answer. Turcotte proposed Ted Nelson's multidimensional GZigZag structure to link measurements, and returned two days later with a proposed zoomable axis. Scientific catalogues already existed. A Gzz developer subsequently attributed his project's abandonment of that data structure to patent concerns. [Original proposal](https://groups.google.com/g/sci.astro/c/-LDGH7zpOsQ/m/udk3pMq8IgIJ) · [follow-up](https://groups.google.com/g/sci.astro/c/-LDGH7zpOsQ/m/W3wejaz4QVsJ) · Haskell-cafe, 2005-12-23, message `43AC5F25.5060402@kaijanaho.info`.

Build a quantitative atlas you can enter at any point, epoch and frame. A sky generated for that observer must lead back through instrument bandpasses, redshift, catalog cross-identifications and model assumptions to the observations that permit it. Modern survey products and GPU radiative transfer make it practical to render a family of compatible skies. Use the Rust simulation and Lean unit/frame machinery to check invariance of photon observables, then withhold real bands from the inversion and test the predicted intervals. Make the atlas exhibit mutually incompatible interiors when present observations cannot distinguish them. The result would let a science-fiction author walk into an actual source and tell which astonishing things could still be true there.

<a id="section-12"></a>

## Extropians and SL4

<a id="find-89"></a>

### 89. The exoself as an experimental instrument

“How does one go about entering a simulation, minus the knowledge that it's a simulation, without violating the constraints of informed consent?” Eliezer Yudkowsky asked this on 21 February 2000. Billy Brown’s reply drew out the experimental consequence. A single outside mind could inhabit a population, yet an inhabitant’s access to outside facts could invalidate an economic or political experiment. The correspondents could describe the separation, but had no population of inspectable, forkable minds on which to try it. [Question](https://diyhpl.us/~bryan/irc/extropians/extracted-extropians-archive/archive/0002/53210.html) · [Brown’s reply](https://diyhpl.us/~bryan/irc/extropians/extracted-extropians-archive/archive/0002/53236.html)

Give one player simultaneous residency in an entire town through persistent agent roles. Each has its own observations and memory. An external controller retains a previously authorized exit. Use obend capabilities and a Lean information-flow model to prove an inhabitant’s observation trace is invariant when only a sealed outside fact changes. In the running town, randomize that fact, test whether inhabitants can predict it individually or in coalitions, and exercise exit at every class of scheduling point. The result would let the same experimenter know an answer, live through its discovery from several sides, and identify exactly where those perspectives began to contaminate one another.

<a id="find-90"></a>

### 90. A calculus for reuniting divergent selves

“What determines how close a duplicate is to the original?” Mike Dougherty, 16 March 2008. The SL4 dispute followed two branches of one person to a bookstore and a movie. Lee Corbin pointed out that receiving the collected works of Shakespeare differs considerably from having read them. A combined transcript might preserve facts while destroying the abilities each branch acquired. The proposed human uploads were conjectural. Persistent machine learners now supply experimental subjects whose histories, weights and environments can all be forked. [Dougherty’s reply](https://diyhpl.us/~bryan/irc/extropians/sl4.org/archive/0803/18116.html) · [Corbin on Shakespeare](https://diyhpl.us/~bryan/irc/extropians/sl4.org/archive/0803/18085.html)

Send copies of one game-playing learner into incompatible histories. One learns a craft, another develops a social obligation, and both witness events under the same names. Search for merger operators over memories **and** policies. The evaluator asks which branch saw each event, arranges a novel task requiring both skills, and probes for autobiographical sequences that occurred in neither world. Sweep the divergence and state budgets until every candidate merger loses something. An actual frontier would tell a research collective which expeditions it can reunite and which discoveries require permanent plurality.

<a id="find-91"></a>

### 91. Buy an edge in an argument

“People could then specialize in improving the estimates of particular links in the network.” Robin Hanson, 21 January 2000, replying to Sasha Chislenko’s proposal for derivatives on the knowledge underlying a forecast. A trader might be right about how snow affects a pass while knowing nothing about the destination of a convoy. Ordinary event settlement offers that trader little way to isolate what they know. The thread left the measurement of an individual link open. [Hanson’s reply](https://diyhpl.us/~bryan/irc/extropians/extracted-extropians-archive/archive/0001/51024.html) · [Chislenko’s proposal](https://diyhpl.us/~bryan/irc/extropians/extracted-extropians-archive/archive/0001/50951.html)

Build an economy in which forecasting agents can introduce variables, sell conditional predictions, and split or replace an existing causal edge. Use the function-market code and an RTS that supports randomized interventions and replay. Withhold interventions until settlement. Compare out-of-sample interventional log scores against a flat outcome market on the same information budget, and insert redundant nodes to test whether a trader can collect twice for one observation. The market would produce a disputable working model of the world, with a price on finding *where* its reasoning goes wrong.

<a id="find-92"></a>

### 92. Organisms that lease one another’s organs

“So the entities may use the same "body parts" on a cooperative or time-sharing basis.” Sasha Chislenko, 21 November 1997. He imagined a personality as a changing set of contractual relationships among perceivers, planners and actors, any one of which could serve several personalities. Mitchell Porter pointed out that one organ can supply energy to another. That costs a shared body something a software component diagram leaves out. Their discussion lacked an experimental medium in which a shared organ had a body, a location and a measurable opportunity cost. [Chislenko’s letter](https://diyhpl.us/~bryan/irc/extropians/extracted-extropians-archive/archive/9711/17505.html) · [Porter’s reply](https://diyhpl.us/~bryan/irc/extropians/extracted-extropians-archive/archive/9711/17582.html)

In a continuous-field game, allow an eye, battery, motor controller or navigator to contract with several independently surviving coalitions. Give signals finite speed, bodies inertia and the organ one actual service budget. Evolve the contracts alongside the morphology. In a transplant experiment, sever one charter while retaining the organ, replace it while retaining every charter, and cut its energy link while preserving its data. Replay measures which coalition retains locomotion, recognition or reproduction. Comparative physiology would gain a pair of specimens that can survive each other’s death despite having shared the same physical organ.

<a id="find-93"></a>

### 93. The planetary computer whose radiator is an orbit

“An alternate design: Build the system as a rapidly rotating disk, with a moderately high operating temperature.” Billy Brown, 8 February 2000. Jeff Davis had proposed cooling a Jupiter brain with particles that pass through it and radiate around the rest of their orbit. The replies corrected a transit time tenfold, distinguished escaping the planet from escaping its star, and discovered that collecting heat during the brief passage could dominate the design. Their competing architectures never acquired a common coupled model in the thread. [Brown’s alternative](https://diyhpl.us/~bryan/irc/extropians/extracted-extropians-archive/archive/0002/52289.html) · [Davis’s proposal](https://diyhpl.us/~bryan/irc/extropians/extracted-extropians-archive/archive/0002/52113.html)

Build a computer architect’s simulator in which a program placement, an orbit family and an infrared light curve are three outputs of the same artifact. Couple a timed obend workload to transient heat exchange, radiative transfer and orbit dispersion on the GPU. Debit correction energy and discarded coolant, enforce finite material service temperatures, and make candidate throughput survive an independent mass-and-energy balance across many revolutions. Compare the ring, rotating disk and stationary radiators at the same mass. Even a design that loses the throughput contest predicts an infrared spectrum and variability for a specified computation. Those predictions give a technosignature search something to look for.

<a id="find-94"></a>

### 94. A conservatory for listeners with different bodies

“But I just lost interest in those very simple equations a long time ago.” Ben Goertzel, 3 May 2005, reporting his friend and composer Jeff Pressing’s answer to a charge that his intricate music lacked emotional punch. In a discussion sparked by Damien Broderick’s *Godplayers*, participants considered why a structured work might matter deeply to its creator while leaving a listener with different perceptual habits unmoved. They could argue from books and compositions. They had no way to change the audience’s sensorium while holding the work fixed. [Goertzel’s letter](https://diyhpl.us/~bryan/irc/extropians/sl4.org/archive/0505/11229.html) · [Broderick’s reply](https://diyhpl.us/~bryan/irc/extropians/sl4.org/archive/0505/11250.html)

Build a conservatory where composers grow up inside radically different simulated bodies. A fly-like listener can perceive patterns of optic flow and vibration. Another can perceive only its own joint forces. Give them scarce performance time, a choice of whom to revisit, and apprenticeship across generations. Test whether a phrase survives a change of instrument or body by predicting voluntary return, continuation and imitation on withheld compositions. Shuffle the phrase while preserving spectrum and energy as a control. Preference here has an observable price in foregone alternatives. The prize is a playable repertoire for which performance practice and translation across sensory worlds can be discovered, taught and contested.

<a id="find-95"></a>

### 95. Which civilizations fit through a wormhole network?

“So the longest network path increases exponentially, and we have an exponential \*slowdown\* of entities distributed across the network.” Mitchell Porter, 24 January 1997. His hypothetical baby universes could each retain connections to their parents. An exponentially growing population and bounded local connectivity prompted the quoted conclusion. A complete binary tree already refutes this inference under unit link delay, since its diameter after *g* generations is *2g*. Porter explicitly identified the missing physics of persistent traversable connections. [Porter’s derivation](https://diyhpl.us/~bryan/irc/extropians/extracted-extropians-archive/archive/9701/6316.html)

Build a taxonomy of cosmologies by the collective computations their inhabitants can finish. Parameterize link latency, bandwidth, spawning delay, throat lifetime and local clock rates. Run elections, distributed observations and dependent research programs with obend nodes and fn’s delay-tolerant log. For each, demand a matching communication lower bound or a constructive schedule and compare the result with adversarial simulated traces. One bit can cross a tree in linear generation time while gathering all observational records through a fixed-capacity cut can take exponentially longer. In one such universe every inhabited region could learn of a particular event while its growing population permanently outruns a central census. The claims would be conditional on the chosen geometry.

<a id="section-13"></a>

## Cryptographic institutions

<a id="find-96"></a>

### 96. A publisher whose price changes sign

“One shouldn't determine beforehand who pays who, even if the rates themselves are floating.” Sampo Syreeni, 2001-11-20, *Pay to play in information markets*, Cypherpunks, `cypherpunks::Pine.SOL.4.30.0111200131530.18406-100000@kruuna.Helsinki.FI`. [Syreeni’s message](https://lists.cpunks.org/archives/list/cypherpunks-legacy@lists.cpunks.org/message/Z7EM57SMLCBBCDC7W7YYSD3OITSCOL3I/)

The first poster breaks a journal into author, publisher and reader. An author sometimes buys attention. A reader sometimes buys the same author's next result. Mojo Nation's arrangement fixed the directions in which money changed hands, and a human editor still judged which exceptions to subsidize. Syreeni's reply suggests letting the price cross zero. Take it literally. Build an experimental research journal where authors can pay for an independent attempt to refute their result, readers can buy resolution of an open question, and a refuter can sell the same decisive experiment to both.

Today a function market can settle machine-refutable claims, and `fn` can preserve which promises existed before anyone saw an answer. Run entire journal economies against sealed banks of discoveries and plausible falsehoods, charging for actual experiments and reads. Score new correct results per unit of attention against fixed-direction markets, include profitable loops where an author reads their own work, and test who still finances replication when results are negative. This would make the economics of disagreement experimentally accessible.

<a id="find-97"></a>

### 97. A will addressed to an event nobody has observed yet

“You encrypt your assets or your will in a custom event-based key, and archive it with your executor.” Michael Shields, 1995-11-07. [Timed-release crypto and information economics](https://mailing-list-archive.cryptoanarchy.wiki/archive/1995/11/bb5e0dfbabd2acb97938658ecab402f1960d8d2d2ce6c41d18d1d3d9b12f1917)

Tim May and Shields argue about which piece of a message should travel into the future. The striking detail is the cost to *judge* an event. A date, a disputed succession and a failure to hear from someone require different evidence. A signature alone cannot keep an executor in existence for two centuries. Give an archive a runnable estate whose heirs, trustees, evidence standards and cryptographic suites all change during its life.

Use `fn` to carry conflicting attestations through long partitions, threshold custody to transfer authority, and Lean to give every clause an explicit release condition. A simulation can replay centuries of succession, lost institutions and contested deaths, demand a valid chain for every opening, and check eventual recovery under named quorum and delivery assumptions. In worlds where the evidence never decides the matter, the estate should stay suspended. This opens a path to endowments that can leave telescope data and computing rights to institutions their founders could never have named.

<a id="find-98"></a>

### 98. A library that cannot learn its reader’s hypothesis

“That was the original problem KeyKOS nee Gnosis was designed to solve.” Bill Frantz, 1996-09-25, responding to Lucky Green and a circulated colloquium abstract by Benny Chor. [Private Information Retrieval](https://mailing-list-archive.cryptoanarchy.wiki/archive/1996/09/652663dc62830d9e1039fe8626e771bd5046067bd0fa31ba5e23d4b7ef42b0d4)

Chor described privately retrieving one item from replicas under a noncollusion assumption. Frantz heard a problem in confinement. The crossing matters when an inquiry has a history. A fossil identification changes the next map a researcher opens, the length of the run, even whether they request a new dataset. A protocol for one index leaves the whole investigation to be designed.

Build an exploratory notebook whose compiler turns branches, reads and joins into confined operations, padded access plans and replicated private queries with a declared leakage budget. Ember's capability work supplies the execution boundary, while GPU batch algebra makes it possible to measure a full session. On small models enumerate pairs of hypotheses with the same allowed leakage and compare each operator's observable transcript distribution exactly. Run the same programs in the clear to check answer fidelity. A successful system would let a library certify a reproducible inquiry while the investigator still owns the question.

<a id="find-99"></a>

### 99. A deck of cards that compiles into a private protocol

“One might even build a programming language out of such building blocks (probably for scripting).” An Ottawa list member, 1996-05-30, replying to Simon Spero. [Crypto-protocols for trading card games](https://mailing-list-archive.cryptoanarchy.wiki/archive/1996/05/cc2e8b41e8c1c72e08de5c2446754a6a7ed42dcb9f62c27b0239c058fb787c7e)

Spero asked how to play a collectible card game within 100 ms of computation per move. The reply reversed the question. A familiar physical action could be a primitive of a privacy language. Draw from a concealed deck, swap under a cover, open a hand to one player, cancel a round. Other participants offered working pieces and identified where their constructions needed a trusted umpire or exposed an entire deck at game's end.

Make a game designer's table at which ordinary people can *invent* sealed auctions, hidden-role games or private allocation procedures by inventing card rules. Interpret each ruleset as instructions for humans with paper cards, as an executable digital protocol, and as a finite epistemic model of who can distinguish which worlds. Linear types can express resources such as “the same unseen hand.” Model-check the exact distributions each player observes on small decks, require equality across physical and digital interpretations, mark the first observable divergence, and measure actual per-move cost. This could turn tabletop game invention into a method for discovering privacy protocols people can inspect with their hands.

<a id="find-100"></a>

### 100. Public randomness for observers who disagree about the present

“If these can be authenticated and matched, this kind of thing can be useful in a lot of protocols.” John Kelsey, 1995-11-04. [Video as a source of public randomness](https://mailing-list-archive.cryptoanarchy.wiki/archive/1995/11/1079387e26a35deda509353d03f8c680a263a2766885bebbec889c2ae34a0b7e)

Tim May had meant the private snow on a television tuned to dead air. Kelsey meant bits independent viewers could agree on after the broadcast. A shared video stream supplied retrospective agreement, but its operator might have known its contents early. Take this disagreement to a distributed observatory. Earth, Mars and a spacecraft must allocate scarce collective observing time. Their deadlines define different past light cones.

Build a scheduler and theorem library that take observer worldlines, signed commitments, uncertain clocks and candidate public emissions. Return sampling windows accompanied by a spacetime proof of which parties could have influenced which choices, and by a separate, explicit physical assumption about entropy. GPU simulations can search constellations and clock-drift intervals. A rational light-cone checker rejects a schedule if even one admissible timing permits a disallowed signal. Replay actual observations to test independent agreement and catalogue cases where missing detection makes a draw unusable. This gives distant instruments a common lottery without requiring a common present.

<a id="find-101"></a>

### 101. A chronology pieced together from the world's background noise

“I think you underestimate the difficulty of \*removing\* hum from a recording.” Taral, 2012-12-14, replying to Michael Heyman in *London Hum Used to Timestamp Recordings*. [Randombit mailing-list message](https://marc.info/?l=cryptography-randombit&m=135550804325644&w=2). Scry item `gmane.comp.security.cryptography.randombit::CAGZkp18L9mjwBHGjZSGjjbxDyqqVuNEa5NwurqSTBjyqq=r4VQ@mail.gmail.com`.

The discussion began with an electrical-grid frequency reference already in use in London. Heyman objected that public measurements could be copied. Taral asked what happens to the hum already in a recording. The new object is a historical chronology assembled from incidental agreements among recordings that predate an available reference. A concert tape helps place a local broadcast, which helps locate a film clip containing the same broadcast. Two internally consistent chronologies may both survive.

Use GPU spectral estimates to propose coincidences, then solve for recorder speed, drift, missing intervals and competing event alignments on the whole graph. Keep every candidate chronology inside a specified likelihood or uncertainty bound. An independent checker replays the constraints. Withhold entire stations and their dates until scoring, count false confident dates, and require an unanchored connected component to retain its freedom to translate in time. This could reconstruct shared history from otherwise undatable recordings while making the limits of any authenticity claim visible. [OpenENF implementation and reference-data effort](https://github.com/openENF/openenf)

<a id="find-102"></a>

### 102. Bourbaki with a balance sheet

“There is no apparent need for people to pool reputation capital in an endeavor, and have it be protected by the use of anonymity.” Hal Finney, 1995-11-21. [Anonymity and Intellectual Capital](https://mailing-list-archive.cryptoanarchy.wiki/archive/1995/11/5d2676561e336c2296d9aa66193179d7ff8a3b51e5d07d214156b53a6b29eacf)

David Post had proposed an analogy between pooling capital in a corporation and pooling intellectual standing. Finney observed that an anonymous commentator usually worked alone. He could imagine distinguished writers making pronouncements together, yet doubted the resulting institution would produce more. Collaborative pseudonyms already supply historical examples. What they lack is an inspectable boundary around exactly which obligations bind the whole collective.

Build a scientific collective that borrows computing time against a record of answered challenges. Its charter lets qualified subgroups publish, a different quorum retract, and a changing membership inherit an old group's replication debt. A public verifier checks authorization and the fate of every registered prediction while withholding the individual responsible for each paper. Run this alongside individually signed and disposable-pseudonym groups in a sealed research tournament. Measure accepted novel results, unresolved obligations after members leave and the ability of published metadata to identify contributors above the declared anonymity baseline. This would put Finney's productivity objection to an experiment and give long-lived collaborations a way to own their errors.

<a id="ten-bets"></a>

## The ten I would most want to see attempted

1. **[An animal that invents a sense](#find-55)**. A creature that can build an ear has changed which facts its world contains for it. Unplug the structure it invented and the distinction should disappear. I want that experiment in physical material.

2. **[The factory that becomes its own product](#find-40)**. Every new branch of the factory creates an obligation about what can still pass through it. A cathedral whose completed vault is also the remains of its supply chain would make a building and a proof of how to build it the same artifact.

3. **[Go and live in a phase space](#find-31)**. I want a mathematician to come back from a visit to a differential equation with a periodic orbit someone else can verify. It gives inventing a sense, designing a game and discovering a theorem one shared object.

4. **[The first-contact message that has to teach you what memory is](#find-33)**. The latch fooled people who had already decoded the gates. A species that can teach another how to operate a previously unseen instrument over a pulse channel would give us a sharper result about language than a million fluent conversations.

5. **[Specialize an interpreter by letting its pieces collide](#find-52)**. Make a crowd of colliding pieces specialize the program that interprets their universe. You can then put a price, in collisions and occupied space, on turning an interpreter into a compiler.

6. **[A fishnet for Klein’s quartic](#find-15)**. Someone had already made the model when the smooth mathematics got in the way. Predicting which defects a real weave develops would let the cloth answer the geometer back.

7. **[OGAS with ministries that can say no](#find-7)**. Give the ministries a real ability to conceal a shortage, reject a plan or leave the network. I want to know what arrangements make accurate economic knowledge privately worth producing, especially in the season when candor is most costly.

8. **[A programming language in which a pun can be correct twice](#find-85)**. A translation can preserve what a line says and destroy what a player can do by hearing it another way. An executable poem gives that loss a witness. It would be a game worth composing even before anyone studies it.

9. **[Borrow a telescope from the seventeenth century](#find-35)**. The photons from a lost event are still arriving along other paths. Naming a patch of sky in advance where two histories of a dead star give different spectra is an extraordinary way for software to earn time on a telescope.

10. **[An experiment on Engelbart's third activity](#find-80)**. Let laboratories inherit one another’s ways of changing their minds. The result I want to see is a method that survives the departure of every inventor and lets a new group learn faster in a field the founders never saw. That would change how to spend the next swarm.

<a id="more-trails"></a>

## Threads and corners for the next hunter

- **What a reflective tower has to remember.** A macro expander, type checker and runtime can each be extensible while their combination has no well-defined notion of a module being ready. Follow the questions about Blond’s two-way access between levels to the first example where changing a higher level invalidates a guarantee already used below. The live LtU server was unreliable during this crawl. [2018 lifecycle discussion](http://lambda-the-ultimate.org/node/5536) · [Whether an interpreter has to climb the tower](http://lambda-the-ultimate.org/node/5455)

- **Where VPRI put the complexity it removed.** The STEPS report’s Nile visualizer opens the texture stage. The surviving rasterizer turns Bézier curves into coverage spans. Trace one output pixel back through the DSL, its visualizer and the machine beneath them. On LtU, Watson Ladd spotted how the tiny processor’s missing addressing operation pushes magic constants into registers. [Team report, p. 13](https://tinlizzie.org/VPRIPapers/tr2012001_steps.pdf#page=13) · [Gezira’s rasterizer source](https://github.com/damelang/gezira/blob/9f3e6846f4a1732c344a3b99e5d670deac618b17/nl/rasterize.nl) · [Ladd’s 2009 reply, Scry archives the thread](http://lambda-the-ultimate.org/node/3232#comment-47640)

- **The Fifth Generation demonstration floor.** Read the demonstration records for Dulcinea, Laputa, RODIN, Quixote and PIMOS alongside the debate over PARLOG’s debugger. Look for a case in which knowing which conclusion is false still leaves a programmer unable to tell which scheduling decision mattered. [FGCS ’92 exhibits](https://www.uedalab.jp/AITEC_ICOT_ARCHIVES/ICOT/Museum/FGCS92Demo/E/fgcs92demoC.html) · [Matthew Huntbach’s 1992 reply](https://groups.google.com/g/comp.lang.prolog/c/-agQG6z8pU0/m/6tOlSvVOKH8J)

- **Kolmogorov and Uspenskii on selection rules.** Which selection procedures is a gambler allowed to apply before a sequence stops counting as random? Ilya Shmulevich points to the Russian school’s account. Follow the definitions separately into effective martingales and individual sequences. Nearby, Moore’s discussion of transfinite computation leads to Spector’s “aleph-zero mind.” [Randomness thread, 1996](https://groups.google.com/g/sci.math.research/c/703gVmj2mdo/m/jUk3AQ4gw-kJ) · [Transfinite computing, 1995](https://groups.google.com/g/sci.math.research/c/9F5DSCp3THY/m/I19Cz7Vp2mkJ)

- **Refal, Bernstein and the price of changing coordinates.** The Refal-5 release leads to a running term-rewriting tradition, with Turchin’s supercompilation work behind it. The Bernstein discussion concerns bodies learning several moving frames of reference. One crossing to investigate is whether a residual controller specialized to a body can explain how that body recalibrates as it grows. [1989 Refal-5 announcement](https://groups.google.com/g/comp.lang.scheme/c/bVhTuVzI9Ac/m/cNz2SlZ8QpYJ) · [1996 Bernstein discussion](https://groups.google.com/g/sci.psychology.journals.psycoloquy/c/CdvTYwvx9qQ/m/CNuqcOQfbwIJ)

- **The Russian inverse-problems bookshelf.** Neumaier asks about nonlinear ill-posed problems. A respondent points to Turchin, Kozlov and Malkevich on statistical inverse problems. Follow the original Russian and the translation side by side. Extract one example where changing the prior changes which structure an instrument seems to see. [sci.nonlinear, 1995](https://groups.google.com/g/sci.nonlinear/c/K2mCkSIWYvE/m/t5XspZzrqpUJ)

- **Egan, Hillman and moving a cut through a crystal.** A quasicrystal can be obtained by projecting selected higher-dimensional lattice points. In a reply to Egan, Hillman opens up the space of choices for the cutting plane. Follow what changes in the frequency of patches and the diffraction pattern, and which plane changes an inhabitant could detect. [sci.physics.research, May 2000](https://groups.google.com/g/sci.physics.research/c/smFqySUXfWY/m/CS3zIvhCA-YJ)

- **Can a molecular computer afford asynchronous time?.** The molCAM argument asks which local transition tables still work when the physical cells advance on different clocks. Follow its claims into independently scheduled finite automata, then read the earlier argument about what a compendium of hypothetical mechanisms should even count as a design. [molCAM, Scry `sci.nanotech::4pd94q$iam@foglet.rutgers.edu`](https://archive.org/download/usenet-sci/sci.nanotech.mbox.zip#14623) · [1989 compendium, Scry `sci.nanotech::Aug.23.23.07.11.1989.26279@athos.rutgers.edu`](https://archive.org/download/usenet-sci/sci.nanotech.mbox.zip#19859)

- **A door is a device for joining senses.** Peter Weyhrauch asks what an inhabitant hanging from a coat hook on an open door can see or hear through a letter slot. Doors, radios and telescopes all join otherwise separate places in particular sensory channels. Follow the Oz physical-world model to the first case that forces these joins to compose. [Weyhrauch, November 1992](https://groups.google.com/g/rec.arts.int-fiction/c/q-vSJg2dEHs/m/1VJuU7wfORAJ)

- **A seminar on tape, with its disagreements still audible.** The 1982 Georgetown recordings of Pask and colleagues preserve questions and objections a retrospective lecture can smooth away. Listen for teach-back trials in which the interlocutor successfully changed the experimenter’s understanding. The recording collection contains the split tape sides. [Georgetown audio at the Internet Archive](https://archive.org/details/pask-georgetown-1982)

- **The computer game that ordinary television could watch.** Art+Com’s 1994 PING announcement proposed putting contributions on a map and having an autonomous eye transmit the result on Deutsche Welle. Locate broadcast footage and camera-control code. Those would establish what a television viewer could actually cause to happen on screen. [Antya Umstaetter’s call for participation](https://groups.google.com/g/comp.infosystems.announce/c/EVjOIZpB1kw/m/29bvOVY3D0QJ)

- **What time feels like to a Brownian computer.** Hal Finney asks what a computation that thermally backtracks looks like from inside. Put its logical state, thermodynamic trajectory and external observer on separate clocks. Then follow the SL4 copy-count debate to the case of two causally disconnected implementations with identical histories. [Finney, May 2001](https://diyhpl.us/~bryan/irc/extropians/extracted-extropians-archive/archive/0105/82969.html) · [SL4 objection, March 2008](https://diyhpl.us/~bryan/irc/extropians/sl4.org/archive/0803/17811.html)

- **A public archive older than its readers.** Adam Back compared three eternity-service designs by separating the delay before you can publish from the delay before you can retrieve. Rich Graves asked what children should inherit when they cannot remember passwords. Read them together for a system in which durable public memory and a person’s right to grow up come apart. [Back’s trade-off table](https://lists.cpunks.org/archives/list/cypherpunks-legacy@lists.cpunks.org/message/IEWTUZDFO2J6OVA5A4EW2PXCFG5WEZDX/) · [Graves, November 1995](https://mailing-list-archive.cryptoanarchy.wiki/archive/1995/11/aea9ab65727e6d34ab14faa76c00191492e679296f28d7108e20831b8a78b627)

- **A ladder produced by changing one birth state.** Maydwell’s LadderLife makes diagonal builders appear after a small rule change. Gordon-Smith’s SimSoup reports effects of reaction-network density on sustained activity and oscillation. Look for the smallest edit whose consequences survive changes to both the scheduler and the observer’s definition of a persistent structure. [LadderLife, 2003](https://groups.google.com/g/comp.theory.cell-automata/c/Wy2gJZtX-f8/m/TZFWXLOfKIMJ) · [SimSoup, 2006](https://groups.google.com/g/comp.ai.alife/c/poTadnU_zcw/m/Bjvp6hlC4cQJ)

- **A read-only endpoint in a two-way hypertext.** A PCTE developer asks how to maintain bidirectional integrity when one endpoint is read-only. Follow that one counterexample through the PCTE object-management system and Hyper-G. In the Engelbart forum, follow a parallel difficulty in preserving a challenge whose entire surface text is the word “really?” [alt.hypertext, 1993, Scry `alt.hypertext::756477540snz@tommy.demon.co.uk`](https://archive.org/download/usenet-alt/alt.hypertext.mbox.zip#11516) · [Compendium and IBIS exchange](https://dougengelbart.org/colloquium/forum/ba-unrev-talk/0204/msg00019.html)
