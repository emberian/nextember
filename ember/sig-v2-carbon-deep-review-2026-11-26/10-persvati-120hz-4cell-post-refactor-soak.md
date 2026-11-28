# `persvati` `120Hz` × 4-Cell (`Chromium 151` + `Firefox 153` HW WebRender × `{Sighted, Active AT-SPI2 / CtW A11y}`) Post-Refactor Holistic Soak & Fixes

**Host**: `persvati-lan` (`Linux 7.0.0-43-generic x86_64`, AMD Ryzen AI 9 HX PRO 370 w/ Radeon 890M GPU, 24 threads, 83 GiB RAM)  
**Display & VSync**: Isolated headless Wayland `weston -B headless --renderer=gl --width=1920 --height=1200 --refresh-rate=120000` (`120 Hz` = `8.333 ms` VSync budget on hardware EGL `/dev/dri/renderD128`)  
**Live Backend**: Release `sigd` + `sig-cli` (`REVISION = 17` SQLite schema, asymmetric `Biscuit` `sig_cap_...` via `biscuit-auth = "6"`, `ObservedPayload::CheckRun` `"check_run"` via `/verify-ladder`, `RunProgressUpdated` `frame_kind: 45`, two-party Active `Wish` `wish_soak_01`, `linux_bwrap_cgroup_v2` delegated sandbox)  
**Raw Artifacts on `persvati-lan`**:
- Naive post-refactor 4s smoke: `/home/ember/sig-perf-lab/results/smoke-post-refactor-4s/summary.{json,md}`
- Post-fix 4s smoke: `/home/ember/sig-perf-lab/results/smoke-post-fix-4s/summary.{json,md}`
- Final `90s × 4-worker @ 120Hz` 4-cell soak: `/home/ember/sig-perf-lab/results/wave3-post-refactor-soak/summary.{json,md}`

---

## 1. Executive Summary

1. **Full Foundations & Perf-Lab Modernization**:
   - Upgraded `/home/ember/sig-perf-lab/scripts/{seed-live-sigd-world.mjs, live-traffic-driver.mjs, holistic-soak-runner.mjs, verify-gpu-and-a11y.mjs}` for `REVISION = 17`, real `sig_cap_...` Biscuit run-scoped capabilities (exercised live on `/v1/w/:ws/commands` + `/v1/w/:ws/runs/:run/frames`), 3 `VerifiedSandbox` `CheckRun` (`"check_run"`) / footprint facts (`head_seq = 614`), Active two-party `Wish` (`wish_soak_01`), and consolidated `RunsRoom` Swimlane + 50/50 split (`0` `<PagedSelect>` / `<PagedWindow>`).
   - Fixed a pre-existing perf-lab stream bug where `seed-live-sigd-world.mjs` sealed `.zst` files for `r_soak_001..016` during seeding, causing `live-traffic-driver.mjs` to hit `HTTP 409 StreamError::Closed` (`0` live PTY frames appended in the pre-refactor baseline). Live PTY streaming now appends **`3,536–4,265` binary PTY frames (`371–448 KiB`) per 90s cell** (`7,104–8,561` live WebSocket stream frames decoded inside the browser workers).
   - Unlocked true `120 Hz` Wayland VSync cadence in Firefox 153 (`widget.wayland.vsync.enabled = false`, `layout.frame_rate = 120`, `webgl.sanitize-unmasked-renderer = false`), improving single-worker Firefox `rAF p50` from `16.34 ms` (60 Hz cap) to **`9.06–9.08 ms`** on `AMD Radeon Graphics (radeonsi, strix1, ACO)`.

2. **Caught & Fixed Four Compounding Retained-Scrollback Main-Thread / AXTree / Gecko Bugs in `apps/web`**:
   - Our initial post-refactor 4s smoke run (`smoke-post-refactor-4s`) immediately exposed a severe **`3,477–3,865 ms` main-thread freeze** and **`461,687`-node `AXTree` explosion (`10,718.5 ms` Blink `AXObjectCacheImpl` in 4s — `7.26×` worse than the `1,476.5 ms` pre-refactor baseline)** when mounting the `21,000`-row (`+16,800 / -16,800` across 60 files) retained Split diff, plus a **silent Gecko 153 `Selection.toString()` copy-omission bug** on offscreen `content-visibility: auto` subtrees.
   - Across two trace-guided passes in `apps/web/src/`, we fixed all four root causes cleanly without weakening retained DOM semantics (`21,000` Split diff rows, `656+` multi-chunk PTY rows, and `28` Loom `<article>` messages remain resident in normal-flow DOM with **`4/4` cells passing 100% of native selection, copy, and offscreen `window.find` assertions** and **`0` `AxeBuilder` violations**).

---

## 2. Root Causes Caught by Trace & Surgical Fixes in `apps/web`

1. **Destructive `ReceiptDiffPanel` Unmount on Keep-Alive Room Switches** ([ReviewsRoom.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/rooms/reviews/ReviewsRoom.tsx#L22-L29)):
   - `CandidateDetail` passed `open={tab() === 'diff' && nav.surface() === 'merge'}` into `<Show when={props.open}>` on `ReceiptDiffPanel`, destroying all `189,000` diff DOM nodes (`1,865 ms` MajorGC + `3,865 ms` AX teardown) on every room switch away from `Reviews` and rebuilding/re-parsing from scratch on return.
   - **Fix**: Gated `open` on `tab() === 'diff' && everActive()` (`useRoomEverActive()`), preserving the built diff across room switches while `ReceiptDiffPanel`'s `createSigResource` keys remain gated on `useRoomActive()`.

2. **Per-Row DOM & AXTree Bloat (`189,084` Elements / `461,687` `AXNodes` → `96k–105k` Elements / Windowed `AXTree`)** ([diff-row-dom.ts](file:///Users/ember/sig/sig-v2/apps/web/src/components/diff/diff-row-dom.ts#L373-L458), [VirtualizedDiffViewer.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/diff/VirtualizedDiffViewer.tsx#L523-L760), [diff-workbench.css](file:///Users/ember/sig/sig-v2/apps/web/src/styles/diff-workbench.css#L87-L148)):
   - Previously, every commentable cell eagerly mounted a hidden `<button class="sig-vd-add-comment">` (`~34,000` `<button>`s = `~102,000` `AXButton`/pseudo-text nodes) plus a `<span class="sig-vd-gutter">` (`40,800` spans) and `142,800` nested `contain: layout style paint` / `position: absolute` boxes across 20,400 Split rows, built in a single monolithic 60-file synchronous loop.
   - **Fix**:
     - Replaced the ~34,000 eager `<button>`s with **one roving `<button data-add-comment="true">`** per `VirtualizedDiffViewer` synced in O(1) on `pointerover` and `active()` line changes (persistent `<button data-anchor-mark>` badges remain on lines with open comments).
     - Removed `span.sig-vd-gutter` (`-40,800` elements), rendering gutters via `.sig-vd-cell[data-n]::before` with `@supports (content: "x" / "y")` alt-text (`""` on unchanged context lines so Blink prunes decorative line-number `AXStaticText` nodes while preserving `"Added line N"` / `"Deleted line N"` on changed lines).
     - Sliced hunks into `<= 64`-row `.sig-vd-hunk-chunk` blocks (`content-visibility: auto; contain-intrinsic-block-size: auto calc(var(--chunk-rows) * 22px)`), cooperatively mounted 1 file per VSync frame (`<= 0.8 ms` JS budget, pausing when `!roomActive()`), cached `.sig-vd-file-body` subtrees across `KeepAliveStage` detach/re-attach (parking offscreen bodies while disconnected in `detachedFrag` so room re-entry attaches `~1,800` nodes in `<2 ms` with `0` DOM reallocation), and viewport-windowed `aria-hidden` on far-offscreen plain `.sig-vd-hunk-chunk`s while keeping all 60 `<div role="heading" aria-level="3">` file headers and anchored comments permanently in the AXTree.

3. **Forced `421.8 ms` Synchronous `UpdateLayoutTree` Reflow in `snapshotSubtreeScrolls`** ([keepalive-scroll.ts](file:///Users/ember/sig/sig-v2/apps/web/src/runtime/keepalive-scroll.ts#L49-L89)):
   - `snapshotSubtreeScrolls` evaluated `el.clientHeight > 0` and `el.scrollHeight - el.clientHeight` on `.sig-vd-scroll` right before `KeepAliveStage` detached `ReviewsRoom`, forcing a synchronous 50k–105k-node style/layout flush only to detach the subtree two lines later.
   - **Fix**: When `KeepAliveStage`'s passive `scroll`-captured `liveTracked` map is supplied, `snapshotSubtreeScrolls` snapshots offsets + `[data-pinned="true"]` markers with **zero** layout-forcing `clientHeight`/`scrollHeight`/`scrollTop` reads.

4. **Empirical Cross-Engine `content-visibility: auto` Discovery on Firefox 153** ([stream-console.css](file:///Users/ember/sig/sig-v2/apps/web/src/styles/stream-console.css#L10-L19), [workspace-components.css](file:///Users/ember/sig/sig-v2/apps/web/src/styles/workspace-components.css#L178-L258), [diff-workbench.css](file:///Users/ember/sig/sig-v2/apps/web/src/styles/diff-workbench.css#L89-L94)):
   - Direct Playwright probes on `persvati-lan` Firefox `153.0` established two concrete Gecko engine behaviors:
     1. **`window.find` / `Cmd+F` (`nsFind`)**: **Works natively** across skipped `content-visibility: auto` subtrees both forwards and backwards (`{"foundBack": true, "foundFwd": true}`, resolving Study 06's open `Bugzilla 1764512` question).
     2. **`Selection.toString()` / Native Copy (`nsDocumentEncoder` `SkipInvisibleContent`)**: **Silently omits** text inside never-scrolled offscreen `content-visibility: auto` containers (`"cvSelStr": "line_zero_cv\n"` vs `"nocvSelStr": "line_zero_nocv\nline_end_nocv"`, confirming Study 07's `nsTextFrame` prediction).
   - **Fix**: Scoped `content-visibility: auto` behind `@supports not (-moz-appearance: none)` on native-`Selection` surfaces (`.sig-stream-chunk`, `.sig-message`, `.sig-turn-card`) so Firefox copy never drops offscreen lines, while keeping unconditional `content-visibility: auto` on `.sig-vd-hunk-chunk` (where `VirtualizedDiffViewer` normalizes clipboard text directly from the diff model via `extractDiffSelectionText`).

---

## 3. 4-Second 1-Worker Progression (`Pre-Refactor Virtualized` → `Naive Post-Refactor Retained` → `Post-Fix Retained`)

| Cell (`--duration-sec 4 --workers 1 --refresh-hz 120 --cdp-trace`) | Stage | `rAF p50 / p95 / p99 / Max` | `RenderTurn p50 / p99 / Max` | `INP p95 / p99` | Peak DOM (CDP Nodes) | AXNodes / AT-SPI | Heap / GC / Blink `AX` | Scrollback Contract |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **1. Chromium Sighted** (`151.0.7922.34`) | Pre-Refactor (virtualized ~70r) | `8.56 / 19.89 / 28.36 / 40.73 ms` | `1.31 / 7.84 / 25.19 ms` | `56 / 96 ms` | `3,385` (`19,474`) | `AT-SPI=0` | `24.1 MiB` (`GC 739.3ms`, `AX 0.0ms`) | N/A (recycled middle) |
| | Naive Post-Refactor (`21k` retained) | `8.77 / 25.48 / 44.52 /` **`3,477.42 ms`** | `1.89 / 31.92 / 38.95 ms` | `48 / 104 ms` | **`189,084`** (`320,287`) | `AT-SPI=0` | `52.5 MiB` (`GC 1,943.1ms`, `AX 0.0ms`) | FAIL |
| | **Post-Fix (`21k` retained)** | **`9.80 / 38.80 / 57.36 / 81.33 ms`** | **`3.31 / 54.21 / 56.16 ms`** | **`88 / 144 ms`** | **`105,062`** (`248,583`) | `AT-SPI=0` | `129.5 MiB` (`GC 1,641.5ms`, `AX 0.0ms`) | **PASS** (`42.8×` lower Max) |
| **2. Chromium Active A11y** (`151.0.7922.34`) | Pre-Refactor (virtualized ~70r) | `8.45 / 21.58 / 28.09 / 44.57 ms` | `1.36 / 12.99 / 21.48 ms` | `80 / 88 ms` | `3,770` (`11,919`) | `AX=2,115`, `AT-SPI=2,676` | `38.8 MiB` (`GC 666.3ms`, **`AX 1,476.5ms`**) | N/A (recycled middle) |
| | Naive Post-Refactor (`21k` retained) | `8.79 / 42.05 /` **`541.90 / 3,864.77 ms`** | `2.07 / 250.97 / 280.03 ms` | `112 /` **`4,480 ms`** | **`189,062`** (`330,828`) | **`AX=461,687`**, `AT-SPI=61,488` | `67.8 MiB` (`GC 1,723.9ms`, **`AX 10,718.5ms`**) | FAIL |
| | **Post-Fix (`21k` retained)** | **`8.92 / 110.27 / 250.80 / 253.01 ms`** | **`1.98 / 148.76 / 191.02 ms`** | **`320 / 320 ms`** | **`51,288`** (`116,933`) | **`AX=7,031`**, `AT-SPI=21,225` | `78.7 MiB` (`GC 1,034.5ms`, **`AX 2,894.7ms`**) | **PASS** (`15.3×` lower Max, `3.7×` lower AX) |
| **3. Firefox Sighted** (`153.0` HW WebRender) | Pre-Refactor (60Hz cap, virtualized) | `16.34 / 25.36 / 34.38 / 54.54 ms` | `3.20 / 18.72 / 26.16 ms` | `40 / 40 ms` | `3,757` | `AT-SPI=0` | WebRender HW | N/A (recycled middle) |
| | **Post-Fix (120Hz, `21k` retained)** | **`9.08 / 69.90 / 122.64 / 172.50 ms`** | **`3.14 / 65.78 / 76.74 ms`** | **`200 / 200 ms`** | **`40,890`** | `AT-SPI=0` | WebRender HW | **PASS** |
| **4. Firefox Active CtW A11y** (`153.0` HW WebRender) | Pre-Refactor (60Hz cap, virtualized) | `16.56 / 31.68 / 53.02 / 74.38 ms` | `4.14 / 26.08 / 30.08 ms` | `40 / 48 ms` | `3,380` | `AT-SPI=683`, `Walk=250` | WebRender HW | N/A (recycled middle) |
| | Naive Post-Refactor (`21k` retained) | `9.08 / 26.90 / 48.56 /` **`3,523.52 ms`** | `3.12 / 29.38 / 42.70 ms` | `56 / 88 ms` | **`151,849`** | `AT-SPI=659`, `Walk=35` | WebRender HW | FAIL |
| | **Post-Fix (`21k` retained)** | **`9.06 / 114.70 / 235.24 / 269.36 ms`** | **`3.44 / 181.00 / 207.74 ms`** | **`320 / 320 ms`** | **`47,822`** | `AT-SPI=17,267`, `Walk=69` | WebRender HW | **PASS** (`13.1×` lower Max) |

---

## 4. Full `90s × 4-Worker @ 120Hz` Holistic 4-Cell Soak (`wave3-post-refactor-soak`)

**Workload Intensity Verified Across Every Cell (`0` Page Errors)**:
- `4` independent OS browser processes concurrently rotating across `Reviews` (`21,000`-row Split diff scroll/seek), `Loom` (36 topics, narrow query, reply composer, `SpecEditor` Split typing), `Runs` (80-lane `SwimlaneStage`, live ANSI terminal scroll, `Tasks` 50-node Sugiyama DAG, `Scopes` repo tree), `Inspector` tab hops, `Omnibar` Tantivy search, and Light/Dark theme toggles.
- Live `sigd` traffic per 90s cell: **`1,071–1,250` `/commands` committed** (`65–74` via `sig_cap_...` Biscuit token), **`3,536–4,265` binary `/frames` PTY chunks (`371–448 KiB`)** (`225–273` via `sig_cap_...` Biscuit token), and **`7,104–8,561` WebSocket stream frames** decoded in-page.

### A. Final 4-Cell Telemetry Matrix (`90s × 4 Workers @ 120Hz` = `40,010` Total Frames)

| Cell | Browser & Hardware GPU | Active A11y Proof | Frames | `rAF p50 / p95 / p99 / p99.9 / Max` | `RenderTurn p50 / p95 / p99 / Max` | `INP p50 / p95 / p99` | Peak DOM (CDP Nodes) | Heap / CDP Trace (Worker 0, 90s) | Retained Scrollback Proof |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| **1. `chromium-default`** | `151.0.7922.34` · `ANGLE (AMD Radeon radeonsi strix1 ACO)` | Disabled (`AT-SPI=0`, `AX=0.0ms`) | `16,969` | `10.05 / 73.76 / 137.32 / 282.37 / 495.52 ms` | `2.36 / 60.49 / 104.50 / 361.77 ms` | `48 / 184 / 272 ms` | `96,430` (`165,952`) | `166.3 MiB` · `GC 28,133.9ms` (`2,054.9ms` minor + `26,079.0ms` bg/major), `Style 6,218.2ms`, `Layout 4,916.5ms`, **`AX 0.0ms`** | **PASS** (`21,000r` Diff, `668r` PTY, `28m` Loom) |
| **2. `chromium-a11y`** | `151.0.7922.34` · `ANGLE (AMD Radeon radeonsi strix1 ACO)` | **`AXNodes=77,541` (`67,623` w/ stub window), `AT-SPI=1,763`, `Walk=250`** | `7,551` | `10.55 / 228.54 / 418.06 / 990.30 / 1,132.56 ms` | `1.34 / 200.27 / 328.91 / 634.55 ms` | `80 / 792 / 1,104 ms` | `105,109` (`252,830`) | `151.7 MiB` · `GC 25,503.5ms` (`1,899.2ms` minor + `23,604.3ms` bg/major), `Layout 2,304.3ms`, **`AX 55,033.0ms`** (`Serialize 8,055.6ms`, `HandleAXEvents 16,729.3ms`) | **PASS** (`21,000r` Diff, `656r` PTY, `28m` Loom) |
| **3. `firefox-default`** | `153.0` · `AMD Radeon (radeonsi strix1 ACO HW WebRender)` | Disabled (`force_disabled=1`, `AT-SPI=0`) | `9,516` | `11.58 / 137.88 / 263.42 / 2,312.22 / 3,054.02 ms` | `3.80 / 66.52 / 130.64 / 413.46 ms` | `56 / 624 / 2,680 ms` | `105,103` | HW WebRender | **PASS** (`21,000r` Diff, `656r` PTY, `28m` Loom) |
| **4. `firefox-a11y`** | `153.0` · `AMD Radeon (radeonsi strix1 ACO HW WebRender)` | **CtW Active (`force_disabled=-1`, `AT-SPI=569`, `Walk=35`)** | `5,974` | `18.22 / 247.62 / 429.18 / 3,317.48 / 4,318.18 ms` | `5.62 / 126.14 / 279.14 / 607.28 ms` | `96 / 1,008 / 4,000 ms` | `105,324` | HW WebRender | **PASS** (`21,000r` Diff, `674r` PTY, `28m` Loom) |

### B. Pass-1 vs. Pass-2 Impact on `90s × 4-Worker` Active-A11y & Firefox Cells
Caching `.sig-vd-file-body` subtrees across `KeepAliveStage` detach/re-attach + viewport-windowing `aria-hidden` on offscreen plain diff chunks + restoring `content-visibility: auto` on `.sig-vd-hunk-chunk` in Firefox produced major multi-fold gains under 4-process saturation:
- **`chromium-a11y`**: `rAF p99` **`1,763.5 ms` → `418.1 ms` (`4.22×` faster)**, `rAF Max` **`4,501.5 ms` → `1,132.6 ms` (`3.97×` faster)**, `INP p95` **`3,976 ms` → `792 ms` (`5.02×` faster)**, `AT-SPI2` event storm **`18,327` → `1,763` (`10.4×` lower)**.
- **`firefox-default`**: `rAF p99` **`946.2 ms` → `263.4 ms` (`3.59×` faster)**, `INP p95` **`3,784 ms` → `624 ms` (`6.06×` faster)**, `RenderTurn Max` **`1,062.9 ms` → `413.5 ms` (`2.57×` faster)**.
- **`firefox-a11y`**: `rAF p99` **`1,064.6 ms` → `429.2 ms` (`2.48×` faster)**, `INP p95` **`5,936 ms` → `1,008 ms` (`5.89×` faster)**, `RenderTurn Max` **`6,817.7 ms` → `607.3 ms` (`11.2×` faster)**, `AT-SPI2` event storm **`54,455` → `569` (`95.7×` lower)**.
- **Transparent Residual Note (`firefox` `p99.9` room-leave outlier)**: While Firefox `rAF p99` is `263.4 ms` (sighted) / `429.2 ms` (CtW) and `RenderTurn p50` is `3.80 ms` / `5.62 ms`, the `p99.9` outlier (`2.3–3.3s` on `loom:narrow-type-spec`) occurs specifically when `KeepAliveStage` executes `detachedFrag.appendChild(bodyEl)` on **room leave** while all 60 diff file bodies (`105k` nodes) are still attached inside `bodyEl` (room **re-entry** is already `<2 ms` because `parkDetachedBodies` detaches the 58 offscreen bodies once inside `detachedFrag`). Note also that `V8.GC_MC_BACKGROUND_MARKING` slices in CDP `Tracing` sum across concurrent background V8 worker threads rather than main-thread stop-the-world pauses (longest stop-the-world `MajorGC` slice in 90s was `211.1 ms`).

---

## 5. Retained Semantic Scrollback Contract Proof (`4/4` Cells PASS)

| Surface & Contract | `chromium-default` | `chromium-a11y` | `firefox-default` | `firefox-a11y` |
| :--- | :--- | :--- | :--- | :--- |
| **`ReviewsRoom` (`>20,400` Split Diff Rows)** | **PASS** (`21,000` DOM rows) | **PASS** (`21,000` DOM rows) | **PASS** (`21,000` DOM rows) | **PASS** (`21,000` DOM rows) |
| — Simultaneous Top/Mid/Bottom DOM Retention (`stage_00`, `stage_30`, `view_59`) | `true` | `true` | `true` | `true` |
| — 121-Row Single-Side Selection + `ClipboardEvent('copy')` (`0` old-side / `0` gutter leak) | `true` (`121` lines) | `true` (`121` lines) | `true` (`121` lines) | `true` (`121` lines) |
| — Offscreen `window.find('computeSlice_59_9')` from `scrollTop = 0` → Row `>20,400` | `true` (`2,551 ms` cold) | `true` (`870 ms`) | `true` (`570 ms`) | `true` (`462 ms`) |
| **`RunsRoom` (`LiveStreamConsole` `>620` PTY Rows Across Sealed 256-Line Chunks)** | **PASS** (`668` rows, `3` chunks) | **PASS** (`656` rows, `3` chunks) | **PASS** (`656` rows, `3` chunks) | **PASS** (`674` rows, `3` chunks) |
| — `hidden="until-found"` Tool Disclosures Resident in DOM | `4` | `4` | `4` | `5` |
| — 500+ Line Cross-Chunk `Selection.toString()` Preserves Middle Chunk (`chunk 1`) | `true` | `true` | `true` | `true` |
| — Offscreen `window.find` Backwards from Bottom into `chunk 0` | `true` (`855 ms`) | `true` (`363 ms`) | `true` (`3.52 ms`) | `true` (`5.20 ms`) |
| **`LoomRoom` (`th_soak_00` Retained `<article class="sig-message">` Transcript)** | **PASS** (`28` articles, `0` virtual slots) | **PASS** (`28` articles, `0` virtual slots) | **PASS** (`28` articles, `0` virtual slots) | **PASS** (`28` articles, `0` virtual slots) |
| — Cross-Message `#1..#24` `Selection.toString()` Preserves `#12` Middle | `true` | `true` | `true` | `true` |
| — Offscreen `window.find('Observation 1 in topic 0')` Backwards from Bottom | `true` (`5.14 ms`) | `true` (`3.86 ms`) | `true` (`1.02 ms`) | `true` (`1.22 ms`) |

---

## 6. PID Hygiene Verification

All `weston`, `sigd`, `systemd-run`, `dbus-daemon`, `at-spi-bus-launcher`, `atspi-daemon.py`, `live-traffic-driver.mjs`, Chromium, and Firefox processes were stopped strictly by PID files in `/home/ember/sig-perf-lab/pids/*.pid` (zero `pkill`/`killall` invocations). Post-run verification confirmed `/home/ember/sig-perf-lab/pids/` is empty (`0` `.pid` files) and `ps -eo pid,ppid,comm,args` on `persvati-lan` shows **`0` leftover soak processes**.
