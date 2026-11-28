# Blinded Multi-Family Website (`apps/web` + `apps/site`) Synthesis: 120Hz Physics, Product UX, Information Architecture & Action Plan

**Date**: `2026-11-27` · **Target `HEAD`**: `aae1758b`  
**Methodology**: Three strictly blinded, independent primary-source + raw-trace critiques executed concurrently in isolated scratch directories (`0` cross-reading; `11-*` artifacts withheld from `/Users/ember/ember/sig-v2-carbon-deep-review-2026-11-26/` until all three processes exited with `rc=0`, `0` leftover PIDs, and `0` repository edits), followed by direct `file:line` verification in `apps/web/src`, `packages/sdk/src`, and `apps/site/src`:

1. **[11-astra-website-gaps-and-physics-consult.md](file:///Users/ember/ember/sig-v2-carbon-deep-review-2026-11-26/11-astra-website-gaps-and-physics-consult.md)** — `GPT-6.2 Astra (xhigh)` (`48,938 B`, `6,308` words)
2. **[11-fable-website-gaps-and-ux-consult.md](file:///Users/ember/ember/sig-v2-carbon-deep-review-2026-11-26/11-fable-website-gaps-and-ux-consult.md)** — `Claude Fable 5.2` (`46,513 B`, `6,693` words)
3. **[11-opus-website-ia-and-site-consult.md](file:///Users/ember/ember/sig-v2-carbon-deep-review-2026-11-26/11-opus-website-ia-and-site-consult.md)** — `Claude Opus 5.5` (`47,499 B`, `6,699` words)

---

## 1. Unanimous 3-Way Consensus (Independently Derived by All Three Families)

### A. Soak Telemetry Reality Check (`0` Completed Loom Interactions Under Active A11y!)
All three models independently caught four critical facts in `/tmp/persvati-wave3-summary.json` that reframe the soak numbers:
1. **`loom:narrow-type-spec` worst frames are NOT Loom typing — and active-A11y cells completed `0` Loom interactions**:
   - `workloadExecuted.browserActions.loomInteractions` is `73` in `chromium-default`, `10` in `firefox-default`, and **`0` in both `chromium-a11y` (`47` `nonFatalActionErrors`) and `firefox-a11y` (`45` `nonFatalActionErrors`)**.
   - Every top `worstInteractions` entry in Firefox (`2,344–4,424 ms` duration, `0.20–0.66 ms` `procMs`) is `pointerdown`/`pointerup@nav-threads` — i.e., the **room-switch click leaving `ReviewsRoom`** while `105,109` DOM elements (`252,830` CDP nodes) are attached. The low `domElements` (`2,171–4,408`) recorded at frame end reflects the *destination* (`LoomRoom`) after `ReviewsRoom` detached.
2. **Cold native `window.find` latency is `2,551 ms` in `chromium-default`** (`diff20kSplit.nativeFindMs = 2551.23`, `runsPtyChunks.nativeFindMs = 855.38`): passing a boolean `"ok": true` masks a 2.5-second main-thread stall on first `Cmd+F`.
3. **Trace accounting nuances**:
   - The `55,033 ms` `a11y` total in `chromium-a11y` sums nested renderer + browser UI-thread slices (`RenderFrameHostImpl::HandleAXEvents` `16.73s` wraps `BrowserAccessibilityManager::OnAccessibilityEvents` `16.63s` on `CrBrowserMain`; renderer-side AX is `ProcessDeferredUpdatesLifecycleStage` `10.91s` + `SerializeLifecycleStage` `8.06s` ≈ `19–21s`).
   - `chromiumFinalAxNodes = 77,541` comes from CDP `Accessibility.getFullAXTree`, which includes `ignored: true` `AXNodeObject`s cached in Blink's `AXObjectCacheImpl`.
   - Running 4 concurrent browser processes on one 24-thread APU + headless Weston introduces BeginFrame scheduling contention (`chromium-default` `renderTurnMs.p50 = 2.36ms` vs `rafDeltaMs.p50 = 10.05ms`; `inpMs` only records `>=16ms` Event Timing entries). Both a **1-worker strict 120Hz gate + blank-page noise floor** and a **4-worker saturation stress gate** are required, with `nonFatalActionErrors == 0` and matched action quotas enforced.

### B. Root Cause #1 — Conflating Retained Text Semantics with `105,000` Per-Row DOM Elements & Broken Leave Ordering
All three models pinpointed the exact `KeepAliveStage` + `VirtualizedDiffViewer` failure loop:
- **Leave pays full O(105k) teardown BEFORE parking runs**:
  - In [WorkspaceShell.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/shell/WorkspaceShell.tsx#L120-L126) (and its copy-pasted twin in [RunsRoom.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/rooms/runs/RunsRoom.tsx#L1324-L1386)), `aria-hidden` flips first on the populated host (`:161`), then `detachedFrag.appendChild(bodyEl)` detaches all `105k` live elements synchronously inside the click (`424 ms` Chrome `EventDispatch` in Solid's `tr` event dispatcher; `3,054–4,318 ms` Gecko frame + CtW teardown).
  - Only **after** that synchronous 105k-node detach finishes does `queueMicrotask(() => parkDetachedBodies())` ([VirtualizedDiffViewer.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/diff/VirtualizedDiffViewer.tsx#L759-L797)) strip the 58 offscreen `.sig-vd-file-body` subtrees inside `detachedFrag`.
  - On re-entry, `resumePendingHydration()` restarts `pumpSlices` (`nextFile = 0`), pumping all 58 file bodies back into the live document over ~60 frames (`232–292 ms` `FrameRequestCallback` LoAFs because the `0.8 ms` budget at `:741` is checked *after* building a whole file), guaranteeing that the **next room leave pays the full 105k teardown all over again**.
- **Why `aria-hidden` chunk windowing still cost `77,541` `AXNodes` and `~19s` of renderer AX**:
  - `content-visibility: auto` keeps skipped subtrees in the AX tree by CSS Contain spec, forcing Blink to compute style even for unlaid-out chunks (`style` rose `3.2×` from `6.2s` sighted to `19.9s` in `chromium-a11y`).
  - `aria-hidden="true"` marks nodes `ignored` in `AXObjectCacheImpl` rather than preventing `AXObject` allocation, and **toggling `aria-hidden` on 64-row `.sig-vd-hunk-chunk`s during scroll (`syncHunkChunkAxWindow`, `:523-544`) triggers expensive subtree un-inclusion / re-serialization storms (`SerializeLifecycleStage = 8.1s`)**.

### C. Root Cause #2 — Modal `Omnibar` (`dialog.showModal()`) Over a 73k-Node Document (`1,535–1,795 ms` Freeze)
All three models independently nailed why `omnibar:search` froze `firefox-a11y` for `1,535–1,795 ms` at `71k–73k` DOM elements:
- [ModalDialog](file:///Users/ember/sig/sig-v2/apps/web/src/spine/primitives.tsx#L215-L220) calls native `dialog.showModal()`, which marks the entire background `#document` **inert**.
- In both Blink (`InertSubtreesChanged()` -> `crbug.com/40237638`, `crbug.com/517591953`) and Gecko (`DocAccessible` inert state pruning), `showModal()` and `close()` trigger **whole-document `RecalcStyle` + AX state invalidation across all `73,000` background nodes**, while `ModalDialog` *already* implements its own `Tab` focus-wrap and `Escape` handler!
- **Consensus fix**: Replace `showModal()` on transient pickers (`Omnibar`, non-security modals) with top-layer `popover="manual"` + `role="dialog" aria-modal="true"` + scrim backdrop (reserving `showModal()` strictly for WebAuthn/passkey step-up).

### D. Root Cause #3 — Dual-Store Folding, Undebounced Loom Narrow, and Broken `VirtualizedCodeView`
- **Single-Fold Worker Authority**: Eliminate the duplicate main-thread `NormalizedWorkspaceStore.applyEventsBatch` ([live-layer.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/effect/live-layer.ts#L86), [store.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/store.ts#L263-L312)); keep a single authoritative replica fold in a Worker and ship coalesced per-frame entity/slice patches to `CrRendererMain`.
- **Loom Narrow Debounce**: [LoomRoom.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/rooms/loom/LoomRoom.tsx#L212-L225) fires `ops.narrowTopics(q)` on **every keystroke** with `0 ms` debounce and refetches on every `messagesVersion` bump anywhere in the workspace.
- **`VirtualizedCodeView` (`<button>` per line)**: [VirtualizedCodeView.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/diff/VirtualizedCodeView.tsx#L34-L108) mounts a recycled virtual window of `<button id="code-line-N">` elements—breaking offscreen `Cmd+F`, breaking multi-line copy, and announcing every line of source code to screen readers as a `"button"`.

### E. Product UX & `apps/site` Structural Consensus
1. **Broken `BriefStudio` → Workspace Handoff**:
   - Sends up to 1,200 chars of user prompt in `?brief=...` URL query params (contradicting [BriefStudio.tsx](file:///Users/ember/sig/sig-v2/apps/site/src/site-home/home/BriefStudio.tsx#L10)'s `"Nothing is sent anywhere from this page"` comment and leaking into server logs / browser history).
   - Once inside `WorkspaceShell`, `"Post as Loom Handoff →"` creates a chat thread without selecting it (`WorkspaceShell.tsx:387-396`), `"Edit in Loom Composer"` focuses the reply input without transferring the brief (`:627-640`), and sending *any* unrelated Loom message wipes `pendingBrief` (`LoomRoom.tsx:118`).
2. **Fragmented Object Ownership & Multi-Place Launchers/Actions**:
   - Steering is duplicated in 5+ surfaces; task/sprint/spike creation in 6 forms; merge approval in 3 places (`ReceiptCard` with Cold Blind Stage-1 + reservation acks vs. `Omnibar` canned `'Approved via omnibar'` vs. `Inbox`); export in 2 places (`ReceiptCard` + `Settings`); `WishStatusAndActionsBar` mounted simultaneously across Loom, Inbox, and Reviews without a canonical home; `WorkflowsPane` / Views Studio buried inside `Settings`.
   - Raw hash IDs (`mrg_...`, `th_...`, `obs_check_...`) leak into primary headings, `aria-label`s (`Review ${id()}`), and free-text admin forms where entity pickers belong.
3. **`apps/site` (`39,156` LOC)**:
   - **Zero static HTML / SSR prerendering**: pure client-rendered SPA (`DocsPage-*.js` `196 KB`, `HomePage-*.js` `167 KB`, essay prose compiled into JS bundles), hurting SEO, curl/agent readability, link previews, and LCP.
   - **Split-brain design systems & CSS-in-TS**: `--sg-*` (`site-home`) vs `--sr-*` (`site-research`), `PublicChrome` vs `ResearchFrame`, `SiteLink` vs `ResearchLink`, **6 font families (~15 font files)**, and runtime `<style>{siteStyles(...)}</style>` string injection (`1,031+` LOC in `public-chrome-styles.ts` / `pricing-styles.ts` + 16 style strings in `HomePage.tsx`).
   - **Duplicate calculator UIs** (`ScalingCalculator.tsx` `883` LOC vs `FleetCalculator.tsx` `417` LOC over shared `public-calculator/model.ts`) and **forked router** (`apps/site/src/runtime/router.ts` vs `apps/web/src/runtime/router.ts`).

---

## 2. Sharp Disagreements & Traps Caught Across Models (Convenor Arbitration)

### Disagreement 1: How to Represent the 21,000-Row Retained Diff in DOM?
- **Astra & Fable (`<pre>` Text-Run Chunks — ~1,050–2,000 total DOM nodes)**:
  - Render each 64-row hunk chunk as paired `<pre class="sig-vd-col" data-side="old">` + `<pre class="sig-vd-col" data-side="new">` blocks containing **one `\n`-joined `#text` node per side**, painted via `CSS.highlights` `StaticRange`s (tokens + intraline diffs) and CSS `linear-gradient` row backgrounds, with O(1) `(y - chunkTop) / 22` pointer hit-testing for the single roving comment button and chunk-splitting only at open inline comment/edit rows.
- **Opus (`hidden="until-found"` File Text Blobs + LRU `3,000`-Row Element Hydration)**:
  - Render unvisited files as `<div hidden="until-found">` single-text-node blobs that synchronously hydrate 1-element-per-row DOM on `beforematch` or scroll, evicting oldest files back to blobs via an LRU cap of `3,000` rows.
- **Convenor Verdict — Adopt Astra/Fable's `<pre>` Text-Run Chunks (with Astra's Copy & Anchor Safeguards); Reject `hidden="until-found"` LRU Dehydration for Primary Diff/Code**:
  - **Why Opus's `hidden="until-found"` LRU traps**: In both Blink and Gecko, `hidden="until-found"` applies a hidden display lock that **excludes unhydrated files from cross-file `Cmd+A` / Shift+Click range selection**, forces synchronous DOM construction inside `beforematch` / fast scrollbar scrubs, and still leaves `3,000–9,000` row elements to manage.
  - **Why `<pre>` Text-Run Chunks win cleanly (and two traps Fable missed that Astra caught)**:
    1. Because `VirtualizedDiffViewer` already uses `white-space: pre` (horizontal scroll, zero soft wrap) and fixed `22px` line-height, paired 64-line `<pre>` columns align row-for-row identically to `.sig-vd-split` while cutting `21,000` rows from **`105,109` elements / `77,541` `AXNodes` to `~1,400` elements (`75×` reduction)** — all permanently resident, selectable, and searchable with **zero** `aria-hidden` windowing and **zero** hydration/dehydration churn!
    2. **Trap Fable missed (caught by Astra + Soak §2.4)**: Fable suggested deleting `data-select-side` and relying purely on column selection, and keeping `content-visibility: auto` on chunks. In Firefox 153, `Selection.toString()` omits skipped `content-visibility: auto` subtrees, AND a user dragging diagonally from left `<pre>` in chunk 1 to right `<pre>` in chunk 2 can span columns unless `data-select-side` + model-backed `extractDiffSelectionText` (mapping `(textNode, utf16Offset) -> (file, side, line)`) are kept! Keep both: they are ~30 lines of pure O(1) offset math and guarantee 100% single-side copy fidelity across both engines.

### Disagreement 2: Room Parking (`content-visibility: hidden` Lock-Only vs. Detach-to-Fragment)
- **Fable**: Replace `detachedFrag.appendChild(bodyEl)` with pure `[data-parked] { content-visibility: hidden }` on the room host, **crucially without flipping `inert`, `hidden`, or `aria-hidden`** (since `inert` is an inherited computed-style bit in Blink that triggers 105k-node restyle, whereas `DisplayLockContext` already suppresses focus, hit-testing, find, and AX).
- **Opus & Astra**: Pointed out that `content-visibility: hidden` retains layout/frame memory across all visited rooms and still pays AX subtree pruning on lock, whereas once room DOM is bounded to `<2,000` nodes (via `<pre>` text-run chunks) **and** the `833` `tid()` attribute-mutation bindings are deleted, parking is `<2 ms` either way.
- **Convenor Verdict — Combine Both**:
  1. Extract **one** `<KeepAlivePane>` in `spine/` (deleting the duplicate in `RunsRoom.tsx:1324-1386`) that **restores `document.activeElement` focus** as well as scroll.
  2. Delete the `833` `tid()` (`roomActive() ? ... : undefined`) dynamic attribute/ID mutations (Opus's catch—see §3 below) and scope Playwright selectors via `[data-keepalive-surface="..."]` instead.
  3. With `<pre>` text-run chunks keeping every room under `~2,500` elements, `[data-parked] { content-visibility: hidden }` (without redundant `inert`/`aria-hidden` flips, and with `restoreSubtreeScrolls` avoiding synchronous layout reads) achieves `<1 ms` room switches while preserving native scroll offsets natively in Blink and Gecko!

### Disagreement 3: Single-Worker vs. Two-Worker Browser Replica Topology & Priority
- **Fable**: Ranked single-fold worker migration as **P1** because steady-state WS volume (`~20–24` frames/sec/page) was small compared to DOM/AX spikes.
- **Opus**: Ranked synchronous main-thread fallback elimination as **P0**, proving that `offloaded()`'s `releaseIdle` (`reactive-store.ts:160-172`) unprimes `readiness` and `collisions` on room leave and **falls back to synchronous full-store `readinessNow()` / `collisionsNow()` on re-entry**, while `inlineEngine.invalidate()` (`worker-bridge.ts:696`) forces **synchronous main-thread `buildOmnibarEntries(store)` index rebuilds on every Omnibar keystroke** (`1,444 ms` `procMs` in `firefox-a11y`!). Opus proposed putting the single fold inside `live-ingest.worker`.
- **Astra**: Caught a critical flaw in putting heavy projections inside the ingest/replica worker: **a multi-hundred-millisecond diff lex, Tantivy/Omnibar build, or Sugiyama layout on the replica worker would head-of-line block WebSocket frame ingestion, ACK reconciliation, and cursor advances!** Astra proposed a **2-worker split**:
  1. **`replica.worker` (Authoritative State & Fast Deltas)**: Owns WebSocket/HTTP `/events`, ordered `WorkspaceFold`, optimistic `op_id` overlay reconciliation, and O(C) entity/slice `FramePatch` emission paced to `rAF`.
  2. **`analysis.worker` (Cancellable Heavy Compute)**: Runs cancellable diff parsing/lexing, Sugiyama DAG layout, and historical bundle/cut queries over immutable snapshots/inputs.
- **Convenor Verdict — Opus + Astra Synthesis**:
  - **P0 (Immediate)**: Kill synchronous main-thread fallbacks (`readinessNow`, `collisionsNow`, `searchNow` on `CrRendererMain` -> stale-while-revalidate over Worker; incremental `OmnibarIndex`).
  - **P1 (Architecture)**: Adopt **Astra's 2-Worker Split (`replica.worker` + `analysis.worker`)** with **Opus's `rAF`-paced `FramePatch` subscription protocol** so `CrRendererMain` holds zero `NormalizedWorkspaceStore` replica AND heavy analysis never stalls live replication.

### Disagreement 4: Information Architecture (`Runs` Subviews vs. Top-Level `Plan` & `Studio`)
- **Opus**: Promote `Plan` (`Tasks`, DAG, `Scopes`/Territory) to a top-level room (currently buried under `Runs` while `RunsRoom` resets to `Fleet` on every nav click!) and move `Workflows` + `Views Studio` out of `Settings` into `Plan`/Studio.
- **Fable & Astra**: Keep top-level nav compact, unify the 6 scattered work-launchers into **one `"Start Work"` composer**, give **Outcome Wishes** a first-class home, promote **Preview** to a direct sibling tab on Run & Review, turn `ReviewsRoom` into a **full-height 3-pane workbench** (removing the `560px` diff porthole and nested vertical scrollers), and narrow `InspectorDrawer` to a read-only peek with `"Open in <Room>"` instead of a second `RunsRoom`.
- **Convenor Verdict**: Fix `WorkspaceRoot.tsx:471` immediately so `Runs` preserves its active subview; extract **Workflows & Views Studio** out of `Settings` (it is a coding studio, not account config!); make `ReviewsRoom` a full-height 3-pane workbench (`Queue | File Rail | Diff/Preview/Checks`); and enforce **Single-Owner Action Surfaces** (`Inspector` = read-only peek + jump; `Omnibar`/`Inbox` = deep-link into `ReceiptCard` when Cold Blind / reservation gates apply rather than bypassing review ceremony with `'Approved via omnibar'`).

---

## 3. Unique High-Value Catches by Each Model Family (Why Multi-Family Paid Off!)

### Unique Catches by `GPT-6.2 Astra (xhigh)`
1. **`createDeferredMount`, `createChunkedMount`, and `createSteppedMount` are synchronous no-ops!** ([motion-guard.ts](file:///Users/ember/sig/sig-v2/apps/web/src/runtime/motion-guard.ts#L126-L133), [frame-scheduler.ts](file:///Users/ember/sig/sig-v2/apps/web/src/runtime/frame-scheduler.ts#L619-L622)): Verified directly—`createDeferredMount` literally returns `() => true` and `createSteppedMount` returns `() => target`! Every caller (`RunsRoom` `evidenceReady`/`turnsReady`, `ReviewsRoom` `roomStage`, `InboxRoom` `paneStage`, `InspectorDrawer`) believes secondary panes are frame-sliced when all of them mount synchronously inside the room-switch click.
2. **Exact identity of `spine-CTUA5WYu.js:tr` (`424ms` / `967ms` LoAF)**: Inspected the built asset and proved `tr` is **SolidJS's delegated DOM event dispatcher**, explaining why completely different room clicks (`loom`, `tasks-dag-scopes`, `inspector:hop-inbox`) all attributed their synchronous effect + DOM/AX teardown cost to `spine-*.js:tr`.
3. **`FleetCalculator` / `public-calculator/model.ts` `rho = 1` mathematical discontinuity** ([model.ts](file:///Users/ember/sig/sig-v2/apps/site/src/public-calculator/model.ts#L755-L760)): Verified directly—for `0 < rho < 1`, `avgWaitTimeSeconds` approaches `+∞` as `rho → 1`, then at `rho == 1.0`, `excessPerSec = arrivalRate - c * serviceRate == 0`, so wait time **snaps discontinuously to `0` seconds** (and caps at `300s` above saturation)!
4. **Public site vs. `sigd` claim drift**: Caught `PlatformPage.tsx:359` and `docs-architecture.tsx:300` advertising `train_checks` where `sigd` actually records `"check_run"`, plus `apps/site/dist/index.html` preloading the generated MCP-tools chunk solely because `routes.ts:1` imports `MCP_TOOL_COUNT` from `@superintelligent/sdk`.
5. **Unrelated Loom reply erases `pendingBrief`** ([LoomRoom.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/rooms/loom/LoomRoom.tsx#L118)): Any message sent in Loom calls `session.clearPendingBrief()`, deleting an unsubmitted `BriefStudio` draft!

### Unique Catches by `Claude Fable 5.2`
1. **Why Active-A11y cells hit `0` Loom interactions (`LoomRoom` 5-step VSync ladder starvation)**: Unlike `createSteppedMount`, `LoomRoom.tsx:1150-1166` runs a real 5-frame rAF ladder (`composerReady={stage() >= 3}`, `SpecEditorPane` at `stage() >= 4`) combined with `tid()` hiding `data-testid="thread-reply-input"` until active+mounted. Under 1s active-A11y frames, the composer doesn't exist for several seconds after clicking Loom—starving both Playwright and fast human typists!
2. **Dead CSS parking vs. DOM reparenting + Blink `inert` style-invalidation bug**: Caught `spine.css:10-32` declaring `content-visibility: hidden` to retain `LayoutObject`s while `WorkspaceShell.tsx:122` immediately detaches the DOM anyway, plus cited **Chromium bugs `40237638` & `517591953`** proving that `inert` flips and `dialog.showModal()` mark the entire `#document` root for style recalculation.
3. **Omnibar focus-drop bug** ([omnibar.ts](file:///Users/ember/sig/sig-v2/apps/web/src/state/workspace/omnibar.ts#L177-L185)): `closeOmnibar` restores focus to `trigger`; when `execute()` switches rooms, `trigger` is inside the newly hidden/detached room, so `focus()` silently fails and drops screen-reader/keyboard focus to `<body>`.
4. **Three competing rAF queues bypassing `FrameScheduler` budgets**: `FrameScheduler`, `motion-guard`'s `scheduleNextVsync`, and raw `requestAnimationFrame` run independently in the same VSync without sharing `frameSpent`.
5. **Silent `.slice(0, N)` data truncation in governance views**: `SpecEditorPane.tsx:293` silently truncates `"Diff vs. Ratified"` at `.slice(0, 512)` diff parts (a governance correctness bug—the bottom of a spec diff vanishes without warning!), alongside silent caps at 16/32/64 across Loom and SpecEditor.
6. **Model-free Firefox `content-visibility: auto` selection fix**: On `selectionchange` with a non-collapsed range, set `content-visibility: visible` only on `.sig-stream-chunk` / `.sig-message` nodes intersecting the `Selection` range (clearing on collapse), restoring `content-visibility: auto` layout savings to Firefox!

### Unique Catches by `Claude Opus 5.5`
1. **`833` `tid()` dynamic attribute/ID mutations on every room switch**: Counted `833` `tid(...)` (`roomActive() ? id : undefined`) bindings + `85` active ternaries + `ReviewsRoom.tsx:43-58` `querySelectorAll` `dataset.testid` loops—including toggling `id` attributes on inputs/scrollers (`LoomRoom.tsx:144`, `RunsRoom.tsx:542`, `VirtualizedDiffViewer.tsx:1797`), which forces Blink `AXObjectCacheImpl` relation target re-resolution (`for`, `aria-controls`, `aria-labelledby`) across rooms on every switch!
2. **Synchronous full-store main-thread fallbacks hiding inside `offloaded()` & `OmnibarIndex`**: Caught `offloaded()`'s `releaseIdle` (`reactive-store.ts:160-172`) unpriming `readiness` and `collisions` on room leave so the next read synchronously runs `computeWorkspaceReadiness(store)` / `store.computeFootprintCollisions()` on `CrRendererMain`, AND `noteDelta` nulling `inlineEngine.index` (`worker-bridge.ts:696`) so `search()` (`<= 1,500` entries) synchronously rebuilds `buildOmnibarEntries(store)` on the main thread during typing (`1,444 ms` `procMs` in `firefox-a11y`!).
3. **`launchBriefThread` forgets `nav.selectThread(id)` + `setSurface('runs')` wipes `Tasks`/`Scopes`**: Verified at `WorkspaceShell.tsx:387-396` (creates handoff thread, switches to Loom, leaves old thread selected!) and `WorkspaceRoot.tsx:471` (`if (next === 'runs') setRunsView('fleet')`, destroying subview state on every nav click).
4. **Gecko Cycle Collector (`nsCCUncollectableMarker`) exposure of `detachedFrag`**: Identified why `firefox-default` (even *without* CtW a11y!) suffers `2.3–3.05s` `rafDeltaMs` gaps outside `renderTurnMs`: detaching `250k` nodes into a JS-held `DocumentFragment` removes them from the displayed document's `nsCCUncollectableMarker` fast path, exposing all `250k` nodes to Gecko Cycle Collector graph traversal!
5. **`HomePage.tsx` Hero parallax `e.offsetX` bug & H1 motion** ([HomePage.tsx](file:///Users/ember/sig/sig-v2/apps/site/src/site-home/HomePage.tsx#L140-L177)): `onPointerMove` computes `e.offsetX / w` where `offsetX` is relative to whichever nested child element (`<a>`, `<button>`, `<textarea>`) the cursor crosses—causing the hero parallax to jump discontinuously across child boundaries while translating the `<h1>` copy under the reader's pointer!

---

## 4. Unified Master Action Plan (`P0` → `P1` → `P2`)

### Phase `P0` — True `120Hz` Browser Physics & Broken-Flow Blockers (`apps/web`)
1. **P0.1 · Falsifiable 120Hz Soak Harness & Attribution (`persvati-lan`)**:
   - Add a blank-page contention noise-floor cell, a **1-worker strict `120Hz` gate** (`rAF p95 <= 8.33ms`, `p99 <= 16.7ms`, `nonFatalActionErrors == 0`, matched `loomInteractions` across sighted + active-A11y), `performance.measure` marks around room switches/mounts, and Firefox Profiler (`DOM`, `Styles`, `Reflow`, `CC`, `GC`) capture alongside the 4-worker stress soak.
2. **P0.2 · Shared `<TextRunDocument>` Primitive (`VirtualizedDiffViewer`, `VirtualizedCodeView`, Sealed `LiveStreamConsole` Chunks)**:
   - Replace `105,000` per-row diff elements and `<button>`-per-line `VirtualizedCodeView` with paired 64-line `<pre>` text-run chunks (`1` `#text` node per side per chunk, `CSS.highlights` `StaticRange`s + `linear-gradient` diff row backgrounds, O(1) `(y - top) / 22` hit-testing for 1 roving action/comment button, chunk split only at open inline threads/edits, and preserved model-backed single-side `extractDiffSelectionText`).
   - Delete `syncHunkChunkAxWindow`, `rowNodes` (`new Array(21000)`), `parkDetachedBodies`, and the 60-frame re-entry `pumpSlices` loop. Restore Firefox `content-visibility: auto` on Loom/stream chunks using Fable's `selectionchange` intersection unlock.
   - **Gate**: Peak DOM `<= 6k` elements (down from `105k`), Chromium `AXNodes <= 5k` (down from `77.5k`), cold bottom-of-diff `window.find <= 100ms` (down from `2,551ms`), `0` `aria-hidden` scroll mutations, `4/4` copy + find contracts green.
3. **P0.3 · Unified `<KeepAlivePane>`, Static Room-Scoped Test IDs & Single Frame Clock**:
   - Consolidate `WorkspaceShell.tsx` and `RunsRoom.tsx` into one `<KeepAlivePane>` using `[data-parked] { content-visibility: hidden }` (no `detachedFrag` reparenting, no `inert`/`aria-hidden` subtree flips, layout-free scroll + **focus** restoration).
   - Delete the **`833` `tid()` dynamic attribute/ID bindings** (`roomActive() ? ... : undefined`) and `ReviewsRoom.tsx:43-58` DOM walk; scope E2E locators by `[data-keepalive-surface="..."]`.
   - Delete the fake no-op `createDeferredMount` / `createChunkedMount` / `createSteppedMount` wrappers, mount Loom's composer on frame 1 (fixing the `0` `loomInteractions` A11y bug), and route all `scheduleNextVsync` / raw `rAF` work through `FrameScheduler`.
4. **P0.4 · Non-Modal Top-Layer `Omnibar` + Zero Synchronous Main-Thread Store Fallbacks**:
   - Switch `Omnibar` (and non-passkey dialogs) from `dialog.showModal()` to `popover="manual"` + `role="dialog" aria-modal="true"`, and focus the destination surface after `execute()` instead of the hidden opener.
   - Remove synchronous main-thread `readinessNow()`, `collisionsNow()`, and `buildOmnibarEntries()` rebuilds on `CrRendererMain` (keep `offloaded()` last-good value primed across room switches; route all Omnibar searches to the worker; debounce Loom `narrowTopics` by `100ms` with `AbortController` and drop global `messagesVersion` refetching).
5. **P0.5 · Immediate Flow-Breaker Fixes**:
   - Fix `BriefStudio` handoff: pass brief via `#brief=` fragment or same-origin `sessionStorage` draft token (never `?brief=` query string), call `nav.selectThread(id)` in `launchBriefThread`, copy brief text on `"Edit in Loom Composer"`, and bind draft clearing strictly to its own draft ID rather than unrelated Loom replies.
   - Remove `if (next === 'runs') setRunsView('fleet')` in `WorkspaceRoot.tsx:471`; replace all silent `.slice(0, 512)` / `.slice(0, 16)` truncations in `SpecEditorPane` and `LoomRoom` with `ShowMore`.

### Phase `P1` — Core Product Loop, Single-Fold Worker Topology & UX Craft (`apps/web` + `packages/sdk`)
1. **P1.1 · Two-Worker Authoritative Replica (`replica.worker` + `analysis.worker`)**:
   - Move `NormalizedWorkspaceStore` + ordered replication into `replica.worker`, emitting `rAF`-paced `FramePatch` batches for observed entity cells only; isolate heavy cancellable compute (diff lexing, Sugiyama DAG, archive cuts) in `analysis.worker`.
2. **P1.2 · Cohesive Loop IA & Single-Owner Surfaces**:
   - **One `"Start Work"` composer** replacing the 6 disparate task/sprint/spike forms.
   - **Full-height 3-pane `ReviewsRoom` workbench** (`Queue | File Rail | Full-Height Diff / Preview / Checks`), removing the `560px` diff height cap and nested scrollers; promote **Live Preview** to a first-class sibling tab on both Run and Review.
   - **Canonical object homes**: Give **Outcome Wishes** a dedicated home/list; extract **Workflows & Views Studio** out of `Settings` into its own top-level Studio/Plan surface; make `InspectorDrawer` a clean read-only peek + `"Open in <Room>"` (1 steering owner, 1 approval ceremony that never bypasses Cold Blind / reservation gates).
3. **P1.3 · Human-First Naming, Entity Pickers & Object Co-Presence**:
   - Replace raw hash IDs in headings/`aria-label`s with human titles + `@callsigns` (IDs in secondary copy pills), unify route/nav/chord nouns (`Loom`, `Runs`, `Reviews`), replace raw ID/path/seq text inputs with contextual entity pickers, fix the doubled `role="alert" aria-live="assertive"` sink, add WCAG 2.1.4 single-key shortcut toggle, and add live per-spec / per-review co-presence indicators.

### Phase `P2` — `apps/site` Static Prerendering, Design-System Unification & Accuracy (`apps/site`)
1. **P2.1 · Build-Time Static HTML Prerendering + Markdown/Generated Docs**:
   - Prerender all marketing, docs, research, blog, and legal routes to static HTML with per-route `<title>` / OpenGraph metadata, hydrating only interactive islands (`BriefStudio`, unified `Calculator`, `HeroField` / `DiscoveryLoop`).
   - Split the `196 KB` monolithic `DocsPage` into per-slug Markdown + build-time generated `sig-cli` / `sigd` / MCP reference pages; import `MCP_TOOL_COUNT` from a zero-weight build constant instead of pulling `mcp-tools.generated` into `<link rel="modulepreload">`.
2. **P2.2 · Single Design System, Static CSS & 3 Font Families**:
   - Unify `--sg-*` and `--sr-*` tokens, merge `ResearchFrame` + `ResearchLink` into `PublicChrome` + `SiteLink`, move all `25` runtime `*_CSS` template strings (`siteStyles(...)`) into Vite `.css` modules (`0` runtime `<style>` tags), and cut 6 font families (~15 files) down to **3** (1 display/sans, 1 editorial serif, 1 shared mono with `apps/web`).
3. **P2.3 · Unified Calculator, Shared Router Grammar & Hero Polish**:
   - Merge `ScalingCalculator` and `FleetCalculator` into one calculator UI with two modes, **fix the `rho = 1.0` `0s`-wait discontinuity in `public-calculator/model.ts:758`**, cap `MAX_AGENTS` to a realistic bound (not `8,000,000,000`), share URL route grammar with `apps/web` (eliminating same-origin `WorkspaceHandoff` interstitials via proper edge routing), align `"Merge Train"` vs `"Reviews"` terminology + `"check_run"` receipt names, and fix `HomePage.tsx`'s `e.offsetX` parallax jump + `<h1>` translation.
