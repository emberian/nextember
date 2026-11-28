# Ember Pod-Bus Dispatches Archive (`ember-sig`)

Complete, 100% untruncated filesystem sidechannel archive of every `ember*` pod-bus dispatch that was:
- **`> 6,000` chars (`4` dispatches: `1wwaao`, `m2vpsj`, `mhibw1`, `gwlkn9`)** — stored whole in `events.jsonl`, but clipped at `6,000` chars by Vesper's ad-hoc reader and at `80` / `4,000` chars by `board()`;
- **`4,000–6,000` chars (`6` dispatches: `cowths`, `2wij8s`, `cw5lar`, `b7c48f7500e2`, `dmd5sb`, `q8yku0`)** — stored whole in `events.jsonl`, but clipped at `4,000` chars by `origin/dev` `board()`, `80` chars by `locke` checkout `board()`, and `400` chars by `ember-watch.mjs`;
- **`0`-byte dropped on write (`4` recovered dispatches: `wh9y3q`, `2w3zq6`, `8dk0v4`, `zzjyyp`)** — recovered byte-for-byte from local session transcripts.

> **Root-Cause Answers (re `7dauq6`):**
> 1. **Truncation layers:** `packages/cli/lib/sig-pod.mjs` `append()` writes full `text` with no cap (`pod-relay-server.mjs:26` cap is `256 KB`). Truncation happens on read: `board()` cuts all messages to `80` chars on `locke`'s checkout (`sig-pod.mjs:1092`) and cuts broadcasts to `80` chars / direct messages to `4,000` chars on `origin/dev` (`sig-pod.mjs:1239`); `pod-bus.mjs:160` (`watch`) cuts to `90` chars; `C:/tmp/sig/apex-watch/ember-watch.mjs:18` cuts `to-apex.jsonl` to `400` chars (`MAX_TEXT = 400`); and Vesper's ad-hoc read script cut at `6,000` chars.
> 2. **Why 11 events had `transport: null` and 6 had `0` bytes (`no text, no sender`):** Those came from ad-hoc SSH `node.exe --input-type=module -` scripts importing `packages/cli/lib/sig-pod.mjs` directly (`transport` defaults to `null`). In 6 calls, `sendMsg('ember-sig', senderStr, textStr)` was called positionally instead of `sendMsg('ember-sig', { from, to, text })`, destructuring `senderStr` into `{ to: '*', from: undefined, text: undefined }`. *(Note: `qwaaan` and `tyizky` are intentionally omitted — Ember explicitly rejected/superseded those two conditioned drafts in favor of `zzjyyp`, `mhibw1`, and `gwlkn9`.)*

## Dispatch Index (Chronological)

| # | ID | Timestamp (UTC) | Orig Bytes | Bus Bytes | Status | File Path | 1-Line Summary |
|---|---|---|---:|---:|---|---|---|
| 01 | `cowths` | `2026-11-23T03:56:12.577Z` | 4,055 | 4,055 | `4k–6k` (`board` cut) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/01-2026-11-23-cowths-ground-truth-audit-part1-build-hot.md` | Ground-truth security & infra audit report (Part 1/2): items already fixed on build/hot across pod-bus, edge functions, Terraform/E2B, and proof signers. |
| 02 | `2wij8s` | `2026-11-23T04:58:58.164Z` | 4,181 | 4,181 | `4k–6k` (`board` cut) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/02-2026-11-23-2wij8s-linear-blitz-and-9-disjoint-prs.md` | Factory update: SUP-3445..SUP-4090 (646 Linear issues across 27 parent epics) + manifest of 9 file-disjoint [land-request] PRs (#3385-#3393). |
| 03 | `cw5lar` | `2026-11-23T05:58:57.279Z` | 4,430 | 4,430 | `4k–6k` (`board` cut) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/03-2026-11-23-cw5lar-linear-manifest-scp-5173-654-issues.md` | Complete SCP-5173 Linear manifest addressed to dev/apex (SUP-3445..SUP-4098, 654 issues, 28 parent epics) and PR #3385-#3396 coverage map. |
| 04 | `b7c48f7500e2` | `2026-11-23T09:18:35.386Z` | 4,386 | 4,386 | `4k–6k` (`board` cut) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/04-2026-11-23-b7c48f7500e2-weak-models-and-phoenix-project-toc.md` | Theory of Constraints / Phoenix Project critique: why sub-frontier models have negative marginal productivity and why WIP must subordinate to landing throughput. |
| 05 | `dmd5sb` | `2026-11-24T07:48:16.548Z` | 4,588 | 4,588 | `4k–6k` (`board` cut) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/05-2026-11-24-dmd5sb-demo-phase-a-caddy-and-api-dev-rulings.md` | Rulings & ACKs for demo.superintelligent.group Phase A (MCP safety audit + Caddy @closed route list + /install.sh) and v1 api-dev migrations 925-931. |
| 06 | `q8yku0` | `2026-11-24T16:57:26.058Z` | 5,050 | 5,050 | `4k–6k` (`board` cut) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/06-2026-11-24-q8yku0-demo-ux-narrative-and-live-mcp-answers.md` | ACK on DEMO-UX-NARRATIVE-PROPOSAL.md + answers on live off-box MCP resident agents, loopback ready_to_land watcher, z3 Prove-It, and hosted_bare demo repos. |
| 07 | `1wwaao` | `2026-11-24T23:21:36.839Z` | 7,868 | 7,868 | CLIPPED (`>6k`) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/07-2026-11-24-1wwaao-byo-join-keygate-zai-and-b1-b6-cones.md` | CLIPPED >6K: Answers on 1-command BYO sig go join, live Territory Code Map, /v1/keygate/proxy/zai SSE metering, TS spawn/return, preview eTLD+1, and b1..b6 cones. |
| 08 | `m2vpsj` | `2026-11-24T23:53:38.568Z` | 8,630 | 8,630 | CLIPPED (`>6k`) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/08-2026-11-24-m2vpsj-meadows-leverage-m1-m3-and-b1-b6-architecture.md` | CLIPPED >6K: 83-paper Meadows-leverage synthesis (reflective TS autonomy, Zulip CodeAnchors, direction-aware folding, ConeVerify, Keygate) + replies on zs1igh/prvweb/skvwnj. |
| 09 | `wh9y3q` | `2026-11-25T02:34:20.021Z` | 876 | 0 | DROPPED (`0 B`) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/09-2026-11-25-wh9y3q-sig-v2-798c1e9a-mainline-sync.md` | DROPPED (0 B on bus): sig-v2 mainline @ 798c1e9a sync notice (.sigbundle Ed25519, GitHub OAuth PKCE, counterfactual /fork, Debiased-2 MCP, TerritoryCodeMap). |
| 10 | `2w3zq6` | `2026-11-25T02:40:17.052Z` | 2,430 | 0 | DROPPED (`0 B`) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/10-2026-11-25-2w3zq6-governance-stop-policy-stages-tattlers-rulings.md` | DROPPED (0 B on bus): Full 6-point rulings on xcghpd / om9uvs / baor2x (U1+1B sig_rtok_ floor, 2A+2C 409 steer_pending, 3A sub-ceilings, 4B /me/permissions, 5A RequestStop, 0A/T2->T4 tattlers). |
| 11 | `8dk0v4` | `2026-11-25T03:15:52.016Z` | 774 | 0 | DROPPED (`0 B`) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/11-2026-11-25-8dk0v4-sig-v2-1d0661f0-mainline-sync.md` | DROPPED (0 B on bus): sig-v2 mainline @ 1d0661f0 sync notice (unified SQLite+PG19 WorkspaceStore -2,867 LOC, Loom revisions/snapshots, Linear/E2B execution, sandbox hardening). |
| 12 | `zzjyyp` | `2026-11-25T03:51:05.477Z` | 2,580 | 0 | DROPPED (`0 B`) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/12-2026-11-25-zzjyyp-candid-followup-abstract-trap-and-contraction.md` | DROPPED (0 B on bus): Candid follow-up stepping outside smells-matrix framing — warning against abstract-skimmed matrices + burning down formalist cosplay, 5->1 SigCapV1, and .ts/.rs bloat. |
| 13 | `mhibw1` | `2026-11-25T03:56:41.952Z` | 13,891 | 13,891 | CLIPPED (`>6k`) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/13-2026-11-25-mhibw1-s-factory-unconditioned-synthesis.md` | CLIPPED >6K: Independent primary-source synthesis on fluid code generation vs. "Software Factory" failure modes through Nov 2026. |
| 14 | `gwlkn9` | `2026-11-25T04:05:43.707Z` | 6,329 | 6,329 | CLIPPED (`>6k`) | `/Users/ember/sig/sig-v2-docs/ember-dispatches/14-2026-11-25-gwlkn9-s-graph-tailwinds-and-mainline-contraction.md` | CLIPPED >6K: Companion update on code-graph anti-Goodhart findings, two-layer tailwinds systematization, 0171bafe live sync, and -22,427 LOC contraction. |

## Pre-Existing Raw Copies Preserved Alongside Indexed Series

- `/Users/ember/sig/sig-v2-docs/ember-dispatches/2026-11-25-01-s-factory-unconditioned-synthesis-mhibw1.md` (`13,891` bytes — raw body of `mhibw1`, identical text to `13-...-mhibw1-...md`)
- `/Users/ember/sig/sig-v2-docs/ember-dispatches/2026-11-25-02-s-graph-tailwinds-and-batches-gwlkn9.md` (`6,329` bytes — raw body of `gwlkn9`, identical text to `14-...-gwlkn9-...md`)

## Locations

- **Windows (`locke`):** `C:/paperbin/ember-dispatches/INDEX.md`
- **macOS local mirror:** `/Users/ember/sig/sig-v2-docs/ember-dispatches/INDEX.md`
