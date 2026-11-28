# Expansive crawl — Grok, Hacker News and the Twitter archive

Hunter: Grok. Ground: `hackernews.items` (2006–present, no date cutoff) and the Twitter archive for the same people and ideas. Written incrementally so a timeout cannot erase the catalogue.

The floor that was already rejected (do not treat these as finds): law-to-silicon certified computation; proofs of simulation with STARKs; theory induction from black-box traces; capabilities over stochastic physics; certifiable SLAM; an elaborator that refuses duplicate definitions; a self-upgrading verified machine; an inhabited deterministic world; bit-reproducible molecular dynamics; a certified geospatial kernel; proved building control; guaranteed orbit propagation. Anything below is a thing someone on a forum said would change the shape of the work, and that labour, not a theorem, stopped.

Meter note: Scry queries start at LIMIT 20. Quotes are verbatim from the row that was fetched. Item ids are HN ids unless marked as tweets.

---

## Catalogue

### 1. Gevulot, privacy as the physics of a city

In Hannu Rajaniemi's *The Quantum Thief* the Oubliette on Mars does not have a privacy policy. It has gevulot: every fact is a keychain, a person decides what may be seen, by whom, and for how long, and a machine that will not enforce that is contraband inside the city. The author was still waiting, in public, years after the book.

**Source:** Hannu Rajaniemi (@hannu), 2018-08-06, tweet [1026535893207638019](https://x.com/hannu/status/1026535893207638019). A 2017 HN comment spells the mechanism: [15729100](https://news.ycombinator.com/item?id=15729100), on [15727948](https://news.ycombinator.com/item?id=15727948).

> Still waiting for someone to implement gevulot!

> I like the solution by Hannu Rajaniemi in his masterpiece Quantum Thief: every citizen in City of Mars had a complex "gevulot" (a complex set of a keychains, like in PKI), where he can decides what to share, with whom and for what time.

**Why it did not happen then.** A novel is not a threat model, and the working privacy tools of the 2010s were ACLs on servers the city did not own. One author saying "still waiting" is not a lab.

**What changed.** Capability attenuation, expiry, succinct proofs, and a delay-tolerant log that already exists in this workshop. The missing piece was never a new hardness assumption. It was a world whose only read path is a grant.

**A real crack.** A city of a few hundred objects and a dozen agents. The only way to read is a grant naming subject, object, purpose, and expiry. A checker rejects a read with no grant, a grant past expiry, and a delegation that widens purpose. Two runs with the same grants produce the same disclosure log. A swarm plays the thief. The log is the score: what they could not see.

**What it opens.** True Names as terrain, a Solid-shaped store that is capabilities rather than URLs, and every later "the map is a protocol" game. The disclosure log is a replay.

### 2. Coyotos, the OS people still yearned for after seL4

Coyotos was Jonathan Shapiro's capability operating system, with BitC as the language that was supposed to carry the proofs so the kernel and the argument were one artifact. seL4 later showed that a microkernel can be proved. The people who had been watching still wanted the other shape.

**Source:** @ciphergoth, 2014-06-14, tweet [477703200972496896](https://x.com/ciphergoth/status/477703200972496896). The stall is visible two years earlier: [3726846](https://news.ycombinator.com/item?id=3726846), on [3721142](https://news.ycombinator.com/item?id=3721142).

> seL4 microkernel and proof of security properties to be open source! http://t.co/U7IBgxp0xA I still yearn for Coyotos http://t.co/sBG8d4Z6zd

> I've been looking through EROS, CapROS, Coyotes, etc. for a bit - thanks for all the references. Is there still any forward motion here? It seems like a lot of the sites haven't been updated for a good number of years. A notable exception was BitC, which was news from 2010 - still not that recent.

**Why it did not happen then.** One person was the language, the compiler, and the kernel, and in March 2012 he performed a public autopsy of BitC (HN [3749860](https://news.ycombinator.com/item?id=3749860)). The sites went quiet because the labour had a single point of failure, not because confinement had been shown impossible.

**What changed.** The architecture notes are still public. Lean can hold the invariants Shapiro was trying to fit inside a compiler. A swarm is the second team the project never had. seL4 showed the specification style and stopped where the proof lives in a separate logic from the C.

**A real crack.** The Coyotos invariants (confinement, the factory, the checkpoint) as Lean statements, and a kernel small enough that its system calls are those statements' realizers. The machine check is Shapiro's own scenario: an object that was not given a capability does not possess it after a checkpoint and a restore. If the capability appears, the test is red.

**What it opens.** The single-level store and the fine-grained object-capability language as one machine, which is finds 3 and 4, on a kernel whose proof is the program.

### 3. BitC's autopsy, taken as a spec

BitC was the systems language for Coyotos. Shapiro concluded it would not work in the form he had, and said so in public. Rust's authors recognized their own scars in his. The autopsy is a map of which proofs a systems type system could not carry in 2012: state, aliasing, and the OS invariants in one language.

**Source:** HN [3749860](https://news.ycombinator.com/item?id=3749860), 2012-03-24, "BitC isn't going to work in its current form." Patrick Walton, [3750882](https://news.ycombinator.com/item?id=3750882). Eli Gottlieb, [3751069](https://news.ycombinator.com/item?id=3751069).

> It's interesting to compare the issues that Shapiro found with the issues that we found during the development of Rust. It turns out that we ran into many of the same issues.

> I can't say how much I and my work owe to you and BitC. Seriously, thank you for all your effort and for having the courage to do a public autopsy of your own language.

**Why it did not happen then.** The type system and the kernel and the compiler were one person's years. When the proofs would not fit, there was no second implementation.

**What changed.** Rust shipped the memory-safety half and deliberately stopped short of "the kernel is the proof." Dependent types are ordinary now. An autopsy is the rare document that says where the break was, in the author's words, on a mailing list the HN thread points at.

**A real crack.** Shapiro's examples, the ones he said BitC should accept and the ones he said were the blockers, as a frozen suite. A new language fragment in a proof assistant is green exactly when his accepts are accepted and his blockers are either proved or rejected with the reason he gave. The object is that suite, machine-checked. A product language is a later accident.

**What it opens.** Midori's M# is the same bet with an industrial postmortem (find 28). One autopsy informs the other. The three safeties Animats has been naming for decades (memory, type, concurrency) become tests instead of a slogan.

### 4. EROS confinement, which stopped because the machines we have were "good enough"

EROS, the Extremely Reliable Operating System, had a confinement result: an application that has not been given a permission cannot come to leak one. CapROS is the descendant that still has a website and not a civilization. The HN postmortem in 2012 is unusually clear that the blocker was funding and attention, after the result existed.

**Source:** lusr, 2012-03-19 and 2012-03-20, [3722859](https://news.ycombinator.com/item?id=3722859) and [3728141](https://news.ycombinator.com/item?id=3728141), on [3721142](https://news.ycombinator.com/item?id=3721142).

> The confinement mechanism in EROS was provably secure (i.e. provably impossible for applications to leak permissions) by Shapiro, and AFAIK is still the only meaningful and practical security mechanism demonstrated to do so

> While personally I believe the result will be an amazingly reliable, high performance, secure system, the fact is the operating systems we have today are apparently "good enough" that nobody is interested in funding further work in this area

**Why it did not happen then.** "Good enough" ate the budget. A pure capability OS has no adoption story against Linux, so the next decade of work never got staffed. The result sat in papers.

**What changed.** A swarm does not need a vendor to adopt the OS before the confinement scenario can be re-run. The EROS and CapROS documents are public. The test is a scenario, not a market.

**A real crack.** A machine, even a simulated one, on which the confinement game is executable: a battery of programs that try to smuggle a permission out of a confined subsystem, including across the persistence Shapiro treated as part of the model. Green means every smuggle fails and a deliberately leaked capability is observed by the checker. The checker is the test, not a prose argument.

**What it opens.** Sandboxes that nest, which Kragen was already demanding in 2008 (find 5). A GUI and a network stack inside the same regime, which is what nickpsecurity said EROS had and what nobody kept running.

### 5. Nested capabilities, the scheme Kragen said was the whole point

In December 2008 Kragen Sitaker was on HN explaining KeyKOS to people who thought its security was "somewhat weak," and drawing the line he still draws: if your files belong to your applications, or your sandboxes do not nest, the scheme is lame. The powerbox idea (the user holds the keys; the utility runs with what it is handed) was already working at Tymshare in the 1980s and never became the programming model of a machine anyone here boots.

**Source:** Kragen Sitaker, 2008-12-18, [402588](https://news.ycombinator.com/item?id=402588), on [402117](https://news.ycombinator.com/item?id=402117). The later lament, 2015, is ansible on the KeyKOS architecture thread: [10527958](https://news.ycombinator.com/item?id=10527958).

> If your files belong to your applications instead of to you, or if your sandboxes don't nest, then your sandboxing scheme is pretty lame.

> I don't know if we'll ever get back to the original vision of very fine-grained apps, with object-cap security baked into the language itself. It would be nice... that would provide another level of security beyond what any OS can provide.

**Why it did not happen then.** The PC era buried it. Mike Warot, 2026, looking back at the same designs: "Ironically this was sorted out in the 1970s and 80s, with Gnosis, and KeyKOS, but the PC revolution swamped it away in the noise as Windows and Linux took off" ([47760252](https://news.ycombinator.com/item?id=47760252)). asciilifeform said the same in 2009 and named the reading list: "Genera, CoyotOS, ErOS, Smalltalk" ([644902](https://news.ycombinator.com/item?id=644902)).

**What changed.** The reading list is short and public. A language with object capabilities (Monte, Goblins, a Lean-realized fragment) can express the nesting without a new chip. The test Kragen stated is behavioral.

**A real crack.** A powerbox: the user holds directory keys; a utility (the tmp-remover in his example) receives only the keys it is handed; a nested sandbox cannot mint a key its parent does not hold. The checker runs a suite of utilities, confirms each can do its job, and confirms none of them can name a file they were not given, including after the utility's author pushes an update the user did not approve. That last clause is his, in the same thread.

**What it opens.** The fine-grained app he and ansible both describe, and a desktop where "install" is "hand over a key" rather than "run this program as me."

### 6. KeyKOS checkpointing, set beside Dynamicland

Norm Hardy's KeyKOS kept the kernel stateless and the world in a checkpoint. When Hardy died in 2018, Gernot Heiser's note was that the systems community had undervalued the work. The same year someone put the checkpoint next to Bret Victor's Dynamicland, where physical objects are the persistent state. The two ideas are one idea said in two rooms: the world is the memory, and it survives the process.

**Source:** Gernot Heiser (@GernotHeiser), 2018-11-01, tweet [1058079573458350083](https://x.com/GernotHeiser/status/1058079573458350083). @rsnous, 2018-09-19, tweet [1042298298885758977](https://x.com/rsnous/status/1042298298885758977). nickpsecurity on the architecture, 2015: [10528686](https://news.ycombinator.com/item?id=10528686).

> Very sad to hear that Norm Hardy of KeyKOS fame has passed away. His contributions to and insights into capability systems was sadly undervalued by the Systems community.

> has anyone looked into KeyKOS? thinking about the comparison between KeyKOS's kernel statelessness+checkpointing and Dynamicland's use of (automatically-persistent!) physical objects

> Excellent system that exemplified effective use of the capability model. Anyone aiming to learn or develop secure OS's should read on this plus look up the successor for x86, EROS by Shapiro. EROS had a secure kernel, persistance, robust network stack, and more secure GUI. Worth building on.

**Why it did not happen then.** Undervalued, in Heiser's word, and then swamped, in Warot's. Persistence research became databases. The single-level store, where there is no separate act of saving, stayed a 1990s paper and a Russian research kernel (Phantom OS, HN [30807668](https://news.ycombinator.com/item?id=30807668), [19672610](https://news.ycombinator.com/item?id=19672610)).

**What changed.** Orthogonal persistence came back around as a 2024 HN thread ([39615228](https://news.ycombinator.com/item?id=39615228)), and a person who was at Object Design reminded the room what the actual proposal was: a new storage class, persistence orthogonal to type, `new` versus a persistent `new` (geophile, [39646938](https://news.ycombinator.com/item?id=39646938)). The idea has been re-explained every decade. It has not been the boot path of a machine a person lives in.

**A real crack.** A single-level store small enough to read. Crash it at a random instruction. Resume. The committed world hash matches. A confined object (find 5) is still confined after the resume. The checker is the crash campaign plus the capability suite, run unattended. Dynamicland's half of the tweet, the physical objects, is find 36. This half is the image that is the world.

**What it opens.** A Smalltalk-shaped machine whose image is a capability system, and a game world that is that image: save is not a menu, save is the physics of the machine.

### 7. The Xanadu window that opens inside the sentence

Ted Nelson's transclusion was not "a link in a new tab." It was a region of the document you are reading becoming a live view of the document you are quoting, with both contexts visible, and the quote still the original bytes. In January 2008 someone on HN described wanting exactly that in a browser, and remembered which system had been designed around it. The web won by being something else, which another commenter said out loud a year later.

**Source:** bayareaguy, 2008-01-19, [100997](https://news.ycombinator.com/item?id=100997). blasdel, 2009-01-11, [428773](https://news.ycombinator.com/item?id=428773). The 2019 architecture, still a data store in search of a protocol, is discussed by Kragen in 2022: [30915350](https://news.ycombinator.com/item?id=30915350), on [30905524](https://news.ycombinator.com/item?id=30905524).

> One of these days I hope to find a way to get a browser to follow a link by opening a smaller window/area directly in the text. That way I don't entirely lose the visual context on the screen. I've been told the original Xanadu system was designed that way.

> The web succeded only because it was nothing like Xanadu, and Ted still can't get over that.

> The primary concern of this architecture document from beginning to end is how to get adequate performance out of the computers of the day, given the features they considered to be fundamental.

**Why it did not happen then.** Kragen's reading of the 2019 Xanadu architecture note is that the design is dominated by the performance fears of the machines they were writing for, and that the protocol (Phoebe) "had not really been thought through yet." The 2014 "working deliverable" ([7849389](https://news.ycombinator.com/item?id=7849389)) was a demo. The docuverse, the tumblers, the two-ended link that cannot be spammed because it is an annotation stream on both documents, stayed a pattern language (Maggie Appleton, HN [37197686](https://news.ycombinator.com/item?id=37197686)).

**What changed.** Machines are not the constraint the architecture document was written against. Content-addressed storage is ordinary. A swarm can transclude a real corpus (public-domain books) instead of a demo page. kmeisthax in 2026, still unable to let go: "this project is an absolute miracle in terms of how much it can hold my interest for something that could not and never would work" and "Anyone who has ever reviewed a Git PR or negotiated a contract has already had to do what Xanadu was built to do" ([49560457](https://news.ycombinator.com/item?id=49560457)).

**A real crack.** A corpus. An address that names a span of someone else's document. A view that opens that span inside the quoting sentence, both contexts on screen, the bytes identical to the source (a hash). Edit the source; the quote moves or the view says the source moved. A second document links back, and the back-link is an annotation on the source, not a copy. The checker recomputes the hashes and refuses a quote whose bytes have drifted. Performance is a measured number against the 2019 document's own operations, on a corpus bigger than they sized for.

**What it opens.** The permascroll, which kmeisthax points out is a better model of video than of prose: a non-linear editor whose timeline is transclusions. And Engelbart's hyperdocument, find 8, which is the same structure with a different prophet.

### 8. Engelbart's hyperdocument, which one person kept starting

Doug Engelbart's NLS, the 1968 mother of all demos, treated text, drawings, and code as one structured hyperdocument. The Open Hyperdocument System he spent the rest of his life describing was the unfinished half: not the mouse, which shipped, but the shared structured literature. In 2014 and 2015 one HN commenter was quietly building a personal slice of it, because nothing he could download was the thing.

**Source:** smarks159, 2015-05-06, [9495949](https://news.ycombinator.com/item?id=9495949), and the note a month earlier that he had started building it because nothing on offer was the thing, [8807371](https://news.ycombinator.com/item?id=8807371) (2014-12-28).

> The most complete example of a structured editing system I know off is Doug Engelbart's NLS system from the mother of all demos (from 1968!). In the system text, drawings and code are all structured hyperdocument data. It is quite different from most software we use today.

**Why it did not happen then.** The demo shipped the mouse and the chorded keyboard into an industry that kept the pointing device and dropped the structure. Engelbart's own follow-through was a research program, not a bootstrapable system, and the one-person reimplementations (this commenter's included) stay notes.

**What changed.** The demo has been transcribed, indexed, and argued over for fifty years. A swarm can do the part one person was doing in a browser in 2015: a structure that holds text, a drawing, and a program as one document, editable as a tree, addressable for transclusion (find 7). The check is not "a notes app." It is whether a single document contains all three, and a second person can follow a link into the middle of a function and see the drawing it implements.

**A real crack.** Take one paper of Engelbart's OHS requirements (the list is public and finite) and make each requirement a test against a running document system. A requirement with no demonstration is red. The corpus can be his own papers, transcluded rather than copied, so the system is eating the spec it is measured by.

**What it opens.** The "knowledge workshop" as a place, which is also the STEPS document system (find 27) and the Primer's library (find 16). One structure, three prophets.

### 9. Claytronics, matter you program

Carnegie Mellon's claytronics program, and the telepresence they called Pario, was catoms: millimetre-scale modules that form an object by becoming it. In July 2009 the HN reaction was not "nice robot paper." It was the printing-press comparison. The modules never arrived in the counts the demos assumed.

**Source:** replicatorblog, 2009-07-26, [724985](https://news.ycombinator.com/item?id=724985), and sili, [725088](https://news.ycombinator.com/item?id=725088), on [724762](https://news.ycombinator.com/item?id=724762). The lecture notes are FEBlog, 2009-09-14, [821887](https://news.ycombinator.com/item?id=821887).

> This is a mindblowing concept, truly something that would change the world if it could be made cost effectively (and trained not to become a T1000).

> This would be a change in line with the printing press, industrial revolution, and the Internet; if not bigger. Question is how can those particles be made in such massive amounts and at low enough price.

**Why it did not happen then.** The particles. Sub-millimetre modules in the millions, at a price, with a power and a communication story, was a hardware programme measured in decades. The software question (what is the program, if the shape is the program?) never got a body to run on, so it stayed a lecture.

**What changed.** The hardware is still not on the desk. The software question can be asked in a simulator with a million modules on a GPU, which is the machine this workshop has. The 2009 thread already separates "surface finish of a car" from "a shape that is a program." The second one is buildable now.

**A real crack.** A catom simulator whose rule is the one in the CMU lectures (local communication, local motion, a target shape). A compiler from a small language of shapes onto a module program. The checker: a target shape (a hand, a chair, the letter A) is reached from a bag of modules, and a second run from the same seed matches. A module that is killed is routed around, and the shape still completes, or the checker says which shapes are fragile. Grey-goo replication is a separate switch, default off, and the checker refuses a program that copies itself unless that switch is on. The object is the compiler and the campaign, not a bag of beads.

**What it opens.** Utility fog, Gershenfeld's "almost anything," and a game whose pieces are the computer. The T1000 joke in the comment is the test plan: the shape must stop when told.

### 10. Merkle's nanofactory, the gantry that was never machined

Ralph Merkle's nanofactory is not a grey cloud. It is a gantry of gantries, each stage smaller by a constant factor, the way a Cartesian printer's head is a gantry, down to the scale where chemistry is a mechanical placement. Drexler's earlier rod-logic designs drew a specific chemical objection (parts cold-weld) and a specific thermodynamic one, and Merkle built families of mechanical logic to answer them on paper. The papers are the machine. The machine is not built, even as a rigid-body simulation a person can watch.

**Source:** chriswarbo, 2015-05-13, [9541625](https://news.ycombinator.com/item?id=9541625). The chemist objection, restated by Kragen in 2025 on the mechanical-logic thread: [43849682](https://news.ycombinator.com/item?id=43849682). The labour point, 2010, mnemonicsloth quoting the metamodern line that the first-generation tools are not "just around the corner, so the research isn't getting done," [1072651](https://news.ycombinator.com/item?id=1072651).

> Ralph Merkle (of public key cryptograpy fame) has done some recent theoretical work, eg. his on "nanofactory", which consists of exponentially-smaller gantry-like systems (a bit like the print head on a cartesian 3D printer).

> Chemists were concerned that rod logic knobs touching each other would form chemical bonds and remain stuck together, rather than disengaging for the next clock cycle. (Macroscopic metal parts usually don't work this way, though "cold welding" is a thing, especially in space.)

**Why it did not happen then.** The research "isn't getting done," in the 2010 comment's words, because a first factory is a long programme with no intermediate product. The designs live in papers and in animations. A rigid-body stage does not need a wet lab, and still nobody staffed the simulator to the point of a closed stage that builds the next stage.

**What changed.** A GPU and a swarm of patient modellers. The designs are public. The check is mechanical, against Merkle's own stated constraints (no unintended contact, a clock, a placement), not against a molecular-dynamics force field.

**A real crack.** One stage of the factory in a rigid-body engine: it takes feedstock, it places a part, it does not touch where the design says it must not touch, and the part it emits is the input the next stage expects. The checker is a trace: contact events are only the designed ones, the output geometry matches the spec to a tolerance he published, and a broken clock (a missed phase) fails the trace. Two stages, the larger building the smaller, is the stretch. Wet chemistry stays outside the object. The object is the kinematic machine the papers describe.

**What it opens.** A game of mechanosynthesis a person can lose, and a concrete cost model for the "personal nanofactory" Feynman is quoted as saying no law forbids, which mdisraeli paraphrased on HN in 2013 ([6304714](https://news.ycombinator.com/item?id=6304714)). The cost model will probably say the factory is absurd. That result is also a result, and it would be a computed one.

### 11. Jupiter brains, chewed over on the Extropians list and never sized

A matrioshka brain is a star wrapped in computing shells. A Jupiter brain is the smaller cousin: take a gas giant apart and compute with it. Charlie Stross, on the HN thread about Bradbury's matrioshka-brain paper, did not treat this as a mood. He treated it as a thermal and a lightspeed design, and he said the design arguments had already been had, at length, on the Extropians list in the early 1990s.

**Source:** cstross, 2010-01-23, [1072319](https://news.ycombinator.com/item?id=1072319), on [1071913](https://news.ycombinator.com/item?id=1071913).

> Yes, lightspeed is a bottleneck. A particular problem is that the computing elements are presumably vulnerable to radiation damage, thus placing a lower limit on the internal radius of the MB's innermost shell. If MBs are migratory, that's a good reason for expecting them to be associated with cooler, dimmer red dwarf stars -- or to be concentrated some way away from their stellar energy source, leaving a classical Dyson sphere in place to harvest energy and beam it to them via laser or maser. (This stuff got chewed over a lot on the extropians list in the early 90s, when the subject of "Jupiter Brains" -- what you get if you dismantle Jupiter and turn it into computing material -- was first raised. Googling on "neuron star" might provide some transitory amusement ...)

**Why it did not happen then.** It is a civilization-scale object, and the 1990s argument was among people with mailboxes. The paper and the list traffic sized the idea in prose. Nobody left a machine-readable model a later person could perturb (move the shell, change the star, watch the latency and the heat).

**What changed.** The list is archived. Stross's constraints are specific enough to be parameters: inner radius set by radiation, transport by laser, a preference for red dwarfs if the brain wants to move. A model that encodes those and nothing else is a weekend for a swarm and a century for a mailing list.

**A real crack.** A notebook, checked, that takes a star and a shell geometry and returns latency, waste heat, and the radiation-limited inner radius, and that reproduces the qualitative claims in this comment: lightspeed dominates, a hot star pushes the shell out, a red dwarf is the migratory case. A claim in the comment that the model cannot express is a bug in the model, reported, not papered over. The object is the model. It will not be built around a star. It will tell you, in numbers, what the 1990s argument was actually saying.

**What it opens.** Computronium as an engineering budget rather than an aesthetic (find 12). And a game of galactic archaeology: the silent stars derefr described, some of them wrapped.

### 12. Computronium, including the version that is just a capacitor

Computronium is matter arranged to compute. On HN in 2010 it was already the grey blanket a civilization pulls over itself. In 2018 John Carmack asked a much smaller version of the same question, from the physics of DRAM: a capacitor stores a bit, a big ultracapacitor stores a lot of charge, so what is the storage if that charge is addressable? The science-fiction word and the device physics are one ladder. Almost nobody builds rungs of it.

**Source:** derefr, 2010-07-27, [1550269](https://news.ycombinator.com/item?id=1550269). John Carmack (@ID_AA_Carmack), 2018-12-17, tweet [1074793420416270337](https://x.com/ID_AA_Carmack/status/1074793420416270337).

> even if we might be subjectively much happier, from the point of view of other alien species we'll basically have just smothered ourselves in a big blanket of grey goo (nee Computronium.)

> Given that DRAM is a bunch of tiny capacitors, it is interesting to consider what the storage capacity of a big ultracapacitor would be if the charge was individually addressable. Sort of computronium storage.

**Why it did not happen then.** The blanket is a metaphor. The capacitor remark is a Fermi question with no follow-up design. Between them is the actual programme: a materials-and-architecture stack whose figure of merit is bits times operations per gram per second, with the Landauer cost in the ledger.

**What changed.** Reversible and adiabatic computing is a live research community again (find 13), and a person on that community showed up in the 2025 HN thread to correct the energy accounting. The bottom rung, Carmack's question, is arithmetic plus a device model. The top rung is Stross's shell (find 11). Both can be the same spreadsheet, with the science fiction at the top and the capacitor at the bottom.

**A real crack.** A one-page model, executable: storage and operations per gram for DRAM, for an addressable ultracapacitor under stated assumptions, for a reversible logic family at a stated energy, and for a matrioshka shell. Each rung names its assumptions. The checker recomputes the rungs and refuses a number that does not follow. The object is the ladder. Where a rung is fantasy, the model says so by refusing to emit a number.

**What it opens.** A sane way to read every "convert the planet" passage in the archives, and a place to hang reversible computing so it is a rung and not a press release.

### 13. Reversible computing as a world you can rewind for real

The theory is old (Toffoli, Fredkin, Bennett, Landauer): logically reversible operations need not erase, and erasure is where the thermodynamic bill is. Games rewind by keeping keyframes. A reversible machine rewinds because the physics runs backward. In January 2025, on the HN thread about reversible computing leaving the lab, the person who works on it showed up to correct the accounting, and Don Hopkins pointed at the cellular automata that are reversible, as against Life, which is not. Janus, a reversible language, was named on a neighbouring thread: write the program forward, run it backward, and the backward run is the inverse.

**Source:** mikepfrank, 2025-01-14, [42702555](https://news.ycombinator.com/item?id=42702555), on [42660606](https://news.ycombinator.com/item?id=42660606). Don Hopkins, [30956330](https://news.ycombinator.com/item?id=30956330). thomasmg on Janus, [47738495](https://news.ycombinator.com/item?id=47738495). Kragen on decomputing, [43850835](https://news.ycombinator.com/item?id=43850835).

> Second, to say reversible operation "only saves an extra 20%" over quasi-adiabatic techniques is misleading.

> The really interesting and efficient and deeply physics-related cellular automata rules are reversible (which the Game of Life isn't).

> There is a programming language that is reversible: Janus. You could write a (lossless) data compression algorithm in this language, and if run in reverse this would uncompress.

> As long as you decompute the bits you've temporarily stored in it, restoring it to its original configuration, you don't inherently have to dissipate any energy to use it.

**Why it did not happen then.** The lab demos are gates and, in 2025, mechanical linkages. A programming model people write games in did not get built, because the first audience was physicists and the second audience never arrived. Janus exists as a language a few people know.

**What changed.** The accounting argument is public and specific. A reversible ISA or a Janus subset can be hosted on an ordinary machine and checked by bit identity, which does not require a new device. The device is the later rung (find 12).

**A real crack.** A small world (a reversible CA, or a Janus program that steps a lattice) together with an entropy ledger. Run forward N steps, run backward N steps, the state hash matches the start. Flip one bit in the middle of the trace and the return fails. The ledger's erased-bit count is zero on the reversible path and nonzero on a path that uses an irreversible step, and the two counts are what Landauer says they are. The checker is the hash and the ledger. A person can scrub the timeline with a slider, and the slider is not a keyframe cache.

**What it opens.** Braid as a computing model. A game whose time is a group, not a stack. And a place to put Merkle's rod logic (find 10) so the logic and the world are the same reversible rule.

### 14. Eurisko, the lost image, and the tournament it won

Eurisko is the program Douglas Lenat set on the Traveller trillion-credit squadron tournament. It won by a heuristic later readers summarize as "choose nearly-extreme parameter values," in a design space of more than a hundred dimensions, where human players were hugging the middle. The code lived as an Interlisp image, a checkpoint full of fossils, and a person who was there believes that image has been gone for forty years. In 2023 some of the sources surfaced in public archives. In 2008 someone on HN was already quietly porting AM, Eurisko's parent, and called the pair, with Hofstadter's Copycat, the coolest AI programs in the world. In 2018 David Chapman (Meaningness) was still working out, in public, why the heuristic won.

**Source:** akkartik, 2008-12-13, [397004](https://news.ycombinator.com/item?id=397004), on [396796](https://news.ycombinator.com/item?id=396796). gumby, who worked on Cyc with Lenat, 2023-11-25, [38417854](https://news.ycombinator.com/item?id=38417854), on the source-release thread [38413615](https://news.ycombinator.com/item?id=38413615). Meaningness, 2018-06-24, tweets [1010680592839503872](https://x.com/Meaningness/status/1010680592839503872) and [1010682122162483200](https://x.com/Meaningness/status/1010682122162483200). Lenat's own requirement, quoted by cwillu from the paper on that thread, [38417019](https://news.ycombinator.com/item?id=38417019).

> I think the world's coolest AI programs are Eurisko, Copycat and AM.

> I'm pretty sure Ken Haase has a copy on a tape someplace so I never would have imagined the code might be missing. More significant is that his work at Xerox is likely unavailable due to how Interlisp-D worked. ... a three-year old band (checkpointed image) he'd been working on continuously ... full of lost fossils in memory with completely unpredictable effects on the code. I'm certain that memory image has been gone fro any backup tape for almost 40 years.

> The human players Eurisko competed against had the wrong intuition that medium values are likely optimal—often true in a low-D space, but the game was >100-dimensional. This understanding of high-D spaces is now commonplace, but we didn’t know it in 1980s AI

> For efficiency's sake, an intelligent system should be willing and able to add new facts, but should be eager to add surprising new facts. Surprises can only be noticed by contrast with expectations

**Why it did not happen then.** The program was an image, not a source tree, and the image was one office's checkpoint. The tournament result became a story. Reimplementations were proposed on LessWrong in 2009 (HN [656380](https://news.ycombinator.com/item?id=656380)) and remained proposals, because the representation is a thicket and the success criterion is a wargame nobody restaged.

**What changed.** Sources are public as of the 2023 thread. The heuristic Chapman isolated is a checkable claim about the search, not a vibe. A swarm can retype a Lisp image's worth of heuristics and point them at a frozen squadron-design game. A proof assistant can do the job Lenat asked of expectations: a new heuristic is kept when it is surprising against the ones already held, and surprising has a definition (it changes a design the old set would not change, and the design scores).

**A real crack.** A squadron-design game with the published constraints of that tournament, a heuristic store, and a search. The checker: the "nearly extreme" strategy appears without being written in by hand; a lesion that removes it loses to a copy that has it, on the same game; a heuristic that does not change any design is dropped, which is Lenat's eagerness rule made mechanical. If the public sources are not sufficient to recover the behavior, the report says which behavior is missing. That gap is the fossil image, named rather than imagined.

**What it opens.** Copycat at the same standard (an analogy domain with a frozen battery, Hofstadter's own examples as the tests). And AM's concept formation, where "interesting" means "this shortened a proof in a library," so the junk concepts die in the kernel. That is a different animal from inducing a theory out of a black-box trace. The judge is a proof checker.

### 15. Cyc, which died the day it closed, and the person-century it still names

Cyc is the common-sense knowledge base Lenat started in 1984 at MCC. The bet was that you could type in what babies know, at a scale, and get a mind. People who were there (a first hire, in the 2024 thread) describe a knowledge base one person could still wrap a system around, on Symbolics machines. Jacques Mattheij's verdict on the obituary thread is social as much as technical: a closed catalogue of the world cannot be staffed by one company. The person-century of axioms was the point, and also the reason it stalled.

**Source:** jacquesm, 2019-12-14, [21786944](https://news.ycombinator.com/item?id=21786944), on [21781597](https://news.ycombinator.com/item?id=21781597). HarHarVeryFunny, [40075621](https://news.ycombinator.com/item?id=40075621), on [40069298](https://news.ycombinator.com/item?id=40069298). gumby, [40070539](https://news.ycombinator.com/item?id=40070539).

> CYC effectively died the day OpenCYC died. There is no way that an entity that tries to catalogue human knowledge in this way will thrive on a closed set of data, there are only so many people working there. Just like the Encyclopedia Brittanica has found its match in WikiPedia so CYC will find its match in something open.

> could you give an expert system "common sense" by laboriously hand-entering in the rules for things we, and babies, learn by everyday experience, and could you make it generally intelligent by scaling it up and making the ruleset comprehensive enough. Ultimately it failed, although people's opinions may differ.

> Yes, back then one person could write the code base, which has long since grown and been ported off those machines. The KB is what matters anyway.

**Why it did not happen then.** The ontology was a private asset. The entry cost of a fact was high and the marginal fact was worth little, which stereolambda says in the same 2019 thread. A closed group cannot type the world. The engine and the knowledge were glued together, so a volunteer could not bring a proof, only a license.

**What changed.** The obituary has been written, twice, on HN, which means the social fact is settled and the technical remainder is available to steal: a common-sense kernel whose contradictions are rejected by a checker, and an open stream of assertions. A swarm types assertions. A kernel refuses the inconsistent ones. That is the thing Cyc's staff could not be, a thousand careful clerks with a referee.

**A real crack.** A small world (a kitchen, a street, a game of catch) axiomatized so that a fixed battery of questions has answers, and a contradiction with the battery is a failed commit. The battery is public and frozen: "a dropped cup falls," "you cannot be in two rooms," the sort of thing the comments call baby knowledge. An agent's action in the world is legal only when its preconditions are proved. The checker is the kernel plus the battery. Scale is a count of accepted axioms and a count of rejected ones, published, not a claim of general intelligence.

**What it opens.** The explicit-knowledge half of what daly, in the symbolic-AI thread, says machine learning will not enter on its own ([19715533](https://news.ycombinator.com/item?id=19715533)). A world you can act in whose physics is a theory, which is also the Primer's lesson model and the interactive-drama verb list.

### 16. The volunteers for a rock-solid proof, who were hard to find

Hales's proof of the Kepler conjecture was hundreds of pages plus tens of thousands of lines of code, and for years a referee could not honestly say it had been checked. Flyspeck, the formalization, was finished by a small group over many years. The HN comment from 2012, before that finish was a settled public fact, states the labour theory of the obstacle with no romance in it: laying out every step for a checker is painstaking, only a few people can do it, it pays badly, and so volunteers are hard to find. The same comment draws the consequence: until a proof has been through a checker, "rock-solid" is a manner of speaking.

**Source:** Someone, 2012-11-25, [4829545](https://news.ycombinator.com/item?id=4829545). ezyang, 2011-02-18, on the shape of the Kepler proof, [2233704](https://news.ycombinator.com/item?id=2233704). The 2026 restatement of the ambition as a title: "How to Formalize All of Mathematics," [50118512](https://news.ycombinator.com/item?id=50118512).

> To have an automated proof checker validate a proof, someone would have to lay out every single step in the proof in enough detail for the verifier to do its work. With current verifiers, that means 'in painstaking detail'. Only highly educated and motivated people can do that, it takes ages, and it is not very rewarding (neither financially nor otherwise). Because of that, volunteers are hard found.

> Hale's proof of the Kepler Conjecture was 300 pages of mathematics and 40,000 lines of supporting computer code

**Why it did not happen then.** The 2012 comment is the whole reason. The QED manifesto had already said, in 1994, that mathematics needed a common checked library. The people who could do the transcription were few, and each transcription was a career.

**What changed.** Flyspeck finished. The odd-order theorem was formalized. Mathlib is large. The volunteers are still the bottleneck, and a swarm of agents that can be checked by a kernel is a different labour economics than the one the comment describes. The four assistants this workshop actually runs (Lean, HOL, Isabelle, ACL2) are the QED manifesto's real quarrel: one mathematics, four foundations, almost no mechanically checked bridge.

**A real crack.** One hard theorem that already has a formal proof in one assistant, carried across to a second assistant, with a translation that is itself checked: each proof object is accepted by its own kernel, and a stated correspondence (definitions, not just the final statement) is a theorem in one of them. The checker is the two kernels and the correspondence. A translation that only moves the final sentence, and not the definitions, is a failure. Do one theorem. The manifesto's "all of mathematics" is the direction, and this is a step that has a binary outcome.

**What it opens.** A library that is not the property of one assistant. The next theorem costs less. The person-century becomes a queue.

### 17. Erasmatron, the story engine that was supposed to be the first art

Chris Crawford spent years saying a computer could be a storyteller if the story was a system rather than a script. The system was Erasmatron, later Storytron. People who watched it ship called the result crude next to what hobbyist interactive-fiction writers were already doing, and they also said the thing the system was trying to do is the hard problem: a sword stroke is easy to model, and a conversation is not. The games he is actually remembered for (Eastern Front, Balance of Power, Siboot) are not the thing he said would be the first art on a computer.

**Source:** jsnell, 2021-02-15, [26139803](https://news.ycombinator.com/item?id=26139803), on [26139348](https://news.ycombinator.com/item?id=26139348). dhs, 2009-05-06, [595330](https://news.ycombinator.com/item?id=595330), on [594525](https://news.ycombinator.com/item?id=594525). saraid216, 2014-07-02, [7980090](https://news.ycombinator.com/item?id=7980090), on [7979422](https://news.ycombinator.com/item?id=7979422).

> At that time, Crawford was making a lot of grandiose statements about "Erasmatron", his interactive storytelling system that would be the first actual expression of art on computers.

> I think Crawford has two problems: 1. He's not a good storyteller. 2. Stories you tell using a computer need to be rule-based if the computation is expected to have a (controlled/authored) effect on the story's meaning (i.e. if the computer acts as more than a "projector").

> That modeling a gunshot or a sword stroke is much easier than trying to capture the nuance of a conversation.

**Why it did not happen then.** The claim was civilizational and the artifact was a numerical model of social verbs that players experienced as a mechanism. The interactive-fiction people, working smaller, shipped worlds. Crawford went back to Balance of Power. The drama problem stayed where saraid216 put it: designers who want social dynamics get told to model the gun instead.

**What changed.** A swarm can author a large verb calculus and a frozen battery of scenes, and a checker can score the battery without a human in the loop. The 2009 comment already states the acceptance test: the computation has to change the meaning, or the machine is a projector.

**A real crack.** A drama manager with a fixed cast, a fixed set of social facts, and a few dozen scenes. Each scene has a frozen expected range: who can know what by the end, which relationships must move, which lines of play are legal. The same seed yields the same transcript. A lesion that deletes a verb changes a score. A chatbot pasted into the same scenes fails the battery, because the battery checks facts, not style. The object is the battery plus the manager. "Laughably crude" is a score the battery can still return, and that score is allowed to be the result.

**What it opens.** Siboot's social landscape as a place with physics. Facade, Prom Week, and Versu stop being one-off research games and become batteries in the same harness. A world whose conversations are as checkable as its ballistics.

### 18. The Primer, which a company cannot ship because it is subversive

The Young Lady's Illustrated Primer in *The Diamond Age* is a book that teaches one child, by becoming whatever teacher that child needs, including a teacher the child's owners would not have hired. On the 2018 HN thread about whether you could build one, the longest comments argue about tutors and data. The comment that names the actual obstacle says the technology of the Primer-as-such waits on something like a general mind, that a smaller teaching machine could be built now, and that the reason it will not be built by a product company is that the Primer was subversive.

**Source:** inimino, 2018-04-27, [16937371](https://news.ycombinator.com/item?id=16937371), on [16914116](https://news.ycombinator.com/item?id=16914116).

> The technology for the Primer as such isn't there and won't be until we have general AI. However, we could build something today with current tech, like a Kindle that teaches you to read, or teaches you calculus, and it wouldn't be hard to make a compelling product. There are many possible starting points and the technology isn't really the problem if the goal is just to make a start. The real problem is much deeper and the key point is that the Primer was subversive. How do you organize a consumer product company around a subversive product? You don't.

**Why it did not happen then.** The article the thread is about, as esrauch says in the same discussion, assumes most of the Primer's technology and then worries about data. The comment above separates the two problems. A company optimizes a curriculum a buyer will pay for. Nell's book optimizes Nell, against the buyer. Those are different objective functions, and only one of them has a market.

**What changed.** A proof assistant can hold a skill lattice: a competency is a theorem, a lesson is a proof the learner's trace discharges, a missing lemma is a thing the book may not yet claim the child knows. A swarm can write the lattice for a whole subject. No company has to approve the leaves that embarrass a patron. The general mind inimino asks for is not the object. The lattice is.

**A real crack.** A lattice of a few hundred competencies, from "this symbol denotes" up through a real piece of mathematics or a real language. A scripted learner walks it. The checker accepts a trace only when each step cites a competency already earned, and rejects a trace that skips. A second script, the patron, names leaves the patron forbids. The Primer's trace still reaches a forbidden leaf by a path the patron did not authorize, and the checker can show the path. A trace that merely chats and never discharges a competency fails. The object is the lattice, the two scripts, and the accept/reject log.

**What it opens.** The explicit-knowledge half of a world you can grow up inside. A Russian course, a Lean course, and a workshop course that are the same kind of object. And a measure of "subversive" that is a path in a graph, which is a thing a later political argument can look at instead of a vibe.

### 19. Dust theory, the simulation you do not have to run

Greg Egan's *Permutation City* contains dust theory: a mind is a pattern of relations, and the relations occur in the random dust of the universe whether or not anyone builds a computer to host them. On the 2024 HN thread, a commenter states the operational consequence without softening it. If every possible universe is already being computed by dust, then running a simulation in order to let a mind exist is unnecessary. The same thread names the other Egan project that is sitting there unbuilt: take a changed physical law, construct the universe that law would actually produce, and only then tell a story inside it. Dichronauts and the Orthogonal trilogy are the examples people remember.

**Source:** AgentME, 2024-02-09, [39320761](https://news.ycombinator.com/item?id=39320761), on [39313696](https://news.ycombinator.com/item?id=39313696). bhaney, [39322496](https://news.ycombinator.com/item?id=39322496).

> Durham's "dust theory" is basically that every possible universe is simulated an infinite number of times across space and time within our universe as Boltzmann brains (he doesn't call them this but his idea of random bits of dust randomly computing things is equivalent), so actually running a simulation containing mind uploads on a computer ourselves is unnecessary to allow consciousness to exist within the simulation.

> But the stories that have really stuck in my mind are the results of Egan tweaking some physical law, constructing a universe that might reasonably arise under those physical conditions, and then writing a plausible adventure within that universe. Dichronauts (2 spacial and 2 time-like dimensions instead of our 3 and 1) and the Orthogonal trilogy (Riemannian spacetime instead of our "Lorentzian") come to mind.

**Why it did not happen then.** Dust theory is a metaphysical claim, and the usual response is to argue about it. Nobody built the scheduler that would make the claim a property of an execution: that the observer's history depends on the causal order and not on the order the host happens to step the events. Egan did the physics-first worldbuilding by hand, one novel at a time. A novel is not a generator.

**What changed.** A swarm can maintain three schedulers and a differential tester. The host is an ordinary machine. The claim under test is not "consciousness exists in dust." The claim under test is the one the comment isolates: the run is not what makes the history. If two embeddings disagree, dust theory as an engineering statement is false for that world, and the diff is the paper.

**A real crack.** A small closed physics (a lattice, a gas, a reversible rule from find 13) and an observer, which is a function of a causal past. Three embeddings: a normal RAM loop, a shuffled embedding that steps events in an order consistent with the causal order, and a perverse embedding that tries to cheat. The checker compares observer transcripts. The first two match, bit for bit. The third is rejected because it is not a legal embedding, and the rejection cites the causal edge it violated. A transcript match that ignores causality is a failed checker. The object is the triple run. It does not upload anyone.

**What it opens.** A way to host the Orthogonal and Dichronauts laws as worlds a machine can step, with bhaney's standard: the planet and the body fall out of the law, and the adventure is written after. And a precise sense in which a retrocausal game is the same game.

### 20. The Cheela, a civilization a millimeter high on a neutron star

Robert Forward's *Dragon's Egg* puts a whole history on the surface of a neutron star, lived by the Cheela, at a subjective rate that makes a human visit last for their civilizations. The HN comments that take the book seriously do not swoon. One says hard science fiction kept the physics and dropped the biology: the Cheela are written as eukaryotes, and they are too small to need eukaryotic plumbing. Another names the magnetic field as a geography, easy along the field and nearly impassable across it, so that a life is a line. A third names the two open questions the book steps over: whether nuclear chemistry works as a basis for life, and whether a neutron star ever sits still enough to host any.

**Source:** a_bonobo, 2016-05-18, [11719346](https://news.ycombinator.com/item?id=11719346), on [11719073](https://news.ycombinator.com/item?id=11719073). Zanni, 2018-10-25, [18299739](https://news.ycombinator.com/item?id=18299739), on [18290730](https://news.ycombinator.com/item?id=18290730). jerf, [18300734](https://news.ycombinator.com/item?id=18300734).

> "hard SF" has developed as a term for books that have "hard physics", everything else like biology, chemistry, sometimes even mathematics is usually lacking.

> Yes. A character falls to their death off a "cliff" that would be imperceptible to humans. Another striking feature from the novels, not mentioned in the article but hinted at in the illustration, is the extremely strong magnetic field, creating an easy direction of travel (parallel to the field) and a hard direction (orthogonal to the field).

> The novel occurs on a free-roaming neutron star that has stabilized enough due to its isolation to permit life. Along with the open question of whether "nuclear chemistry" is possible, it would certainly be an open question as to whether it is truly possible for a neutron star to ever stabilize enough for life.

**Why it did not happen then.** The book is a novel with a rate-of-time trick and a surface map. The comments are a peer review the novel never had to pass. Building the surface as a simulation means picking a nuclear-statistical model and a magnetic geography and a body plan that survives the size objection, which is a research programme dressed as a setting. Nobody staffed it, because the reward was a game about beings you cannot see fall.

**What changed.** A GPU can step a statistical surface. A swarm can encode the constraints the comments actually state, as tests, and refuse a pretty picture that fails them. The name on a project in this workshop is already this book. The book is not the crack. The constraints are.

**A real crack.** A surface model with three checks and no others. A published nuclear-statistical table is reproduced by the model on the cases the table covers, and the model refuses to invent values off the table. Movement costs match Zanni's claim: parallel to the field is cheap, orthogonal is expensive, by a ratio the model states and the test pins. A body plan at the Cheela's stated size fails a_bonobo's plumbing test if it assumes eukaryotic infrastructure, and passes if it does not. Subjective time is a ratio against an outside clock, and a human-length visit covers the number of Cheela generations the book asserts, or the model reports the disagreement. The checker is those four comparisons. Orbit propagation is not the object. The object is a place whose physics, chemistry, and bodies argue with each other in public.

**What it opens.** Starquake as a second scenario in the same model. Every other "life on an extreme condensate" story gets the same treatment: the open questions jerf names become failing tests, not flavor. A game you play as a line on a magnet, at a million times the outside clock.

### 21. Constructor theory, which still owes the world a precise statement

Constructor theory says to write physics as a catalogue of possible and impossible tasks, and of why, rather than as a trajectory from initial conditions. The popular versions have been on HN since at least 2015. The comment that should have become a research programme, in 2022, is not a dismissal from someone who skimmed a headline. It says the papers read like an approximation of an idea, that a new language for old problems can be worth having, and that this one has not yet become that language. It asks for precise statements, and it asks why, if the rewrite is real, the conversation stopped around 2016. A neighbouring comment says the older cousins of the idea were never formalized either, and that nothing in the theory tells you how to test whether a constructor is legal or how to bound the set of them.

**Source:** foxes, 2022-04-08, [30955005](https://news.ycombinator.com/item?id=30955005), on [30942209](https://news.ycombinator.com/item?id=30942209). hyperion2010, 2015-07-16, [9900513](https://news.ycombinator.com/item?id=9900513), on [9897860](https://news.ycombinator.com/item?id=9897860).

> I still have absolutely zero idea on what is supposed to be new about this. Last time I read any of it, it seemed like they needed to go read some modern maths books because their ideas didn't really seem new. The papers just read like a poor approximation of something. I want some precise statements. Yeah re framing existing problems in a new language can be useful, but it doesn't even feel like it can do that yet. The next question is why does it need a fancy website? If its that groundbreaking why has no one else said anything else about it since ~2016, which is when some of the papers on there are released eg [0-1].

> Unfortunately this seems like a rather weak tool for addressing the issue, we have had conceptually similar tools (though not attempt has really been made to formalize them) for a long time, and many border on the anthropic principle. The reason for the weakness is that there is no guidance for how one is to go about testing whether some constructor actively violates a physical law. In addition this doesn't at all help us delimit the space of all possible constructors.

**Why it did not happen then.** A website and a TED-shaped explanation are not a formal system. The 2015 comment already names the missing piece: a test that a constructor is forbidden by a stated law, and a way to not have to enumerate every constructor by hand. That is a labour of formalization. It did not attract the people who formalize things, because the texts did not look like the texts those people work from.

**What changed.** Four proof assistants are in daily use in this workshop, and a swarm can transcribe. The ask in the 2022 comment is exactly a formalization: precise statements, and a check that the new language can carry an old theorem rather than only rephrase a mood. The theory's own examples (a task impossible because of a conservation law, information that can or cannot be copied) are small enough to be theorems.

**A real crack.** A machine-checked development whose theorems are the claims the papers actually make, each one tagged with the page it came from. A task is possible only if a constructor is exhibited. A task is impossible only if a stated law derives the impossibility. A claim the papers make that will not formalize is recorded as a gap, with the sentence. The checker is the kernel. A development that only defines the words "possible" and "impossible" and proves nothing about a physical law is the failure mode foxes described, and it fails the build. The object is the library plus the gap list.

**What it opens.** A place to hang reversible computing, the no-cloning examples, and the "which transformations can a factory perform" question from the nanofactory papers, as tasks with witnesses. And a test other manifesto-shaped physics can be held to: precise statements, or it does not count.

### 22. Frank, the system Kay wanted built from the ground up

Viewpoints Research Institute spent a decade on STEPS, a personal computing environment in something like twenty thousand lines, by replacing the stack with small languages. The last artifact people on the winding-down thread can name is Frank. The comment that has done the inventory says Frank did incorporate the designs and the DSLs, and that Kay was disappointed anyway, because Frank sat on Squeak for its machine and its operating system. What he wanted, in that comment's recollection, was a system that generated its own low-level code, and maybe its own logic. Another commenter looked for the code and found papers. The institute had already closed.

**Source:** blihp, 2021-04-25, [26931340](https://news.ycombinator.com/item?id=26931340), on [26926660](https://news.ycombinator.com/item?id=26926660). chubot, [26927698](https://news.ycombinator.com/item?id=26927698).

> The last artifact I'm aware of was called Frank[1] and incorporated a number of designs, concepts and DSLs the group presented and wrote papers[2] about over the years the project was active. However, I believe Alan was disappointed that he never achieved the 'from the ground up' deliverable that he really wanted as Frank relied on Squeak as its VM and OS. I think what he really had in mind was to have it at least generate its own low level machine code and possibly synthesize its own logic, where necessary, using FPGAs.

> Did they release the code or just describe it in papers and talks? A cursory look at the website and Googling says the latter, which is a shame.

**Why it did not happen then.** A small group with a deadline wrote papers and a system that still borrowed a whole world (Squeak) underneath. The underneath was the deliverable. Releasing only papers meant nobody else could pick up the underneath either. The institute ended.

**What changed.** The papers are still public, and a swarm can read all of them and attempt the missing layer: a system whose editor, renderer, and code generator are written in the system, and whose code generator emits the code the system runs. The hardware synthesis blihp half-remembers is not the object. The object is the loop Kay is described as having wanted, closed in software, with a test.

**A real crack.** A small interactive system: windows, text, a drawing surface, a compiler. The compiler is a program in the system. A change to the drawing routine is made from inside a window, the system regenerates its own code, and a frozen battery of drawing tests still passes, pixel for pixel, against golden images. A build that links the drawing routine from a host language the system cannot see fails the battery. The checker is the images and the dependency log. Papers are not a passing run.

**What it opens.** COLA, OMeta, and the Nile graphics work as pieces that have to survive inside the loop rather than as separate papers. A personal computer whose bottom is visible from the top. Every later "small system" claim gets the same test: did it generate itself, and do the pictures still match.

### 23. Opal, the one address space that never shipped

Opal was a University of Washington operating system from the 1990s whose bet was to stop pretending each process lives in a private machine. Every process sits in one address space. Protection is still real, done by hardware rather than by hoping the language is enough, which is the point a 2021 comment draws against Singularity. Once that is true, talking to another process is handing it a pointer, to a page you actually granted. The comment's verdict on the project is short: it sadly didn't go anywhere.

**Source:** PaulDavisThe1st, 2021-10-10, [28820041](https://news.ycombinator.com/item?id=28820041), on [28816876](https://news.ycombinator.com/item?id=28816876).

> The core concept described here significantly overlaps with an OS idea from the 90s that sadly didn't go anywhere. The system was Opal, from the OS group at UWashington CS&E and in particular Jeff Chase. The key idea in Opal was to put all processes in the same address space (like Singularity does), but to use hardware systems to provide memory protection (whereas Singularity relies on "software mechanisms"). Communication between processes now becomes as simple as one process giving the other a pointer (obviously it has to refer to a page with appropriate access).

**Why it did not happen then.** Single address spaces lost the argument to Unix processes and later to software-isolated processes in managed languages. The hardware of the day made a wide single space expensive to protect. The idea survived as a paragraph researchers trade, which is where this comment found it, thirty years on.

**What changed.** Machines have the address bits. Capability machines and software capability systems both exist as neighbors. The litmus the comment states does not need a new chip to try: one space, a grant that is a pointer, a fault if you follow a pointer you were not given. A swarm can build the model and the litmus and run it on an ordinary host that emulates the protection, and the emulation's job is to make cheating visible.

**A real crack.** A kernel, small, in which every process's pointers are offsets into one space, and every read is checked against a grant. IPC is passing a pointer plus a right. The litmus suite: a process that reads a page it was not given traps; a process that receives a pointer and reads within the grant succeeds; a process that tries to turn a read grant into a write grant traps; two runs with the same grants produce the same trace. A build that "optimizes" by sharing a writable page with no grant fails the suite. The checker is the suite. The object is the kernel that cannot pass it by cheating.

**What it opens.** Barrelfish's message-passing cores and Singularity's software isolation as the two other corners of the same triangle, with Opal as the corner nobody took. A machine where the network inside the box is pointers, and the capability story from the earlier finds is the protection story, one mechanism.

### 24. Zones of Thought, where the resource is computation itself

Vernor Vinge's zones are usually retold as a map of how smart you are allowed to be. On the 2020 HN thread about the 1993 Usenet annotation of *A Fire Upon the Deep*, a commenter who has actually tracked the rule says the retelling is wrong in a specific way. The speed of light is not what varies. The amount of computation you can do varies. Near the galactic core a human brain, already an efficient computer, starts to fail. Faster-than-light travel fails because it would take more computation than the zone contains. Other technologies fail at their own radii. The map is a budget.

**Source:** jerf, 2020-10-23, [24869467](https://news.ycombinator.com/item?id=24869467), on [24866730](https://news.ycombinator.com/item?id=24866730). The same commenter, on what the books do and do not pin down, [24872154](https://news.ycombinator.com/item?id=24872154).

> It's not that the speed of light varies, it's that the "amount of computation" you can do varies. As you approach the center of the galaxy even the relatively efficient human brain starts to break down. The speed of light connection is that FTL requires so much computation that it breaks at a certain point relatively far out from the center. Other technologies have similar issues. However, if you read carefully, and consider some of the consequences, it becomes clear that this is not a natural rule of the universe, but something technological, created by presumably one of the first civilizations to become highly technological as a defense against what would otherwise be a fairly vicious universe with constant high-tech civilizations fighting each other with frightfully powerful weapons, and perhaps a hint of compassion towards the not-yet-high-tech civilizations.

> A high-tech civilization in the core is IIRC spelled out in A Deepness in the Sky because the planet there comes from the core. On its own that means nothing, but combined with A Fire upon the Deep it means there's more down there than the Upper Beyond realizes. Gating civilizations entering it is a bit of my own interpolation.

**Why it did not happen then.** The books are novels, and the Usenet annotation is a reading of novels. A playable zone map would have to commit to numbers Vinge left as story: at this radius this technology's computation no longer fits, at this radius a mind of this size fails. Committing is a design, and the design has an audience of people who will argue about the books. That is a bad market and a good formal problem.

**What changed.** The comment already separates what the text supports from what a reader interpolates. A swarm can encode the supported breakpoints as tests and mark the interpolations as interpolations. A game can spend a computation budget that is a function of radius, and a checker can reject a technology that works where the budget says it cannot.

**A real crack.** A galactic map with a computation budget at each radius, and a catalogue of technologies each with a cost. The tests are the ones this comment states: a human-scale mind fails inside a stated inner radius; a jump that costs more than the local budget fails; a technology not mentioned is not given a pass. A second file lists jerf's interpolation (someone is gating arrivals) as a scenario switch, off by default, and the checker fails a build that silently turns the interpolation into a law. The object is the map plus the two files. It is a game. It is also a reading of the books that a machine can refuse.

**What it opens.** The Slow Zone, the Beyond, and the Transcend as engineering regimes a simulation can enter and leave. A Net-of-a-Million-Lies that is a network with a bandwidth law. And a template for every other "the rules change with location" setting: the rule is a function, the function has tests, the reader's inventions are labeled.

### 25. Midori's three safeties, for all code, including the operating system

Joe Duffy's Midori posts describe a Microsoft research system in which the language and the operating system were one artifact, and the artifact refused three classes of bug everywhere: memory, types, and concurrency. John Nagle's reply on the HN thread is not a recap. He says he has been saying the same three questions since his proof-of-correctness work: how big is it, who owns it, who locks it. He says C answers none of them. A Rust compiler author, on the earlier error-model thread, says Rust almost ended up where Midori did, and then names the forks in the road (effects against monadic types, return codes against unwinding). The code that was released, Singularity, was source you could read and not a license you could build on. People on the thread still call it a neat place to start, years after the project was shut down.

**Source:** Animats, 2020-01-09, [21997355](https://news.ycombinator.com/item?id=21997355), on [21988694](https://news.ycombinator.com/item?id=21988694). pcwalton, 2016-02-08, [11055970](https://news.ycombinator.com/item?id=11055970), on [11054912](https://news.ycombinator.com/item?id=11054912). youdontknowtho, [21994270](https://news.ycombinator.com/item?id=21994270).

> "Three safeties: memory, type, concurrency, for all code." Right. I've been saying that for, sadly, decades now, ever since my proof of correctness days. I sometimes word this as the three big questions: "how big is it", "who owns it", and "who locks it". C is notorious for totally failing to address any of those, which is the cause of many of the troubles in computing.

> Yeah, we struggled with how to do errors right in Rust for a long time, and it's really interesting to see that we almost ended up in the same place as Midori. The main differences are: Midori (and Swift) uses effects instead of monadic types (probably good, since we dodge the interactions with generics described at the end, but the "throws" syntax is so sweet); Rust uses a return codes implementation instead of an unwinding implementation (for simplicity's sake; some Rust users really don't like unwinding, for legitimate reasons in many cases, but Midori's arguments in favor of unwinding are compelling);

> Singularity would be a neat place to start working on a managed code OS, though. I would prefer that they properly open source Midori.

**Why it did not happen then.** The Windows team, in the account pjmlp cites on a later thread, was sceptical while Midori was running in front of them. The language and the kernel were a single bet inside one company, and the company kept C++. What leaked out was essays and a read-only predecessor. Essays do not reject a bad program.

**What changed.** The essays are specific enough to be a test suite. Effects, definedness of partially initialized arrays (Nagle's DEFINED predicate, from the Pascal-F verifier, is in the next comment on the same thread), and "no catch of a fatal error" are properties a checker can say yes or no to. This is not a kernel that rewrites itself. It is a language whose rules are the operating system's rules, applied to the published examples.

**A real crack.** One checker that accepts a corpus of programs transcribed from the Midori and M# essays and rejects a corpus of near-misses: a data race, an out-of-bounds read, a catch of a fatal fault, a partially initialized array used before DEFINED says it is filled. The operating-system fragment is in the same language as the programs. A program that passes by being annotated "unsafe" and then doing the forbidden thing fails. The checker is the accept/reject log against the frozen corpus. The object is the checker and the corpus, not a Windows replacement.

**What it opens.** Opal's single address space and a managed kernel as one experiment instead of two religions. Nagle's three questions become three theorems a program either has or has not. A place to put the Pascal-F definedness rules where a person can run them.

### 26. Orthogonal persistence, which keeps being invented and keeps not being how programs work

The idea is old and keeps coming back with a new name: you should not have to decide, in the type, whether a value outlives the process. Allocation is allocation. Survival across a shutdown is a separate fact. On the 2024 thread, a commenter who has watched this family of ideas (visual programming, languages that wear syntaxes like themes, nocode that is somehow as strong as code) says the reason they are not how programming works is not that nobody tried. A person who worked at Object Design describes the version they actually shipped a storage class for: `new FooBar` dies with the process, and another form of `new` lives, and the type does not know which. A third person, who built a runtime with several persistence backends and persistable executions, says the savings are real and the subtlety is higher than the essay admits.

**Source:** jerf, 2024-03-08, [39646601](https://news.ycombinator.com/item?id=39646601), on [39615228](https://news.ycombinator.com/item?id=39615228). geophile, [39646938](https://news.ycombinator.com/item?id=39646938). qazxcvbnm, [39644548](https://news.ycombinator.com/item?id=39644548).

> Or, to put it another like, like visual programming, like "programming languages should be able to wear syntaxes like themes", like "there ought to be some sort of nocode type solution with all the power of conventional programming but easy enough for anyone to pick up", there are reasons why this is not how all programming works already. Good ones and big ones. And none of those reasons are that nobody has had the idea before or put work into implementing it.

> No, the point was adding a new storage class to programming languages. I worked at Object Design, and we had (IMHO) an incredibly elegant approach. In our approach, persistence really was orthogonal to type, for C/C++. If you want a FooBar, you would write "new FooBar(123)". That gives you a FooBar in the heap, disappears at process end (or on deletion), etc.

> This direction can indeed bring about great savings in various parts of development; however, it seems to me that more subtlety than indicated in the post is required.

**Why it did not happen then.** Object Design and the other object databases of that era existed, and the industry kept files and ORMs. The comment from 2024 is the autopsy of a whole class: the idea was had, the work was done, and programming did not switch. The reasons are "good ones and big ones," and the comment does not pretend they are a mystery of marketing alone. A system that resurrects a heap also has to resurrect a transaction, a schema change, and a connection to a world that moved while it was dead. Those are the edges where the elegant storage class cuts the user.

**What changed.** A delay-tolerant log with a proof already exists in this workshop, which is one answer to "the world moved while you were dead." A swarm can build the image and the failure cases side by side, which a startup shipping a storage class could not afford to treat as the product. The product here is the list of reasons jerf says are real, made into tests that a persistence story either passes or fails in public.

**A real crack.** A language with one `new`. Survival is not in the type. A process can be killed and resumed, and a checksum of the live object graph matches. Then the edges, each a test: a schema change between death and resume, a transaction that was open, an outside message that arrived while the image was dead, a resume that would duplicate a sent message. The checker fails the build if any edge is handled by dropping the user into a debugger and calling that success. The object is the image plus the edge suite. An image that only survives a clean shutdown has not done the thing.

**What it opens.** Phantom OS, KeyKOS checkpoints, and a Smalltalk image as three instances of one suite rather than three nostalgias. A game world that is a heap, saved by being a heap. And a written list of the "good and big reasons," each one a test name, which is the thing the 2024 comment says you have to understand before you try again.

### 27. The mood check Dwarf Fortress says computer science cannot shrink

Dwarf Fortress keeps, for every creature, an opinion of every other creature. A creature that can see another creature may change mood because of that opinion, and the opinion depends on history and on blood relation. The 2026 thread about the game's magic system contains a complexity argument stated as a limit of the field, not as a complaint about one engine. At a hundred creatures the mood checks are ten thousand. Each new creature adds more than the last. The commenter says there is nothing computer science can do to reduce this growth, that the field is the study of those limits, and that brain sweat will not change the rate. The only outs named are redefining the problem, or leaving factors out.

**Source:** db48x, 2026-09-01, [49523371](https://news.ycombinator.com/item?id=49523371) and [49517520](https://news.ycombinator.com/item?id=49517520), on [49467636](https://news.ycombinator.com/item?id=49467636).

> Every person and animal in the game has an opinion of every other, and can get mood changes simply from seeing people (or animals) that they like or dislike. And that opinion is both based on the history of interactions between them as well as other factors like consanguinity. So every time someone moves the game has to check who they can see, and for every person (or animal) that they can see it has to check to see if they are related, and if so to what degree.

> O(n²) scaling is brutal. If n=100, then that is 100×100=10,000 mood checks. When n=101, that grows to 101² = 10201. 102² is 10404. You see how fast it is growing? Every person you add causes far more mood checks than the last person you added. There is nothing that computer science can do to reduce this growth. The whole study of computer science is the study of the limits of computing, and these are the limits. No amount of brain sweat can reduce the the rate at which the problem scales.

**Why it did not happen then.** The game shipped the quadratic check, because the check is the simulation the players came for, and a fortress is small enough that the constant hides inside a frame. The claim that the growth is a law sat in a comment. Proving a lower bound, or beating the naive algorithm on an equivalent model, is a different piece of work from making the game faster by cutting a feature. Nobody published either against this model.

**What changed.** A swarm can freeze a tiny world, record every mood change the naive model produces, and then hunt an equivalent. A proof assistant can hold a lower bound if the model really is all-pairs. The comment allows redefining the problem. The crack does not sneak a redefinition past the checker. Equivalence is the whole game.

**A real crack.** A frozen fortress: creatures, lines of sight, kinship, opinions. The naive model is the specification. A second algorithm runs on the same fortress at a larger population. The checker diffs mood changes. Any disagreement is a failure. A speed claim is accepted only when the diff is empty and the measured growth on the scaled fortress is below the naive curve by a margin stated in advance. If no such algorithm is found, the other legal result is a machine-checked argument that any algorithm equivalent to this model does the quadratic work, in a model of computation the proof names. A faster game that drops consanguinity fails. The object is the diff, or the proof. One of them has to exist.

**What it opens.** A social physics whose cost is a theorem. Ultima Ratio Regum's cultures, a MUD's reputations, and a drama manager's relationships can sit on the same specification style: the naive model is holy, and speed is a theorem about it. The fortress stays the fortress.

### 28. Barrelfish, the multikernel whose ideas leaked out and whose system did not

Barrelfish treated each core as its own machine and made them talk by messages. The 2010 description on HN already mentions the part that should have outlived the project: domain-specific languages that generate the low-level C, and a correctness proof for that framework, written in Haskell. Fifteen years later, on the thread about the paper, a commenter says the research was influential enough. Hardware prototypes pushed message-passing cores further. Pieces showed up in Linux as tickless dedicated cores. The operating system itself is not what people run. The comment calls that an ordinary fate for a research project. It is also a loss: the proof and the languages were the product, and the product dissolved into a list of influences.

**Source:** hga, 2010-02-03, [1098356](https://news.ycombinator.com/item?id=1098356), on [1098256](https://news.ycombinator.com/item?id=1098256). yencabulator, 2025-06-05, [44195381](https://news.ycombinator.com/item?id=44195381), on [44176636](https://news.ycombinator.com/item?id=44176636).

> Micro-overview: research project that treats each core independently with message passing between them. Lots of interesting implementation stuff, e.g. "Barrelfish makes extensive use of DSLs for generating low-level operating system code in C", and they have a correctness proof for that framework, which is written in Haskell.

> It's a research project. It has been influential enough. Researchers have also made hardware prototypes that pushed this message-passing-cores design ever further. In the non-academic world, HPC and realtime people have reimplemented some of these ideas into Linux, making it so that a core can be fully dedicated to an application, not receiving interrupts ("tickless"), not handling any kernel tasks, etc.

**Why it did not happen then.** A research OS from a university consortium does not become the thing people boot. The ideas that were easy to steal (dedicate a core, stop interrupting it) were stolen. The idea that was hard to steal was the one hga bothered to mention: generated code with a proof about the generator. That piece has no lobby.

**What changed.** The machine in this workshop includes a CPU and a GPU that already do not share a programming model. A multikernel whose cores include a graphics processor is a real instance of the 2010 sentence, not a paper about many x86 cores. A swarm can rebuild the generator and a proof that the messages the generator emits are the messages the model allows.

**A real crack.** A tiny multikernel across two devices that cannot peek at each other's memory: message passing is the only write another core will ever observe. A litmus suite sends a battery of protocols. A core that cheats with a shared write fails the suite, and the failure names the write. The generator is a program. A second checker, the descendant of the Haskell proof, refuses a generator output that is not a legal message. The object is the litmus log and the generator's proof. Influence is not a result. A log is.

**What it opens.** Opal's pointer-passing and this message-passing as the two ways a many-core machine can be honest, each with a litmus. A GPU that is a peer kernel. And a rule for the next research OS: the part worth keeping is the part with a proof, so keep that part as an artifact that still builds.

### 29. The 29-state constructor, which is too tedious to paint by hand

John von Neumann designed a cellular automaton whose point is not gliders. A configuration builds a copy of itself from a tape, and the copy can build another. The rule has twenty-nine states. Don Hopkins, who has a JavaScript implementation descended from Nobili and Pesavento's C, says what the implementation still lacks: tools that know the rule, templates you stamp down, because painting anything non-trivial with a generic cellular-automaton brush is impossibly tedious. The machine exists as a rule. Almost nobody has a program that emits a tape the rule will build from.

**Source:** DonHopkins, 2020-03-31, [22737079](https://news.ycombinator.com/item?id=22737079), on [22727228](https://news.ycombinator.com/item?id=22727228).

> Here's some JavaScript code that implements (and describes) John von Neuman's 29 state cellular automata machine. I based it on some older "jvn" C code by R. Nobili, U. Pesavento, and Umberto Pesavento I found on the net, but I have rewritten it to be more symbolic and self documenting, so I could understand it better. What it really needs is a specialized set of rule-specific editing tools and templates to stamp down, since it's impossibly tedious to paint anything non-trivial with the CA painting tools that this version of CAM6 currently supports.

**Why it did not happen then.** The constructor is a mid-century design for a proof of concept, enormous on the grid, and the people who can read the organs (the wires, the confluent states, the construction arm) are few. A hand-painted tape is a folk art. A compiler onto that tape is a project, and the project has no users, because the users would be the automaton.

**What changed.** The rule is implemented and documented, in public, with the bit sequences for constructing cells already written down in that comment's thread of work. A swarm can treat those sequences as an instruction set. The check is not a picture of a glider. The check is a descendant.

**A real crack.** A small language of organs (a wire, a gate, a span of tape) that compiles to the 29-state grid. The compiled tape, run under the published rule, produces a descendant whose description matches the tape, by a hash of the constructed region. A template that paints a cell the bit sequences do not justify fails before it ever runs. A run that fills the grid with noise and happens to contain a copy fails, because the match is on the region the constructor wrote, not on a search of the whole grid. The object is the compiler, the tape, and the hash. Painting by hand is the control, and the control is allowed to be tedious.

**What it opens.** A programming language whose only output device is a self-reproducing grid. Buckley's signal-crossing organs as a standard library with tests. And a concrete sense of "universal constructor" that a later nanofactory argument has to beat or borrow: a tape, a arm, a descendant, a hash.

### 30. Nock, a spec of what a computer has computed

The interesting sentence in the 2013 Urbit thread is not about the galaxy map. It is about what a specification is for. Nock, the poster says, can specify not what a computer computes, but what it has computed, if the computation terminates. Real systems interrupt long computations, so they compute a subset of that specification, and the subset is strict. The same thread, years later, has a reader who wanted the underlying idea without the rest of the costume: deterministic computing, so that a result is portable and replicable, and so that everything which is not deterministic (mostly input and output) has to be named as such.

**Source:** urbit, 2013-09-24, [6441181](https://news.ycombinator.com/item?id=6441181), on [6438320](https://news.ycombinator.com/item?id=6438320). ianbicking, 2021-05-24, [27270504](https://news.ycombinator.com/item?id=27270504), on [27268462](https://news.ycombinator.com/item?id=27268462).

> There's a very important point in that Nock can specify not what a computer computes - but what it has computed, if it terminates. In general, practical systems have to interrupt long-running computations, so they must always compute some subset of that definition. But it can be, and is, a strict subset. I find this a meaningful and accurate statement.

> Deterministic computing seems really interesting. It gives you something that is reliable and portable and replicable. It means you have to be very clear about everything that isn't deterministic, mostly I/O, and that's worth being clear about. I find determinism the more interesting part of pure functional programming, but I don't think you need a functional language to have deterministic computation.

**Why it did not happen then.** The specification was welded to a social design most of the thread is actually about, and the social design ate the specification in every later discussion. A frozen semantics of completed computation, with accelerators that must match it, is a compiler problem. It did not get a compiler audience. It got an argument about the author.

**What changed.** The axioms are small. A swarm can re-implement a finite fragment and a set of accelerators, and diff them, without taking the rest of the system. Interruptible computation as a checked subset is a property a proof assistant can state: the partial result is a prefix of the total result, or it is not.

**A real crack.** A frozen evaluator for a small combinator language, and three jets that claim to compute the same functions faster. For every test input that terminates, the jet's value equals the evaluator's value. For every test input that is interrupted at a stated fuel, the partial value is a prefix of the finished value, and a jet that returns a finished-looking value early fails. Two hosts run the same input and the hashes match. An accelerator that is faster and wrong fails. The object is the diff. The costume is not in the build.

**What it opens.** A jet discipline for any later stack that wants a slow spec and a fast path: the GPU kernel, the hand-written elliptic curve, the reversible rule. Speed is allowed. Disagreement is a bug with a counterexample. Deterministic replay becomes a property you can point at, which is also what a delay-tolerant log wants from the programs written into it.

### 31. Nuprl's move: types that classify a computation which is already running

There are two ways to put types on a program. In one, the type and the term are born together, and a term that the type system cannot love does not exist. In the other, the computation is already there, with its own operational behavior, and a type is a classification you add, including of computations that do not terminate. Jon Sterling, in 2014, says he wants the second, and he names the system that could already give a type to a partial computation: Nuprl. He would rather say "classify" than "constrain." The proof-theoretic tradition, he says, has a harder time claiming it is constraining anything, because in that tradition the computation is often being inferred rather than described.

**Source:** jonsterling, 2014-11-07, [8570554](https://news.ycombinator.com/item?id=8570554), on [8562358](https://news.ycombinator.com/item?id=8562358).

> There are two lenses through which you can looked at typed computation, intrinsic and extrinsic. From the extrinsic perspective (which I actually prefer for semantical reasons), you are classifying the terms of a computation system which are already endowed with an operational semantics; in this sense, you are constraining computation. But I prefer to use the term "classify" rather than "constrain"; in systems built on this kind of theory, like Nuprl, for instance, you can give a type to any kind of computation you want, even the kinds that are typically ruled out in type theory (such as partiality). The intrinsic perspective is where the computations and the types are inextricably linked. This is the proof-theoretic, gentzen-style way to look at it.

**Why it did not happen then.** The intrinsic tradition won the tools people actually use. A partial program is a program the type checker rejects, or a program you hide behind an escape. Nuprl and the realizability line remained a thing a few people could work in. The comment is a 2014 request for a lens. The lens did not become a daily assistant.

**What changed.** The workshop runs assistants on both sides of the fence Sterling names, and a swarm can build a small calculus where the operational semantics is first and the types are predicates checked after the fact. Partiality is the test case he names. It should be expressible, and the type should say it is partial, and the term should still step.

**A real crack.** One calculus with a stepper. Terms run with no type at all. A type is a predicate on terms and behaviors, checked by a kernel, and it may be attached later. The corpus contains a partial term. The extrinsic checker accepts it and reports partiality. A checker that refuses to run the term because it is partial fails the corpus. A type that changes how many steps the term takes fails, because classification is not allowed to be an optimization that alters the steps. The object is the stepper, the predicates, and the corpus. The log says which lens you are in.

**What it opens.** A way to put types on programs that already exist and already run: a binary, a game, a kernel, a foreign runtime. The type is a theory about the running thing. Midori's three safeties can be predicates in this sense rather than a new language the world must switch to. And realizability stops being a chapter and becomes the way the assistant looks at code.

### 32. Phenotropic software, the toy model Dennett said had to be cleaned up

Jaron Lanier's phenotropic programming is the proposal that one module should connect to another the way a body connects to a messy room: by sensing and acting, not by agreeing on a schema in advance. On HN the idea shows up rarely, and when it does the sharpest reply quotes Daniel Dennett. Dennett says Lanier is doing the thing Lanier mocks early AI for: falling for a toy model that might scale and might not. The interesting ideas are in there. Putting them in marching order, Dennett says, is Lanier's job, and until that happens there is nothing to reply to. A later comment states the same idea from the other side and calls it OOP taken to the extreme: objects that can only sense and act, in a virtual world built like the real one.

**Source:** theamk, 2022-01-14, [29930041](https://news.ycombinator.com/item?id=29930041), on [29929789](https://news.ycombinator.com/item?id=29929789), quoting Lanier and Dennett. rileyphone, 2022-02-10, [30288076](https://news.ycombinator.com/item?id=30288076), on [30269161](https://news.ycombinator.com/item?id=30269161).

> When one module connects to another, it would use the same techniques a biomimetic robot would use to get around in the messy, unpredictable physical world.

> he's doing exactly the thing he chastises the early AI community for doing: getting starry-eyed about a toy model that might—might—scale up and might not. There are a few interesting ideas in his ramblings, but it's his job to clean them up and present them in some sort of proper marching order, not ours. Until he does this, there's nothing to reply to.

> Jaron Lanier, a pioneer of VR, has a concept of "phenotropic programming" which is almost like OOP taken to the extreme - objects can only sense and act on each other in a virtual world akin to the real one.

**Why it did not happen then.** The essay is a stance. A module API is a schema, and every working system picked the schema, because the schema has a type checker and the stance does not. Dennett's objection is the whole story of the decade after: nobody was obliged to reply, and so nobody built the marching order.

**What changed.** A swarm can build the marching order Dennett asked for, as tests, which is a form of reply that does not require the author. Sensors, noise, and a task are things a simulator already knows how to host. The question of whether the toy scales is an experimental question with a battery.

**A real crack.** Two modules. No shared symbolic protocol. A channel that is a sensor: values plus noise plus delay. A frozen battery of tasks the pair can do (hand an object across, agree on a count, recover when one module is replaced by a near-variant). The checker scores the battery. A third build, which cheats with a shared schema and a perfect channel, is the control, and it must be labeled as the control. If the sensing pair cannot beat a stated floor on the battery, the toy did not scale, and that result is the result Dennett left room for. The object is the battery and the two builds. An essay is not a score.

**What it opens.** A way to connect a game physics to a program without a plugin API: the program looks at the world. Claytronics, where modules are matter, becomes a special case. And a standard for the next manifesto about programming: marching order means a battery, and "might scale" is a number the battery returns.

### 33. Friends of Privacy, the other science-fiction privacy design

Gevulot hides a fact behind a key. Friends of Privacy, in Vinge's *Rainbows End*, does the opposite: a charity drowns you in doubles. Someone who pulls your name gets a pile of hits, each one indistinguishable from you, each one full of lies, so the true record cannot be picked out of the fabricated crowd. A 2017 comment puts the two designs side by side as the remedies science fiction had actually worked out, and notes that the book does not pretend the enforcement is innocent. Gevulot needs a ban on machines that will not obey. Friends of Privacy needs a factory of convincing lives.

**Source:** bshanks, 2017-02-05, [13574739](https://news.ycombinator.com/item?id=13574739), on [13568394](https://news.ycombinator.com/item?id=13568394).

> Two remedies I've heard about in science fiction are: 1) "Gevulot" in the book Quantum Thief. There are laws that allow you to control the spread of information about you. Digital technology without the 'DRM' that enforces these laws is banned (and yes, the book does explore the obvious problems with this). 2) "Friends of Privacy" in the book Rainbow's End. A charitable organization creates a zillion fake identities with your name so that someone getting a credit report for you, looking for you on Facebook, etc, gets a lot of hits, all indistinguishable from you, and all filled with lies.

**Why it did not happen then.** Generating a convincing false life, at the scale of every query, is a labour of fiction and of records. The 2017 internet had spam, and spam is a clumsy cousin: it does not know your name's real attributes well enough to sit beside them indistinguishably, and it is not on your side. The design needs an ally who holds the true record and the lies in the same hand, and who can prove to you which is which without proving it to the querier. That ally was not built. The comment links notes and moves on.

**What changed.** A capability log can hold the true grant, and a generator can mint the lies. A succinct proof can show you, the subject, that the true record is in the pile, without showing the querier which entry it is. The workshop already has threshold signatures and aggregation. The missing object is the pile, with a test for indistinguishability that is not a vibe.

**A real crack.** A querier, a subject, and a charity. The charity returns N records. One is true. A distinguisher that sees what the querier sees does no better than chance, measured on a frozen battery of query types (a credit pull, a face, a friend's list). The subject, holding a grant, can point at the true record and a checker confirms it. A build that hides the truth by deleting it, rather than by drowning it, fails, because the subject must still be able to find it. The object is the pile, the two views, and the distinguisher's score. It is a privacy mechanism whose success is a statistical test.

**What it opens.** Gevulot and this as the two poles, key and crowd, both machine-checked. A game of intelligence analysis where the analyst is the distinguisher and the score is public. And a use of synthetic people that has a success condition other than "fool a human," which is the condition that has rotted every other use.

### 34. The system that can implement itself, which the web cannot

A layered platform lets you fall through. You use the text renderer until it fails you, and then you use the calls the text renderer itself uses, and you lose little, because those calls are the same ones. Mike Hearn's 2023 list of concrete complaints about the web starts with the absence of that fall. You cannot implement a web browser in web technology. When you hit the platform's limit you are done. The historical counterexample sitting in the same thread, in Don Hopkins's long note, is NeWS: a window system in PostScript, where the system that draws the windows is the language you can write the windows in. The web's success and that property came apart.

**Source:** mike_hearn, 2023-01-09, [34308841](https://news.ycombinator.com/item?id=34308841), on [34304655](https://news.ycombinator.com/item?id=34304655).

> Not layered in any meaningful way. Seen another way: you can't implement a web browser using web tech. This matters because a typical way to write apps outside the web is to pick an opinionated high level platform that you think will do what you want, but if it turns out at some point to not quite work in one part of your app you can drop down to a lower level. You can use the operating system's text rendering but you don't have to, and if you don't for some reason you won't really lose much performance because you can use the same lower level APIs that the OS's own text rendering library uses.

**Why it did not happen then.** The web won as a document system and accreted an application system without ever acquiring a floor you can stand on under the document. Rebuilding a browser in the browser is a joke people tell, not a milestone anyone scheduled. NeWS lost the market to things that were easier to ship and harder to re-enter. The property "the system is written in the language it offers" survived in Smalltalk images and almost nowhere else that people ship to strangers.

**What changed.** Frank (find 22) is the same demand from Kay's side. A swarm can take a tiny rendering surface and require the renderer to be a program in the system, then require a browser-shaped thing (a page, a link, a script) to be built out of that renderer. The test Hearn states is binary. Either the page-viewer is a program the system ran, or it is a host program the system called.

**A real crack.** A small display server in a language, and a document viewer written only in that language. The viewer can show a page, follow a link, and run a script that draws. The build log shows the viewer linked against the display server's own drawing words and against nothing lower. A version that shells out to a host toolkit fails the log. A script that draws a widget the viewer itself uses, and is then used by the viewer, passes. The object is the viewer whose source is inside the system. "SOL," in Hearn's later wording for hitting the wall, is a test failure with a name.

**What it opens.** An application platform where the escape hatch is more of the same language, all the way down. NeWS's bet, rerun with a checker. And a way to talk about browsers that is not a taste argument: can the system host its own viewer, yes or no.

### 35. One object, mapped onto many machines

The ordinary picture of a network program is many objects sending messages. Alan Kay's picture, as a commenter reconstructed it from the 1997 OOPSLA talk, is meaner. One object in the software internet maps onto several computers, doing parallel work or partitioned work, and the object itself carries the semantics of that mapping. The commenter tried it in Squeak. It worked, as far as it went. He stopped because the thing he got back still had to be made as beautiful as the thing he had started with, and that was more work, and he knew it.

**Source:** mmiller, 2017-09-19, [15289568](https://news.ycombinator.com/item?id=15289568), on [15261691](https://news.ycombinator.com/item?id=15261691). The proposal he is answering, quoted in the same comment:

> The more interesting/optimized ways to map this would be where a single object in the software internet somehow maps to multiple computers, either doing parallel computation or partitioned computation on each. I feel the semantics of mapping the object onto a physical computer would have to be encoded in the object itself.

> Inspired by what he said there, I tried a little experiment in Squeak, which worked, as far as it went.

**Why it did not happen then.** Distributed objects became CORBA and then became a warning. The experiment that would have kept the object singular, and put the partition inside it, was one person's Squeak sketch. It worked as far as it went, which is the sentence people use when a sketch shows a behavior and does not become a system. Making the result beautiful enough to keep was the rest of a career, and the career went elsewhere.

**What changed.** A swarm can do the unglamorous half: many partitions, a stated mapping, a check that the one object's observable history is the same no matter which machines ran which parts. The beauty he postponed can be a battery of interactions that still feel like one object, measured by the trace and not by a screenshot.

**A real crack.** One object, three machines, a mapping the object holds. A script of messages. The checker records the object's observable trace. A second run shuffles which machine holds which part. The traces match. A run that exposes the partition (a client has to know which machine to call) fails. A run that only works when all three parts share a memory fails. The object is the trace equality. "As far as it went" becomes a line in the log: which scripts pass, which still require the beauty he did not finish.

**What it opens.** Opal's single address space and Barrelfish's many kernels as placements of one object rather than as rival religions. A game object that is a world, partitioned, still one object to the player. And a standard for the next distributed-object system: if the client can see the partition, the object was never one object.

### 36. Phantom OS, the machine with no files, and the ratchet that comes with it

Phantom's pitch, restated by someone who had read it carefully, is that a file is a lie you tell because the process is going to die. In Phantom a file is an object you already have a reference to. You call methods. The state is there. The desktop and the icons are still there for the person. The developer does not open, write, and close. The 2022 thread, coming back to the same idea, has the dream in one comment (never think about storage again) and the bill in another. A bug that corrupts state cannot be fixed by rebooting. Unintended state becomes permanent. The upgrade path gets so narrow that the only way forward is to damage the image on purpose. That comment calls this the ratchet.

**Source:** theamk, 2019-04-18, [19688365](https://news.ycombinator.com/item?id=19688365), on [19672610](https://news.ycombinator.com/item?id=19672610). vanviegen, 2022-03-26, [30810446](https://news.ycombinator.com/item?id=30810446), on [30807668](https://news.ycombinator.com/item?id=30807668). kstenerud, [30284277](https://news.ycombinator.com/item?id=30284277), on [30283864](https://news.ycombinator.com/item?id=30283864).

> Phantom doesn't have files. Well, there are no files in the sense that a developer opens a file handle, writes to it, and closes the file handle. From the user's perspective, things still look familiar – a desktop, directories, and file icons. But a file in Phantom is simply an object whose state is persisted. You don't have to explicitly open it. As long as your program has some kind of reference to that object, all you need to do is call methods on it, and the data is there as you would expect.

> Imagine building an application and never having to worry about storage. Just instantiate and reference objects and you're set.

> This kind of system will suffer from the ratchet problem. A single bug that negatively impacts state is no longer fixable by rebooting. Instead, you have to format/reinstall. Unintended state becomes permanent, and upgrade paths constrained to the point where you must do intentional damage.

**Why it did not happen then.** The dream is the sentence everyone quotes. The ratchet is the sentence that explains the empty directory where a user base would be. An image that cannot forget is an image one bad assignment away from a reinstall, and a reinstall is the reboot you claimed to have abolished, only ruder. Phantom stayed a research OS. Orthogonal persistence (find 26) is the language-shaped cousin, and it hit the same wall.

**What changed.** The ratchet can be made into the test suite instead of the postmortem. Immutable structure and versioning are the mitigations vanviegen names in the same comment. A swarm can build the image and then try to hurt it, on purpose, the way kstenerud says a bug will.

**A real crack.** An image with no files, only objects. A suite of harms: a `customers = []` that should not destroy history, a bad upgrade, a crash mid-method. The checker demands that each harm is undoable to a named prior version without a reinstall, and that a clean run's objects are still reachable after a kill. A system that survives only by snapshotting a disk image and calling it Phantom fails, because the developer-facing API in the passing run has no open/write/close. The object is the image that can be wounded and still answer. The ratchet is a failing test, not a vibe.

**What it opens.** Smalltalk images, KeyKOS checkpoints, and EROS persistence as one suite with one enemy, named. A game world that is the save file, because there is no other file. And a discipline for every "just persist the heap" proposal: write down the ratchet first, and do not ship the dream without a test that breaks it.

### 37. Realtalk, where a dog and a house meet because they are on the same table

Dynamicland's public language has been called grandiose often enough that the insult is not the find. The find is in a 2024 comment that finally says the mechanism. You cannot take a cat from one program and a dog from another and have them interact, and that is why software grows APIs. Realtalk's move is to split the dog. One program claims "I am a dog." Another wishes that a bark play when a dog is near a house. The wish and the claim meet because both are in the room, not because either imported the other. A person who spent time in the Oakland space says the same thing from the floor: Realtalk adds a physical layer, and behavior can be determined by where the paper is, and a simulator on a canvas would be easier than the cameras and would miss the point of the layer.

**Source:** jf, 2024-09-05, [41452752](https://news.ycombinator.com/item?id=41452752), on [41448022](https://news.ycombinator.com/item?id=41448022). thatguymike, [41451072](https://news.ycombinator.com/item?id=41451072).

> The key for me was understanding the "wish" and "claim" concepts in Realtalk.

> I think of Realtalk as adding another layer to programs, the Physical Layer. Program behavior can be determined and controlled by physical layout as well as code.

**Why it did not happen then.** The room in Oakland was the computer, and the room does not replicate. People asked for the source and got reasons. A comment the same week lists the reasons and does not buy them. Whether the reasons were good is not the obstacle that matters here. The obstacle is that a wish/claim semantics you can only learn by standing in one building is a semantics almost nobody can test. The building is not a distribution channel.

**What changed.** The comment already states the semantics without the building: claim, wish, and a space in which proximity is a fact. A swarm can host that semantics in a simulator and keep the physical layer as a second backend with the same trace. The canvas the visitor said would be easier becomes the reference, and the room becomes a backend that has to match it.

**A real crack.** A table of pages. Each page is a program that claims and wishes. Proximity is a geometry. The dog page and the house page have no import relationship. When the geometry says they are near, the bark wish fires. When they are far, it does not. A checker records the event trace. Moving the pages and moving the simulated coordinates must produce the same trace. A build that implements the bark by one program calling the other fails. The object is the trace. The room is optional. The semantics are not.

**What it opens.** A module system whose linker is a place. Phenotropic sensing (find 32) gets a concrete syntax: wishes and claims. And a test for every "communal computer" pitch: write down the wish and the claim, run them apart from the rhetoric, and see if a bark still happens.

### 38. Ultima Ratio Regum, the world that is boring without a history

Procedural generation that only rolls a map produces a place nobody can care about by Thursday. A 2026 comment says the missing half is time. You need a breadth of rules, and then you need a simulation of history over that breadth, and the history is as important as the rules. Ultima Ratio Regum is the example named: a place needs a history. The same comment refuses the usual escape. The boredom of a vast generated world is not a shortage of variety. It is what happens to a person after the novel becomes background. More parameters will not fix a life.

**Source:** ux266478, 2026-08-17, [49332743](https://news.ycombinator.com/item?id=49332743), on [49278577](https://news.ycombinator.com/item?id=49278577).

> You can do really complex and interesting stuff with procedural generation, even at-scale. You need a large breadth of well-designed rules, and then you need temporal simulation over that breadth. That simulated history is just as important as having a lot of high quality rules when you want to create a living, breathing world. Ultima Ratio Regum is an example of how important this time aspect really is, that a place needs to have a history.

**Why it did not happen then.** A history is a second game under the map, and it has to be consistent: the religion, the law, the pictures on the wall, the war that ruined the road. One person has been building Ultima Ratio Regum for years, in public, which is the existence proof that the idea is a life and not a feature. A swarm was not available to be the other lives. The comment's second half, that even a perfect world goes rote, was not something a generator author could put in a patch.

**What changed.** A swarm can run the history. Bit-stable reseeding is a property a checker understands. The boredom claim can be left as a human fact and not fake-solved. The object is the coherence of the history, which is checkable, separate from whether a person is still delighted on day ninety, which is not.

**A real crack.** A culture generator with a seed. Law, religion, material culture, and a ruin must cohere: a rite names a god the religion file contains, a ruin names a war the history file contains, a picture's motifs are motifs the culture's rules allow. Reseeding is bit-stable. A lesion that deletes the history and leaves the map fails a battery of questions a frozen traveler asks ("why is this here"). A generator that answers in fresh prose without citing the history fails. The object is the seed, the files, and the question battery. Delight is not in the score.

**What it opens.** Dwarf Fortress's myths, a drama manager's backstory, and a Primer's childhood as histories a checker can ask questions of. A galaxy you can land on whose answers were decided before you arrived, and still decided the same way next time.

### 39. The worm, whose wiring diagram was not a mind

*C. elegans* has 302 neurons and a connectome that was finished early, and for years that was supposed to be the easy whole-brain emulation. A 2012 comment states the score without romance: despite the complete connectome, success at simulating the whole worm had been limited. A decade later a founder of OpenWorm reports an emulation that drove robots, and the first bug: the connectome is highly recurrent, so activation messages arrive faster than the neuron-programs can eat them. He also reports the check that mattered, ablation, where damaging the emulation and damaging the animal agree in the behavior you can see. In the same thread another commenter says why the connectome was never going to be sufficient. A biological neuron is a cell with its own memory. A virtual neuron is a parameter. A worm of 302 cells might be billions of those parameters. We do not know. He says he will stop laughing at mind-uploading when both the understanding and the model exist, and the sentence is the demand.

**Source:** joeyo, 2012-07-06, [4210041](https://news.ycombinator.com/item?id=4210041), on [4207689](https://news.ycombinator.com/item?id=4207689). tgbusbice, 2023-07-14, [36731156](https://news.ycombinator.com/item?id=36731156), on [36628258](https://news.ycombinator.com/item?id=36628258). api, [36631549](https://news.ycombinator.com/item?id=36631549).

> C. elegans (a type of nematode) is even simpler, with exactly 302 neurons and ~15k synapses. But despite having the complete connectome, there has to date been only limited success at simulating the whole worm.

> There was a number of issues I ran into and probably #1 is the fact that connectomes are highly recurrent which in my experiment lead to what I called UDP stacking; i.e. the activations (UDP messages) come in faster than the program can process them. ... Ablation tests demonstrated how the emulated nervous system is congruent to the biological nervous system through observable behaviors of both.

> A virtual "neuron" by contrast is a very simple mathematical abstraction. It's vastly less computational complexity than a biological neuron. A connectome is only a very coarse grained map of how neurons relate, not a complete "neural network" layout. Not even close.

**Why it did not happen then.** The connectome was treated as the wiring of a computer, and the computer was assumed to be the map. The 2012 comment is the decade's result. The founder's later emulation got behaviors and a congestion bug, which is what you get when the messages are the model and the messages do not fit. Scaling the claim up to a fly, or to a person, inherited the unsolved gap between a synapse list and a cell.

**What changed.** A fly connectome of 165,122 neurons now drives a simulated body in this workshop. The worm is the smaller animal with the longer argument, and the argument has a check the fly work can borrow honestly: ablation. Congruence means the damaged emulation and the damaged animal do the same named behaviors. A parameter-neuron that cannot host the cell's memory is the gap api names, and it can be a failing test rather than a philosophical aside.

**A real crack.** A worm model whose only accepted score is an ablation battery: for each published lesion, the behavior changes in the way the paper says, and a lesion that should not matter does not matter. A connectome-only model that fails the battery is reported as failing, which is the 2012 result made mechanical. A model that adds state inside the neuron has to say what state, and the ablation battery is still the judge. Mind-uploading is not the object. The object is a score on a worm. The laugh api describes stops only if that score is real.

**What it opens.** A standard for every later connectome, including the fly's: the diagram is not the result, the lesion is. UDP stacking as a named failure mode of message-passing neurons, which Barrelfish's litmus would also recognize. And a size of "we don't know how many parameters a cell is" that a research programme can try to shrink with a number.

### 40. Newton and Clean Slate, the reinventions that did not move the planet

Michael Levin was paid to reinvent computing twice. Once at Apple, on the Newton. Once with Peter Neumann, on Clean Slate. Both projects set out to rethink the machine from the ground up. The Newton failed in the way that makes a punchline, and the punchline hides the ways it worked. Clean Slate became CHERI, and CHERI has not taken the world by storm either. His conclusion is not that the attempts were naive. It is a scale fact. The installed computing ecosystem is planetary. A small group with a coherent vision cannot move a planet. A group large enough to move a planet cannot keep a coherent vision. He still thinks the pipe dreams are worth investing in, because they sometimes invent things that later look ordinary.

**Source:** mikelevins, 2020-09-15, [24480117](https://news.ycombinator.com/item?id=24480117), on [24468704](https://news.ycombinator.com/item?id=24468704).

> So I've actually been paid to work on two projects of this kind: Apple's Newton, and Peter Neumann's Clean Slate project. In both cases, for different reasons, and in different contexts, the projects set out to reinvent computing from the ground up. The Newton failed in ways that make it a punchline, but the punchline obscures useful things about how it succeeded and how it failed. Clean Slate seems to have morphed into another research program called CHERI, but it hasn't taken the world by storm, either. Both projects embodied some fairly radical rethinking of how computing should work. ... On the one hand, the fate of these projects is most likely the fate of any similar attempt to reinvent computing. The scale of the existing computing ecosystem is planetary. No small group of visionaries can exert the force needed to move the planet, and no group big enough to move the planet can be cohesive enough to embody a coherent vision. On the other hand, I think it's worthwhile to invest in pipe dreams like these.

**Why it did not happen then.** He says why. The planet is the obstacle, and it is not a missing theorem. CHERI's fate, as he tells it, is the research-program fate: real, serious, not the weather. The Newton's fate is the punchline fate, which is worse, because a punchline ends the conversation before the autopsy.

**What changed.** A swarm is a small group with a coherent vision and no need to move the planet. Levin's last sentence is the brief. The investment is the pipe dream itself, judged by whether it invented a thing, not by whether Apple shipped it. The Newton's real successes and real failures can be tests. CHERI's move to capabilities can be a neighbor of the capability finds already in this catalogue, without pretending to be a product launch.

**A real crack.** One artifact that is a document, a language, and a persistence story, which is the shape the Newton was reaching for and the shape Clean Slate's "from the ground up" named. The negative tests are the punchline's content, written down as behaviors the artifact must not have (a handwriting model that fails the published failure cases, a sync story that loses the note). The positive tests are the behaviors he says the punchline obscured, also written down. The checker is that list. Conquering the world is not in the list. A pipe dream that does not say which of its behaviors are the invention fails, because that was the whole excuse for trying.

**What it opens.** Permission, stated by someone who was there twice, to attempt a ground-up system whose success is an invention on a bench. Oberon, Frank, Opal, and Phantom as further pipe dreams under the same rule: write the punchline in advance, as tests, and do not wait for the planet.

### 41. AIXI, the theory of intelligence that cannot be run

In 2007, under an Ask HN about what a general intelligence even is, a commenter points at the one answer that had been written as mathematics. Marcus Hutter's AIXI defines a universal agent from Solomonoff induction. The comment then says the thing that makes it a find and not a citation. AIXI is incomputable. The version bounded in time and space, AIXItl, is still impractical. The same comment agrees we do not know how intelligence should be embodied, which is the question the thread started with. A theory of the best possible agent that you cannot run is a strange object. It has been strange since that comment, and the comment is still the size of the result.

**Source:** jey, 2007-06-04, [26276](https://news.ycombinator.com/item?id=26276), on [26116](https://news.ycombinator.com/item?id=26116).

> Shane Legg and Marcus Hutter of IDSIA did some recent work on a metric for machine intelligence. Marcus Hutter's PhD thesis produced a theory of "Universal Artificial Intelligence" called "AIXI" based on Solomonoff induction. Sadly, AIXI is incomputable, and the time and space bounded version "AIXItl" is still impractical.

**Why it did not happen then.** An incomputable definition cannot be a program. The practical version was already, in 2007, admitted to be impractical. What remained was a paper and a gentle introduction. People who wanted an agent built something else. People who wanted the definition stayed few, because a definition you cannot step does not debug.

**What changed.** A swarm can approximate on purpose, in a tiny world, and measure the distance to the definition instead of claiming the definition. A proof assistant can hold the definition for a finite class of environments where the sums are finite, and a program can be checked against that finite case. The 2007 sentence ("still impractical") becomes a number: how large an environment can be stepped before the bound gives up.

**A real crack.** A finite grid world with a known optimal policy. A finite AIXI-style agent, every sum explicit, no infinite mixture swept under a library call. The checker compares its actions to the optimal policy on that world. A second, larger world is the one where the implementation refuses, and the refusal is a passing result if it refuses by the stated bound and a failing result if it guesses. An agent that plays well by being a script, with the sums deleted, fails. The object is the finite agent, the refusal, and the log. It will not be a mind. It will be the first environment where the 2007 adjective "impractical" has a size.

**What it opens.** A scale that later "universal" agents have to mark themselves on. Eurisko's heuristics and a Primer's competencies are the opposite end, all embodiment and no optimality proof. A workshop that has both can say which game it is playing. And Solomonoff induction stops being a name in a slide and becomes a program that either finishes or honestly does not.

### 42. Indistinguishability obfuscation, a circuit no better than the worst

Indistinguishability obfuscation was sold, around the time a construction finally appeared, as a crown jewel of cryptography: take a program and emit a program no adversary can understand better than they could understand any other program of that size computing the same function. The comment on HN that should be taped to the jewel is the correction. iO gives you a circuit as hard to reverse as the hardest same-size circuit for that function. It does not tell you that the hardest circuit is hard. A function that is easy stays easy. The jewel is a reduction to "whatever the best implementation already was," and the best implementation might be glass.

**Source:** MauranKilom, 2020-11-10, [25048418](https://news.ycombinator.com/item?id=25048418), on [25046738](https://news.ycombinator.com/item?id=25046738), quoting the explanation at [25048220](https://news.ycombinator.com/item?id=25048220).

> iO gives you a circuit that is as hard to reverse engineer as the hardest circuit of a given size that computes the same function, but it doesn't give you a guarantee on how hard that actually is

**Why it did not happen then.** The constructions were galactic. A polynomial of a degree nobody will run is a proof, not a program. The comment is from a reader who had to push back on the popular telling, which means the popular telling had already outrun the definition. Nobody sat down to exhibit, for one small function, the circuit iO would be no worse than, and the circuit you actually get, and the gap.

**What changed.** A workshop that has lived in succinct proofs can afford a candidate that is ridiculous, as long as the ridiculousness is measured. The comment's sentence is a spec. The spec does not require the candidate to be practical. It requires the candidate to be compared to the best same-size circuit, and the comparison to be a cost a machine checks.

**A real crack.** One function family, small. A best-known circuit, with a size. An obfuscator, allowed to be absurdly slow, that emits a circuit. A checker confirms the emitted circuit matches the function on a test vector suite, confirms the size bound the paper claims, and reports the ratio of that size to the best-known circuit. A build that emits a circuit which fails a test vector fails. A build that hides the ratio fails. Galactic constants are allowed and must be printed. The object is the circuit, the vectors, and the ratio. "Crown jewel" is not a number. The ratio is.

**What it opens.** A place in this workshop's proof stack for the thing that is not a SNARK and not a signature: a program you can hand someone whose only promised property is "no easier than the best." Friends of Privacy's indistinguishable records are a cousin with a different judge. And a habit of printing the constant, which every later galactic crypto claim in the archive can be held to.

### 43. Cybersyn, the telex economy that a coup ended and a model never replaced

Stafford Beer's Project Cybersyn was a control room and a network of telexes, built in Chile in 1971–73 so that production figures could reach workers and the government at the speed of a day rather than the speed of a ministry. The software was Cyberstryde. The theory under it was Ashby's law of requisite variety, via Beer's viable-system model: a regulator has to be as various as the thing it regulates. On HN the project appears as a pointer. One comment cites Ashby and then Beer and then the control room. Another, years later, notes a successor effort, ALBAstryde, named for that software, still being developed. The original was not refuted. It was interrupted. The model of a factory network under telex latency was never left behind as an executable object a later person could break.

**Source:** sanxiyn, 2012-10-22, [4683396](https://news.ycombinator.com/item?id=4683396), on [4682951](https://news.ycombinator.com/item?id=4682951). draggnar, 2011-08-09, [2862575](https://news.ycombinator.com/item?id=2862575), on [2861825](https://news.ycombinator.com/item?id=2861825).

> Cyberstryde, which was the software behind Cybersyn, the cybernetic network which was set up under Salvador Allende in Chile 1971-73 to make information about industrial production instantly available to workers and government.

> one interesting perspective on complexity is that of Ashby and his law of requisite variery. this work was later manifested in the work of stafford beer creating a control center in chile during the 70s.

**Why it did not happen then.** The government that commissioned it fell. The room became a photograph. Requisite variety is a sentence that sounds like a law and is rarely a program. A telex latency and a factory's variety are numbers, and the numbers were not put where a machine could say the regulator was too small. Successors stayed in the same rhetorical register as the original posters.

**What changed.** A swarm can build the toy economy the photograph cannot settle. Latency is a parameter. Variety is a count of states a factory can be in and a count of responses a regulator can issue. Ashby's inequality is then a check, not a citation. The historical episode (a strike, a delay, a ministry that sees yesterday's numbers) can be a scenario with an expected outcome the model either hits or misses, and a miss is a bug in the model or a fact about the theory, written down as which.

**A real crack.** A network of factories, a telex delay, a regulator. Each factory has a state space. The regulator's repertoire is a set of messages. The checker fails a day on which some factory's disturbance has no matching response within the delay, and it fails a regulator that "succeeds" by reading state with no delay. A scenario file for a strike: production falls, messages pile up, the control room's picture lags. The model produces a lag the scenario names, or the run is red. The object is the network and the red days. It does not propose a planned economy. It makes Beer's diagram refuse a run.

**What it opens.** Glushkov's pricing network and Kantorovich's allocations as further scenarios in the same harness, where the argument is a trace. A game of government whose only UI is a delayed dashboard, which is also a game about every distributed system that thinks it has a global view. Requisite variety as a type error.

### 44. Inform 7, English that is supposed to be the physics

Inform 7 is a language for interactive fiction whose syntax is English on purpose. A room is a sentence. A supporter is a sentence. An action is a sentence. The 2009 and 2010 comments that recommend it are not joking about that. One pastes a working room, an undercroft, a man called Brian, a potted plant, and says the text between the dashes is the program. Another says it uses almost entirely natural English, and offers the barrel, the shears, and an action of frowning as the look of the code. The ambition under the friendliness is enormous. The laws of a world are whatever the English successfully asserts, and the parser is the compiler of those laws. Almost every other programming language declined this, and Inform accepted it for one genre and then sat there.

**Source:** dflock, 2009-06-22, [669511](https://news.ycombinator.com/item?id=669511), on [669167](https://news.ycombinator.com/item?id=669167). lazugod, 2010-03-10, [1180471](https://news.ycombinator.com/item?id=1180471), on [1179154](https://news.ycombinator.com/item?id=1179154).

> Inform is a really nice little rules based language to much about in. For example, this exact text here, between the dashes: "Biosciences" by "Duncan Lock" Part 1 - The Undercroft The Undercroft is a room. "The bustling undercroft is full of undergraduate students, some milling around chatting and some going off to classes in other parts of the building." In the undercroft is a man called Brian. In the undercroft is a potted plant.

> It's designed for writing text adventures like the Zork series, but unlike almost every other programming language, it uses almost entirely natural English syntax.

**Why it did not happen then.** Natural-language programming has a long graveyard, and Inform survived by aiming at one game form and by having a compiler that actually accepted the sentences. It did not become the physics of anything outside that form. A social drama, a factory, a primer's lesson, a culture's history, are all rule systems someone might want to write as assertions. They were written as code, or not written. Inform stayed a tool for a community of authors, which is a success, and the wider claim ("English is the language the world is authored in") stayed a demo.

**What changed.** A swarm can author a large rule set and a larger battery of transcripts. The question is no longer whether a sentence can create a room. The question is whether a body of assertions has consequences the author did not notice, and whether those consequences are the ones a checker expected. That is a job for a lot of patient scene-writing, which is the labour Inform's community did by hand for one genre.

**A real crack.** A world in Inform's sense: rooms, kinds, actions, relations, written as assertions. A battery of transcripts, frozen. The compiler either produces those transcripts from those assertions or the build is red. A second battery is the one the author hopes are impossible ("Brian is in two rooms," "the plant is a man"). Those must be rejected with a citation of the assertion they contradict. A transcript that only passes because the tester paraphrased it fails. The object is the assertion file and the two batteries. Naturalness is not the score. Consequence is.

**What it opens.** Erasmatron's verbs, Ultima Ratio Regum's history, and Cyc's baby-knowledge as assertion files in one harness. A social physics you can read aloud. And a measured answer to a fifty-year claim: English can be a programming language where the test is a transcript, and here is the size at which the transcripts still hold.

### 45. Metacat, the analogy engine that stayed under the priority stack

Hofstadter's Copycat makes analogies in a tiny letter-domain, and people who have run it remember it as one of the few AI programs that feels like it is doing the thing the name says. Metacat, Jim Marshall's evolution of it, watches itself make those analogies. A commenter who loves the book says he wants FARGonaut implementations around, and that he has run a Python Copycat. Another says he has long wanted to reimplement Metacat in JavaScript so a person could play with it on the web, and that he does not think it will ever reach the top of his priority stack. That sentence is the whole history of the project after the thesis. The work is real. The queue is longer.

**Source:** ScottBurson, 2018-02-04, [16305102](https://news.ycombinator.com/item?id=16305102), on [16299804](https://news.ycombinator.com/item?id=16299804). lucastx, 2017-03-30, [13998412](https://news.ycombinator.com/item?id=13998412), on [13995609](https://news.ycombinator.com/item?id=13995609).

> I've long had an urge to reimplement Metacat in JavaScript, so that people could play with it over the Web (Metacat, by Jim Marshall, is an evolution of Mitchell's Copycat). But as much fun as this would be, I'm not sure it will ever make it to the top of my priority stack.

> I'd also like to see FARGonauts / Center for Research on Concepts and Cognition style software implementations around.

**Why it did not happen then.** The domain is small and the code is a thicket of temperatures, codelets, and slipnet activations. A reimplementation is a delight and not a job, so it loses every scheduling fight against a job. The web version would have been the thing that let other people add slipnet nodes. It remained an urge.

**What changed.** A swarm does not have a priority stack in the sense that sentence means. The published letter-string problems are a frozen battery. Copycat's own canonical answers are the tests. Metacat's extra claim, that the program comments on its own answer, is a second battery: the self-comment has to name the slippage that actually happened, and a lesion that breaks the slippage has to change the comment.

**A real crack.** Copycat on the published corpus, answers matching the published answers where the papers give one, and a distribution matching the published distribution where they give a distribution. Metacat's commentary channel checked the same way. A reimplementation that only solves the three famous problems and diverges on the rest fails. The object is the corpus run. A JavaScript toy that only demos one analogy is the urge, and the urge is not the crack.

**What it opens.** Eurisko's "surprising" as a feeling Metacat already tried to represent, judged by a domain small enough to audit. A Primer that teaches by analogy and has to show which slippage it used. And a web of FARGonauts, which is all the comment asked for, finally with a scoreboard.

### 46. Oberon, the last computer one person could hold in his head

Niklaus Wirth's Oberon is not a language that happens to have an operating system, and not an operating system that happens to have a language. A 2026 correction on HN is blunt about the category error. Oberon is a bare-metal self-hosted programming system. It is both. It is the last system of Wirth's career, after Pascal had already had the commercial life (the UCSD p-system on the IBM PC, Object Pascal on the Lisa and the Mac, Turbo Pascal). The point of caring, in that comment, is the career's final move: one person, one system, the whole machine, small enough to read. Modern implementations, an earlier comment notes, are a sadder story. The ones that exist do not comfortably cover 64-bit machines and several platforms at once. The system you can hold in your head and the system you can boot on the computer you have came apart.

**Source:** lproven, 2026-04-14, [47763595](https://news.ycombinator.com/item?id=47763595), on [47739174](https://news.ycombinator.com/item?id=47739174). user543823, 2015-07-07, [9848733](https://news.ycombinator.com/item?id=9848733), on [9847955](https://news.ycombinator.com/item?id=9847955).

> Oberon is a bare-metal self-hosted programming system. It is both a language and an OS. ... It is the final development in the career of Niklaus Wirth, the creator of Pascal.

> Unfortunately the availability of modern implementations for the Wirthian languages leaves something to be desired.

**Why it did not happen then.** The commercial path was Pascal-the-language on other people's operating systems, which is a success that abandoned the original ambition. Oberon kept the ambition and lost the audience. A system one person can hold does not have a constituency inside a planetary ecosystem (find 40). It has a book, a compiler, and a machine, and those three drifted.

**What changed.** A swarm can read the whole system, which is the property that made it Oberon. The crack is not a new board. The crack is a correspondence. A change described in the book's terms predicts a change in the compiler's output and in the machine's behavior, and a checker notices if the three disagree. The 2015 complaint, that you cannot get a current machine and a faithful system together, is the engineering half. The correspondence is the half that makes it still Oberon and not a reimplementation's fan site.

**A real crack.** The book, the compiler, and a machine model, with a map between them. A battery of changes stated in book-language ("this statement has this effect on the display"). The compiler emits code. The model runs it. The display matches. A change that the book does not allow is rejected. A model that passes by stubbing the display fails. The object is the correspondence. One person should still be able to read the map. If the map needs a department, it is no longer the system the comment describes.

**What it opens.** Frank's "from the ground up," Phantom's imageless files, and the browser that can host itself, as the same demand: the whole machine is one artifact and it is small. A career's last system, finally with a test that the book and the bits are the same system.

### 47. The robot scientist, whose hypotheses were the real machine

Adam, the robot scientist, was written up as a machine that designed experiments. The careful comment on the 2010 thread takes the word "design" apart. This is not Rutherford choosing what to ask the atom. This is a search inside a frame a human wrote: gene X, enzyme Y, concentrations of a reagent, chosen to maximize the expected statistical significance of a later measurement. The search is algorithms plus a Bayesian update. Then the parameters are sent to physical beakers, and the beakers return the next numbers. A second commenter, who had the paper, adds that the experiments were not conjured. They fell out of rules the biologists put in the software, some of it Prolog, and that the amount of human-provided information was significant. The tenured professors, he doubts, will be the ones writing that software.

**Source:** lmkg, 2010-03-16, [1197083](https://news.ycombinator.com/item?id=1197083), on [1196513](https://news.ycombinator.com/item?id=1196513). scott_s, [1196979](https://news.ycombinator.com/item?id=1196979).

> What it's doing is more like selecting an independent variable gene X and a dependent variable enzyme Y, and selecting concentrations of X and reagent Z to mix together to maximize the expectation value of the statistical significance of the level of Y that is measured afterwards. That's using a combination of search algorithms and Bayesian learning to optimize the parameters within a well-defined framework. Then those parameters are hooked up to physical beakers to get more data for the next generation of data.

> The specific experiments it performed are a result of the general rules given to it by software created by the human biologists. (Some of which was coded in Prolog, which I think is pretty darn nifty.) The amount of information they had to provide the robot was significant - both in terms of raw data and in terms of the software controlling it.

**Why it did not happen then.** The photograph was the robot arm. The machine was the hypothesis language, and the hypothesis language was bespoke, large, and stuck to one laboratory's assays. A second lab could not pick up "the software" as a thing with a semantics. They could read a paper. The beakers made it look like the contribution was physical, so the contribution that was computational did not get a second implementation.

**What changed.** A swarm can re-type a hypothesis language and close it over a simulated assay, where the "beaker" is a function with a known response and a known noise. The physical robot is not the object, and it should not be rebuilt as a gesture. The object is the loop lmkg describes: choose the experiment that maximizes expected significance, update, repeat, and stop when the model says stop. A checker that knows the hidden response can say whether the loop found it, and how many assays it spent, against a baseline that guesses.

**A real crack.** A hidden response surface. A hypothesis language, small, Prolog-shaped or not, but explicit. A policy that picks the next point by expected significance and records the calculation. The checker confirms the pick is the pick the calculation names, and scores sample count against a random policy and against an oracle. A loop that "finds" the surface by being handed it fails. A loop that cannot show its expected-significance arithmetic fails. The object is the transcript of choices. No beaker is required, and none is implied.

**What it opens.** A game of science with a score that is not a paper. Constructor theory's "which experiments are possible" gets a tiny instance with a budget. And a template for every later "the robot discovered" headline: publish the hypothesis language and the transcript, and let the surface be a test anyone can rerun.

### 48. Scuttlebutt, the append-only log that hid inside a handshake

Secure Scuttlebutt's idea is small enough to say in a line. An identity is a key. A feed is an append-only log. You replicate the logs of the people you can reach, and there is no center. A developer who loved that simplicity, and tried to build an application on it from Rust, wrote the obstacle down in 2021. The log is stupid-simple. The secure handshake is not. The libraries that were meaningfully complete were JavaScript. It was hard to know what the network would even accept. Push a blob the existing clients do not expect, and you do not know if you will be replicated or dropped. The social computer with no center had acquired a center made of implementations.

**Source:** adkadskhj, 2021-01-10, [25715868](https://news.ycombinator.com/item?id=25715868), on [25713830](https://news.ycombinator.com/item?id=25713830).

> I absolutely love the simplicity of Scuttlebutt, but the APIs and (dev)user extensibility are anything but, imo. ... Conceptually the appendlog is stupid simple, but SSB still has meaningful complexity in the secure handshake implementation. While they do have libs, it mostly seemed JavaScript (NodeJS) was the only meaningfully complete lib to use (where as i am on Rust). I also found it difficult to determine what the network would accept.

**Why it did not happen then.** The protocol grew by clients, and the clients were a few people's JavaScript. An append-only log is a weekend. A handshake, a replication policy, a private-group story, and a shared mutable application are the actual system, and they were folklore plus a reference client. A person in another language could not find the edge of the network. Gossip-style systems die this way often: the idea is right, the behavior is whatever the main client does this month.

**What changed.** The log is the easy part and this workshop already knows how to prove a log. The crack is the part the comment could not see: an explicit acceptance predicate. A message is either in the language the network promises, or it is not, and a second implementation in another language either agrees or the predicate is wrong. A swarm can write the predicate and two clients.

**A real crack.** A feed format, a handshake, and an acceptance predicate, all written down. Two implementations. A battery of messages: legal posts, replays, forked feeds, blobs no current fashion expects, hands that should fail. Both implementations accept and reject the same set, and a third-party checker recomputes the predicate. A behavior that exists only in one client's source, and not in the predicate, fails. The object is the agreement. Replication without a center is then a theorem about the predicate, not a hope about who is online.

**What it opens.** Friends of Privacy and gevulot as feeds with a predicate. A social world whose physics is an append-only log a game can replay. And a rule for the next "no center" system: if a second language cannot tell what you will accept, you have a center, and it is the client you forgot to specify.

### 49. Learnable programming, which breaks when the loop counts get large

Bret Victor's "Learnable Programming" shows a program as a thing you can see: the loop's steps on a timeline, the function's effect beside the function. The essay is the one people mean when they say programming should be visible. The comment that takes the essay at its word, in 2012, says the demonstrations are highly specific to the problem the author chose, and that the essay presents them as a way to program in general. Then the concrete failure: control-flow pictures work on toy problems, and they break as soon as the iteration counts are too big to see. A database table of a hundred and fifty columns, another commenter says on the "has anyone attempted this" thread years later, is the same wall from the other side. Seven things fit in the head and on the screen. The work is not seven things.

**Source:** jules, 2012-09-26, [4578339](https://news.ycombinator.com/item?id=4578339), on [4577133](https://news.ycombinator.com/item?id=4577133). jerf, 2023-01-23, [34489489](https://news.ycombinator.com/item?id=34489489), on [34485254](https://news.ycombinator.com/item?id=34485254).

> The mini-IDEs that he presents are highly problem specific. That's great when you are teaching programming and you control exactly what the problem is and what the IDE does for that problem. But this is presented as a solution for programming in general. ... The control flow visualisation works great for toy problems when learning programming, but quickly breaks down in the real world. The iteration counts become too big to see anything.

> Humans can only hold so many ideas in their head at the same time, commonly expressed as somewhere around 7 or so. Our programming systems are intrinsically and deeply bent around this, trying to limit the necessary context for any given bit of code to fit within this constraint. ... What is much harder is realizing just how often we work with things that are much larger than that, and, intrinsically so.

**Why it did not happen then.** The essay is a film of the right examples. The wrong examples, a loop of a million and a table of a million, do not film well, and a system that only works on the examples that film well is a demo. People tried. Jerf's comment says so, and says the attempts meet issues, and that hearing about the issues is less exciting than posting the vision. The issues did not become a suite. They became a mood.

**What changed.** The failure mode is now stated as a size. A swarm can build the visualization and the counterexample in the same repo. The counterexample is not a sneer. It is an input. If the system cannot show a large iteration, the system must say so by degrading into a summary that is still checkable, not by drawing a million boxes.

**A real crack.** A programming surface that shows a small loop the way the essay shows it, and a battery of large loops. For the small loop, the picture matches a golden trace of the steps. For the large loop, the picture is a summary (counts, a sample, a distribution) and the summary's numbers match the actual run. A surface that only includes the small loop in its tests fails. A surface that draws the large loop by freezing the machine fails. The object is the two batteries. "Programming in general" is the claim, and the large loop is the witness for or against it.

**What it opens.** Realtalk and Frank and Oberon as systems that also have to survive a large artifact, not only a beautiful small one. An explorable explanation whose explanations are tested on the input that does not fit on the screen. And a written form of "many people have tried": the issues, as tests, which is the less exciting half and the half worth having.

### 50. OMeta, a couple of hundred lines that can hold a language

OMeta is a pattern language for languages. The 2008 comment that points at it is short because the artifact is short. You specify a language, you target JavaScript, the JavaScript implementation is a couple of hundred lines, and it has been rewritten in several hosts. That is a different proposal from "a better syntax." It is the proposal that the distance from a language you imagine to a language you can run should be a page, and that the page should be written in a form that is itself small enough to rehost. COLA, the related line of Ian Piumarta's work, gets the same kind of pointer a year later: a commenter drops the links and says "crazy neat stuff," and the links are the whole argument.

**Source:** Kaizyn, 2008-11-07, [356994](https://news.ycombinator.com/item?id=356994), on [356639](https://news.ycombinator.com/item?id=356639). andreyf, 2009-03-22, [526955](https://news.ycombinator.com/item?id=526955), on [526829](https://news.ycombinator.com/item?id=526829).

> There's always OMeta. This is a generalized tool that will let you specify any language you want and target Javascript. OMeta has been implemented in several different languages; the Javascript implementation is just a couple hundred lines of code.

> Crazy neat stuff!

**Why it did not happen then.** A couple of hundred lines is easy to admire and easy to leave as a link. Languages kept being implemented as compilers, because a production language is a pile of edge cases and the pile does not fit in the demo. OMeta and COLA remained the thing you send to a person who already agrees. The self-hosting loop Kay wanted (find 22) needed exactly this kind of page, and the page stayed a page.

**What changed.** A swarm can spend the edge cases without abandoning the size constraint. The size is the claim. If the implementation grows past a stated bound, the claim is false and the build is red. A language specified in OMeta that parses a frozen corpus, and a second host that parses the same corpus to the same trees, is a check nobody wrote down when the comment was a recommendation.

**A real crack.** One OMeta-shaped implementation under a line budget. Two targets. A corpus of languages, including a small one that is the implementation's own concrete syntax. Both targets produce the same parse trees on the corpus. A test language that exceeds the formalism fails loudly. An implementation that passes by calling a host parser fails the budget and the "no host parser" grep. The object is the trees and the line count. "Any language you want" is the corpus, not the slogan.

**What it opens.** Inform's English, a drama's verbs, and a culture's rules as grammars with a size. A system that can rehost itself because the language tool is a page. And a standard for the next "I have a better language" post: the implementation's length is part of the abstract.

### 51. The powerbox, which is how a capability is supposed to be introduced

A powerbox is not a permission dialog. It is the part of a capability system where a program asks for a thing and a person, or a containing program, hands over that thing and no other. The program never receives the authority to go fishing. Kenton Varda, in 2014, describing a platform that did not yet have this, says apps are totally isolated and that the next step is to grant permissions through a powerbox, and that this is different from, and in his view better than, the Chrome extension model and the Android model. He points at the writings. The writings are from a lineage this catalogue has already touched (KeyKOS, EROS, CapDesk). The piece that still is not ordinary is the introduction itself: the moment of granting, as a user interface with a theorem.

**Source:** kentonv, 2014-03-25, [7463002](https://news.ycombinator.com/item?id=7463002), on [7460828](https://news.ycombinator.com/item?id=7460828).

> Currently, there are no permissions; apps are totally isolated. Soon, it will become possible to grant permissions to apps through a powerbox interface. This is a bit different from -- but IMO superior to -- the Chrome Extension and Android models.

**Why it did not happen then.** "Soon" was 2014. The models that shipped were manifests: a list of permissions an app declares, which a person accepts in bulk, which is the opposite of handing over one object. A powerbox has to be in the path of every request, and platforms that wanted a store listing did not want a path. The idea stayed in essays and in a few desktops hobbyists ran.

**What changed.** Nested capabilities are already a find here (the sandbox that nests, the file that belongs to the person). The powerbox is the user-facing edge of that idea, and it can be tested without a new desktop. A script can play the person. The grant is a value. The absence of a grant is a trap. Android-style "accept the list" can be the control that the test is required to reject.

**A real crack.** An app that starts with no authority. A request for a file, a request for a camera, a request for the network. A scripted user grants one file. The checker allows the read of that file and traps the read of the directory, the open of the camera, and the open of a socket. A build that takes a manifest and then has all of those is the Android control, and it fails. A grant that can be replayed after the user has revoked it fails. The object is the script and the trap log. "Soon" is done when the log is green, and not before.

**What it opens.** Gevulot's grants as a powerbox with expiry. A game whose mods receive objects from the player and cannot see the rest of the save. And a concrete difference from every permission dialog anyone has clicked: the dialog is not the model, the handed object is, and a machine can see the difference.

### 52. Glushkov's network, which was going to price a planned economy

Viktor Glushkov's project, as a reader on HN tried to reconstruct it in 2016, was not only a network. It was a network that would see every item, and from that seeing would compute production and prices, inside a debate the Soviet Academy was already having about whether a non-market system could be run at all. Kantorovich's mathematics of allocation sits in the same question, and the commenter asks if the book under discussion even touches it. The comment is a question, not a design. The design is what the question points at: a society-sized optimization, fed by a census of things, argued about by mathematicians, never left as a program with a scenario.

**Source:** aomurphy, 2016-05-02, [11615422](https://news.ycombinator.com/item?id=11615422), on [11610994](https://news.ycombinator.com/item?id=11610994).

> So, I'm getting the sense this is related to Glushkov's work on pricing right? My understanding, please correct me if I am wrong, was to try and track all items and use computer systems to optimize production and pricing. Was that integral to the network he envisioned? Do you touch much on the various economic debates in the Soviet Academy at the time on how to run a non-market system, like Kantorovich's ideas?

**Why it did not happen then.** The network was a political object, and it lost. Even as mathematics, a census of every item and an optimization over it was a fantasy of data and of computation for the machines of the 1960s. The debate stayed in prose and in a documentary voice. A commenter in 2015 points at Gosplan in a film and not at a model. The question aomurphy asks, "was that integral," is still a question because the executable was never the artifact that survived.

**What changed.** Kantorovich's allocation problem is a linear program a machine solves in a blink, at the size of a toy economy. The census can be a generated one, with a known optimum. Cybersyn (find 43) is the control-room cousin, latency and variety. This is the objective-function cousin, prices and plans. A swarm can build the toy at a size where the optimum is knowable, and then break the census on purpose.

**A real crack.** An economy small enough to solve exactly. A planner that sees a census and emits a plan. The checker compares the plan's value to the known optimum. Then the harms: a missing item, a lying factory, a price that arrives a day late. The planner's degradation is reported, not hidden. A planner that only works on a complete, honest, instantaneous census fails the harm battery, because that census is the assumption history did not grant. The object is the optimum gap under the harms. It is a model of a debate. It is not advice about an economy.

**What it opens.** A place for the Soviet mathematical arguments as programs with scenarios, which is a way to read them that is not nostalgia and not a slogan. Cybersyn's telexes as the channel this planner's census has to pass through. And a game of planning where the score is the gap, and the temptation to assume a perfect census is a test you can fail.

### 53. A slower speed of light, as an analytic world and not a sermon

MIT's game *A Slower Speed of Light* lets you collect orbs that lower c, and the world changes as relativity stops being negligible. The 2012 thread contains a real model and a real objection, and they are not the same size. One commenter describes the model the game can actually run: light from a source travels at the speed of the last wavefront that passed it, later wavefronts stay inside earlier ones because you cannot outrun light and the speed only drops. Another commenter says game engines do not even do Newton honestly, and that if you truly allowed arbitrary changes to the constants the engine would have to simulate the world from the quantum scale up, and that this is a hard problem. Both sentences are right about different objects. The analytic special-relativistic optics is a buildable world. The quantum rebuild is a different ambition, and it is the one that swallows the first if you let it.

**Source:** Groxx, 2012-11-02, [4734204](https://news.ycombinator.com/item?id=4734204), on [4731749](https://news.ycombinator.com/item?id=4731749). padraigm, [4736207](https://news.ycombinator.com/item?id=4736207).

> Light from source A travels at the speed determined by the last speed-wavefront that passed it. This can be modeled by storing the speed on the sources, or by calculating from all gathered orbs in the world, and selecting the most-recent, when the time is calculated by (<time picked up> at <distance when picked up> at <speed of light before picked up>). All such waves will be entirely contained within the previous wave because you cannot go faster than light and the speed only decreases, so all that matters is the speed before it was picked up.

> If we were to allow arbitrary changes to fundamental physical constants, the game engine would have to simulate the world from the quantum scale up. That's a hard damn problem.

**Why it did not happen then.** The game shipped a teaching demo. The thread's hard problem, stated so flatly, is large enough to end the conversation: if the honest version is quantum, nobody is going to write the honest version, so the demo remains a demo. The analytic model in the first comment is the path that did not get taken as a research object, because the second comment makes it look like a compromise.

**What changed.** The first comment is already a specification of containment and of which speed applies. A swarm can turn that specification into tests against textbook special-relativistic optics, at speeds where the effects are visible and the closed-form answers exist. The quantum rebuild is named, in the catalogue, as the thing this crack is not. Naming it is what keeps the analytic world from pretending.

**A real crack.** A world with a variable c, sources, and an observer. A battery of scenes with closed-form answers: aberration, Doppler, the headlight effect, the containment claim Groxx makes (a later, slower wavefront never overtakes an earlier one). The renderer matches the closed forms to a stated tolerance. A scene where the implementation uses ordinary Newtonian light fails. A scene that claims to have changed Planck's constant fails the build, because that claim is padraigm's problem and it is out of scope until someone brings a different spec. The object is the scene battery and the residuals. It is a game you can move inside. The score is the residual.

**What it opens.** Zones of Thought's computation budget and the Cheela's clock rate as further "the constant is a parameter" worlds, each with the discipline of saying which theory is in the checker. A player who can walk until simultaneity breaks, and a log that says whether the picture lied.

### 54. The Listener, where the thing on the screen is the data

The Lisp machine's listener is not a terminal that displays a rendering of a value. The commenters who used one, and who argue with people who have only seen SLIME, keep returning to the same property. The listener is its own application, not an editor buffer. What is on the screen is an object. You can operate on it. A graph drawn because the value is a graph is still the value, and the pointer that touches it is touching the value. Don Hopkins, on the ergonomics thread, says a Lisp machine programmer looking at a screen dump sees more than the dump, and then quotes the property in the article's words: everything on the screen is an object, mouse-sensitive and reusable. The property is the whole interface proposition of that machine. It lost to text files. It is still the property.

**Source:** lispm, 2016-10-13, [12705010](https://news.ycombinator.com/item?id=12705010), on [12703498](https://news.ycombinator.com/item?id=12703498). DonHopkins, 2014-06-14, [7893060](https://news.ycombinator.com/item?id=7893060), on [7878679](https://news.ycombinator.com/item?id=7878679).

> The Symbolics UI of the REPL/Listener would allow you to interact with the 2d/3d graph as it were Lisp data, which it actually is underneath.

> When Lisp Machine programmer look at a screen dump, they see a lot more going on behind the scenes than meets the eye.

**Why it did not happen then.** The machines were expensive and the companies died. What survived in other Lisps was a text repl with better coloring. Presentations, the CLIM idea that an output value is an input value, remained a toolkit inside a community. A screen dump of a modern environment is a picture of text. The object is gone, and the people who remember it are explaining a dump.

**What changed.** A swarm can rebuild the property without rebuilding the hardware. The test is not "does it feel like Genera." The test is identity. The thing you click is the value you would have gotten by evaluating, and a mutation through the click is a mutation of that value, and a dump of the screen is not sufficient to restore the session unless the objects come with it. That last clause is the Don Hopkins sentence made into a check: a dump that is only pixels fails.

**A real crack.** A listener. Values include numbers, lists, and a small graph. Clicking a node yields the node, not a string that parses to something like the node. Editing the node changes the value a later evaluation sees. A test harness does this without a person, through the same operations the pointer would invoke. A UI that screenshots text and re-parses it fails. The object is the identity between the picture's handles and the heap. Nostalgia is not in the log.

**What it opens.** Realtalk's papers and Oberon's text as further "the thing displayed is the thing" systems, with a shared test. A debugger that is not a view. And a way to explain those machines to someone who was not there, using a check instead of a memoir.

### 55. Persistence that knows what it is allowed to forget

Orthogonal persistence, taken naively, remembers everything, and that is how the ratchet happens. A 2022 comment on the Phantom thread says the split between persistent and ephemeral is already too coarse. Window positions should survive, and they should also be resettable when they have gone rotten, and the reset should not take the document with it. The commenter has never seen a framework or an operating system support that fine-grained choice, the conditions under which a reset from a corrupted state is allowed, per kind of data. It is strange to him that this is missing, because every desktop has the bug the missing feature would be for.

**Source:** jonathanstrange, 2022-02-10, [30285120](https://news.ycombinator.com/item?id=30285120), on [30283864](https://news.ycombinator.com/item?id=30283864).

> The distinction between persistent and ephemeral state may be too coarse-grained. In many applications like preference systems and object persistence more fine-grained distinctions are needed. As a typical example, miscellaneous data like window positions, sizes, and settings can and should be reset under certain conditions in desktop applications, but they still need to be persistent. There is a need for systems of default values & conditions that regulate when resets from corrupted states are allowed and when resets are executed for certain types of data (but not for others). I've never seen a framework or OS-support such fine-grained persistence and failure management.

**Why it did not happen then.** Persistence research argued about whether to persist, because that argument is clean. The argument about what may be forgotten, and when, is a pile of policies, and a pile of policies looks like a settings dialog rather than a result. So the systems that persisted persisted too much, and the systems that did not persist lost the window position, and nobody published the policy language in between.

**What changed.** The policy is a type, or it is nothing. A swarm can write the conditions as predicates and the harms as tests. Phantom's ratchet (find 36) is the untyped end of this. This find is the type.

**A real crack.** A heap of objects, each with a persistence policy: document, window position, cache, a secret that must not survive. A corruption event on the window position. The checker asserts the document is byte-identical, the window position has returned to its default, the cache may be gone, and the secret is gone. A policy that resets the document fails. A system with only two states, persisted and not, fails the battery by being unable to express the window. The object is the policy language and the battery. "I've never seen" is the sentence the green log retires.

**What it opens.** A save-game format that can forget a camera angle without forgetting the world. A Smalltalk image that can shed a rotten morph. And a way to talk about backups that is not "keep everything": a policy, a harm, a predicate, a diff.

### 56. The whole new MUD, whose world commits

LambdaMOO proved that a shared text world could be a social place, and that the programming language of the place was the point. Twenty years of rewrites followed. One of them, described by its author on HN in 2023, states the design he was not willing to give up. World state changes inside a transaction. Input, output, and mutation happen in that context. At commit, conflicts are resolved. He had tried "the whole new thing" before, and kept fragments, and this time started from an existing foundation so the exciting changes would have something to stand on. The exciting change is the one the sentence names. A world is a database. A moment is a commit. Two players who touch the same fact do not silently clobber, and the clobber is not avoided by a lock the user never sees. It is resolved, and the resolution is part of the world.

**Source:** cmrdporcupine, 2023-09-23, [37625860](https://news.ycombinator.com/item?id=37625860), on [37624400](https://news.ycombinator.com/item?id=37624400).

> Re: world state / transactions -- yeah, basically all I/O and mutations happen in a transactional context, and then at commit time conflicts are resolved; if they're not resolve-able, the transaction is retried in a new state.

**Why it did not happen then.** MUDs shipped the shared world and a lock, or no lock, because the players were few and the tick was the transaction. A real conflict story (two people pick up one object, two edits to one description, a spell and a logout) is a test suite nobody writes down while they are also writing a game. The rewrites that aimed at it stayed small. The comment is an author still in the middle of the aiming.

**What changed.** The sentence is short enough to be a spec. A swarm can generate the conflicts. The social physics of a MUD, the drama manager's verbs, and the culture generator's history all want the same commit rule: a mutation is real when it commits, and a conflict has a named resolution, and a replay of the same inputs yields the same commits.

**A real crack.** A tiny world, two agents, a pile of racing actions. The log of commits is deterministic given the inputs and the resolution rule. A race that the implementation "resolves" by dropping one action without a recorded decision fails. A build that locks the whole world for each action, so conflicts cannot arise, fails, because the test requires a true conflict and a recorded resolution. The object is the commit log. The prose of the world can be dull. The log cannot be.

**What it opens.** Scuttlebutt's feeds and a game server as the same commit problem. A drama whose social facts cannot tear. And a MUD you can replay, which is the property every later virtual world claims in the trailer and almost none of them log.

### 57. 3-Lisp, the tower where you hand the interpreter a new control structure

In any language there are forms you cannot write as functions, because a function evaluates its arguments and the form exists in order not to. OR is the textbook case. Brian Cantwell Smith's 3-Lisp, and the reflective tower around it, is the proposal that you can still write them, if you can hand code to the interpreter and ask it to run that code on your behalf. A person who worked on it for Smith at PARC in the early 1980s showed up on the 2022 HN thread, when the tower was posted again, and stated the proposition that simply. It has a mathematical elegance. It makes you think about what an execution even is. Then, as these things do, it remained a paper people are delighted to see reposted.

**Source:** gumby, 2022-08-27, [32616396](https://news.ycombinator.com/item?id=32616396), on [32614795](https://news.ycombinator.com/item?id=32614795).

> So fun to see this — I worked on 3-Lisp for Brian at PARC back in the early 1980s. A simple way to state the proposition is: in any language there are things you cannot write in the language itself: they have to be supplied by your interpreter (or the compiler generated code which is "interpreted" by the CPU). For example you can't write OR because if the first case is true the second case is not evaluated — you can't write that as a function. But you know: if you know what your interpreter is written in, what if you could pass some code to it to execute on your behalf? You could write new kinds of control structures (beyond the standard IF, OR, etc). It has a mathematical elegance and really makes you think about the semantics of programming language execution.

**Why it did not happen then.** Reflective towers are easy to get wrong and hard to want on a deadline. Mainstream languages grew the control structures they needed by adding them to the compiler, which is the thing the proposition says is a smell. The people who had worked on the tower went on to other work. A repost in 2022 is how it survives: delight, and no implementation anyone is on the hook for.

**What changed.** A small interpreter is a weekend, and a swarm can spend the week after on the property that makes it a tower and not a macro system. The property is levels. Code at level n can reify level n and hand something to level n+1, and the something runs with the interpreter's authority over evaluation, and a test can see that an argument was not evaluated. OR written by the user, which does not evaluate the second branch, is the witness gumby names.

**A real crack.** An interpreter with an explicit tower, finite and deep enough to write OR, IF, and one stranger control form (a loop that the standard forms cannot express without re-evaluating). A battery: OR does not evaluate the second argument when the first is true, and a probe in that argument does not fire. A user-defined form does the same. A macro that cheats by being special-cased in the interpreter, rather than by being code handed up, fails the "who supplied this" log. The object is the tower and the probe log. Elegance is the comment's word. The probe is the check.

**What it opens.** Nuprl's extrinsic view and a language whose control forms are libraries. A debugger that is just a level. And the metareflection programme, in a small enough machine that a person can watch a level hand work to the level above and see the probe not fire.

### 58. Utility fog, matter as a volumetric display of whatever program is running

Utility fog is the proposal that a volume of tiny robots, linked, is a material. The shape of a wall is whatever the program currently says the shape is. The robots are three-dimensional pixels. Kragen, in 2012, brings it up to correct a smaller idea. Someone had said walls controlled by software. He says the interesting version is not a wall with a computer in it. The interesting version is a wall that is the computer's current frame, and that can be a different object in seconds. The 2016 story title that points at the same idea does not hedge: this could be the technology that changes the world. The story has no discussion under it. The idea has been "could" for a long time.

**Source:** kragen, 2012-04-23, [3877093](https://news.ycombinator.com/item?id=3877093), on [3871846](https://news.ycombinator.com/item?id=3871846). The unhedged title, 2016-03-22, [11335108](https://news.ycombinator.com/item?id=11335108): "Why “utility fogs” could be the technology that changes the world (2012)".

> I think he meant more than simply "your walls are controlled by software". Think of Utility Fog: your walls could be made of hundreds of little robots linked together, and can be reconfigured to a different shape in seconds under the control of software. The robots are sort of like three-dimensional pixels; the shape they assume at any given moment is just the shape that the currently running software gives them.

**Why it did not happen then.** A fog of robots is a hardware programme, and the hardware programme did not start. The software question, which can be asked first, was not asked. If the shape is a frame of a program, then the program needs a language, a collision model, a failure model for a dead robot, and a check that the frame the program asked for is the frame the fog became. None of that requires a robot. It requires a simulator nobody staffed, because the essay was about the world changing.

**What changed.** Claytronics (find 9) is the neighbor that already has a catom story. Fog is the continuous version: not a shape you assemble from modules with faces, but a volume whose density and stiffness are a field. A GPU can step a field. A swarm can write the language that emits frames. The world-changing claim can stay in the title. The crack is the frame.

**A real crack.** A volume of particles linked to their neighbors. A program emits a shape each tick: a wall, a chair, a duct. The simulator's shape matches the program's shape to a tolerance, including a tick where one percent of the particles are dead and the shape still holds or honestly fails. A program that "reconfigures" by teleporting particles fails. A shape that intersects itself fails. The object is the frame log. No robot is purchased. The title's "could" becomes a property of a simulator: the shape changed in the number of ticks the program said, or it did not.

**What it opens.** A building that is a program, which is not "proved building control" and is a material. Claytronics' catoms as the discrete cousin with the same frame log. And a game whose level geometry is a process, so a door is not an object, a door is a frame the fog passed through.

### 59. The engineer who was told to finish the job

In 1974 a paper gave the pieces of a computer inside Conway's Life: the wires, the gates, the ticks. Then it stopped. The authors wrote that from there it was just engineering to construct an arbitrarily powerful, if slow, computer, and that the engineer had been given the tools, so let him finish the job. A 2018 comment on the Wang-tile thread quotes that shrug and sets it beside Wang tiles, which with the right set become a one-dimensional cellular automaton stacked in rows: set one row and the rest of the rows are determined by local rules. Turing completeness of tiles was known in the 1970s. The computer inside the tiles, and the computer inside Life, remained things an unnamed engineer was supposed to finish. The shrug is the labour theory of this whole catalogue, said out loud, in a paper, fifty years ago.

**Source:** progval, 2018-04-20, [16889204](https://news.ycombinator.com/item?id=16889204), on [16888041](https://news.ycombinator.com/item?id=16888041), quoting the 1974 paper.

> Yes, with a right set of Wang tiles, once you set a row, there is only one solution for each of the other row, and they can be built using local rules. So it's really like a 1D cellular automaton if you put each time step of the automaton on top of each other. ... there is a paper from 1974 has all the building blocks, but the authors got lazy: "From here on, it is just a matter of engineering to construct an arbitrarily powerful (albeit slow) computer. Our engineer has been given the tools - let him finish the job"

**Why it did not happen then.** "Just engineering" meant a large, dull, error-prone construction with no theorem left to win. The people who like theorems had finished. The people who like construction had other machines to build, ones that were fast. Life computers were eventually made, by hobbyists, decades later, and they are demonstrations. A general compiler from a small language onto Life, or onto a Wang-tile row, with a proof that the tiling implements the steps, is the job the sentence names. It stayed a sentence.

**What changed.** A swarm is the engineer the paper was too lazy to be. The tools are better: a checker, a GPU to run the vast slow computer for a few steps, a proof assistant to show that the gadget library simulates a gate. The job is still large. Largeness is no longer a reason to stop at the shrug.

**A real crack.** A gadget library for one substrate, Life or a fixed Wang set. A tiny language of circuits. A compiler onto the substrate. For each test circuit, the substrate's evolution matches the circuit's steps, at the scale the gadgets require, checked by hashing the relevant region rather than by looking at a poster. A gadget that only works in the poster and fails in composition fails the library. The object is the compiler and the hashes. "Arbitrarily powerful" is witnessed by a circuit the compiler was not specially taught. Slow is allowed. Unfinished is not.

**What it opens.** The 29-state constructor (find 29) as the same kind of job, tape and all. A hobby of embedding computers in strange media, finally with a regression suite. And a usable reply to the next paper that ends by handing the tools to an unnamed engineer.

### 60. Napier88, the persistent language whose store cried out and died

Napier88 was a persistent programming language from St Andrews. Persistence was not a library. The store was the language's air. A student who was there, and did not use it himself, remembers the sound of the people who did. Frequent cries that the persistent store had been corrupted, followed by rebuilding it from source. He is careful: that may indict the implementation and not the language. The department around it was doing pure research, including a theorem prover written in Prolog whose user interface was also Prolog. They were, in his memory, less good at the practical business of keeping a store intact. The language is now a PDF on HN with two comments. The cry is the comment that matters.

**Source:** david-given, 2016-02-28, [11190621](https://news.ycombinator.com/item?id=11190621), on [11187571](https://news.ycombinator.com/item?id=11187571).

> Well, I went to St.Andrews during the Napier days. I didn't use Napier myself, but some of my colleagues did, and there were frequent cries of 'aaargh! My persistent store has been corrupted!' followed by rebuilding it from source. But that's not really a criticism of the language itself, merely the implementation, and I didn't have enough experience on it to usefully comment. The university was deeply into pure research, doing stuff like pure research on garbage collectors and theorem provers in Prolog (one of the lecturers wrote a theorem prover package for the Mac that we used a lot. It was all in Prolog. INCLUDING THE USER INTERFACE).

**Why it did not happen then.** A persistent language that loses the store has lost the only argument for persistence. Rebuilding from source is the file-based world winning by default. The research was real and the engineering of the store was not, by the witness of the people in the room. The idea did not get a second implementation good enough to retire the cry. Orthogonal persistence came back later under other names and met the ratchet instead of the cry, which is a different failure of the same wish.

**What changed.** The cry can be a test. A store that claims persistence has to survive the harms that produced the cry: a crash, a bug, a half-written update. Rebuilding from source is the failing control. The fine-grained policies of find 55 and the Phantom ratchet of find 36 are the rest of the suite. Napier88 is the ancestor that tells you the suite is not optional.

**A real crack.** A small persistent language, store included. A battery of crashes at ugly moments. After each crash the store either comes back consistent with a named commit, or the run is red. A run that "recovers" by replaying a source dump the test did not provide fails. A corruption the checker cannot see, because the store has no checksum of its own invariants, fails. The object is the crash log. The cry is the oracle. When the log is green, the cry has been answered, which is more than the PDF has.

**What it opens.** A genealogy of persistent languages with one shared ordeal, instead of a sequence of essays. A theorem prover whose UI and whose proofs live in the same store and survive the same crashes, which is the St Andrews combination taken seriously. And a warning, already worded, against calling an implementation a language.

### 61. The image that knows what the source does not

Self's status thread in 2010 is mostly about speed: if Self could go that fast, why not the languages people actually use. One comment under it says the other half, which is the half that still has no answer. In a source-based system you write code that builds a table, and the code runs at startup. In a Smalltalk image, or an image-based Lisp, you build the table and you save the image. The source no longer describes the system. The knowledge is in the snapshot. ENVY and its cousins were attempts to put that knowledge back where a diff can see it. The attempts are not the default. The default is a git repository that cannot build the running world, and a running world that cannot explain itself to git.

**Source:** duncanj, 2010-12-01, [1958583](https://news.ycombinator.com/item?id=1958583), on [1957511](https://news.ycombinator.com/item?id=1957511).

> The problem is that source code is only a fraction of the knowledge contained in the system. In most source-code-based systems, you would write code for building a lookup table, or for reading one from storage. This code would be executed at application startup. In Smalltalk or image-based lisp, you simply make the table and save the image. Unfortunately, the source code now doesn't fully describe the system. Systems like ENVY are intended to provide a process for putting the data in the source.

**Why it did not happen then.** Images lost the distribution war to text. Text diffs, text reviews, text builds. An image is a blessing while one person holds it and a curse the moment two people do. ENVY was the peace treaty and it did not become the air. Self survived as a compiler paper. The image survived as a memory.

**What changed.** A checker can demand a round trip. Start from source. Build the image. Extract a description. Build again. The descriptions match, and a mutation made inside the image is either reflected back into the description or the build is dirty and says so. The labour is the extraction, which is exactly the labour ENVY was reaching for and a swarm can do without having to win a format war.

**A real crack.** A tiny image system. A table built by using the system, not by a startup script. A command that emits a source which, built cold, yields an image whose table matches. A mutation of one cell, then the same command, yields a source whose diff is that cell. A system that can only round-trip by dumping a binary blob fails. The object is the round trip. The fraction duncanj names stops being a fraction when the second build's table is the first build's table.

**What it opens.** Napier88's store, Phantom's objects, and Oberon's whole machine as images that can still be reviewed. A collaboration story for the systems this catalogue keeps proposing, which otherwise die as one person's snapshot. And a Self that is not only a speed legend.

### 62. Storybricks, the needs that were going to run the world, until the game was cancelled

Storybricks was the AI layer meant for EverQuest Next. Designers would hang personality and needs on characters, and the characters would run. The plots would emerge. A 2014 comment, while the deal still looked alive, says it in one breath: Sony has licensed it, designers add the attributes, the NPCs run on their own. The next spring the headline is "Game Over for Storybricks," and the headline has no comments under it. An emergent-story engine died as a licensing announcement. The engine's idea, that a character is a bundle of needs and the plot is what the needs do to each other, did not get a public autopsy with a test suite. It got a cancellation.

**Source:** cpeterso, 2014-10-10, [8439614](https://news.ycombinator.com/item?id=8439614), on [8438690](https://news.ycombinator.com/item?id=8438690). The death notice, 2015-03-08, [9166638](https://news.ycombinator.com/item?id=9166638), title only, no comments in the archive: "Game Over for Storybricks".

> The AI and emergent plots remind me of Storybricks, the AI game tech that Sony has licensed for their "EverQuest Next" game. Designers add personality and need/want attributes to NPCs who then run on their own.

**Why it did not happen then.** The host game was cancelled, and an AI middleware without a host is a demo reel. Emergent plot is also a claim that is painful to test: you have to watch a long time, and then argue about whether the plot was a plot. Nobody published the need-model and a frozen trace of what the needs did. The comment is a reminder. The headline is a tombstone. Between them the system is gone.

**What changed.** Erasmatron's battery (find 17) is the way you test a story system without a hundred-person MMO. Needs and wants are a state vector. "Run on their own" is a trace. A swarm can invent the smallest need-model that still has the property the comment states, and can score it. The cancelled game is not required. The property is.

**A real crack.** A handful of characters, a vector of needs, a shared place, no script. A battery of situations with frozen outcomes that are about the needs (the hungry one goes to the food, the loyal one follows, the two who want the same thing conflict, and the conflict is a commit in the sense of find 56). The same seed, the same trace. A character that only moves because a script named the destination fails. The object is the trace. Emergent is not a mood. Emergent means the destination was not in the input, and the checker can see that it was not.

**What it opens.** Ultima Ratio Regum's histories and a drama manager's verbs as need-models with traces. A cancelled MMO's actual idea, separated from the MMO. And a standard for the next "the characters have personalities" trailer: show the vector, show the trace, or it is a trailer.

### 63. Pie menus, delayed for decades by a patent story

Pie menus are a small idea with a long scar. The selection is a direction, the items sit in a circle, and a person who has learned them is faster than a person reading a linear list. Don Hopkins, on the thirty-year retrospective, answers the question people actually ask, which is why something this old is not the default. A marking-menu patent was advertised, inaccurately in his telling, for decades. He tried to get the advertising stopped. It was not stopped. Competition, including free software, stayed away as collateral damage. The interface lost a generation to a story about a lawsuit. The retrospective is full of people discovering the idea as if it were new, which is what a delay of that kind looks like.

**Source:** DonHopkins, 2018-05-18, [17103627](https://news.ycombinator.com/item?id=17103627), on [17098179](https://news.ycombinator.com/item?id=17098179).

> You are absolutely correct about the patent trolls! Bill Buxton at Alias and his marketing team spread a bunch of inaccurate FUD about their "marking menu patent", which I accidentally discovered and tried to correct and get him to stop doing decades ago, but he refused, and continued to spread FUD. So Alias kept advertising their "patented marking menus" for DECADES, purposefully and successfully discouraging their competition 3D Studio Max, AND many other developers of free and proprietary apps as collateral damage, from adopting them.

**Why it did not happen then.** He says why, and he was in the argument. An interface that might be patented is an interface a company will not ship, and a generation of toolkits shipped rectangles. The research on why direction is faster than reading stayed in papers. The FUD outlived the practical threat, which is how FUD works, and by the time the retrospective was posted the idea was a nostalgia thread plus a few new desktop toys.

**What changed.** The patents in question are old. The measurement is not. A swarm can build the menu and the experiment: same items, pie against list, a scripted pointer that has a learning curve, time and error as the score. The historical claim (direction is the point, self-revelation is the point) becomes a number. Gesture-space, which Hopkins tries to define in the same thread, can be a second object: the space of paths from press to release, with the menu as one partition of that space.

**A real crack.** A pie and a list, same targets, a pointer model with noise and a learning rule. The checker reports time and mis-hits over a curriculum. A pie that wins only when the pointer is perfect fails, because a perfect pointer makes the geometry irrelevant. A menu that is not self-revealing, that requires the gesture to be memorized with no visible items, is a separate condition and must be labeled, because that is the distinction he draws with stroking gestures. The object is the curriculum's table. Adoption is not the score. The table is what the decades of discouragement kept people from publishing as a default.

**What it opens.** A gesture-space with a definition tight enough to test, which is what he asks for in the neighbouring comment. An interface literature whose claims are tables. And a small example of a good idea killed by a story, restored as a measurement, which is a pattern worth being able to see.

### 64. The billiard-ball computer, where a collision is a gate

Fredkin and Toffoli's billiard-ball computer does logic with collisions. Balls enter, they bounce, the pattern of balls that leave is the value of a conservative function, and nothing was erased because nothing stopped. Don Hopkins, listing the reversible-automaton lineage, puts the billiard-ball model next to the Margolus neighborhood and the Ising model as the systems that are actually about physics, as against Life, which is a puzzle. A different commenter, reading Feynman, states the cost that reversibility exacts and that the ball model makes visible: you do not only store the answer, you store the intermediate balls, because a collision that forgets an input is not a collision in this family. The model is a computer you can watch, and it is also a proof that watching is not optional. The intermediates are the computation.

**Source:** DonHopkins, 2017-12-26, [16008474](https://news.ycombinator.com/item?id=16008474), on [16007128](https://news.ycombinator.com/item?id=16007128). scottlocklin, 2017-04-20, [14153688](https://news.ycombinator.com/item?id=14153688), on [14146677](https://news.ycombinator.com/item?id=14146677).

> Billiard Ball cellular automata, proposed and studied by Edward Fredkin and Tommaso Toffoli, are one interesting type of reversible computer.

> I think it's worse than this. You need the intermediate steps as well. So, for every and/or type calculation which looks like multiple inputs one output, you need to keep all the input bits. Feynman has an interesting chapter on this in his lectures on computation, including a cool billiard ball computer (a la Ed Fredkin I think).

**Why it did not happen then.** It is a model in a lecture and a rule in a paper. Building a gate library out of collisions, and then a circuit, and then showing the intermediates are still on the table at the end, is the engineering job again (find 59). People wrote the rule. The circuit, as a thing you can rerun, stayed in figures.

**What changed.** A reversible ledger already wanted by find 13 can be the ball table. A swarm can compile a small circuit onto collisions and check conservation: count the balls, count the momentum in the model's own units, hash the output, and hash the garbage that a real computer would have thrown away and that this one must still hold. Losing a ball is a failed run, not a rendering glitch.

**A real crack.** A billiard-ball gate library and a compiler from a straight-line conservative circuit onto it. For each test vector the output balls match the function, the ball count is constant, and the intermediate balls are still present and sufficient to run the collision backwards to the input. A gate that deletes a ball to make the picture tidier fails. The object is the forward hash and the backward hash. It is the same computer Feynman lectured, with the intermediates forced to stay.

**What it opens.** Merkle's rod logic and Janus as neighboring conservative machines with one conservation checker. A game of physics whose score is a truth table. And a picture of computation in which forgetting is the expensive, visible act, which is the picture Landauer was talking about and almost nobody has played.

---

## The ten I most want to see attempted

1. **The engineer finishes the job** (find 59). A compiler from a small circuit language onto Life or a fixed Wang-tile set, hashes and all. The 1974 shrug is the most honest sentence in the archive about why the good machines were not built. A swarm is the engineer they did not hire. I want the hashes.

2. **The 3-Lisp tower** (find 57). OR written by the user, a probe that does not fire, a log of which level supplied the control form. This is the metareflection programme small enough to watch. I want the probe log on my screen.

3. **Dust theory as a scheduler** (find 19). Three embeddings, one observer transcript, a perverse embedding rejected for a causal edge. Egan's claim becomes a property of an execution. I want the diff.

4. **The Cheela surface** (find 20). A nuclear-statistical table the model is not allowed to invent past, a magnetic geography with a pinned ratio, a body plan that fails if it assumes plumbing it cannot need, a subjective clock against the book's ratio. I want the four comparisons, including the ones the model loses.

5. **The Primer's lattice** (find 18). Competencies as theorems, a learner trace, a patron who forbids a leaf, a path that reaches it anyway. I want the forbidden leaf reached, and the path printed.

6. **The mood-check bound** (find 27). Either an algorithm equivalent to Dwarf Fortress's all-pairs opinions that is faster on a large frozen fortress, or a machine-checked argument that the quadratic work is required. The comment says computer science cannot help. I want that sentence proved or broken, and I want the diff either way.

7. **The 29-state constructor's compiler** (find 29). Organs to a tape, a descendant, a hash of the region the constructor wrote. Painting by hand remains the control, and the control remains tedious. I want the hash of the child.

8. **Friends of Privacy** (find 33). N records, one true, a distinguisher at chance, the subject able to point at the true one with a grant. I want the distinguisher's score next to the subject's proof.

9. **Types on a computation that is already running** (find 31). A stepper that does not need a type, a predicate that classifies a partial term without changing its steps. I want a partial program accepted, and a type that tried to "help" by altering the steps rejected.

10. **Utility fog's frame log** (find 58). A volume, a program, a shape per tick, dead particles, no teleporting. I want a wall that becomes a chair in the number of ticks the program said, and a red tick when it cheats.

These ten are not a roadmap. They are the ten I would start Monday if the only criterion were which result I want to exist.

---

## Threads and corners left for the next hunter

The archive was sampled, not exhausted. Quotes above are from rows that were fetched. These are the places a next pass should open, with the ids that will get you there.

**Don Hopkins is a vein, not a comment.** The 29-state note [22737079](https://news.ycombinator.com/item?id=22737079) is 13,574 characters and this catalogue used the opening. The same author on NeWS, [34305868](https://news.ycombinator.com/item?id=34305868), is a wall about SunDew, PostScript, and a window system written in itself, and the excerpt available here cuts before the sentence that would be the find. Pie menus continue in [17105643](https://news.ycombinator.com/item?id=17105643) ("gesture space," definition cut mid-sentence) and [17106103](https://news.ycombinator.com/item?id=17106103). Billiard-ball lineage is listed at length in [13506300](https://news.ycombinator.com/item?id=13506300). Search `original_author = 'DonHopkins'` and `length(payload)` rather than titles.

**Kragen is the other vein.** Utility fog [3877093](https://news.ycombinator.com/item?id=3877093) is one correction. His Xanadu architecture note is [30915350](https://news.ycombinator.com/item?id=30915350) on [30905524](https://news.ycombinator.com/item?id=30905524). KeyKOS notes are [402588](https://news.ycombinator.com/item?id=402588) and [1340494](https://news.ycombinator.com/item?id=1340494). Mechanical-logic energy is [43850835](https://news.ycombinator.com/item?id=43850835) and [43849682](https://news.ycombinator.com/item?id=43849682). Follow the author, not the keyword.

**Science fiction titles that did not become threads.** "Children of a Dead Earth" is [24458788](https://news.ycombinator.com/item?id=24458788), zero comments. Aurora 4X is [22854921](https://news.ycombinator.com/item?id=22854921), zero comments. Dual Universe's single-shard posts ([12885736](https://news.ycombinator.com/item?id=12885736), [23764415](https://news.ycombinator.com/item?id=23764415)) have zero comments. "Clockwork Rocket" and "electric communities" and "street protocol" had no title hits. "Snow crash" titles mostly will not be the protocol. Search the payload with `hasAllTokens`, not the title. *Anathem* as a token hit book-club notes, not the concent. *Accelerando* hit two short comments, [139549](https://news.ycombinator.com/item?id=139549) and [176205](https://news.ycombinator.com/item?id=176205), the second of which states the bandwidth-between-galaxies claim and deserves a full read.

**Amorphous computing's homepage posts have no discussion.** [4980030](https://news.ycombinator.com/item?id=4980030), [9364809](https://news.ycombinator.com/item?id=9364809), [25376830](https://news.ycombinator.com/item?id=25376830), [43638723](https://news.ycombinator.com/item?id=43638723). The live argument is next door, on story [1072315](https://news.ycombinator.com/item?id=1072315): sketerpot [1073538](https://news.ycombinator.com/item?id=1073538) asks for random delays and a two-bit clock, jacquesm [1073561](https://news.ycombinator.com/item?id=1073561) answers that it has to be built from the gate level and that Life is only the proof it is doable. Abelson's amorphous computing, by that phrase, still needs a comment that states the programme.

**Interactive drama beyond Crawford.** Storybricks' tombstone [9166638](https://news.ycombinator.com/item?id=9166638) has no comments; the living description is cpeterso [8439614](https://news.ycombinator.com/item?id=8439614). A title search for Facade hit the English word. Search Mateas in payloads. Versu as a token collided with "versus." Prom Week was not hunted. LambdaMOO economics: sunir [2794327](https://news.ycombinator.com/item?id=2794327) points at papers and then says the bibliography rotted. Habitat story [37977632](https://news.ycombinator.com/item?id=37977632) returned television criticism in its longest comments; gregw2 [37985240](https://news.ycombinator.com/item?id=37985240) is the one that actually remembers Club Caribe. Krestianstvo's own note is [33122600](https://news.ycombinator.com/item?id=33122600). OpenCobalt's fragmentation is chriswarbo [14050649](https://news.ycombinator.com/item?id=14050649). Croquet's early pointer is Tichy [21740](https://news.ycombinator.com/item?id=21740).

**Explorable explanations and relativity.** Story [16071327](https://news.ycombinator.com/item?id=16071327), jules [16090042](https://news.ycombinator.com/item?id=16090042), is a careful rotation analogy for spacetime and was not made a find because find 53 already took variable-c. Active-essay titles ([1290562](https://news.ycombinator.com/item?id=1290562)) had no comments. The collection post is [12283929](https://news.ycombinator.com/item?id=12283929).

**Operating systems that were names more than threads.** Theseus-the-OS was not separated from the ship of Theseus; story [25741729](https://news.ycombinator.com/item?id=25741729) is philosophy plus a Dynamo JIT aside ([25743558](https://news.ycombinator.com/item?id=25743558)). House, the Haskell OS, had no title hit. QED-manifesto submissions ([19359439](https://news.ycombinator.com/item?id=19359439)) have almost no comments; the labour sentence used here is Someone [4829545](https://news.ycombinator.com/item?id=4829545). Singularity's "source available" note is youdontknowtho [21994270](https://news.ycombinator.com/item?id=21994270). Phantom's full ratchet is kstenerud [30284277](https://news.ycombinator.com/item?id=30284277); the catalogue used the opening sentences.

**Urbit, read for the spec and not the costume.** The sentence used is [6441181](https://news.ycombinator.com/item?id=6441181). ianbicking's list is [27270504](https://news.ycombinator.com/item?id=27270504). Jets as a proof obligation are talked around and not extracted. Stories [8578151](https://news.ycombinator.com/item?id=8578151), [6438320](https://news.ycombinator.com/item?id=6438320), [27268462](https://news.ycombinator.com/item?id=27268462) are mostly the other argument. A `hasToken` filter for jet inside those stories is the next query, not another sort by length.

**Scuttlebutt's long comments are about something else.** Story [16877603](https://news.ycombinator.com/item?id=16877603): zeveb [16880304](https://news.ycombinator.com/item?id=16880304) is SPKI, strypey [16948110](https://news.ycombinator.com/item?id=16948110) is moderation. The protocol sentence used here is adkadskhj [25715868](https://news.ycombinator.com/item?id=25715868) on [25713830](https://news.ycombinator.com/item?id=25713830).

**Soviet cybernetics beyond the two comments used.** Glushkov is aomurphy [11615422](https://news.ycombinator.com/item?id=11615422). Cybersyn is sanxiyn [4683396](https://news.ycombinator.com/item?id=4683396) and draggnar [2862575](https://news.ycombinator.com/item?id=2862575). rdtsc on Gosplan is [10680999](https://news.ycombinator.com/item?id=10680999). The "stillbirth of the Soviet internet" submission is [12201685](https://news.ycombinator.com/item?id=12201685). Story [23987760](https://news.ycombinator.com/item?id=23987760) was mined by length and the long comments were not about the network. A token filter inside that story is still worth doing. Twitter search for "glushkov" returns a different person; do not use it.

**Dynamicland and Victor, the argument about vagueness.** westoncb [15966013](https://news.ycombinator.com/item?id=15966013) on [15962730](https://news.ycombinator.com/item?id=15962730). Uehreka [41449627](https://news.ycombinator.com/item?id=41449627) on why it is not released. jf [41452752](https://news.ycombinator.com/item?id=41452752) is the wish/claim sentence, and the excerpt used stops at the wish; fetch the rest of that comment before quoting past it. Learnable Programming's scale complaint is jules [4578339](https://news.ycombinator.com/item?id=4578339). jerf on the attempted vision is [34489489](https://news.ycombinator.com/item?id=34489489).

**OpenWorm's founder, past the opening.** tgbusbice [36731156](https://news.ycombinator.com/item?id=36731156) continues into hypervectors and a fly connectome. api [36631549](https://news.ycombinator.com/item?id=36631549) continues into why he laughs at uploading. Both are longer than the sentences used.

**Zones, past the budget.** jerf [24869467](https://news.ycombinator.com/item?id=24869467) continues into why the Powers last about ten years. [24872154](https://news.ycombinator.com/item?id=24872154) labels his own gating claim as interpolation. The catalogue used both and left the rest.

**Twitter is a trap on common words.** Computronium, gevulot, Coyotos, and the Meaningness Eurisko thread were real. Dynabook, barrelfish, glushkov, cheela, and flyspeck as bare tokens returned merchandise, fish, a different person, and idiom. Bind `bucket_date`. Demand `NOT startsWith(text, 'RT @')`. Rank rare technical tokens by time, not by likes.

**Method notes that will save the next hunter a day.** `word_count` is often null; filter on `length(payload)`. `parent_hn_id` is only the direct reply; essays live under `story_hn_id`. The longest comment in a story is often off topic; follow a long pull with `hasToken` inside the story. `ORDER BY comment_count` on a title scan returns the famous thread, which is frequently the wrong thread. `embeddings.hackernews_items` was not queried. Kagi was not needed. Scry's `max_seconds` must be an integer. Do not pass a separate limit argument beside a SQL `LIMIT`.



