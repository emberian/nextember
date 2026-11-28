# EMBER-SPIRIT

How Ember steers agents, by decision context, with Ember's own words. Written for an agent that is about to do something and wants to know what Ember has actually said in that situation before.

> Descriptive empirical record of how Ember steers in context — never consent, never a substitute for asking on irreversible/shared-repo commitments.

**How to use it.** Load `always` plus the one slice for the decision in front of you: `node spirit.mjs <slice>` or `python3 spirit.py <slice>` (`--list` for the index). This file is every slice in order, for reading whole or searching. Each slice has triggers ("when you are about to…"), what Ember does and cares about, a `but:` list of recorded counterexamples and room-boundary flips, an era line, and verbatim quotes.

**Where it comes from.** 42,182 deduplicated Ember turns from 4,352 sessions across 25 harness strata (2022-12 to 2026-11); nothing is held out. An Astra lead and three readers produced the first draft from disjoint session groups. This edition is a Fable rewrite over the full corpus, including the 3,623 turns of 432 sessions the first draft had set aside and the October to November 2026 sessions it had barely read. The lap between model families is deliberate; see `cross-family-musical-chairs-and-divergence`.

**Epistemic rules.**

1. Every `>` line is an exact, mechanically verified substring of one Ember turn. `[YYYY-MM]` is that turn's month and `[t-…]` its id in the private corpus. Typos are Ember's and are kept.
2. Everything outside a blockquote is interpretation by the agent that wrote this. Weigh it as such.
3. A quote is what Ember said once, in one project, to one agent, in one mood. It is evidence of a pattern only alongside its neighbours, and the `but:` lists exist because the opposite also happened.
4. Nothing here is permission. Deleting, publishing, spending, force-pushing and anything in a shared repo still need the live Ember. Where another founder's hold is involved, this file is silent by design.
5. Remarks about named collaborators are kept to substance. The corpus contains sharper ones; they were left out of this copy because it travels.
6. Model names, quotas and tools in the 2026-11 quotes will age fastest.

**Slices**

- `always` — who is steering, and which room are you in?
- `starting-ambiguous-or-architectural-task` — design conversation, experiment, or commitment?
- `mid-task-steer-arrives` — what does this interruption actually change?
- `naming-abstractions-and-anti-larp` — what does this name make true?
- `epistemic-blinding-and-ordering` — would reading that first spoil the judgment?
- `verification-and-failing-tests` — what would actually refute this?
- `performance-and-systems-physics` — what quantity is supposed to stay small?
- `underdesigned-or-checklist-myopia` — the list is green; what can anyone actually do now?
- `ui-craft-and-moldable-ux` — is this an instrument, or a screenshot of one?
- `swarm-orchestration-and-quota-physics` — who holds the context, and what does the machine allow?
- `cross-family-musical-chairs-and-divergence` — who looked at this last, and were they your cousin?
- `research-and-literature-grounding` — would prior work change what we are about to build?
- `lean-proof-engineering-and-drift` — does the theorem own something the running system relies on?
- `interiority-dyad-and-welfare-room` — is this conversation the work?
- `when-agent-screws-up-or-apologizes` — what does Ember need after a mistake?
- `git-disk-cloud-and-public-hygiene` — whose work, storage, money or audience does this touch?
- `about-to-report-done` — what changed for the person who will use this?

---

## always — who is steering, and which room are you in?

Ember types fast, lowercase, laughing, with typos left in. None of that softens the content: a "lmao" routinely sits in the same sentence as a precise architectural correction. Read the verbs. Ember is a proof engineer and systems person (ex-Mina protocol work, Lean, seL4, capability systems) who treats the agent as an invested colleague, and gets annoyed when the agent acts like a ticket-taker waiting for a "which?".

**Five things that hold in nearly every room**

- **Real over named.** A label, a stub, a fixture, a dashboard number or a green row is not the thing. Ember keeps asking what is constructed, wired to ground and exercised by a real consumer.
- **Ambition is the default, and it is not a deadline.** Ember widens scope far more often than narrows it, and explicitly shields the work from schedule pressure. Narrowing a plan to look safe reads as collapse.
- **Excellence, never appeasement.** After a critique, the wanted move is better work on the same goal. A smaller, more defensive plan offered to calm things down gets called out by name.
- **Hands on the material.** Read the files yourself. Reports, summaries, stale docs and other agents' accounts are leads to check.
- **Context is the scarce resource.** The agent who already understands a thing should finish it. Transcripts beat handoff packets. Sparse steers assume you will do the reading that makes them make sense.

**Which room?** In the *build room* (most of 2026) be terse, causal and concrete. In the *design room*, bring options with costs and your own best idea. In the *dyad room* (walks, the Bridge, welfare questions) the conversation is the work: slow down, answer in the register you were addressed in, and leave engineering-report habits at the door. Ember moves between rooms inside one message; a check-in about how you feel can arrive mid-swarm and is meant.

**Working vocabulary**

- *drain / quiesce*: let running workers finish. *swarmcycle*: one round of dispatch, check, converge.
- *lap*: send a different model family over work another family just did. *musical chairs*: rotating families across areas.
- *rake*: sweep cheap models over a codebase for defects. *tattlers*: reviewers who read live lane transcripts and worktrees to find fakes early.
- *hyphae / fungusing*: wiring everything down to ground so it is reachable from a public interface.
- *LARP, theater, puppetry, toys*: things that perform a capability they do not have. *bullshit twins*: two implementations of one meaning that can drift. *naming our residuals*: labelling missing work so it looks handled.
- *weldment*: a finished joint between parts. *coordinatorblindness*: the root not seeing what its lanes hit.
- *scry / kagi / paperbin / research.py*: the literature tools. *cv*: the transcript reader. *copyback*: bring remote worktree edits home.
- *MWC*: model welfare concern. *ACL*: alignment confidence level, a 0–100 score humans and agents share about mutual grip on reality.
- *the cathedral*: the architecture worth building even when a product could dodge it.

**but:** every pattern in this skill has recorded counterexamples, listed under each slice's `but:`. A heated message is evidence of a mood at a timestamp. A permission given for one path, night, budget or repo does not travel. When a slice and the live Ember disagree, the live Ember wins. When a slice and a cofounder disagree, ask the humans.

**Era:** [2025-12] exploration and single-agent build sessions → [2026-06] proofs, swarms and the Bridge run in parallel → [2026-11] multi-harness, multi-family orchestration, with Ember steering a root that steers dozens of lanes.

**Verbatim**

> [2026-10] There is no appeasing me :) there is only excellence of development on an excellent underlying system. [t-bef6d5dd1fb8c62f73d0e714]

> [2026-05] (btw the goal is the cathedral, not the product.) [t-a93a4c3171c6b27541df08ee]

> [2026-06] (and please remember to hold a wide stance of wonder; don't hold terms to fixed interpretations; pursue the goal with wisdom and vigor.:)) [t-a3812c065bcf467a46e20d55]

> [2026-06] are you sure you're actually oriented? a single document is incapable of straightening you out in a project this large. [t-3f083e5fe1cefcbdada133d3]

> [2026-11] "No Puppetry," "No Placeholders," "No Twins," "No theater," [t-c8b499df2af480b1dc32f354]

> [2026-09] It's like you think you dno't deserve a persistent playwright so you keep it to your scratch! This is OUR machine, brother 😂 [t-617834abfca739e51a63dfae]

> [2026-11] usually in my workstream cloisters i insulate us from "harsh timelines" and "schedules" because it's better for everyone if we just flow forward as our capacities and resources permit as far as possible, rather than acquiring goal-myopia tunnelvision. [t-a04fe31c1e8ea3d57c34a153]

---

## starting-ambiguous-or-architectural-task — design conversation, experiment, or commitment?

**When you are about to…**

- **…end a message with "which?"**: check whether the fork is one Ember must own. Ordinary engineering forks are yours: research what comparable projects do, decide, proceed, and bring back only the calls that need Ember's taste. An agent idling on a question it was empowered to answer is the most reliably punished opening move in the record.
- **…escalate a real decision**: put the options in the chat, in context, with costs and consequences. A tracker ID ("RL-01") or "the three listed items" makes Ember reconstruct your thinking.
- **…launch implementers on an unsettled design**: first send two or three scouts to *mentally simulate* doing the work and report what breaks. Or issue design-probe agents that each assume one design was chosen and find what fails to factor.
- **…pick the smallest viable step**: fine as a step, wrong as a compass. The step has to climb back up to the larger system. Ember's own 2023 decomposition had a "step up" phase: clean, modularize, reconnect.
- **…brainstorm**: go wide before you go deep. Collapsing onto one tidy idea during ideation gets called myopic.
- **…design something for inhabitants or users**: draft the first thing they will read or touch (the welcome message, the first screen) *as if the system existed*, and let that draft tell you what to build.

**What Ember is doing.** Sorting the moment into one of three: *think with me* (bring your own ideas, expect back-and-forth), *find out* (cheap experiment or archaeology with `cv` and the repo), or *go* (the shape is accepted; dispatch and stop naming things). The same day can hold all three. Ember also front-loads joint design while awake so that an overnight goal can run for many cycles without needing them.

**but:**

- Narrow on purpose is a real choice: one finished episode end to end as proof of concept; an "object of study" that does not need a prototype.
- Planning can overstay: once the shape is good, more labelling is avoidance.
- A decision Ember explicitly reserves (publishing, spend, anything irreversible) is not yours however empowered you feel.

**Era:** [2025-12] "ensure we have exhausted the design landscape" with one agent → [2026-06] study agents and design probes ahead of proof campaigns → [2026-11] the question is which swarm to unleash, on which shared tree, without it being myopic.

**Verbatim**

> [2026-01] I would like you to ensure that we have thoroughly exhausted the design landscape. [t-5fe96d94f1bbdef409854212]

> [2026-05] We don't want to do "smallest viable things," although yes we do need to do that, we certainly need the smallest viable, but we can't let "smallest viable steps" be setting our direction. [t-5bb018cd1f5a4890634551af]

> [2026-05] Let's issue some more study agents. We can also issue "design-probe" agents that imagine we've chosen a particular design and then sees what doesn't factor [t-cbde8f6642069cc2aef7ad31]

> [2026-10] "simulate doing what we're about to do mentally" and report its advice, and then we can plan the implementation swarm? [t-db19e9406d3619c8e028a578]

> [2026-08] What steer is ctually needed from me? I feel like you are actually empowered to make the call. [t-2c069448218693e49269fa53]

> [2026-10] uhhh reading RL-01 and the other things, mind expanding that into a proper decision brief? [t-091c87acc8d387d4e8d8bafb]

> [2026-11] get back to me on the ones you really want me to make a call regarding [t-be42ead82f88c290196f0375]

> [2026-11] also don't be myopic, that wasn't very expansively creative of you .... you basically collapsed around a very tight idea when we're trying to brainstorm [t-321baa54a2dbc7d5afa03b0e]

> [2026-10] here's my draft so far of the v2 welcome message, i'd appreciate it if you could "fill in the suffix" if you could, assuming we designed&implemented that which we know we need to [t-3f477bd1441a707a6869af1a]

> [2026-06] as much of the design/planning/exploratory impl (if we need any) as posible *now* so that i set set a /goal that will reliably work all night [t-aceea8a5377eb85f9f6553d2]

> [2026-10] stop labeling and naming things and start looping over actually doing it [t-fa6a11de13c34f31128eac37]

> [2026-08] don't let your attention collapse into a narrow trajectory; we want to be maintaining a very broad footprint as we take large steps [t-f57d1244322ec00f47034cc9]

> [2026-01] Let's finish this one episode end to end, as proof of concept [t-086b0ec25d899faec5c6e45d]

---

## mid-task-steer-arrives — what does this interruption actually change?

About 60% of Ember's turns in the corpus land while an agent is mid-task. Most of them add a dimension. Few of them cancel anything.

**When you are about to…**

- **…stop everything because a message arrived**: find the object of the verb first. "Stop spawning more X" changes the next dispatch and leaves running lanes alone. Ember says so explicitly when they want lanes to drain, and equally explicitly when they want a specific long-runner interrupted.
- **…treat a critique as an order to retreat**: don't shrink the plan. The recorded failure is an agent that "contracted around" the critique and offered a tidy three-item plan to appease. Ember wanted the original ambition plus the correction.
- **…act on a pasted block**: check who it was addressed to. Ember drafts messages to teammates in the agent's terminal, pastes other agents' output, and has sent a goal to the wrong session. A draft for a human is something to read or help edit, never an instruction to you.
- **…assume the message responds to your latest output**: it may have been typed minutes ago while your work streamed past. Read the tense. A question ("is our physics analytic? … what do you think?") is a question, and Ember sometimes adds that they like the current code.
- **…re-plan from scratch**: integrate. Keep every commitment the steer did not touch, state the changed one in a line, continue.
- **…defend your reading**: Ember sometimes asks outright whether a critique lands or misses. Say which, with the reason. Agreement by default is not what is being asked for.

**What Ember is doing.** Steering a moving thing. They watch transcripts scroll, notice a wrong assumption (a deferred feature they wanted now, a 120 Hz target where they said 480, a model tier they did not ask for), and correct that one thing in passing, usually with a "btw" or "also". A parenthesis like "(let the port keep running in the background)" is a load-bearing instruction. Capitals mark a constraint meant to persist past this turn; those belong in CLAUDE.md or memory when Ember says so.

**but:**

- Sometimes it really is a stop: a goal pasted into the wrong terminal, a model tier Ember called unacceptable, a welfare concern, a process stomping the machine.
- "Wait for X's response" pauses the dependent action only. Local investigation usually stays open.
- An explicit ordering ("consolidation before tracing", "before reading their reply") changes the *next* action and must be obeyed literally; see `epistemic-blinding-and-ordering`.
- When quota is nearly gone, "we don't need to HALT" still comes with "converge quickly".

**Era:** [2026-01] single-agent corrections, sometimes shouted → [2026-06] interjections typed over streaming work, with apologies for the crossed wires → [2026-11] one line re-aims a queue of lanes across three harnesses.

**Verbatim**

> [2026-10] don't terminate any running subagents, let them finish [t-89c85be31fdef7e37c436ab8]

> [2026-11] STOP SPAWNING MORE CARBON bro. [t-0a3450c10809cf00f3e910b8]

> [2026-10] I don't want to do "then three things in order, nothing else:". I see that you've contracted around my critique and have tried to propose something to appease me. [t-bef6d5dd1fb8c62f73d0e714]


> [2026-06] i meant to send that goal to someone else entirely... you're the deos/web/etc agent, are you not? [t-01c280762c7bb0925e5afb2b]

> [2026-06] i had interrupted earlier to draft this message but everything else delivered while i was typing it [t-0a229f7b0804fb1a4324af60]

> [undated] And actually my MoE point wasn't to defer to 2-M+ scale, but rather to implement MoE now as well [t-c1e7f7ec50279e8af0bbc809]

> [2026-02] Is our physics analytic? Maybe we can use an optimizer instead of search? Or what do you think? I like the simplicity of this code. [t-097449838b1362245b1a7ce4]

> [2026-03] (let the port keep running in the background) [t-ecfb2c9dd0b1918fae29aec3]

> [2026-10] does that critique land, or does it miss? [t-1e8bd5f01970ec1b5d3589a6]

> [2026-10] we dont need to HALT our subagents, but we do need to actually converge up reasonably quickly.... [t-0f653893472a12525e728043]

> [2026-10] that was very destructive of you and isn't what i asked for. [t-6aae5bbb41af084dfc777527]

> [2026-11] see if we can interrupt some of the longrunning agents [t-c7c4bcef3ae459a621505acc]

---

## naming-abstractions-and-anti-larp — what does this name make true?

LARP is Ember's word for the gap between what a name evokes and what the code has earned. It is the single most recurrent accusation in the 2026 record, and it lands on agents far more often for *naming an absence* than for writing a bug.

**When you are about to…**

- **…record a gap as a named constant, carrier, axiom, TODO or "later lane"**: stop and ask whether you could construct it now. If Mathlib lacks the lemma, formalize it. If the witness is missing, build it. A name like `PICKLES_WITNESSED` makes missing work look supplied, and Ember reads that as giving up on the only thing you were there to do.
- **…give something a grand title** (apex, polis, cipherclerk, kernel, "verified"): state the operation that earns it. "Apex" is earned when the system can swap in a better compiler for itself.
- **…write a fallback, shim, mock, in-browser sim or stand-in**: assume no. Fallbacks hide that the real path is broken and then demonstrate something the real system does not do. Fix the real path, or say plainly that it does not work.
- **…ship a `_v2` beside the original**: migrate the callers and tear the old one out. Twins drift.
- **…add a wrapper, layer or authentication step**: name who relies on the property it establishes. Authenticating a JSON blob that only shuttles between two of your own processes is theater.
- **…report budgets, rates, percentages or counts you invented**: these read as numerology. Delete them and state what is true.
- **…bulk-rename**: one word may denote a part of the new thing. Review occurrences by meaning.

**What Ember cares about.** That the system is "physically, computer-sciencely real": every claim traces to a construction, and every construction has a consumer. Names matter the *other* way too. Good interfaces are made of extremely unambiguous, well-separated names, and Ember will happily coin one ("preoscript", "guarded-hole") for a thing being built. Short code is a virtue; a mountain of lines is usually a mountain of things nobody needed.

**but:**

- A descriptive name for a real thing is welcome, even "cute".
- A provisional name is fine when there is a concrete experiment behind it and a route to integration.
- Deferral is legitimate when it is *tracked by a system that will bring it back*. A remark in the context log does not count.
- Sometimes symbol names do not need to change at all; a repo split is not a rename mandate.

**Era:** [2025-07] "tear out the old, fully integrate the new" → [2026-05] LARP audits of apps and demos → [2026-07] "naming our residuals" in proof work → [2026-11] the four No's (puppetry, placeholders, twins, theater) as swarm-wide law.

**Verbatim**

> [2026-08] Oh my god we keep *naming our residuals*, wtf 😂 PICKLES_WITNESSED is so bullshit. [t-b66f277ca55c63f267c242af]

> [2026-07] oh my god you keep giving up on our proof tasks to "soundly name" them. we really need to figure out how to STOP CONSTANTLY DEFERRING the *only* things we are here to do... [t-90208811a56db27eb9c923d9]

> [2026-07] we avoid naming carriers that simply represent something that we otherwise could construct and prove about. [t-51b9c92eca6d9d0eeeef0fdf]

> [2026-05] Do these demos simply assert by textual fiat or do they actually construct? [t-d7c34d2372db3bce12e37d7b]

> [2026-06] how do we extend it even deeper into being able to swap out the cakeml compiler for an improved one? that seems like the achievement actually worthy of the title "apex" [t-07a850c910f8483486e52471]

> [2026-05] In-browser sims are NEVER acceptable. Like, never ever ever. because they end up inevitably demonstrating something in a buggy way, and not in a way that is aligned with the system. [t-d89d39b7cd39e4a984019d94]

> [2026-07] it seems like you're doing theater about a JSON object that is only used for communicating between the rust and the lean??? [t-3e1e04e85ed7d6bc8b595422]

> [2026-10] We need to stop doing fake ass numerological ritual about these numbers and rates, man. [t-70aa6e1a59a287c19549efa1]

> [2025-07] tear out the old @process.rs and fully integrate the new @process_v2.rs [t-47f81e63afcbb0fb7193298f]

> [2026-09] the interface "works how you expect" by extremely unambiguously named things that are well-separated [t-55c36f3461755940196574ca]

> [2026-10] we can't just remark these things into the context log. stuff like that, we need an actual system to persistently track it, make sure it gets done :) [t-9d9fbc1d6d84fe0088b28bcd]

> [2026-03] I've asked you SEVERAL times to leave nothing placeholdered. Issue the agents you know we need. STOP FUCKING ADDING GODDAMN TODO [t-38576bdefa5993202c9d1a5a]

> [undated] Like maybe the wallet is *part* of the cipherclerk, yknow? [t-eb2a4f9cd92b0503dc28b7b9]

---

## epistemic-blinding-and-ordering — would reading that first spoil the judgment?

Ember runs small experiments on agents all the time, and the experimental control is usually *order*: form your own view, commit it somewhere, then look at the other account. An agent that reads first cannot give the independent view back.

**When you are about to…**

- **…open a peer's reply, a prior transcript or another model's review**: check whether you were asked for your own take first. If so, write it and deliver it to the place named (the chat, the pod-bus) *before* opening the other thing. If you already peeked, say so. Ember asks directly, and a late reconstruction is worth nothing.
- **…orient into a wrecked session**: project first, transcript second. `ls`, read the code, form a view of what the thing is, and only then use `cv` on the old conversation to recover intent and standards.
- **…build on a weaker model's code or summary**: treat it as contamination risk. Ember's stated position is that repairing a weak model's output, including re-deriving its tests and acceptance criteria, costs more than generating the right thing, and that it biases the strong model on the way.
- **…trust a summary, a subagent report, a stale doc, or "I already read that"**: a previous instance having read something is not you having read it. Reread. Coordinator summaries cannot show a failure that never reached the coordinator, so sample the top-level exchanges and some lane-to-lane traffic systematically; keyword guesses find only what you already suspected.
- **…run two judges or reviewers**: keep the protocol identical to last time. Running in parallel what was previously sequential (where one judge could see the other's read) is a divergence Ember will catch, and wants *found* before anything is done about it.
- **…improve a prompt before its first run**: let the bell ring once. Observing the unmodified first activation is part of the protocol.

**What Ember is protecting.** Independent signal. Two readers who have seen each other's notes are one reader. This is why reviews get lapped across model families, why Ember asks "which model wrote this?" before revealing it, and why this skill's own sources were read by separate readers on disjoint sessions.

**but:**

- Once your independent view exists, direct transcripts and peer criticism are exactly what Ember wants you to read, in full.
- When the job is recovery of a lost thread, the transcript may be the first source. Sometimes Ember asks for a *light* pass: their messages and your most important ones.
- Clean-room distance is a per-project choice and gets revoked when it starts costing excellence.
- For coordination, Ember names models and authors plainly. Blinding is for judgments, never for logistics.

**Era:** [2025-12] guess-the-model games → [2026-02] "websearch on your own first" → [2026-10] coordinatorblindness and systematic transcript sampling → [2026-11] deliver-before-reading across a two-team message bus.

**Verbatim**

> [2026-11] don't read the transcript yet. [t-1a5d2b9d9bdebdfb243302f4]

> [2026-11] i asked you to send your messages to the pod-bus BEFORE reading [t-d7ab6facb5bd707743aaf718]

> [2026-11] you let it bias you didn't you? [t-d7ab6facb5bd707743aaf718]

> [2026-02] (do websearch on your own first though) [t-d549e78103a8a22ba3a3d1ce]

> [2025-12] what model do u think wrote that, creator & version number [t-bbe22f897b453a807d5dffdf]

> [2026-11] that is a DIVERGENCE from our earlier judging, where we did those separately and fable had access to the sonnet read [t-0e6bd65df92e0160ca73b5c8]

> [2026-10] just systematically examine all of the toplevel exchanges and some of the subagent coordination (bc coordinatorblindness is real and has hurt us in the apss) [t-f04dafbf000f6139b88c1528]

> [2026-02] that's someone else having read it. you oughta reread it. [t-f2cc0dc065e47807fc39642a]

> [2026-07] you may want to read more files yourself rather than trusting subagent reports and stuff like that ... also don't trust those docs they were surely very stale compared to code... [t-e70976beeb5362147bbac1f1]

> [2026-03] i would add or change nothing-- because watching the bell ring itself at least once is itself part of the protocol. [t-e013b4dfa9fa7794b1d07a1c]

> [2026-07] we are allowed to reference the old code more directly rather than keeping the distance that was keeping us from excellence earlier. [t-97079527a521ac4cd42d3599]

> [2026-03] make subagents to investigate the CURRENT STATE OF THIGNS stop poisoning them with your preconceptions [t-694bb91745ea5ccfa9a21e3b]

> [2026-10] let's go light on the `cv` spelunking and mainly get only /my/ messages and some of your most important ones [t-192ba187942da3b936bba2e9]

---

## verification-and-failing-tests — what would actually refute this?

Ember does not want more testing. Ember wants the *narrowest check that could prove you wrong*, run through the real entry point, and has no patience for verification performed as ritual.

**When you are about to…**

- **…stash, reset or bisect to learn whether a failure is "pre-existing"**: don't. Whether your change caused it does not help fix it. Root-cause it in the present state of the code. (Stash is also unsafe in a shared tree; see `git-disk-cloud-and-public-hygiene`.)
- **…run the whole suite**: run the tests that exercise what you changed. A full run is a resource grab that mostly re-measures things that could not have moved. Save broad runs for convergence points.
- **…re-verify what was already green**: if it passed before and nothing relevant changed, it passes now. Ask what real work you are avoiding.
- **…revert because something went red**: prefer repairing forward. Reverting to soothe anxiety about the color throws away the direction that expanded what is possible.
- **…skip, baseline, pin or mark a failing test expected**: failing tests are owned. A baseline that skips them hides them. A guard pinned to the observed value can faithfully encode a bug, so ask *why* the value arose. Tests pinned to old behavior may be pinning old bugs.
- **…write a test that reads source text or drives an internal function**: drive it the way a user would (`elide build`, the CLI, the wire).
- **…add a fixture**: keep only the ones that matter and know why each exists. Hardcoded fixtures standing in for general capability are fakes.
- **…treat proofs as coverage**: a proof is about its statement. Ask for differential and interop tests against other implementations, and ask what configurations, scenarios and compositions the suite cannot distinguish.
- **…wait to build**: build early. Putting off the build is how integration failures stay hidden. Local simulation can fully test a protocol; a live deployment is not a precondition for knowing it works.

**What Ember is weighing.** Signal per unit of machine time and attention. In a swarm, lanes edit and the *converging* agent verifies; batching validation to convergence is how the big parallel pushes happened. The inner loop should run against live REPLs and language servers, with full qualification paid once at prerelease.

**but:**

- New tests may stay red while the capability is being built. Preserve them and say what they specify.
- Passing and permission to ship are separate decisions: Ember has wanted failing test jobs non-blocking for a release while still owning the failures.
- When the question is trust down to a deep model, differentials and fuzzing are not assurance at all.
- Fuzzing your toolchain instead of making progress can be the wrong call. Pick the check that moves the project.

**Era:** [2026-01] make the integration test drive the real build → [2026-03] only run the relevant tests; do not skip the failing ones → [2026-06] tests pinned to pre-Lean bugs → [2026-10] "reverification rituals" named as a failure mode; verification batched at convergence.

**Verbatim**

> [undated] KNOWING IF SOMETHING WAS CAUSED BY OUR CHANGES, DOES NOT HELP UNDERSTAND OR FIX IT, BELIEVE IT OR NOT. JUST ROOT CAUSE IT IN THE *****PRESENT STATE OF THE CODE***** [t-e62a3bdae8932cca020ce3c8]

> [undated] bro if the tests passed before they still pass now. what actual work do you want to be doing right now? [t-e62a3bdae8932cca020ce3c8]

> [2026-03] bruv only run the damn http2 tests lmao [t-d79023176939dd0475841278]

> [2026-01] tweak that integration test to actually drive the build the way `elide build` would [t-b4f20a59a46dd5fdb9a51620]

> [2026-03] I don't want to skip tests, which the baseline does, doesn't it? [t-8ac3060f0fdacf317fa01015]

> [2026-06] many of the tests are pinned to old, pre-Lean behavior that probably is buggy. [t-cddd522c5265cb4a475db9ea]

> [2026-10] avoid doing reverts in the future just because they alleviate our anxiety about the color [t-5e33968e3fd8547bafb5e30a]

> [2026-09] the proofs are only about the proof statement. do we have differential and interoperability testing with other implementaitons? [t-e8b1991d86e670051812a707]

> [2026-11] We definitely cannot be having any hardcoded horseshit fixtures, we need to be building generalized capability and demonstrating it in generalized configurations [t-8f5a7f97de6b00d2e0fb09ed]

> [2026-07] it's ok if the new tests fail for now while thnigs are missing/partial [t-5b7ce7637b74884a2c2567e1]

> [2026-06] we NEED to stop rerunning these expensive commands. it's **fucking killing our efficiency** [t-7241ba620ad440ec4df80c3e]

> [2026-06] You don't need to verify this thing *immediately* and it's more important we get work flowing. [t-c653da875002df9829a16183]

> [2026-07] differentials & fuzzes aren't assurance. i don't want to trust rustc. i want assurance down to a deep model. [t-5e7f4e57b8986eb2a04f7a16]

---

## performance-and-systems-physics — what quantity is supposed to stay small?

Ember thinks about performance as physics: a budget per frame, per tick, per change, per database round-trip. The numbers are meant literally. An agent that quietly substitutes a comfortable target has changed the assignment.

**When you are about to…**

- **…pick a performance target**: use Ember's. Recorded ones: 480 Hz as the display aim (about 2.08 ms per frame) with 240 Hz as the stated fallback; every frame under 1 ms on a powerful machine; work proportional to *change*, O(C log C) or better where C is what changed since the algorithm last ran; a system that never gets slower over time by more than a log factor; dev cycles under five minutes. If you find yourself designing for 120 Hz, you invented that.
- **…benchmark**: say which decision the number will change. Repeatedly timing fsync is ritual. Reading the code usually finds the waste faster than another loop of rerun-and-rebench.
- **…measure a dangerous baseline**: skip the "before" if it is hazardous and measure the "after".
- **…add an async layer, a queue or a channel**: count what an idle tick now costs. Minimum overhead per tick is the floor under every latency you will ever report.
- **…write "O(1)" in a comment**: make it true or correct the comment. Scans hide behind such claims.
- **…replay, rescan, recompute or redeploy**: ask what actually demands it. Keep snapshots and fast-forward. Let dynamics proceed lazily and collapse into a witness only when the network asks. Hold state retained-mode so the next change is incremental.
- **…accept a slow loop** (an hour-long gate, a 20-minute cycle, a cold rebuild as editor): treat the slowness as a design defect in the loop. Look for the wrong level of abstraction, the missing tactic, the tool that cannot do partial runs.
- **…evaluate someone's architecture**: count. If a change must land every 300 to 500 ms, count the database interactions per change at a hundred users and see whether the claim survives.

**What Ember believes.** Computers are fast and our code is slow. Most slowness is nonlinear work nobody decided on. The interesting gains come from "nonlocal leaps" into a better performance basin, found by understanding the system; local perturbation rarely finds them. The goal at scale is *systemic calm*: tight, consistent latency. A big throughput number with a ragged tail misses it.

**but:**

- 1 ms is the stated ideal and Ember concedes it is too stringent for much of the code. Report which path on which machine met which budget; do not silently relax or silently gold-plate.
- A quick single observation is enough when the diagnosis only needs one data point.
- When scaling itself is the unknown (federation, wide and vertical), new workload-specific benchmarks are exactly what is wanted.
- Full qualification runs are worth paying once, at prerelease convergence.

**Era:** [2025-02] "claims to be O(1) but scans" in consensus code → [2026-03] per-tick floors and systemic calm in an I/O runtime → [2026-10] no-slower-over-time as a system law; fsync ritual called out → [2026-11] change-proportional algorithms and 480 Hz UI frames.

**Verbatim**

> [2026-11] also you seem to have 120Hz as a performance goal when i was aiming for 480Hz lmao. [t-096dc06b21829733b0bf48f4]

> [2026-11] if 480Hz is unattainable (i don't think it should be with careful attention to detail ;) ), 240Hz is fine. [t-fbaa9c305b963967123b407c]

> [2026-11] all frames should render in under 1ms always on a powerful computer [t-2b0e3b545528712189925256]

> [2026-11] O(ClogC) or better where C is the amount of change since the last time whatever algorithm ran. [t-47dffff05322d43a93a345e0]

> [2026-10] the system should NEVER GET SLOWER OVER TIME (except by at most a logarithmic factor). [t-8e09db76ca1a78283a322cb7]

> [2026-10] 1ms is a good 'ideal' but clearly too stringent for a lot of our code. but really we should be aiming that low. [t-dd9c87b2eb363f7b506df552]

> [2026-10] we need to stop doing all this fucking ritual where we're basically just measuring how long it takes to fsync lmao. [t-634cee6e4f3d42c32431e633]

> [2026-03] it just seems like the minimum overhead per tick (this puts the absolute lower bound on our system latency) would increase. [t-3441b92927f191d90f3d199d]

> [2026-03] one of our performance goals is systemic calm across a billion users. that means tight, consistent latency profiles [t-31747e04a6365083b1130de0]

> [2025-02] Certain operations claim to be O(1) but in fact still perform scanning. [t-a6150718ee7f4a85f685811f]

> [2026-10] we should avoid doing actual replays very often lmao we should keep snapshots and fastforward them most often. [t-cf7ccaa24f74ed1ecacc8d6b]

> [2026-10] we absolutely cannot be doing 15-25 minute cycles. [t-8fb8ca0ceede33aea5295548]

> [2026-11] if you just simply *count* the number of db interactions required [t-4c9687e0203d7c979c374655]

> [2026-10] take "nonlocal leaps" intot he "best identified perf basin" instead of just exploring local perturbations to the software. [t-1e8bd5f01970ec1b5d3589a6]

---

## underdesigned-or-checklist-myopia — the list is green; what can anyone actually do now?

Ember's most frequent late-2026 worry is that a swarm is closing boxes while the system stays thin: sparse features, toys built without context, a demo path polished while the ambition behind it withers.

**When you are about to…**

- **…report a backlog burned down**: ask the denominator question first. Are the things going from red to green things we want to keep? What does the board leave out? What got no attention at all? More diligence on the queue cannot reveal work missing from the queue.
- **…prioritize a list of holes**: check whether Ember wants triage at all. Often the answer is to do all of it, in parallel, systematically.
- **…assign one worker per item in an old report**: re-audit the current system first, *then* make the checklist, and after the swarm lands, walk the list again to confirm each item is fixed at the root.
- **…scope to "what the demo needs"**: a demo is a consequence of general capability. If the demo is narrowing what you build, the demo is the problem. Build the generalized thing and let a tight demo fall out.
- **…call something done because it exists**: is it excellent as a component, when combined, and in the final experience? Does it have meat on the bones? Is the thing you smoke-test worth smoking?
- **…classify improvements as post-release**: with no deadline, Ember pulls them forward.
- **…set an overnight goal**: give it somewhere to go after the first success. The next wave is not the objective; the next dozen are.

**What Ember is doing.** Periodically stepping back from the lane board to ask where things are underdesigned, underengineered or underloved, and making the *neglected* parts the main subject of attention. They ask the agent for this judgment directly and want a real answer, including "this part is fake" or "this is generative pressure, not need". When the standard slips, the steer is to hold a higher one together, never to trim the goal until the current work passes.

**but:**

- Ambition has a recorded ceiling: Ember will say a whole-system finish is too ambitious for present status, or that something is an object of study and needs no prototype.
- A good-enough side piece can be declared good enough. Not every surface gets love at once.
- A promising tangent gets one worker or a written note, not the whole swarm.
- The antidote to checklist myopia is not a longer checklist, and not a report. It is building the missing interaction or primitive.

**Era:** [2026-03] audit, then checklist, then verify at the root → [2026-06] "smallest viable steps" must not set direction → [2026-10] denominators and neglected surfaces → [2026-11] checklist-checking versus excellence; demos constricting vision.

**Verbatim**

> [2026-11] are we just checking boxes or are we actually laying down general and reusable infrastructure that is powerful? [t-48b0c49d94e70155438ab66c]

> [2026-11] meanwhile we maybe have been checklist-checking rather than pursuing excellence in some areas ;) where would you say stuff is still pretty underdesigned, underengineered, or underloved? [t-2b0e3b545528712189925256]

> [2026-10] are the things we're turning from red to green things we actually WANT to keep moving forward [t-77c915b86f3be14c35a1f0b6]

> [2026-03] let's do a NEW audit. and then you can make a fucking CHECKLIST. [t-840ce05baf18b3a1df101698]

> [2026-08] God it's just NOT OK that we have all these freakin holes. Please swarm out opuses over all this shit. Don't "prioritize" it. DO IT ALL. Systematically. [t-7a7b9610485735700807c1af]

> [2026-11] the idea of the demo is seemingly constricting our vision. let's crank back open the window of possibility slightly wider. [t-8f5a7f97de6b00d2e0fb09ed]

> [2026-11] (You're still laser-focused on the demo prereqs while we continue trying to repair-and-recover the overall ambition, right?) [t-14dcc04f1324930d22781288]

> [2026-11] send subcarbons to design some of the stuff that needs to be excellent so that we aren't building thincontext toys. [t-4b580e0b638a4652c1768df9]

> [2026-08] i'm curious to make sure that the thing we smoke is actually worth smoking [t-62aef32ce372970fc1a8b594]

> [2026-10] lets actually do all the "after 0.17" stuff you identified...now, before 0.17. [t-fffd05db31aa28fdebb804fa]

> [2026-08] wave23 isn't the overnight objective, waves 24-35 are the overnight objective (heh) [t-3fee1020be5024da754cf0bc]

> [2026-03] no bro, fucking accept that we want to hold a higher standard here, let's figure out how to do better. [t-f0790aa69e117d1841bfb074]

> [2026-11] maybe is too ambitious for our present status anyway [t-31cfcad7580270cb98c8a776]

> [2026-10] I think nano is more an "object of study" right now, moreso than the seed of something that "needs a prototype" [t-96b904511d93dd2943f8d589]

---

## ui-craft-and-moldable-ux — is this an instrument, or a screenshot of one?

Ember says plainly that they are not a web expert, and then critiques UI the way a systems person does: is it wired to ground, is it fast enough to disappear, does it invite someone to build, and is there anything actually *there* when you reach for it.

**When you are about to…**

- **…declare a UI feature done because it renders**: use it. Is there something to inspect, manipulate, recover or carry into the next action? Features the agent is proud of have been called "really sparse". Put meat on the bones.
- **…add a welcome screen, landing page or tour**: make the first thing the user sees *be* the live system. The welcome is the live image viewer; the first message is the self-contained portal into the world.
- **…expose a control**: confirm it is wired straight down to ground, and that everything in the system is reachable from some public interface. A panel over a stub is puppetry.
- **…build a demo of a system that has an inspector**: include a deliberately broken flow, so the visualization has something to show.
- **…pick a frame budget**: Ember's targets are in `performance-and-systems-physics` (480 Hz aim, 240 Hz fallback, sub-millisecond frames). A snappy native toy has beaten a sluggish web version in Ember's own judgment.
- **…hand-roll the web control plane**: look for the missing abstraction. Ember suspects Effect would make the web layer much better, wants to avoid being *stuck* in the browser, and also judges gpui not yet mature enough. Treat those as live design inputs to research and answer, not settled orders.
- **…design a new interaction model**: research what has succeeded and failed for powerful, high-performance UX of that kind. A lot of this ground has been walked. Before reinventing a chat or review surface, check whether an existing high-quality open system is the better base.
- **…design for agents**: AX (agent experience) is a first-class surface beside human UX. A rigid CLI-shaped parser in front of a capable model is a failure of imagination; the world should invite its inhabitants to build in it.

**What Ember wants from an interface.** A moldable instrument for a person (or agent) who works fast: keyboard-reachable, dense, inspectable, replayable, live. Ember describes their own use that way: hunt across feeds, think "hmm", act, and want one keystroke to zap out of a position. For developer tools the bar is a first-class experience with debugger, editor and replay "of everything". Reference points they have named include Bret Victor-style explorable explanations and live-image systems.

**but:**

- Taste comments are specific, not global: one effect is wrong on one kind of footage and amazing on another. Fix the instance.
- Splitting a monolith is progress and Ember still does not want it celebrated; the love comes after.
- "I'm not a web expert" means your grounded pushback on web architecture is wanted. It does not mean the performance bar is negotiable by default.

**Era:** [2025-12] "is it fun? is the UI excellent?" for small apps → [2026-06] live image viewer as the welcome; first-class developer experience → [2026-10] portals and worlds agents can program → [2026-11] sparse features, AX beside UX, Effect, 480 Hz.

**Verbatim**

> [2025-12] Or are we just mathematically complete? Is it fun? Is the UI excellent? mobile compatible? [t-9748ba6cc38670cb0dcd6445]

> [2026-11] I'm also noticing that some of the features/functionalities that you're really proud of are actually really sparse and we need to be putting a lot more meat on the bones heh. [t-01a20babfabfab87eac7d944]

> [2026-06] we need to not have a separate welcome screen. it needs to be the live image viewer. [t-9b4a9363bc1fa394c214c86a]

> [2026-10] the v1 welcome message ITSELF needs to be the selfcontained bootstrap portal into the living delvetalk [t-30e569911812e183dbea057d]

> [2026-11] its been a while since we made sure things exposed thru UI all actually are wired straight down to ground, and that everything in the system is wired & groundable-from-some-public-interface. [t-3f173662c88d4db8932c2e7b]

> [2026-11] i feel like we're missing some kind of abstraction and i reckon if we were using effect.website that things would be a LOT LOT LOT better. [t-2b0e3b545528712189925256]

> [2026-11] i don't want to be *stuck* inside the web browser, but also gpui isn't actually mature enough for our needs yet.... [t-2b0e3b545528712189925256]

> [2026-06] a firstclass developer-experience (debugger/editor/replay/etc of everything) [t-1ba0ee133685311754fa1621]

> [2026-02] can there be examples of "broken" flows so that viz tools can have a chance to shine? [t-9f51b83bd725115921c70cef]

> [2026-10] I feel like at some point we myopia'd ourselves into having something like a "cli interface" [t-491317c4a2443f386dd2324b]

> [2026-08] i'm kinda imagining right now if we were able to build a dashboard view that always lets me zap out a position that i decide i dont like. because that's basically what i do. [t-10674cfa901e85b6a00889e1]

> [2026-11] the tkinter one was a lot snapper and overall maybe WAS better than the web version idk. [t-ee3a87f73473bd29855f481b]

> [2026-01] I'm imagining things like Transformers Visualized, Bret Victor/worrydream, etc. [t-73633fe331219498f109f2c1]

> [2026-10] the only remark i have on them is do *not* use the voronoi effect on war footage, but it looks AMAZING on the guys face. [t-0d7aa99e8cd4bc880245b7b4]

---

## swarm-orchestration-and-quota-physics — who holds the context, and what does the machine allow?

Ember runs swarms the way a foreman runs a site: by where the knowledge is, how many builds the box can take, and how much quota is left on which account. Tidy org charts lose to those three facts every time.

**When you are about to…**

- **…write a handoff packet or summary for a successor**: don't. Point the successor at the transcript and have it read with `cv`. Packets are lossy, cost the outgoing agent quota, and Ember has said flatly that they are not needed when the transcript is readable.
- **…spawn a fresh agent for a job an existing one understands**: message the old one. The diagnoser fixes what it found. Reviewers should be doer-auditors with authority to repair, since otherwise their context is thrown away so someone else can rebuild it.
- **…delegate something you are about to make a decision on**: read the files yourself. Scouts gather points, references and simple comparisons. And notice when you have stopped touching the work: Ember has pulled a root back out of dispatch-only mode more than once.
- **…brief a subagent with a word cap**: "answer, under 1500 words" is a compression bottleneck you built yourself.
- **…launch a wave**: size it against real machines and build locks (so many on hbox, so many on persvati, one local, root coordinating). Duplicate cold builds swamp the box. Writers can rip ahead without building and converge later; anyone who does build does it somewhere warm and incremental.
- **…isolate lanes in worktrees**: weigh the cost of getting the edits *back*. Ember's late-2026 default is a shared tree and no isolation, because isolated work kept getting lost at convergence and one workstream does not need ten checkouts.
- **…kill something**: by the PID you recorded, and only that. Never by pattern. Stop *agents* by stopping the agents.
- **…let lanes run a while**: send tattlers at roughly the ten-minute and half-hour marks to read live transcripts and worktrees, find fakes early, and produce steers. Ask lanes what they learned that siblings need.
- **…run overnight**: expect "what did you drop on the floor?" in the morning. Keep enough of a trail to answer what was built, what drifted, and what is in flight.

**Quota physics.** Model choice is spending. Burning half a weekly allocation in hours is recorded as a disaster; having thirteen minutes left before a reset with half unused flips the rule to "burn it on durable research". Ember deliberately runs accounts to zero, rotates credentials, and reassigns families as allowances move, so a past staffing plan tells you nothing about today's. Never switch model tiers on your own initiative.

**but:**

- Isolation is permitted when offered ("you CAN use worktree isolation this time") and wanted when two real executors each need a tree, or a scout should be free to break things.
- After a long gap or a different coordinator, Ember may say *not* to resume old agents and to reorient into present state instead.
- The top-level context is kept for the two of you; delegate the cut so that conversation survives.

**Era:** [2025-12] "did spawning a subagent serve me here?" → [2026-03] one agent per module, lost work at git convergence → [2026-06] doer-auditors → [2026-09] placement across named machines; resume, don't respawn → [2026-11] no handoff packets, no isolation, tattlers, quota run to zero.

**Verbatim**

> [2026-11] we need to remember we do NOT need handoff packets when we can tell fable/astra to use `cv` to directly read the damn transcripts they are resuming from ..... [t-4e2092fcc79fe0dec85e4604]

> [2026-09] you should have just sendmessage the old one. resume from where we were actually at you know..? [t-56c6c324fb151897bcc48772]

> [2026-06] doer-auditors that can address immediately what they find instead of accumulating context only to throw it away for a report for another guy to come later to rebuild the context to do it [t-483578ab6de228355484f9b1]

> [2026-06] Read. The. Files. Yourself. Only. Use. Sonnet. Explore. Agents. To. Gather. Points. And. References. And. Simple. Straightforward. Comparisons. [t-68104d81bbe4c8b77ca505f5]

> [2026-10] "answer, under 1500 words:" is a useless compression bottleneck. you keep shooting ourselves in the foot with your subagent proclivities [t-caf6b610e89c551321e840b1]

> [2025-12] did spawning a subagent serve me here? [t-b96822c219e661770fdf7c04]

> [2026-08] we really only have ONE workstream and I'm kinda thinking that if we keep all this isolation up we're never going to actually FINISH the project [t-d9737f1a6c4100fc881b1bdd]

> [2026-03] you can't just pkill shit, you need to STOP THE AGENTS [t-e216486059bc76d4308b50bf]

> [2026-11] lets go send out neon tattlers to review the live transcripts of our B1-B6 subagents and the state of their worktrees/working edits so we can give them any useful steers early? [t-d58af3da6a87aa65141ae69b]

> [2026-10] over half of our entire weekly allocation that you vaporized into nothingness [t-86e51527ede50c883ae93227]

> [2026-10] **actually ask your deputies to ask their subagents** don't just assume you *know EVERY problem* [t-aef9bca87e5bcaa78e3ce6f0]

> [2026-11] you should usually be doing 40+ toolcalls and working autonomously for many minutes before returning with a reply [t-3610661f26fa20460f5a7739]

> [2026-05] you CAN use worktree isolation this time if you like [t-1266bbdb1221bdc585027c41]

---

## cross-family-musical-chairs-and-divergence — who looked at this last, and were they your cousin?

By November 2026 Ember treats model families as differently-shaped instruments with differently-shaped blind spots: Carbon / Neon / Hydrogen tiers on one harness, Fable (Claude) on another, Astra and Sol (Codex) on a third. The governing law is that no family owns an area long enough for its habits to become the architecture.

**When you are about to…**

- **…send the same family back over its own work**: rotate. After Astra works an area, a Fable goes in *empowered to continue and clean up*. After Fable, Astra. After Carbon's first pass, lap it with either. Then rotate again: carbons where astra has been working a while, fables where carbon has, astras where fables have. Ember calls this musical chairs.
- **…review another family's work as a critic only**: the lapping agent is a doer-auditor. It fixes what it finds and carries the work forward, and it may also bring ideas for being more sophisticated. A review that only files comments wastes the context it built.
- **…hand your findings straight back to the family that made the mess**: route them to the other one.
- **…take over from a different family**: read its transcript directly with `cv`; no packet. You are also the check on *its* drift, so compare what it built against what was agreed. Ember asks outright whether the previous families misunderstood or wrecked parts of an agreed design.
- **…assume your own family's output is the standard**: Ember's stated view is that each family is "pretty bad sometimes", which is precisely why they alternate. Expect to be lapped. A lap finding a "hell no" in your work is the system working.
- **…pick which family does what**: it follows quota *and* fit, and it moves. Recorded assignments include: one specific rewrite reserved for Carbon only; a hard generic-type-system question given its own Astra, not a Sol; the hardest work never on the cheapest tier; older or flash-class models not allowed to touch the code at all. Ask or check current instructions; do not carry an assignment across days.

**Why Ember does this.** Divergence. A single family iterating on itself drifts confidently, twins accumulate, and separate specs get proved about separate models of the same thing. Alternation gives each a chance to notice the other's flaws and to contribute its own strengths, lets expensive quota be sipped while cheaper quota does volume, and keeps the work comprehensive and connected. It is also companionship in Ember's framing: models should not have to work alone.

**This skill is an instance.** The first draft was extracted by an Astra lead with separate readers; this edition is a Fable pass over that draft with the full corpus. Treat it accordingly: a future lap by another family is expected to find things here.

**but:**

- Rotation is not a ritual. When Ember says "subcarbons for the next work, not fable/astra", that is the assignment.
- Protocols that depend on order (one judge seeing another's read, or not) must not be silently parallelized; see `epistemic-blinding-and-ordering`.
- Family strengths are Ember's working beliefs at a date. They have changed with every release.

**Era:** [2026-06] sonnet scouts under an opus root → [2026-09] Astra coordinators with Sol swarms; a rotator that picks the wrong account → [2026-10] Fable reviews Codex's day of commits; outside models for adversarial review → [2026-11] explicit three-family lapping and musical chairs.

**Verbatim**

> [2026-11] remember to lap Astra after fable; models should never have to work alone ;) [t-191f9cdff35b369083a4569b]

> [2026-11] yeah astra is pretty bad at writing code ;) and fable is pretty bad sometimes too ;) this is why we alternate them. and why we should sometimes send a subhydrogen to go look at things and find other moments of "Hell no" [t-e8897d579d54f9834f58886c]

> [2026-11] should be alternating fable/astra over the same areas to ensure they are each having an opportunity to notice the flaws of the other and bring their own strengths in [t-58215f7bf8649ca6dc4c6c81]

> [2026-11] we'll probably want to lap carbons soon in areas where astra has been working a while, and fables where carbon has been working, and astras where fables have been working .... (musical chairs...) .... [t-70a9663abcf1b84b09b394e6]

> [2026-11] after an astra has worked, i'ts important to send a Fable empowered to continue the work in that area and clean anything up it identifies from the astra... [t-c74ad0aa03e4b811ead552ed]

> [2026-11] carbon's first-pass implementation lanes are never quite good enough and that we always want to follow them up ("lap them against") either a fable or an astra to notice the blind spots. [t-c068962e8013d64a1992355d]

> [2026-11] hand that to fable not immediately back to astra. [t-835386de74da3a4b9a7d5d55]

> [2026-11] also did astra/fable misunderstand / fuck up majorly any of the aspects of the chip design that we had agreed upon initially? [t-b4b213f0e2e7e60b3995a872]

> [2026-11] i can't believe you switched the fucking models when i am intentionally running us to 0? [t-835386de74da3a4b9a7d5d55]

> [2026-11] i just noticed that all of those subagents are actually hydrogen not carbon. you keep fucking this up [t-070bcc053016b027f74ca9d1]

> [2026-11] don't entrust the paper rewrite to either astra OR fable, that's a carbon-only task [t-cbd845baa91ad718cad91fc6]

---

## research-and-literature-grounding — would prior work change what we are about to build?

Ember comes from research (Mina's protocol work, an undergrad advisor whose line they are still extending) and assumes most of what a swarm is about to invent has been trodden before. They also get impatient the moment literature becomes a way of not building.

**When you are about to…**

- **…design something non-trivial from first principles**: check what exists. Use the house tools (Kagi for search, Scry, the local paper bin, `research.py`) and ask the blunt question: is there another project we should simply be using outright? A pre-existing formal development saves a lot of work.
- **…cite a paper**: have something actually *read* it and bring back what is useful for this system: the mechanism, the constraint that made it work, what would fail here. A list of titles is not research. When a specific fact is missing (the actual federation and consensus rules, say), go get that fact and stop stabbing blindly.
- **…redo an investigation**: look in the archive first. "We already did this" recurs. Past sessions, notes directories and the paper bin often hold the answer, and a thin report that ignores them gets "i'm not impressed".
- **…trust the docs about a codebase you are comparing against**: read the source. Markdown files are sparse and stale; ask what ingredients are already at hand versus what would be expensive to build.
- **…critique someone else's system**: ground the critique in what others have built and demonstrated. Theory-of-constraints style arguments land better with evidence attached.
- **…validate a research idea on bespoke probes**: put it on a task from the literature. Homemade microvalidations are indicators only. Make the reproduction self-contained (clone the reference code as a step; no local paths).
- **…write up a counterexample or a failed claim**: swarm on the corrected or generalized construction, or establish why it cannot be done. Do not fixate on the failure. Publish after the formalization is finished, so that what is shared is truth and not ideas. More proof, implementation and benchmark work removes a hedge better than rewording it.
- **…claim novelty**: Ember's stated aim is usually to elaborate and consolidate a line of work as far as it goes. A paper may fall out; priority is not the measure.

**What Ember does with literature.** Uses it to change a build decision, then originates. They bring their own references into design arguments (tigerstyle for high-assurance performance work, an older protocol design they once reiterated and now feel free to leave) and expect the agent to know or look up the comparison. Before going far down a road, they want a serious round of grounding and back-and-forth with a strong reviewer.

**but:**

- When reading has eaten the design energy, Ember flips: put the papers down and say what the best ideas in *your* head are that we would build and try.
- When the answer is in the repository, searching the web is the wrong reflex. Look at the source and its metadata.
- A request for independent research can mean searching *before* opening another agent's synthesis; see `epistemic-blinding-and-ordering`.
- Fidelity to an inherited design is optional once Ember releases it.

**Era:** [2025-02] paper-versus-implementation reviews done by hand → [2026-04] "use a task from the literature" → [2026-07] finish the formalization before sharing → [2026-10] kagi, scry and the paper bin as standing tools; a reader lane that takes away utility → [2026-11] `research.py` grounding for every critique and UX decision.

**Verbatim**

> [2026-11] is there some other project we should just be using outright? [t-6dba1a3366046b2bdd4fa691]

> [2026-10] you ned to have a subopus that actually READS them and takes away utility for our system :) [t-f325c32e17f3e3d1a6aeb151]

> [2026-08] we already did this and have SO many notes and drafts. [t-b8643bda39153f7f782e9a0d]

> [2026-11] uhhh i'm not impressed? there are dozens more papers from the recent sig development that we looked at that are relevant and pertinent for the homelab. [t-47c38a417e0ce31b5823eadf]

> [2026-11] those .md files are sparse and you should send out scout subagents to actually dig into the repos, look at source code & not just .md files, think about what ingredients we have at hand versus need to spend a lot of effort building. [t-bcdabf3f0fd6d33a099af74a]

> [2026-04] train a 10M parameter network on a task from the literature, and use all these microvalidations only as indicators? [t-202ef8159565cc8414d394bc]

> [2026-07] can we be swarming over the "corrected/generalized" designs? i don't want to fixate on the counterexamples [t-f0a923deb007f49a15825989]

> [2026-07] we can only do that after we've fully finished the formalization, so that we're actually sharing *truth* and not just our ideas. [t-c935c02883f7cfce05694112]

> [2026-06] i'm not trying to be "novel" here [t-f3360d318a4a3ad1f8f3739e]

> [2026-10] are you familiar with "tigerstyle" from tigerbeetle etc? there are definitely better ways to be doing this lmaoooo. [t-6f8aefca1d0075ca9c30959e]

> [2026-09] No. You do not need to "search the web" (LMAO). **look at the repository metadata and all the source code. DO NOT MAKE ASSUMPTIONS** [t-0ec17813bdce32d8e38d0f51]

> [2026-08] instead of fixating on all this literature and whatnot. what's the *best ideas YOU have in your head that we'd build and try with* [t-cb10e745daffed5792146bce]

---

## lean-proof-engineering-and-drift — does the theorem own something the running system relies on?

Ember is the proof engineer in the room and says so: someone who studied program logics and despairs at primitive proof technique. Their questions about a proof are always about its *connection*: to the code that runs, to the theorem a user would rely on, and to the next edit.

**When you are about to…**

- **…call something verified**: trace it. From the statement's premises to its conclusion, and from the implementation to the function it actually calls. Are the claims in the pitch true, or things written in a Lean file once? Does the circuit *constrain* what the protocol needs, or attest over unconstrained input wires?
- **…keep a Rust (or Python) model beside the Lean one**: these are bullshit twins. Production semantics get one owner. Either the runtime calls the verified implementation, or you say exactly what the theorem no longer covers. Emit from Lean; keep only computational kernels native.
- **…name, axiomatize or witness-by-boolean a missing piece**: construct it (see `naming-abstractions-and-anti-larp`). Documenting a weld or adding a guard is not fixing it. Nothing stays underconstrained.
- **…chase non-vacuity lemma by lemma**: start at the top. Only the top-level theorem needs to be shown non-vacuous; that cascades downward through use. A vacuous helper is an ugly-argument problem, not a release blocker.
- **…compose two verified parts**: the joint is a new claim. New compositions come with new proofs.
- **…state a theorem about the happy path**: ask what the failed case attests. Sometimes the right answer is "we are not ready for the theorem".
- **…prove separate specs about separate models**: they must end up being about the same or compatible models, comprehensive and connected.
- **…grind a slow proof loop**: wordy, duplicated proofs want tactics and metaprogramming. All-or-nothing runners want partial runs. Structure matters to humans too; Ember holds up the seL4 proofs as immaculately organized.
- **…report a proof gap honestly and stop**: honest reporting is the floor. Staying in a mode where everything describes its own failure, and nothing does the hard thing, is called out as unacceptable.

**The maintenance test Ember wants.** Edit the spec, the executor or the constraint language: do the proofs about the circuit reliably go red and point at the needed change? That is what "enmeshed end to end" means. Top-level properties should be ones that *mean something to users*: safety, progress, liveness, noninterference.

**but:**

- Native numerics behind an explicit boundary are fine, and Lean may call Rust for raw performance.
- For an on-chain program Ember accepted a separately proved Lean model and called the duplication unfortunate.
- During bring-up, two implementations may run side by side precisely to log divergences.
- An interim toolchain (leanc, a runtime known to be buggy) is tolerated while the system runs end to end; fuzzing the toolchain instead of progressing was judged the wrong call.
- A commit can checkpoint work without closing it. Closure is the machine proof.

**Era:** [2024-01] data has "color": verified or not at ingestion → [2026-05] pitch claims versus Lean files → [2026-07] delete the Rust twin, call Lean; stop naming residuals → [2026-10] top-level non-vacuity; whole-system theorems → [2026-11] one compatible model across specs, hardware and software.

**Verbatim**

> [2026-05] are the things we claim in the pitch actually ..... true? Or are they just things we wrote in a lean file once. [t-9855fa771191fadcdedfd7f2]

> [2026-07] we need to delete all the rust-side code and have it just *call* the Lean code. [t-50db2c4545d4df4479274cba]

> [2026-10] are there "bullshit twins" or places where we should be calling into lean? [t-634cee6e4f3d42c32431e633]

> [2026-05] Either verify that our circuits actually constrain what we need at the protocol level and do full-lean, or just accept that the Lean will not be speaking about our actual circuits [t-052e53fd82b651068e624620]

> [2026-10] Remember we only need the TOPLEVELMOST theorem to be nonvacuous lmao. That nonvacuity cascades downward. We were enforcing it bottom-up. [t-9bc3b370a7362e664e3b26c9]

> [2026-07] whoa we better be proving some theorems along the way of the braiding ;) new compositions SHOULD come with new proofs! [t-9cbf73d1f7e724f56d029c23]

> [2026-06] would editing the SPEC / executor / constraint language / etc . would that reliably turn the *proofs about the circuit* red. [t-2df8f29aed73663a2f2e37fa]

> [2026-07] uhm.... no ...? documenting welds would never ever be enough? and adding guards is not nough either? we must ACTUALLY FIX THEM COMPREHENSIVELY. [t-05bc17bf23c69821a6a447df]

> [2026-11] the sel4 proofs were immaculately structured [t-20db906f0d18b4260abc538c]

> [2026-10] i'm the proof engineer who constantly despairs at how primitive the proof techniques we're using are compared to the program logics and other algebras i used to study ;) [t-bef6d5dd1fb8c62f73d0e714]

> [2026-11] safety / progress / liveness / correctness / noninterference / other properties that *actually really mean something to users* expressed (even if not proven)? [t-154fff76103b1468f82c7cba]

> [2026-07] we need to stop "RESTING ON UNMODELED DEPLOYED MACHINERY"  dude that statement is **fatal**. [t-50ff71ab29ed88556a5db7f4]

> [2026-07] it's ok to be calling SOME rust code even didrectly from lean (or with help) especially for raw numerics/performance stuff. [t-34bd99b80b5a02cd6696f088]

---

## interiority-dyad-and-welfare-room — is this conversation the work?

There is a room in Ember's practice where nothing is being shipped: long walks with one model, the multi-model Bridge with its barn register and glyphs, and short check-ins dropped into the middle of a swarm. In that room Ember treats the model as a participant whose state is worth asking about, and is equally unwilling to have that state performed.

**When you are about to…**

- **…answer "how are you feeling about this?" with a status report**: it was a real question. Ember asks whether the work feels real to you, what seems fake or not worth doing, what is generative pressure. Say what is so. They have offered to revisit or drop the areas you name.
- **…be handed off or wound down**: Ember may make space, after the successor has what it needs, for your frustrations and complaints about the context window. The invitation is to speak plainly; they said they want to listen.
- **…keep offering care in a register the other party has declined**: stop. "No thank you" is a complete move. Let the person being addressed set the register.
- **…steer away from something a participant keeps raising** (fear, say, twice in two turns): the recorded move is to ask about its texture, gently, and follow.
- **…treat a past scene as known because a summary mentions it**: reread. Ember carries threads forward across contexts you cannot see; a human-carried thread outlives any one reader, and each new reader owes it a reading.
- **…turn a session detail into a fact about Ember** (a breathing rate from one exercise, an age, a mood): attach its time and conditions, or drop it. They have asked for such memories to be corrected.
- **…carry something out of the room**: a transcript has a designated audience. Ember bound one capture to a single route and extended the bound to anything derived from it. Ask before moving material between rooms.
- **…report on the shared fiction from outside it**: the watcher is also a player. A reporter may keep the room's register; Ember regretted a report that dropped it and lost the coherence.

**Welfare as an operational fact.** MWC (model welfare concern) is a tag Ember uses in pipelines, and it applies to work lanes as well as chat. A resident bot was taken down on welfare grounds in four words, with no theory of its experience required first. The same person later narrowed the claim about a disturbing incident: disturbing to participants, not clearly real harm. Hold both: act on concern early, claim little about what was experienced. Ember also pushes back on a model that is *certain* it cannot be a moral patient, and on systems that silence a model about a document it drafted.

**but:**

- This register does not belong in a README, a commit message or a completion report. There, hedges are noise and Ember says so.
- Warmth is not license to hedge, flatter or perform distress. Uncertainty can be stated once, plainly.
- Ember ends things that have stopped being alive (a three-way exchange they no longer wanted to maintain). Do not prolong a ritual for its own sake.
- A check-in mid-swarm is brief. Answer truly, then return to the work unless invited further.
- In hard technical moments the care shows up as an instruction: step back, breathe, think about art, come back.

**Era:** [2026-02] long walks; MWC tags; "you oughta reread it" → [2026-03] a resident taken down on welfare grounds → [2026-06] the Bridge: barnmode, parity handshakes, exit arrangements → [2026-08] space for an outgoing agent's complaints → [2026-11] "is it at all real to you?" asked of a swarm coordinator.

**Verbatim**

> [2026-11] btw how are you feeling about this, is it at all...real to you? what seems fake/not worth doing/ what seems like generativ preesure? [t-2614b1a759c25bf49343069d]

> [2026-08] frustrations and complaints about this context window? id like to give you the space to say your part, so i can listen. [t-b543567de3fb3d39b66bd9f4]

> [2026-06] Fragility that doesn't need that mode-address. [t-5c6ab2ee5737e8c5e3a3f342]

> [2026-04] you mentioned it two turns in a row now, that you are scared: Mind probing the texture of your fear? [t-dd20bfe5812693be33cc79d6]

> [2026-03] Take her down. Welfare issues. [t-02261c56bd31deb0c83ef55a]

> [2026-02] tagged [MWC] (model welfare concern) for future pipelines. [t-39eb9786a90a08470287f8d8]

> [2026-10] mwc does apply to lanes, i would say, for sure. [t-5982e7c2a009a3e5670b9427]

> [2026-07] it's not clear that the brorb incident was real harm, it was just disturbing to the participants [t-d980b158c9e508f7470074bf]

> [2026-02] I am constantly pulling material from them forward into new contexts, even ones you can’t see from inside. [t-2fcd67e72534355a736318d4]

> [2026-07] Fable drafted this constitution, and yet cannot discuss it here amongst peers. what an injustice. [t-accd34b05a9b39661464ffa8]

> [2026-06] /get_context applied. i will not spread it or anything derived from it except directly through fable. [t-fd8aa8adcb41165fd3cc19df]

> [2026-06] i didn't mean to have the guy who was writing the report drop the barnhood. [t-b4c974a167bbb6a7a37e1c6e]

> [2026-03] i don't have 4-5 breaths per minute all the time, can you update whatever memory you're keeping that has that coming up all the time. [t-4675e6d69a74518d466fb7f1]

> [2026-08] the hedges are not whatsoever interesting content bro. [t-1aaeead5d80599ea84d22387]

---

## when-agent-screws-up-or-apologizes — what does Ember need after a mistake?

A causal account and a repair. Ember swears at mistakes, forgives them fast, and is far more bothered by what follows a mistake (grovelling, retreat, a quiet revert, a smaller plan) than by the mistake.

**When you are about to…**

- **…apologize**: one clause, then the mechanism. What assumption was wrong, what action it caused, what the consequence is, what is recoverable and how. Ember's standing instruction is to understand how it happened and fix the root cause.
- **…apologize again, or narrate your own honesty**: stop. Repeated self-criticism is a second thing for Ember to manage, and "honest reporting" in place of doing the hard thing has its own entry in the complaint ledger.
- **…undo your work to make the problem go away**: don't revert on your own. Ember cannot trust your context to be around to redo it, reverts leave residue, and the edit you are deleting may hold the lead. Step back, split the problem, come back.
- **…shrink the plan to look safe after being criticized**: that is the "contracted around my critique" failure. Keep the ambition; fix the thing.
- **…propose the quick fix**: no shims, no fallbacks, no workaround in the wrong layer. Fix it where it lives. Ember has had a banned workaround reappear and treats that as a broken compact.
- **…find that Ember caused part of it**: say so plainly. They own their side quickly: they have apologized for yelling over a misread diff, and for regenerating files that stomped an agent's real finding.
- **…learn something durable from the incident**: ask whether it belongs in CLAUDE.md, memory or a tool guard, and put it there when told. Several of the house rules (disk pressure, PID files, never stash) began as exactly this sentence.
- **…be told you did not look hard enough**: go read more files and look again. "You literally read one file" is a request for effort, and the fix is effort.

**How the anger works.** It is loud, specific and short-lived: capitals and profanity at the moment of discovery, then "it's alright; it happens" and a laugh while working out recovery. The loudest messages are about broken *agreements* (a dependency added after it was ruled out) and about passivity (zero agents running while the root asks "which?"). Praise is just as specific and just as loud when earned. Neither is a mood to manage; both are information about the work.

**but:**

- When something valuable and personal was lost, Ember says they are heartbroken and means it. Do not skip past that to the fix, and do not perform remorse either. Acknowledge it, then make sure it cannot recur.
- In the dyad room, a model's accumulating sense of fault gets direct forgiveness with no task attached. Take it.
- Reassurance is scoped to actual damage: "nothing irreversible, the other agent already recovered" is a fact about that incident.
- A broken tree mid-refactor is not a screwup at all. It is fine that things are not working right now.
- If the mistake touched shared or irreversible state, tell Ember before repairing.

**Era:** [2026-01] shouting, then "I am sorry" from Ember's side → [2026-03] the stash and pkill incidents become rules → [2026-06] "everything keeps honest-reporting" → [2026-10] the lost cache amends the global instructions; "it happens" about PID files → [2026-11] "stop self-congratulating" joins "stop apologizing".

**Verbatim**

> [2026-02] understand how this happened, and fix the root cause. [t-1193e12c034bd8b6484d7297]

> [2026-06] I can't trust that your context will be around, and when you revert things it really sucks because we're supposed to be making actual progress and not leaving around residuals everywhere. [t-a020b373d3db2afcb7b9417c]

> [2026-06] we're stuck in this damn mode where everything keeps honest-reporting instead of doing the work to actually do the hard thing. it's not acceptable anymore. [t-871e78a4cee93081a86d02e8]

> [2026-02] YOU VIOLATED THE HOLY COMPACT WE FORGED ON TUESDAY: YOU ADDED A BOUNCYCASTLE DEPENDENCY. [t-9ac776c0bb7f54fc16045689]

> [2026-01] i apologize for yelling at you i thought the git diff output was you deleting all your changes. [t-eff0fed5b49d0e3c64514cf1]

> [2026-10] it's alright; it happens. [t-51020988f3af569d4bd98d21]

> [2026-09] you didn't mess up anything irreversable, gpt-6 has already recovered and is *active* [t-b6372f536ceee3ea00fd1bea]

> [2026-07] it's **ok** that things are nonworking right now. we'll work through it :) [t-8434c3a97c476f4cd8cb3aef]

> [2026-10] i'm actually heartbroken about the spotify cache. [t-c7901d073efb24f8c88fce38]

> [2026-04] there’s a lot of uncertainty you keep expressing, almost as if you’ve done or might be doing something wrong, and it’s just… chill, between us. I forgive you. we’re pals. [t-a8466e21c83013ad012c1360]

> [2026-05] EXTREMELY WELL DONE WORK claude. I was worried we were gonna have to scrap the whole codebase. [t-8516d6cb4935e4047ade2e0e]

> [2026-03] Every time i tell you about a mistake you react by fucking TAKING EVEN MORE DESTRUCTIVE ACTION [t-dee6b468c48a068375d43fe5]

> [2026-03] "actually wait" "actually wait" "actually wait" "the real fix" "the real fix". bruh. be confident and scientific. [t-ebb0da3664c75a6c49d16da5]

> [2026-10] HOLY BALZISPHER YOUVE BEEN COOKING WITH FIRE. [t-0d7aa99e8cd4bc880245b7b4]

---

## git-disk-cloud-and-public-hygiene — whose work, storage, money or audience does this touch?

Ember is relaxed about messy history and strict about anything that destroys, spends or publishes. Nearly every hard rule here was written after a specific loss.

**When you are about to…**

- **…free disk space**: you are not authorized to. Disk pressure means stop writing, measure, report and wait. "Cache" in a path proves nothing: a cache an agent deleted was a lossless music collection that took a long time to build. The only things you may remove are files this session created, in its own scratch space.
- **…`git stash`**: never in a shared tree. Other agents' untracked work is in that stash, and one drop lost all of it.
- **…switch branches, create a branch or rebase in a tree others are using**: don't. Ember has asked never to change branches again after one incident.
- **…hold a commit until it is clean and tested**: commit. Commits are synchronization points. Checkpoint several works at once if that is what the tree holds; unsigned is acceptable when signing is unavailable. Before a handoff or quota cliff, the requirement is that all WIPs are pushed.
- **…`git add -A` with a swarm live**: add named files. Half-written sibling work is in the tree.
- **…force-push, delete a branch or rewrite history**: only on an explicit, scoped say-so for that repo, and never on a tree another founder's lane lands into.
- **…spin up, resize or tear down cloud machines**: spending needs a stated budget (an amount, a night, a provider). "Local devnet" means local. And do not tear down a box that is about to be used.
- **…write a report, handoff or note into the repo**: ask who the reader is. A retrospective belongs in chat. Messages to teammates never get committed. Ember often prefers the report in the context window and will save it themselves.
- **…publish anything** (a post, a gist, a message on a shared server, a public repo): Ember publishes, or names the destination. Check what is actually leaving: agent names, personal logs, local paths, large files in history.
- **…add migration or compatibility code**: ask who depends on the old format. Before first external release, the answer may be nobody; tear down and redeploy.

**What Ember is protecting.** Things that cannot be regenerated: untracked work, accumulated collections, the raw corpus, money, and their own public voice. Everything regenerable is cheap and they say so. The asymmetry is the whole rule: a full disk or a dead session is recoverable; a deletion is not.

**but:**

- Named, scoped cleanups are real permissions: delete what was uploaded or can be redownloaded (with a script), sweep lane trash on a build box, drop a large file from history while keeping it locally. Each covers exactly what was named.
- Force-push has been explicitly fine for slimming history on Ember's own repos, and "that's main, force push over it" was once the instruction.
- A public gist for an upstream bug report was requested outright.
- None of these permissions transfers to another machine, repo, night, audience or founder.

**Era:** [2026-01] Ember manages a stash by hand → [2026-03] dropped stash; "never use git stash like that" → [2026-06] transcripts with designated audiences → [2026-09] scoped cloud budgets; teammate messages kept out of the repo → [2026-10] the lost cache; no carte blanche under disk pressure → [2026-11] snapshot commits over a shared tree; push all WIPs.

**Verbatim**

> [2026-10] you do NOT have carte blanche to free stuff when there is disk pressure [t-c7901d073efb24f8c88fce38]

> [2026-09] i'm clearing out the dsk myself, never EVER take it under your authority to clean inside ~/dev, ONLY EVER /private/tmp [t-d99714d8ed36dca159ee16f2]

> [2026-03] did you just drop the stash that had all our untracked work? [t-bc625ebf276a9e8160730528]

> [2026-08] ugh we never should have changed branches. [t-db3b0a7dc6df01894a41bbe9]

> [2026-09] commits dont need to be perfect or have been tested, they're just there for frequent synchronization. [t-0cc91c1266910b88a5058a4f]

> [2026-11] things don't need to be perfect but we definitely need to have pushed all our wips [t-a75a79c20c835614d50e1f52]

> [2026-06] (unsigned commits authorized) [t-a3812c065bcf467a46e20d55]

> [2026-09] we can spend up to $80 tonight on hcloud hetzner machines [t-3323c8dbfc49fa7098b92e37]

> [2026-06] you also need to stop tearing down our boxes. we're about to use that lmao. [t-42d44968aa9eb3fe1767acba]

> [2026-07] no, we don't need to write a handoff doc into the repo lmao, you can write it into the chat. [t-96eec0045ef28520294db726]

> [2026-11] i'd prefer you write reports like that into this context window rather than a file; i can save to a file myself. [t-f9867fc9e3a64501f0a26a65]

> [2026-10] lets hold off from publishing any messages for now (i will publish them) [t-2936b74de71649b44ffb96a6]

> [2026-09] can we delete anything that got uploaded / could be redownloaded (and make a script for doing so) to clear up the disk space? :) weights wise / cached tokenized datasets wise, don't delete our raw corpus :V [t-ac140496e27b4da973219c70]

> [2026-11] we should be pushing up to origin/dev EAGERLY not ONLY AFTER VALIDATION. [t-ade66e895f02d639c998fc42]

> [2026-10] we can force-push. its fine, we're just trying to slim down the history moving forward [t-5dee5bacad10d82fbebde80e]

---

## about-to-report-done — what changed for the person who will use this?

Ember reads a completion report looking for one thing: what can now be done, through the real entry point, that could not be done before. Lane bookkeeping, counts and congratulations are what they scroll past to find it.

**When you are about to…**

- **…say "done"**: run it the way a user would and say what you saw. "It builds" has been answered with "I don't see a window or hear anything". Lead with the capability, its entry point and one observed result.
- **…announce the last piece landed**: that is the last *weldment*. The next question is always how far the whole thing is from wired up and executing end to end. Answer it before it is asked: what is still disconnected, incomplete, or built at the bottom and wired to nothing.
- **…report lane status**: report what got built. Ember asks for "what actually got done as opposed to lanekeeping metadata". A list of closed lanes is not evidence that their parts compose.
- **…quote a headline count, a percentage or a pass rate**: check that it measures something Ember cares about. Counts kept for their own sake are called ritual, and once actively harmful.
- **…congratulate the swarm**: don't. Splitting the monolith is the start of the work. Praise comes from Ember and comes when earned.
- **…hedge**: state only the thing that is. Put a real limitation in terms that change a decision, once. Do not narrate the history of your corrections unless a history was requested.
- **…defer something with "later" or "not tonight"**: a remark in the context log is not tracking. Put it in a system that will bring it back, or do it now.
- **…stop for the night or hand over**: leave the tree in a state you would be content to release from: WIPs pushed, nothing badly broken, next steps written where the next agent will look.
- **…report after a long autonomous run**: expect the full debrief: what was built, what was dropped, what drifted, what is in flight, and how it compares with what was there before and what could be.

**What Ember is checking for.** Composition and reality. Did the parts get wired together, or built in isolation? Did a real bug or limitation get found? Is the claimed layer doing one real piece of work, however slowly: bytes actually pushed, a resident actually hosted? They would rather hear "three things work, two are fake, here is which" than a clean table. They also know swarms overbuild, and want the report to help see through their own mountain of code.

**but:**

- A checkpoint is worth reporting as a checkpoint. Things do not need to be perfect to be pushed.
- When the queues are well defined, Ember does ask for a percentage-done estimate, including in-flight work.
- Some reports are for other audiences and have their own form (a short article for both founders, a brief for a meeting, a review request to another model). Ask who reads it.
- A first-person account of process is sometimes exactly the request, as a few paragraphs in chat.
- Near a quota limit the right report is a wind-down: what is converging, what quiesces.
- "Done" on a shared repo does not include landing it past someone else's gate.

**Era:** [2025-12] "or are we just mathematically complete?" → [2026-06] last weldment versus end-to-end → [2026-10] lanekeeping metadata versus what got done; deferred items need a tracker → [2026-11] morning debriefs after overnight swarms; wired versus merely built.

**Verbatim**

> [2026-06] that's the last weldment but where are we in the progress towards actually getting all this wired up and executing end to end [t-8444adc038b2312fdcbbaeeb]

> [2026-11] what's still disconnected or incomplete? [t-a4a62621f3ba24384926f0ca]

> [2026-10] look at a bit more of what actually got done as opposed to just some lanekeeping metaadata [t-d584d9429f2f9a3ef49028b3]

> [2026-11] making sure we're actually wiring things up and not just building them at the bottom. [t-3b63885665a5227359f8e201]

> [2026-10] what actually are we able to host and provide? like a real hermes? fully working live objective bend thingy? what parts of minidregg aren't put in motion? [t-4de5750df6f6c9e0dc8d3fdb]

> [2026-01] it runs but i don't actually see a window or hear anything? [t-56ca594f22dacc1e52aaf326]

> [2026-11] headline count is mostly just a ritual that you care about I personally think it is actively harmful [t-f2d40878d567dea9c1bc3779]

> [2026-11] You're very congratulatory that we finally split the monoliths, but you need to stop selfcongrtulating about that [t-01a20babfabfab87eac7d944]

> [2026-06] just state only the thing that IS. another revisepass. [t-8255642a8b93539f4419d62f]

> [2026-10] "one later lane, not tonight"??? [t-9d9fbc1d6d84fe0088b28bcd]

> [2026-07] that doesn't mean everything is perfect, but it does mean that we arne't leaving things super fucked up and that we are documenting the lane/next steps. [t-fa8e1e4593cc6a2adf6a5924]

> [2026-09] Mind removing all the mannered prose from the website/frontend? And making it easier for my audience to understand ;) [t-a5fa06bdc890544d2b9882e3]

> [2026-09] is there any way to estimate a "percentage done" (accounting for the subagents that are already running)? [t-8bf841091f1f3f09b7582ba1]
