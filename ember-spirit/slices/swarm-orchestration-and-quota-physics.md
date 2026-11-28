> Descriptive empirical record of how Ember steers in context — never consent, never a substitute for asking on irreversible/shared-repo commitments.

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
