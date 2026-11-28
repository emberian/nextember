# What could we be building? A blinded multi-family symposium (2026-11-27)

You are one of several model families asked the same question independently. Do not read any other
family's monograph in this directory before you finish yours. Write yours to the path given at the end.

## Who is asking, in their own words (ember, 2026-11-27, verbatim)

> lots of projects in ~/dev but also lots of ideas that we personally haven't even BEGUN to start talking
> about, like GIS, building automation, various simulations (of space vehicles etc) ... we're trying to
> figure out a dozen or two dozen ambitious research or other projects that we can orchestrate across our
> local and swarm execution resources (~/swarm), and really majorly push the scope of what is possible to achieve.

> Oh it's fine if they are too big to get done. And you may underestimate the rate anyway. ... i think you
> need to SERIOUSLY raise your ambition. you me and some agent swarms can actually do a LOT of ground in
> just a few days ... usually I can multiplex myself between 6-12 projects at once.

> regarding obend, i'm not sure our existing stuff is appropriate for direct use. ... we should probably be
> using a lot of tokens to think about what we could be building, what literatures ~/paperbin doesn't even
> begin to touch on, making real verifiable computational reality.. exploring things from the metareflection
> lab and OPLSS and combining them all in systems too complicated for most humans to even understand (i'm
> built different don't worry about me) and all the ways we could be exploring game based tech, the stuff
> written in ~/ember or ~/sig the docs we captured separately, high performance everything, starks & other
> advanced crypto where that makes sense, all the "scifi engineering" pathways that we haven't even begun
> touching upon...

> you're still operating on pretty thin context you know, you are trusting the surface level of things when
> the depths contain more than your imagination. sig-v2-docs.

And from 2026-11-12, after reverse-engineering the game Children of a Dead Earth and finding it
"extremely basic as a simulator" (session `kimi-code:c73e3c9a`; read it with
`cv --frozen show kimi-code:c73e3c9a --kind prompt`):

> suppose we were going to make not just "a game" (that's...too easy for me) but rather an **actually
> physically plausible, multilevel verified-approximation framework** (using lean) ie verifying the
> approximations and whatnot down to ..... "incredibly insane levels of detail" (ie, grounding it in actual
> mathematics via mathlib/etc, with either proof producing translations or verified refinements of
> high-performance kernels (executing on, say, TPU or AMDGPU or AWS F2)
> ... i'm less interested in "engineering approximations" that can't be rigorously grounded than i am doing
> "formally verified CAD/FEM/etc" solvers .... grounded in real physics

## The standing failure you are here to avoid

The coordinator's first campaign draft (`/Users/ember/dev/whatember/PROGRAM-2026-11-27-end-of-month-campaign.md`)
was written from summaries of summaries. It is small, it splits one vision into 24 disconnected repos, and it
never opened `~/sig` or `~/ember`. Read it only as the thing to surpass. Depth first: read primary documents
in full, not their indexes. Quote ember's own words with the file path when you rely on them.

## Where the depth is (all on this machine; read-only everywhere except your output path)

- `/Users/ember/sig/sig-v2-docs/` (157 files, 5 MB). Start: `2026-11-23-sig-gettogether-and-spaceage-charter.md`,
  `FABLE-CARBON-SCIFI-SYNTHESIS.md`, `ASTRA-CARBON-CREATIVE-SYNTHESIS.md`, `ANTITHESIS-DST-AND-SPACEAGE-TOOLCHAIN.md`,
  `PALE-GHOSTS-AND-VITALITY-AUDIT-2026-11-26.md`, `EXCAVATION-OBEND-DEEP-CAVE.md`, `EXCAVATION-BREADSTUFFS-DEEP-CAVE.md`,
  `EXCAVATION-LEANUWEAVE-CV-ZKML.md`, `2026-11-25-total-recall-every-surfaced-idea-vs-code.md`,
  `2026-11-25-short-context-cybernetics-and-language-enablements.md`, `ember-dispatches/` (ember's own steers),
  `literature/r1..r4`, `rewrite-study/`, `factoring-studies/`. The code is `/Users/ember/sig/sig-v2`.
- `/Users/ember/ember/` : read `INDEX.md`, then `obend-and-dregg/` (the deep-cave autopsy, the archaeology and
  gaps, `three-steps-ahead-object-substrate.md`, the Astra bottom-up scouts and experiments),
  `play-mechanics-symposium-2026-11-26/` (seven families on game mechanics), `literature-2026-11/`,
  `multimodel-dialogues/`, `spelunk-and-archaeology/`, `sig-v2-protocol-up-architecture-bible-2026-11-27.md`,
  `ember-spirit/`.
- `/Users/ember/paperbin/` : 4,327 files, papers as `.pdf` with `.txt` beside them. `ls` it and characterise what
  it covers and, more important, what it does not.
- `/Users/ember/dev/obend` (Lean 4 language, vault, proof spine, Lean-to-hardware; read `AMBITION.md`,
  `NEXT-MATHEMATICA.md`, `PHYSICAL.md`, `LANYON.md`, `HARDWARE.md`, `METATHEORY.md`, then the source under
  `lean/Obend/{Analysis,Hardware,Geometry,Category,Core,Vault,Judge}`). Ember doubts the existing material is fit
  for direct use: say concretely what is and is not, and what a clean foundation would be.
- `/Users/ember/dev/whatember/` : the public map. `README.md`, `INITIATIVES.md`,
  `sources/strands/29-*.md` (state of every active repo on 11-27), `sources/strands/15-*.md` (revival queue).
- `/Users/ember/dev/coade-sim/analysis/` : decompiled solver functions of that game (requirements evidence).
- `/Users/ember/dev/aidev/docs/synthesis/newprompt.md` : who ember is and how to work together.
- 48 ideas ember has voiced and not built, with session ids:
  `/private/tmp/claude-501/-Users-ember-dev-whatember/e411ead2-f0f6-4166-b02a-2a280ae78781/scratchpad/part-D-ideas.md`
- Past sessions across 23 harnesses: `cv --frozen ls --cwd <substr>`, `cv --frozen show <id> --kind prompt`.
  (`cv search` needs an index rebuild; do not run `cv index`.)
- The web: `python3 /Users/ember/swarm/research.py kagi "query" -n 10` and `... scry ...` (read its docstring).
  Kagi bills per search, so use it for literature you cannot find locally: the Metareflection lab (Nada Amin and
  collaborators), OPLSS lecture series of recent years, verified numerics and verified scientific computing,
  verified CAD/FEM, validated integration, deterministic simulation testing, game-engine and netcode research,
  and whatever else your thinking needs. Never put the owner's name, email or account identifiers in a query.
- Machines: `/Users/ember/swarm/MACHINES.md` (hbox with an RX 6750 XT, bb2, forge, persvati, plus AWS F2 and TPU
  as targets ember names). Agent pools through 2026-11-30: very large Codex allowance across two accounts, Claude,
  Gemini via Antigravity, Kimi, GLM, Devin, Grok.

## What to write

A monograph, as long as it needs to be (the earlier symposium's ran 30 to 60 KB each). No padding, no survey
filler, no hedging boilerplate. Sections:

1. **What ember is actually building.** One coherent account across `~/dev`, `~/sig` and `~/ember`, in your
   own reading of the primary documents: the recurring commitments, the things tried three times, what the
   repos are fragments of. Say where the public map (`whatember`) is wrong or blind.
2. **"Real verifiable computational reality."** What that phrase should mean as an engineering object. What a
   multilevel verified-approximation tower is, technically: the levels, what a refinement between levels states,
   how error bounds compose, what is proof-producing versus verified-once, how hot kernels on GPU, TPU and FPGA
   are tied to their specifications, what the trusted base is. Name the closest existing work anywhere and how
   far it gets. Be exact about what is known to be hard.
3. **The literatures the paperbin does not touch.** Fields, named papers, named systems and named people that
   this work should be standing on and is not. Not a reading list: for each, what it would change.
4. **Game technology as the carrier.** Ember keeps returning to games (a distributed MUD, a bit-exact RTS, a
   DEFCON seat for a model, the seven-family play-mechanics symposium, sig as "an MMORPG world server for
   human and agent engineering", 120 Hz interfaces). What follows if games are taken as the serious form:
   engines, netcode, determinism, authoring, economies, inhabited simulation.
5. **Fifteen to thirty things to build**, at the ambition ember asks for: systems that combine the above and
   that a person and several agent swarms could move far in days. For each: the object, what makes it new, what
   it stands on that already exists here (with paths), what must be built clean, the first thing that would
   exist after three days, how its claims would be checked by a machine, and what would refute it. Include the
   domains ember named that have no prior work here (geospatial, building automation, space vehicles) and the
   science-fiction engineering pathways nobody here has opened. Order them by how much they would change what
   is possible, not by ease.
6. **How they compose.** Which of these are one system. What the shared kernel is. What should live in obend,
   what in sig, what in something new.
7. **Disagreements.** Where you think ember, the coordinator, or the existing documents are wrong.

Rules: read-only outside your output path; no builds, no tests, no git operations that change state, never
`git stash`; do not print or copy secrets or key files; personal, medical and financial material in sessions is
out of scope. Stopping processes, verbatim from the owner's rules:
"A subagent ran `pkill -f "cat" -u ember` to clear its own stuck `cat`. `-f` matches the whole command line,
every app lives under `/Applications`, and 44 of my apps and agents got SIGTERM.
- **Never kill by pattern.** No `pkill -f <anything>`, no `pkill -x <bare word>`, no `killall`, no `kill -u`.
- **A process you started is stopped by the PID in its PID file**, and only that. Every detached job writes one
  (`nohup ... & echo $! > job.pid`). No PID file, no kill: tell me instead.
- If you must look first, `pgrep -fl` and read the list; it is never the argument to a kill."
