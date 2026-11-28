# `persvati` Multi-Browser (`Chromium` + `Firefox`) & Active-A11y Turn-Key Soak Bench

**Host**: `persvati-lan` (`Linux 7.0.0-43-generic x86_64`, AMD Ryzen AI 9 HX PRO 370 24 threads, 83 GiB RAM, Radeon 890M GPU at `/dev/dri/renderD128`)  
**Lab Root**: `/home/ember/sig-perf-lab/` (strictly PID-file managed in `/home/ember/sig-perf-lab/pids/*.pid`; warm Cargo target cache in `/home/ember/sig-perf-lab/cargo-target`, warm `pnpm` store in `/home/ember/sig-perf-lab/sig-v2`, isolated Playwright browsers in `/home/ember/sig-perf-lab/ms-playwright`, cached golden SQLite + `BareHost` Git world in `/home/ember/sig-perf-lab/world-seed`).

> [!NOTE]
> Per immediate coordinator steer, **no multi-minute baseline soak was wasted on the pre-refactor `apps/web` architecture**. Instead, `persvati` is fully provisioned, GPU-verified, sandbox/cgroup-verified, and validated end-to-end with a **4-second 4-cell smoke run** (`0` leftover PIDs, `0` errors), parked and ready to fire immediately once the new web architecture lands.

---

## 1. Provisioned Host Infrastructure & Non-Vacuous Proofs

1. **Native `sigd --release` Sandbox & Delegated Cgroup v2 (`linux_bwrap_cgroup_v2`)**:
   - Installed root-owned `/usr/local/libexec/nd-bwrap` with `/etc/apparmor.d/nd-bwrap` (`userns` AppArmor 4.0 profile) so `sigd`'s `LinuxBwrapDriver` runs natively under Ubuntu's `kernel.apparmor_restrict_unprivileged_userns=1` without `--dev` or unsandboxed fallbacks.
   - Wrapped `sigd` startup in `scripts/sigd-delegated-launch.sh` (`systemd-run --user --pipe --wait -p Delegate=yes -p DelegateSubgroup=sig-supervisor` enabling `+memory +pids +cpu` on the parent unit cgroup and writing the exact `sigd` numeric PID to `pids/sigd-*.pid`).
2. **Hardware-Accelerated Headless Wayland Compositor (`Radeon 890M` EGL)**:
   - Runs isolated `weston -B headless --renderer=gl --width=1920 --height=1200 --refresh-rate=120000 -S sig-perf-wayland-0 -i 0 --no-config` under `XDG_RUNTIME_DIR=/home/ember/sig-perf-lab/xdg-run` (never touching the desktop `:0` / `wayland-0` session).
   - Verified hardware EGL on `/dev/dri/renderD128` (`AMD Radeon Graphics (radeonsi, strix1, ACO, DRM 3.64, 7.0.0-43-generic)`).
3. **Genuine Sighted vs. Active-Accessibility (`AXTree` / `Cache-the-World` + `AT-SPI2`) Isolation**:
   - Each cell spawns an isolated session `dbus-daemon` (`xdg-run/dbus-<cell>.sock`).
   - **Sighted Default (`chromium-default`, `firefox-default`)**: `NO_AT_BRIDGE=1`, `--disable-renderer-accessibility` (Chromium), `accessibility.force_disabled = 1` (Firefox) — verified `0` AT-SPI2 events and `0.0 ms` Blink accessibility trace time.
   - **Active A11y (`chromium-a11y`, `firefox-a11y`)**: Launches `/usr/libexec/at-spi-bus-launcher --launch-immediately` + `scripts/atspi-daemon.py` (`gi.repository.Atspi` consumer setting `org.a11y.Status.{IsEnabled,ScreenReaderEnabled}=true`, subscribing to `object:{children-changed,state-changed,property-change,text-changed}`, `document:load-complete`, `focus:`, and periodically walking the live accessible tree like Orca), plus `--force-renderer-accessibility` + CDP `Accessibility.enable` + `Accessibility.getFullAXTree` on Chromium and `accessibility.force_disabled = -1` + `accessibility.cache.enabled = true` + `GNOME_ACCESSIBILITY=1` on Firefox.
4. **Real Holistic Workload (Zero Route Mocks)**:
   - `scripts/seed-live-sigd-world.mjs` seeds a golden `world-seed/` (`head_seq=574`) with a real 60-module Rust/TS `BareHost` Git repository, real `sig go --worktree --enqueue` merge candidate (`+16,800 / -16,800` lines = `>20,400` Split diff rows served live by `sigd`), 36 Loom topics (~288 messages), a second-human ratified Spec (`r1` ratified, `r2` draft for Split diff), 50 WorkGraph tasks (68 DAG edges), and 80 active Fleet runs with `.zst` seekable streams.
   - Before each cell, `world-seed/data` is `cp -a`-cloned to an ephemeral `live-data-<cell>` directory so all 4 cells start from identical SQLite + `BareHost` state.
   - During each cell, `scripts/live-traffic-driver.mjs` streams live `/v1/w/:ws/commands` bursts + binary `/v1/w/:ws/runs/:run/frames` PTY output while `K` **independent browser processes** (`--workers K`, avoiding single-process Fission/SiteIsolation main-thread sharing) continuously rotate across `Reviews` (20k Split diff scroll/seek), `Loom` (narrow/scroll/composer/Spec Split typing), `Runs` (swimlane/live terminal/Tasks DAG/Scopes), `Inspector` hops, `Omnibar` Tantivy searches, and Light/Dark theme toggles.

---

## 2. 4-Second Smoke Verification Proof (`--duration-sec 4 --workers 1 --cdp-trace`)

| Cell | Browser | Hardware GPU Verified | A11y Engine Proof (4s window) | Frames | `rAF p50 / p95 / p99 / Max` | `RenderTurn p50 / p99 / Max` | `INP p95 / p99` | Peak DOM Elements (CDP Nodes) | Heap / CDP Trace |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- | ---: | :--- |
| **1. Chromium Sighted** | `151.0.7922.34` | `ANGLE (AMD Radeon Graphics radeonsi strix1 ACO)` | Disabled (`AT-SPI=0`, `AX=0.0ms`) | 446 | `8.56 / 19.89 / 28.36 / 40.73 ms` | `1.31 / 7.84 / 25.19 ms` | `56 / 96 ms` | `3,385` (`19,474`) | `24.1 MiB` (`GC 739.3ms`, `AX 0.0ms`) |
| **2. Chromium Active A11y** | `151.0.7922.34` | `ANGLE (AMD Radeon Graphics radeonsi strix1 ACO)` | **`AXNodes=2,115`, `AT-SPI=2,676`, `AX=1,476.5ms`** | 468 | `8.45 / 21.58 / 28.09 / 44.57 ms` | `1.36 / 12.99 / 21.48 ms` | `80 / 88 ms` | `3,770` (`11,919`) | `38.8 MiB` (`GC 666.3ms`, **`AX 1,476.5ms`**) |
| **3. Firefox Sighted** | `153.0` | `AMD Radeon (Mesa radeonsi Hardware WebRender)` | Disabled (`AT-SPI=0`) | 281 | `16.34 / 25.36 / 34.38 / 54.54 ms` | `3.20 / 18.72 / 26.16 ms` | `40 / 40 ms` | `3,757` | WebRender HW |
| **4. Firefox Active CtW A11y** | `153.0` | `AMD Radeon (Mesa radeonsi Hardware WebRender)` | **CtW Active (`AT-SPI=683`, `TreeWalk=250`)** | 260 | `16.56 / 31.68 / 53.02 / 74.38 ms` | `4.14 / 26.08 / 30.08 ms` | `40 / 48 ms` | `3,380` | WebRender HW |

*(Even in a 4-second smoke window, Active-A11y immediately exposes `1,476.5 ms` of `Blink::AXObjectCacheImpl` serialization work on Chromium and jumps Firefox's `rAF p99` from `34.38 ms` → `53.02 ms` and `RenderTurn p99` from `18.72 ms` → `26.08 ms`.)*

---

## 3. Ready-to-Fire Commands (Once New Architecture Lands)

### A. Sync Updated `sig-v2` Tree from Mac → `persvati-lan` + Incremental Rebuild + 50k-Frame Soak
```bash
# 1. Fast incremental sync from Mac (~1s):
rsync -az --delete --exclude 'target' --exclude 'node_modules' --exclude '.git' --exclude '.sig' --exclude '.sig-dev' \
  /Users/ember/sig/sig-v2/ persvati-lan:/home/ember/sig-perf-lab/sig-v2/

# 2. Rebuild web + release sigd (~6-15s warm) & run full 4-cell soak (~50k+ frames/cell: 4 browser processes x 115s @ 120Hz):
ssh persvati-lan '/home/ember/sig-perf-lab/scripts/run-bench.sh \
  --rebuild \
  --duration-sec 115 \
  --workers 4 \
  --refresh-hz 120 \
  --cdp-trace \
  --out /home/ember/sig-perf-lab/results/post-refactor-soak'
```

### B. Useful Flags on `scripts/run-bench.sh` / `scripts/holistic-soak-runner.mjs`
- `--rebuild`: Incrementally runs `pnpm build` + `cargo build --release --locked -p sigd -p sig-cli` using the warm caches in `/home/ember/sig-perf-lab`.
- `--reseed`: Rebuilds `/home/ember/sig-perf-lab/world-seed` from scratch (~10s) if `sigd` SQLite schema or wire format changed.
- `--cells <csv>`: Run a subset of cells during rapid iteration (e.g. `--cells chromium-a11y,firefox-a11y`).
- `--duration-sec <N> --workers <K>`: Controls per-cell soak window and number of independent browser OS processes (`4` workers × `115s` ≈ `55,000` frames on Chromium 120Hz / `27,600+` frames on Firefox; `5` workers × `130s` ≈ `39,000–78,000` frames across both engines).
- `--cdp-trace`: Captures CDP `Tracing` (`devtools.timeline,v8.execute,v8.gc,accessibility`) on Chromium Worker 0 for exact `GC` + `AXObjectCacheImpl` millisecond attribution.
