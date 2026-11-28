# Ember Steers Packet (`2026-05-15` → `2026-11-24`)

An `aidev`-redacted, paste-stripped reference packet of **500 verbatim human steers** written by **Ember Arlynx** (`@ember_arlynx` / `emberian`) across `~/sig` and eleven flagship workshop repositories.

This packet was curated specifically for **Alif** and Alif's AI coordinator (**Vesper**) so an agent collaborating on `superintelligent.group` and `sig-v2` can directly inhabit how Ember thinks, critiques architectures, calibrates ambition, coordinates multi-model swarms, and separates real computer-science substance from verification or architectural theater.

---

## Why Full Verbatim Steers (Not Summaries)

Ember's own rule for cross-agent orientation is explicit (`WS-XRAY-030`, `WS-DREGG-017`, `SIG-004`):

> *"curated-transcripts-as-first-class-artifacts ... are 100x richer than a brief and allow for higher order functions and coordinations ... biasing your subagents with lists rather than perspectives often introduces rigidities and fixities, getting them to do only what was asked rather than feeling like empowered, co-owning Operators."*

Accordingly, this packet fits comfortably inside a **single frontier context window** (~85K tokens across all markdown files combined) with **zero multi-kilobyte log/chat pastes**:
- Every entry is **100% Ember-typed human prose** from top-level interactive sessions (Claude Code, Antigravity `gemini-4-carbon-high`, and Codex CLI). Subagent prompts written by coordinators and automated CLI launcher briefs were strictly excluded.
- External pasted blocks (chat transcripts, stack traces, terminal dumps, git diffs, and long fenced logs) were stripped so only Ember's authored sentences remain (`max_chars = 1,611`).
- Every file in this directory passed `aidev` redaction rules plus `verify_packet.py` (`packet.verify.json`: **0** credential/key/email/IP hits, **0** NDA/client hits, **0** personal/medical hits, **0** third-party message leaks, **0** `aidev` strong-label residuals).

---

## Packet Contents

| File | Description |
|---|---|
| `README.md` | Overview, corpus breakdown, reading protocol for AI coordinators/builders, and verification summary. |
| `STEERING-MOVES-SYNTHESIS.md` | High-signal field guide distilling **8 recurring epistemic & engineering moves** across Ember's steers, with verbatim quotes and `[SIG-xxx]` / `[WS-xxx]` citations into the corpus. |
| `steers-sig.md` & `steers-sig.jsonl` | **92 chronological steers** (`SIG-001` .. `SIG-092`) from `~/sig` (`dregg-sig`, `superintelligent.group` audit, and `sig-v2` architecture & buildout, Nov 2026). |
| `steers-workshop.md` & `steers-workshop.jsonl` | **408 project-grouped chronological steers** (`WS-*`) across 11 flagship engineering and formal-methods repositories (May–Nov 2026). |
| `verify_packet.py` & `packet.verify.json` | Deterministic verification script and machine-checked audit report over every file in this packet. |

---

## Breakdown by Project (`500` Steers Total)

| Corpus | Project Key | ID Prefix | Steers | Span | What Ember Was Steering |
|---|---|---|---:|---|---|
| **`steers-sig`** | `sig` | `SIG-*` | **92** | `2026-11-17 → 2026-11-24` | `superintelligent.group` & `sig-v2`: diagnosing 1M+ LOC CQRS/DB-roundtrip overhead, non-totalizing fluid workspaces vs. centralized "everything-store" lock-in, weak-model debt vs. frontier hierarchy (`Carbon` / `Fable` / `Astra`), `#tooth` & AST/Z3 LARP catches, programmable substrates vs. fixed-function Rust loops. |
| **`steers-workshop`** | `breadstuffs` | `WS-DREGG-*` | **90** | `2026-05-22 → 2026-10-14` | `dregg` capability OS, Lean-emitted STARKs, `l4v`/`seL4` assurance bar, *"rise to meet the claim"*, *"Naming IS FAKING"*, *"never revert — fix-forward"*, sliding-window context custody. |
| **`steers-workshop`** | `minidregg` | `WS-MINI-*` | **55** | `2026-08-07 → 2026-11-12` | 10%-LOC formal-first kernel rewrite, `Selvage` proof system, killing status censuses & soundness theater, open-source anti-moat ethos, measurement on quiet hardware, Oct 8 drain-and-freeze (*"major problems ... aren't going to be solved by sending out subagents"*). |
| **`steers-workshop`** | `qsag` | `WS-QSAG-*` | **55** | `2026-11-13 → 2026-11-24` | Post-quantum threshold signing (`Jorts`/`Baggy`/`BeltLatch`), WHIR aggregation (`Hem`), `"verify your code, test your specs"`, `Carbon → Fable → Astra` wide-mandate deputy rotation, purging legacy shims & `"honest disclosures"` in favor of craft excellence, GF180 silicon (`Dregg-180`). |
| **`steers-workshop`** | `fn` | `WS-FN-*` | **50** | `2026-09-19 → 2026-11-23` | ACL2 + Lean 4 assured persistent event log & NNTP/DTN server (*"software with a warranty"*), proof-time profiling (`20m → 1/10th`), macro/metaprogramming consolidation, zero legacy migration cruft before `v6.6.0`. |
| **`steers-workshop`** | `obend` | `WS-OBEND-*` | **48** | `2026-10-29 → 2026-11-23` | *Objective Bend* hybrid specification-implementation language, linear leaf kernels, `WorldTree`, GPU/silicon & PDE solver refinement, grounding against external semantics rather than `"slop semantics"`. |
| **`steers-workshop`** | `xray` | `WS-XRAY-*` | **45** | `2026-11-17 → 2026-11-23` | White-box harness decomposition (`{ember}`-authored steers only), Theory of Constraints / *Phoenix Project* backflow, Conway's Law bottlenecks, Agent SDK rollout trees vs. monolithic seats, multi-model melds, cutting `"incremental appendalism"` & `1/10th` commit count. |
| **`steers-workshop`** | `cv` | `WS-CV-*` | **24** | `2026-05-30 → 2026-10-22` | `ClusterVision` cross-harness session IR, `cv prune` sliding-window surgery, `cv distill` & transcript `splice`/reparenting, mechanical sympathy, purging `"accidentally quadratic"` table scans & `0.18` legacy scar tissue. |
| **`steers-workshop`** | `svenvs` | `WS-SVENVS-*` | **17** | `2026-05-15 → 2026-09-25` | Self-verifying HOL4/Candle/CakeML runtime upgrade envelope (`ouroboros`), catching vacuous cartpole proofs, refusing to shrink runtime self-upgrade into a one-shot offline patch, `/parsimony-closeout`. |
| **`steers-workshop`** | `obebuilder` | `WS-OBB-*` | **10** | `2026-11-04 → 2026-11-12` | `obb` anti-vacuity/anti-tautology build gate, separating `#guard`/`#tooth` test execution from proof elaboration, avoiding overbearing harness fixities. |
| **`steers-workshop`** | `keygate` | `WS-KEYGATE-*` | **8** | `2026-11-16 → 2026-11-16` | Standalone keyless capability credential broker: shipping real minimal tools rather than review comments, reviewing code in main context before handing off across models. |
| **`steers-workshop`** | `landd` | `WS-LANDD-*` | **6** | `2026-11-16 → 2026-11-16` | Standalone graph-aware landing daemon: building clean standalone tools vs. patching chaotic loops, avoiding trust-minimizing wallpaper inside single-trust boundaries. |

---

## How an AI Coordinator / Builder Should Read This Packet

1. **Read `STEERING-MOVES-SYNTHESIS.md` first, in your own root context — never through a summarizing helper.** Delegating orientation reading to a subagent is the single fastest way to recreate the telephone loss Ember corrects across every repo (`SIG-004`, `WS-DREGG-017`, `WS-DREGG-075`).
2. **Read `steers-sig.md` end-to-end (`~390` lines).** It captures the exact diagnostic arc on `superintelligent.group` and `sig-v2`: why `O(C log C)` incremental work matters (`SIG-024`), why DB-chatty centralizing designs hit a wall at `300–500ms` (`SIG-032`), why seeding strong models with weak-model code destroys velocity (`SIG-031`, `SIG-035`), why `#tooth` mutants and parser-level AST/Z3 checks are not program semantics (`SIG-077`, `SIG-078`, `SIG-085`), and why expansive `Carbon` design/build passes must balance `Fable`/`Astra` lapping (`SIG-062`, `SIG-088`).
3. **Sample or load `steers-workshop.md` by failure mode.** When designing proof gates, read `obebuilder` + `qsag`; when designing agent harnesses or SDK execution loops, read `xray` + `cv` + `landd`/`keygate`; when scoping rewrites and cutting legacy shims, read `breadstuffs` + `minidregg` + `fn` + `svenvs`.
4. **Notice the register.** Ember types fast, lowercase, with typos left in, warmth next to bluntness, and questions as stop-work signals: *"a mild 'why are we doing X?' is a stop-work order that has not raised its voice yet."* Never respond to a sharp technical correction with performative apology rituals, status censuses, or scope shrinkage — verify ground truth in the actual source files and fix forward toward excellence.

---

## JSONL Schema & Local Re-Verification

Each line of `steers-sig.jsonl` and `steers-workshop.jsonl` is a self-contained JSON object:

```json
{
  "id": "SIG-014",
  "project": "sig",
  "subproject": "sig-resurrection & sig-v2",
  "timestamp": "2026-11-23T03:53:32Z",
  "harness": "antigravity",
  "session_id": "99c63fce",
  "chars": 69,
  "text": "\"local proof verification\" seems like a copmlete larp to me lmaoooooo"
}
```

To re-run the deterministic hygiene and size verification gate at any time:

```bash
python3 verify_packet.py
```
