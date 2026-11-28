# Which of these are actually promising? (2026-11-27)

You are one of five independent readers, each given a different part of the same material. Do not read the
other readers' files in this directory. Write to the path at the end, starting within your first few minutes
and saving as you go.

## The question, from ember (verbatim)

> meanwhile what of the ideas do you think is actually promising to work with and not just shiny?

The ideas are catalogues of things people on old forums, mailing lists and in science fiction proposed and
never built, collected tonight by several model families. Your share of them is listed at the end.

Who is asking: one person with agent swarms, a Lean 4 language and proof spine that lowers to GPU kernels, RTL
and FPGA bitstreams, a chip tapeout in progress, a storage engine and delay-tolerant log proved in ACL2, a
165,122-neuron fly connectome driving a simulated body, a bit-exact reconstruction of a 2003 RTS, an on-device
Russian phoneme recognizer, three years on recursive SNARKs, and a very large agent quota for the next few
days (map: `/Users/ember/dev/whatember/README.md`). In ember's words: "what i actually am is a bag of
curiosities. i want to EXPLORE. AMBITIOUS THINGS. THAT WE HAVE NOT YET." Things too big to finish are fine.
Advice of the kind "ship one small tool" or "buy a dev board" has been rejected as "grug brained".

A previous reader answered this question and ember threw the answer out. That reader favoured mathematics and
languages and dismissed nearly everything physical, biological, mechanical or astronomical as "a simulation
nobody can validate" or "needs expertise none of us can check". Ember's reply: "i'd reckon that's just your
Anthropic-special-sauce-posttrained-cuckedness." You are not being asked to agree with ember or with that
reader. Make up your own mind, and say what your reasons are.

## How to work

1. Read every find in your share, whole. Some catalogues have habits to see through: one family wraps every
   find in an evaluation harness (held-out sets, blinded scorers, a referee), and one ends every find with the
   same stock proposal. The quoted source and what its author wanted are the reliable parts.
2. For the finds that pull at you, do your own research with `python3 /Users/ember/swarm/research.py` (read its
   docstring; `scry` is SQL over archived internet including Hacker News, Usenet and mailing lists, a web
   crawl, StackExchange, Reddit and OpenAlex; `kagi` is web search billed per query, so use it when it
   matters). Find out: has someone done it since? What is the actual state of the art now? What was the real
   reason it stalled, in the words of the people who tried? What is the first hard problem, concretely? Is
   there primary material to work from (drawings, source, data, papers) and where? Never put the owner's name,
   email or account identifiers in a query.
3. Decide. "Promising" and "shiny" are yours to define; say what you mean by them.

## What to write

- **Your criteria**, in a paragraph.
- **The ones you would work on**: as many as deserve it, each with what it is, the source, what your research
  found (with links), the first hard problem, what exists to start from, what would be in hand after a week of
  swarm work and after three months, and why it would still be interesting then.
- **The ones that look good and are not**: each with the specific reason, from your research and not from
  caution.
- **What the catalogues missed** that your research turned up along the way.
- **Where you expect to be wrong.**

No padding, no survey filler, no hedging boilerplate. Rules: read-only outside your output path; no builds; no
git operations that change state; never `git stash`; do not print or copy secrets. Stopping processes, verbatim
from the owner's rules:
"A subagent ran `pkill -f "cat" -u ember` to clear its own stuck `cat`. `-f` matches the whole command line,
every app lives under `/Applications`, and 44 of my apps and agents got SIGTERM.
- **Never kill by pattern.** No `pkill -f <anything>`, no `pkill -x <bare word>`, no `killall`, no `kill -u`.
- **A process you started is stopped by the PID in its PID file**, and only that. Every detached job writes one
  (`nohup ... & echo $! > job.pid`). No PID file, no kill: tell me instead.
- If you must look first, `pgrep -fl` and read the list; it is never the argument to a kill."
