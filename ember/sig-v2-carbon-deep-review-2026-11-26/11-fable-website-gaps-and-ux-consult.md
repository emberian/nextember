# Claude Fable 5.2 Critique: Website Gaps, UX Craft, Product Flows & 120Hz Physics

**Scope and method.** Read-only inspection of `apps/web/src`, `apps/site/src`, `packages/sdk/src` at `aae1758b`, all four cells of `/tmp/persvati-wave3-summary.json`, and soak report 10. Two research queries were used, both for Chromium bug confirmations. Anything I could not verify in code or telemetry is marked **(inference)**. I did not read `MoldableSpecView.tsx`, `TimeTravelAndHandoffPane.tsx` or `ScopesView.tsx` beyond their labels and headings, and I did not audit individual marketing claims on the site.

---

## 0. Read the telemetry honestly first

The soak is weaker evidence than its headline table suggests. Four problems change what the percentiles mean.

**0.1 The cells did not run the same workload.** `workloadExecuted.browserActions`:

| Cell | roomSwitches | loomInteractions | omnibarSearches | nonFatalActionErrors |
|---|---:|---:|---:|---:|
| chromium-default | 324 | 73 | 72 | 0 |
| chromium-a11y | 94 | **0** | 31 | 47 |
| firefox-default | 128 | 10 | 34 | 28 |
| firefox-a11y | 63 | **0** | 23 | 45 |

Both a11y cells executed zero Loom interactions. Every `loom:narrow-type-spec` frame in those cells is the room switch into Loom, not narrow typing or spec typing. The a11y cells are worse while doing 20–30% of the work, so the true gap is larger than the table shows.

The errors are probably a product bug as well as a harness one **(inference)**. Loom gates its content behind a five-step vsync ladder (`LoomRoom.tsx:1150-1166`), with `composerReady={stage() >= 3}` and `SpecEditorPane` at `stage() >= 4` (`:1178-1193`). Test ids exist only while the room is active (`tid()` pattern). When each stage costs a ~1 s frame, the composer does not exist for seconds after the room appears. A human who clicks Loom and starts typing hits the same hole.

**0.2 The "55,033 ms of Blink AX" double-counts and spans two processes.** `RenderFrameHostImpl::HandleAXEvents` (16,729 ms) and `BrowserAccessibilityManager::OnAccessibilityEvents` (16,628 ms) are the same work nested. Their individual slices match pairwise (636.62/636.45, 590.15/589.96). They run on the browser UI thread, not `CrRendererMain`. Renderer-side AX is about 19–21 s (`ProcessDeferredUpdatesLifecycleStage` 10.9 s + `SerializeLifecycleStage` 8.06 s, plus `SendPendingAccessibilityEvents` 2.48 s which may overlap). Browser-side is about 16.7 s. That is still roughly 22% of the renderer main thread, but the fix differs by process. Renderer cost scales with dirty AX subtree size; browser cost scales with serialized node count.

**0.3 `js: 70,776 ms` is not self-time.** Long tasks total 103,008 ms across four workers, about 25.7 s per worker. Worker 0 cannot have 70.8 s of exclusive JS inside 25.7 s of long tasks unless nested slices are summed. `gcMajor: 26,079` includes background marking threads, as the soak doc admits. The main-thread facts that hold are four `MajorGC` pauses of 181–211 ms and a 166 MiB heap.

**0.4 There is no noise floor.** In `chromium-default`, `renderTurnMs.p50 = 2.36` but `rafDeltaMs.p50 = 10.05`. The median frame is over budget while the app does 2.4 ms of work. Four browser processes share one Radeon 890M through headless Weston and the compositor is not delivering steady 8.33 ms BeginFrames. `inpMs.overVsync1_5xCount == count` in every cell, which means only events of 16 ms or more are sampled. Without a blank-page calibration cell under the same contention, "p95 ≤ 8.33 ms" cannot be falsified.

**0.5 Live traffic is small.** `streamFramesDecodedInPages` is 7,104–8,561 across four pages in 90 s, about 20–24 frames per second per page. Even at 1 ms of fold and fanout per frame that is under 2.2 s per page. Store folding is not what fails the bar. The failures are interaction-driven: mounting, detaching and restyling large trees.

---

## 1. Why p95/p99/Max fail, and what fixes them

### 1.1 The room-switch spike (495 ms Chrome, 3.0–4.3 s Firefox)

**What the code does.** `KeepAliveStage` stacks two parking mechanisms and the expensive one wins.

1. `spine.css:10-32` parks an inactive room with `display: block` plus `content-visibility: hidden`. The comment says this is so Blink "retains cached LayoutObjects … instead of rebuilding them on room switches".
2. `WorkspaceShell.tsx:119-126` then removes the whole room from the document: `detachedFrag.appendChild(bodyEl)` at `:122`. A disconnected subtree has no LayoutObjects or frames. The CSS mechanism is dead code for every room without an iframe (`subtreeHasLiveIframe`, `:121`).

On leaving Reviews, in order:

- The JSX binding `aria-hidden={isActive() ? undefined : 'true'}` (`:161`) is a render effect. It runs before the user effect at `:141`, so `aria-hidden` flips on a host that still holds about 105k connected elements.
- `syncAttachment(false)` removes all 105k elements synchronously (`:122`), then sets `hidden` and `inert` on an empty host (`:124-125`).
- `parkDetachedBodies` runs in a microtask afterwards (`VirtualizedDiffViewer.tsx:796`). It bails unless the window is already disconnected (`:762`). Parking is therefore structurally after the full-tree removal. It only helps re-entry, which is exactly what the soak doc observed.
- In the same Solid batch the incoming room's `syncAttachment(true)` appends its body (`:110`). Teardown and build land in one task.

**The telemetry matches.** In Firefox the worst frames have `renderTurnMs` of 26–66 ms against `deltaMs` of 2.1–3.05 s, and the pointer events have `procMs` of 0.2–0.66 ms. The time is in engine teardown, not app JS. In Chrome the worst LoAF is `spine-CTUA5WYu.js:tr (424.1ms)`, an `EventDispatch` of 424 ms. That is the nav click running `setSurface`, the effects, and the removal.

**Why Gecko is 6–9× worse (inference).** Blink skips style and layout-tree building inside a locked `content-visibility: auto` subtree, so never-scrolled chunks have little to tear down. Gecko computes style and constructs frames for skipped content and only skips reflow and paint. Removing the body in Gecko destroys the frame subtree, clears Servo element data and unbinds about 250k nodes. I did not confirm this in Gecko source. It fits the 3 s figure and the fact that `firefox-default` (no a11y) is already at 3,054 ms.

**Candidate mechanisms at engine level.**

| Mechanism | Blink | Gecko | Traps |
|---|---|---|---|
| **Detach to fragment** (current) | `RemovedFrom` per node, layout detach, synchronous `AXObjectCacheImpl::Remove` per node; re-entry is `InsertedInto` plus full restyle of everything not locked | `UnbindFromTree`, frame destruction, style-data clear, `DocAccessible` removal | Cost is linear in connected nodes at the click. Only upside is zero invalidation cost while away. Scroll offsets are lost, which is why `keepalive-scroll.ts` exists. |
| **`display: none`** | Layout tree destroyed, DOM kept | Frames destroyed | About 70% of the detach cost, same scroll loss, same rebuild. No gain. |
| **`content-visibility: hidden` only** | `DisplayLockContext` locks; layout objects and scroll offsets retained; excluded from find, focus, hit-testing and AX | Frames retained, reflow skipped | Flip cost is small only if nothing else flips with it. See below. |
| **Sub-document (iframe) per room** | Separate style and AX trees; modal inertness stops at the document boundary | Same | Same main thread. Solid context, keymap, selection and focus all break at the boundary. Rejected. |
| **Fewer nodes** | — | — | The only option that also fixes AX, GC, theme toggles and the omnibar. See 1.3. |

Traps for `content-visibility: hidden`:

- **`inert` and `aria-hidden` must not flip with it.** Inertness is an inherited computed-style bit in Blink, and Chromium issue 517591953 describes it inheriting through computed styles. Flipping `inert` on a 105k-node host invalidates that subtree's style. `aria-hidden` on the host dirties the AX subtree. A locked subtree is already unfocusable, unhittable and out of the AX tree, so both attributes add cost and no safety. The current code flips `hidden`, `inert`, `aria-hidden`, `data-surface-theme` and attachment together.
- **Unlock pays deferred debt.** Style invalidations that accumulate while locked resolve on re-entry. Rooms must stop mutating DOM while inactive. `RoomActivity` and `useRoomActive` gating already does most of this.
- **A11y lock cost is still proportional.** When the lock engages, Blink drops that room's AX subtree. With 77k AX nodes that is a long task whatever the mechanism. Hiding does not make a large tree cheap to hide.
- **Whether Gecko reframes on a `content-visibility` change must be measured.** I did not verify it.

**Recommended architecture: lock first, trim later, one primitive.**

```tsx
// spine/KeepAlive.tsx — replaces WorkspaceShell.tsx:94-171 AND RunsRoom.tsx:1324-1389
function setParked(host: HTMLElement, parked: boolean) {
  host.toggleAttribute('data-parked', parked);   // CSS: [data-parked]{content-visibility:hidden}
}                                                // no hidden, no inert, no aria-hidden, no reparenting
createEffect(() => {
  const active = isActive();
  if (active) { setParked(host, false); restoreSubtreeScrolls(saved); }
  else {
    saved = snapshotSubtreeScrolls(host, body, liveScrolls);   // already layout-free
    setParked(host, true);                                     // O(1) DOM write
    scheduler.requestSteppedJob(deadline => trimParked(body, deadline)); // idle, sliced
  }
});
```

`trimParked` asks each heavy child (diff, stream console) to evict offscreen bodies in slices against a deadline. Removal inside a locked subtree forces no layout. This replaces `parkDetachedBodies`' "only after disconnect" precondition. The leave click becomes one attribute write. The duplicated keep-alive in `RunsRoom.tsx:1324-1389` is a near line-for-line copy of `WorkspaceShell.tsx:94-171` and should be deleted in favour of the primitive.

With today's 105k-node diff this turns a 0.4–4.3 s freeze into a bounded lock. It becomes cheap in all four cells only after 1.3.

### 1.2 Omnibar: 1,535–1,795 ms frames and 1,444 ms keydown `procMs` in firefox-a11y

`ModalDialog` calls `dialog.showModal()` (`primitives.tsx:216-217`). A modal dialog makes the rest of the document inert, and both engines implement that as a whole-document style recalc. Chromium issue 40237638 says "with `.showModal()`, the entire `#document` gets recalculated". Issue 517591953 says `InertSubtreesChanged()` marks the document root for style recalc.

The harness opens the omnibar over Reviews with 71–73k elements connected, so every open and close restyles them. Under Gecko with a11y, every accessible changes state too.

The 1,444 ms keydown is the Enter path at `OmnibarAndHeader.tsx:874`: `chrome.closeOmnibar(); it.execute()`. The `<Show when={chrome.omnibarOpen()}>` at `:863` unmounts an open modal dialog, which un-inerts the document. `execute()` may then switch rooms and trigger the 1.1 detach. All of it is synchronous in one handler.

There is also a focus bug in that path. `closeOmnibar` schedules `trigger.focus()` after layout (`omnibar.ts:177-185`). If `execute()` navigated away, the trigger sits in a parked or detached room, `focus()` is a no-op and focus falls to `<body>`. A screen-reader user lands at the top of the document after every omnibar jump.

**Fix.** `ModalDialog` already implements its own Tab wrap and Escape (`primitives.tsx:185-197`). The only things `showModal` adds are the top layer, the backdrop and document inertness.

- Use `popover="manual"` for the top layer, with `role="dialog" aria-modal="true"`.
- Use a fixed scrim sibling to intercept pointer events.
- Keep the existing key bindings for the focus trap.
- Keep the dialog mounted and toggle it.
- After `execute()`, move focus to the destination room's heading or `#main-work` instead of the stale trigger.

Reserve true `showModal()` for the passkey sign-off dialog, where inertness is a security property. The tradeoff is that `aria-modal` relies on AT support rather than engine-enforced inertness, which is acceptable for a command palette.

### 1.3 77,541 AXNodes and why `aria-hidden` windowing did not help the renderer

The windowing at `VirtualizedDiffViewer.tsx:523-544` did cut what crosses the process boundary. AT-SPI events fell from 18,327 to 1,763. It did not cut the renderer's AX population, for three reasons.

1. **`aria-hidden` marks nodes ignored; it does not stop AXObjects being created (inference from Blink's design).** Chromium commit 6f70a08 ("Stop serializing unincluded nodes") is explicit that ignored, unincluded nodes exist in the cache and are merely excluded from serialization. The harness count of 77,541, up from 1,796 initially, almost certainly comes from a full-tree CDP read that includes ignored nodes. About 105k elements minus pruned generics gives roughly 77k.
2. **`content-visibility: auto` keeps skipped content in the AX tree by specification.** Blink builds AX objects for locked chunks, and to do so it needs computed style for nodes it would otherwise skip. That is my explanation **(inference)** for style time rising from 6,218 ms sighted to 19,934 ms with a11y, while layout fell (4,916 → 2,304 ms) and frame count halved.
3. **Flips cost more than the steady state.** Each `aria-hidden` toggle at `:538/:541` during scroll invalidates a 64-row subtree and forces Blink to re-serialize the newly included side, which lands in `SerializeLifecycleStage`. Other sources of dirty roots:
   - `pumpSlices` attaches one file body per frame (`:733-742`).
   - Each room re-entry appends a whole body and toggles the host's `aria-hidden` (`WorkspaceShell.tsx:110,161`).
   - `refreshRetainedRowReview` loops over every row on any review change (`:805-809`).
   - Each theme toggle rewrites `data-surface-theme` on a 105k-node root (`WorkspaceShell.tsx:158`). There were 24–73 toggles per cell.

One a11y finding is not explained by the diff. In `chromium-a11y` the worst LoAFs are 730–970 ms in `spine-*.js:tr` on `runs:tasks-dag-scopes`, `runs:swimlane-pty` and `inspector:hop-inbox`, with only 840–1,100 elements in the document. Every nav click costs about 0.9 s once a11y is on, regardless of room size. The summary JSON has no stack attribution. The common factor is the per-switch detach, attach and three-attribute flip, with Blink's synchronous AX removal on node removal. Add `performance.measure` marks around `syncAttachment`, the `aria-hidden` binding and `appendChild` before trusting any fix here.

**The structural fix is fewer nodes: text-run chunks.** The contract is native find, native selection, single-side copy and retained scrollback. None of that needs an element per row. It needs text nodes in document order. Today a split row is a row div, two cells, code spans and text, and 21,000 rows give 96–105k elements. Replace each 64-row chunk with:

```html
<div class="sig-vd-hunk-chunk" role="group" aria-label="src/foo.rs lines 120–183" style="--chunk-rows:64">
  <pre class="sig-vd-col" data-side="old">…64 lines joined by \n, ONE text node…</pre>
  <pre class="sig-vd-col" data-side="new">…ONE text node…</pre>
  <pre class="sig-vd-nums" aria-hidden="true">…gutter numbers, user-select:none…</pre>
</div>
```

- **Line backgrounds** for add and delete: one `linear-gradient` per column with stops from the row model, or `::highlight()` ranges.
- **Intraline marks and syntax colour**: CSS Custom Highlight ranges. The viewer already has `highlightScope` and `ensureRetainedRowHighlights` (`:847-851`), and the code view already branches on `SUPPORTS_CSS_HIGHLIGHTS` (`VirtualizedCodeView.tsx:83`).
- **Hit-testing** for the roving add-comment button and active line: `row = chunk.startRow + floor((y − chunkTop) / 22)`. The active-line model is already a JS index, not DOM focus.
- **Anchor badges and inline comment slots** stay real elements between chunks. Split a chunk at an anchored row, as the code already splits at hunks (`:631`).

Result: 21,000 rows become about 330 chunks × 4 elements plus about 660 text nodes, roughly 2,000 nodes instead of 105,000. Consequences:

- AX drops to low thousands with no `aria-hidden` windowing; delete `syncHunkChunkAxWindow`.
- A room lock or unlock touches 2k nodes.
- A theme toggle restyles 2k elements.
- Columns are separate blocks, so selection is single-sided by construction. The `data-select-side` lock (`diff-workbench.css:107-118`) can go.
- `nextRowNodes = new Array(m.rowCount)` (`:554`) and the per-row WeakMap caches disappear, which removes most of the old-space population behind the 180–211 ms `MajorGC` pauses.

The cost is the per-line `data-a11y` alt text ("Added line N", `diff-workbench.css:139-142`). Replace it with a chunk-level label and a polite announcement of the active line's kind and number, which is how screen-reader users navigate this viewer anyway.

Apply the same primitive to `VirtualizedCodeView` (1.5) and to the stream console's sealed 256-line chunks.

### 1.4 JS and GC: atomic work behind fictional budgets

The scheduler advertises sub-millisecond quanta (`frame-scheduler.ts:22-24`: `FRAME_QUANTUM_MS = 1.15`, `STEP_QUANTUM_MS = 0.50`). `renderTurnMs.p95` is 60 ms in the best cell. Three causes.

**(a) Jobs are opaque and non-preemptible.** `job()` at `frame-scheduler.ts:326/:351` runs to completion. The deadline is only checked between jobs.

**(b) The biggest jobs bypass the scheduler.** There are at least three independent rAF queues:

- `FrameScheduler` itself.
- `scheduleNextVsync` from `motion-guard`, used by `pumpSlices` (`VirtualizedDiffViewer.tsx:746,755,777`), the Loom stage ladder (`LoomRoom.tsx:1158`) and theme deferral (`WorkspaceShell.tsx:150`).
- Raw `requestAnimationFrame` (`WorkspaceShell.tsx:116`, `VirtualizedDiffViewer.tsx:965`, `VirtualizedCodeView.tsx:131`).

They do not share `frameSpent`.

**(c) The "0.8 ms" hydrate budget is checked after the atomic unit.** `pumpSlices` tests `performance.now() - t0 >= SLICED_HYDRATE_BUDGET_MS` at `:741`, after `attachFileBody(f)` has built a whole file. A file averages 350 rows (21,000 / 60) with seven-plus `createElement` calls per row plus lexing. That is the `index-*.js:FrameRequestCallback (232ms)` LoAF on `reviews:20k-split-diff`. The budget would have to live inside `buildFileBodyOnce`'s row loop (`:629-647`). With text-run chunks a file body is about six elements and one string join, so the problem goes away instead of being sliced.

The Loom ladder has the same flaw. `setStage(next)` (`LoomRoom.tsx:1161`) mounts all of `Discussion`, or `WishStatusAndActionsBar` plus the 1,112-line `SpecEditorPane`, as one synchronous render inside one rAF. That matches the 265–326 ms `FrameRequestCallback` LoAFs on `loom:narrow-type-spec` at about 3.3k elements. Staging spreads five atomic mounts over five frames, each of which can miss the budget. With a11y on, each inserted subtree costs more, which gives the 1 s frames and the missing composer from 0.1.

**(d) Narrow typing has no debounce.** `onInput={e => nav.setNarrowQuery(...)}` (`LoomRoom.tsx:411`) drives `createSigResource(... ops.narrowTopics(q))` (`:212-213`). `createSigResource` starts a job on every key change (`effect-solid.ts:246-258`). It also drives a worker narrow request (`:249`). Each response rebuilds `topics`, `grouped`, a fresh `Map` in `summary` (`:284`) and `railRows`. The omnibar debounces its remote search by 100 ms (`OmnibarAndHeader.tsx:515`); the narrow bar does not.

**(e) The `runs:swimlane-pty` 293.5 ms frame at 765 elements** is `index-*.js:FrameRequestCallback (287.9ms)`. I cannot attribute it from the summary. The candidates running in rAF there are:

- the swimlane canvas drawer (`RunsRoom.tsx:96,126`);
- `StreamFrameBatcher.publish` through `scheduler.requestJob` (`:949`), backfilling and ANSI-parsing about 656 rows on run selection;
- the first mount of a Runs view panel.

This needs user-timing marks.

**(f) The dual store is real but second-order.** Every event is materialized three times and folded twice:

- The ingest worker decodes frames to objects, encodes them for compute (`live-ingest-host.ts:270-281`) and encodes them again for the main thread (`:334`).
- The main thread decodes back to objects (`live-ingest-port.ts:431,601-604`). Its coalescer allocates spread copies (`:489,:529`) and a snapshot object per `run_upserted` (`:476`).
- `applyEventsBatch` re-validates every event (`store.ts:264-266`), allocates two Sets and an array per batch (`:268-271`), and spreads `workspace` (`:302`).
- The compute worker folds the same stream into its own projector.

The main-thread `NormalizedWorkspaceStore` survives only because components read it synchronously. Examples are `proj.store.turnsByRun.get(id)?.at(-1)` inside a per-lane memo (`RunsRoom.tsx:298`), `getPlanGovernance` and `checkPlanRatifyGate` (`SpecEditorPane.tsx:332,342`), and `proj.store.patchsetRevisions` (`ReviewsRoom.tsx:206`).

The target is one fold, in the compute worker. The main thread keeps only observed entity cells plus aggregates, fed by per-frame coalesced patches. `createSubscribedWorkerSlice` (`worker-bridge.ts:1444-1540`) and `EntityCellTable.observed()` are most of the machinery already. At about 20 frames per second per page this is P1 hygiene, not a 120 Hz fix.

### 1.5 Remaining virtualization, find, copy and eager-DOM islands

| Surface | Problem | Fix |
|---|---|---|
| `VirtualizedCodeView.tsx:66-87,100` | A recycled window of `<button>` per line. Find stops at the window edge. No multi-line selection or copy. Every line is an AX button. | Text-run chunk primitive with a delegated click that computes the line from y. |
| `SlotList` (`primitives.tsx:981+`) in the topic rail (`LoomRoom.tsx:456`, height 280), review queue (`ReviewsRoom.tsx:271`, ≤336 px), channels, omnibar, presence | Recycled slots, so find cannot locate a topic or candidate. Heights are hard-coded, so a 1200 px display shows seven topics. | Render retained rows with `content-visibility: auto` up to about 2k items and let the pane flex to the viewport. Keep `SlotList` for the omnibar only. |
| `DiffFileRail.tsx:92-162` | Virtualizes a 60-item list. A clickable `<span onClick>` sits inside a `<button>` (`:125-136`); the keyboard path is the `r` key only. | Plain list; make "reviewed" a sibling checkbox. |
| Firefox `@supports not (-moz-appearance: none)` (`stream-console.css:14-19`, `workspace-components.css:187,254`) | Firefox loses `content-visibility: auto` on stream chunks, messages and turn cards to dodge the Gecko copy omission, so it lays out whole transcripts. | Keep `auto` in Gecko. On `selectionchange` with a non-collapsed range, set `content-visibility: visible` on chunks where `range.intersectsNode(chunk)` and clear it on collapse. Bounded and model-free. |
| Swimlane (`RunsRoom.tsx:272,285`) | `<canvas aria-hidden>` plus windowed label buttons. Lane timing has no text alternative and titles are not findable. | A visually hidden summary table or `role="img"` with a description per visible lane. |
| Silent truncation: `changes().slice(0, 512)` (`SpecEditorPane.tsx:293`), chips and commands at 16 (`LoomRoom.tsx:137,413`), snapshots at 16 (`:1040`), dissents at 32 (`SpecEditorPane.tsx:495`), uptake at 64 (`:512`), warnings at 24 (`TasksView.tsx:888`) | Data past the cap vanishes with no indicator. A spec diff cut at 512 parts is a correctness bug in a governance UI. | Use `ShowMore` (it exists; `TasksView.tsx:14` imports it) or show "N more". Never slice silently. |
| `refreshRetainedRowReview` (`VirtualizedDiffViewer.tsx:805-809`) | O(all rows) on any anchor or review change. | Index anchors by chunk and refresh only affected chunks. |

---

## 2. Product flows, IA and UX craft in `apps/web`

### 2.1 The core loop is assembled from forms and has no spine

The intended path is Brief → Spec/Wish → Spike/Run → Preview → Diff/Review → Merge → Export. In source it is a set of disconnected launch forms and status bars.

**Six ways to start work, each with different fields:**

- "Prepare Scoped Workspace Sprint" (`SessionAndSignIn.tsx:240-248`)
- "Launch work" (`RunsRoom.tsx:809-826`)
- the spike launcher in the spec pane (`SpecEditorPane.tsx:1034-1050`)
- "New scoped task" plus a `/task` input (`TasksView.tsx:147-166`)
- Inbox "Quick Dispatch" (`InboxRoom.tsx:422-423`)
- the omnibar's `task <title>` (`OmnibarAndHeader.tsx:476-483`)

The Runs launcher and the spec spike launcher even share the test id `spike-launcher-budget` (`RunsRoom.tsx:826`, `SpecEditorPane.tsx:1050`). There should be one "Start work" composer with progressive disclosure, invoked from everywhere.

**The brief handoff dead-ends.**

- "Post as Loom Handoff →" creates a chat thread of kind `handoff`, titled from the first 65 characters (`WorkspaceShell.tsx:380-400`). It does not create a spec, wish, task or run. The user has to work out that the next step is the spec pane below the transcript.
- "Edit in Loom Composer" (`:627-640`) switches rooms and focuses `thread-reply-input`. It never writes the brief into that composer. The text stays in the banner and the user is focused in whatever thread was selected.
- The third button shows a query string in its label: "Open Brief in Demo Sandbox (?demo=1) →" (`:643`).

**Wish has no home.** `rooms/wishes/` holds only `WishAndScarControls.tsx`. The Wish is the outcome object that ties spec, run, merge and holdout verification together. It appears as a `WishStatusAndActionsBar` pasted into Loom (`LoomRoom.tsx:1181`) and Reviews (`ReviewsRoom.tsx:252`). I found no list of wishes and no Inbox surfacing of "merged · unverified outcome". The state labels read like internal jargon: "✗ Refuted by Holdout Witness", "○ Retired (Penalty-Free)" (`WishAndScarControls.tsx:26-31`).

**Preview is three levels down.** The live preview sits at Runs → Scopes → "Previews" tab (`ScopesView.tsx:532-535`), behind a "Register live preview" form asking for a run and a "Loopback port" (`:466-493`). A second preview comparison lives in the spec pane (`SpecEditorPane.tsx:731-803`). For a product whose loop has "Preview" between "Run" and "Review", it should be a first-class pane on the run and on the review candidate.

**Export is duplicated.** "Export to local upstream" and a "Verified export" section exist in both the receipt (`ReceiptCard.tsx:1271,1300`) and Settings (`SettingsPanes.tsx:571,580`).

### 2.2 Reviews: the diff is viewed through a porthole

`ReviewsRoom.tsx:244-289` stacks, in one vertical scroller:

1. the title and an instruction subtitle ("Choose a candidate with J or K…");
2. blocking questions at 160 px each;
3. `QueueRunner`;
4. the Wish bar;
5. a split with the queue (capped at 336 px) beside `CandidateDetail`;
6. `ScopeCollisions`;
7. `TerritoryMapPanel`.

Inside `CandidateDetail` the diff is one tab of four, in a card, with `.sig-vd-scroll` fixed at `height: var(--sig-vd-max-h, 560px)` (`diff-workbench.css:72`). That is about 25 rows of a 21,000-row diff, with three nested scrollers (the room host at `spine.css:52-60`, the main stage, and the diff). A review workbench should be a full-height three-pane layout with the queue, file rail and diff each owning their own scroll. Collisions and territory belong in a side tab.

Other points in the room:

- **ID strings as labels.** The queue item falls back to `formatShortId(entry_id, 18) → target_branch` (`:232`). The card's `aria-label` is `Review ${id()}` and the tab strip's is `Review sections for ${id()}` (`:73,:82`), so a screen reader reads a hash as the name of the main region.
- **The Conflicts tab** prints `conflict_files.join(', ')` as a paragraph (`:32`).
- **Approval ceremony is inconsistent.** The receipt has blind-first observation ("Record cold logic / security observations before revealing intent…", `ReceiptCard.tsx:246`), an approval note (`:488`) and passkey sign-off. The omnibar approves with a canned note, `ops.approveMerge(entryId, 'Approved via omnibar')` (`OmnibarAndHeader.tsx:461`). Inbox has its own "Approve merge" (`InboxRoom.tsx:296`). Either the ceremony matters or it does not. I did not check what the server enforces.
- **Naming.** One room uses "Reviews & Merges", "merge candidates", "MERGE QUEUE" (footer, `WorkspaceShell.tsx:259`), "Run merge queue", "Speculative Batch Train & Bisection", "receipt" and "entry". The internal surface id is `merge` and the nav label is "Reviews".

### 2.3 Terminology and navigation drift

- **Chords** come from old names: Loom is `g t` (threads), Runs is `g l`, Reviews is `g m` (`WorkspaceShell.tsx:360-364`).
- **Loom** is titled "Loom · Discussions & Specs" (`LoomRoom.tsx:1175`). The inspector's empty state calls it "Open Discussions" and calls Runs "View Agents", under the heading "Agent Details & Steering" (`InspectorDrawer.tsx:919-923`). The rail says "Recent Threads". The narrow bar's test id is `zulip-narrow-bar`.
- **The document title** is "ΣIG · … — Workspace HQ" (`:320`). Nothing in the nav says "HQ".
- **The footer** is a second status system: `⎇ MERGE QUEUE: idle (0 entries)` and `🟢 File scopes clear (0 overlaps)` (`:251,:259`). It reports the zero state with emoji and capitals at all times.
- **Concept load.** Scopes, footprint, territory, "contested territory", "floating worlds", "Seam Sweep", scars, dissent, witness, holdout, probe, capsule, "veteran resume pack", handoff, fork and rewind all appear as headings or action labels with no in-product glossary. The site has a `/glossary`; the app does not link to it.

### 2.4 Admin-form clutter

The UI repeatedly asks the human to type identifiers the system already holds:

- Inspector "Escalate spec / check conflict": free text for the failing check command, a spec citation (`doc:spec_slug §3.2`) and evidence (`InspectorDrawer.tsx:385-397`). The run and its failing check are in context.
- Structured review moves: `obs_check_…`, `crates/sigd/src/lib.rs:42`, `SPEC §4.2 / Doc rev…` (`DissentAndConflictControls.tsx:837-957`).
- Fork: "New run ID (optional)" (`TimeTravelAndHandoffPane.tsx:124`). Resume pack: "Budget (bytes)" (`:411`).
- "Workflow input (JSON)" (`WorkflowsPane.tsx:1327`). "Event sequence" number inputs for historical cuts (`TasksView.tsx:512`, `WorkflowsPane.tsx:957`).
- Scar record and dispose: more than ten free-text fields, with `.sig/programs/code-policy.ts` in a placeholder (`WishAndScarControls.tsx:711-949`).
- Cold sign-in: three forms on one page, including "Bootstrap token (if configured)" with `SIG_BOOTSTRAP_TOKEN` and "Access token `sig_tok_...`" (`SessionAndSignIn.tsx:118-143`).

Each should become a picker over known entities (the failing check, the spec section, the observation) with the raw field under "Advanced".

### 2.5 The inspector duplicates the rooms

The drawer renders `RunSummary`, a steer box, `ContextualViewsSection` and `InspectorWorldsView` (`InspectorDrawer.tsx:927-931`). That is a second run-detail implementation beside the Runs room's own pane.

Steering exists in at least five places:

- the inspector (`:262,:363`);
- three Inbox card types (`InboxRoom.tsx:128,202,305`);
- the omnibar's `steer <msg>`;
- the Runs detail pane;
- the `s` chord.

The column browser builds each option from a 15-property inline style object (`:877-905`). Pick one owner. The inspector should be a peek with "Open in Runs", or the Runs detail should be the inspector docked.

### 2.6 Keyboard, focus and screen reader

- **Omnibar jumps lose focus** (1.2).
- **Room switch** keeps focus on the nav button, which is fine. Jumps from Inbox cards and entity pills do not move focus into the destination.
- **Single-character shortcuts** (`s`, `/`, `r`, `j`, `k`, `l`, `g i`) are registered globally (`WorkspaceShell.tsx:293-316`, `ReviewsRoom.tsx:202-204`, `InboxRoom.tsx:631-638`). WCAG 2.1.4 needs a way to disable or remap them. I did not find one; verify.
- **The assertive live region** is `role="alert"` and `aria-live="assertive"` together (`WorkspaceShell.tsx:691`). This is redundant and announced twice by some AT. Both regions are `aria-atomic`, so a queued message replaces the previous one.
- **The stream console** is `role="log" aria-live="off"` (`LiveStreamConsole.tsx:513-514`). That is correct for performance, but there is then no audible signal that a run produced output unless the coalescer says so.
- **Staged mounts** shift the tab order and landmarks for the first five frames of every first visit to Loom.

### 2.7 Multiplayer and co-steering

Presence exists as a header directory (`OmnibarAndHeader.tsx:804-830`), per-topic counts (`LoomRoom.tsx:354`) and a per-file pill in the diff rail (`DiffFileRail.tsx:140-151`).

The shared artifacts are plain textareas: the spec body at `rows={8}` (`SpecEditorPane.tsx:311`) and the shared plan at `rows={4}` (`:1034-1036`). Reconciliation is after the fact, through a passage-by-passage conflict chooser (`:92-95`) and `state/doc-merge.ts`. I saw no remote carets, no "X is editing" on the spec, no typing indicator in the composer and no indication that someone else is steering the same run. For a product about many humans and agents on one graph, the spec editor is the shallowest surface in the app.

### 2.8 Silent slicing and the brief in the URL

Silent truncation is a trust problem in a governance tool (1.5).

BriefStudio hands off through `/w/<ws>?brief=…` (`apps/site/.../BriefStudio.tsx:10,287`; `apps/web/src/runtime/router.ts:45`). The app drops the parameter after reading it (`WorkspaceRoot.tsx:135,276`), but by then the brief has reached server access logs, browser history and any intermediary. Its own comment says "Nothing is sent anywhere from this page", which the query string contradicts. Use the fragment (`#brief=`) or same-origin `sessionStorage`.

---

## 3. `apps/site`

**3.1 It is a client-rendered SPA for content that should be HTML.** `vite.config.ts` has only `solidPlugin()`, with no prerender or SSR. `index.html` is 43 lines. Marketing pages, docs, essays, pricing and legal pages ship no content without JS. Routes sit behind `<Suspense fallback="Loading page…">` (`App.tsx:185`). Built chunks in `dist/assets`:

- `DocsPage-*.js`: 196 KB, all docs in one chunk
- `HomePage-*.js`: 167 KB
- `technical-deep-dive-*.js`: 86 KB and `supercoordination-*.js`: 63 KB of essay prose as JS strings
- `VersionLogView`: 55 KB

For a public site this is the largest defect. It costs crawlability, link previews, LCP and no-JS reading, in exchange for nothing the content needs.

**3.2 Content is authored as TSX and TS blobs.** Docs are six TSX files totalling about 3,300 lines (`docs-content.tsx` 724, `docs-architecture.tsx` 749, `docs-commands.tsx` 673, `docs-cli-runtime.tsx` 480, `docs-guides.tsx` 419, `docs-common-ground.tsx` 286). Essays and blog posts are `.ts` modules under `site-research/content/`. There is no markdown pipeline, no docs search and no per-page code split. Every prose edit is a code change through `tsc`.

**3.3 Two design systems, two chromes, three CSS delivery modes.**

- **Tokens.** `--sg-` has 449 uses (site-home) and `--sr-` has 484 (research), plus `--b-` (97), `--mn-` (13) and `--sig-` (31).
- **Fonts.** Six families in `package.json`: Crimson Pro, EB Garamond, Fira Code, IBM Plex Mono, Manrope, Space Grotesk. That is two serifs, two monos and two sans. Research loads its own faces in `site-research/ui/frame.tsx:12-14`.
- **Chrome.** `PublicChrome.tsx:143` (565 lines, plus 583 lines of CSS) and `ResearchFrame` (`frame.tsx:56`) each have their own link component (`SiteLink`, `ResearchLink`), anchor handling and not-found page.
- **CSS delivery.** Imported `.css` files (about 5,300 lines across `site.css`, `site-base.css`, `platform.css`, `scaling.css` and five `research*.css`). Template-string CSS in TS (`public-chrome-styles.ts` 583 lines, `pricing-styles.ts` 448) injected at runtime through `<style>{siteStyles(...)}</style>` (`App.tsx:79`), which bypasses Vite's CSS pipeline and re-inserts on each mount. One-off constants such as `STATUS_CSS` (`App.tsx:43-66`).

Moving from the home page to an essay feels like changing sites.

**3.4 Two calculators answer the same question.**

- `ScalingCalculator.tsx` (883 lines, `scaling.css` 506) uses `estimateTeam`, a queueing model.
- `FleetCalculator.tsx` (417 lines, plus `LineChart` 291, `templates` 223 and `research-tools.css` 849) uses `estimateFleet`.

Both import from `public-calculator/model.ts`, so the math is shared. The UI layer is not:

- Each defines its own formatters (`count`/`percent`/`factor` at `ScalingCalculator.tsx:54-99`; `compact`/`formatCount`/`formatPercent` in `FleetCalculator.tsx`).
- Each has its own slider wrapper and styling.
- `/calculator` routes to the pricing page (`router.ts:57`).
- `FleetCalculator` sets `MAX_AGENTS = 8_000_000_000`. A slider that reaches eight billion agents undermines an otherwise careful model.

Ship one calculator with two presets ("team planning" and "fleet hardware") and one visual language.

**3.5 The router is forked.** `apps/site/src/runtime/router.ts` (228 lines) is a diverged copy of `apps/web/src/runtime/router.ts` (223 lines). Both parse `/w/*`, `/demo`, `/login`, `/signup`, `?brief` and `?invite`. Any change to workspace URL grammar must be made twice. Extract the grammar to a shared module.

**3.6 Handoff to the app shows an interstitial.** `WorkspaceHandoff` (`App.tsx:109-129`) only auto-redirects when the app is on a different origin. On the same origin it renders "Continue to your workspace." with a button, to avoid a reload loop if the edge misroutes `/w/*` to the site bundle (`:113-115`). That is a reasonable guard against a deployment bug, but it fixes the wrong layer. The edge must route `/w`, `/demo`, `/login`, `/signup` and `/archive` to the app. In production the site should link to the app with plain `<a>` and never render a workspace route.

**3.7 Site vocabulary does not match the app.** By grep, the site says "merge train" 29 times. The app labels that surface "Reviews", "MERGE QUEUE" and "Run merge queue". I found no site string naming the app's rooms as a set, so the docs describe concepts and CLI rather than the UI a new user will see. I did not audit pricing, capability or compliance claims against `sigd`. That needs a human pass with a checklist generated from the app's actual features.

**3.8 What is good.** The decorative animations (`HeroField.tsx:251,352-366`, `MinionWorld.tsx:313`) gate on visibility, `document.hidden` and reduced motion. Inline style objects number only 37 across the site. Route-level lazy loading exists. The foundations are fine; the gaps are prerendering and one system.

---

## 4. Prioritized action plan

### P0 — 120 Hz physics and flow-breakers

**P0.1 Make the soak falsifiable.** Do this first; it is cheap.

- Add a noise-floor cell: a blank page under the same four-process contention.
- Fail the run if `nonFatalActionErrors > 0` or if action counts differ by more than 10% between cells.
- Report self-time per thread and stop summing nested slices.
- Split renderer AX from browser AX.
- Add `performance.measure` marks around `syncAttachment`, `pumpSlices`, `setStage`, the swimlane draw, `StreamFrameBatcher.publish` and the modal open and close.
- Sample Event Timing with `durationThreshold: 0` on a subset.

*Verify:* all four cells execute the same action counts. Every LoAF over 50 ms has a named user-timing owner.

**P0.2 Replace the keep-alive.** One primitive, lock-only, as in 1.1.

- Delete the `detachedFrag` path in `WorkspaceShell.tsx:99-127` and the copy in `RunsRoom.tsx:1324-1389`.
- Stop flipping `hidden`, `inert` and `aria-hidden` on hosts.
- Move trimming to an idle stepped job.

*Verify:* with the 60-file diff mounted, the nav click's `EventDispatch` is ≤ 4 ms in Chromium and the leave-Reviews frame is ≤ 16 ms in all four cells before P0.3 and ≤ 8.33 ms after. `rafDeltaMs.max` is under 100 ms in Firefox.

**P0.3 Text-run chunk renderer.** One shared primitive for the diff, the code view and sealed stream chunks, as in 1.3.

- Delete `syncHunkChunkAxWindow`, per-row `rowNodes`, the per-cell `::before` gutter, the `data-select-side` lock and the `<button>`-per-line code view.

*Verify:*

- Peak DOM elements ≤ 12k (from 96–105k).
- Final Chromium AX nodes ≤ 6k (from 77,541).
- Renderer AX ≤ 2 s per 90 s (from about 19 s).
- Style time with a11y within 1.3× of sighted (from 3.2×).
- No `MajorGC` slice over 50 ms.
- The retained-scrollback proof still passes in all four cells, including 121-row single-side copy and offscreen `window.find`.

**P0.4 Non-modal omnibar.** Popover plus `aria-modal`, kept mounted, with focus sent to the destination after `execute()` (1.2). Keep `showModal` for passkey sign-off only.

*Verify:* opening and closing the omnibar over Reviews recalculates ≤ 200 elements. The Firefox-a11y omnibar keydown `procMs` is ≤ 8 ms. After an omnibar jump, `document.activeElement` is inside the destination room.

**P0.5 One frame clock with enforced budgets.**

- Route `scheduleNextVsync` and raw rAF through `FrameScheduler`.
- Convert room and pane mounts to stepped jobs that yield between components, replacing the Loom stage ladder (`LoomRoom.tsx:1150-1166`).
- Mount the composer first. Never gate an input behind a later stage.
- Debounce narrow typing at about 80 ms with cancel-previous (`LoomRoom.tsx:212,411`).

*Verify:* `renderTurnMs.p99` ≤ 8 ms sighted and ≤ 12 ms with a11y. `loomInteractions` is equal across cells. The reply input is focusable within one frame of room entry.

**P0.6 Flow-breakers.**

- "Edit in Loom Composer" must carry the brief (`WorkspaceShell.tsx:627-640`).
- Stop putting briefs in query strings.
- Replace every silent `.slice(0, N)` listed in 1.5 with `ShowMore`.

**A realistic bar for the a11y cells.** With an out-of-process AT client, some frames will exceed 8.33 ms when large semantic changes happen. That is inherent in serializing a tree across processes. The target I would defend is: no AX work proportional to total DOM on any interaction, steady-state AX ≤ 1 ms per frame, and p99 ≤ 16.7 ms with AT active. Getting there depends on P0.3's node count, not on hiding nodes.

### P1 — Core loop and IA cohesion

1. **One "Start work" composer** replacing the six launchers in 2.1. *Verify:* one component, one command path, one test id.
2. **Give Wish a home.** Add a Wishes list in Inbox or its own view, with each Wish linking its spec, runs, candidate and holdout result. Remove the duplicated bars from Loom and Reviews. *Verify:* from any Wish, every stage of the loop is one click away.
3. **Rebuild Reviews as a full-height workbench** with queue, file rail and diff, each with its own scroll. Remove the 560 px cap. Move collisions and territory to a side tab. Use human titles and `aria-label`s, never ids. *Verify:* at 1920×1200 the diff shows at least 40 rows, with no nested vertical scrollers.
4. **Promote Preview** to a pane on the run detail and on the review candidate. Delete the "Loopback port" form from the default path.
5. **One approval ceremony.** The omnibar and Inbox "approve" actions open the same flow as the receipt, or are removed.
6. **Inspector is a peek, not a second Runs room.** Give steering one owner.
7. **Naming pass.** Pick one name per concept (Loom, Reviews, Runs). Fix the chords to `g l`, `g r` and `g u` or similar. Rename internal ids `threads` and `merge`. Quiet the footer's zero states. Link the glossary in-app.
8. **Replace ID-typing forms with pickers** (2.4).
9. **Single fold.** The compute worker owns the store and the main thread holds observed cells only (1.4f). Delete the second encode in `live-ingest-host.ts:334` and the main-thread coalescer's spread copies. *Verify:* no `NormalizedWorkspaceStore` instance on the main thread in worker mode. Minor-GC time under 500 ms per 90 s.
10. **Collaboration in the spec editor.** At minimum, "X is editing" presence and a real editor. Ideally remote carets over the existing doc-merge.
11. **Keyboard.** Add a setting to disable or remap single-key shortcuts. Fix the doubled alert region.

### P2 — `apps/site` consolidation and polish

1. **Prerender every public route to static HTML** and hydrate only interactive islands (calculator, BriefStudio, hero animations). *Verify:* `curl` of `/`, `/docs/*` and each essay returns full content. The docs route ships under 30 KB of JS.
2. **Move docs and essays to markdown** with build-time rendering and per-page chunks. Add docs search.
3. **One design system.** Merge the `--sr-` and `--sg-` tokens. Reduce to three font families. Merge `ResearchFrame` into `PublicChrome`. Move the template-string CSS into `.css` files.
4. **One calculator** with presets, shared formatters, and a sane upper bound.
5. **Shared route grammar** between site and app. Remove workspace routes from the site bundle and fix edge routing so the interstitial is never seen.
6. **Vocabulary and claims audit.** Align "merge train" versus "Reviews" and "merge queue". Add a docs page that maps to the UI as it is. Run a human pass on capability and pricing claims.
7. **Optional product feature.** Park rooms with `hidden="until-found"` and handle `beforematch`, so Cmd+F searches across rooms and switches to the match. Measure find cost first.

---

## 5. Summary of what is actually wrong

The retained-scrollback contract was the right decision and the proofs pass. The implementation pays for it with about 105k elements, and every mechanism added since manages that count instead of reducing it: detaching and parking, `aria-hidden` windowing, per-surface theme deferral, staged mounts, one-file-per-frame hydration. Each of those shows up as its own long task in the trace.

Three changes cover most of the failing percentiles:

- render text as text-run chunks, about 2k nodes;
- park rooms with a single lock and no reparenting;
- stop making the whole document inert for a command palette.

On the product side, the app has the features of the loop without its shape. Starting work, steering, approving, previewing and exporting each exist in several places with different ceremony. The two objects that should anchor the experience, the Wish and the Spec, are a duplicated status bar and an eight-row textarea. The site is competent content delivered as a client-rendered SPA, in two visual languages.
