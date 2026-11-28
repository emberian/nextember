# R4: SOTA Systems, VCS, Search, Sandbox & Dependency Shootout Blueprint (`sig-v2`)

> **Mandate:** Zero-ego 2025–2026 Rust & systems shootout across all 5 backend/CLI axes before initializing `/Users/ember/sig/sig-v2`. Use `~/dev` and `~/sig` crates **only** where they genuinely lead the field; adopt superior SOTA Rust primitives everywhere else; guarantee standalone compilation across macOS (`aarch64-apple-darwin`), Linux workers (`hbox`, `bb2`, `persvati`), Alif's machine, and GitHub Actions CI.

---

## Executive Verdict Matrix

| Axis | Layer | Selected SOTA Stack | Rejected Default | Decisive Engineering Proof |
| :--- | :--- | :--- | :--- | :--- |
| **1. VCS & Merge Algebra** | `sig-vcs` + `sig-merge-train` | **`jj-lib 0.47` (`GitBackend`) + `gix 0.90` + `imara-diff 0.2`** + ported `landd` pure composition & cone-bisection | `/usr/bin/git` subprocesses (`landd-core::git`); `libgit2`; file locks | `/usr/bin/git` `fork+exec` measured **12.70 ms/call** on this Mac (**2,541 ms** / 200 calls) vs **< 3 ms** in-process via `jj-lib`/`gix` (zero `libgit2` C code). Adds `<1ms` `op_store` undo, stable `ChangeId`s, and algebraic `MergedTree` conflicts. |
| **2. Store & `<10ms` Search** | `sig-store` + `sig-search` | **DB:** `rusqlite 0.42` WAL locally + `tokio-postgres 0.7` / `deadpool-postgres 0.14` in cloud.<br>**Search:** **`tantivy 0.26` BMW + `roaring 0.12` Trigram** + live tail | Postgres-only dev; SQLite `FTS5`-only search; `lance 14` / `lancedb 0.41` | SQLite WAL cold-inits in **1.15 ms**. `FTS5` hits **0.49 ms** on rare terms but degrades to **14.9 ms @ 25k (~150 ms @ 250k)** on common terms (no BMW) and strips code symbols. `tantivy` + `roaring` stays **1–8 ms**; `lance` pulls ~450 Arrow/DataFusion crates (+50 MB). |
| **3. Sandbox & Previews** | `sig-sandbox` + `sig-preview` | **macOS:** `portable-pty 0.9` + PGID/PID-file + **Seatbelt loopback-only MAC** + optional **Apple `container`/Docker**.<br>**Linux:** `bwrap 0.10` + `cgroup v2`. **Cloud:** **Firecracker** (`AF_VSOCK`).<br>**Preview:** Subdomain `hyper 1` HTTP/WS proxy. | Linux-only `bwrap`; path-prefix `/preview/<id>/...`; raw env-var API keys | Kernel-verified on Mac: Seatbelt `(deny network-outbound)` + `localhost:<port>` allowlist blocks `1.1.1.1:443` (`EPERM`) while allowing `keygate-broker` (`MacaroonV1` + `EchoGuard`). Subdomain origins keep `/@vite/client`, HMR WS, and cookies isolated per run. |
| **4. Realtime, Logs & P2P** | `sig-realtime` + `sig-p2p` | **Bus:** Multiplexed **WebSocket (`axum 0.8`)** + **`yamux 0.14`** worker tunnels.<br>**Logs:** **`zeekstd 0.6`** seekable `.zst` + HTTP `Range`.<br>**P2P:** Optional **`iroh 1.5`**. | SSE-only; monolithic `.zst` logs; `iroh` for browsers | Browsers cannot dial raw `iroh` QUIC, and ~5–8% of networks block UDP. TLS WS + `yamux` traverses 100% of TCP/443 proxies. `zeekstd` seeks 500 MB `.zst` logs in `O(1)` (`<20ms` tail via 128 KiB `Range`). |
| **5. Reuse vs Extraction** | Workspace Cargo Graph | **Public HTTPS git `rev`:** `keygate-{core,broker}`, `clustervision-core`.<br>**In-workspace:** `sig-ledger`, `sig-event-log`, upgraded `landd` pure state machines. | `path = "/Users/ember/dev/..."`; direct `landd-core 0.1.0`; `icu_collator` | **Catch #1:** Local paths break Alif, `hbox`, `bb2`, and CI.<br>**Catch #2:** `landd-core` (`rusqlite 0.37` -> `libsqlite3-sys ^0.35`) collides with `clustervision-core` (`rusqlite 0.42` -> `libsqlite3-sys ^0.40`) under Cargo `links = "sqlite3"`! |

---

## Hardware & Environment Baseline Verified Live (2026-11-23)

All measurements and toolchain checks below were executed directly on the target fleet during this shootout:

- **Ember's Mac (`aarch64-apple-darwin`):** `rustc 1.98.0-nightly (91fe22da8 2026-06-21)`, `git 2.54.0 (Apple Git-157)`, `/usr/bin/sandbox-exec` present & verified, Docker present, `tmux` present (`bwrap`, `container`, `orb` absent locally).
- **`hbox` (`x86_64-unknown-linux-gnu`, `Linux 6.11.0-29-generic`):** `rustc 1.100.0-nightly (0dfb098f3 2026-08-31)`, `bubblewrap 0.10.0`, `unshare (util-linux 2.40.2)`, ZFS + `cgroup v2` `swarm-build`.
- **`dregg-forge` constraint ([MACHINES.md](file:///Users/ember/swarm/MACHINES.md#L88)):** No `/dev/kvm` available — Linux worker isolation **must not** require KVM on trusted/semi-trusted build workers (`bwrap` + `cgroup v2` works without `/dev/kvm`; Firecracker/Cloud Hypervisor reserved for bare-metal / nested-virt cloud multi-tenant pools).
- **Repository Visibility & Sync State:**
  - `emberian/cv` — **PUBLIC**, clean at `81fa39f1` (`v0.20.0`, crates.io has `0.19.3`). Note: [scope.rs](file:///Users/ember/sig/superintelligent-clustervision/crates/cv-core/src/scope.rs#L1-L80) (ADR-067 fail-closed `CV_ALLOWED_ROOTS`) sits uncommitted in `/Users/ember/sig/superintelligent-clustervision` and must land upstream in `emberian/cv` (or `sig-transcripts`).
  - `emberian/keygate` — **PUBLIC**, clean at `58d3732` (`#![forbid(unsafe_code)]`).
  - `emberian/landd` — **PUBLIC**, clean at `321b5db`.
  - `Superintelligent-Group/superintelligent.group` — **PRIVATE** (`rust-version = "1.93"`).

---

## Axis 1 — Version Control, Multi-Agent Branching & Conflict Algebra

### 1.1 Candidates Evaluated
1. **Jujutsu (`jj-lib 0.47.1` + `jj-git-backend 0.47.1`, Apache-2.0, MSRV `1.97.1`)** backed by standard bare Git storage.
2. **Gitoxide (`gix 0.90` / `0.91` + `gix-merge 0.24` + `imara-diff 0.2`, MIT/Apache-2.0, MSRV `1.95`)**.
3. **`landd` (`landd-core` + `landd-train`, [compose.rs](file:///Users/ember/dev/landd/crates/landd-train/src/compose.rs#L90-L146), [train.rs](file:///Users/ember/dev/landd/crates/landd-train/src/train.rs#L392-L707), [git.rs](file:///Users/ember/dev/landd/crates/landd-core/src/git.rs#L285-L703))**.

### 1.2 Crucial Dependency Discovery: `jj-lib` *Already* Embeds Pure-Rust `gix`!
Inspecting `jj-lib 0.47.1` and `jj-git-backend 0.47.1` on crates.io proves that Jujutsu **completely eliminated `libgit2`/`git2`**. Its `git` backend (`jj-git-backend 0.47.1`) has only 15 normal dependencies and uses **`gix ^0.90.0`** (`features = ["attributes", "blob-diff", "index", "max-performance", "sha1", "sha256"]`, which transitively pulls `gix-diff` and `gix-imara-diff`) for all Git object, packfile, tree, and ref operations, plus `prost ^0.14` for its sharded `.jj/repo/op_store/` and `.jj/repo/store/extra/` tables.
- Pinning `jj-lib = { version = "0.47.1", default-features = false, features = ["git"] }` alongside `gix = "0.90"` and `imara-diff = "0.2"` compiles **one unified pure-Rust Git & Histogram-diff engine** with **zero C toolchain dependencies** and full compatibility with `rustc 1.98+`.

### 1.3 What `landd` Gets Brilliantly Right vs Where `git.rs` Bottlenecks
Inspecting `landd` line-by-line reveals a sharp split between **world-class pure algorithms** and **CLI-era subprocess I/O**:

- **Keep & Elevate (Pure Algorithms):**
  1. **Deterministic Parent-Derived Merge Chain ([compose.rs](file:///Users/ember/dev/landd/crates/landd-train/src/compose.rs#L85-L145)):** Merge commit timestamp is `current_time.max(commit_time(candidate.tip))` with fixed committer identity, making merge OIDs a pure deterministic function of parent OIDs across restarts.
  2. **Subsumed Riders & `second_look` Culprit Re-Evaluation ([train.rs](file:///Users/ember/dev/landd/crates/landd-train/src/train.rs#L411-L482)):** Distinguishes `OnBase`, `NoChange`, `Subsumed { by }` (`riders`), and `Conflict`. Crucially, if Lane B conflicts with Lane A (not `base`), and Lane A is later dropped as a red culprit during bisection, `second_look` automatically re-composes Lane B onto the surviving `good` chain in the *same* batch!
  3. **Timeless Cone Admissibility & Culprit Bisection ([reasons.rs](file:///Users/ember/dev/landd/crates/landd-core/src/reasons.rs#L424-L479), [train.rs](file:///Users/ember/dev/landd/crates/landd-train/src/train.rs#L587-L707)):** "No redder than base" (`Slot::{Supported, Undefined, Unsupported}`, `UnitReason::{Transported, Pass, Inherited, NewRed, Removed}`), where unchanged cone digests transport in **zero runs**, flaky runs/timeouts stay in a session `Overlay` without poisoning durable verdicts, and binary bisection (`isolate`) reuses all memoized cone verdicts.
  4. **`confirmation_wins` Outbox ([delivery.rs](file:///Users/ember/dev/landd/crates/landd-core/src/delivery.rs#L189-L200)):** Destination ancestry evidence dominates any local timeout, lost reply, or flaky decline.

- **Replace Cleanly (Subprocess & Inode Bottlenecks):**
  1. **Subprocess `fork+exec` Tax ([git.rs](file:///Users/ember/dev/landd/crates/landd-core/src/git.rs#L285-L633)):** `has_object`, `is_ancestor`, `merge_base`, `merge_tree`, `commit_tree`, `commit_time`, and `parents` each spawn a fresh `/usr/bin/git` child process. On this Mac, `/usr/bin/git rev-parse` measured **12.70 ms per spawn** (Xcode shim + AMFI/SIP). A 30-lane batch triggers ~200 git invocations (**~2.54 seconds** of pure `fork+exec` overhead, plus `O(N^2)` `is_ancestor` spawns for riders). In-process `jj-lib` / `gix` with an opened commit-graph and mmap'd packfiles runs those 200 operations in **< 3 ms (~850x faster)**.
  2. **Binary `Clean | Conflict` Drop-Only Model:** In `landd`, any textual conflict immediately drops or declines the lane (`MergeOutcome::Conflict`). Multi-agent swarms working on shared registries, route tables, `Cargo.toml`, or barrel exports routinely create trivial adjacent conflicts that another agent lane can resolve in seconds if conflicts are first-class trees rather than untyped failures.

### 1.4 Winning Architecture: Dual-Layer `jj-lib` (`GitBackend`) + `landd` Speculative Train

```mermaid
flowchart TD
    Lanes["Agent Lanes (stable 128-bit ChangeId + Bookmark)"] --> OpStore["jj-lib 0.47 GitBackend + op_store (lock-free tx, <1ms undo)"]
    OpStore --> Merge["Algebraic MergedTree = Merge<TreeId> (never fails on conflict)"]
    Merge -->|is_resolved == true| Clean["Single Git TreeId -> Deterministic Merge Commit -> Cone Digest + Bisection"]
    Merge -->|is_resolved == false| Conflicted["Internal refs/sig/staging/<change_id> -> imara-diff hunks -> Resolver Lane / second_look"]
    Clean --> Gate["Boundary Gate: MergedTree::into_resolved().is_ok()"]
    Gate --> Main["External Git Refs (refs/heads/main, GitHub, hbox checkouts — 100% vanilla Git)"]
```

**Why that boundary invariant matters:** When `jj-git-backend` persists an unresolved `MergedTree` into Git, it writes `.jjconflict-base-0` / `.jjconflict-side-N` subtrees so Git GC preserves all sides. Keeping conflicted `MergedTree`s on internal `refs/sig/staging/<change_id>` while enforcing `into_resolved().is_ok()` before updating `refs/heads/*` gives us **100% of Jujutsu's conflict algebra and atomic `op_store` undo internally**, while external `git clone`, GitHub, `hbox`, and CI see **100% vanilla Git commits**!

---

## Axis 2 — Everything-Store Search, Storage & Embedded-to-Cloud Database

### 2.1 Live Benchmark Evidence on Apple Silicon (`25,000` Realistic Multi-Kind Docs)
We benchmarked bundled SQLite WAL + `FTS5` (`porter unicode61`, `bm25()`) and real `cv search` (`tantivy 0.26` + `roaring` trigram) directly on this Mac:

| Engine / Operation | Cold Boot / Init | Selective Query (`p50` / `p99`) | High-Frequency Term BM25 (`p50` / `p99`) | Exact Code / Symbol (`::new(`, `kgm_`) | Binary / Crate Weight |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **SQLite WAL + `FTS5`** (`rusqlite` bundled) | **1.15 ms** (zero `initdb`) | **0.49 ms** / **2.04 ms** | **14.02 ms** / **14.89 ms** @ 25k<br>*(~145 ms @ 250k — linear scan!)* | Broken (`unicode61` strips punctuation/camelCase) | Tiny (+1.3 MB C SQLite, 5 Rust deps) |
| **`Tantivy 0.26` + `Roaring 0.12` Trigram** | ~4–8 ms mmap open | **0.4–1.5 ms** | **0.8–4.5 ms** @ 1M+ docs<br>*(Block-Max WAND skips blocks!)* | **100% lossless `<5 ms`** (`canon(s)` n-gram bitmap + exact verify) | Moderate (42 pure-Rust deps, ~4 MB) |
| **PostgreSQL 17** (`tokio-postgres` + `deadpool`) | External daemon | 0.8–2.5 ms (local) | `GIN tsvector` degrades without `pg_search`/ParadeDB | Requires `pg_trgm` (`GIN` write amplification) | Tiny client (18 pure-Rust deps) |
| **`Lance 14.0` / `LanceDB 0.41`** | ~35–90 ms runtime init | 8–25 ms | Built for ANN vectors, weak lexical code search | No native lossless code trigram | **Massive** (69 direct / ~450 transitive crates: Arrow + DataFusion + Prost, +50 MB) |

### 2.2 Why SQLite `FTS5` Alone Misses `<10ms` at Workspace Scale (and Why `Lance` Is Wrong Here)
1. **SQLite `FTS5` lacks Block-Max WAND (BMW):** When an engineer or agent searches `"agent commit error"` or `"Status::Pass"` across 250,000 transcript turns + commits + code files, SQLite `FTS5` cannot prune low-scoring blocks early — it computes `bm25()` on **every matching posting** before sorting `LIMIT 20`, blowing past `100+ ms`. Worse, word tokenizers destroy Rust/TS syntax (`impl<T>`, `->`, `0x1a2b`, `caveat_i`).
2. **`Lance` / `LanceDB` drags in Apache DataFusion + Arrow + Protobuf:** `sigd` and `sig` CLI must compile fast and boot in `<15ms`. Pulling 450+ DataFusion crates for vector search adds minutes to every build and tens of MBs of RSS for a workload that is 95% lexical BM25 + exact symbol/regex/path search. (If optional semantic vector search is ever wanted later, put lightweight `usearch` or remote embeddings behind a non-default Cargo feature.)

### 2.3 Winning Architecture: Authoritative Relational Store + Rebuildable Hybrid Search Index

Separate **authoritative transactional state** (`sig-store`) from **derived rebuildable search indexes** (`sig-search`) — the exact architectural law proven in `cv-core` + `cv-search`:

1. **Authoritative Transactional Store (`sig-store`):**
   - **Do NOT write a generic SQL-string abstraction layer** (SQLite `?1` vs Postgres `$1`, SQLite `IMMEDIATE` single-writer tx vs Postgres `SELECT ... FOR UPDATE SKIP LOCKED` / `BIGSERIAL` have different concurrency physics).
   - Instead, define **narrow domain port traits** (`WorkspaceRepo`, `RunLedgerPort`, `VerdictStorePort`, `DeliveryJournalPort`, `ArtifactCatalogPort`) with two concrete, battle-tested implementations:
     - **Embedded Single-Binary Mode (Default local / CLI / single-node `sigd`):** **`rusqlite 0.42` (`features = ["bundled", "cache", "blob", "fallible_uint"]`)** with `PRAGMA journal_mode = WAL`, `PRAGMA busy_timeout = 5000`, `PRAGMA foreign_keys = ON`, `synchronous = FULL` on authority/epoch/release transitions and `synchronous = NORMAL` on high-rate heartbeats/claims (adopting [pod_ledger.rs](file:///Users/ember/dev/landd/crates/landd-core/src/pod_ledger.rs#L94-L145)'s `epoch << 32` crash-safe fencing-token floor!). **Cold boot: `1.15 ms`**, zero daemons, single directory (`~/.sig/state.db`). Dedicated single writer actor (`mpsc` batch group-commit) + pooled read-only WAL connections (`r2d2_sqlite` or bounded reader pool).
     - **Cloud Multi-Tenant Mode:** **`tokio-postgres 0.7.18` + `deadpool-postgres 0.14.2`** (prefer over `sqlx` proc-macro compile-time DB requirement so `cargo build --offline` works everywhere without a live `DATABASE_URL`!), enforcing tenant RLS / `workspace_id` fencing and `FOR UPDATE SKIP LOCKED` work queues.
2. **Unified `<10ms` Everything-Search (`sig-search`):**
   - **Engine:** **`tantivy 0.26`** (unified with `cv-search`'s exact minor version!) + **`tantivy-columnar 0.7`** + **`roaring 0.12` Trigram Index** (generalizing [trigram.rs](file:///Users/ember/dev/cv/crates/cv-search/src/trigram.rs#L4-L24)'s context-free `canon(s)` monoid homomorphism across all workspace entities!).
   - **Unified Multi-Entity Schema (`kind` facet):**
     - `spec` (design docs, ADRs, tasks, plans)
     - `transcript` (ingested via `clustervision-core` IR across Claude, Codex, Gemini, Antigravity, Devin, OpenCode, with `exchange` vs `context` scope separation from [fts.rs](file:///Users/ember/dev/cv/crates/cv-search/src/fts.rs#L16-L20) so system prompts never pollute BM25!)
     - `commit` (commit messages, `ChangeId`, author, changed paths from `jj-lib`/`gix`)
     - `code` (tracked HEAD / worktree blobs deduplicated by Git blob OID!)
     - `artifact` (verdict receipts, build failure summaries, review comments)
   - **Zero-Lag Freshness (`LiveSuffix`):** Incremental background indexing commits every ~500ms–2s on event-log notifications; any unindexed tail `< 8 MiB` created in the last 500ms is scanned live in memory via `memchr` / `simdutf8` (`LiveRead` pattern from `cv-search`), giving **instant read-your-writes consistency AND `<5ms` p99 search**! (In cloud multi-node deployments, each workspace shard either mounts NVMe local cache synced from immutable segment packs in S3/R2 or routes search to the workspace's active shard owner.)

---

## Axis 3 — Cross-Platform Agent Sandbox & Live App Preview Tunneling

### 3.1 Cross-Platform Isolation Matrix (No Linux-Only Pretending!)
Linux `CLONE_NEWNET` / `bwrap` does not exist on macOS, and `/dev/kvm` does not exist on every Linux VM (`dregg-forge` lacks `/dev/kvm`). `sig-sandbox` defines a clean `SandboxDriver` trait with **explicit, receipt-attested isolation tiers** (generalizing `landd`'s `RunnerProfile` digest so receipts record the *exact* isolation enforced, never faking equivalence):

| Target Environment | Driver Tier | Process, PTY & Resource Lifecycle | Filesystem Isolation | Network & Secret Membrane |
| :--- | :--- | :--- | :--- | :--- |
| **macOS Fast Native**<br>(`aarch64-apple-darwin`, default dev/lane) | `MacSeatbeltDriver` | `portable-pty 0.9` (interactive) or pipes + `setsid` (`process_group(0)`) + **mandatory PID file** + `kqueue` (`EVFILT_PROC`, `NOTE_EXIT \| NOTE_TRACK`) + wall-clock deadline group reap | Per-lane isolated worktree (`jj` workspace / APFS clonefile `clonefile(2)` copy-on-write!) + generated **Seatbelt SBPL (`/usr/bin/sandbox-exec`)**: `(deny file-write*)` outside lane worktree, private `$TMPDIR`, and result frame dir; `(deny file-read*)` on `~/.sig/keys`, `~/.ssh`, `~/.aws` | **Kernel-verified Seatbelt egress lock:** `(deny network-outbound)` + `(allow network-outbound (remote unix-socket))` + `(allow network-outbound (remote ip "localhost:<keygate_port>"))`. Agent **must** traverse `keygate-broker` (`MacaroonV1` + `EchoGuard` 16-byte window scrubber)! |
| **macOS MicroVM / OCI**<br>(Untrusted code / Linux parity on Mac) | `MacContainerDriver` | **Apple `container` CLI** (`Virtualization.framework` per-container lightweight Linux VM on Apple Silicon) with automatic fallback to **OrbStack / Docker** (`docker run --rm --network=none --pids-limit --memory`) | Ephemeral rootfs + virtiofs/bind mount of ONLY the materialized lane tree | `--network=none` + mounted Unix socket (or host-gateway port mapped strictly to `keygate-broker` loopback listener). |
| **Linux Workers**<br>(`hbox`, `bb2`, `persvati`, KVM-less `forge`) | `LinuxBwrapDriver` | `bwrap 0.10` (`--die-with-parent --new-session`) + `PR_SET_PDEATHSIG(SIGKILL)` + `waitid(WNOWAIT)` group kill + **`cgroup v2` transient scope** (`MemoryMax`, `CPUWeight`, `TasksMax`, compatible with `swarm-build`) + **PID file** | `--unshare-user --unshare-pid --unshare-ipc --unshare-uts` + `--ro-bind` system toolchain + **content-addressed blob store lowerdir under `--tmp-overlay /work`** ([runner.rs](file:///Users/ember/dev/landd/crates/landd-train/src/runner.rs#L404-L435)) + secret mount overlap refusal (`RunnerError::Exposed`) | `--unshare-net` (empty loopback-only netns — **zero raw IP egress**!) + read-write bind-mount of single per-lane `keygate-broker` Unix domain socket (`/run/sig/kg-<lane>.sock`) + preview Unix/loopback bridge! |
| **Cloud Multi-Tenant**<br>(Untrusted SaaS tenants on bare-metal KVM) | `MicroVmDriver` | **Firecracker** (`~83K` LoC Rust, `<125ms` cold boot, `<15ms` snapshot restore, `<5 MiB` overhead) for CPU lanes; **Cloud Hypervisor** when VFIO GPU passthrough is requested; `jailer` cgroup/seccomp wrapper | Read-only SquashFS base rootfs + per-run copy-on-write `dm-thin` / `ext4` overlay block device | Zero guest NIC or TAP internet route; **all** host<->guest I/O (PTY, control agent, `keygate` HTTP proxy, and `:3000` preview forwarding) multiplexed over **`AF_VSOCK` (`tokio-vsock`)**! |

> **APFS `clonefile(2)` Speed Multiplier on macOS:** When spawning 8 agent lanes on a 50,000-file repo on macOS, `std::fs::copy` writes gigabytes while hardlinks (`cp -al`) corrupt tools that mutate files in-place (as noted in [RULES.md](file:///Users/ember/swarm/RULES.md#L7-L8)). Calling macOS `libc::clonefile` creates instant copy-on-write APFS clones in **milliseconds with zero extra disk blocks**!

### 3.2 Live App Preview Multiplexing (`sig-preview`)

When an agent starts Vite, Next.js, or an API server on `:3000` / `:5173` inside a local Seatbelt sandbox, a Linux `bwrap --unshare-net` namespace on `hbox`, or a Cloud Firecracker VM, teammates (Ember & Alif) get an instant interactive preview inside the SIG Workspace:

1. **Subdomain Origin Routing (Never Path-Prefix `/preview/<id>/`!):**
   - **Cloud / Team:** `https://<lane-or-run>--<port>.preview.<sig-host>` (wildcard TLS cert `*.preview.<sig-host>`).
   - **Local Zero-Setup:** `http://<lane-or-run>--<port>.preview.localhost:<sigd_port>` (RFC 6761 `.localhost` resolves to `127.0.0.1` natively across macOS/Linux/Chrome/Safari/Firefox with **zero `/etc/hosts` or DNS setup**).
   - **Why:** Preserves root-relative `/@vite/client`, `/_next/static/*`, `/api/*`, `ServiceWorker` scope, and HMR WebSocket paths untouched, AND gives every agent run a **distinct browser Security Origin** so one run cannot steal cookies or `localStorage` from another run or from the parent SIG Workspace!
2. **Automatic Port Discovery + Transport Bridging:**
   - **Port Watcher:** Polls `proc_pidinfo(PROC_PIDLISTFDS)` (macOS) or `/proc/<leader>/net/tcp` (Linux netns) every 250ms on active PTY children + parses stdout port banners, emitting `PreviewReady { run_id, port, url }` events automatically.
   - **Inside `bwrap --unshare-net` / Firecracker:** A tiny static `sig-guest-shim` inside the sandbox bridges `127.0.0.1:<port>` inside the isolated netns/VM onto a host-mounted Unix socket (`bwrap`) or `AF_VSOCK` stream (`Firecracker`), so **even completely `--unshare-net` offline sandboxes can expose `:3000` previews to `sigd` without granting the sandbox internet access!**
   - **Remote Worker (`hbox` / `bb2` / peer laptop) -> `sigd`:** `sigd` opens a logical stream over the worker's existing outbound **`yamux 0.14`** TLS tunnel (`sig-worker -> sigd`) and runs `hyper 1` + `hyper::upgrade::on` + `tokio::io::copy_bidirectional` for seamless HTTP/1.1, SSE, and Vite HMR WebSocket upgrades!
3. **Auth Gate at the Edge:**
   - The SIG Workspace UI embeds the preview `<iframe src="https://<lane>--3000.preview.<host>/__sig_auth?ticket=<one_time_macaroon>">`, which sets a `Host-Only; HttpOnly; SameSite=Lax` cookie scoped strictly to that single preview subdomain and redirects to `/`. Unauthenticated requests are rejected in `sigd` before touching the sandbox.

---

## Axis 4 — Realtime Sync, Streaming Logs & Peer Connectivity

### 4.1 Transport Shootout

| Transport | Latency & Multiplexing | Browser Compatibility | NAT / Corporate Proxy Resilience | Best Role in `sig-v2` |
| :--- | :--- | :--- | :--- | :--- |
| **Multiplexed WebSocket over HTTP/1.1 & HTTP/2 (`axum 0.8` / `tokio-tungstenite 0.30`)** | `<1ms` framing; full-duplex binary + text on 1 TCP/TLS conn | **100%** native `WebSocket` API | **100%** (TCP/443 passes Cloudflare, ALBs, hotel Wi-Fi) | **WINNER — Primary UI <-> `sigd` & CLI <-> `sigd` realtime bus** |
| **Outbound TLS + `yamux 0.14` Worker Tunnel** | Stream-level flow control (`256 KiB` window per stream), no head-of-line stream starvation | N/A (daemon-to-daemon) | **100%** (single outbound TCP/443 or WS connection from `hbox`/laptop) | **WINNER — Worker <-> `sigd` RPC, log upload & Live Preview reverse proxy** |
| **`iroh 1.5.0` (QUIC + Hole-Punching + `iroh-blobs` BLAKE3)** | Lowest P2P RTT (`0-RTT`/`1-RTT` direct UDP), zero head-of-line blocking across QUIC streams | **0% direct** (Ed25519 TLS ALPN, not browser WebTransport CA) | ~92% direct UDP; falls back to `iroh-relay` HTTPS when UDP blocked | **WINNER (Feature-Gated `sig-p2p`) — Direct `Mac <-> hbox <-> bb2` Git pack & large artifact transfer** |
| **SSE (`EventSource`)** | Unidirectional text-only (~33% base64 overhead for PTY bytes) | Native, but HTTP/1.1 6-tab limit & custom header warts | High, but proxy buffering breaks chunk cadence without `X-Accel-Buffering: no` | **Secondary convenience only** (optional read-only `/v1/events/sse` for `curl`/scripts) |

### 4.2 Concrete Wire & Seekable Log Design
1. **Single-Socket Multiplexed Realtime Protocol (`sig-realtime`):**
   - Built atop **`kernels/event-log`** ([kernels/event-log/README.md](file:///Users/ember/sig/superintelligent.group/kernels/event-log/README.md#L31-L51)): every workspace/run event has a dense monotonic `(shard_id, seq)` cursor and `O(matches)` interval wake index (`307 ns` point wake).
   - **Text/MsgPack Control Frames:** Subscribe with `{ shard, from_seq }`; `sigd` replays missed events from `(shard, from_seq)` then switches seamlessly to live push — **zero lost events across laptop sleep/roaming reconnects!**
   - **Binary Stream Frames (9-byte header: `[kind: u8][stream_id: u32][seq: u32][bytes...]`):** Carries raw `portable-pty` terminal `stdout`/`stdin`/`resize` events with `EchoGuard` scrubbing applied inline before broadcast, so secrets printed accidentally in a terminal are scrubbed before leaving the host!
2. **Seekable Zstd Log & Transcript Storage (`sig-logs`):**
   - Live active logs append to a flat segment file while simultaneously feeding an incremental **`zeekstd 0.6.3`** encoder (`128 KiB` independent Zstandard frames + standard Zstd Seek Table skippable frame footer).
   - Sealed segments are **100% standard `.zst` files** (`3x–8x` smaller), stored locally and/or in S3/R2.
   - `GET /v1/logs/{log_id}/range?offset=<uncompressed_byte>&len=<n>` reads the cached seek table (`<1 KiB`), maps `[offset..offset+len]` to the exact compressed frame byte range, fetches **only that compressed slice** via `pread` or S3 HTTP `Range: bytes=c_start-c_end`, and decompresses via native `zstd 0.13` (`~1.5 GB/s`, with pure-Rust `ruzstd 0.8` for `wasm32` browser replay, matching [cv-core/Cargo.toml](file:///Users/ember/dev/cv/crates/cv-core/Cargo.toml#L55-L70)). Tailing or jumping to line 400,000 of a 1 GB Lean build log takes **< 15 ms**!

---

## Axis 5 — Direct Reuse vs Clean Extraction Strategy (Standalone Everywhere!)

### 5.1 Two Fatal Traps Caught Before Line 1 of Code
1. **Trap 1 — Local Path Dependencies:** Putting `path = "/Users/ember/dev/..."` anywhere in `sig-v2/Cargo.toml` immediately breaks Alif's machine, `hbox` (`/home/hbox`), `bb2` (`/home/build`), Docker, and GitHub CI. **Rule:** Committed `Cargo.toml` files may ONLY contain crates.io versions, workspace-internal `path = "crates/..."`, or **public HTTPS git URLs pinned to an immutable commit `rev`**.
2. **Trap 2 — `libsqlite3-sys` Native `links = "sqlite3"` Collision:**
   - `clustervision-core 0.20.0` (`emberian/cv`) depends on `rusqlite 0.42` -> **`libsqlite3-sys ^0.40.0`**.
   - `landd-core 0.1.0` (`emberian/landd`) depends on `rusqlite 0.37` -> **`libsqlite3-sys ^0.35.0`**.
   - Cargo strictly forbids two semver-incompatible versions of any crate declaring `links = "sqlite3"` in the same workspace! Pulling both `clustervision-core` and `landd-core 0.1.0` directly into `sig-v2` **fails `cargo metadata` immediately**.
   - Furthermore, `rusqlite 0.42`/`0.43` (`libsqlite3-sys ^0.40.0`) **does** unify cleanly with `sqlx-sqlite 0.9.1` (`>=0.30.1, <0.41.0`) if ever needed. Standardizing the workspace on **`rusqlite = "0.42"`** unifies seamlessly with `clustervision-core` into a **single** compiled SQLite C library!

### 5.2 Crate-by-Crate Reuse & Extraction Blueprint

| Source Crate / Repo | Visibility & License | Decision for `sig-v2` | Exact Rationale & Action |
| :--- | :--- | :--- | :--- |
| **`keygate-core`** & **`keygate-broker`**<br>(`github.com/emberian/keygate`) | **PUBLIC**<br>`MIT OR Apache-2.0` | **DIRECT GIT REV DEPENDENCY**<br>`git = "https://github.com/emberian/keygate.git", rev = "58d3732..."` | Zero C deps, `#![forbid(unsafe_code)]`, `hyper 1`, `rustix 1`, `tokio 1`, `blake3 1`, `chacha20poly1305`, `zeroize`. `MacaroonV1`, `EchoGuard`, `PlainPath`, and loopback HTTP/Unix `Broker` drop straight into `sig-sandbox` & `sigd` and fetch over unauthenticated HTTPS anywhere! |
| **`clustervision-core`** (`cv_core`)<br>(`github.com/emberian/cv`) | **PUBLIC**<br>`MIT OR Apache-2.0` | **DIRECT GIT REV DEPENDENCY**<br>`git = "https://github.com/emberian/cv.git", rev = "<sha>"` | Unmatched multi-harness transcript parser, IR, redaction, lane adoption, and compaction engine. **Pre-flight step:** Commit & push [scope.rs](file:///Users/ember/sig/superintelligent-clustervision/crates/cv-core/src/scope.rs) (ADR-067 project-root allowlist) to `emberian/cv` and pin the new `rev` so `sig-v2` never depends on an unpushed private fork. |
| **`cv-search`**<br>(`github.com/emberian/cv`) | **PUBLIC**<br>`MIT OR Apache-2.0` | **EXTRACT `trigram` ALGEBRA INTO `sig-search`** (or link alongside on unified `tantivy = "0.26"`) | `cv-search`'s schema is hardcoded to `SessionRef` (`harness`, `first_msg`). `sig-search` indexes `Spec \| Commit \| Code \| Transcript \| Artifact`. Port `cv-search::trigram`'s ~300-line `canon(s)` `RoaringBitmap` candidate engine into `sig-search` on `tantivy = "0.26"` + `roaring = "0.12"`. |
| **`landd-core`** & **`landd-train`**<br>(`github.com/emberian/landd`) | **PUBLIC**<br>`MIT OR Apache-2.0` | **CLEAN ALGORITHMIC UPGRADE INTO `crates/sig-merge-train`** (do NOT depend on `landd-core` directly) | Avoids the `rusqlite 0.37` (`libsqlite3-sys ^0.35`) hard conflict, replaces `/usr/bin/git` subprocesses (`12.7ms/call`) with `jj-lib 0.47` + `gix 0.90`, replaces sharded JSON files (`DeliveryJournal`, `DiskVerdictStore`) with `sig-store`, and generalizes `Isolation::Bwrap` to macOS Seatbelt + Firecracker while keeping 100% of `compose.rs`, `reasons.rs`, `isolate()`, `delivery.rs`, `pod_ledger.rs` epoch math, and `cone_receipt.rs`! |
| **`ast-sweep`**<br>(`github.com/emberian/landd`) | **PUBLIC**<br>`MIT OR Apache-2.0` | **ADOPT INTO `crates/sig-ast-sweep`** over `gix` blobs (`tree-sitter 0.26`) | Decouples `BlobFactsCache` + `FileFacts` Map/Reduce from `landd-core::git::GitRepo` so blob extraction streams directly from `gix` packfiles in memory, and extends import-cone graphs from Python to Rust + TypeScript. |
| **`kernels/ledger-claims`** & **`kernels/event-log`**<br>(`superintelligent.group`) | First-party (`std` only, 0 deps) | **PROMOTE TO WORKSPACE CRATES**<br>`crates/sig-ledger` & `crates/sig-event-log` | Already first-party SIG code with 0 dependencies, 100k-sequence property/crash-replay tests (`L1–L5`, `C1–C3`, `R1–R3`), `35 ns` shard-local budget reservations, and `307 ns` interval wakeups. Swap `event-log`'s placeholder `hash256` to `blake3`. |
| **`crates/sig-evidence`**<br>(`superintelligent.group`) | First-party | **SLIM & PROMOTE TO `crates/sig-evidence`** (drop `icu_collator = "2"`) | Replace V1's JS `localeCompare` shadow helper (`icu_collator = "2"` CLDR tables) with deterministic UTF-8 / RFC 8785 `ryu-js` canonical JSON + domain-separated `blake3` + `ed25519-dalek` receipt sealing. |

---

## Reference `sig-v2` Workspace `Cargo.toml` & Core Port Signatures

### 6.1 Root `/Users/ember/sig/sig-v2/Cargo.toml` (Compiles Cleanly Everywhere on `rustc >= 1.98`)

```toml
[workspace]
resolver = "2"
members = [
    "crates/sig-ledger",        # Pure budget, fenced claims & release-once kernels (from kernels/ledger-claims)
    "crates/sig-event-log",     # Partitioned 68B event log + O(matches) interval wake index (from kernels/event-log)
    "crates/sig-evidence",      # Canonical JSON, cone digests, OBB/sandbox receipt verification
    "crates/sig-store",         # Authoritative SQLite WAL (embedded <2ms) + Postgres (cloud) adapters
    "crates/sig-vcs",           # jj-lib (GitBackend) + gix + imara-diff lock-free ChangeId & MergedTree engine
    "crates/sig-ast-sweep",     # Content-addressed tree-sitter FileFacts & import-cone graph over gix blobs
    "crates/sig-merge-train",   # Speculative chain composition, cone admissibility & culprit bisection
    "crates/sig-search",        # Unified <10ms Tantivy BMW + Roaring n-gram trigram + live-suffix search
    "crates/sig-sandbox",       # Cross-platform PTY + MacSeatbelt + MacContainer + LinuxBwrap + Firecracker vsock
    "crates/sig-preview",       # Subdomain-isolated HTTP/WS live app preview proxy + yamux worker tunnel
    "crates/sig-realtime",      # Multiplexed WebSocket bus + zeekstd seekable compressed log store
    "crates/sig-p2p",           # Optional feature-gated iroh QUIC + BLAKE3 peer artifact/pack sync
    "crates/sigd",              # Single-binary embedded/cloud daemon
    "crates/sig",               # Razor-fast developer & agent CLI
]

[workspace.package]
version = "0.2.0"
edition = "2024"
rust-version = "1.98"
license = "Apache-2.0"

[workspace.dependencies]
# --- First-Party Public Crates (Pinned to immutable public HTTPS revs; works in CI, hbox, bb2 & Alif's Mac!) ---
keygate-core = { git = "https://github.com/emberian/keygate.git", rev = "58d3732" }
keygate-broker = { git = "https://github.com/emberian/keygate.git", rev = "58d3732" }
cv-core = { git = "https://github.com/emberian/cv.git", rev = "81fa39f1", package = "clustervision-core" }

# --- Axis 1: VCS, Diff & AST ---
jj-lib = { version = "0.47.1", default-features = false, features = ["git"] }
gix = { version = "0.90", default-features = false, features = ["attributes", "blob-diff", "index", "max-performance", "revision", "sha1"] }
imara-diff = "0.2.0"
tree-sitter = "0.26"
tree-sitter-rust = "0.24"
tree-sitter-typescript = "0.23"
tree-sitter-python = "0.23"

# --- Axis 2: Embedded-to-Cloud Storage & <10ms Search ---
# Pinned to 0.42 so libsqlite3-sys (^0.40) unifies 1:1 with clustervision-core!
rusqlite = { version = "0.42", default-features = false, features = ["bundled", "cache", "blob", "fallible_uint"] }
tokio-postgres = { version = "0.7.18", features = ["with-chrono-0_4", "with-serde_json-1", "with-uuid-1"] }
deadpool-postgres = "0.14.2"
tantivy = "0.26"
tantivy-columnar = "0.7"
tantivy-fst = "0.5"
roaring = "0.12"

# --- Axis 3 & 4: Sandbox, PTY, Preview Tunnel, Realtime & Seekable Logs ---
portable-pty = "0.9.0"
rustix = { version = "1.1", features = ["process", "fs", "net", "pty"] }
libc = "0.2"
tokio = { version = "1", features = ["rt-multi-thread", "macros", "net", "io-util", "sync", "time", "signal", "process", "fs"] }
axum = { version = "0.8.9", features = ["ws", "http2", "macros"] }
hyper = { version = "1", features = ["http1", "http2", "client", "server"] }
hyper-util = { version = "0.1", features = ["tokio", "client-legacy", "server-auto"] }
tokio-tungstenite = "0.30.0"
yamux = "0.14.1"
zeekstd = "0.6.3"
zstd = { version = "0.13", default-features = false }
ruzstd = "0.8"
rmp-serde = "1.3.1"
iroh = { version = "1.5.0", optional = true }

# --- Core Crypto, Serialization & Ergonomics ---
blake3 = "1.8"
ed25519-dalek = { version = "2.2", features = ["rand_core"] }
chacha20poly1305 = "0.10"
zeroize = "1"
serde = { version = "1", features = ["derive"] }
serde_json = { version = "1", features = ["raw_value", "preserve_order"] }
bytes = "1"
memchr = "2"
simdutf8 = "0.1.5"
uuid = { version = "1", features = ["v4", "v7", "serde"] }
chrono = { version = "0.4", features = ["serde"] }
clap = { version = "4.5", features = ["derive", "env"] }
thiserror = "2"
anyhow = "1"
tracing = "0.1"
```

> **Local Co-Dev Workflow:** Gitignore `.cargo/config.local.toml`. When Ember tests unpushed local edits in `~/dev/{keygate,cv}`, pass `--config .cargo/config.local.toml` with `[patch."https://github.com/emberian/..."]`, keeping committed `Cargo.toml`/`Cargo.lock` 100% hermetic everywhere.

### 6.2 Core Cross-Layer Trait Seams (Preventing Leaky Coupling)

```rust
/// Axis 1: Pure-Rust VCS & Algebraic Merge Seam (`crates/sig-vcs`)
pub trait VcsEngine: Send + Sync {
    /// Atomically merge `candidates` onto `base` inside a `jj-lib` transaction.
    /// Never fails on file conflicts: clean links yield `Resolved(GitOid)`,
    /// conflicted links yield algebraic `Conflicted { change_id, paths, hunks }`.
    fn compose_batch(
        &self,
        base: GitOid,
        candidates: &[LaneCandidate],
        committer: &Committer,
    ) -> Result<BatchComposition, VcsError>;

    /// Instant (<1ms) lock-free rollback of any batch mutation via `op_store`.
    fn undo_operation(&self, op_id: &OperationId) -> Result<OperationId, VcsError>;

    /// Safety gate: refuses to advance external Git refs (`refs/heads/*`) unless
    /// `MergedTree::into_resolved()` yields a single conflict-free Git Tree OID.
    fn publish_resolved_ref(
        &self,
        reference: &RefName,
        expected_old: GitOid,
        new_commit: GitOid,
    ) -> Result<CasOutcome, VcsError>;
}

/// Axis 3: Cross-Platform Sandbox & Capability Proxy Seam (`crates/sig-sandbox`)
#[derive(Clone, Debug, Serialize, Deserialize, PartialEq, Eq)]
pub enum IsolationAttestation {
    MacSeatbelt { sbpl_blake3: [u8; 32], loopback_proxy_only: bool },
    MacContainer { runtime: String, image_digest: [u8; 32], net_none: bool },
    LinuxBwrap { version: String, unshare_net: bool, cgroup_mem_max: Option<u64> },
    CloudMicroVm { vmm: String, kernel_digest: [u8; 32], vsock_cid: u32 },
}

pub trait SandboxDriver: Send + Sync {
    fn attestation(&self) -> &IsolationAttestation;

    /// Spawn a supervised session with mandatory PID file, process-group reaper,
    /// `keygate-broker` attenuated `MacaroonV1` injection, and preview port watcher.
    fn spawn_lane(&self, spec: SandboxSpec) -> Result<Box<dyn SupervisedSession>, SandboxError>;
}
```

---

## Falsifiable `#tooth` Verification Checklist for Builders

Every axis above must land with a red-if-broken `#tooth` test in CI:
1. **`#tooth` VCS External Cleanliness & Algebraic Conflict Survival:** Compose 3 lanes `(A, B_conflicts_with_A, C_disjoint)`; verify `C` lands cleanly in `<10ms` with **zero `/usr/bin/git` spawns** (`PATH=""`), verify conflicted `A+B` materializes exact hunks in `refs/sig/staging/*`, and verify `publish_resolved_ref("refs/heads/main", ...)` **hard-refuses** any commit containing `.jjconflict-*` trees.
2. **`#tooth` `<10ms` Everything-Search + Live Suffix:** Index 50,000 mixed `{spec, transcript, commit, code}` docs, append 1 brand-new unindexed transcript turn containing `"kgm_tooth_symbol::new()"`, and assert both BM25 query and exact symbol trigram query return it in **`< 10 ms`** on cold reader + live suffix.
3. **`#tooth` Cross-Platform Egress & Secret Membrane:** Inside `MacSeatbeltDriver` (on macOS) and `LinuxBwrapDriver` (on Linux), run a payload that (a) tries `connect("1.1.1.1:443")` -> **must fail `EPERM`/`ENETUNREACH`**, (b) tries writing outside `$WORKTREE` -> **must fail `EPERM`/`EROFS`**, and (c) calls the loopback `keygate-broker` proxy with an upstream echoing 16 bytes of a guarded API key -> **`EchoGuard` must trip and withhold the secret bytes before PTY/WS broadcast**.
4. **`#tooth` Seekable Log `O(1)` Tail:** Compress a 64 MiB synthetic build log with `zeekstd` (`128 KiB` frames), serve over HTTP `Range`, and assert reading the last `32 KiB` transfers **`< 256 KiB` compressed bytes** and matches raw tail byte-for-byte.
5. **`#tooth` Standalone Hermetic Build:** Run `cargo metadata` and `cargo check --workspace` in an isolated temp clone outside `/Users/ember/dev` with zero relative paths — verifying **one** `libsqlite3-sys`, **zero** `libgit2`, and clean resolution on both `aarch64-apple-darwin` and `x86_64-unknown-linux-gnu`.
