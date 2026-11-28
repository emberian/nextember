# What do all of these need? (2026-11-27, round two)

You are one of several model families answering independently. Do not read the other families' files in
this directory. Write to the path given at the end, saving as you go, starting within your first few minutes.

## The question, in ember's words (verbatim, tonight)

> we should try and think about how all of these ideas do rely on having some of the same stuff available
> and that that can guide either obend or whatever we build that replaces and surpasses obend and
> everything else ;)

"These ideas" are the catalogues in `/Users/ember/ember/expansive-crawl-2026-11-27/`: thirteen independent
hunts through old Lambda the Ultimate, Hacker News, Usenet, MUD-Dev, the extropians and cypherpunks lists and
worked science fiction, about 850 finds in all (`01-`, `03-`, `04-`, `11-`, `12-`, `14-`, `15-`, `22-`,
`23-`, `24-`, `25-`, `35-`; `00-BRIEF.md` is what the hunters were asked). Ember's reaction to the first of
them: "wow those are some genuinely inspiring ideas", and of one find (Rajaniemi's gevulot, perception
negotiated by cryptographic contract): "the gevulot is secretly one of the things that obend/dregg is built
towards enabling".

Ember is "a bag of curiosities" who wants "to EXPLORE. AMBITIOUS THINGS. THAT WE HAVE NOT YET", is fine with
things too big to finish, and has rejected small-reduction advice as "grug brained". Do not contract. Do not
rank by feasibility. Do not propose a minimum viable anything.

## Read first, in full

1. Every catalogue above. All of them, whole. The coordinator's index of them is
   `/Users/ember/dev/nextember/notes/READING.md`; it is an index, not a substitute.
2. What exists: `/Users/ember/ember/obend-and-dregg/obend-deep-cave-autopsy.md` (what obend is and where it
   cannot go today), `three-steps-ahead-object-substrate.md` and `dregg-obend-cv-archaeology-and-gaps.md` in
   the same directory; obend's own `AMBITION.md`, `NEXT-MATHEMATICA.md`, `PHYSICAL.md` under
   `/Users/ember/dev/obend`; `/Users/ember/dev/fn` (storage engine and delay-tolerant log in ACL2; read its
   README and `docs/`); `/Users/ember/dev/resequence-rs`, `/Users/ember/dev/don`, `/Users/ember/dev/chreatures`,
   `/Users/ember/dev/svenvs`, `/Users/ember/dev/qsag`; the map at `/Users/ember/dev/whatember/README.md` and
   `sources/strands/29-*.md`.
3. Ember's guardrails, which bind your answer: `/Users/ember/dev/nextember/ember-spirit/EMBER-SPIRIT.md`,
   in particular the slices on naming abstractions, underdesign, and starting an architectural task. In short:
   no adverbs or prestige nouns standing in for design; name the concrete data structure, the cost bound, who
   owns the meaning, and how it fails; regenerate in place, never build aside; no claim outruns what is built.
   Most documents under `~/sig` and `~/ember` were written by models: where they say what a system is, check
   the code.

## What to write

1. **The census.** Go through the finds and record, for each, what it needs to exist before it can be
   attempted: not themes, the actual machinery (for example: a step function that replays bit-identically; a
   per-observer record of who could have known what and when; laws stated once and run on a GPU; a referee
   that returns two indistinguishable worlds and the observation that would separate them; bodies with
   different senses; a sealed ground truth; a prose-to-formal elaborator that stops at gaps). Count. Show the
   table: machinery by number of finds that need it, with the finds named. Say which machinery almost nothing
   needs, too.
2. **The shapes.** Which of these pieces are really one piece? Which look alike and are not? Give each
   distinct piece its data structure, its operations, its cost, its owner and its failure mode. Where two
   catalogues want incompatible versions of a piece, say so and say what the choice costs.
3. **Against what exists.** For each piece: what obend, `fn`, `resequence-rs`, `don`, `chreatures`, `svenvs`,
   `qsag` and `cv` already supply, read from their source, with paths; what is there in name and not in fact;
   what is absent. Be exact about where obend's shape helps and where it is in the way.
4. **The thing these ideas are asking for.** Describe it as a system, at whatever size it wants to be. Do not
   assume it is obend, a fork of obend, or a language at all. What is at its centre? What is the smallest set
   of commitments from which the most finds become attemptable, and which famous or attractive commitments
   turn out to be unnecessary? What does it make possible that none of the catalogues thought to ask for?
5. **Three ways to be wrong.** The strongest three objections to your own section 4, each with the evidence
   in the catalogues or the code that supports it.
6. **Where you disagree** with ember, with the coordinator's notes, or with the documents you read.

As long as it needs to be. No padding. Rules: read-only outside your output path; no builds; no git operations
that change state; never `git stash`; do not print or copy secrets. Stopping processes, verbatim from the
owner's rules:
"A subagent ran `pkill -f "cat" -u ember` to clear its own stuck `cat`. `-f` matches the whole command line,
every app lives under `/Applications`, and 44 of my apps and agents got SIGTERM.
- **Never kill by pattern.** No `pkill -f <anything>`, no `pkill -x <bare word>`, no `killall`, no `kill -u`.
- **A process you started is stopped by the PID in its PID file**, and only that. Every detached job writes one
  (`nohup ... & echo $! > job.pid`). No PID file, no kill: tell me instead.
- If you must look first, `pgrep -fl` and read the list; it is never the argument to a kill."
