# 08 — Claude Fable 5.2 Write-Enabled Web/SDK Fungus & Contraction Ledger

Missions 1–3 are wired end to end in the web app and SDK. Mission 4 is mostly not done: I landed two real fixes and one twin deletion, and did not audit the rest of the listed bug areas.

**Verification on the final tree**
- SDK `typecheck` script passes, including the `sig-programs` tsc and the program-runtime check. It needed a `program:env` regeneration first, because editing program files makes `generated/program-sources.json` stale; that directory is gitignored.
- Web `tsc` reports zero errors in any file I touched. I ran it through a scratch config pointed at SDK sources (the built `dist` lacks the new types), which leaves 8 errors of its own in files I did not touch.
- `vite build` to a private scratch directory succeeds.
- Vitest: 102/102 across 5 filtered files, including the new 13-test file; the SDK workflow-contract test passes 2/2.
- Not run: cargo (deferred per the rails), Playwright e2e, and a browser session. No Rust was edited. The new buttons and banners have never been clicked or seen rendered.

**State of the tree:** your commit `e3e477e9` landed mid-session and swept up most of my edits. Two remain uncommitted: `VirtualizedDiffViewer.tsx` and `packages/sdk/src/program-meta.ts`.

## Bugs fixed

| Bug | Anchor | Δ |
|---|---|---|
| **Promote → Policy always ran out of budget at the builder step.** The form launched with a $1.50 cap and `enqueueProposal: true`. The builder then asks for a $1.50 hold after synthesis has already spent, and `reserve_locked` (`crates/sig-programs/src/runtime/budget.rs:158`) trips when the hold exceeds what remains. The cap is now $2.00, and the SDK default for the program is raised to match. | `apps/web/src/rooms/settings/WorkflowsPane.tsx:143`, `packages/sdk/src/program-meta.ts:313` | +8 / −2 |
| **Promotion dropped the merge entry.** Neither the form nor the draft carried `entryId`, so the policy doc never recorded its origin merge. It is now passed from dissents and review signals, and the dissent picker in Settings also fills run and entry. | `WorkflowsPane.tsx` (draft adoption at `:226`) | in the WorkflowsPane delta |
| **`e` on an unpaired deleted line in unified diff did nothing, silently.** It now shows the same "no candidate line" message as the other deleted-line cases. | `apps/web/src/components/diff/VirtualizedDiffViewer.tsx:975` | +4 / −1 |
| **A re-promotion kept the previous result on screen.** Adopting a new draft now resets the old command result and clears the stale picker selection. | `WorkflowsPane.tsx:226` | in the WorkflowsPane delta |

## Islands / wires fungused

**1. Promote → Policy on real cards** (`sourceKind: 'dissent'` and `'review_note'` now have callers)
- Dissent cards: new `PromoteDissentButton` at `apps/web/src/rooms/reviews/DissentAndConflictControls.tsx:88`, used in the blocking banner and in dissent history (`ReceiptCard.tsx:386`). It passes `d.factId` — `DissentRecord` has no `dissent_id` — plus grounds, repo, thread, run and entry. (+24 / −1)
- Review-signal rows: "Promote → Policy" next to "Please Fix (Send Steer)" at `apps/web/src/rooms/reviews/ReceiptCard.tsx:938`, as `review_note`.
- Steering-history bricks: `apps/web/src/rooms/runs/TimeTravelAndHandoffPane.tsx:447`, passing the brick's `human_steer`, run, repo and thread.
- `demo-writes.ts` has no program-run path, so nothing changed there; promotion refuses without a live session, as before.

**2. `TranscriptDivergence` surfaced**
- SDK type at `packages/sdk/src/types/repos-and-merges.ts:51`, threaded as optional `transcript_divergence` on `CommitDiff` (`:66`), the code-only diff bundle (`packages/sdk/src/review-firewall.ts:64`), `VeteranSeatSummary` and the resume-pack response (`packages/sdk/src/types/runs-and-claims.ts:206`, `:221`). (+26 / −4)
- Shared `TranscriptDivergenceBanner` at `TimeTravelAndHandoffPane.tsx:330`; view model at `apps/web/src/rooms/runs/handoff-models.ts:245`. It quotes `green_claim_excerpt` and lists both path sets.
- Receipt: pill at `ReceiptCard.tsx:157` plus the banner in the header, fed by the full diff (`:420`) and the code-only diff (`:852`). It only appears after one of those diffs has loaded for the candidate commit. In the Reviews room the diff tab is open by default; on Inbox cards you must open the diff or the code-only filter first.
- Runs: one diff read per selected run once it stops running, at `apps/web/src/rooms/runs/RunsRoom.tsx:681`, with pill and banner at `:706`. The veteran pack shows it at `TimeTravelAndHandoffPane.tsx:422`.
- I did not attach divergence to the merge receipt in `sigd`. That would be a Rust wire change I could not compile, so the diff route remains the only source.

**3. Repair Checks and Calibrate Policy**
- Both buttons open Settings → Workflows with the program selected and parameters filled; they do not spend on click. The runner adopts the draft at `WorkflowsPane.tsx:670` and shows where it came from (`:808`). Draft builders are in `apps/web/src/runtime/promote-policy.ts:83` and `:110`.
- Repair Checks: `ReceiptCard.tsx:160` (failed verification, failed interaction, or a red check receipt) and `RunsRoom.tsx:709` (failed or timed-out run, or a red receipt at its head). It passes repo, commit, a toolchain guessed from changed paths, the failure text, target branch, thread and task. Failure text comes from `apps/web/src/rooms/reviews/reviews-model.ts:94` and `handoff-models.ts:262`.
- Calibrate Policy appears in three places:
  - on a receipt diagnostic that names a `SIG-*` rule or code-policy (`ReceiptCard.tsx`, header);
  - beside the review signals at `ReceiptCard.tsx:948`, carrying your per-rule dismissal counts as `dismissalsByRule`;
  - on a policy BLOCK verdict at `WorkflowsPane.tsx:931`.
- Input rows added so the typed form can show the prefilled values:
  - Repair: `goalContext`, `targetBranch`, `taskId` in `crates/sig-programs/programs/compiler-and-proof-repair.ts:135`.
  - Calibrate: `dismissalsByRule` in `crates/sig-programs/programs/calibrate-code-policy.ts:139`.
  - SDK copies of both at `packages/sdk/src/program-meta.ts:358` and `:377`, which also gain the `autoEnqueue` row they were missing.

## Twins / deadwood deleted

- **`sig:promote-steer` window event.** The Loom room both set the pending draft and dispatched a custom event carrying the same payload, and the Workflows pane listened for both. The event dispatch (`apps/web/src/rooms/loom/LoomRoom.tsx:870`, about −17 lines), its listener, and a cast that re-declared fields the draft already had are gone (WorkflowsPane +80 / −34 overall). Zero references remain.
- **Program-slug fallback in `promoteToStandingPolicy`.** It fell back to `code-policy` or any policy program, but the only caller overrode the choice immediately. It now selects `promote-steer-to-policy` directly (`promote-policy.ts`, +109 / −23 with the new launch helpers).

## Not done

- **Mission 4 audit.** I read the navigation history sync, keep-alive scroll and diff key handling and found nothing beyond the one fix above; those files already carry peer hardening. I did not look at `SpecEditorPane` (Compare / `@oracle`), `InspectorDrawer` beyond locating the steer input, split-diff selection copy, or the preview iframe.
- **Deadwood sweep.** Not attempted beyond the two deletions above; the knip lane was already running a repo-wide sweep.
- **`apps/site`.** Untouched.

New test: `apps/web/test/unit/promote-and-divergence.test.ts` (145 lines).
