# Handoff: wave 8, launched 2026-11-26 02:04–02:08 EST

Written by the Fable coordinator session (on `otto`, Fable weekly nearly spent) for the Gemini coordinator taking over.

## State at 02:30 EST

- Checkout `/Users/ember/sig/sig-v2`, `main` at `a1ba3ad`. 432 changed or untracked paths: about 45 from the previous wave (all seven of its lanes exited), the rest from wave 8 in flight. Nothing is staged or committed. Ember commits; lanes are told never to.
- Twelve detached lanes are running in the one shared tree, coordinating on `node /tmp/sig-shared-swarm/xbus.mjs`. All twelve were alive at 02:30. None has reported; nothing from this wave is verified.
- The build steward is running again (PID in `/tmp/sig-shared-swarm/auto-build-steward.pid`). Its current sweep shows TypeScript errors in `packages/sdk` (`bundle-replay.ts`, `effect/bundle-layer.ts`, `client/repos-and-discussions.ts`). Those are lanes mid-edit, expected while they work; they only matter if still red when the lanes exit.
- Stop any lane only by the PID in `/tmp/sig-shared-swarm/pids/<lane>.pid`.

## Where things are

| What | Path |
|---|---|
| Rules every lane was given | `/tmp/sig-shared-swarm/wave8/common.md` |
| Lane briefs | `/tmp/sig-shared-swarm/wave8/<lane>.md` |
| Lane results (written at exit) | `/tmp/sig-shared-swarm/logs/<lane>.last.md` |
| Lane stdout / stderr | `/tmp/sig-shared-swarm/logs/<lane>.{out,err}.log` |
| Devin audits the briefs cite | `/tmp/sig-shared-swarm/rakes/devin-rake-{08-sigd,09-sdk-web,10-programs-exec-vcs}.md` |
| Previous-wave results | `/tmp/sig-shared-swarm/logs/{astra-wire-sigd-shards-live.last.md,astra-close-causal-seams.last.md,opus-worker-first-binary-live.out.log,kimi-retire-workspace-records-slice1.out.log}` |

## The twelve lanes

Fable lanes run as `tokeman claude run ember@lunar.town -p --model claude-fable-5-2` (that account's Fable quota was fresh). Astra lanes run as `codex exec -m gpt-6.2-astra`.

| Lane | PID | Model | Owns |
|---|---|---|---|
| `fable-claims-money-truth` | 7420 | Fable | Scope claims, governance decisions and workspace money totals inside the event transaction they belong to; the merge train refusing what direct landing refuses; a workspace permission that requires a ratified plan for multi-seat fanouts |
| `fable-discussion-cuts-truth` | 7421 | Fable | Discussion moves, anchors, redirects, grafts and snapshots as first-class events so `/cuts/{seq}` is a pure cut; full inventory of remaining `workspace_records` use, toward deleting the table |
| `fable-exec-cli-handoff-truth` | 7422 | Fable, dispatching Devin in accept-edits mode | Six bounded programs/exec/CLI fixes done by Devin and reviewed by Fable; off-host handoff end to end; one harness launcher instead of five |
| `astra-web-authoritative-fold-and-frames` | 7423 | Astra | The web scheduler applying every event in order (it drops envelopes today); then the frame budget, with a 4 ms gate on every scenario and a wider whole-UI crawl |
| `astra-sdk-archive-prover-truth` | 7424 | Astra | Prover accepting only the real receipt domain; archive capsule integrity actually checked; one cut projector; canned archive endpoints replaced |
| `astra-structured-live-frames` | 7425 | Astra | The generated structured frame layouts as the real `/live` encoding; `OpsTable` wired into the outbox; per-workspace state out of `AppState` |
| `astra-web-rooms-craft` | 16532 | Astra | The four rooms and Settings against the UX blueprint |
| `astra-one-operation-table` | 16533 | Astra | One declaration per workspace operation generating route, authorization, MCP schema, SDK method, CLI verb and `/SKILL.md` text |
| `astra-sigd-connectors-out` | 16534 | Astra | GitHub/Linear, OAuth, cloud dispatch, Stripe and chat bridges out of the core daemon; deleting the ones only ever tested against mocks |
| `astra-checks-and-analyzer-condense` | 16535 | Astra | Reading every daemon test and analyzer pass, deleting ones that cannot fail usefully; workload simulator driving the real daemon |
| `astra-agent-experience` | 16536 | Astra | Driving a real agent session by hand on bb2 through `sig go`, `sig wrap` and MCP, fixing each defect found |
| `astra-store-shard-complete` | 16537 | Astra | The shard as the only writer in `sig-store`; PostgreSQL 19 with two daemons; bounded memory |

Several lanes overlap on purpose (for example `mcp_http/checkpoints.rs`, `packages/sdk/src/effect/live-*.ts`, `apps/web`); each brief names the peer and tells them to split hunks on the bus.

## What the coordinator still owes

1. **When lanes exit:** read each `.last.md`, then check the claims against the tree. Per-lane green is not enough with twelve lanes on shared structs: run the whole thing once (SDK build, `pnpm typecheck`, `pnpm knip`, workspace clippy with `-D warnings` on bb2, the architecture check, the Playwright suite, the frame-time harness). The Fable-over-Astra and Astra-over-Fable review lap Ember asked for has not been scheduled for this wave.
2. **bb2 contention.** All Rust builds share one lock on bb2 (`/tmp/sig-main-live.lock`, tree at `/home/build/sig-main-live`). Twelve lanes will queue. bb2 had 191 GB free at 02:00; its `target/debug/incremental` is 55 GB.
3. **hbox was offered by Ember and is not set up.** I measured it and prepared a command; Ember interrupted before it ran, so nothing was written there. Facts for whoever does it: root `/` is at 95% (24 GB free), which is too little for a build tree and counts as disk pressure, so do not write there. `/tmp` is a 62 GB tmpfs with 33 GB free, held in RAM; 30 GB of it is old `/tmp/w16*` directories that only Ember may clear. Toolchain 1.96.0 is installed. My plan was a check-and-clippy-only tree (no test binaries, `CARGO_INCREMENTAL=0`, `CARGO_HOME` and target both under `/tmp/sig-v2-check`, run through `swarm-build` with a 24 GB cap), leaving tests on bb2. That plan was not approved or rejected explicitly; ask before doing it.
4. **Quota.** Nine Astra lanes roughly triple Codex burn; it stood at 71% weekly before launch, with two resets on offer. `ember@lunar.town` Fable was at 100% before the three Fable lanes started.
5. **One decision I made without asking:** an ordinary steer serializes `quarantined: false` explicitly (a protocol test and a unit test disagreed). It is in the `fable-claims-money-truth` brief.
6. **Two exit watchers** run as background tasks of my session and die with it. Re-arm your own; in zsh use an array for the lane names (a plain string does not word-split, which bit me once).

## Not assigned to any lane

- Driving a real `~/dev` repo through the product. Ember asked to defer it.
- The generated-artifacts and hand-rolled crypto cleanup beyond what `astra-sdk-archive-prover-truth` was given.
- Physical removal of the remaining twin code is spread across lanes rather than owned by one; check for leftovers at convergence.
