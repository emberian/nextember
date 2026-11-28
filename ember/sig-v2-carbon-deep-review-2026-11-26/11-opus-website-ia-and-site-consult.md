# Claude Opus 5.5 Critique: Website Information Architecture, Public Site, Product Gaps & 120Hz Physics

**Scope:** `apps/web/src`, `apps/site/src`, `packages/sdk/src` at `HEAD = aae1758b`; telemetry `/tmp/persvati-wave3-summary.json` (4 cells × 90 s × 4 workers @ 120 Hz); soak report `10-persvati-120hz-4cell-post-refactor-soak.md`. Everything here was read-only. I made no edits and ran no builds.

---

## 0. Bottom line

The soak report treats the remaining tail as a residual of an otherwise sound design. The code and the raw numbers say something else. The tail comes from one architectural decision: **"retained scrollback" is defined as "every diff row is a live element in the document."** Nearly every spike follows from that, either directly or through the machinery built to make it survivable:

1. **Room leave.** About 105k elements (~250k CDP nodes) leave the rendered document synchronously inside a click handler.
2. **Room re-entry.** All 58 parked bodies are pumped back into the document over the next ~60 frames. That guarantees the next leave pays the full price again.
3. **Accessibility.** Every scroll flips `aria-hidden` on 64-row chunks, and each flip is a subtree insert or delete in the serialized AX tree.
4. **Firefox copy.** `content-visibility: auto` breaks native copy there, so the CSS now sniffs the engine, which makes Firefox lay out every Loom message and turn card.

On top of this sit three independent main-thread problems that would keep p95 well above 8.33 ms even with a small Reviews room:

- the event fold is done twice, once on the main thread and once in the compute worker;
- several "offloaded" values fall back to synchronous full-store computation;
- about 833 `tid()` test-id bindings re-evaluate on every room switch.

The fix is not a better engine trick. Change the contract:

- **Text stays resident and findable. Row elements are bounded.** Unvisited diff files become one `hidden="until-found"` element holding one text node. Hydrated rows live in an LRU-bounded window and use one element per row.
- **One fold, in the worker.** The main thread receives entity patches, not events.

Section 1 shows the mechanics, section 4 gives the ranked plan, and sections 2 and 3 cover the product and site gaps the performance work has been hiding.

---

## 1. Why p95/p99/max still fail 120 Hz, and what fixes it

### 1.0 First, what the telemetry can and cannot tell you

Several properties of `/tmp/persvati-wave3-summary.json` change how its numbers should be read.

- **The "loom:narrow-type-spec" spikes are not Loom typing.**
  - In `chromium-a11y` and `firefox-a11y`, `workloadExecuted.browserActions.loomInteractions` is **0**. In `firefox-default` it is **10**, against 73 in `chromium-default`.
  - Yet the worst frames in every cell are labelled `loom:narrow-type-spec`.
  - Every one of the top ten `worstInteractions` in `firefox-default` and `firefox-a11y` is `pointerdown`/`pointerup@nav-threads`, with `procMs` between 0.2 and 0.9 ms and durations of 2,344–4,424 ms.
  - So the label is the workload step. The cost is the **nav click that leaves the previous room**, usually Reviews. The low `domElements` on those frames (2,171–5,537) confirms that Reviews had already been detached when the frame was sampled.
- **A low `procMs` with a huge `dur` is the click handler's work showing up as the pointerdown's presentation delay.** `pointerdown`, `pointerup` and `click` share one interaction and usually one "next paint". The navigation runs in `onClick` (`shell/WorkspaceShell.tsx:411`), and Solid runs the resulting effects synchronously at the end of `batch()` (`shell/WorkspaceRoot.tsx:471`). That includes `syncAttachment(false)` → `detachedFrag.appendChild(bodyEl)` (`shell/WorkspaceShell.tsx:122-124`). The pointerdown entry's duration therefore absorbs the click's synchronous DOM removal.
- **Firefox cells have no attribution at all.** `cdpTraceWorker0` is `null` and `longTasksAndLoaf` is all zeros. The soak report's explanation of the Firefox p99.9 tail is an inference, not a measurement. It is a good inference, but the Firefox Profiler with DOM, CC and GC markers needs to confirm it before anyone tunes for Gecko specifically.
- **`chromiumFinalAxNodes = 77,541` very likely counts ignored nodes.** CDP `Accessibility.getFullAXTree` returns ignored nodes, flagged `ignored: true`. The number is still meaningful as renderer-side `AXObjectCacheImpl` population, but it is not the count of nodes shipped to the browser process. The 55 s of AX time is the better signal.
- **The bar is 4 concurrent browsers on one 24-thread APU with a Weston compositor.** Even in `chromium-default`, every interaction is over 1.5× vsync (`inpMs.overVsync1_5xCount = 1729/1729`), with INP p50 = 48 ms. Part of that is contention. Gate on a 1-worker run and keep the 4-worker run as a stress test (section 4).
- **The scrollback contract itself is failing on latency.** `diff20kSplit.nativeFindMs = 2,551 ms` cold in `chromium-default`. A Cmd+F that takes 2.5 s is a broken Cmd+F, even if it eventually finds the text. This number belongs on the dashboard next to "found: true".

### 1.1 The room-switch spike: a machine that pays O(N) twice per visit

Here is the actual cycle in code.

**Leave (Reviews → anything).** `nav.setSurface()` → `isActive` memo false → `syncAttachment(false)` (`shell/WorkspaceShell.tsx:119-126`). It calls `snapshotSubtreeScrolls` (now layout-free given `liveTracked`, but still a `querySelectorAll('[data-pinned="true"]')` over 250k nodes, `runtime/keepalive-scroll.ts:69`). Then `detachedFrag.appendChild(bodyEl)` with all 60 file bodies attached, and then `hidden = true; inert = true` on the host.

**After leave.** `queueMicrotask(() => parkDetachedBodies())` (`components/diff/VirtualizedDiffViewer.tsx:796`). This detaches 58 off-viewport bodies inside the fragment, which is cheap, and sets `nextFile = 0` (`:773`).

**Re-entry.** `syncAttachment(true)` re-appends the roughly 2-file body. `restoreSubtreeScrolls` then runs **synchronously** and reads `el.scrollHeight - el.clientHeight` for pinned scrollers and `el.scrollTop !== targetTop` for every saved scroller (`runtime/keepalive-scroll.ts:94-99`). Each of those reads forces a synchronous style and layout pass on the subtree that was just attached, inside the click handler. Then `resumePendingHydration()` (`VirtualizedDiffViewer.tsx:752-757`) restarts `pumpSlices` from file 0, one file per vsync (`maxFilesPerSlice = 1` when `rowCount > 6000`, `:719`). It re-attaches **every** cached body: about 1,800 nodes per frame, each insertion causing style, layout (under `content-visibility: auto` mostly just the intrinsic-size box) and AX object creation. These are the `reviews:20k-split-diff` frames at 259–292 ms render turns in `chromium-default` (`worstFrames` #10 and #12).

**Next leave.** All 60 bodies are attached again, so the leave pays the full ~105k removal again.

The soak report's statement that "re-entry is already <2 ms" is true for the **first** frame of re-entry. The pump then rebuilds the exact state that makes the next leave expensive. "Parking" undoes itself on every visit.

What the removal costs inside the engines:

- **Blink.** Removing a connected subtree tears down every `LayoutObject`, including `LayoutText` and the `LayoutNGBlockFlow` around each 64-row chunk, and releases every `ComputedStyle`. With accessibility active, `AXObjectCacheImpl::Remove` runs per node and the removals are queued for `SerializeLifecycleStage`. That matches the LoAF signature: `spine-*.js:tr` at 424 ms (sighted) and 792–967 ms (a11y), where `tr` is the minified Solid update runner and DOM-mutation cost is billed to the calling script.
- **Gecko.** `nsCSSFrameConstructor::ContentRemoved` destroys frames synchronously. That is every block, line and `nsTextFrame` across 21k rows × about 5 elements, plus the `content-visibility` anonymous boxes. With CtW active, `DocAccessible::ContentRemoved` also shuts down every accessible, and the main process receives a tree mutation. There is a second Gecko-specific cost that I would verify first: **a 250k-node subtree held only by JS** (`detachedFrag`, captured in the `For` closure at `WorkspaceShell.tsx:99`) is no longer in a displayed document. The cycle collector's "uncollectable document" fast path (`nsCCUncollectableMarker`) no longer covers it, so the subtree can enter CC graph building. Long CC slices after a leave would fit the seconds-scale `rafDeltaMs` with a small `renderTurnMs`, for example 3,054 ms delta against a 40 ms render turn (`firefox-default` worst frame #1). That combination means the main thread was busy **outside** rAF callbacks. **Hypothesis. Confirm with Firefox Profiler CC/GC markers.**

#### Candidate mechanisms for hiding a room, evaluated honestly

| Mechanism | Blink | Gecko | Traps |
|---|---|---|---|
| **Detach to fragment** (today) | O(N) LayoutObject teardown + O(N) AX remove on leave, and O(N) rebuild on re-entry | O(N) frame destruction, and CC exposure of the detached subtree | Focus inside the room is lost to `<body>` with no restore. `restoreSubtreeScrolls` forces layout. Live iframes are special-cased (`subtreeHasLiveIframe`). Fine **if N is small**. |
| **`display: none`** on host | Same LayoutObject teardown as detach, but the DOM stays connected. AX nodes are removed (serialized deletes). Scroll offsets of descendants are lost. | Frames destroyed (O(N)), restyle on show is O(N), scroll positions lost | Strictly worse than detach for scroll. No benefit. |
| **`content-visibility: hidden` + `inert`** on host | `DisplayLockContext` locks: LayoutObjects are **retained**, and style, layout and paint of descendants are skipped while locked. AX treats a non-activatable lock as hidden, so the AX subtree is pruned once, which is O(N) serialization of deletes but no layout teardown. Scroll offsets are retained by the retained layout. Find-in-page skips it. | Frames retained, reflow skipped (`IsHiddenByContentVisibility`). Accessibility pruning of `c-v: hidden` content needs checking on 153. | `inert` changes computed inertness for the whole subtree. In Blink that is deferred under the lock, so only the locked root restyles until unlock, but **verify** this on 151. Theme toggles still invalidate locked subtrees lazily, which is fine. Memory stays resident. This is the best *hide* mechanism, but it does not fix the AX churn or the 21k-row cost while Reviews is active. |
| **Sub-document / offscreen iframe parking** | Separate frame tree and AX tree, so detaching the iframe element is cheap. | Same | Breaks shared Solid context, keymap, `CSS.highlights` registry and the focus model, and needs cross-document messaging. Unmaintainable. Reject. |
| **Bounded DOM eviction** (rows → text blob, LRU) | O(hydrated) only | O(hydrated) only | Must keep findability and copy. Solved by `hidden="until-found"` (below). |

The conclusion follows from the table. **Room parking is not the problem. The 105k elements are.** Every mechanism either pays O(N) somewhere or retains O(N) memory and AX objects. Bound N, then keep the simplest parking scheme.

#### The construction: text-resident, row-lazy diff

The codebase already contains the right primitive. Collapsed files render as one element with the raw patch as a single text node and `hidden="until-found"`, expanding on `beforematch` (`VirtualizedDiffViewer.tsx:588-597`). Use it for **every file that is not hydrated**, not only collapsed ones.

```ts
// Per file f, the resting state is one element plus one text node:
const blob = document.createElement('div');
blob.className = 'sig-vd-file-text';           // monospace, white-space: pre, row-height lines
blob.hidden = 'until-found' as any;             // Blink: c-v:hidden-like; Firefox ≥139 supports until-found + beforematch
blob.textContent = file.newSideText;            // or a side-specific projection; see below
blob.addEventListener('beforematch', () => hydrate(f, /*reveal*/ true));
section.append(header, blob);                    // header stays: AX heading for every file (as today)

// Hydration window: an LRU of at most H_MAX rows (e.g. 3,000 rows ≈ 6 viewports).
function hydrate(f: number, reveal: boolean) {
  const body = buildRows(f);                     // ONE element per row (see below)
  section.replaceChild(body, blob);
  lru.touch(f);
  while (lru.rows > H_MAX) {
    const victim = lru.oldestNot(pinnedFiles);   // pinned = viewport ∪ focus ∪ selection ∪ open composer ∪ anchors
    dehydrate(victim);                           // body → blob; one text node again
  }
}
```

Element budget per hydrated row: replace `row > cell×2 > code×2` with **one** element per row. Split view becomes a CSS grid row with two text nodes separated by a zero-width `<wbr>`-free boundary. Line numbers and +/- markers come from `attr()` pseudo-content, as today. Syntax highlighting uses `CSS.highlights` StaticRanges, as today. Single-side selection still goes through `extractDiffSelectionText`, which already reads from the model. If the per-side text-node trick turns out to fight selection in Gecko, fall back to two cells per row: 3 elements instead of 5.

Steady state:

- **Elements:** 60 headers + 60 blobs + at most 3,000 rows ≈ 3.2k–9k, down from 105k.
- **AX:** 60 headings, plus hydrated rows that need no `aria-hidden` windowing at all. Delete `syncHunkChunkAxWindow` (`:526-545`) and its call sites.
- **Cmd+F:** Native find searches `until-found` content in both engines, fires `beforematch` and reveals. The 2.5 s cold find becomes a text-node search plus one hydration.
- **Copy:** The handler already computes from the model. For a selection that spans a blob, Selection.toString skipping hidden content does not matter, because the clipboard text comes from `extractDiffSelectionText`. Make the copy handler unconditional, not a fallback.
- **Room leave:** Detaching 3–9k elements costs a few ms in both engines. `parkDetachedBodies` and the re-entry pump go away.

**What changes in the contract:** the soak's `totalRetainedDomRows: 21000` assertion becomes `findableTextCoverage: 100%`, `copyExact: true`, `hydratedRows ≤ H_MAX`. That is the honest definition. The user needs to find, select and copy text. The user does not need 105k `<div>`s.

**Traps to handle:**

- The `beforematch` handler must hydrate **synchronously**. The browser scrolls to the match right after the event, and the hydrated layout must keep the match's line at the same offset. Use fixed row heights (already 22 px) so blob and rows have identical geometry: blob `line-height: var(--sig-vd-row-h)`.
- For split view, the blob should contain the **new side plus deleted lines**, in unified order, so that searching for deleted text finds something.
- Firefox: `hidden=until-found` shipped in 139. Feature-detect `'onbeforematch' in HTMLElement.prototype` and otherwise fall back to an always-hydrated file, as on jsdom.

### 1.2 Why `aria-hidden` windowing could not deliver bounded AX

- **AXObjects in the renderer cache are not removed by `aria-hidden`.** They become ignored. Blink still creates and maintains `AXObject`s for nodes with layout objects and computes `IsIgnored`. CDP's full tree includes them, hence 77,541.
- **Ignored subtrees still cost lifecycle work.** `ProcessDeferredUpdatesLifecycleStage` (10.9 s) runs for every attribute flip, child insertion and text change under them, because Blink must recompute included or ignored state for the whole subtree each time a container flips.
- **Flipping `aria-hidden` is the most expensive possible AX event.** Since Chromium's 2021 "stop serializing unincluded nodes" change (commit `6f70a08`), "elements inside newly aria-hidden containers" are removed from serialization. Un-hiding re-serializes them. `syncHunkChunkAxWindow` flips chunks as the window slides, so scroll becomes a stream of 64-row subtree deletes and reinserts. That stream is `SerializeLifecycleStage` (8.1 s) feeding `RenderFrameHostImpl::HandleAXEvents` (16.7 s) and `BrowserAccessibilityManager::OnAccessibilityEvents` (16.6 s). Windowing turned a static tree into a churning one.
- **`content-visibility: auto` does not prune AX by design.** Auto locks are activatable for accessibility, find-in-page and focus, so locked chunks remain accessible. Blink builds node-based AX objects for them without layout. That is how 21k rows of AX exist without their layout.
- **Other rooms add steady churn even at about 800 DOM elements.** The `chromium-a11y` worst frames in `runs:tasks-dag-scopes` (1,132 ms at 840 elements) and `runs:swimlane-pty` (995 ms at 1,059 elements) cannot come from their own DOM. They are LoAFs of 876–967 ms in `spine-*.js:tr`. They are either the **leave from Reviews** (same mechanism) or the **sync fallbacks** in 1.3. Either way, the fix is in the shared architecture, not in Tasks or Swimlane.
- **`tid()` attribute flips touch the AX layer too.** There are 833 `tid(...)` call sites plus 85 `roomActive() ? x : undefined` ternaries, for example the diff viewer's `id={roomActive() ? \`${p()}-scroll\` : undefined}` (`VirtualizedDiffViewer.tsx:1797`) and the `querySelectorAll` testid rewrite in `CandidateDetail` (`rooms/reviews/ReviewsRoom.tsx:43-58`). Adding or removing `id` attributes is AX-relevant, because ids are relation targets for `aria-labelledby`, `aria-controls` and `aria-activedescendant`. Blink re-resolves relations when ids change. Room switches are therefore multi-hundred-attribute mutation storms in every keep-alive room.

**Fix.** Bound the tree (1.1), delete AX windowing, and **remove test-id toggling from product code.** Scope E2E selectors by room instead: `[data-keepalive-surface="merge"]:not([hidden]) [data-testid="…"]`. The host already carries `data-keepalive-surface` (`WorkspaceShell.tsx:157`). Static ids that must be unique across rooms get a room prefix once, at mount.

### 1.3 JS + GC: 70.8 s script, 28.1 s GC, 20,717 GC slices

Main-thread JS time comes from four structural sources.

**(a) The event fold runs twice.**

- `live-layer.ts:86` folds every batch into the main-thread `NormalizedWorkspaceStore` (`store.ts:263-312`, with full validation unless told otherwise).
- The compute worker's `WorkspaceComputeEngine` folds the same events into its own copy (`runtime/worker-bridge.ts:455,467`, `skipValidation`). It is primed by `snapshotEvents(store)` on checkpoint (`:685-690`), a full-store event snapshot that is then structured-cloned.
- The ingest worker (`workers/live-ingest-port.ts`) owns the socket and decodes, but **delivers decoded event batches** to the main thread (`WorkerOwnedSocket.deliver`, `:76-78`) instead of delivering results.
- After each fold, `emitDelta` fans out to at least 14 `subscribeDelta` listeners, each looping over `batch.events × effects`, for example the per-effect array literal `.includes` in `LoomRoom.tsx:226-232`.
- With about 7–8.5k WS frames and about 1.1–1.25k commands per 90 s, that is a steady drip of main-thread JS that no frame budget can slice. The fold is budgeted (`runtime/frame-scheduler.ts:280-306`), but the Solid fan-out it triggers is not.

**(b) "Offloaded" values that recompute synchronously on the main thread.**

- `offloaded()` (`state/workspace/reactive-store.ts:153-205`) releases `primed` when observers drop to 0 on room leave (`releaseIdle`). On the first read after re-entry it calls `untrack(computeNow)`, and that is `bridge.readinessNow()` → `computeWorkspaceReadiness(store, inputs)` (`worker-bridge.ts:769-773`), or `collisionsNow()` → `store.computeFootprintCollisions()` (`:775-777`). Both are full-store scans in the click handler.
- The Runs tab badge reads `proj.collisions().length` on every render (`rooms/runs/RunsRoom.tsx:1313`).
- The inline `OmnibarIndex` is set to `null` on **every** delta (`noteDelta` → `inlineEngine?.invalidate()`, `worker-bridge.ts:696`, `:376-378`). With at most 1,500 entries, search runs inline (`:784-785`). Under live traffic, every omnibar keystroke therefore rebuilds `buildOmnibarEntries(store)` and the index on the main thread (`:388-391`). That is the `keydown@node (omnibar:search)` with **`procMs = 1,444 ms`** in `firefox-a11y`.

**(c) Loom narrow typing has no debounce and refetches on every message.**

- `answer = createSigResource(() => … trimmedQuery(), ops => ops.narrowTopics(q))` (`rooms/loom/LoomRoom.tsx:212-213`) fires a server narrow on every keystroke.
- `createEffect(on([proj.threads, proj.messagesVersion, proj.governanceVersion], refreshAnswer))` (`:222`) refetches on every message posted anywhere in the workspace.
- `cursorsMap` (`:238-245`) rebuilds a record over **all** thread ids whenever any read version moves.
- `counts(id)` reads the whole `narrowSlice()` object (`:286-291`), so every topic row re-runs whenever the slice publishes.
- Each `createSigResource` key is a `JSON.stringify([...])` string allocated on every dependency change. That pattern appears across rooms, for example `ReviewsRoom`, `SpecEditorPane.tsx:193,703,770` and `WorkspaceShell.tsx:220`, and is a big contributor to the 20k minor-GC slices.

**(d) A modal omnibar over a 71k-node document.**

- `ModalDialog` calls `dialog.showModal()` (`spine/primitives.tsx:215-219`). A modal dialog makes the rest of the document inert.
- In Blink, inertness is a computed-style bit. Opening the dialog invalidates style for the whole document, and the AX tree marks everything outside as inert.
- In Gecko, the modal top layer triggers a restyle of the subtree, and DocAccessible prunes the inert content.
- With Reviews resident at 71–73k elements, opening the omnibar is an O(N) style plus AX event. That matches `omnibar:search` at 1,535–1,795 ms at 71,199–73,075 elements in `firefox-a11y`.
- **Fix:** use a non-modal `popover="manual"` combobox in the top layer, scope the focus trap to the popover as `tabStops` already does, close on outside pointerdown, and never toggle document inertness for a transient picker.

**Fix for (a): a single fold authority in the ingest worker.** The worker owns the canonical `WorkspaceFold`. The main thread holds **entity cells only** and receives one coalesced patch per frame:

```ts
// worker → main, at most once per rAF (worker paces on a MessageChannel ping from main's rAF)
type FramePatch = {
  headSeq: number;
  cells: Array<[kind: 'run'|'thread'|'msg'|'task'|'merge', id: string, value: unknown | null]>; // only subscribed ids
  orders?: Partial<Record<'runs'|'threads'|'tasks'|'merges', string[]>>;                         // only if order moved
  aggregates?: RunAggregatesSnapshot;
  slab?: ArrayBuffer;                                                                              // transferred
  derived?: { readiness?: Report; collisions?: Collision[]; omnibarRev?: number };
};
```

- The main thread tells the worker which ids are observed, piggybacking on `EntityCellTable` subscription counts (`runtime/entity-cells.ts`).
- Readiness, collisions, narrow, omnibar search and Sugiyama layout are computed only in the worker, and **never** synchronously on read. Stale-while-revalidate is the rule: return the cached value and request a refresh.
- `readinessNow`, `collisionsNow` and `searchNow` remain only for tests and jsdom. Gate them behind `import.meta.env.MODE === 'test'`.
- Optimistic local writes (pending ops) apply to the main-thread cell overlay and reconcile on patch.

This deletes the main-thread `applyEventsBatch` from the live path, the `snapshotEvents` checkpoint clone, and most of the 14 delta listeners. The listeners become declarative "watch these slices" registrations that the worker evaluates.

**The 293 ms `runs:swimlane-pty` frame (765 elements) and the `FrameRequestCallback` LoAFs of 232–326 ms in `index-*.js`** are rAF-callback JS, not DOM size.

- `FleetView` steps `fleetStage` 1→2→3 on consecutive vsyncs (`RunsRoom.tsx:1247-1259`). Stage 2 mounts the detail pane with `<For each={props.turns}>` of every `TurnCard` (`:920`) and the `LiveStreamConsole`, whose chunks copy `[...props.chunk.lines]` on every version bump (`components/stream/LiveStreamConsole.tsx:177-182`).
- Stage-mounting moves the cost onto a vsync callback without bounding it.
- **Fix:** mount the turn feed with the same text-resident pattern (turn cards beyond ±N as `until-found` text), and give each stream chunk a stable row array that is appended to, not copied, with `Index` keyed by position.

### 1.4 Remaining islands that break Cmd+F/copy or mount unbounded interactive DOM

- **`components/diff/VirtualizedCodeView.tsx:34,65-89`.** This is a classic virtual window over whole-file code, and every line is a `<button>` with `id="code-line-N"`.
  - Cmd+F cannot find lines outside the window.
  - Copy beyond the window is impossible.
  - Screen readers hear "button" for every code line, and the button's accessible name is the line text.
  - This contradicts the diff contract inside the same product. Use the same text-resident blob, with lines exposed as text, not buttons. Line actions belong to one roving button, as the diff already does (`diff-row-dom.ts:407`). Expose the focused line through `aria-activedescendant` on the code region, not 20k focusable buttons.
- **`rooms/workgraph/ScopesView.tsx:356-358`.** `SlotList role="tree"` virtualizes `treeitem`s. Without `aria-setsize` and `aria-posinset`, assistive tech cannot report position or size, and find cannot reach collapsed paths. Add both attributes, and add a "filter paths" input that searches in the worker. Native find should not be expected to work in a tree view, but the filter must.
- **`rooms/workgraph/TasksView.tsx:349-407`.** Each task row mounts up to 12 buttons, many of them `hidden={!…}`. Hidden buttons still cost DOM, Solid bindings and attribute churn. Collapse the row actions into one primary action and an overflow `popover` menu that is built only when opened.
- **`components/diff/DiffFileRail.tsx:33`.** A virtualized file rail is acceptable because it is navigation, not content, and Cmd+F should land in the diff body. Keep it, but give it `aria-setsize`/`aria-posinset` as well.
- **`rooms/runs/TimeTravelAndHandoffPane.tsx:268`.** A ±3 capsule-pill window is fine as a scrubber.
- **`@supports not (-moz-appearance: none)`** (`styles/stream-console.css:15`, `styles/workspace-components.css:185,252`). This is engine sniffing through CSS, and it makes Firefox lay out every Loom message and turn card. With copy computed from models in Loom and the stream console, as the diff already does, the hack can go. Alternatively, use the text-resident approach on those surfaces too.

---

## 2. `apps/web`: product flows, IA, UX craft

The performance work has absorbed attention that the product loop needed. The loop the product sells is Loom → Spec/Wish → Spike/Run → Preview → Diff/Review → Merge train → Export. In the code it is a set of rooms that each reimplement part of that loop.

### 2.1 The loop is broken at its first handoff

- **The brief lands nowhere.** BriefStudio on the site builds `/w/<ws>?brief=…` (`apps/site/src/site-home/routes.ts:113-121`). The workspace reads it into `pendingBrief` (`shell/WorkspaceRoot.tsx:134-136`) and shows a banner (`shell/WorkspaceShell.tsx:598-621`). `launchBriefThread` creates a thread of kind `'handoff'` and calls `nav.setSurface('threads')` (`:380-399`), but **never selects the new thread**. The user arrives in Loom looking at whatever topic was previously selected, so their brief is invisible. Fix: call `nav.selectThread(id)`, which already exists (`WorkspaceRoot.tsx:649`).
- **The brief never becomes anything with momentum.** A brief should open a Wish draft or spec with a "Spike it" call to action. Today it becomes a chat thread and then waits.
- **The brief text travels in the URL.** It lands in history, server logs and `Referer` headers. Pass it through `sessionStorage`, a one-shot key, or `postMessage` on same-origin navigation.

### 2.2 Navigation drops context

- **`setSurface('runs')` always resets to Fleet** (`WorkspaceRoot.tsx:471`: `if (next === 'runs') setRunsView('fleet')`). Clicking "Runs" in the nav from Tasks or Scopes throws the sub-view away every time. That contradicts the whole point of KeepAlive and the nested keep-alive in `RunsRoom.tsx:1301-1360`. Remove the reset, and remember the last sub-view per room.
- **Focus is not restored on room re-entry.** `syncAttachment` restores scroll only (`WorkspaceShell.tsx:104-118`). Keyboard users who leave Reviews with `g l` and return with `g m` land on `<body>`, and if focus was inside the detached subtree, it was dropped silently. Snapshot `document.activeElement` if it is inside `bodyEl` and restore it with `focus({ preventScroll: true })` after attach.
- **Route ids and labels disagree everywhere.**
  - `threads` is labelled "Loom", `merge` is labelled "Reviews", and `inbox` becomes "Overview" on public hosts (`WorkspaceShell.tsx:360-374`).
  - The chords follow the old names: `g t` for Loom, `g m` for Reviews, `g l` for Runs, `g w` for Tasks, `g p` for Scopes (`RunsRoom.tsx:1205-1208`).
  - The URL, the chords, the announcements (`WorkspaceRoot.tsx:473`) and the labels are four vocabularies. Pick one noun per room and make routes, chords and test ids follow it.
- **Two KeepAlive implementations.** `WorkspaceShell.tsx:92-170` and `RunsRoom.tsx:1324-1370` copy the same detach, scroll and iframe logic. Extract a single `<Parked active>` primitive into `spine/`, with focus restore, layout-free restore and room-scoped test ids.

### 2.3 The same controls are mounted in several rooms at once

- `WishStatusAndActionsBar` is mounted in **Inbox, Loom and Reviews** (`rooms/inbox/InboxRoom.tsx:19`, `rooms/loom/LoomRoom.tsx:21`, `rooms/reviews/ReviewsRoom.tsx:19`). With keep-alive, all three instances live at the same time, each with its own subscriptions.
- `ReceiptCard` is mounted in Inbox and Reviews. `Capsules` is mounted in Reviews and Scopes. `TerritoryMapPanel` is mounted inside Reviews.
- `InspectorDrawer` (938 LOC) repeats run, task, merge and thread summaries with their own commands (`shell/InspectorDrawer.tsx:233,413-470`).

**The rule should be:** a room **owns** an object's actions, and every other surface shows a summary with a link to the owner. The wish lifecycle belongs on the wish's own page. Inbox shows "Wish X needs your approval → Open". Reviews shows the wish as context, not as a second control panel. The inspector becomes a pure *read* surface with a single "Open in <room>" action.

### 2.4 Capabilities are filed in the wrong rooms

- **Spikes launch from inside the spec editor** in Loom, with a budget field (`rooms/loom/SpecEditorPane.tsx:1036-1050`), but their results live in Runs. A spike is a run of a spec. Launch it from the spec header, show it in place as an inline live object (InlineObjects already exists), and let Runs be the fleet view.
- **Workflow authoring and dispatch live in Settings.** That includes a program source editor textarea (`rooms/settings/WorkflowsPane.tsx:583,854`), a workflow task prompt and a JSON input (`:1324-1327`). Settings is for configuration. Running a workflow is work and belongs next to Tasks. Authoring a program is its own studio (MoldableSpecView already wants to be that: `spine/MoldableSpecView.tsx`, and TasksView links "Edit in studio", `TasksView.tsx:518`).
- **The workgraph (Tasks and Scopes) is a sub-view of Runs.** Tasks are the plan and Runs are the execution. Hanging the plan under the execution inverts the loop. Recommended top-level IA:

```
Inbox      — what needs me (asks, approvals, failing checks, dissent)
Loom       — conversation + specs (wish/spec authoring lives here)
Plan       — tasks, dependency DAG, scopes/territory   (from Runs ▸ Tasks/Scopes)
Runs       — fleet swimlane, live terminals, time-travel/handoff
Reviews    — candidates, diff, checks, merge train, publish/export
Settings   — members, repos, spend caps, keys            (workflows move out)
```

### 2.5 Opaque IDs and admin-form clutter

- `formatShortId`, `.slice(0, 12)` and raw `*_id}` interpolations appear more than 20 times in each of `RunsRoom`, `SpecEditorPane`, `InboxRoom`, `ReceiptCard`, `InspectorDrawer`, `SettingsPanes`, `WishAndScarControls` and `WorkflowsPane`.
- The worst instance is semantic. The accessible name of a review is `` `Review ${id()}, ${state}` `` (`ReviewsRoom.tsx:74`), so screen reader users hear an entry hash. The name should be "Review: <run title or branch> by <principal>, <state>". The ID belongs in a copyable secondary field.
- **Inline forms.** Anchor creation asks for path, revision, first line, last line and comment as separate inputs (`LoomRoom.tsx:486-490`). Moving messages asks for channel and topic as free text (`:542-543`). These are admin forms where a picker or the context should do the work. Anchors should come from a diff or code selection, which the diff viewer already supports through `onAnchor`. Move should use a topic combobox.
- **Jargon in primary chrome** without in-context definitions: "Keygate & Spend Caps" (`rooms/settings/SettingsRoom.tsx:11`), "Witnesses & publication", "Moldable workspace views", "Capsules", "Scar", "Territory". Some of these are real concepts. They need a glossary popover on first use, and the site already has a `GlossaryTerm` component (`apps/site/src/site-research/ui/GlossaryTerm.tsx`) that could be shared.
- **Command grammar buried in a search box.** The omnibar placeholder ("Type approve, land, steer <msg>, task <title>, invite — or search workspace…", `shell/OmnibarAndHeader.tsx:867`) hides a command language in a search field with no structured affordance. Show command suggestions as the first result group as soon as the user types a verb.

### 2.6 Multiplayer and co-steering

Presence exists (`presencePeersSig`, `WorkspaceRoot.tsx:144`; `sig-presence-directory`, `OmnibarAndHeader.tsx:804`). What is missing is presence **on the object being edited**: who else is viewing this review, who is typing in this spec, whose cursor is on this diff line. For a product whose pitch is "massively multiplayer", co-presence has to live on objects, not only in a header directory. Add this after the single-fold work, because the worker can then publish per-object presence cheaply. I did not trace the presence transport, so treat this as a product gap, not a code defect.

---

## 3. `apps/site`: ~39k LOC

### 3.1 Two design systems, three styling mechanisms

- **Class namespaces:** `sg-*` (site-home, `PublicChrome.tsx`) and `sr-*` (research, `site-research/ui/frame.tsx`).
- **Styling mechanisms:** 6,424 lines of `.css` files, plus 25 `*_CSS` template-string constants concatenated into 10 runtime `<style>` tags wrapped in `@scope (.sig-public-root)` by `siteStyles()` (`site-home/site-context.tsx:21-23`), plus 37 inline `style=` attributes.
- `HomePage.tsx` alone imports 14 CSS string constants (`:3-18`). Runtime `<style>` injection means the CSS cannot be cached or deduplicated by the bundler, is parsed on every route mount, and forces style recalc when the tag is inserted.
- **Fix:** move every `*_CSS` string into co-located `.css` files imported by Vite. Keep `@scope` in the file if wanted. Delete `siteStyles` and `public-chrome-styles.ts` / `pricing-styles.ts` (1,031 LOC of CSS-in-TS).

### 3.2 Six font families

`styles/fonts.ts` loads Space Grotesk (5 weights), Crimson Pro (2), EB Garamond (2), Fira Code (3), IBM Plex Mono (3) and a logo font. That is two serifs and two monospace faces, about 15 font files before the logo font. Pick one sans, one serif for long-form reading, and one mono, and share the mono with `apps/web` so code looks the same on the site and in the product.

### 3.3 Two navigation and metadata systems

- `usePageMeta` (`site-home/site-context.tsx`) and `ResearchFrame`'s own `document.title` and description effect (`site-research/ui/frame.tsx:62-75`) both mutate the same tags with different restore semantics.
- `SiteLink` and `ResearchLink` (`frame.tsx:166`) are two link components.
- `PublicChrome` (header, mobile menu, footer at `PublicChrome.tsx:306-517`) wraps home pages, and research pages render inside `sr-root`.
- Merge all three into one `PageMeta`, one `Link`, and one chrome with a "reading" variant.

### 3.4 Two calculator UIs for one model

- `site-home/ScalingCalculator.tsx` (883 LOC, plus `scaling.css`, 506 lines) and `site-research/calculator/FleetCalculator.tsx` (417 LOC, plus `LineChart.tsx`, `templates.ts`) both sit on `public-calculator/{model,hardware,RangeInput}`.
- `site-research/calculator/engine/` is an **empty directory**.
- Keep one calculator component with two presentations (compact embed and full page) and delete the other.

### 3.5 Content as TypeScript

- Docs are hand-written TSX: `docs-content.tsx`, `docs-architecture.tsx`, `docs-commands.tsx`, `docs-cli-runtime.tsx`, `docs-http.tsx` and `docs-guides.tsx`, about 3.7k LOC.
- `docs-commands.tsx` (673 LOC) and `docs-http.tsx` describe `sig-cli` and `sigd` surfaces by hand, so they will drift.
- `routes.ts` already imports `MCP_TOOL_COUNT` from the SDK, which is the right instinct. Extend it: generate command and HTTP reference pages from the CLI's clap metadata and the server's route table at build time, and keep prose in Markdown.
- I did not verify individual doc claims against `sigd` in this pass. A grep for compliance, uptime or speed claims found nothing alarming. The drift risk is structural, not a known falsehood.

### 3.6 Homepage craft

- **Three pitches in one hero** (`HomePage.tsx:183-200`): "a frontier research lab for massively multiplayer engineering" (visually hidden H1 text), "You and your team direct a fleet of agents. You decide what ships.", and "Make your own Superintelligent Group." Choose one.
- **Hero parallax bugs.**
  - The pointer handler uses `e.offsetX / w` (`:145-147`). `offsetX` is relative to the **event target**, which is any child element, not the section. The parallax jumps whenever the pointer crosses a child boundary. Use `e.clientX - rect.left` with a cached rect.
  - The H1 is translated with the pointer (`sg-hero-grid` `translate3d`, `:176`). Moving body text under the cursor hurts readability. Move only the decorative field.
  - The handler writes two signals per pointermove without rAF coalescing.
- **More than 13 home sections** (`site-home/home/*`, each with its own CSS string), plus 19 top-level routes including `cofounder`, `minions`, `garden`, `manifesto`, `timeline` and `version-log`. The IA reads as a lab notebook, not a product site. Recommended top level: Product, Docs, Research, Pricing. Fold Platform, Fleet runtime and Compare into Product. Move garden, manifesto, timeline and glossary under Research, and put the version log under Docs.
- **BriefStudio** is the best idea on the site and is undermined by the dead end in 2.1. It should open a demo workspace with the brief already turned into a spec and a "Spike it" button, so the site's promise is visibly kept within five seconds.

---

## 4. Prioritized plan

### P0: 120 Hz physics and flow breakers

| # | Intervention | Replace / delete | Verification |
|---|---|---|---|
| P0.1 | **Text-resident, row-lazy diff.** Every non-hydrated file becomes a `hidden="until-found"` blob. Hydrated rows are LRU-bounded (`H_MAX ≈ 3,000`), with one element per row (fallback: three). | Delete `parkDetachedBodies`, `pumpSlices` re-hydration-on-entry, `syncHunkChunkAxWindow` and the per-row 5-element builder (`VirtualizedDiffViewer.tsx:526-800`, `diff-row-dom.ts:494+`). Collapsed files keep their existing path. | Peak DOM on the 21k-row diff ≤ 10k elements. Room leave LoAF ≤ 8 ms. `nativeFindMs` (cold, bottom row) ≤ 150 ms. `exactSingleSideCopy` true across hydrated and unhydrated spans. `chromiumFinalAxNodes` ≤ 8k. **No AX attribute flips on scroll** (count `aria-hidden` mutations with a MutationObserver: must be 0). |
| P0.2 | **Remove test-id and id toggling from product code.** E2E scopes by `[data-keepalive-surface=…]:not([hidden])`. | Delete the 833 `tid()` call sites, the 85 active ternaries and `ReviewsRoom.tsx:43-58`. | Attribute mutations per room switch < 20 (MutationObserver count). `nonFatalActionErrors` → 0 in all cells, so the harness must actually execute Loom interactions in the a11y cells (`loomInteractions > 0`). |
| P0.3 | **No synchronous full-store compute on read.** `offloaded()` returns cached values and requests a refresh. `OmnibarIndex` updates incrementally from entity deltas instead of being rebuilt on every delta. Search always runs in the worker when a worker exists. | `readinessNow`/`collisionsNow`/`searchNow` become test-only. Delete the `releaseIdle` unprime-on-leave. | No LoAF > 8 ms containing `computeWorkspaceReadiness`, `computeFootprintCollisions` or `buildOmnibarEntries` (LoAF script attribution). Omnibar keydown `procMs` p99 ≤ 4 ms. |
| P0.4 | **Non-modal omnibar** (`popover="manual"`, scoped focus trap). | Stop using `ModalDialog` for the omnibar (`OmnibarAndHeader.tsx:864`). | Omnibar open over Reviews: no full-document `RecalcStyle` (Chrome trace). Firefox `omnibar:search` worst frame ≤ 16.7 ms. |
| P0.5 | **Loom narrow:** debounce the server narrow (~150 ms, abort the previous request), refresh on relevant effects only (drop `messagesVersion` from `:222`), make per-row `counts` read a keyed cell instead of the whole slice, and maintain `cursorsMap` incrementally. | `LoomRoom.tsx:212-245,286-291`. | Typing 20 chars produces ≤ 2 `narrowTopics` requests. A 0-message burst causes 0 narrow refetches. Keydown→paint ≤ 8.33 ms p95. |
| P0.6 | **One parking primitive** with layout-free restore (apply `scrollTop` in rAF **after** first layout, without reading `scrollHeight` synchronously; pinned-bottom uses `scrollTo({ top: 1e9 })`), plus focus restore. | Merge `WorkspaceShell.tsx:92-170` and `RunsRoom.tsx:1324-1370`. | Re-entry click handler contains no forced layout (Chrome trace: no `Layout` inside `EventDispatch`). Focus round-trips. |
| P0.7 | **Fix flow breakers:** select the thread after `launchBriefThread`, stop resetting Runs to Fleet, move the brief out of the URL. | `WorkspaceShell.tsx:394-396`, `WorkspaceRoot.tsx:471`, `site-home/routes.ts:113-121`. | E2E: brief → lands in its thread. Runs → Tasks → Inbox → Runs returns to Tasks. The brief text never appears in `location.href`. |
| P0.8 | **Firefox attribution.** Add a Firefox Profiler capture (markers: DOM mutation, CC, GC, Styles, Reflow) to the soak runner. | — | Every Firefox `worstFrames` entry has a marker-level explanation before any Gecko-specific tuning. |

**P0 gate.** Use a 1-worker gate at 120 Hz in all four cells: rAF p95 ≤ 8.33 ms, p99 ≤ 16.7 ms, max ≤ 50 ms, INP p95 ≤ 50 ms, and no LoAF > 50 ms in a11y cells. The 4-worker soak stays as a regression stress test with the gate relaxed to p99 ≤ 33 ms. Report both. Do not claim 8.33 ms p99 for 4 browsers sharing one APU with active AT, because GC majors (211 ms max stop-the-world observed) and AT IPC make that dishonest. Do require that **no single main-thread task on an interaction path exceeds one frame**.

### P1: core product loop and IA cohesion

1. **Single fold authority in the ingest worker** (1.3a). The main thread holds entity cells and receives one `FramePatch` per frame. Delete main-thread `applyEventsBatch` from the live path (`effect/live-layer.ts:86`), the `snapshotEvents` checkpoint clone (`worker-bridge.ts:685-690`), and most `subscribeDelta` listeners.
   - **Verify:** main-thread JS per 90 s drops by ≥ 50% (CDP `js` from 70.8 s). GC slices drop by ≥ 50%. A 1,000-command burst produces at most one Solid update per frame (instrument `runUpdates`).
2. **IA move:** add a Plan room (Tasks, DAG, Scopes) at top level. Workflows move from Settings into Plan as a studio with dispatch. Spikes launch from the spec header and show as inline live objects in Loom.
   - **Verify:** a scripted end-to-end run (brief → spec → spike → preview → review → merge → export) needs no room-switch dead ends and at most one inspector hop.
3. **Ownership rule:** each object's actions live in exactly one room. Wish bar, ReceiptCard and Capsules become summaries with an "Open" link elsewhere. The inspector becomes read-only.
   - **Verify:** `grep` shows a single import site for each action component (`WishStatusAndActionsBar`, `ReceiptActionsBar`, `MergeConflictResolverCard`).
4. **Human-first naming:**
   - Accessible names use titles and principals, not ids. Ids go in a copyable secondary field.
   - Unify the room noun across route, chord, label and announcement. Changing route ids needs a redirect map, since URLs are public.
   - Introduce glossary popovers for domain terms.
   - **Verify:** the axe/AT walk shows no accessible names matching `/[a-z]{2,4}_[0-9a-f]{6,}/`.
5. **Code view parity with diff:** use the text-resident view, drop button-per-line, and add a single roving line-action button.
   - **Verify:** Cmd+F finds line 19,999 of a 20k-line file. Copying lines 1–500 is exact. AX node count ≤ 2k.
6. **Remove the CSS engine sniffing:** compute copy from the model on Loom and stream surfaces, then delete `@supports not (-moz-appearance: none)`.
   - **Verify:** the Firefox copy assertions still pass.
7. **Tasks row density:** one primary action plus an overflow popover built on open.
   - **Verify:** DOM per task row ≤ 15 elements.

### P2: `apps/site` consolidation and polish

1. **One styling system.** Move all `*_CSS` strings to `.css` files, delete `siteStyles`, `public-chrome-styles.ts` and `pricing-styles.ts`, and unify the `sg-`/`sr-` tokens.
   - **Verify:** 0 runtime `<style>` insertions on navigation. CSS bytes shipped per route are reported in CI.
2. **Three font families.** Share the mono with `apps/web`.
   - **Verify:** ≤ 7 font files on the home route. LCP unchanged or better.
3. **One chrome, one `Link`, one `PageMeta`.**
   - **Verify:** a single module writes `document.title` (grep).
4. **One calculator** with two presentations. Delete the other and the empty `calculator/engine/`.
5. **Generated reference docs** from CLI and server metadata. Prose moves to Markdown.
   - **Verify:** a CI check fails when a `sig-cli` subcommand or `sigd` route lacks a docs page.
6. **Homepage:**
   - one pitch;
   - fix the `offsetX` bug, rAF-coalesce the handler, and stop moving the H1;
   - collapse to about 6 sections;
   - route BriefStudio into a demo workspace with the brief already a spec and a "Spike it" call to action.
   - **Verify:** the hero pointermove handler costs ≤ 0.5 ms/frame. A first-time visitor reaches a running spike from the homepage in ≤ 3 interactions.

---

### Closing note on method

The retained-scrollback work fixed real failures: a 3.5 s freeze, and copy silently dropping text in Firefox. The next step is not another layer of mitigation on 105k elements. It is to state the requirement in user terms (findable, selectable, copyable, accessible text) and build the smallest DOM that satisfies it. `hidden="until-found"` with a bounded hydration window does that in both engines without sniffing either one. Pair it with a single worker-side fold, so the main thread runs only Solid updates and painting, and the 120 Hz budget becomes something the design can meet rather than something each frame has to fight for.
