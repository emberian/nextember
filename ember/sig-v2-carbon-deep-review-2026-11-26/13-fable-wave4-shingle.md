# Wave-4 Fable shingle: `apps/web` live Loom, 120Hz seams, Studio/Wishes extraction

**Lane**: `shingle4-fable` (Claude Fable 5.2) · **Tree**: `/Users/ember/sig/sig-v2`, started at `66004959` + in-flight edits; `04807366 active dogfood` landed mid-lane and contains part of this work · **Date**: 2026-11-27

Final state of the gates I ran:

| Gate | Result |
| --- | --- |
| `pnpm --filter @superintelligent/sig-web typecheck` | green (was 14 errors when I joined) |
| `pnpm exec knip` | clean, rc 0 (was 10 unused exports + 7 unused types) |
| Vitest, 18 targeted files (Loom, inline objects, diff workbench, frame budget, keepalive, spine, inbox, router, highlight budget, worker ingest) | 162 tests pass. `sub1ms-frame-budget` missed a 0.05 ms post threshold once (0.07 ms) at machine load average 168, then passed 3/3 alone |
| `vite build` to a private outDir | green |
| New `test/e2e/loom-live-chat.spec.ts` (2 browsers over the shared hub) | passes, 5 runs |
| Loom/discussion/a11y Playwright specs (38 tests) | 29 pass, 2 skipped, **7 fail** (listed under "Still red") |

Not done: I did not audit `apps/site` at all (no prerender, hydration or calculator check). I read `VirtualizedDiffViewer`/`diff-row-dom` for the listed epicycles and invariants by grep and through the unit suite only, not line by line.

## 1. Bugs that would have broken chatting in Loom

1. **The discussion pane was clipped to a ~135px strip.** Loom's inner Discussion/Spec switcher reused the shell's `.sig-keepalive-stage`, which is `contain: strict`. Nested in normal flow it had no definite box, collapsed, and paint containment clipped the whole pane: transcript and composer were blank once the room scrolled, and nothing in them could be clicked. Found from a screenshot after a pill click was "intercepted" by the split pane. Fix: `.sig-keepalive-flow` stage in `spine.css`, used by `LoomRoom`.
2. **A long topic never scrolled; messages were squeezed and clipped.** `.sig-loom-transcript` and `.sig-turn-feed` are column flex boxes with a `max-height`; their cards have paint containment, so their automatic minimum height is 0 and `flex-shrink: 1` shrank every card to fit. Measured: 16 messages, `scrollHeight == clientHeight == 600`. After `flex: none` on the children: `scrollHeight 1988`. The Runs turn feed had the same bug and gets the same fix.
3. **Focus escaped open dialogs.** The `popover="manual"` `ModalDialog` (Omnibar, invite, blame) no longer makes the page inert, so a script `focus()` or a background control took focus while `aria-modal="true"` was up. `hq-spine` nested-dialog test caught it. Fix: one `focusin` listener, attached only while a popover layer is open, returns focus to where it was in the top layer; native `<dialog>` above it is left alone.
4. **LAN copy returned an empty string inside a dialog.** The `execCommand('copy')` fallback parked its textarea on `<body>`; with (3) in place focus went straight back to the dialog. The textarea now lives inside the open layer (`clipboard.ts`). This is the T8 invite-snippet step.
5. **Code view lost focus after the blame card.** Clicking a line's text in the new `<pre>` code view opened the card but never focused the roving line button, so closing the card had nowhere to return focus. `VirtualizedCodeView` now focuses the roving button on click.
6. **Parked rooms failed axe** (`scrollable-region-focusable`): a parked, display-locked room was still `overflow: auto` with nothing focusable in it. Parked panes are now `overflow: hidden`, which keeps their scroll offsets.
7. **Reviews "Open live preview" link rendered `href="true"`.** `<Show when={… && previewHref() && !props.onOpenPreviewTab}>` ended in a boolean. Operands reordered in `ReceiptCard.tsx`.

## 2. Live human×agent Loom polish (`LoomRoom.tsx`, `InlineObjects.tsx`, `workspace-components.css`)

- **Reading is never interrupted.** Follow-the-bottom only when already pinned. Otherwise a pill counts new messages from other people. The pill is now overlaid on the transcript; before, it was a flow row, so its appearance resized the scroller under the reader.
- **Your own send always follows**, including while scrolled up, and is not counted as "new". The "Unread messages" divider no longer appears above your own reply.
- **Late growth stays pinned.** A `ResizeObserver` on the newest message keeps the bottom pinned when an inline diff, run or question card resolves after mount. Nothing touches `scrollTop` while the room is parked; `KeepAlivePane` re-pins `data-pinned` scrollers on return.
- **Enter works on the keystroke.** A plain reply leaves the box at once and every Enter sends, including while earlier replies are in flight (previously Enter was silently ignored while one send was pending). Slash commands and the first message that creates a topic stay one at a time: I measured the race (two Enters with no topic yet lost one message) and closed it.
- **Optimistic echo keyed by `msg_id`.** The reply shows immediately as a dashed "sending…" card; the folded message with the same `msg_id` replaces it. There was no echo before: `pendingOps` was recorded but the transcript never rendered it.
- **No draft loss.** Text that is refused returns to the draft, in front of anything typed since, and the composer output names the failure (the banner only tracks the newest send, so an earlier failure used to vanish). Drafts are cleared only when workspace or principal changes; they were cleared on every session epoch, which also fires on credential rotation.
- **Calmer composer.** The 21 slash-command chips show once the draft starts with `/`. A hint line states `Enter` sends, `Shift+Enter` adds a line. A long `who@workspace:#channel/topic $` prompt wraps instead of squeezing the textarea. Transcript height is sized so newest messages and the reply box fit one screen.
- **Question cards**: an inline decision ballot shows the clicked option at once and clears it on refusal.
- **Topic rail**: narrow refreshes triggered by store changes are coalesced (250 ms) so a burst of agent messages costs one request.
- **Principal switch keeps Spec & Plan**: pane mode resets on workspace change only.

## 3. Contraction finished or corrected

- **Studio/Wishes extraction was half-wired** (broken imports, wrong props). `WorkflowsPane` now has one home in Studio and is gone from Settings sections; `WishStatusAndActionsBar` lost its three-surface prop.
- **140 `tid()` runtime attribute flips removed** in Settings, Workflows and Wishes (static `data-testid`; `useRoomTestId` deleted). `grep '\btid('` in `src` now finds none.
- **Silent truncation removed in Wishes**: the canonical list, the witness list, and the user's typed exclusions and expected substrings were each cut at 8 with no notice. The server has no such limit.
- **Fake deferred mounts**: the last `createDeferredMount` caller is gone (`ReviewsRoom`/`ReceiptCard` were fixed by the peer lane meanwhile).
- **Dead code deleted**: `WorkspaceComputeBridge.searchNow`, `serveLiveIngest`, `serveWorkspaceCompute`, `estimateOmnibarEntryCount`, `narrowThreads`, `formatAge`, `validateDissentResolutionGrounds`, `subtreeHasLiveIframe`; nine exports made file-private.
- `ShowMore` takes a `label` (accessible list name); the Loom time-travel disclosure has a test id.
- Stale tests updated for the redesign: router (`settings/workflows` opens Studio), nested dialogs (popover, not `dialog:modal`), Inbox browser test (no briefing strip or split pane), narrow grammar text, time-travel slider behind its disclosure, program-steps list, `stepTopology` fixture.

## 4. Claims checked that do not hold

- **"0 `NormalizedWorkspaceStore` on `CrRendererMain`" is false.** The main thread still owns and folds `client.store` (`packages/sdk/src/client/live-session.ts:93`), every room reads `proj.store` directly, and `replica.worker` folds a second copy. Sync `readinessNow()`/`collisionsNow()` are unreachable in worker mode (inline fallback only), and Omnibar search always goes to the worker.
- **The Inbox briefing digest is still computed and shipped with no reader.** HEAD removed the strip, but `worker-projection-ops.ts:854` still builds `BriefingDigestModel` on every inbox projection and posts it to the main thread. I left it: deleting it also deletes the model, its tests and 25 CSS rules, and whether the strip returns is a product decision.
- **No "agent touching" badge exists in Loom.** The rail shows presence peers and active runs per topic. I asked `shingle4-astra` for the wire shape of touch fanout and got no answer.

## 5. Still red (7 E2E)

All are in files a peer lane was rewriting during this shingle; I did not change them.

| Spec | Failure |
| --- | --- |
| `loom-a11y-perf` T3 | `land-btn-m_85` not found |
| `loom-a11y-perf` T4 | `steer-input` not found (single Steer owner redesign) |
| `loom-a11y-perf` T6 | `approve-btn-m_87` not found |
| `multiplayer-inline-dogfood` M2 | `merge-state-mrg_guard_1` reads "Approved by Teammate Bob · ready to merge", test wants "Decided" |
| `cite-turn` | `capsule-turn-pill-1` not found |
| `loom-a11y-perf` T7, `multiplayer-inline-dogfood` "spec editor diffs…" | `ratify-plan-btn` not found after a principal switch. Both passed before a peer changed the Loom switcher at 16:17 to unmount the Spec pane when inactive. My workspace-only mode reset removed the bounce to Discussion but not this |

Also open: `shingle4-astra` reported a lint hit on a literal at `loom-live-chat.spec.ts:112` without naming the token or rule; I asked and had no reply.

## 6. Receipts

Logs are in `/tmp/shingle4-fable/`: `tc-final.log`, `knip-final.log`, `vitest-final.log`, `pw-final.log`, `pw-final2.log`, `pw-repeat.log`, plus `loom-probe.png` (blank pane before fix 1) and `loom-probe2.png` (after). E2E ran against a private build and preview on port 4391, stopped by PID file.
