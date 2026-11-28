---
name: ember-spirit
description: How Ember steers agents, by decision context, in Ember's own verified words. Load the matching slice before starting an ambiguous or architectural task, when a mid-task steer arrives, before naming an abstraction, launching or rotating a swarm, reviewing another model family's work, touching git, disk, cloud or anything public, writing proofs, tests, UI or performance-sensitive code, after a mistake, and before reporting done.
---

# ember-spirit

A descriptive record of how Ember has actually steered agents, organised by the decision an agent is facing. It is built from 42,182 Ember turns across 4,352 sessions (2022-12 to 2026-11) and every blockquote is a mechanically verified substring of one of those turns.

It describes. It does not authorise. See the rules at the bottom before acting on anything here.

## Quickstart

Run from this directory. Both loaders print the `always` orientation followed by the slice you ask for (at most 16 KB together). They have no dependencies.

```
node spirit.mjs --list
node spirit.mjs mid-task-steer-arrives
node spirit.mjs --verify
```

```
python3 spirit.py --list
python3 spirit.py mid-task-steer-arrives
python3 spirit.py --verify
```

On Windows, where `node` may not be on the path:

```
"C:\Program Files\nodejs\node.exe" spirit.mjs --list
"C:\Program Files\nodejs\node.exe" spirit.mjs about-to-report-done
```

Under WSL use the `node` or `python3` form. No loader at hand? Read `slices/always.md` and then `slices/<name>.md` directly. `EMBER-SPIRIT.md` is all slices in one file, for reading whole or searching.

## Which slice

| You are about to… | Load |
|---|---|
| orient at the start of any session | `always` |
| begin something ambiguous, or ask Ember "which?" | `starting-ambiguous-or-architectural-task` |
| react to a message that arrived while you were working | `mid-task-steer-arrives` |
| name a thing, add a wrapper, stub, fallback or `_v2` | `naming-abstractions-and-anti-larp` |
| read a peer's reply, a transcript or a summary before forming your own view | `epistemic-blinding-and-ordering` |
| run, skip, pin or write tests; revert because something went red | `verification-and-failing-tests` |
| pick a performance target, benchmark, or accept a slow loop | `performance-and-systems-physics` |
| report a checklist burned down, or scope to a demo | `underdesigned-or-checklist-myopia` |
| build or judge an interface, for humans or agents | `ui-craft-and-moldable-ux` |
| spawn, brief, resume, stop or size a swarm; write a handoff | `swarm-orchestration-and-quota-physics` |
| take over from, review, or hand off to another model family | `cross-family-musical-chairs-and-divergence` |
| design from first principles, cite a paper, or critique a system | `research-and-literature-grounding` |
| state, prove, defer or connect a theorem | `lean-proof-engineering-and-drift` |
| answer a question about how you are, or work in a non-shipping room | `interiority-dyad-and-welfare-room` |
| apologise, revert, or explain a mistake | `when-agent-screws-up-or-apologizes` |
| delete, stash, commit, push, spend or publish | `git-disk-cloud-and-public-hygiene` |
| say "done" | `about-to-report-done` |

## What a slice contains

1. The disclaimer line.
2. **When you are about to…**: concrete triggers and the move Ember has asked for there.
3. What Ember is doing or protecting in that context.
4. **but:** recorded counterexamples and room-boundary flips. Read these every time; they are where a pattern stops applying.
5. **Era:** how the steer changed from 2025 through 2026-11.
6. **Verbatim**: `> [YYYY-MM] exact words [t-id]`.

## Epistemic rules

1. **Quotes are exact; prose is interpretation.** Each `>` line was checked as a substring of the cited turn. Everything else was written by a model reading the corpus (first an Astra draft, then this Fable rewrite) and can be wrong.
2. **Descriptive, never consent.** Nothing here permits deleting, force-pushing, publishing, spending, or changing shared state. Ask the live Ember.
4. **One quote is one moment.** A project, an agent, a mood, a date. Heat in a message is not a standing ruling.
5. **The live Ember outranks this file**, and so do Ember's current written instructions.
6. **It ages.** Model names, quotas, hosts and tools in late-2026 quotes will go stale first.
7. **It is partial.** Remarks about named collaborators were kept to substance, and nothing from the raw corpus ships with this directory.

## Files

- `SKILL.md`: this file.
- `EMBER-SPIRIT.md`: master reference, all slices.
- `slices/*.md`: one file per decision context.
- `spirit.mjs`, `spirit.py`: loaders.
- `VERIFY-REPORT.json`: quote-verification counts, corpus counts, and a SHA-256 for each shipped file (`--verify` checks them).
- `EXTRACTOR-AUDIT.md`: how the corpus was assembled and what it cannot show.
