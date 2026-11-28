# 07 — What do all of these need? (Claude lane, 2026-11-27)

## 0. What was read, and how the count was made

**Catalogues.** Eleven read whole, entry by entry: 01, 04, 11, 12, 14, 15, 22, 23, 24, 25, 35. One read in two grains: 03 finds 1–45 whole; 03 finds 46–102 by heading and the paragraph that carries the archived post (the hunter's proposal paragraph was skipped; I ran short of room, and by then the coordinator's correction had made that paragraph the part to discount anyway). 02 is a 12-line stub with no finds. Total tagged: **838 finds**.

**Method.** Each find got one to six tags from a 43-word vocabulary of machinery (appendix A). Tags come from what the quoted poster, novel or abandoned system wanted, not from the hunter's "crack" paragraph. This follows the coordinator's mid-run correction, and I applied it to my own family's file too: Astra wraps every find in a blinded referee with held-out data; Kimi wraps every find in "an obend dialect proved in Lean, lowered to GPU and RTL, logged in fn"; Devin attaches "gates"; the Claude file (04) attaches "the kernel checks it and a swarm does the labour". None of those four wrappers was counted. The full per-find tags are in appendix B so the table can be re-derived or disputed line by line.

**Families.** Astra = 03, 11, 12, 14, 15 (389 finds). Kimi = 01, 22, 23, 24, 25 (324). Claude = 04 (65). Devin = 35 (60). The table gives each tag's share within each family, because a tag that is 29% of one family and 5% of another is that family's habit or that family's assigned hunting ground, not agreement.

**Existing systems.** All eight (obend, fn, svenvs, qsag, resequence-rs, don, chreatures, cv) were audited from source by three sub-agents I briefed (read-only, every claim with path and line); I did not open those repositories myself. Their reports say where they read statements and where only headers; the third relayed don, chreatures and cv from its own forks without re-opening their cited lines. Nothing was built or run, so "proved" below means "a theorem with that statement is in the source", not "it checks". Of the three `obend-and-dregg` documents I read only the section headings, and of `EMBER-SPIRIT.md` the three named slices. I did not read obend's `AMBITION.md`, `NEXT-MATHEMATICA.md`, `PHYSICAL.md`, the whatember map or strand 29. Section 3 therefore rests on source audits, not on those documents, and section 6 disagrees with documents only where a heading or a quoted line is enough to do so.

**What the tags cannot show.** They are one reader's judgment, made once, at about three tags per find. A second reader would move individual finds. The large contrasts below (20% against 3%) would survive that; differences of a few points would not.

## 1. The census

838 finds. "Cats" is the number of catalogues (of 12) in which the tag appears. Family columns are the share of that family's finds carrying the tag.

| # | Machinery | Finds | % | Astra | Kimi | Claude | Devin | Cats |
|---|---|---|---|---|---|---|---|---|
| 1 | **PHYS** a continuous-physics solver for one specific domain | 167 | 19.9 | 21 | 20 | 22 | 10 | 12 |
| 2 | **INHAB** inhabitants with their own knowledge, institutions, generations | 153 | 18.3 | 20 | 14 | 6 | 47 | 12 |
| 3 | **PLAY** a human can play, hear or walk through it | 144 | 17.2 | 29 | 5 | 9 | 15 | 12 |
| 4 | **KER** a proof kernel refereeing formal statements | 117 | 14.0 | 14 | 11 | 43 | 0 | 11 |
| 5 | **TIME** time as structure: rates, delays, causal order, branches, rewinds | 115 | 13.7 | 16 | 12 | 0 | 22 | 11 |
| 6 | **PROV** every value linked to the events or evidence that produced it | 113 | 13.5 | 10 | 17 | 12 | 18 | 12 |
| 7 | **HYP** a kept set of rival hypotheses or worlds against observations | 112 | 13.4 | 18 | 10 | 11 | 5 | 12 |
| 8 | **IMG** a persistent image that carries state for years and is changed live | 105 | 12.5 | 9 | 16 | 5 | 25 | 12 |
| 9 | **BODY** an agent whose particular senses and actuators matter | 84 | 10.0 | 12 | 9 | 8 | 10 | 12 |
| 10 | **ACCT** a ledger of conserved quantities enforced at every interface | 83 | 9.9 | 8 | 11 | 5 | 25 | 12 |
| 11 | EXT inhabitants add kinds, rules, verbs, institutions while it runs | 81 | 9.7 | 9 | 9 | 0 | 25 | 10 |
| 12 | CAP held, attenuable, revocable rights | 78 | 9.3 | 4 | 13 | 5 | 25 | 11 |
| 13 | VIEW per-observer view; who could have known what, when | 78 | 9.3 | 13 | 5 | 5 | 15 | 12 |
| 14 | CORP ingest of a real archive, scan set or measurement corpus | 77 | 9.2 | 7 | 10 | 25 | 0 | 10 |
| 15 | NET mutually untrusting parties converge on shared state | 69 | 8.2 | 7 | 9 | 3 | 18 | 12 |
| 16 | WET a physical or wet-lab build is part of the thing | 68 | 8.1 | 4 | 15 | 5 | 0 | 10 |
| 17 | POP population with heredity and lineage record | 68 | 8.1 | 10 | 6 | 8 | 13 | 12 |
| 18 | ECON market, mechanism, price, institution | 66 | 7.9 | 8 | 8 | 2 | 17 | 11 |
| 19 | LOG replicated or delay-tolerant message history between separated parties | 62 | 7.4 | 9 | 5 | 5 | 13 | 12 |
| 20 | SEM formal semantics for a foreign notation or artifact | 62 | 7.4 | 9 | 4 | 11 | 10 | 12 |
| 21 | ALT the same scenario under swappable rule sets | 59 | 7.0 | 9 | 4 | 2 | 15 | 10 |
| 22 | DIST distributed algorithm under faults or liars | 55 | 6.6 | 5 | 9 | 3 | 7 | 12 |
| 23 | LAW discrete laws stated once and run at 10^6+ cells or agents | 54 | 6.4 | 6 | 6 | 11 | 7 | 11 |
| 24 | SELF self-description, reflection, self-reproduction | 51 | 6.1 | 7 | 6 | 2 | 3 | 11 |
| 25 | RTL the product is a machine design | 46 | 5.5 | 5 | 7 | 6 | 0 | 11 |
| 26 | PROB probability carried as data | 44 | 5.3 | 5 | 6 | 0 | 7 | 11 |
| 27 | LOD two grains of one world kept consistent | 36 | 4.3 | 3 | 6 | 0 | 7 | 10 |
| 28 | CERT untrusted search plus a small checked certificate | 35 | 4.2 | 5 | 2 | 11 | 0 | 10 |
| 29 | DET bit-identical replay from seed and input log | 35 | 4.2 | 3 | 6 | 5 | 0 | 7 |
| 30 | LANG a language invented or bootstrapped between agents | 34 | 4.1 | 7 | 1 | 2 | 3 | 10 |
| 31 | PROJ several editable projections of one structure | 32 | 3.8 | 3 | 6 | 0 | 0 | 7 |
| 32 | CLOS closure / fixed point over a parts-and-processes graph | 28 | 3.3 | 2 | 4 | 6 | 2 | 8 |
| 33 | ELAB prose or drawing to formal, stopping at gaps | 25 | 3.0 | 1 | 4 | 8 | 5 | 10 |
| 34 | BYTE reconstruction checked against an original artifact | 24 | 2.9 | 2 | 4 | 2 | 2 | 10 |
| 35 | IVL validated numerics | 23 | 2.7 | 4 | 2 | 2 | 0 | 8 |
| 36 | ZK succinct or zero-knowledge proof, commitment | 23 | 2.7 | 2 | 4 | 3 | 3 | 9 |
| 37 | MORPH checked interpretation between formal theories | 20 | 2.4 | 2 | 2 | 3 | 3 | 11 |
| 38 | CTRL controller synthesis with a stability argument | 15 | 1.8 | 0 | 3 | 8 | 0 | 6 |
| 39 | OTHER none of the above | 14 | 1.7 | 2 | 2 | 0 | 0 | 5 |
| 40 | ML a learned model in the loop | 13 | 1.6 | 1 | 1 | 9 | 0 | 7 |
| 41 | SWARM the thing is intrinsically crowd labour | 9 | 1.1 | 0 | 0 | 12 | 0 | 2 |
| 42 | DIFF differential testing against an oracle | 5 | 0.6 | 0 | 1 | 2 | 0 | 4 |

Finds named per tag: appendix B lists every find's tags; the rarest tags are named here.

- **DIFF (5):** 04.41 CAS audit, 15.60 emulator-in-emulator, 22.58 N-version computers, 22.59 universal reverse engineering, 25.35 Arkanoid surrogate.
- **CTRL (15):** launch loop three times (04.9, 22.36, 24.5), space fountain twice (23.39, 24.6), Ringworld and megastructure stability (04.8, 24.8), Rocheworld sail (04.6), stellar engines and star lifting (23.37, 24.14), orbital-ring shell (24.7), bush robot (04.25), hurricane steering (04.33), RMPL spacecraft (11.32), communication as control (01.56).
- **ZK (23):** gevulot (04.15), verified planner (04.31), mental-poker expedition (12.61), Dark Forest cartographers (15.63), the cypherpunk block (23.24–29, 23.42; 03.97–99, 03.102), Cybersyn with an anti-oppression constraint (23.21), opaque artifacts (35.17), user-hosted worlds (35.21, 25.29), one-life identity (25.55), measured avatars (25.56), alien trade (24.38), type-checked ZK (11.66).
- **ELAB (25):** Evidence Algorithm, Arnold's Problems, Analytical Engine, world compiler, Cyc (04.48, 04.49, 04.59, 04.5, 04.62); myth-to-world compilers (25.41, 35.41); programming by demonstration (11.10, 03.65); GRAIL notebook (03.5); PDEQSOL and phase-field compilers (23.49, 24.54); Curry–Howard–Montague (01.29).
- **DET (35):** eleven are the tool-assisted-speedrun and reconstruction block (25.32–39, 15.55–57); the rest are time-travel engines (25.18, 25.20, 01.16), Autoverse (04.1, 22.12), Croquet (22.4), browser replay (22.52), fork-at-a-probe experiments (14.6, 15.32).

### What the count says

**1. The single most-needed thing is not shared machinery.** PHYS is first, at a fifth of all finds, and it is the only top-ten tag that is level across Astra, Kimi and Claude (21, 20, 22). But the 167 finds want about twenty different solvers: self-gravitating rotating fluids, relativistic particle-in-cell, reactive molecular dynamics, neutron transport, wave acoustics, spectral radiative transfer, rigid-body contact, phase-field, cryo-EM forward models. What they share is a habit (cross-check two discretisations) and three small things (units, a conservation ledger, interval enclosures). 106 finds need PHYS, WET, CTRL or RTL and nothing from the inhabited-world group at all.

**2. The second most-needed thing is someone living inside.** 347 finds (41%) carry at least one of INHAB, VIEW, BODY, POP, EXT, LANG. INHAB pairs most often with PLAY (40 finds), VIEW (36), TIME (31), IMG (29), EXT (27). This is the largest group that does share machinery, and section 2 argues it shares one piece, not six.

**3. History is the third.** 327 finds (39%) carry TIME, LOG, PROV, DET, LOD or IMG.

**4. Family skew to distrust.** PLAY is 29% of Astra and 5% of Kimi: Astra turns everything into a playable. KER is 43% of the Claude file and 0% of Devin: the Claude lane was sent to mathematics. WET is 15% of Kimi and 4% of Astra. INHAB is 47% of Devin, which was a MUD-Dev crawl. CAP is 25% of Devin, 13% of Kimi, 4% of Astra; some of Kimi's is its habit of writing "capability-secure", though I tagged only where the source was about authority (KeyKOS, Szabo's liens, Barbour, Yospe's "the AI will have the same limits as a player").

**5. What recurs because independent hunters hit the same primary post.** This is the agreement worth having, and there is a lot of it. Egan's Autoverse appears in five files (04.1, 14.5, 22.12, 24.22, 12.58) and *Incandescence* in three (14.32, 12.69, 24.27). Yospe's PhysMUD in two (25.5–8, 35.49). The Dwarf Fortress myth plan in three (25.41–43, 35.41–43, 15.41). Koster on Ultima Online in three. Kay on Robot Odyssey in two (15.45, 12.63). Crawford's Deikto in two (15.26, 11.43). Utility fog in five, the launch loop in three, the 1980 NASA seed in three, Xanadu in three, OGAS in three, Nomic in two, khipu in three, OpenWorm in three, Miegakure in three, HyperRogue in four, the Primer in three, Lincos first contact in three, time-travel roguelikes in two, ethics inference in two, Organelle's shared dreams in two, Croquet in three, MONIAC in two, nomography in two, Oramics in two.

**6. What almost nothing needs.** The machinery the workshop has already built ranks low when counted from what the posters wanted: bit-identical replay 4.2%, laws-once-at-scale 6.4%, machine design as product 5.5%, succinct proofs 2.7%, prose-to-formal elaboration 3.0%, validated numerics 2.7%, differential testing 0.6%. A proof kernel is 14%, but 79 of those 117 finds are pure mathematics that need Lean and Mathlib as they are and nothing else on this list. DET is undercounted as a *want* because it is a *means*: 202 finds carry DET, TIME, LOG or LOD, and most of those need some replay. They need replay of one world on one kind of machine; only the speedrun block and Kimi's wrapper ask for agreement across CPU, GPU and FPGA.

**7. The brief's own examples.** Of the seven examples of machinery in the brief, one was retracted (the referee). Of the other six, four are things obend or its neighbours already claim (bit-identical step, laws once on a GPU, sealed ground truth, an elaborator that stops at gaps) and they score 4%, 6%, folded into VIEW, and 3%. The two that are not yet built anywhere here (a per-observer record of who could have known what and when; bodies with different senses) score 9% and 10% and sit in the largest cluster. The examples were drawn from the stack; the finds point somewhere else.

## 2. The shapes

### Pieces that are really one piece

**A. The percept log.** VIEW, the in-world half of HYP, "sealed ground truth", fog of war, hearsay, testimony, alibis, and the knowledge half of BODY are one piece.

- *Data structure.* For each inhabitant, an append-only list of entries `(tick, kind, payload digest, cause)` where kind is `sensed` or `told`, and cause is the id of the world event that was sensed or the message that was received. Nothing else is ever handed to the inhabitant's controller. The world keeps no "what P knows" table; P's knowledge is whatever is derivable from P's log.
- *Operations.* `observe(world, body, law) → percepts` appended each tick; `tell(from, to, payload)` appends to the receiver; `could_have_known(P, fact, t)` is reachability in the causal graph (piece B) from the fact's event to any entry in P's log at or before t; `indistinguishable(P, w1, w2)` is equality of the two logs.
- *Cost.* Per tick, the size of the visible set per observer. Storage grows with percepts, not with world state. `could_have_known` is one backward reachability query, bounded by the ancestor cone of the fact.
- *Owner of the meaning.* The law: the observation function is a clause of the world's law and depends on the body (an electric fish, an echolocator, Dichronauts' sider and walker, a ministry that sees only reports).
- *Failure.* Leak by pointer: the controller is handed an entity id, a global clock, a scheduler order or an error message that encodes hidden state. Wilson in 1998 (35.2): "he might mistake someone else for Tom later"; the easy implementation "leaks perfect engine identity into cognition". The second failure is the god-view convenience API that every debugging session will want to add.
- *Finds that are this piece and nothing more exotic.* Koster's farmer who needed "knowledge at one step remove" (15.42); "what each investigator could have known" (15.33); "who could have heard which line" (15.52); Seeing Like a State (12.13); OGAS with ministries that can lie (03.7, 12.33); the deposition (15.14); oral history (25.45); prejudice with a transmission history (35.1); hide every number (25.13); the Splinter (14.32); the Foundation archaeology game (12.11).
- *Gevulot is this piece with two additions:* the observation function is negotiated between the two parties per interaction, and the host is untrusted so the percept must come with a proof. The first addition is piece A plus piece D. Only the second is cryptography.

**B. The causal record.** PROV, LOG-as-history, "never fake the history", object biographies, causal courts, transclusion, blast radius, slicing, and the retroactive half of TIME are one piece.

- *Data structure.* A content-addressed directed acyclic graph of events. Each event names the entries it read, the entries it consumed, the entries it produced, and the law clause that licensed it. State is a derived cut of this graph, never the primary object.
- *Operations.* `append`; `ancestors(e)` (why did this happen, who arranged it); `descendants(e)` (what breaks if this changes); `fork(cut)` shares the prefix; `edit(e)` recomputes exactly the descendant cone; `merge(h1, h2)` is union when the two cones touch disjoint entries, otherwise it returns the first pair of events that consumed the same entry.
- *Cost.* Append is proportional to the event's read and write set. A retroactive edit costs the descendant cone, not the length of history. Storage is the whole history unless a compaction rule says which ancestors may be dropped, and dropping them is exactly what destroys provenance, so compaction must be a visible, lawful event (35.57: no hidden item deletion).
- *Owner.* The world. No participant owns the record; participants own entries in it.
- *Failure.* An event that reads state it does not name. One such read (a global variable, wall-clock time, iteration order over a hash map) makes ancestors wrong and edits unsound, and nothing fails loudly.
- *The archive finds use the same structure with a different leaf.* A cuneiform translation "with provenance down to the sign" (04.52), the Herculaneum edition where contesting a letter recomputes the readings (14.55), semantic citations (22.43), Xanadu (01.26, 23.1): each is a derivation graph whose leaves are observations of a physical artifact. Adams' rule (25.47) and the tablet reader's complaint (04.52, "proofreading hallucinated translations is more difficult than just doing the translation yourself") are the same demand.

**C. The ledger.** ACCT, CLOS, the accounting half of ECON, mass and energy budgets, "no hidden restocking", and the industrial-closure proofs are one piece.

- *Data structure.* A multiset of typed entries, each with a conservation class: `conserved` (created and destroyed only by named law clauses), `copyable` (information), or `right` (piece D). Processes are rewrite rules that consume and produce entries. This is a coloured Petri net. Ceptre (15.27) is this, as a linear logic.
- *Operations.* `fire(rule, inputs)`; `balance(class, region)`; `closure(seed, rules)` is the least fixed point of what can be produced; `cut(target)` returns the smallest missing input set when closure fails.
- *Cost.* Firing is proportional to the rule's arity. Closure is polynomial in rules times kinds for the reachability question and NP-hard as soon as rates and capacities matter (14.23 asks for exactly the hard version).
- *Owner.* The law declares which classes are conserved. Koster's sheep failed because wool was conserved and the incentive to hoard it was not modelled (35 preface, 35.36): the ledger was right and still not enough.
- *Failure.* A faucet or sink outside the ledger: respawn timers, garbage collection, "teleporting mass" (25.58).
- *Looks alike and is not:* closure of a real machine shop (04.19, 04.20, 14.21, 22.53, 24.1). The fixed-point computation is identical. The content, thousands of real processes with tolerances and wear, is a corpus-and-physics problem that the ledger does nothing to supply.

**D. The held right.** CAP, institutions as machines (35.33 companies, 35.39 player-character-institution as distinct principals, 35.9 succession as transfer law), BYOI (25.7), gods as processes with bounded powers (25.9, 25.42), Szabo's lien that must extinguish (23.25), KeyKOS (23.30) are one piece.

- *Data structure.* An unforgeable entry in the ledger naming an operation, a target and a holder; derivation edges record who attenuated it from what. A principal is whatever holds rights: a player, a character, a company, an artifact, a god.
- *Operations.* `invoke`, `attenuate`, `delegate`, `revoke` (walks the derivation edges), `transfer`.
- *Cost.* Invocation is a lookup. Revocation is the size of the derivation subtree.
- *Owner.* The grantor, until transfer.
- *Failure.* Ambient authority: any operation reachable without presenting a right. The second failure is the one Szabo names: a right that cannot be made to end.

**E. The inhabitant.** BODY, INHAB, "NPCs and players are the same class" (Yospe, 25.8), possession (15.38, 35.56), bring-your-own-intelligence (25.7), offline delegation (25.60, 35.30) are one piece, and it is a record with four fields: a body (an observation function and an action set), a controller (anything that maps a percept log to proposed actions: a human, a model, a 165,122-neuron connectome, a script), a set of held rights, and a percept log. Swapping the controller behind a fixed body is possession. Swapping the body under a fixed controller is 11.61 (the ballet that survives a new body) and 22.15 (connectomes with alien senses).

- *Failure.* The controller is given more than the body can sense, or acts other than through the body. Rain World's author saw it (15.39): a shared input scheme "would erase what makes the bodies different".

**F. Law as an entry.** LAW, ALT, EXT, the myth compiler, spells as programs, player-run courts, Nomic, and "rewrite metaphysics while the world runs" are one piece: the rules are themselves entries in the ledger, with events that depend on them, so that changing a rule is an event with a descendant cone like any other.

- *Operations.* `enact(rule, right)`; `repeal`; `swap` across a fork (ALT); `dependents(rule)` (25.43: "a dependency graph from laws to objects and history").
- *Cost.* Changing a rule costs recomputing everything it licensed since, unless the change is declared prospective.
- *Owner.* Whoever holds the right to enact, which is itself an entry. That is the whole of Nomic (12.40, 22.5) and Agora's three game states (03.48).
- *Failure.* A rule that can enact itself more rights than it was granted; the "give me infinity points" amendment.

### Pieces that look alike and are not

- **Lazy pasts and causal pasts.** Four families of finds want a world whose unobserved regions are not computed until asked: PhysMUD's camera (25.6), finishing a civilisation's past on first contact (15.23), digging backward from a consequence (15.34), reality that regresses when unwatched (35.51), a billion citizens until someone becomes a person (11.67), the Autoverse without free computing (24.22). Adams wants the opposite (25.47): "Faking the histories ... maybe leading to inconsistencies". Both are a causal record. In the lazy one, some events are marked *sampled under the constraint of every percept already logged*, and the sampler can fail (the constraints may be unsatisfiable) or be biased by repeated queries. The choice costs this: an eager world pays compute for regions nobody sees; a lazy world pays a constraint solve at each first observation and must carry, forever, which facts were witnessed and which were filled in. They cannot be mixed silently, because the percept log is what makes a sampled fact binding.
- **One present and no present.** The speedrun block, lockstep netcode (25.28, 25.29) and Autoverse want a total order of ticks: cheap replay, one hash per tick. Thirty-odd finds forbid a global present: the commonwealth with no galactic present (12.16), reference frames as servers (15.31), local-first worlds (35.22), cheela correspondence (14.35), relativistic finance (24.45), the scheduler that must not become a weapon (35.25). A partial order with finite propagation speed serves both, at a price: replay must be the same under every linearisation, which is a confluence obligation on the law for space-like separated events. Where the law cannot meet it, the world needs a tie-break and that tie-break is physics the inhabitants can measure (03.6, the C64 circle: "if you do this exactly, you have something stable").
- **A static kernel and an extensible world.** LAW wants 10^9 cells per second, which means a fixed schema compiled ahead of time. EXT wants inhabitants to add verbs, materials and institutions while it runs (15.3: "every class of constructable object will have yet more qualities that every material in the game needs to have"). The Scheme/Erlang experiment in 11.68 died on exactly this: immutable shared environments against redefinition at the REPL. The choice costs either interpretation (slow) or recompilation with migration of live state at every law change. LOD is the usual escape (fast kernel below, slow rules above) and it reintroduces the consistency obligation of the first bullet.
- **Inverse problems inside and outside.** HYP inside a world (which of two caves is this, 15.18) has a truth and a known forward law. HYP on the ice core, the neutrino detector or the palimpsest (14.47, 03.36, 04.56) has neither: the forward operator is the contested physics. The data structure (a set of live hypotheses with the evidence for each) is shared; the expensive part is not.
- **Log as history and log as post.** fn-style delay-tolerant transport and a world's own history are both hash-linked records. In the first, incompleteness is the normal state and the question is what a party has received. In the second, the record is complete by construction. They coincide only when the world itself has no global present; then each party's received set *is* its percept log.
- **Projection and view.** PROJ (intentional programming, zoomable code, GRAIL notebooks) and VIEW both compute a presentation from one structure. A projection is editable and its user is trusted to see everything; a view is a restriction. Building projections out of the view mechanism would put an access check in every editor keystroke for no reader.

### Machinery that stays separate

KER/CERT/IVL (a small checker plus untrusted search) is one coherent piece, already well supplied by Lean and by obend's judges, and used mostly by finds that need nothing else. PHYS is not a piece. WET is not software. LANG (34 finds: phoneme-level sound change, pidgins, Lincos) needs agents that can learn, which is supplied by models and not by any substrate.

## 3. Against what exists

Sources: sub-agent audits of obend, fn, svenvs, qsag from code, with paths. Paths under obend are relative to `/Users/ember/dev/obend/lean/Obend/`.

| Piece | Supplied in fact | In name, not in fact | Absent |
|---|---|---|---|
| **A. Percept log** | obend: a real non-interference theorem over a capability-reachability model, `frustum_noninterference` (`Vault/FrustumMembrane.lean:421-424`); a two-run hyperproperty over the core machine (`Run/HyperLaw.lean:301-304`). fn: per-consumer selection by grant and registration edge, in a reference model (`/Users/ember/dev/fn/books/consumer-model.lisp:82-130`). qsag: selective disclosure and one-time coupons that erase (`crates/qsag-cred/src/capability.rs`, `crates/qsag-quorum/src/volatile_coupon.rs`). | obend `fog_of_war_noninterference` is `:= hagree`: the hypothesis is defined as the conclusion (`Vault/Projection.lean:108-133`). fn `fn2-connection-privacy` and `fn2-authority-served-enforced` are registered obligations, not theorems (`books/owed-conn.lisp:324`, `books/owed-authority.lisp:395-417`). | A per-inhabitant log of what was sensed and told, anywhere. No principal or label in obend's `Term`. "gevulot", "declassify": no hits in obend. |
| **B. Causal record** | obend: a generic replayable log, `structure Machine (W O) where step : W → Bytes → Except String (W × O)`, with `state_eq_replay_log`, `recover_eq_replay_prefix`, `checkpoint_is_cache` (`Vault/Log.lean:534-775`); fork and stitch with `stitch_atomic`, `stitch_double_spend` (`Run/Fork.lean:279, 426`); machine snapshots with a proved bijective codec and content id (`Core/HeapImage.lean:3653, 3748, 3916`). qsag: MAC-chained journals with an external monotone anchor and proved no-reuse under crash and rollback, over a Lean POSIX model (`lean/Qsag/Exec/PosixCrashWal/CeremonyJournal.lean:1703, 1774, 1798`). fn: a seeded fault simulator with trace replay (`sim/prng.lisp:36`, `sim/check-envelope.lisp:218`). | fn durability: `fn2-commit-ack-implies-recoverable` is stated exactly and owed (`books/commit-durable-all.lisp:8528`); of 129 owed sites, 21 are discharged and all 21 are pool and transport accounting. fn "delay-tolerant": NNTP store-and-forward is in the grammar; Bundle Protocol is design text (`docs/e-surface.md:617`). fn log entries carry author, payer, grant fields that the packer writes as 0 (`books/commit-format.lisp:109-117`). | All three logs are a **total order of opaque turns**. None records which entries an event read. So `ancestors`, `descendants` and cone-bounded edit do not exist. obend: "Out of scope: replaying a log under a changed step" (`Vault/Replay.lean:83-84`); no rewind. No multi-writer merge that runs: fn's is a list model with the claim owed; obend's networking crates were deleted in the last three weeks. No cross-party fork evidence in any of them. |
| **C. Ledger** | obend: linear and affine quantities in the type system and a non-shareable `custody` type (`Core/Ty.lean:8-47`); runner tokens that are spent once, with refusals that name the missing fact (`Run/Runner.lean:62-116`, `Slot/Protocol.lean:62-65`). fn: proved pool, ops-credit and borrow conservation (`books/pool.lisp:1612`, `books/ops-conservation.lisp:2267`). | | Closure and cut. A ledger general beyond chemistry: obend's world is a fixed Lean structure of pages, grants, forms (`Vault/Store.lean:105-119`); chreatures' `ecology-core` is the one real conserved store (section 3b). |
| **D. Held right** | qsag: bearer capabilities with caveat chains, offline attenuation, revocation by non-membership, presented in zero knowledge; a macaroon verifier characterised in Lean (`lean/Qsag/Custody/MacaroonAttenuation.lean:413`). fn: principals and grants with revocation as a retained event (`books/authority-schema.lisp:16-60`). obend: reflection gated by a grant. | fn enforcement owed. | Rights held by anything other than a login: a character, a company, an artifact. Extinguishment proofs. |
| **E. Inhabitant** | chreatures: the one real body. `NativeFlyWorld::{sample, advance}` with a fixed 6,120-input, 92-output contract over MuJoCo (`/Users/ember/dev/chreatures/native/fly-world/src/host.rs:1761, 2326`), and a controller that structurally receives only a 512-wide latent and its own previous context (`native/resident-runtime/src/lib.rs:95-121`). don: `PlayerState { explored, visible, memory: BTreeMap<EntId, Sighting> }` in the arena model (`/Users/ember/dev/don/crates/don-ai/src/arena/world.rs:452-493`). obend: none; one activity that yields a plan and waits (`Core/Term.lean:424-465`). | svenvs "embodiment" is a boolean attestation conjoined with a semantic proposition (`embodiment/embodimentScript.sml:11-35`); "cartpole" is a one-dimensional integer drift (`cartpoleScript.sml:27-36`). don's arena `Obs` is documented as fog-limited with "no back-door to `World`" and has `pub world: &'a World` (`crates/don-ai/src/arena/obs.rs:67`). chreatures bodies cannot differ in senses: `Body` is a fixed shape (`native/browser-world/src/fly_types.rs:35-54`). | A body interface whose sense set is data. A sighting history (don keeps only the latest sighting per entity). |
| **F. Law as entry** | svenvs: the one real theory of gated change, `sound_certifier`, `cgate`, `ratchet_stream` with converses (`certifierScript.sml:84-262`), and an N-swap simulation theorem for CakeML compiler replacement (`selfUpgrade/selfUpgradeMultiSwapScript.sml:219-237`). obend: holes as contextual metavariables with a machine refusal that names the hole (`Core/Machine.lean:61-62, 136`), protocol holes with interfaces (`Slot/Protocol.lean:79-104`). | svenvs "frozen checker" is an uninterpreted predicate with assumed soundness; its concrete instance accepts exactly one build (`selfproverConcrete/selfProverConcreteScript.sml:63, 86`). obend upgrade modules exist as lens theory; the deployed log does not replay under a changed step. | Rules as data with recorded dependents; a rule change as an event. |
| **Fast kernel (LAW)** | obend: fixed-length 64-bit word arrays lowered to a GPU model and an RTL model with a proved equality between the two (`Hardware/Square.lean:674-679`); RADV's compiled output certified against the graph (`Hardware/Gpu/Rdna2/Certified.lean:93-101`); one bitstream proved to realise one 8×8+16 multiply-accumulate on every trace (`Hardware/Fabulous/Mac8.lean:67-75`). Evidence of scale: an NTT at 2^20 elements. | "One definition to GPU, RTL and bitstream" holds for `ArrayGraph`, not for obend programs: `compileTerm` returns `none` on `lam`, `fix`, `record`, `case`, `perform` (`Hardware/Compiler.lean:264-267`), and its soundness is against a 64-bit evaluator defined beside it, not against the core step relation. The repository proves its own wrapping compiler wrong on `0 - 1` (`Lower/Proofs/Hardware.lean:57`). "Silicon elaborator": the flagship theorem lowers a one-word `tag == 1` comparison after Lean has already run the kernel check (`Lower/Proofs/SiliconKernel.lean:98-149`). | Any tick, carried state, cellular automaton, particle system or agent population on the GPU or RTL path. Stencils are one-dimensional. No floats, no reals, no RNG, no units. No theorem or test that a multi-tick world hashes the same on CPU, GPU and RTL. |
| **Checker (KER/CERT)** | obend: 0 `sorry`, 0 `axiom` in 655,741 lines; `checked_runBounded_no_refusal`; interval, Taylor, sum-of-squares and Gröbner judges over rationals. qsag: R1CS-plus-lookup proof system with in-circuit recursion (`crates/qsag-agg/src/zk_hem/relation.rs:906`, `recursive_ivc/tree.rs:233`); 28 leaf kernels proved at ELF level. | qsag recursion has a fixed leaf (the committee relation); it is not a general step prover and there is no VM. obend's STARK module says of itself that "the historical Zk API name does not imply statistical hiding". | A proof of one step of any world. |

### 3b. resequence-rs, don, chreatures, cv

These four are where the documents and the catalogues expect pieces A, B and E to be found. By source they supply less than the catalogues assume, and one of them supplies something nobody mentioned.

**resequence-rs** (`/Users/ember/dev/resequence-rs`, 1,641 lines of library). *In fact:* a per-entity sorted vector of `(tick, lifecycle, full clone of state)` with binary-search read and O(n) insert at any tick (`src/entity.rs:105-125`); moving read cursors with fractional speed (`src/timewave.rs:75-97`); a split between slot id and stable name across temporal copies (`src/timeline.rs:77-91`). *In name:* "engine", "propagation", "paradox detection", "fork timelines", "replay". The state trait is a bare marker, `pub trait EntityState: Clone + Default {}` (`src/entity.rs:16`), so there is no rule to re-run and a past insert is simply shadowed by later events. Wave propagation copies a cache that no read path uses (`src/lib.rs:374-428`). Paradox detection is a loop in an example (`examples/paradox.rs:84-164`). `Engine` does not derive `Clone`, so it cannot be forked; iteration is over default-hashed `HashMap`s, so order varies per process. *For piece B:* it is a versioned value store. The thing piece B needs, a record of what each event read so that an edit recomputes its cone, is absent, because there are no events that read anything. Every catalogue entry that says "`resequence-rs` provides exactly the right substrate" (25.18, 01.16, 15.34) is describing a different program.

**don** (`/Users/ember/dev/don`, 753,376 lines of Rust). *In fact:* an in-process oracle that maps the retail executable and calls its functions beside the Rust ones, 25 cases, 19,022,634 trials, 0 mismatches (`schema/oracle-regression.json`); a reader for retail replay files with fifteen per-turn checksum channels; a one-traversal checksum-and-diff trait with `first_difference` (`crates/don-sim/src/checksum.rs:113-227`); a simulation-agnostic lockstep runner that records which channel diverged for which player (`crates/don-net/src/lockstep.rs:165-313`); fog as three bitmask planes over eight player slots (`crates/don-sim/src/systems/borders_fog.rs:225-538`); rules as a 717-field table with a mod overlay and a registry of named deviations from retail. *In name:* "a bit-exact reconstruction of a 2003 RTS checked against the original binary". The committed scoreboard compares 222,938 turns and matches retail on the static `rules` channel only; on `units`, `builds`, `leaders`, `goods`, `world`, `cities` and the aggregate it matches zero (`schema/replay-validation.json`). There are five world models, not converged (`STATUS.md:156-157`). `Sim` is deliberately not `Clone`; there is no fork, no rewind, no replay format for its own games; `save_sim` refuses most non-trivial states (`crates/don-sim/src/systems/save_load.rs:3578-3608`); the lockstep runner "never runs simulation commands". *For the pieces:* the oracle harness and the per-channel divergence record are real and reusable. A deterministic multi-tick world that an inhabited substrate could stand on is not here.

**chreatures** (`/Users/ember/dev/chreatures`). *In fact:* a 165,122-neuron, 25,563,197-edge continuous rate model (not spiking) on Metal and WebGPU with per-resident private state and validated snapshots (`native/metal-brain/src/bin/metal-brain-server.rs:570-642, 1245`); a MuJoCo fly body with 1,771 retinal sites and 807 body channels (`native/browser-world/src/fly_senses.rs:181-371`); up to 32 flies in one world coupled by rays, contact, wing sound and shared chemistry; `ecology-core`, a configuration-driven conserved-chemistry world with `prepare_step → WorldDelta → commit_step/abort_step` and a residual tolerance of 2e-9 (`native/ecology-core/src/world.rs:7, 433-452`). *In name:* "cognitive organs" (the organ is a 256-unit GRU, three small memories and a selector that injects 12 currents); "lifetime learning" (depress-only plasticity on 4,184 of 25.5 million edges); "replay" (one tick, same process, byte equality; across backends the gate is a 2e-5 tolerance); the README's Python run path, which by static reading cannot start against the current service. Three incompatible generations coexist at HEAD. Joined brain and body run 15–30 times slower than real time on an M2 Max; the longest committed joined life is 1.29 model seconds; the connectome arrays are not in this checkout. *For the pieces:* this is the nearest thing in the workshop to piece E, and `ecology-core` is the nearest thing to piece C. **Correction to my section 3 table:** piece C is not absent. `ecology-core` is a typed store of pools, regions, routes, organisms and packets with reactions as data and a prepare/commit step; it has no unit tests and is fixed to chemistry.

**cv** (`/Users/ember/dev/cv`, 363,358 lines of Rust). *In fact:* a transcript model with readers for 23 harnesses and writers for 14 (`crates/cv-core/src/ir.rs:75-117, 177-216`); transcript surgery with recorded provenance (`splice`, `rewind` to a message or to the tool result that shows a commit, `adopt`, `distill`) and a `lineage_edges` table; and the piece nobody cited: **an opt-in per-file observation record**, `file_versions(harness, session, agent, call, path, edit, base, blob, lo, hi)`, with `stale_reads(harness, session, agent, path)` returning files an agent last read at one content hash that a different agent has since overwritten (`crates/cv-core/src/state/schema.rs:361-366`, `crates/cv-core/src/events_workspace.rs:551-585`); staleness-conditioned claims with three-valued evaluation (`crates/cv-core/src/task/claims.rs:20-116`); hash-chained per-session receipts. That is piece A for one kind of fact (file contents), already written. *In name:* a general record of which agent had seen which message when; on this machine the store is at schema version 3 against source version 11, has no `file_versions` table, 0 receipts and 0 lane runs. `cv scry`, `cv prompts` and the MCP server have been removed from source (a test asserts they must not exist, `crates/cv/src/main.rs:2238-2256`); ember's global instructions still tell agents to use them.

**What changes in my answer.** Three things. First, piece B is further away than I wrote: neither replay log has read sets, and the program named for retroactive edits does not compute any. Second, the oracle discipline in `don` is real at the leaf and has not yet produced one matching dynamic turn; that weakens `don` as an example of a narrow thing that shipped and strengthens it as an example of how expensive an external oracle is. Third, the most developed fragment of the percept log in the workshop is in the session tool, pointed at agents and files, switched off.

### Where obend's shape helps, and where it is in the way

*Helps.* Three things, and none of them is the language. First, `Vault.Log.Machine` is generic in the world type: any deterministic `W → Bytes → (W × O)` gets replay, prefix recovery and checkpoints with proofs. Second, the runner's vocabulary of spent tokens, required facts and refusals that name what is missing is already the vocabulary of pieces C and D. Third, the snapshot codec gives a suspended computation a content id, which is what a migrating inhabitant's controller needs.

*In the way.* The centre of obend is a lazy lambda calculus with one process, no identity, no references and no time (`Core/Term.lean:42-78`). Every piece in section 2 is about many things with identity changing over time while many parties watch. So a world can be written only as the `W` of the log machine, in Lean, outside obend's own language; and the fast backends accept only fixed-shape pure word arrays, so that world cannot run on them. The parts of obend that the documents present as one stack are three stacks that do not meet: a proved calculus on the CPU, a proved array pipeline on GPU and RTL, and observer theorems over a vault model. Six weeks of history, 1,166 commits, eight crates deleted in the last three, and a second stratum of files that all land within a few lines of 1,490 and whose names exceed their statements, say that the repository grows faster than it is joined.

## 4. The thing these ideas are asking for

The count does not point at one thing. It points at three, of which one is large, shared and not yet built anywhere in the workshop.

**The mathematics finds (about 80) ask for Lean and labour.** Nothing to design.

**The engineering finds (about 110 with no inhabitant) ask for solvers.** One per domain, each cross-checked. The shared part is small and is named in section 1.

**The inhabited finds (about 350, and they touch another 250) ask for a world record.** That is the centre, and it is a database more than a language.

### What is at the centre

A **causal record over a ledger, read only through percept logs.**

1. **Events, not state.** The primary object is the graph of events of piece B. Each event names what it read, consumed and produced, and under which rule. State at any cut is derived.
2. **Everything that exists is an entry** in the ledger of piece C, with an identity, a place and a conservation class. Matter, messages, rights (piece D), and rules (piece F) are all entries.
3. **Nobody reads the ledger.** An inhabitant (piece E) receives percepts computed by the law from its body and place, appended to its own log (piece A), and proposes actions that the law turns into events or refuses. Humans, models, connectomes and scripts stand behind the same interface.
4. **Influence is local and takes time.** An event may read only entries within a bounded neighbourhood, and effects propagate at a finite speed fixed by the law. This one rule gives fog of war, light cones, parallel execution, a partial order instead of a global tick, and Wilson's 1998 requirement to "remove direct references and proxy all object accesses through the environment" (35.23). Barbour reached it from the language side in 2012 ("Local State is Poison", 01.34): programs become "stateless logics manipulating a stateful substrate" and creation is replaced by discovery.
5. **Rules are entries.** Enacting, repealing or swapping a rule is an event; a fork may carry a different rule set.

Stated as the guardrail asks. *Data structure:* a content-addressed event graph plus a typed multiset keyed by identity and place. *Cost:* an event costs its read and write set; an observer costs its visible set per tick; a retroactive edit or a rule change costs its descendant cone; storage is the whole history. *Owner of meaning:* the law, which is data inside the record and is changed only by holders of the right to change it. *Failure:* an unnamed read. One event that consults something it does not list makes provenance, knowledge queries, cone-bounded edits and merges all silently wrong. So the one thing that must be enforced by construction, not by convention, is that the law's clauses cannot reach anything except through declared reads. That is where a restricted language earns a place: as the notation for law clauses, small enough that "declared reads are all the reads" is a property of the notation.

### How many finds this makes attemptable

300 finds (36%) have every tag inside the set these five commitments serve, counting PLAY and in-world HYP. 607 (72%) have at least half their tags inside it. Without the three games catalogues the full-cover figure is 184 of 646 (28%), so the centre is not only a games engine, but the games files are where it is densest.

The commitments are not equally load-bearing. Dropping INHAB from the served set loses 106 fully covered finds; TIME, 74; IMG, 68; PROV, 62; CAP, 57; EXT, 56. Dropping LOD loses 17, DET 21, SELF 22, LANG 24, ALT 26.

### Famous or attractive commitments that turn out to be unnecessary

- **A proof kernel at the centre.** The inhabited finds almost never ask for a theorem. They ask that a fact have a history. Proof belongs at the one seam named above (declared reads) and wherever a law author wants an invariant. Devin's catalogue says the same in its closing section: "Proofs belong at seams where the intended world has exact rules: who can know a fact, who can mutate an object, what a replay commits to".
- **Bit-identical agreement across CPU, GPU and FPGA.** Replay on one kind of machine is needed by about 200 finds. Agreement across three kinds of silicon is needed by the eleven speedrun and reconstruction finds, where the oracle is someone else's hardware.
- **Lowering to hardware.** 46 finds have a machine design as the product. They are engineering finds; none is an inhabited world.
- **Succinct proofs.** 23 finds. In the inhabited cluster they matter in exactly one situation: the host is a party to the game (12.61, 15.63, 35.21). When the host is trusted, the percept log already gives everything gevulot asks.
- **A new general-purpose language.** The language-forum finds (01, 11) want a live image, provenance, typed time, capabilities and projections. Those are properties of the record. The only language the centre needs is the small one for law clauses.
- **A global clock, a total order, object pointers.** Each is forbidden by a group of finds and required by none that a partial order with a tie-break cannot serve.
- **Continuous physics inside the centre.** PHYS is the biggest single need and the centre should not try to meet it. A solver enters a world as a rule clause whose reads and writes are declared and whose internals are opaque; the ledger checks its budgets at the boundary. 48 of the 167 PHYS finds also have inhabitants, and for those this is the join.

### What it makes possible that none of the catalogues asked for

- **The swarm is already a population of inhabitants, and nobody is keeping its percept logs.** Tonight's correction is the example. A coordinator read five files by one model, saw one framing five times, and reported convergence. That is a `could_have_known` query answered wrongly for want of a record of which claim descends from which reader. Agent transcripts are percept logs with the causal edges missing. `cv` already has the first of those edges for files (`file_versions`, `stale_reads`; section 3b) and has it switched off locally. Put the agents' work in the same record as the worlds they build and "which family did this idea come from, and who had seen what when they said it" is one reachability query. No catalogue proposed running the research organisation on the substrate it is researching.
- **Blame for a law.** With rules as entries and edits bounded by cones, one can bisect a history over rule changes: which enactment first made this outcome possible. The catalogues ask for causal courts for actions (35.32); none asks for one for legislation.
- **An inhabitant can be lent a fork of its own world.** A scientist inside can be handed a private branch to experiment on, with only its percept log carried back. That is 14.5 (the physicist who opens the emulator) made safe, and it turns "what would have happened" from a designer's tool into something an inhabitant can hold as a right.
- **Worlds merge.** Two independently run worlds with compatible ledgers can be joined, and the first conflicting pair of events is the customs dispute. The catalogues describe customs houses (15.2, 14.34, 35.26) as authored institutions; here the border is a computed object.
- **The finds stop being separate projects.** The buried civilisation (14.45), the dead detectives (15.33), the oral historians (25.45) and the archaeologists (35.46) are the same world at four dates.

## 5. Three ways to be wrong

**1. The count's own first row says the centre is in the wrong place.** PHYS leads, is the only tag level across three families, and shares almost nothing. 106 finds need physics, a wet lab, a controller or a machine design and no inhabitant; add the 79 pure-mathematics finds and 105 archive-reading finds with nobody inside, and roughly a third of the corpus gets nothing from section 4. The finds ember singled out as inspiring in the first file (the Claude one) are mostly these: the salt-water rocket, the launch loop, rod logic, the lunar seed. On that reading what "all of these need" is validated multiphysics with units and budgets, and obend's rational interval judges are nearer to it than any world record. Supporting evidence in the code: obend has no floats, no reals and no executable grid (`MultiDGrid := Nat → (Nat → Rat)`), which is the gap those finds hit first.

**2. I may have built the mirror I am accusing others of.** The inhabited cluster is 41% of finds, but three of the twelve files were commissioned as games crawls and a fourth family's file (Devin) is 47% INHAB by assignment. Outside the games files INHAB falls to 11%, VIEW to 6%, EXT to 6%, CAP to 7%, while PHYS rises to 24% and KER to 18%. The hunting grounds were chosen by ember's brief ("all the ways we could be exploring game based tech"), so the census measures the brief as much as the forums. And the tagging was one model's reading of other models' summaries of posts; I counted what posters "wanted" from a one-to-three-sentence quotation chosen by a hunter with a tic. The coordinator's error was to count one framing five times. Mine may be to count one framing 838 times.

**3. Every system in the corpus that tried to be the shared thing died of it.** The catalogues are a graveyard of unified substrates: TUNES ("ill-defined goal and committee design", 12.31), Xanadu, IronDoc ("over 1700 different symbols about which I needed to write something", 23.52), OpenDoc ("pretty hard to define interfaces between unknown components", 12.30), PhysMUD ("any, _any_ set of laws"), the Fifth Generation, Intentional Programming, Crawford's Erasmatron (authors "could not finish entertaining worlds", 12.62), Cyc. The things in the same catalogues that shipped are narrow and have one oracle: Dwarf Fortress, HyperRogue, the BB(5) proof, console-verified speedruns, Oz's single cat. The workshop's own code is evidence on the same side: obend is three stacks that do not meet, with names that outrun statements, after six weeks; `don` has five unconverged world models and no matching dynamic turn against retail; chreatures has three incompatible generations at HEAD; resequence-rs has the vocabulary of a time-travel engine and no rule to re-run. The strongest objection to section 4 is that "a causal record over a ledger read through percept logs" is the 2026 spelling of "a universal object substrate", and that the right response to 838 finds is twelve separate things, each built against an oracle that can embarrass it, with shared pieces extracted only after two of them need the same one.

## 6. Where I disagree

**With the question's premise.** "All of these ideas rely on having some of the same stuff available" is true of about a third of them. Another third rely on one another's absence: solvers that share nothing, mathematics that needs only Lean. I think the more useful statement is that there is one large shared thing and it is none of the things already built.

**With ember, on gevulot.** "The gevulot is secretly one of the things that obend/dregg is built towards enabling." By source: obend has one real non-interference theorem over a vault capability model, one theorem named for fog of war that restates its hypothesis, no principal in its term language, and no record of what any party perceived. qsag has selective disclosure. What gevulot needs first is the percept log and negotiated observation functions, which is data modelling and is absent. The cryptography that the stack is strong in is the last step, needed only when the host is distrusted. Counted across the corpus, cryptographic proof is wanted by 23 finds and a record of who knew what by 78.

**With ember, on ambition as breadth.** I was told not to contract, and I have not proposed anything small. But the third objection in section 5 is drawn from the catalogues' own evidence about what happens to uncontracted substrates, and I think it deserves more weight than the brief's tone gives it. "Too big to finish" is fine. "Too joined-up to ever run" is the specific way these died.

**With the coordinator.** Beyond the retracted referee: the brief's remaining examples of machinery are the existing stack's feature list, and the census ranks them near the bottom. The brief also says the hunts were "independent"; the reliable independence is between families, and within a family the five files share one wrapper. I would also not describe 02 as a hunt; it has no finds. And the brief counts "thirteen independent hunts" and "about 850 finds"; I count twelve files with finds and 838.

**With the brief's guardrail, in one place.** "Regenerate in place, never build aside." Section 3 says the pieces of obend worth keeping are the log machine, the runner's tokens and refusals, the snapshot codec and the judges, and that the term language is not the centre of what these finds ask for. Regenerating in place would mean making the log and the runner the centre and demoting `Term` to one notation for law clauses. I think that is the honest reading of "in place", and I expect it to be read as building aside.

**With the documents, as far as headings and audited facts allow.** The autopsy has a section titled "What Must Grow for obend to Become a True Superintelligent Substrate". By the naming rule in `EMBER-SPIRIT.md` ("give something a grand title: state the operation that earns it"), no operation is named. The same document's anatomy counts 13 Rust crates and 99,496 lines; the audit found 52 tracked `.rs` files and 43,155 lines, with eight crates deleted since. Documents describing obend as lowering one definition to GPU, RTL and bitstream are right about fixed-shape word arrays and one multiply-accumulate, and wrong about programs. fn's README and ledger disagree with its source in both directions (201 books against 322; 2 proofs against 21 discharges), and "a storage engine and delay-tolerant log proved in ACL2" is, by its own obligation table, a storage engine whose durability theorem is stated and owed and whose delay tolerance is NNTP plus a design.

**With the catalogues.** Most "what changed" paragraphs say that the workshop's tools now make the thing tractable. For the inhabited finds, the audited tools supply a checker, two total-order logs, one fly body and one chemistry ledger, and none of the joins between them. The hunters were given a description of the workshop ("a bit-exact reconstruction of a 2003 RTS", "a retrocausal RTS engine study", "a storage engine and delay-tolerant log proved in ACL2") and wrote to it; by source, each of those three phrases overstates.

**With ember's standing instructions, as a fact to fix.** `~/.claude/CLAUDE.md` and `AGENTS.md` direct agents to `cv scry`, `cv prompts` and MCP `read_session`. The audit found all three removed from cv's source.

---

## Appendix A. Tag vocabulary

```
DET   deterministic bit-identical replayable step (seed + input log; snapshot, fork, intervene)
LAW   discrete laws stated once and run fast at 10^6+ cells or agents (CA, soups, lattices)
ALT   laws are a swappable parameter: the same scenario under rival rule sets
LOD   two descriptions of one world at different grain, kept consistent
ACCT  ledger of conserved quantities enforced at every interface
KER   proof kernel as referee over formalised statements
CERT  untrusted search + small checked certificate or explicit counter-witness
IVL   validated numerics (interval bounds on continuous quantities)
PROB  probability carried as data (noise, distributions, rare-event rates)
PHYS  domain continuous-physics solver
PROV  per-datum provenance: each output links to the evidence or derivation behind it
ZK    succinct / zero-knowledge proof or commitment
CAP   capabilities / grants as held objects
VIEW  per-observer view = function(state, rights or senses); who could have known what when
ELAB  prose or drawing -> formal elaborator that stops at gaps
BODY  embodied agent whose particular senses and actuators matter
INHAB inhabitants: agents living inside, with own knowledge, institutions, generations
POP   population with heredity and lineage record
CLOS  closure / fixed point over a typed parts-and-processes graph
LOG   replicated, delay-tolerant, signed log / message history between separated parties
TIME  time as structure: differing rates, delays, worldlines, causal order, branches, rewinding
HYP   explicit space of rival hypotheses or worlds kept against observations
LANG  a language invented, learned or bootstrapped between agents
BYTE  reconstruction checked by byte identity against an original artifact
SWARM many-agent labour is intrinsic to the thing
IMG   persistent image or world that carries state for years, changed while live
MORPH checked interpretation between formal theories
SEM   formal semantics for a foreign notation, artifact or language
WET   physical / wet-lab / hardware build is part of the thing
CTRL  controller synthesis with stability or safety argument
DIFF  differential testing against an oracle
CORP  external corpus ingestion (scans, archives, measurements)
ML    learned model in the loop
RTL   the product is a machine design (chip, mechanism, fluidic, molecular)
PLAY  human-facing playable, rendered or audible interface
ECON  market / mechanism / price / institution
NET   many mutually untrusting parties converge on shared state
DIST  distributed algorithm under faults or liars
SELF  self-description / reflection / self-hosting / self-reproduction
EXT   inhabitants add new kinds, rules, verbs, roles, institutions while the world runs
PROJ  several editable projections of one semantic structure, kept in correspondence
OTHER none of the above
```

## Appendix B. Tags per find

Format: `catalogue.find: TAGS`. Catalogue numbers are the file prefixes in `/Users/ember/ember/expansive-crawl-2026-11-27/`; find numbers are the hunters' own. 03.46–03.102 were tagged from heading and source paragraph only.

**01-kimi-ltu** (65 finds)

```
01.1: LOD CERT                           01.2: RTL WET PHYS                       01.3: PROJ ELAB
01.4: POP EXT ACCT CAP                   01.5: PROV IMG NET                       01.6: DIST KER
01.7: TIME                               01.8: PROV LOG                           01.9: OTHER
01.10: PROV PROJ DET IMG                 01.11: CERT LOD                          01.12: BYTE CAP SEM
01.13: KER SELF                          01.14: KER LOD                           01.15: KER SELF
01.16: TIME DET IMG                      01.17: DIST TIME CAP                     01.18: TIME PROV VIEW
01.19: SELF DIST RTL                     01.20: IMG EXT CAP NET                   01.21: KER INHAB
01.22: PROJ SEM                          01.23: OTHER                             01.24: CAP
01.25: CAP NET DIST                      01.26: PROV LOG CAP NET                  01.27: KER SELF
01.28: CAP EXT DIST                      01.29: ELAB LANG KER                     01.30: PROB KER
01.31: IMG PROJ EXT                      01.32: ACCT IMG PROJ                     01.33: CERT ML
01.34: IMG CAP                           01.35: KER                               01.36: KER
01.37: KER ELAB                          01.38: ELAB LOD CERT                     01.39: HYP PROV
01.40: IMG PROV EXT                      01.41: ACCT                              01.42: MORPH KER
01.43: OTHER                             01.44: PROJ LOD PROV                     01.45: IMG CAP NET
01.46: IMG EXT ACCT NET PROV             01.47: KER                               01.48: KER
01.49: PROJ                              01.50: KER MORPH SELF                    01.51: EXT MORPH IMG SELF
01.52: ECON ACCT NET                     01.53: IMG NET CAP EXT                   01.54: PROJ LOD PLAY
01.55: PROJ SEM                          01.56: DIST CTRL TIME                    01.57: PROB KER DIST
01.58: TIME HYP PROB DET                 01.59: LAW DIST WET                      01.60: SEM WET PHYS CORP
01.61: OTHER                             01.62: KER                               01.63: ML KER PROB
01.64: BODY RTL TIME WET                 01.65: EXT HYP SELF MORPH
```

**03-astra-lists** (102 finds)

```
03.1: HYP CORP PLAY PROV                 03.2: NET LOG PROV EXT                   03.3: BYTE INHAB NET PLAY
03.4: PLAY BODY                          03.5: PROJ EXT SEM ELAB                  03.6: LAW ALT INHAB
03.7: ECON INHAB VIEW                    03.8: ECON CERT                          03.9: KER IVL PLAY
03.10: RTL                               03.11: OTHER                             03.12: BODY HYP
03.13: POP LOD                           03.14: BODY TIME HYP                     03.15: WET KER PHYS
03.16: HYP PHYS                          03.17: LAW KER                           03.18: KER IVL
03.19: KER ALT                           03.20: RTL KER                           03.21: KER TIME
03.22: KER                               03.23: KER IVL                           03.24: PROB KER
03.25: PHYS KER                          03.26: ALT PHYS                          03.27: ALT PHYS VIEW
03.28: PHYS ACCT                         03.29: TIME INHAB LANG POP               03.30: INHAB POP CLOS TIME
03.31: BODY PLAY KER                     03.32: KER CERT                          03.33: LANG BODY VIEW
03.34: HYP PHYS                          03.35: HYP CORP PHYS                     03.36: HYP CORP PROB
03.37: HYP CORP                          03.38: PHYS IVL                          03.39: DIST LAW SELF
03.40: CLOS LAW ACCT                     03.41: ACCT RTL PROB                     03.42: PHYS
03.43: PHYS IMG                          03.44: ECON ACCT CLOS PLAY               03.45: HYP PHYS IVL
03.46: LAW POP TIME HYP                  03.47: POP SELF LAW                      03.48: EXT SELF LOG
03.49: POP LANG LAW                      03.50: LAW TIME ALT                      03.51: LAW POP ACCT
03.52: SELF LAW                          03.53: ALT LAW                           03.54: LANG POP BODY
03.55: BODY WET SELF                     03.56: KER MORPH                         03.57: OTHER
03.58: HYP KER                           03.59: BODY                              03.60: INHAB PLAY
03.61: OTHER                             03.62: LANG INHAB                        03.63: BODY SELF
03.64: EXT DIST                          03.65: EXT ELAB SELF                     03.66: ALT NET PLAY IMG
03.67: SELF IMG                          03.68: EXT SELF                          03.69: LAW ACCT POP
03.70: IMG TIME LOD                      03.71: EXT MORPH IMG                     03.72: RTL KER
03.73: KER                               03.74: PLAY SEM BODY                     03.75: DIST TIME KER
03.76: PROJ PLAY EXT                     03.77: ACCT KER                          03.78: LOD PROB PHYS
03.79: SEM CORP PROV                     03.80: PROV SELF                         03.81: PROV LOG ECON CAP
03.82: PROV IMG                          03.83: PROV NET CAP                      03.84: LOG TIME PROV
03.85: SEM LANG                          03.86: NET ECON                          03.87: LOG PROV NET
03.88: PROJ HYP CORP PHYS                03.89: INHAB VIEW CAP                    03.90: TIME BODY PROV
03.91: ECON PROV                         03.92: ECON CAP BODY                     03.93: PHYS ACCT
03.94: BODY PLAY                         03.95: TIME NET DIST                     03.96: ECON
03.97: ZK TIME CAP                       03.98: ZK VIEW                           03.99: ZK SEM PLAY
03.100: PROB TIME NET                    03.101: TIME CORP PROV                   03.102: ECON ZK PROV
```

**04-claude-sf** (65 finds)

```
04.1: LAW DET POP ACCT                   04.2: KER PLAY PROV INHAB                04.3: KER PHYS PLAY ALT
04.4: LAW KER WET                        04.5: ELAB PHYS IVL                      04.6: PHYS CTRL
04.7: PHYS                               04.8: PHYS CTRL                          04.9: PHYS CTRL RTL
04.10: LAW DIST RTL ACCT                 04.11: DIST RTL CAP VIEW LOG             04.12: MORPH KER PLAY
04.13: KER IMG INHAB                     04.14: BYTE SWARM SEM                    04.15: VIEW CAP ZK NET PLAY
04.16: BODY IMG DET INHAB                04.17: IMG LAW PLAY                      04.18: HYP POP VIEW
04.19: CLOS                              04.20: CLOS                              04.21: PHYS
04.22: PROV LOG ML                       04.23: NET LOG CAP PROV INHAB            04.24: RTL PHYS
04.25: CTRL BODY PHYS WET                04.26: PHYS                              04.27: LAW POP
04.28: LAW POP KER                       04.29: PHYS DET POP BODY                 04.30: HYP BODY CORP
04.31: CERT ZK ECON                      04.32: SEM LANG ML                       04.33: ML PHYS CTRL
04.34: CLOS WET ACCT                     04.35: CORP PROV HYP SWARM               04.36: KER SWARM
04.37: KER CERT SWARM                    04.38: KER LAW                           04.39: KER CERT
04.40: KER CERT                          04.41: DIFF KER                          04.42: KER
04.43: KER CERT                          04.44: KER CERT                          04.45: KER CERT SWARM
04.46: KER PROV CORP SWARM               04.47: KER                               04.48: ELAB KER CORP
04.49: ELAB KER CORP                     04.50: KER                               04.51: KER SELF
04.52: PROV CORP ML                      04.53: HYP CORP                          04.54: HYP CORP
04.55: PROV CORP ML                      04.56: CORP ML PROV                      04.57: SEM KER CORP
04.58: SEM KER PLAY                      04.59: SEM ELAB PHYS CORP                04.60: BODY HYP CORP PHYS
04.61: CLOS HYP CORP                     04.62: KER SWARM ELAB                    04.63: KER SEM CORP
04.64: SEM MORPH KER CORP                04.65: KER SWARM
```

**11-astra-ltu** (72 finds)

```
11.1: INHAB VIEW PROV LANG PLAY          11.2: NET TIME                           11.3: IMG CAP TIME
11.4: TIME LANG SEM                      11.5: LANG POP HYP                       11.6: VIEW KER PLAY
11.7: POP EXT                            11.8: PROJ TIME SEM                      11.9: PROJ KER IVL PLAY IMG
11.10: ELAB HYP                          11.11: PROJ IMG SEM                      11.12: IMG LOG PROV NET
11.13: PROJ PROV LOG                     11.14: PROV LOG CAP                      11.15: SEM PROJ
11.16: PROV KER                          11.17: POP LOD                           11.18: OTHER
11.19: IMG TIME SELF                     11.20: MORPH EXT BYTE                    11.21: IVL KER
11.22: ACCT KER                          11.23: SELF KER                          11.24: KER PLAY
11.25: PROV BODY                         11.26: MORPH VIEW                        11.27: OTHER
11.28: ACCT TIME RTL                     11.29: DIST ACCT                         11.30: EXT CAP
11.31: HYP SEM CORP                      11.32: HYP BODY CTRL                     11.33: PROB HYP IVL
11.34: HYP PHYS                          11.35: POP BODY PHYS ALT                 11.36: DIST BODY
11.37: KER ALT VIEW                      11.38: CAP BODY                          11.39: PLAY KER POP
11.40: TIME ACCT PLAY                    11.41: KER CERT                          11.42: KER
11.43: EXT LANG INHAB IMG                11.44: EXT SEM                           11.45: KER PLAY
11.46: OTHER                             11.47: KER PROJ                          11.48: LANG POP BODY SELF
11.49: CAP NET EXT INHAB                 11.50: LAW HYP                           11.51: DIST TIME LAW
11.52: LAW DIST                          11.53: PROV PROB DIST HYP                11.54: PROB KER
11.55: LOD TIME VIEW                     11.56: KER ALT                           11.57: KER
11.58: KER                               11.59: PROJ PLAY                         11.60: PROJ LOD
11.61: SEM BODY                          11.62: PROV HYP                          11.63: POP PLAY PHYS
11.64: KER ELAB CERT                     11.65: KER DIST                          11.66: ZK KER
11.67: LOD PROB INHAB                    11.68: IMG EXT TIME                      11.69: PROV CERT
11.70: TIME IMG CAP                      11.71: ML OTHER                          11.72: DIST TIME
```

**12-astra-hn** (70 finds)

```
12.1: POP BODY WET                       12.2: LAW SELF POP ACCT                  12.3: LAW DIST
12.4: BYTE POP                           12.5: DIST PHYS RTL                      12.6: PHYS WET RTL
12.7: PHYS PLAY WET                      12.8: ECON PHYS ACCT SEM                 12.9: TIME KER PLAY
12.10: PROV LOG IMG                      12.11: HYP VIEW TIME LANG INHAB PLAY     12.12: POP ACCT LAW
12.13: VIEW INHAB ECON PLAY              12.14: PHYS EXT INHAB PLAY               12.15: PHYS SEM PLAY
12.16: TIME NET LOG INHAB PLAY           12.17: POP INHAB PLAY PROV               12.18: HYP CORP PROV PLAY
12.19: LANG VIEW TIME                    12.20: ALT KER PLAY                      12.21: ALT ACCT PHYS
12.22: ALT PHYS PLAY                     12.23: BYTE HYP CORP RTL                 12.24: LOD PHYS TIME
12.25: CLOS PLAY                         12.26: SEM WET SELF                      12.27: INHAB LANG PLAY IMG
12.28: PLAY                              12.29: TIME SEM IMG                      12.30: PROJ EXT CAP
12.31: IMG SELF MORPH                    12.32: LAW POP KER                       12.33: ECON INHAB VIEW
12.34: BYTE SEM RTL                      12.35: SEM IVL                           12.36: CLOS INHAB POP TIME
12.37: INHAB EXT IMG PLAY                12.38: BYTE HYP SELF                     12.39: KER HYP
12.40: EXT TIME LOG SELF                 12.41: IMG ML ACCT                       12.42: ALT PHYS
12.43: PHYS WET IVL PLAY                 12.44: HYP SEM PLAY                      12.45: PROV HYP CORP PROJ
12.46: HYP SEM CORP                      12.47: CORP HYP PROV PHYS                12.48: HYP PHYS CORP
12.49: BODY WET SEM                      12.50: HYP PHYS SEM                      12.51: BODY HYP PHYS
12.52: VIEW BODY ALT PLAY                12.53: POP RTL WET                       12.54: VIEW HYP PLAY PROB
12.55: LOG NET DIST                      12.56: PROB PLAY PHYS                    12.57: ALT BODY VIEW PHYS INHAB
12.58: LAW HYP INHAB CERT                12.59: TIME ECON ALT ACCT                12.60: PLAY ALT
12.61: ZK VIEW NET                       12.62: INHAB EXT SEM                     12.63: EXT LANG IMG RTL PLAY
12.64: LAW HYP ACCT                      12.65: KER CERT IVL                      12.66: HYP ELAB TIME
12.67: KER CERT                          12.68: SELF EXT WET ACCT                 12.69: INHAB VIEW ALT PHYS
12.70: ALT
```

**14-astra-sf** (75 finds)

```
14.1: PHYS PLAY INHAB                    14.2: PHYS POP PLAY                      14.3: PHYS INHAB
14.4: PHYS ACCT PLAY                     14.5: LAW LOD INHAB DET SELF             14.6: BODY DET PLAY
14.7: ALT TIME PLAY DET                  14.8: PHYS ACCT ECON                     14.9: PHYS
14.10: PHYS DIST RTL                     14.11: TIME ECON NET PLAY CERT           14.12: INHAB VIEW BODY LANG
14.13: HYP LANG INHAB VIEW               14.14: HYP CORP PROB                     14.15: HYP PHYS
14.16: BODY TIME PHYS PLAY LOG           14.17: PHYS IVL                          14.18: ALT TIME INHAB CERT
14.19: PHYS IVL ACCT                     14.20: PHYS                              14.21: CLOS
14.22: CLOS RTL SELF PHYS                14.23: CLOS ECON CERT                    14.24: RTL PHYS PROB
14.25: POP WET PHYS SELF                 14.26: INHAB PROV                        14.27: PHYS INHAB
14.28: PHYS BODY                         14.29: PHYS ECON CORP                    14.30: INHAB POP ECON PLAY ALT
14.31: IMG PLAY LAW INHAB                14.32: INHAB VIEW PHYS ALT BODY          14.33: BODY VIEW ALT PLAY NET
14.34: MORPH KER INHAB ALT               14.35: TIME INHAB LOG POP                14.36: PHYS INHAB PLAY
14.37: INHAB VIEW ALT                    14.38: BODY PHYS PLAY                    14.39: BODY PHYS PLAY INHAB
14.40: PHYS ACCT POP                     14.41: PHYS ACCT POP                     14.42: PHYS RTL CORP
14.43: LANG HYP CORP                     14.44: PHYS POP ACCT                     14.45: VIEW HYP INHAB PHYS TIME PLAY
14.46: HYP CORP PHYS                     14.47: HYP CORP PHYS IVL                 14.48: HYP CORP PROV
14.49: HYP PHYS KER                      14.50: HYP CORP PROV                     14.51: HYP PHYS CORP
14.52: HYP PHYS PLAY                     14.53: HYP KER                           14.54: BODY PHYS PLAY CORP
14.55: PROV HYP CORP                     14.56: SELF WET SEM                      14.57: BODY PLAY HYP WET
14.58: SEM PLAY CORP                     14.59: LANG PHYS PLAY                    14.60: HYP SEM CORP
14.61: HYP PHYS CORP                     14.62: SEM IVL                           14.63: ECON PHYS ACCT SEM
14.64: TIME DIST PLAY NET                14.65: HYP                               14.66: PLAY CORP
14.67: KER PHYS PLAY                     14.68: KER SEM PLAY CERT                 14.69: LAW HYP CERT VIEW
14.70: VIEW KER PLAY PROB                14.71: PHYS RTL WET                      14.72: VIEW TIME PROB
14.73: LAW BODY RTL PROB                 14.74: BODY VIEW INHAB PHYS              14.75: ECON LOG TIME INHAB CLOS
```

**15-astra-games** (70 finds)

```
15.1: PROV POP LANG INHAB PLAY LOG       15.2: MORPH ALT SEM PLAY NET             15.3: PHYS INHAB PLAY EXT ECON
15.4: INHAB HYP LOG PLAY                 15.5: LANG POP PLAY BODY                 15.6: INHAB EXT ECON
15.7: LOG VIEW PROV INHAB TIME           15.8: PROV INHAB ALT CERT IMG            15.9: ECON INHAB EXT
15.10: NET LOG IMG DIST                  15.11: ECON TIME CERT INHAB              15.12: TIME NET DET PLAY
15.13: IMG CAP VIEW LOG PLAY TIME ML     15.14: INHAB VIEW DET PROV PLAY          15.15: BODY IMG INHAB PLAY
15.16: INHAB TIME PLAY                   15.17: INHAB VIEW HYP                    15.18: PHYS HYP BODY PLAY VIEW
15.19: HYP SEM PLAY TIME                 15.20: LOG NET DET IMG PLAY              15.21: PHYS PLAY INHAB
15.22: KER PLAY INHAB EXT                15.23: TIME LOD HYP PROB LOG             15.24: VIEW ALT HYP PLAY
15.25: LOG POP INHAB LANG                15.26: EXT IMG LANG INHAB PLAY           15.27: SEM VIEW TIME KER PLAY
15.28: RTL INHAB PHYS PLAY               15.29: INHAB EXT POP                     15.30: ALT VIEW BODY PLAY KER
15.31: TIME DIST NET ACCT PLAY           15.32: ECON LOG VIEW DET                 15.33: LOG VIEW PROV HYP PLAY TIME
15.34: TIME HYP PROB LOG PLAY            15.35: POP BODY VIEW HYP PLAY            15.36: INHAB VIEW LANG
15.37: PHYS HYP VIEW PLAY                15.38: BODY POP PLAY VIEW                15.39: BODY VIEW PLAY NET PHYS
15.40: INHAB LOG PROV IMG                15.41: TIME INHAB LOG ALT PLAY           15.42: INHAB VIEW ECON HYP
15.43: LOD ALT INHAB HYP EXT             15.44: IMG LOG PROV SELF TIME            15.45: EXT IMG RTL LANG INHAB PLAY
15.46: ALT EXT PLAY HYP                  15.47: ALT CERT ECON PLAY PHYS           15.48: LANG EXT BODY VIEW PLAY
15.49: INHAB TIME LOG ALT DET            15.50: INHAB EXT PROB ECON               15.51: EXT INHAB LOG NET CAP
15.52: VIEW CAP PLAY NET DET             15.53: MORPH PROV INHAB PLAY LOG         15.54: INHAB VIEW LOG PLAY
15.55: DET BYTE CERT                     15.56: DET IVL CERT WET                  15.57: DET PLAY
15.58: PLAY LOD                          15.59: ACCT SELF SEM PLAY                15.60: BYTE DIFF SEM PLAY SELF
15.61: LOG VIEW INHAB TIME PLAY          15.62: TIME CERT PLAY VIEW               15.63: ZK VIEW ECON LOG CAP
15.64: IMG SELF INHAB TIME CERT          15.65: WET IMG CAP NET PLAY              15.66: INHAB LANG PLAY IMG
15.67: INHAB EXT PLAY                    15.68: ECON ACCT EXT TIME DIST           15.69: BYTE HYP PLAY PROV
15.70: WET PROB TIME SEM
```

**22-kimi-hn** (67 finds)

```
22.1: IMG PROV KER PROJ                  22.2: IMG PROJ CAP NET                   22.3: IMG SELF DIST
22.4: NET DET TIME IMG EXT               22.5: EXT SELF LOG PROV                  22.6: KER SELF
22.7: KER CERT                           22.8: PROJ SEM                           22.9: ECON EXT CAP
22.10: KER MORPH PROV CORP               22.11: LAW WET                           22.12: LAW DET POP
22.13: POP ACCT LAW                      22.14: LOD LAW POP INHAB                 22.15: BODY POP
22.16: POP ECON EXT IMG                  22.17: IMG TIME VIEW INHAB NET           22.18: LAW CERT
22.19: BODY WET ELAB CORP                22.20: IMG EXT PROJ                      22.21: LOD PHYS CORP ACCT
22.22: BODY PHYS CORP                    22.23: WET SEM PROV PROB                 22.24: PHYS PROB CORP HYP
22.25: WET ML PROV                       22.26: PHYS PROB CORP                    22.27: HYP PHYS PROB
22.28: CLOS PHYS ACCT                    22.29: WET RTL                           22.30: CLOS WET ACCT
22.31: BODY WET PHYS                     22.32: BODY WET                          22.33: RTL
22.34: IMG WET PHYS                      22.35: DIST RTL PHYS                     22.36: PHYS CTRL
22.37: CLOS ACCT PHYS                    22.38: HYP CORP PROB                     22.39: BODY IMG TIME CAP PROV
22.40: CORP BODY ECON                    22.41: KER PLAY                          22.42: KER CORP
22.43: PROV CORP                         22.44: LOD PROV INHAB                    22.45: HYP PROB CORP INHAB
22.46: OTHER                             22.47: PROV CAP IMG CORP                 22.48: ELAB SEM PLAY
22.49: PROJ BODY WET                     22.50: PROV EXT ECON                     22.51: IMG PROJ PROV
22.52: DET TIME                          22.53: CLOS WET CORP                     22.54: RTL ACCT
22.55: ECON DIST VIEW INHAB              22.56: PROV EXT HYP                      22.57: WET DIST LOG
22.58: DIFF DIST DET                     22.59: BYTE DIFF                         22.60: POP ACCT CAP LAW
22.61: PROJ BYTE                         22.62: HYP CORP WET PROB                 22.63: WET CLOS ACCT PROB
22.64: PROV CORP                         22.65: PROV WET RTL                      22.66: CAP WET DIST ACCT
22.67: DIST WET
```

**23-kimi-lists** (60 finds)

```
23.1: PROV LOG CAP NET                   23.2: PROJ PLAY IMG                      23.3: SEM MORPH SELF IMG
23.4: SELF KER                           23.5: BODY CORP WET                      23.6: LAW RTL ACCT PHYS
23.7: PHYS ACCT TIME                     23.8: RTL PHYS DIST                      23.9: CLOS WET PHYS
23.10: PHYS PLAY                         23.11: CLOS PHYS WET                     23.12: DIST CAP PHYS RTL
23.13: PROV SELF IMG                     23.14: PROV NET LOG                      23.15: PROV NET MORPH
23.16: KER CORP INHAB                    23.17: SELF HYP                          23.18: SELF HYP KER
23.19: HYP PROB                          23.20: RTL KER                           23.21: ECON CAP VIEW DIST ZK
23.22: IMG PLAY EXT                      23.23: ECON CAP ACCT                     23.24: CAP ZK ECON NET
23.25: CAP WET TIME ZK                   23.26: LOG NET ZK DIST                   23.27: NET ZK ECON
23.28: ECON ZK PROV                      23.29: ZK ECON NET                       23.30: CAP IMG
23.31: SELF KER                          23.32: INHAB HYP                         23.33: CERT KER
23.34: HYP                               23.35: WET PHYS BODY                     23.36: WET PHYS
23.37: PHYS CTRL                         23.38: CLOS POP PHYS                     23.39: PHYS CTRL
23.40: ECON DIST CORP VIEW               23.41: RTL BYTE SEM                      23.42: ECON ACCT ZK
23.43: BODY CORP IMG                     23.44: KER IVL PHYS                      23.45: LAW HYP
23.46: LAW RTL                           23.47: RTL SEM                           23.48: RTL
23.49: ELAB PHYS IVL                     23.50: PHYS RTL IVL                      23.51: LAW POP ACCT
23.52: PROJ IMG PROV                     23.53: BODY WET PLAY NET                 23.54: CAP NET IMG ACCT
23.55: WET BODY                          23.56: PHYS PLAY ALT                     23.57: IMG RTL SELF
23.58: OTHER                             23.59: OTHER                             23.60: BODY WET POP
```

**24-kimi-sf** (70 finds)

```
24.1: CLOS PHYS ACCT PROV                24.2: CLOS INHAB POP                     24.3: CLOS PHYS ACCT INHAB
24.4: INHAB POP TIME IMG                 24.5: PHYS CTRL IVL                      24.6: PHYS CTRL DIST
24.7: PHYS CTRL                          24.8: PHYS CTRL IVL                      24.9: DIST TIME HYP PROV
24.10: PHYS RTL                          24.11: PHYS TIME ECON                    24.12: PHYS CORP
24.13: PHYS PROB                         24.14: PHYS CTRL                         24.15: PHYS TIME DIST
24.16: CLOS ACCT PHYS POP                24.17: DIST TIME INHAB                   24.18: ACCT ECON PHYS
24.19: PHYS                              24.20: RTL DIST LOD PHYS                 24.21: POP DIST CAP ACCT
24.22: LAW LOD VIEW INHAB                24.23: DET LOD                           24.24: BODY WET
24.25: CAP TIME INHAB PROV               24.26: NET LOG TIME INHAB IMG            24.27: INHAB VIEW ALT PHYS
24.28: ALT PHYS KER INHAB                24.29: ALT PHYS RTL                      24.30: ALT PHYS
24.31: ALT TIME INHAB                    24.32: LOG NET TIME LANG ECON            24.33: BODY DIST INHAB
24.34: PHYS POP                          24.35: PHYS TIME                         24.36: PHYS TIME ACCT INHAB
24.37: ECON LOG TIME PROV                24.38: LANG TIME ZK                      24.39: CORP HYP PROB
24.40: CLOS IMG WET CORP                 24.41: CLOS INHAB                        24.42: IMG INHAB PLAY
24.43: WET PHYS                          24.44: HYP INHAB LAW                     24.45: ECON TIME LOG
24.46: HYP CORP PHYS                     24.47: WET SEM PROV                      24.48: WET HYP
24.49: WET HYP PHYS                      24.50: BODY PHYS CORP                    24.51: SEM PROV WET
24.52: LOD PHYS                          24.53: PHYS ML                           24.54: ELAB PHYS IVL
24.55: HYP PHYS CORP                     24.56: HYP CORP PROB                     24.57: HYP WET PHYS
24.58: WET BODY                          24.59: WET BODY                          24.60: HYP WET BODY
24.61: HYP PROB ELAB                     24.62: PROB KER                          24.63: KER CORP ELAB PROV
24.64: BODY HYP EXT                      24.65: BODY PHYS WET                     24.66: PROV PHYS CORP
24.67: PROV WET CORP                     24.68: PROJ IMG PLAY                     24.69: HYP CORP
24.70: PROV PROB CAP
```

**25-kimi-games** (62 finds)

```
25.1: LAW POP ACCT IMG                   25.2: IMG ACCT INHAB ECON POP EXT        25.3: PROV ECON INHAB EXT ACCT
25.4: EXT ALT CAP INHAB NET              25.5: ALT LAW EXT                        25.6: LOD VIEW TIME LOG
25.7: EXT CAP ACCT BODY                  25.8: BODY CAP INHAB                     25.9: INHAB CAP EXT
25.10: PROV INHAB IMG TIME               25.11: INHAB ELAB                        25.12: INHAB
25.13: VIEW INHAB HYP BODY PROB          25.14: PROV LOG IMG                      25.15: PROV TIME HYP
25.16: EXT CAP IMG SELF ACCT             25.17: LOD MORPH NET ACCT                25.18: TIME PROV DET
25.19: TIME NET POP PROV                 25.20: TIME DET NET                      25.21: LAW LOD PHYS
25.22: IMG LOD LOG                       25.23: CORP ECON PROV PLAY               25.24: INHAB VIEW PROV PLAY
25.25: DET PLAY SWARM                    25.26: KER PLAY ALT                      25.27: ECON INHAB EXT ALT
25.28: DET NET TIME                      25.29: DET NET DIST ZK                   25.30: DIST NET TIME ACCT
25.31: DIST TIME                         25.32: BYTE DET                          25.33: DET BYTE
25.34: DET                               25.35: BYTE LOD DET DIFF                 25.36: BYTE CERT DET
25.37: BYTE SELF WET                     25.38: BYTE WET DET RTL                  25.39: DET CAP BYTE
25.40: BYTE SEM                          25.41: ELAB ALT PROV                     25.42: INHAB CAP VIEW
25.43: ALT EXT PROV IMG                  25.44: CAP INHAB BODY IMG                25.45: INHAB VIEW PROV LANG TIME
25.46: INHAB EXT                         25.47: PROV LOG IMG                      25.48: INHAB VIEW CAP PROV
25.49: LOD IMG CAP INHAB                 25.50: ALT SEM PLAY                      25.51: INHAB HYP VIEW
25.52: EXT IMG CAP SELF                  25.53: WET CAP IMG                       25.54: IMG BYTE LOG SELF
25.55: IMG ZK CAP PROV                   25.56: ZK BODY WET                       25.57: WET VIEW PLAY NET
25.58: PHYS LAW ACCT LOD IMG ECON        25.59: LAW HYP INHAB ACCT                25.60: IMG TIME CAP INHAB
25.61: RTL PLAY                          25.62: EXT CAP PROV INHAB ECON
```

**35-devin-games** (60 finds)

```
35.1: INHAB VIEW PROV LOG                35.2: INHAB VIEW BODY PROB               35.3: INHAB POP BODY
35.4: POP IMG                            35.5: POP BODY PHYS PLAY ACCT            35.6: POP LAW SELF ACCT
35.7: ALT LAW INHAB PLAY                 35.8: EXT ALT CAP IMG NET                35.9: INHAB PROV CAP IMG TIME ACCT
35.10: INHAB PROV TIME                   35.11: EXT ACCT CAP INHAB IMG            35.12: EXT TIME PROV IMG
35.13: MORPH SEM EXT ALT                 35.14: LAW ACCT PHYS EXT                 35.15: PHYS ACCT
35.16: EXT SEM TIME VIEW                 35.17: CAP ZK ECON EXT                   35.18: EXT ACCT ECON CLOS PROV
35.19: BODY POP IMG INHAB                35.20: LOD BODY INHAB POP                35.21: NET DIST ZK IMG LOG
35.22: NET TIME DIST LOG                 35.23: VIEW TIME LAW DIST                35.24: TIME ALT PHYS ACCT
35.25: TIME DIST NET ACCT                35.26: ALT CAP MORPH NET ACCT            35.27: TIME LOG NET PROV
35.28: IMG EXT SELF CAP NET              35.29: CAP NET IMG LOG                   35.30: TIME NET INHAB CAP
35.31: CAP INHAB ECON EXT                35.32: PROV VIEW INHAB CAP               35.33: CAP ACCT ECON EXT LOG
35.34: ECON ACCT PROV PROB               35.35: INHAB ECON                        35.36: ECON ACCT EXT POP
35.37: ECON INHAB                        35.38: EXT ECON INHAB                    35.39: CAP INHAB
35.40: INHAB IMG PLAY                    35.41: ELAB ALT PROV                     35.42: ALT EXT PROV IMG
35.43: CAP INHAB IMG                     35.44: INHAB VIEW CAP TIME               35.45: LANG POP INHAB
35.46: HYP VIEW TIME INHAB PROV          35.47: LOD IMG LOG INHAB                 35.48: SEM INHAB
35.49: VIEW SEM PLAY LANG                35.50: HYP ELAB PLAY PHYS                35.51: VIEW LOD LOG PROB
35.52: PROB ACCT INHAB                   35.53: TIME LOD NET                      35.54: ALT INHAB PLAY
35.55: ALT PHYS PLAY                     35.56: BODY INHAB CAP PLAY               35.57: ACCT INHAB IMG ECON
35.58: BYTE SEM IMG NET                  35.59: SEM HYP PLAY                      35.60: EXT ELAB INHAB
```

