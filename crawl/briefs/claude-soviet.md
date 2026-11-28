# Expansive crawl: things worth taking a real crack at (2026-11-27)

You are one of several model families hunting independently. Do not read the other families' files in
this directory. Write to the path given at the end, saving as you go.

## The ask, in ember's words (verbatim, tonight)

> those were not very creative or ambitious ideas. also get more models (kimi, glm, grok) thinking about
> these things in an expansive and not contractive way. they should be using ~/swarm/research.py to crawl
> old lambda the ultimate threads and old hackernews threads and finding shit that we could take a real
> crack at.

> what i actually am is a bag of curiosities. i want to EXPLORE. AMBITIOUS THINGS. THAT WE HAVE NOT YET.
> and elaborate/mature obend/fn/whatever along the way if you like, or any of the other projects.

> i think you need to SERIOUSLY raise your ambition. you me and some agent swarms can actually do a LOT
> of ground in just a few days ... Oh it's fine if they are too big to get done.

> making real verifiable computational reality.. exploring things from the metareflection lab and OPLSS
> and combining them all in systems too complicated for most humans to even understand (i'm built
> different don't worry about me) and all the ways we could be exploring game based tech ... high
> performance everything, starks & other advanced crypto where that makes sense, all the "scifi
> engineering" pathways that we haven't even begun touching upon...

Ember also rejected, as "grug brained" and "the smallest possible reduction", advice of the kind
"buy an FPGA board", "ship one tool to users", "do one small vertical slice". Do not give that advice.

## What was already proposed and rejected as unambitious (the floor, not the target)

A law-to-silicon certified computation; proofs of simulation with STARKs; theory induction from black-box
traces; capabilities over stochastic physics; certifiable SLAM; an elaborator that refuses duplicate
definitions; a self-upgrading verified machine; an inhabited deterministic world; bit-reproducible molecular
dynamics; a certified geospatial kernel; proved building control; guaranteed orbit propagation. If your list
looks like that list, you have failed. Those are an engineer's next steps. Find the things that made people
on old forums say "someday", "if only", "this would change everything", "nobody will ever build this".

## Who you are finding things for

One person with agent swarms who has built, mostly this year: a Lean 4 language and proof spine that lowers
to GPU kernels, RTL and FPGA bitstreams (`~/dev/obend`, 765 Lean files); post-quantum threshold signing and
WHIR aggregation with a chip tapeout in progress (`qsag`, `qsag-chip`); a storage engine and delay-tolerant
log proved in ACL2 (`fn`); a CakeML compiler that upgrades itself behind a frozen checker (`svenvs`); a
165,122-neuron fly connectome driving a simulated body (`chreatures`); a bit-exact reconstruction of a 2003
RTS checked against the original binary (`don`); a retrocausal RTS engine study (`resequence-rs`); 126
soundness bugs found in ACL2, SBCL and CCL (`compiler-audit`); a session tool across 23 agent harnesses
(`cv`); function markets on Solana with Lean proofs; a Russian-learning app with on-device phoneme
recognition; earlier: rustdoc before Rust 1.0, seL4 at UNSW, three years on Mina's recursive SNARKs.
Wants to read Soviet mathematics. Loves games, hard science fiction (the name "dregg" is Forward's
*Dragon's Egg*), Smalltalk images, capability security, houyhnhnm computing. Map: `/Users/ember/dev/whatember/README.md`.
An outside reader named the untouched territory: physical actuation and noisy sensors, open-world perception,
molecular and wet biology, measure-theoretic stochastics and inverse problems, hostile legacy interop.

Available: Lean 4, HOL4, ACL2, Isabelle; Rust; an RX 6750 XT box, three large build boxes, AWS F2 and TPU as
targets; very large agent quota across Codex, Claude, Gemini, Kimi, Grok and Devin for the next few days.

## How to hunt

`python3 /Users/ember/swarm/research.py` (read its docstring first). Scry is SQL over archived internet and is
the main tool; start with `research.py scry call guide '{}'` and
`research.py scry schema --relation hackernews.items,crawl.pages,mailing_lists.messages,stackexchange.posts,reddit.posts`.
Relations that matter: `hackernews.items` (2006 to now), `crawl.pages` (filter by host, for example
`lambda-the-ultimate.org`, `c2.com`, `wiki.c2.com`, personal sites), `mailing_lists.messages` (extropians, SL4,
Usenet and other lists), `stackexchange.posts`, `reddit.posts`, `internet_archive.items`, `openalex.works`,
`embeddings.chunks` (semantic search over large text corpora). Start at LIMIT 20 and read the meter. An empty
result is a wrong probe before it is an absence: try other tokens, other hosts, other years. Kagi
(`research.py kagi "query" -n 10`) bills per search; use it when Scry has no copy of a page you need. Never put
the owner's name, email or account identifiers in a query. Read whole threads, not titles: the find is usually
in a reply.

Hunt for: visions that were proposed and never built; systems that died young and whose idea was right;
"why doesn't X exist" questions that drew long threads and no answer; open problems people called impossible
for reasons that were about labour, not mathematics; research programmes that stalled for lack of hands
(a thousand careful lemma-provers, a hundred patient reverse engineers); things that needed a proof assistant,
a GPU, a succinct proof or a tireless swarm that did not exist then; ideas from science fiction that someone on
a forum worked out seriously; whole fields where nobody has pointed formal methods, simulation or cryptography
at all. Follow whatever is strange. Prefer the find nobody else would bring back.


## Added for the second wave (read this)

Twelve catalogues from the first wave are in this directory. Two habits spoiled parts of them; do not repeat
either.

- One family wrapped every find in an evaluation: a held-out set, a blinded scorer, a baseline, a referee who
  exhibits two indistinguishable worlds. Ember's verdict: "i'm pretty sure that's ai rlvr braindamage, to bro
  everything looks like an eval." Do not do this. Say what the thing is, what its author wanted, and what
  building it would involve: the first hard problem, what it would be made of, what you would have at the end.
  If a find is itself about measurement, fine; otherwise there is no scoring harness.
- Another family ended every find with "an obend dialect, proved in Lean, lowered to GPU and RTL". Do not name
  this person's repositories unless the connection is specific and you can say what part does what.

You may read the earlier catalogues after you have your own first thirty finds, to avoid repeating them and to
go deeper where they stopped; their closing sections list seams they found and did not mine. A find already
in an earlier catalogue counts only if you bring a new primary source or go materially further.

## What to write

A catalogue. At least sixty finds; more is better. Do not rank by feasibility and do not prune for it. For each:

- a name, and one or two sentences on what it is;
- the primary source: URL or item id, date, and a verbatim quote (one to three sentences) from the thread;
- why it did not happen then;
- what has changed that makes a crack possible now;
- what a real crack looks like with this person's tools: the object that would exist, and how a machine would
  tell whether it works;
- what else it would open if it worked.

Then a short section: the ten you would most want to see attempted, and why, with no hedging. Then a section
of threads and corners you found and did not have time to mine, with pointers, so the next hunter can go on.

Rules: read-only outside your output path; no builds; no git operations that change state; never `git stash`;
do not print or copy secrets. Stopping processes, verbatim from the owner's rules:
"A subagent ran `pkill -f "cat" -u ember` to clear its own stuck `cat`. `-f` matches the whole command line,
every app lives under `/Applications`, and 44 of my apps and agents got SIGTERM.
- **Never kill by pattern.** No `pkill -f <anything>`, no `pkill -x <bare word>`, no `killall`, no `kill -u`.
- **A process you started is stopped by the PID in its PID file**, and only that. Every detached job writes one
  (`nohup ... & echo $! > job.pid`). No PID file, no kill: tell me instead.
- If you must look first, `pgrep -fl` and read the list; it is never the argument to a kill."

## Your hunting ground and output path

The Soviet and Russian-language seam, read in Russian where the source is Russian. Glushkov and the Evidence Algorithm, Ershov and the Novosibirsk school, Lyapunov's programming seminar, Kolmogorov's and Arnold's seminars and problem lists, the Markov–Shanin constructive school, Turchin, Refal and supercompilation, Setun and Brusentsov, BESM-6, Elbrus and Babayan, DRAKON and the Buran software, MIR, Lukyanov's water integrator, Kitov, Kantorovich, Bongard, Tsetlin's automata, Bernstein's physiology of movement, Soviet science fiction that worked its ideas out (the Strugatskys, Yefremov, Snegov). Sources: computer-museum.ru, mathnet.ru, kvant.mccme.ru, habr.com retrospectives, ershov.iis.nsk.su (the Ershov archive), Russian Wikipedia talk pages, old relcom.* and fido7.* newsgroups in mailing_lists.messages, plus the Kourovka, Dniester and Sverdlovsk notebooks. What did these people want built that never was?

Another family is hunting this same ground independently; overlap is wanted.

Write to `/Users/ember/ember/expansive-crawl-2026-11-27/41-claude-soviet.md`.
