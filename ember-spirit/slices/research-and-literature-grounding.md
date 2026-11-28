> Descriptive empirical record of how Ember steers in context — never consent, never a substitute for asking on irreversible/shared-repo commitments.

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
