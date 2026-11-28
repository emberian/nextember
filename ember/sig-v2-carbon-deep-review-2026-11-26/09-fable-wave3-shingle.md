# 09 — Claude Fable 5.2 Wave-3 Shingle Ledger (120Hz Cockpit, Moldable Studio & TypeSwarm)

The web app typechecks and builds, but the SDK build is red on one error in a file a peer is still writing (`packages/sdk/src/capability-token.ts:499`). Two SDK unit tests and two browser tests also fail; I traced all four to peers' in-flight work and reported them rather than editing them. Nothing is committed; all edits are in place in the working tree.

## 1. Executive Summary Table

| ID | Category | Exact file:line | Concrete defect & in-place fix | Verification |
|---|---|---|---|---|
| F1 | SEAM-CLOSED | `packages/sdk/src/effect/live-layer.ts:74,78` | The replica's event-page fetch called `exchange`, which `makeLiveHttp` never returned, so the SDK did not compile. Now returned and destructured. | SDK `tsc` 7 errors → 0 |
| F2 | SEAM-CLOSED | `packages/sdk/src/effect/services.ts:50` | `eventStream` forwarded `opts.onCursorAdvance`, but `EventStreamOptions` had no such field. Added. | same |
| F3 | BUG-FIX | `packages/sdk/src/store-fold.ts:558` | The `run_registered` fold called `this.effectFolds`, which does not exist. Now delegates to `indexedEffects.run_upserted`. | same |
| F4 | SEAM-CLOSED | `packages/sdk/src/bundle-replay.ts:373,717` | Archive replay had no entity id for `run_registered` / `run_progress_updated`, and state-table rows failed the row type. Both fixed. | same |
| F5 | BUG-FIX | `apps/web/src/runtime/highlight-budget.ts` (new), `components/diff/diff-row-dom.ts:96-140`, `spine/console-primitives.tsx:100-185` | The 2,000-range cap covered only the diff viewer; `<HighlightText>` (spec code excerpts) registered ranges with no cap. Both now draw from one document-wide budget, and `<HighlightText>` registers only while on screen. Also removed a per-sync delete/re-add of partly admitted rows in the diff scope. | new `highlight-budget.test.ts`; `diff-workbench` 37 tests; loom T8 browser test |
| F6 | BUG-FIX | `apps/web/src/rooms/reviews/train-stack-model.ts:10,104,135,363` | Unknown merge states were shown as "queued", and bisect phases were invented for fact-derived trials that record none. Unknown state is now `null` ("State not reported"); unrecorded phases are a neutral "Bisect probe". | `merge-train-bisect-ui` 7/7 |
| F7 | BUG-FIX | `apps/web/src/rooms/reviews/SpeculativeTrainPanel.tsx:50,147,213` | Only the last repo's train result was shown, and stack/bisect rows past 12/16 were silently cut, which could hide a culprit and its repair button. All groups and rows now render; the queued preview shows "+N more". | web `tsc` 0, vite build |
| F8 | SEAM-CLOSED | `apps/web/src/rooms/reviews/ReceiptCard.tsx:122,310,449,489`; `reviews-model.ts:123,137` | The human "Commit Stage-1 & reveal intent" record lived only in local state and never reached the approval. It is now part of the approval note, including the passkey-signed one. | 3 new unit tests; `review-resolution` browser spec 12/12 |
| F9 | SEAM-CLOSED | `packages/sdk/src/types/runs-and-claims.ts:62`; `ReceiptCard.tsx:310` | The review loop emits `cold_verdict`, `review_move`, `cross_family_lapped` per round, but the SDK type dropped them and nothing rendered them. Typed, and the card shows Stage-1 → Stage-2 verdicts for the round that judged the displayed candidate. | same |
| F10 | HARDENING | `packages/sdk/scripts/live-wire-schema.mjs:49` | A peer's `readonly (readonly string[])[]` in `ProgramMeta` made the archive validator generator throw, failing the SDK typecheck gate. The generator now accepts `readonly`; other type operators still throw. | SDK typecheck rc=0 (04:13) |
| F11 | BUG-FIX | `packages/sdk/test/typeswarm-fixture.ts:66`; `stdlib-programs.test.ts` (3 sites) | Three test mocks did not match the dual-arity host step type. Added a typed `setHostMock`; no assertions changed. | `stdlib-programs` passes |
| F12 | BUG-FIX | `apps/web/src/rooms/settings/WorkflowsPane.tsx:963` | `when={error() && !manual()}` evaluates to `true`, so the alert rendered an undefined message. Operands swapped. | web `tsc` 0 |
| F13 | TWIN-DELETED | 7 test files in `apps/web/test`, `packages/sdk/test` | Stripped the retired `#tooth` tag from 10 comments and one describe title. | touched unit suites pass |

## 2. Forensic Notes by Subsystem

**Vetoed primitives and highlighting**
- No `PagedSelect`, `PagedWindow`, `PagedCollection`, `<Slot>`, `FixedPool` or `parkSlotTestIds` remain in `apps/web/src`.
- `SlotList` (a slot-recycling list used for nav rails and settings lists, 25 call sites) survives. It is not on the veto list and is not used on transcripts, logs or diffs; I left it.
- `code-lexer.ts` is `highlight.js/lib/core` with registered grammars, not a regex lexer.
- `VirtualizedCodeView` (whole-file viewer in Scopes) still windows its rows, so Cmd+F cannot reach off-screen lines. I did not change it; the diff viewer and run console keep full DOM.

**Scrollback**
- `LiveStreamConsole` keeps every line the ring holds and only drops chunks the ring evicted, with a selection lease. Pinned scroll is one post-layout write.
- I did not audit keyboard navigation, landmarks or live regions beyond what the existing browser tests cover.

**Run deltas**
- `run_registered` / `run_progress_updated` are handled in `worker-bridge.ts`, `live-ingest-port.ts` and `compute-wire.ts`, and the pack/unpack sides agree.
- I did not review `RunsRoom` swimlane/callsign rendering.

**Cold Blind Review**
- Server-side staging holds: Stage 1 in `proving-reviewer.ts` and `builder-reviewer-loop.ts` gets the comment-stripped diff, code facts, callers and gaming signals, with no intent or builder summary. Stage 2 runs only after Stage 1 is journaled and cannot clear it.
- Stage 1 in the loop does receive the host-measured check receipt and `SIG_TEST_EXIT`. That is an observed fact, not builder prose, but it is a pass/fail signal; I left it.
- In agent mode the Stage-1 reviewer runs in a checkout of the candidate, so it can read commit messages and comments itself.

**Wish and scar controls**
- `WishAndScarControls.tsx` exists and is mounted in Loom, Reviews and Inbox, wired to the real SDK operations.
- I reported four scar-panel defects and a server gap (standalone compress never retired the source scar) to the owner, who fixed all five. I made no edits to that file.

**TypeSwarm**
- No `ManifestExtractorVm`, `merge-check-selector.ts`, `Swarm.script` headers or broken `Swarm`/`skeletonHash`/`worstCase` imports remain.
- Seven built-in workflows had only `export const capabilities` and no static `meta`. I reported it; the owner says all 17 now declare `meta`. I have not re-verified that.

**Not covered**
- `CaretAutocomplete`, Omnibar verbs, co-presence pills and the new moldable/obstacle views were not audited beyond the `caret-autocomplete` unit suite passing.

**Fact-kind rename (peer-driven, landed during my lap)**
- A peer renamed `cone_verify` → `check_run` and `tooth_check` → `witness_probe` across Rust, SDK and web. Web typechecks against it.
- `aurora.sigbundle.json` still carries `cone_verify` facts. Its fact ids are content-addressed over the kind and bound into Ed25519-signed receipts, so the demo fixture needs re-signing. The coordinator has taken that; I have not confirmed it is done.

## 3. Deadwood & Twin Deletions (about −60 LOC)

- `diff-row-dom.ts`: private range counter, its reset path and the per-scope array bookkeeping, replaced by the shared budget (about −35).
- `train-stack-model.ts` / `SpeculativeTrainPanel.tsx`: phase-guessing branches, the `'queued'` and `'batch_live'` defaults, `MAX_BISECT_TREE_ROWS`, and the `cone` naming in the check-failure helper (about −15).
- Tests: 10 `#tooth` tags.

## 4. Verification Commands & Results

| Command | Result |
|---|---|
| `pnpm --filter @superintelligent/sdk run program:env` | rc=0 |
| `pnpm --filter @superintelligent/sdk run typecheck` | rc=0 at 04:13; not re-run after the peer's later edit |
| `pnpm --filter @superintelligent/sdk build` | rc=1 on the last run: `capability-token.ts:499`, in-flight Biscuit term encoding |
| `apps/web: tsc --noEmit` (the brief's `@superintelligent/web` filter matches nothing; the package is `sig-web`) | 0 errors |
| `apps/web: vite build --outDir /tmp/s3f-web-dist` | built |
| web vitest: `caret-autocomplete`, `merge-train-bisect-ui`, `sub1ms-frame-budget`, `highlight-budget`, `diff-workbench` | 50/50 |
| SDK vitest: `stdlib-programs`, `fanout-builders-and-reviewer-config`, `typeswarm`, `typeswarm-hardening`, `live-replication`, `bundle-replay` | 79/79 |
| SDK vitest: `fold-bijection`, `live-protocol` | 2 failures |
| Playwright on a private build: `review-resolution`, `critique-attention-and-patchsets`, loom T8 | 21/23 |

The four failures, all reported to their owners:
- `fold-bijection.test.ts:245`: the fold-vectors fixture has no `run_progress_updated` events; it needs regenerating from the Rust simulator.
- `live-protocol.test.ts:77`: startup pages the whole event log twice, because the store is folded as guest and reset once the session adopts an identity (`live-session.ts:245`). Either the test is stale or identity should resolve before the first catch-up.
- `critique-attention-and-patchsets.spec.ts:112`: inbox arrow-key test finds no "your turn" items.
- Same spec `:484`: the test's setup cannot find `.sig-vd-rail` inside the diff view.
