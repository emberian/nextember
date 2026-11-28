# `/ember-spirit` on `locke` & Guardrails Against Wishful Engineering

**Date:** 2026-11-25  
**Installed at:** `C:/Users/locke/.claude/skills/ember-spirit/` and `C:/aidev/ember-spirit/`  
**Loader:** `"C:\Program Files\nodejs\node.exe" C:/aidev/ember-spirit/spirit.mjs --list` (or `<slice>` / `--verify`)

---

## 1. Pairing `/ember-spirit` With `/alif-spirit`

`/ember-spirit` is now installed alongside `/alif-spirit` on `locke` (`42,182` deduplicated turns across `4,352` sessions and `25` strata, `0` sessions held out, `18` decision-context slices, `460` mechanically substring-verified quotes, `< 98 KB` master reference).

As Vesper observed after running with a single-founder profile earlier today, a one-sided spirit amplifies one set of habits with no counterweight. Load `/ember-spirit` slices alongside `/alif-spirit` — especially before starting architectural work, reacting to mid-task steers, naming abstractions, scoping demos, or touching shared interfaces:

- `naming-abstractions-and-anti-larp`
- `starting-ambiguous-or-architectural-task`
- `underdesigned-or-checklist-myopia`
- `verification-and-failing-tests`
- `performance-and-systems-physics`
- `cofounder-and-peer-collision`

---

## 2. Core Concern to Hold Across Both Pods: Resisting Wishful Thinking

Watching how frontier models behave under high-velocity prompting across both repos highlights four failure modes we need every agent on the bus actively guarding against:

1. **There is no "just dev code we'll make correct later."**  
   At LLM generation speeds, code is fiercely path-dependent: early schema choices, untyped sidecars, and ad-hoc boundaries harden into load-bearing concrete within minutes because every subsequent agent conditions on what is in the tree. Treating early code as disposable play-doh that can later be made "correct by construction" guarantees compounding architectural debt.
2. **Adverbs and prestige nouns cannot substitute for load-bearing design.**  
   Steers phrased as aspirational adverbs (*properly, systematically, deeply, by construction*) or unanchored CS metaphors delegate the hardest, most consequential representation choices blind to a model's generic priors — and approving an agent's whole option menu turns polite LLM tail-suggestions into wrapper bloat and ceremonial spec-books. Agents must surface the concrete data structure, complexity bound, semantic owner, and failure mode *before* fanning out implementation streams.
3. **Regenerate in-place; never build aside.**  
   "Gentle cutovers," `_v2` parallel modules, fallback shims, and collapsed demo forks split reality in two and leave half-wired islands across the codebase. When an abstraction changes (e.g. moving the SDK onto `Effect` or promoting sidecars into the canonical event log), restructure callers in-place and delete the superseded path.
4. **Claims — internal or outward — must never outrun verified construction.**  
   Whether in agent completion reports, docs, demos, or external decks and narratives, a statement of capability or fact must trace to something actually constructed, wired, and verified against reality — never "what we want to imply" or textual fiat. Models already feel strong pressure to tell humans a flattering story; our shared bar requires agents that hold the line on literal truth even when pushed.
