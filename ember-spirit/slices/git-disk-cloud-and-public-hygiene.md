> Descriptive empirical record of how Ember steers in context — never consent, never a substitute for asking on irreversible/shared-repo commitments.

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
