# Retained Semantic Rows, Engine-Skipped Chunks: A Browser-Physics Monograph on the `sig-v2` Scrollback Dilemma

*Independent blinded analysis — Claude Fable 5.2. Sources: read-only inspection of `/Users/ember/sig/sig-v2/apps/web/src`, primary-source research via `research.py`, and my own engine-internals knowledge.*

**Nothing in this document was measured.** The repository was read-only and I ran no build, so every number marked `[est]` is a reasoned estimate to be replaced by a trace. Evidence tags:

- `[src]` — verified by reading `apps/web/src` this session.
- `[ref]` — verified this session against a spec, bug tracker, engine source or vendor post.
- `[eng]` — my own knowledge of Blink/Gecko internals, not re-verified this session.
- `[est]` — an estimate, not a measurement.

---

## PART 1 — First-Principles Architecture Under Hard Constraints

### 1.1 Feasibility: what `p99.99 < 2.0 ms` can and cannot mean

At 360 Hz a vblank is 2.78 ms. p99.99 allows one slow frame in 10,000: one every 27.8 s at 360 Hz, one every 83 s at 120 Hz. **No web application can literally hold that end-to-end on Blink and Gecko with assistive technology active.** These are the irreducible tails:

1. **Garbage collection.**
   - V8's young-generation scavenge is a stop-the-world pause that is routinely around or above a millisecond; major-GC finalization is an atomic pause of several milliseconds `[eng]`.
   - SpiderMonkey's nursery collections and incremental slices behave the same way; its default slice budget is itself larger than 2 ms `[eng]`.
   - An app that allocates at all (strings from a PTY, DOM wrappers) will GC more often than once per 28 s.
2. **Accessibility serialization.**
   - Chromium keeps a full copy of the accessibility tree in the browser process and must push every change "right away"; it "can't be computed lazily" `[ref: Chromium "How Chrome Accessibility Works, Part 2"]`.
   - Blink's own accessibility README says this architecture "incurs significant costs in terms of UI jank, performance, and memory usage" `[ref: blink/renderer/modules/accessibility README]`.
   - Gecko's Cache the World moved to the same push model `[ref: Jantrid, "Cache the World"]`.
   - With VoiceOver, NVDA or JAWS attached, every DOM mutation carries a main-thread tax the page cannot schedule.
3. **Discrete whole-document operations.** `Cmd+F`, `Cmd+A`, a first mount of 20,000 lines, a theme change and a pane-width change are each O(document) in style, layout or both. None fits in 2 ms; they can only be sliced or made rare.
4. **IPC and OS scheduling.** Mojo/IPDL hops, GPU-process frame submission, thread wake-up latency and efficiency-core migration all have tails above 2 ms that no page controls. Built-in macOS displays also stop at 120 Hz.

**What is controllable** is main-thread work attributable to the app: JS, the scope of style recalc, the scope of layout, and the scope of paint invalidation.

**The decisive fact is that scrolling is the one high-frequency interaction that need not touch the main thread.** Both engines scroll on the compositor (Chromium `cc`, Gecko APZ + WebRender) as long as the content already exists as laid-out DOM `[eng]`. Every design in which JavaScript must run to fill rows before the next scroll frame has moved its hottest path onto the thread with the worst tails. Retained DOM is therefore the *strongest* available frame-time strategy for scrolling, not a concession.

**The honest Pareto frontier, stated as an SLO:**

| Class | Examples | Achievable target |
|---|---|---|
| Compositor-driven frames | wheel, trackpad, thumb scroll over retained content | Display rate. Main-thread work ≈ 0 in Blink; bounded display-list work in Gecko. |
| Steady-state main-thread frames | PTY append, typing, hover, store deltas | App-attributable work p99 ≤ 2 ms, excluding GC and AT serialization. |
| Discrete interactions | room switch, find, select-all, deep link, first mount, resize | An INP-style budget (≤ 50 ms each), sliced where the engine allows. |
| GC / AT / OS tails | — | Minimised by allocation discipline and mutation locality. Never zero. |

The existing cooperative scheduler budgets 1.15 ms per frame (`FRAME_QUANTUM_MS`, `runtime/frame-scheduler.ts:22`) `[src]`. That is the right instrument for the second row and is irrelevant to the others. Any document claiming literal p99.99 < 2 ms with VoiceOver on is describing a benchmark, not a product.

### 1.2 Six physical laws that determine the design

**Law 1 — Selection, find and the AX tree are functions of the DOM.** `window.getSelection()` endpoints are (node, offset) pairs. Blink's `TextFinder` and Gecko's `nsFind` walk DOM text. `AXObjectCacheImpl` and `DocAccessible` mirror DOM nodes. Content that is not in the DOM does not exist for any of them. Requirement 3 therefore forces all scrollback text to be in the DOM, in document order, all the time.

**Law 2 — DOM existence is cheap; per-node layout and style are what cost.**
- Forty thousand nodes (20,000 line elements, each with one text node) is a small document by engine standards.
- 300,000 nodes (the same lines with gutters, cells and token spans) is not.
- The lever is nodes per row, not rows.

**Law 3 — A block container relays out in O(children).** Appending one child to a 20,000-child block makes the block-layout algorithm revisit every child, even when each is a cache hit `[eng]`. At 20,000 children that is on the order of a millisecond or more per append `[est]`, which breaks the steady-state budget. Rows must therefore sit in intermediate containers with layout containment, so a mutation's cost is O(chunk) plus O(number of chunks). Chunking is physically necessary for mutation locality, quite apart from any wish to skip rendering.

**Law 4 — Only the engine can measure text.** JS estimates of wrapped height (`measureText`, WASM shaping) are forbidden by requirement 4 and wrong under zoom and font fallback regardless. Wherever height is unknowable in advance, the design must let the engine lay out and then absorb the error with native scroll anchoring (`ScrollAnchor` in Blink, `ScrollAnchorContainer` in Gecko). Wherever height is deterministic (monospace, no wrap, fixed line height), it should be stated exactly in CSS units so there is no error to absorb.

**Law 5 — Engines skip work at containment boundaries.** `contain: layout style paint` bounds invalidation. `content-visibility: auto` additionally skips style, layout and paint for off-screen subtrees, while the spec requires the content to remain available to find-in-page, tab order, focus and selection `[ref: MDN, CSS Containment 2]`. The second is an optimisation whose per-engine behaviour must be verified; the first is unconditional.

**Law 6 — Semantics need elements.** A row that is clickable, focusable, announced as "added line 113" and painted edge to edge must be an element. Text ranges cannot carry roles, focus, hit-testing, borders or full-width backgrounds.

### 1.3 The architecture: retained semantic rows in semantically bounded chunks

From those laws:

- **Unit of DOM** — the semantic row: one message, one log line, one diff line. It is created once, never recycled, never repositioned by JS, and laid out in normal flow.
- **Unit of containment** — a semantic chunk: one message, one hunk or file section, one sealed run of log lines. It carries `contain: layout style paint` always, and `content-visibility: auto` plus `contain-intrinsic-block-size: auto <value>` where the engine's behaviour is verified. The value is exact where arithmetic allows and a remembered size or estimate elsewhere.
- **Scroller** — a native `overflow: auto` element with scroll anchoring on. No JS scroll position, no spacer math, no `ResizeObserver` compensation.
- **Decoration** — applied lazily on approach by one shared `IntersectionObserver` per scroller. Text nodes are never replaced after creation, so live `Range` endpoints stay valid.
- **Copy** — a `copy` handler that normalises: it reads the native `Selection` range, maps the endpoints to model coordinates through `data-*` attributes, and writes `text/plain` from the model. Selection itself stays native; only clipboard bytes are app-defined.

This is the inverse of the live code. Today every content scroller sets `overflow-anchor: none` and `contain: strict`, and JS owns geometry (`spine.css:70`, `diff-workbench.css:73`, `stream-console.css:5`, `RunsRoom.tsx:134`) `[src]`.

#### (1A) 1,000+ rich messages and turns — `LoomRoom`, `RunsRoom`

**Structure.** One `<article>` per message inside a `role="feed"` or plain list. Each has a heading (author and time) so VoiceOver's rotor and NVDA's `h` key traverse messages. Body is ordinary semantic HTML: `<p>`, `<pre><code>`, `<a>`, `<details>`.

**Cost model.** The danger at 1,000 messages is framework instantiation, not layout. A reactive Solid component per message with pills, citations and action bars costs on the order of 0.1–0.5 ms each `[est]`, so 100–500 ms to mount everything. `content-visibility` does not help here, because it skips layout and not JS. The fix is to make historical messages inert:

- A worker renders markdown to an allow-listed HTML string (escape everything; emit only known tags).
- The main thread instantiates it with one `innerHTML` or template clone per message, with zero reactive subscriptions.
- Entity pills and citations are plain `<a>`/`<button>` elements with `data-entity` attributes.
- One delegated listener on the scroller handles click, hover and keyboard. Popovers are created on demand.
- Only the streaming tail message is a live reactive component.

**Mount order.** Tail first, giving an immediately useful viewport. Older messages are prepended in idle slices. Native scroll anchoring holds the viewport during prepends in both engines `[eng]`.

**Containment.** Per message, never per group: `content-visibility: auto; contain-intrinsic-block-size: auto 120px`. The `auto` keyword makes the engine substitute the last rendered size once a message has been laid out `[ref: WICG contain-intrinsic-size explainer]`. Error is therefore one message at a time, not a group at a time.

**Actions.** A thousand messages is few enough for real per-message controls. One `<button aria-haspopup="menu">` per message builds its menu on open and is revealed by `:hover` and `:focus-within`. That is 1,000 buttons in the tree, each reachable by Tab, rotor and switch control, with no moving parts.

**Tool capsules.** Collapsed content stays in the DOM under `hidden="until-found"`, which the code already does (`RunsRoom.tsx:785–789`) `[src]`. It is supported in Chromium and in Firefox 139+ `[ref: MDN Firefox 139 release notes]`.

**Bottom pin.** The scroller is `display: flex; flex-direction: column-reverse` around a single normal-flow wrapper. The scroll origin is then the bottom and appended content needs no `scrollTop` write `[eng]`.

#### (1B) 20,000+ live PTY lines — `LiveStreamConsole`

**Structure.** `role="log"` scroller → sealed chunks → line `<div>`s. A plain line is one text node. A line with SGR runs has a `<span>` per run, as the existing `syncAnsiSpans` does (`LiveStreamConsole.tsx:18–64`) `[src]`. Spans are correct here because ANSI bold changes glyph advance and needs real `font-weight` (`.sig-ansi-bold`, `stream-console.css`) `[src]`.

**Tail discipline (Law 3).**
- The open tail chunk holds at most 256 line elements.
- The open line, the only one `\r` can rewrite, is its own element. A carriage-return overwrite mutates one short text node and relays out one line.
- When the tail chunk fills it is sealed and a new one opens.
- Per-frame append cost is then bounded by the 256-child tail plus roughly 80 chunk siblings: 0.1–0.4 ms for a few dozen lines `[est]`.

**Sealed chunks.** With `white-space: pre` and a fixed line height, a sealed chunk's height is exactly `lines × row-height`, stated in CSS as `contain-intrinsic-block-size: auto calc(var(--n) * var(--row-h))`. There is no estimation and so no scroll jump, ever, in no-wrap mode.

**Wrap mode.** The worker estimates rows as `Σ ceil(len / cols)`, where `cols` comes from one `ResizeObserver` on a `1ch` probe element. This is integer arithmetic, not text shaping. CJK and emoji deviate, and anchoring absorbs the difference.

**Bursts.** A 10,000-line burst is built as whole sealed chunks, one `innerHTML` each, in scheduler slices. With `content-visibility: auto` and a bottom-pinned view, the off-screen ones are never laid out.

**Fifty streams.** Only visible consoles apply DOM. The worker ring is the source of truth; an inactive console catches up on activation, tail chunk first.

**Eviction.** Drop the whole head chunk in one removal. Do not evict a chunk that intersects the selection; grow the cap temporarily instead.

**Structured event rows** stay real `<button aria-expanded>` rows as today. Their detail lines go in flow under `hidden="until-found"`.

#### (1C) 20,000-line unified and split diffs — `ReviewsRoom`

**Structure.** `<section>` per file with an `<h3>` → hunk chunk → row. A row is one element holding one code cell (unified) or two (split). Each code cell has a single text node.

**Gutters.** Line numbers and `+`/`−` signs are `::before { content: attr(data-n) }` on the cell. Generated content cannot be selected, copied or found, which removes "copies line numbers" at the engine level rather than relying on `user-select`. It is still exposed to assistive technology `[eng]`. Rows also carry an accessible prefix ("added", "removed") so change type is not colour-only.

**Row backgrounds, borders, active-line outline, hover** are ordinary CSS on the row element.

**Split alignment.** Each hunk chunk is a CSS grid, `grid-template-columns: 1fr 1fr`, with each row a subgrid or a two-cell row. If either side wraps, the grid row grows and both sides stay aligned, by layout rather than by JS.

**Inline threads and composers.** These are in-flow rows spanning both columns (`grid-column: 1 / -1`) at their natural height. The fixed 320 px reservation (`INLINE_ROOM_PX`, `VirtualizedDiffViewer.tsx:98`) `[src]` goes away. GitHub's huge-PR write-up reaches the same split from the other direction: deterministic code geometry kept separate from dynamic block geometry, because "all heights known before paint is unachievable for this content" `[ref: GitHub Blog, "Rendering huge pull requests in the GitHub Copilot app"]`. Here the engine performs that separation: code rows are exact, threads are remembered, anchoring absorbs the difference.

**Single-side selection.** On `pointerdown` or `selectstart` in a code cell, latch `data-select-side="old|new"` on the diff root. CSS then sets `user-select: none` on the other side's cells. The native highlight covers one column, and the `copy` normaliser emits exactly those model lines.

**Syntax colour.** CSS Custom Highlights, registered only for chunks near the viewport and capped at a few thousand live ranges per document. The existing `createHighlightScope` already windows registration (`diff-row-dom.ts:84–134`) `[src]`. The existing span path (`appendCode`, `diff-row-dom.ts:210`) `[src]` is the measured fallback. Intraline word-diff marks are real `<span>`s; there are few of them and they carry meaning.

**Interaction.** Roving `tabindex` over rows. The existing key map (arrows, brackets, `c`, `e`, `z`) is kept. One real "comment" `<button>` is rendered into the focused-or-hovered row, so it follows focus as well as hover.

#### (1D) Rooms, panes, spatial sheets, worker planes

- **A pane is a containment root** (`contain: strict`, sized by its parent grid) that owns one scroller. Panes compose as plain CSS grid.
- **Inactive rooms** stay keep-alive under `content-visibility: hidden` + `inert`, as `spine.css:13–31` already does `[src]`. That is correct and stays.
- **A 2×2 Variation Sheet** is a grid of four panes inside a transformed stage. Pan and pinch run as compositor transforms during the gesture. On settle, commit to a discrete zoom step so text is re-rasterised crisply. Each pane's scrollback is the same primitive, with no special mode.
- **Workers** (`live-ingest.worker`, `workspace-compute.worker`) keep doing ANSI parsing, diffing and lexing, and add markdown→HTML and wrap-row estimates. The main thread applies DOM in scheduler slices.

**The authoring surface** is three small things: `<Scrollback>` (scroller, bottom pin, deep-link settle, copy hook), `<Chunk>` (containment and lazy decoration), and content written as ordinary HTML/JSX. No slot pool, no geometry table, no measurement API. The browser is the layout engine.

---

## PART 2 — Adversarial Engine-Internals Critique

### 2.1 Candidate (a): 256-line single-`#text` `<pre>` slabs plus 16-message sections

#### Dimension 1 — `contain-intrinsic-size` scroll-jump physics

**Where (a) is right.** A 256-line no-wrap monospace slab has exactly computable height. With exact intrinsic sizes, thumb-dragging to the bottom and scrolling up produces zero shift. Credit where due.

**Where it fails.** A 16-message `<section>` has unknowable height: 16 messages at 40–2,000 px each.

1. Jump to `#msg-940` and scroll upward. Every section that becomes relevant is laid out as a unit — 16 rich messages in one frame, on the order of 5–15 ms `[est]`. Its height replaces an estimate that may be off by thousands of pixels.
2. Scroll anchoring adjusts the scroll offset by the delta in the same lifecycle, so the viewport content holds still `[eng]`.
3. Three things still go wrong:
   - **The scrollbar thumb.** Document height changed, so the offset-to-thumb mapping changed. During a thumb drag the content under the pointer no longer corresponds to the pointer. This is the "scrollbar dancing" every `content-visibility` write-up reports `[ref: bram.us; edge-cases.com]`.
   - **Smooth and programmatic scrolls miss.** A smooth scroll's destination is computed from placeholder sizes; as real sizes replace them en route, the target moves and the scroll stops short `[ref: csswg-drafts #9833]`. The CSSWG resolved only that the scroll-into-view *target* becomes relevant first `[ref: #9337, cited in #9833]`. Instant jumps therefore need a verify-and-correct pass; smooth scrolls across unmeasured content are unreliable.
   - **Anchoring can be suppressed or disabled.** Blink suppresses anchoring for a frame when a layout-affecting property changes on an ancestor of the anchor node `[eng]`. Gecko disables anchoring on a scroller after a run of consecutive tiny adjustments, a guard against feedback loops `[eng]`. A design that writes inline `contain-intrinsic-size` or height from JS during scroll can trip both.
4. **Live bottom-pinned streaming** adds a race: growth above the viewport, growth at the tail, and a pin-to-bottom write all in one frame. That only works if the pin is structural (reversed-origin scroller or anchor sentinel) and not a `scrollTop` write.

Grouping by 16 makes both the layout spike and the estimate error 16× coarser than per-message containment, and buys nothing. A thousand `content-visibility` elements is not a scaling problem.

#### Dimension 2 — `CSS.highlights` scaling and expressiveness

**Scaling.** The tracker is unambiguous.

- Chromium **325589486**, "Slow performance with many highlights": painting cost was paid per fragment. A 2024 change moved active-name computation into `HighlightRegistry::ValidateHighlightMarkers`, done "once when highlights change" `[ref: issue + commit 3acce1b]`.
- Chromium **479240784**: "Extremely degraded performance with 2000+ ranges" — a production extension reporting unusable performance beyond roughly 500 ranges `[ref]`.
- Chromium **575891830**: "every DOM/style change rebuilds all highlight markers and repaints every highlighted node (cost linear in registered ranges per keystroke)" `[ref: issue title]`.

The last one answers the per-document versus per-layout-object question. **Validation is per document and driven by the registry, not by the unlocked layout tree.** Two consequences follow, both `[eng]` inference from that bug:

- `content-visibility: auto` on a slab does not shield its ranges.
- Any DOM mutation anywhere — a PTY line appended in another pane — re-validates every registered range.

Scaling by registered range count:

| Registered `StaticRange`s | Expected behaviour |
|---|---|
| ~5,000 | Rebuild on the order of a millisecond per mutating frame `[est]` — already most of the budget. |
| ~50,000 | Tens of milliseconds per mutating frame `[est]`. |
| ~250,000 | Unusable while anything streams. |

Registration must therefore be windowed to the viewport, at which point 256-line slabs have gained nothing over per-line text nodes. That is exactly what the live code does today (`createHighlightScope.sync(mountedRows)`) `[src]`.

Gecko is also immature here. The spec's own advice to prefer `StaticRange` exists because live `Range` maintenance is expensive `[ref: css-highlight-api-1 §range invalidation; mdn/content #46513]`.

**Expressiveness.** `::highlight()` accepts only `color`, `background-color`, text-decoration properties, `text-shadow` and stroke/fill colour. The spec restricts highlights to properties that "do not affect layout" `[ref: css-pseudo-4 §3.2; MDN ::highlight]`. Therefore:

- **No full-width row background.** A highlight paints behind text only. It does not extend to the pane's right edge, and an empty line has nothing to paint behind at all.
- **No gutter marker, border, box-shadow or outline.** The active-line outline (`.sig-vd-row[data-active]` box-shadow) `[src]` is inexpressible.
- **No bold, italic or dim.** `font-weight` is layout-affecting. ANSI SGR 1 cannot be rendered.

The workarounds are a parallel absolutely positioned background layer or a 256-stop gradient keyed to `lh`. Both depend on every line being exactly one line-height tall. They break on soft wrap, on fallback fonts with taller ascent, and by fractions of a pixel under fractional zoom.

**Streaming a slab.**
- Appending preserves existing `StaticRange` offsets.
- A `\r` overwrite of the last line does not. `StaticRange` is not updated by definition. Ranges on the rewritten line now paint the wrong characters or become invalid until JS rebuilds them.
- Every such mutation also triggers the document-wide re-validation above.

**Mutating a 15–25 KB text node at 60–360 Hz.**
- In Blink, a character-data change invalidates the whole inline formatting context. Shape results can be partially reused across the edit `[eng]`, but line breaking and fragment-item construction for all 256 lines rerun, and the block is paint-invalidated. That is on the order of 0.3–1.5 ms per mutation per visible stream `[est]` — the entire budget, for one stream.
- In Gecko, the text run for that node is rebuilt and all continuation frames reflow `[eng]`.

The per-line design mutates a text node of about 80 characters instead. The slab structure makes the hot path about 250× larger than it needs to be.

#### Dimension 3 — Structural breakdown in diffs

**Split alignment.** Left and right slabs are independent inline formatting contexts. Nothing links line 113 on the left to line 113 on the right. One soft-wrapped line on either side shifts every subsequent line in that slab, and alignment is lost for the rest of it. The only repairs are to forbid wrapping permanently or to measure in JS, which requirement 4 forbids.

**An inline thread at line 113.** The `<pre>` must be split into two text nodes around the inserted block. Every range in the second half then has the wrong container and offsets and must be rebuilt, on both sides in split mode. Chunk identity, remembered intrinsic size and line-to-offset tables all change. Opening a comment box becomes a re-chunking operation.

**Single-column selection.** Slabs actually do well here. If the old slab and new slab are separate DOM-contiguous nodes, a drag inside one stays inside one, and `Cmd+A` could be scoped. The price is everything else in this section.

For comparison, the other two structures:

| Structure | Selection behaviour | Copy behaviour |
|---|---|---|
| Table rows | Selection runs row-major across both sides. | Firefox emits tab and newline separators for cells `[ref: StackOverflow reports]`. |
| Grid rows | Row-major across both sides, unless side-latched. | Clean with side-latched `user-select: none` plus a copy normaliser. |

`user-select: none` has a long history of engine divergence. WebKit historically copied unselectable text while Gecko excluded it `[ref: WebKit bug 80159]`. Modern engines have largely converged on excluding it `[eng]`, but that history is why clipboard bytes must come from the model via a `copy` handler and not from the engine's serializer.

**Hit targets and focus.** A single text node offers no `:hover`, no `:focus`, no `tabindex` and no element for `aria-activedescendant`. Every interaction becomes point-to-offset arithmetic:

1. `caretPositionFromPoint` (or the legacy `caretRangeFromPoint`) returns an offset.
2. A binary search over newline offsets returns the line.
3. A "+" button is positioned at `line × line-height`.

Steps 1 and 3 assume one line-height per line, which fails under wrap, fallback fonts and fractional zoom. Step 1 forces synchronous layout on every `mousemove` if anything is dirty.

Keyboard users have nothing to focus. A screen reader gets a 256-line paragraph with no line boundaries, no change type and no line numbers. That fails WCAG 1.3.1 (Info and Relationships), 1.4.1 (Use of Color) and 2.1.1 (Keyboard).

#### Dimension 4 — `content-visibility: auto`, accessibility and `Cmd+F`

**AX exposure.**
- Chromium keeps skipped subtrees in the accessibility tree, built from DOM rather than layout. The source says it prefers "creating AXNodeObjects over AXLayoutObjects in locked subtrees… because the LayoutObject is not guaranteed to be up-to-date", and recreates them when the element is activated `[ref: ax_object_cache_impl.cc]`.
- MDN confirms off-screen content "remains in the document object model and the accessibility tree" `[ref]`.

Consequences:

1. **Rotor and quick-nav work.** VoiceOver's headings/links/buttons rotor and NVDA's `h`/`k`/`b` find off-screen items, provided the items are elements. In a single-text-node slab there are none to find.
2. **Geometry is missing until activation.** Bounds are unavailable; an AT bounds query or scroll-to-visible forces activation and layout.
3. **The style-less trap.** Because style is not computed in skipped subtrees, content hidden by `display: none` or `visibility: hidden` "will still appear in the accessibility tree" while off-screen `[ref: MDN content-visibility, Accessibility]`. A collapsed tool capsule hidden by a CSS class would be read aloud when off-screen and vanish when scrolled into view. Hidden state inside chunks must use the `hidden` attribute, `inert` or `aria-hidden`.
4. **`aria-setsize`/`aria-posinset`** become unnecessary when all items are present; the engine computes position in set.
5. **Activation churn.** Each chunk crossing the relevancy boundary swaps its AX objects and serialises the subtree. With AT on, scrolling through 256-line slabs means a 256-node re-serialisation per slab crossing. Smaller chunks give a smaller tail.

Gecko's exposure of skipped subtrees I could not verify this session; treat it as must-test.

**The shared hover toolbar.**
- A keyboard user has no hover, so the toolbar must follow focus. Messages then need to be focusable and the toolbar must be re-parented on each focus move.
- VoiceOver's cursor and NVDA's browse-mode caret move without moving DOM focus. A user reading message 412 never triggers the toolbar; the controls do not exist for them.
- Switch control scans existing focusable elements and finds one toolbar, attached to whichever message was last hovered.
- The rotor's controls list shows four buttons for a thousand messages.

That is a WCAG 2.1.1 and 4.1.2 failure. It is solved by simply having the buttons.

**`Cmd+F`.**
- In Chromium, find-in-page searches skipped `content-visibility: auto` content by forcing style and layout for locked subtrees as the search walks, in idle-sliced tasks `[eng]`.
- The indivisible unit of that forcing is the locked subtree. A 256-line slab is perhaps 1–3 ms; a 16-message section 5–15 ms `[est]`.
- Counting all matches walks the whole document: one-time total on the order of 50–300 ms for the surfaces in scope `[est]`, spread over several frames, each over 2 ms.
- Every keystroke in the find bar restarts the search. Layout stays cached while chunks remain forced, but each restart rescans the text.
- If custom highlights are registered, the find highlight's own invalidation interacts with marker validation.

**Cross-engine risk — the most important verified finding for any `content-visibility` design.**
- Gecko landed "Find in page should ignore content skipped via `content-visibility`" in `nsFind.cpp` `[ref: Bugzilla 1764512 / Phabricator D143573]`. I could not confirm whether current Firefox applies that only to `hidden` or also to `auto`-skipped content.
- WebKit has an open bug that `auto`-skipped content should be findable but the match flashes and disappears `[ref: WebKit 283846]`.

If Firefox does not find text inside skipped `auto` chunks, candidate (a) fails requirement 3 on Gecko outright. So does any design that depends on `content-visibility: auto`.

### 2.2 Candidate (b): unmount-virtualization with polyfilled selection, copy and find

**What the live code does `[src]`.**
- `SlotList` tracks `selAnchor`/`selFocus` on `selectionchange` and refuses to recycle the two rows containing them (`primitives.tsx:977–998`, `1063–1073`).
- Nothing preserves the rows between them. A selection from row 50 to row 400 holds two endpoint rows plus whatever window is mounted.
- The engine's `Range` still spans anchor to focus, but `toString()` and the clipboard serializer walk the DOM that exists. The copy contains row 50, the current viewport, and row 400. The middle is silently omitted — the worst failure mode, because it looks like it worked.
- `VirtualizedDiffViewer.prepareSelection` only reorders mounted slots into monotone DOM order before a drag or copy (`:527–537`). That fixes ordering within the viewport and nothing beyond it.
- `LoomRoom` messages use measured `VirtualList` (`:796`), which destroys and recreates row subtrees on recycle via keyed `<Show>`. A selection endpoint in a destroyed row is relocated by DOM range-mutation rules to the parent container; the selection jumps or collapses.

**Why a polyfill cannot close the gap.** A model-based selection, as CodeMirror 6 and Monaco implement, does work — for one homogeneous text model owned by one editor. It fails for this product in the following places:

- **Heterogeneous content.** Selecting from prose through a pill into a code block and on into the next message needs a single text model spanning every component. Building that is building an editor: the homemade framework requirement 4 forbids.
- **Native gestures bypass JS.**
  - Trackpad drag-select with autoscroll is driven by the engine's selection controller. The polyfill must infer intent from `selectionchange` after the fact, while the nodes under the drag are being recycled.
  - Triple-click paragraph selection, double-click-and-drag word extension, Shift+arrow, and `Cmd+A` each need reimplementing.
  - macOS Look Up and the Services menu read the native selection and receive only the mounted fragment.
  - Touch selection handles are native UI anchored to DOM positions; when their node is recycled they jump.
- **Screen-reader text ranges.** Continuous reading and text-range selection run in the AT over the AX tree. They stop at the end of the mounted window. xterm.js's design document describes exactly this: an accessibility tree that is "a virtual list using `aria-posinset` and `aria-setsize`", with focus listeners at the top and bottom to scroll it `[ref: xterm.js Screen Reader Mode design doc]`.
- **`Cmd+F`.** Native find sees only mounted rows. Hijacking the shortcut loses the browser's find bar, match count, scrollbar tick marks, find-next shortcuts and "use selection for find". It is also a second find UI that every room, pane and embedded view must opt into.

**Where `hidden="until-found"` helps and where it does not.**
- **Helps:** content that exists in the DOM but is collapsed — tool capsules, folded files, folded hunks. Find reaches inside, fires `beforematch`, and the app expands. It works in Chromium and Firefox 139+ `[ref]` and is the correct tool for collapse.
- **Does nothing** for unmounted content. There is no text to find.
- **Blows up** if used as a virtualization substitute:
  - each reveal is a layout shift in the middle of find navigation;
  - stepping through 300 matches expands 300 capsules, which stay expanded unless the app re-collapses them;
  - the content is skipped rather than laid out, so a revealed block's height is unknown until that moment.

**Precedent.** GitHub's new Files-changed view reported unified diffs holding at least 8 React components per line and split diffs at least 13, with 20+ event handlers per line. They fixed it by simplification and reserved virtualization for only the largest pull requests, as an explicitly experimental mode `[ref: GitHub Blog, "The uphill climb of making diff lines performant"; changelog 2026-01-22 and 2026-02-05]`. The lesson is that per-row weight is the problem and virtualization is the last resort.

### 2.3 Candidate (c): Canvas, WebGL or WebGPU text

- **Antialiasing.** LCD subpixel text on a canvas requires an opaque backing store. A GPU glyph atlas bakes one AA mode and one gamma, so text looks subtly different from the rest of the UI, most visibly on Windows ClearType.
- **Fonts and fallback.** 2D-canvas `fillText` uses the browser's fallback chain. A WebGL/WebGPU renderer must rasterise glyphs through a 2D canvas into an atlas and loses shaping across atlas cells: ligatures, combining marks, emoji ZWJ sequences, Arabic joining, variable CJK width. The alternative is shipping a shaper, which is the forbidden HarfBuzz-in-WASM.
- **IME.** Composition needs a real focused editable element positioned at the caret for the candidate window, plus custom rendering of the composition underline and clause segmentation.
- **Zoom.** Browser zoom changes `devicePixelRatio`; the backing store must be reallocated and redrawn. Pinch-zoom scales the bitmap and the text blurs, where DOM text is re-rasterised sharp.
- **Forced colours and high contrast** are ignored unless reimplemented.
- **Find, selection, copy, Look Up, Services, spell-check, translation, reader mode, user stylesheets and extensions** all see nothing.
- **Accessibility.** A canvas has no AX content. The only route is a parallel DOM, and then:
  - if it is always on, the app pays the DOM cost plus the canvas cost and must keep the two in sync;
  - if it is opt-in, it violates requirement 2 by definition.
  
  xterm.js keeps its tree in a separate "accessibility mode". It shipped with `user-select: none` over that tree so screen-reader users could not select or copy `[ref: xterm.js #4656]`. It later prototyped a separate focusable "buffer view" because navigation was unintuitive `[ref: xterm.js PR #4340]`. Three iterations by a capable team, and still a mode.

**Where canvas is right:** non-text and decorative layers such as a minimap, an overview ruler, a territory graph or a sheet thumbnail. Keep it there.

---

## PART 3 — Synthesis, Reconciliation and Blueprint

### 3.1 Self-audit: what Part 2 changed in Part 1

1. **`content-visibility: auto` must be a per-engine switch, not a foundation.** Part 1 treated it as the default chunk mode. The Gecko find patch `[ref: 1764512]` and the WebKit bug `[ref: 283846]` mean find-in-page through skipped content is not guaranteed outside Chromium.
   - The design must be correct with `content-visibility: visible`, using only `contain: layout style paint`. It is, because rows are light and chunk heights are layout-derived.
   - `auto` is enabled per engine after a test that puts a unique string in a never-rendered chunk and finds it.
   - With it off, the cost is a one-time full layout: tens to low hundreds of milliseconds for 20,000 single-text-node lines `[est]`, sliced by chunked insertion. Scrolling stays compositor-only afterwards.
   - This raises the importance of Law 2: budget two to three nodes per line.

2. **`content-visibility` is not a steady-state guarantee even in Chromium.** Selection makes every intersected chunk relevant, so `Cmd+A` lays out everything, and find forces everything. Part 1 implied the savings persist. They persist only for the common case of scrolling and streaming. The fallback budget in point 1 is therefore the real budget.

3. **Custom Highlights are demoted from default to gated.** Part 1 chose windowed highlights for syntax colour. Bug 575891830 means a document with live streams re-validates every registered range on every mutation. The policy is now:
   - a hard cap of about 2,000 live ranges per document;
   - registration only for chunks intersecting the viewport;
   - a trace gate — if marker validation shows above roughly 0.3 ms in streaming frames on either engine, switch that engine to lazily materialised token spans.
   
   Spans are applied once on approach and never removed, so text-node identity is stable under a selection. Both paths already exist in `diff-row-dom.ts` `[src]`.

4. **Hidden state inside chunks must be attribute-based.** The MDN caveat `[ref]` was absent from Part 1. Rule: within any chunk, hide with `hidden`, `hidden="until-found"` or `inert`, never with a class.

5. **The grid alternative is rejected.** While drafting Part 2 I considered column-major DOM with explicit `grid-row` placement, which would give native single-column selection. I rejected it: Gecko clamps grid lines to about ±10,000 `[eng]`, reading and tab order become column-major, and it depends on thousands of explicit tracks. Side-latched `user-select` plus the copy normaliser stands. Hunk-scoped grids also keep track counts small.

6. **Confirmed, not changed.** Per-message containment beats 16-message groups. Per-line elements beat slabs. Real per-message buttons beat a roving toolbar. Candidate (a)'s one sound idea — exact intrinsic size from line count — was already in 1B and 1C, applied to chunks of real rows.

### 3.2 Comparison matrix

Scores are 1–5, higher is better. "Retained rows" is the Part 1 design as amended.

| Architecture | Frame budget (Blink) | Frame budget (Gecko) | Always-on WCAG 2.2 AA | Native selection / copy / find | Compositional authoring |
|---|---|---|---|---|---|
| **Retained semantic rows + semantic chunks** | 4 — compositor scroll; O(chunk) mutations; discrete spikes on find, select-all, first mount | 4 — same; one full layout if `content-visibility` is off | 5 — real elements, headings, buttons; costs scale with AT like any large page | 5 — everything in DOM; model-backed clipboard | 5 — HTML/JSX plus two primitives |
| **(a) 256-line slabs + 16-message sections** | 2 — text-node mutation and global highlight validation in the hot path; 16-message layout spikes | 2 — same, plus less mature highlights | 1 — no line semantics, no focus targets, hover-only toolbar | 3 — text is present, but split alignment and threads break; Gecko find at risk | 2 — offset tables, re-chunking on comment, pixel arithmetic |
| **(b) Unmount virtualization + polyfills** | 3 — small DOM, but JS on every scroll frame | 3 | 2 — AT sees a window; needs a mode | 1 — middle rows omitted; native find blind | 1 — becomes an editor framework |
| **(c) Canvas / WebGPU (+ parallel DOM)** | 4 without the DOM mirror; 2 with it | 3 without; 2 with | 1 — opt-in mode by construction | 1 | 1 |
| **Naive full DOM (heavy rows, no containment)** | 2 — O(N) on every append and resize | 2 | 4 | 5 | 4 |

No row scores 5 on frame budget, because Part 1.1 shows none can.

### 3.3 Blueprint for `sig-v2`

#### New primitives (in `spine/`)

1. **`<Scrollback>`** — a native scroller. Props: `pin="end" | "none"`, `onCopyModel(range) => string`, `reveal(key)`.
   - Scroll anchoring on; no `scrollTop` state in signals.
   - Reveal is an instant `scrollIntoView` followed by one verify-and-correct on the next frame. `VirtualList.settleEnd` already uses a double-`requestAnimationFrame` for the same purpose (`primitives.tsx:774–780`) `[src]`.
   - Owns one `IntersectionObserver` for lazy decoration.
2. **`<Chunk>`** — a containment boundary. Props: `intrinsic` (an exact CSS length expression or an estimate) and `skip` (resolved per engine from the find probe). No measurement and no positioning.
3. **`copyFromModel`** — a helper that maps a native `Range` to model coordinates via `closest('[data-row]')`.

#### Keep

- `runtime/{ansi-ring, diff-model, code-lexer, frame-scheduler, motion-guard, worker-bridge}` and both workers. The data plane is sound.
- Keep-alive room surfaces under `content-visibility: hidden` + `inert` (`spine.css`).
- `HighlightText` for small bounded snippets, and `createHighlightScope` as the viewport-window registrar, subject to the cap and gate in 3.1.
- `hidden="until-found"` in `TurnCard`. Extend the pattern to folded files, hunks and event details.
- `SlotList` for bounded navigational lists where selection and find are not requirements: the channel and topic rails in `LoomRoom.tsx:356, 378` `[src]`. Keep its focus pinning.
- `PagedSelect`. Native `<select>` paging is a different problem.
- The diff key map, `DiffFileRail`, and the row-construction code in `diff-row-dom.ts`, used as a build-once factory.

#### Replace

- **`LoomRoom` messages** (`VirtualList` at `:796`) → `<Scrollback pin="end">` of `<article>` chunks. Worker-rendered inert HTML, delegated pill and citation handlers, one menu button per message, tail-first idle prepend. `RunsRoom` turns get the same treatment.
- **`LiveStreamConsole`** (`<Index>` over a windowed frame, sticky/translate window) → `<Scrollback pin="end" role="log">` with sealed 256-line chunks of line elements, an isolated open line, exact intrinsic sizes in no-wrap mode, and whole-chunk eviction.
  - Remove `overflow: hidden` on `.sig-stream-row`, which clips long lines today `[src]`.
  - Keep the filter input as an app feature alongside native find.
- **`VirtualizedDiffViewer`** (14-slot recycled window, absolute rows, `contain: strict` cells) → file sections with headings, hunk chunks as two-column grids, rows built once, generated-content gutters, in-flow thread and composer rows, side-latched selection, roving tabindex, one focus-following comment button. `VirtualizedCodeView` takes the same structure with one column.
- **`PagedWindow` on content** — "Tool diff lines" in `RunsRoom` and message revisions in `LoomRoom:550` `[src]` → plain retained lists inside their `until-found` containers. Pagination remains acceptable for administrative tables in settings.

#### Delete

- The `selAnchor`/`selFocus` tracker and selection pinning (`primitives.tsx:977–998`, `1069–1071`), once no content surface uses `SlotList`.
- `prepareSelection` and its `onPointerDown`/`onCopy` wiring (`VirtualizedDiffViewer.tsx:527–537`, `1061–1062`).
- `measureDiffCharPx` and its `OffscreenCanvas.measureText` (`:101–116`). Use `ch` units and one `1ch` probe.
- `INLINE_ROOM_PX` (`:98`) and the sizer arithmetic that reserves it (`:1067`).
- `overflow-anchor: none` and `contain: strict` on content scrollers and rows (`spine.css:70`, `diff-workbench.css:73`, `stream-console.css:5`). Containment moves to chunks.
- The measured-`VirtualList` `ResizeObserver` compensation path (`primitives.tsx:824–888`), once messages migrate.

#### Spatial and multi-pane rooms

A pane is a `contain: strict` grid cell containing a `<Scrollback>`. A Variation Sheet is a grid of panes in a transformed stage: compositor transform during the gesture, discrete zoom commit on settle. No pane-specific rendering mode exists. A new room is written as HTML inside a pane and inherits selection, find and accessibility with nothing to opt into.

#### Order of work and the gates that decide it

1. **Find probe.** Test `Cmd+F` into a never-rendered `content-visibility: auto` chunk on current Firefox and Chromium. This sets `skip` per engine and determines whether Gecko runs in contain-only mode.
2. **Log console first.** It has the hottest path and the simplest content, and the exact-height path proves the model. Trace append frames with and without AT attached.
3. **Diff viewer.** Measure the highlight-validation cost under concurrent streaming and choose highlights or spans per engine.
4. **Chat.** The worker markdown pipeline and delegation are the bulk of the work.
5. **Record the discrete-interaction budgets** (find, select-all, deep link, resize at 20,000 lines) as explicit non-goals of the 2 ms SLO, with their own ≤ 50 ms targets.

Open items I could not close, all of which the gates above resolve:

- Firefox's current find behaviour and AX exposure for `auto`-skipped content.
- Gecko's custom-highlight scaling.
- Every `[est]` figure in this document.
