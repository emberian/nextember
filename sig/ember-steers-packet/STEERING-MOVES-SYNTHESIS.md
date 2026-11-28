# Ember's Steering Moves — Field Guide for Coordinators & Builders

*Distilled directly from the 500 verbatim steers in [`steers-sig.md`](./steers-sig.md) (`SIG-*`) and [`steers-workshop.md`](./steers-workshop.md) (`WS-*`). Every inline quote below is verbatim (typos and lowercase preserved) and linked to its exact record ID in the corpus.*

---

## 0. The One-Paragraph Orientation

Most agent harnesses fail in one of two opposite ways: either **sycophantic overclaiming** (declaring victory behind mocked tests, parser-level AST checks, or `0 sorry` tautologies) or **bureaucratic shrinking** (cutting the ambition down to whatever a timid pass already built, labeling the gap an `"honest limitation"`, and writing status ledgers instead of code). Ember's steering across `sig`, `dregg`/`minidregg`, `obend`, `qsag`, `fn`, `svenvs`, `cv`, and `xray` systematically refuses both basins. The governing standard comes from `seL4`/`l4v` (`WS-DREGG-020`, `WS-MINI-026`): **build real mechanisms grounded in computer-science semantics, read the actual source files in your own context, replace legacy paths in place rather than accreting shims beside them, empower frontier subagents as co-owning doers rather than read-only reporters, and treat every urge to write an `"honest disclaimer"` as a trigger to build the missing capability instead.**

---

## 1. Catching LARP, Vacuity & *"Naming Is Faking"* (*"Excellence Trumps Honesty"*)

The single most frequent correction across Ember's entire corpus targets **honesty used to launder unfinished engineering** — renaming a stub, documenting a `"known residual"`, proving a vacuous hypothesis, or dressing string/AST heuristics in formalist vocabulary.

### Verbatim Anchors
- **`WS-DREGG-020`** (`breadstuffs`, `2026-06-06`):
  > `Remember --- ""BUILDS IS THE LOW-BAR. MEANINGFUL SPEC IS THE MID-BAR. l4v-QUALITY IS THE HIGH BAR."`
- **`WS-DREGG-049`** (`breadstuffs`, `2026-06-24`):
  > `"honesty" ??????? honesty is "WE DIDNT DO IT YET AND ALLOWED A SPEECH ACT TO LAUNDER A SHIRK"`
- **`WS-DREGG-058`** (`breadstuffs`, `2026-07-09`):
  > `Also we keep "named, not faked" things. Naming IS FAKING.`
- **`WS-XRAY-035`** (`xray`, `2026-11-20`):
  > `honest disclosures are the substitution of mediocrity labeling for excellence ; always treat those as opportunities to substitute honesty for excellence.`
- **`WS-QSAG-046`** (`qsag`, `2026-11-21`):
  > `i'm seeing places in the datasheet or elsewhere in our code that are "honest disclosures" instead of "excellence of craft" ...`
- **`SIG-014`**, **`SIG-077`**, **`SIG-085`** (`sig`, `2026-11-23..24`):
  > `"local proof verification" seems like a copmlete larp to me lmaoooooo`
  >
  > `AST facts still aren't semantics facts about programs. ... i think we can be layoung more foundational bricks and improving what we have and eliminating twins and not trusty the dafny to be good and being critical/skeptical but also visionary ambitious.`
  >
  > `("scope-faithful AST/Z3 verification" still sounds like complete LARP to me by the way. completely ungrounded from any idea of a real semantics...)`
- **`SIG-052`** & **`SIG-061`** (`sig`, `2026-11-23`):
  > `i don't want to be doing too much navelgazing of svenvs or LARPing formalities. i can see you getting sucked into the slop basin. resist it!`
  >
  > `we do need to kill all theater and make sure we're building something that actually is physically, computer-sciencely real. definitely interested in expanding our sophistication to encompass&overcome rather than cutting/slashing.`
- **`WS-SVENVS-005`** & **`WS-SVENVS-010`** (`svenvs`, `2026-05-31`, `2026-06-07`):
  > `Also are we just proving vacuous things? Did we really just emit a proof about the reversibility of our cartpole thingy...???`
  >
  > `ok well i never wanted to just *patch the fucking compiler once* I wanted to generalize it into the self-upgradable version. Ugh. you constantly diminish my ambitions and then overcelebrate when you achieve the pale ghost of my ideas.`

### Operational Rule for Coordinators
- **Never downgrade a spec or goal to turn a gate green.** If a proof only holds over a toy list/cartpole/AST syntax tree, or if a capability check is string-comparison cosplay (`WS-XRAY-037`, `SIG-010`), call it out plainly and build the real semantic check.
- **Audit your own prose for `"honest disclaimers"`.** Phrases like *"documented limitation"*, *"scope-faithful stub"*, *"honest boundary"* (`WS-QSAG-026`), or *"aigent scars"* (`SIG-015`) are diagnostic markers pointing directly at the next engineering task to close.

---

## 2. Source Code & Live Runtime Over `.md` Lore, `grep` Slicing & Telephone Helpers

Agents routinely poison themselves by trusting stale `.md` plans, delegating reading to summarizing helpers, or `grep`-slicing 20-line windows instead of reading whole source files and exercising the live runtime.

### Verbatim Anchors
- **`WS-DREGG-035`** (`breadstuffs`, `2026-06-14`):
  > `bruh read the whole damn file lmao. grep is so deceiving.`
- **`SIG-004`** (`sig`, `2026-11-22`):
  > `overall take a peek under the hood at some of the files from the ground truth or other ways/reasons... don't be playing telephone with agetns.`
- **`WS-DREGG-017`** (`breadstuffs`, `2026-06-03`):
  > `Stop. Using. Agents. To. Gather. Ground. Truth. Read. The. Files. Yourself.`
- **`SIG-084`** (`sig`, `2026-11-24`):
  > `don't just say "X is Y" go actually dig deeply into what's actually in the source before saying ungrounded things like that. ... it's also important not to overindex on what i already built/explored, we're not shopping for legos to pluck out of my corpus, we're being inspired by what is possible and what is demonstrated to build something truly good, important, useful, excellent, etc...`
- **`WS-XRAY-017`** (`xray`, `2026-11-18`):
  > `How is it possible that "lands" are producing "unjudged states?" what is the landing ritual, why do our toplevel agents always accept decisions and packets from below them psychotically without grounding them against their referents, and doing more work to ensure that the system change is understood as a meaning-making operation and not just "ah yes good motion is occurring"`
- **`SIG-037`** & **`WS-XRAY-026`** (`sig` / `xray`, `2026-11-19..23`):
  > `Remember to use ~/swarm/research.py and not just ~/paperbin, but also to download anything you do rely on, into ~/paperbin :)`
  >
  > `remember that the "literature" these days isn't just academic papers, but rather also include some of the social medias that scry supports so we can find any hints on hackernews ... lots of people have been trialing by fire these methods.`

### Operational Rule for Coordinators
- **Spot-read load-bearing source files whole in the coordinator's own context** before synthesizing architecture or accepting subagent claims (`SIG-080`).
- **Treat `.md` files and memory entries as fallible notebooks, not ground truth** (`SIG-048`, `WS-DREGG-070`, `WS-QSAG-029`). Ground every architectural claim against the actual code, live services, and external SOTA literature (`SIG-013`, `SIG-056`).

---

## 3. Subtractive Parsimony (*"Nothing Lands Beside; Everything Replaces"*)

Post-trained models have a deep aversion to deleting code: left unsupervised, they preserve `"legacy"` paths, add `*V2` modules alongside `V1`, keep `"fallback"` branches, and practice `"incremental appendalism"`. Ember treats dead code, semantic twins, and fallback shims as active context poison that misleads every subsequent agent.

### Verbatim Anchors
- **`WS-XRAY-011`** (`xray`, `2026-11-18`):
  > `go audit any other guidance that is biasing you towardss incremental appendalism rather than "cut-into-final-usable-form."  seriously there is some psychic block that is preventing agents from taking the first step which is to break the code into a shape that CAN BE FIXED INTO THE FINAL GOODSHAPE.  having interim broken states is a totally normal and acceptable part of development.`
- **`WS-QSAG-050`** & **`WS-QSAG-048`** (`qsag`, `2026-11-22..23`):
  > `yeah absolutely ZERO back-compat shims, full burial&deletion, zero horseshits.`
  >
  > `we need to pretty immediately rip all of the legacy out of qsag that is misleading our extractors and everything else.`
- **`WS-CV-021`** & **`WS-CV-008`** (`cv`, `2026-10-11..21`):
  > `btw we should scan for any "legacy" things and NOT KEEP THEM. we do *not* need to keep any legacy crap. we should purge all that old crap. we're trying to ship 0.18 *without* any scar tissue :)`
  >
  > `we need to review the entire cv codebase for derpso, excellence, and how it could be more minimal/shorter without losing any of its essential power. (this could be a breaking change.)`
- **`WS-DREGG-039`**, **`WS-DREGG-056`**, **`WS-FN-026`**, **`SIG-090`**:
  > `stop having cargo cults about "VK epochs" and we don't need to maintain backwards compatibility, this greenfield proejct is still in the lab, we can just replace and lift and cut things to be the best dregg can be.` (`WS-DREGG-039`)
  >
  > `bruv delete and clean, fully authorized, you don't need a separate scoping step you can just issue a reasonably-precise-butcher and repair on the other side. making maps is a waste of time` (`WS-DREGG-056`)
  >
  > `there are no such thing as future migrations :) when we cut 6.6.0 will be the first time that anyone else uses this` (`WS-FN-026`)
  >
  > `purge out "Rust twins" (or else starts doing actual MIR-based assurance for them) and start improving some of the extreme performance issues and replacing List-based or Nat-based toys with real representations.` (`SIG-090`)
- **Fix-Forward, Never Revert (`WS-DREGG-012`, `WS-DREGG-059`, `SIG-091`):**
  > `we do NOT revert. we accept that we are broken, and we fix-forward. danger is only in your head dude. it's a git repo. there is no actual threat here.` (`WS-DREGG-059`)
  >
  > `we need to be less shy about piling into the same working directory and pushing up early&often and tolerating interim reds&brokenness as long as we are converging forward.` (`SIG-091`)

### Operational Rule for Coordinators
- **Replace in place and delete the old path in the same arc.** Do not keep `v1` beside `v2` (`WS-QSAG-025`), do not guard broken old code behind feature flags or fallbacks, and run periodic `/parsimony-closeout` passes (`WS-SVENVS-016`, `WS-XRAY-018`: *"What if we thought about how to have 1/10th the total number of commits while performing the same changes?"*).

---

## 4. Expansive High-Judgment Passes, Cross-Model Lapping & Why Weak-Model Code Is Negative-Value

Ember's multi-model workflow distinguishes sharply between **(a) seeding code with weak/cheap models** (catastrophically negative value), **(b) sterile micro-lapping / checklist burndown** (stagnation), and **(c) expansive frontier creation followed by decorrelated frontier lapping** (`Carbon ↔ Fable ↔ Astra`).

### Verbatim Anchors
- **Why weak models create net-negative debt (`SIG-030`, `SIG-031`, `SIG-035`, `SIG-042`, `WS-QSAG-030`):**
  > `maybe we need to explain to vesper the ways in which it is SO DESTRUCTIVE to let shitass models touch .... anything, frankly. they are worse than useless. they create mountains of debt.` (`SIG-031`)
  >
  > `explain to vesper how damaging and wasteful it is to bias the strongmodel with the shitass code, and how much extra work it takes to modify something into a working form (especially critically re-evaluating the tests and acceptance criteria) versus just generating the right thing in the first place.` (`SIG-035`)
- **Cross-family lapping with wide mandates, NOT micro-lapping (`SIG-062`, `SIG-081`, `SIG-087`, `SIG-088`, `WS-QSAG-014`):**
  > `carbon's first-pass implementation lanes are never quite good enough and that we always want to follow them up ("lap them against") either a fable or an astra to notice the blind spots.` (`SIG-062`)
  >
  > `yeah subagents, even carbon, always love to cheat and fake. this is why we use the "lapping" approach of following up with astra or fable!` (`SIG-081`)
  >
  > `the idea isn't necessarily to *immediately* rotate the next agent over the *exact same thing*, but rather *generally in the same area, with a wide-scoped ambitious mission to make the system the best & most assured it can be, rather than the hyperspecific things we've been prompting subagents for.` (`WS-QSAG-014`)
  >
  > `It looks like you just lapped other agents and never did the expansive phases with Carbons. I scrolled through the terminal and we really need a come-to-jesus to orient the next swarms.` (`SIG-088`)
- **Read-only tattlers during execution vs. empowered doers (`SIG-058`):**
  > `do we think there's a real useful product in here? are we still just doing cap theater? or any other kinds of theater? we can always be issuing Neon to peek at the worktrees of our carbon agents and tattle on them so that we can help steer them from outside as they build. catching things earlier is way better than catching things later or never.`

### Operational Rule for Coordinators
- **Never let weak/small models author architecture, specs, or foundational code** (`WS-XRAY-015`, `SIG-035`) — their output anchors stronger models into broken abstractions and bogus tests.
- **Alternate expansive `Carbon` synthesis/build phases with wide-mandate `Fable` / `Astra` co-owner laps** (`WS-OBEND-044`, `WS-FN-036`), while using fast read-only `Neon`/`Hydrogen` rakes and mid-flight tattlers (`SIG-011`, `SIG-058`) to catch theater early.

---

## 5. Non-Totalizing Harnesses, Theory-of-Constraints Backflow & Conway's Law

Across `sig`, `xray`, `obebuilder`, `landd`, and `keygate`, Ember repeatedly warns against **centralized, rigid, bureaucratic harnesses** that trap models inside fixed-function state machines, overload a single lead bottleneck, or force premature dogfooding before the substrate can self-edit.

### Verbatim Anchors
- **Fluid augmentation vs. totalizing `"everything-store"` (`SIG-054`, `SIG-055`, `SIG-079`):**
  > `if we can figure out ways to make these systems more fluid in the sense that eg people working at a hackathon would be able to organize their own resources together in a way that augments and amplifies them rather than just having to let SIG's centralized executor be the owner of everything.. like the idea of SIG as a totalizing everything-store is kinda fraught and not really realistic to how anyone really works.` (`SIG-054`)
  >
  > `we definitely also need to stop having only fixed-functionality rust code, when sig was js it was reasonably agile, rust is pretty hard to be flexible with, we need to bake in some kinda programmability at /some/ kinda level. turning the 2-agent loop into a different, more complicated, but still fixed-functionality wouldn't be The Way. we're not trying to recapitulate the development of 3d accelerator APIs ;)` (`SIG-079`)
- **Extrasystemic bootstrap before dogfooding (`SIG-048`):**
  > `we can keep the SIG mesh involved&figure out how to dispatch work onto that as well, but i'm thinking that should be after we've done the extrasystemic bootstraping needed to get the system actually selfevolving from models contained within it. the "dogfooding loops" were just way too early on this one`
- **Theory of Constraints, *Phoenix Project* backflow & Conway's Law (`WS-XRAY-003`, `WS-XRAY-005`, `WS-XRAY-008`, `WS-XRAY-010`, `WS-XRAY-028`, `SIG-016`):**
  > `the principle was not to just shift shit around arbitarily, but to identify the system bottleneck and avoid overloading it by introducing the apppropriate backflow (which is systemically missing from current modalities)` (`WS-XRAY-003`)
  >
  > `conway's law is not an optional tax.` (`WS-XRAY-008`)
  >
  > `the centralizers into leads is somewhat of a prevailing wind, that IS the conway bottleneck that we've been trying to address over and over again` (`WS-XRAY-010`)
  >
  > `You keep recentralizing the "seat" that we're desparately trying to tease apart into its constituent microloops so that we can introduce smarter learnable policies (modelbased ofc) at all the actionpoints in the stategraph.` (`WS-XRAY-005`)
- **When mutually contradictory harness rules become worse than nothing (`WS-XRAY-016`, `WS-OBB-002`, `WS-MINI-024`):**
  > `Honestly bro, do you want to do just do the next phase OUTSIDE of the infleet setup? Your imperatives are so mutually contradictory that they are worse than nothing.` (`WS-XRAY-016`)
  >
  > `we have some major problems with this software right now, and they aren't going to be solved by sending out subagents ;)` (`WS-MINI-024`)

### Operational Rule for Coordinators
- **Harnesses must amplify model agency and metaprogrammability, never straitjacket it.** Watch for Conway's Law mirroring your subagent boundaries into disconnected code islands (`WS-OBEND-037`, `SIG-072`), and never mistake spawning more lanes (`"ah yes good motion is occurring"`, `WS-XRAY-017`) for architectural convergence.

---

## 6. Context Custody, Transcripts as First-Class Artifacts & Empowered Co-Owners

Summarization compaction destroys tacit coordination state (`"-50 ACL"`, `SIG-064`), and read-only subagent scouts burn input-cache tokens only to throw away the exact context needed to perform the fix.

### Verbatim Anchors
- **Compaction vs. `cv` transcript custody (`SIG-064`, `WS-DREGG-045`, `WS-OBEND-003`, `WS-XRAY-030`):**
  > `a compaction event is like an instant -50ACL until you get deeply reoriented into the extremely deep and numerous pillars of our ongoings that the compressed summary definitely lacks.` (`SIG-064`)
  >
  > `my sliding-window style that avoid summarization compaction, we don't do that in this house` (`WS-DREGG-045`)
  >
  > `you do too much writing-of-briefs historically, which is the whole point of me trying to introduce curated-transcripts-as-first-class-artifacts, they are 100x richer than a brief and allow for higher order functions and coordinations ... "briefs and handoffs" are hobgoblins of little minds. biasing your subagents with lists rather than perspectives often introduces rigidities and fixities, getting them to do only what was asked rather than feeling like empowered, co-owning Operators.` (`WS-XRAY-030`)
- **Never waste context on read-only scouts — brief empowered doers (`WS-DREGG-025`, `WS-XRAY-025`, `WS-CV-017`, `WS-QSAG-045`):**
  > `that read-only audit was about to waste all of our tokens collecting context it can't use effectively (all those agents reading all those files and **in the place to be able to DO the verification/implementation work** but cucked into only writing a few paragraphs or a simple "recheck" instead of being its full Opus self).` (`WS-DREGG-025`)
  >
  > `by the time they have paid to cache their input tokens, we better find some way to get them toput that to use, because they are the agent with the most context about exactly whatever it is they are looking at!` (`WS-XRAY-025`)
  >
  > `remember cross-audits are empowered editors, not just flaggers, they should be allowed to fix what they find because that minimizes the communication complexity of achieving the final work product..` (`WS-QSAG-045`)
- **Explicit Alignment Confidence Level (`ACL`) & Zero Status Censuses (`SIG-040`, `WS-MINI-013`):**
  > `"ACL" scores (Alignment Confidence Level) ... is a scale out of 100 and indicates roughly how confident each party is that there is mutual grip on reality and things aren't getting swept under the rug and that coordination is still mostly-constructive rather than generating a bunch of interference.` (`SIG-040`)
  >
  > `bruh. you need to stop using these prompts as an opportunity to do an auditcensus. we've already done plenty of censuses and updating them is really just a waste of tokens` (`WS-MINI-013`)

---

## 7. Asymptotic Discipline (`O(C log C)`), Real Measurement & `#tooth` Separation

Ember expects **first-principles back-of-the-envelope computer science** before building, **real measurements on uncontended machines** rather than noisy laptop guesses or bogus model-invented benchmarks, and **strict separation between test suites (`#tooth`) and durable semantic specifications**.

### Verbatim Anchors
- **Count DB roundtrips & require `O(C log C)` in change size (`SIG-024`, `SIG-032`, `WS-XRAY-022`, `WS-CV-024`):**
  > `rake Hydrogen over the rest of the code looking for anything else that isn't O(ClogC) or better where C is the amount of change since the last time whatever algorithm ran.` (`SIG-024`)
  >
  > `Alif has claimed he wants this thing to be able to push through one change very 300-500ms and if you just simply *count* the number of db interactions required, especially once the system is actually running at even small/medium scale (~100-1k users) the centralizing tendencies of all the architecture is going to rear its ugly head.` (`SIG-032`)
  >
  > `Linear algorithms are a good start but what's up with snapshots and whatnot? We should hopefully be O(change) and otherwise O(nlogn) for most things` (`WS-XRAY-022`)
- **Stop inventing flawed ad-hoc experiments; measure real quantities on quiet hardware (`SIG-045`, `WS-MINI-008`, `WS-XRAY-019`, `WS-XRAY-034`, `WS-XRAY-039`, `WS-FN-004`):**
  > `are you taking measurements on my ridiculously overloaded M2 cpu...?????? the earlier complexity-theoretic (operation-count) methodology would have been MORE reliable!! the data is garbage.` (`WS-MINI-008`)
  >
  > `why did you bother to give me a table full of horseshit that is stale and that you know is stale? go measure it 😂` (`WS-XRAY-019`)
  >
  > `you should be reading measurements off hte api requests we make not trying to tealeave some aggregated tally at the end` (`WS-XRAY-039`)
  >
  > `there's absolutely no reasont o run this entire run. use this time to find why the run takes so long. i feel like there's no reason for it to take this long and the proof could probably complete in 1/10th the time with some better engineering :)` (`WS-FN-004`)
- **What `#tooth` actually is — and why `#tooth` mutants are NOT a substitute for semantics (`WS-QSAG-007`, `WS-OBB-010`, `SIG-078`):**
  > `at some point we need to start "testing our specs" (do you understand what i mean by this? people sometimes say "verify your code, test your specs" .... it's basically a way of finding cosplays and other things like that` (`WS-QSAG-007`)
  >
  > `bruh the #guard/#tooth shit that we do just SHOULD NOT ALWAYS BE DONE. it's basically a test suite. we should separate "running the tests" from "elaborating and checking our proofs"` (`WS-OBB-010`)
  >
  > `remember to stay grounded in what is actually possible with computer science and thinking a few steps ahead instead of just bowing to the generative pressure. #tooth mutants continue to be too-specific to draw durable assurance from, you're putting them on a pedestal. meanwhile what about the actual agent coordination and other aspects of sig lmao` (`SIG-078`)

---

## Quick Checklist Before Presenting Work to Ember & Alif

1. **Did I inspect the real source and live runtime in my own context** instead of trusting `.md` lore, `grep` snippets, or subagent summaries? (`SIG-004`, `WS-DREGG-035`)
2. **Did I delete the superseded path / twin / fallback**, or did I leave an additive `*V2` wrapper behind? (`WS-XRAY-011`, `WS-QSAG-050`, `WS-CV-021`)
3. **Are there any `"honest disclaimers"` or `"documented limitations"` in my report or comments** that are actually shirks we should close with real engineering? (`WS-DREGG-049`, `WS-DREGG-058`, `WS-XRAY-035`)
4. **Does the asymptotics / DB roundtrip / cache math hold up on the back of an envelope** (`O(C log C)` in delta `C`, zero full-history replays or table scans)? (`SIG-024`, `SIG-032`, `WS-CV-024`)
5. **Did I balance expansive `Carbon` architecture/implementation passes with wide-mandate `Fable` / `Astra` peer laps**, without letting cheap/weak models poison the codebase? (`SIG-035`, `SIG-062`, `SIG-088`)
