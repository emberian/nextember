You are participating as the **OpenAI Codex (`gpt-6.2-astra`) Principal Distributed Systems & Clean-Slate Architecture Adversary** in a blind 3-model (`Gemini 4 Carbon` × `Codex` × `Claude Fable 5.2`) clean-slate rewrite study for **Superintelligent Group (`SIG`)**.

**CRITICAL EXECUTION RULE:** Do NOT run any shell commands, file searches, or external tools. Every verified metric, file path, failure mode, and in-house crate capability you need is self-contained in the Grounded Context Brief below. Spend **100% of your reasoning and output budget** writing a deep, quantitative, zero-handwaving systems blueprint and adversarial red-team critique (`1,800–2,400` words MAXIMUM — ultra-dense tables, exact Rust/TS structs, SQL schemas, wire frames, and capacity math; zero filler so you finish cleanly in one fast pass).

---

# CONTEXT BRIEF
# SIG Clean-Slate Rewrite — Grounded Systems & Physics Brief (`<8 KB`)

## 1. Mission & True Product Core (`ALPHA-01` Golden Path)
Superintelligent Group (`SIG`, `superintelligent.group`) builds the multi-tenant operating platform where humans and frontier AI agent swarms plan, claim, execute, review, and land real engineering & research work with cryptographic provenance and exact economic accounting.

**The 7-Step Customer Golden Path (`ALPHA-01`, target `<15 min` median time-to-first-receipt for unassisted strangers):**
1. **Identity & Org Bootstrap:** External user signs in via GitHub OAuth / Passkey / SSO and creates or joins an `Organization` / `Workspace`.
2. **External Bindings:** Installs SIG GitHub App on a customer-owned repo and binds a customer-owned Linear team/project (or native SIG `Project`).
3. **Unified Live Graph:** Real-time joined view over `Workspace → Project → WorkItem (Intent/Issue + Thread) → Run → Artifact/PR + Receipt + Approval + Cost`.
4. **Governed Claim & Dispatch:** Claims a `WorkItem` under a fenced lease and dispatches a `Run` with an explicit capability & spend envelope.
5. **Sandboxed or BYO Execution + Verified PR Receipt:** Agent runs in a hosted cloud microVM/sandbox OR local BYO harness (`Claude Code`, `Codex`, `AGY` via `@superintelligent/sdk` / CLI), streams live tool/token deltas (`2.5 Hz` / `300–500ms`), passes dependency-cone checks, opens a customer GitHub PR, and attaches a signed receipt.
6. **Two-Party Human Steer / Approval:** Second distinct member (`reviewer != requester`) steers the live run or approves publication/merge.
7. **End-to-End Provenance & Exact Settlement:** Graph shows evaluated intent, replayable session trace, approval decision, merged PR receipt, and settled double-entry cost.

**Scale & Latency Targets:**
- **Elastic Topology:** `1` laptop (`sigd --dev`, zero cloud deps) $\to$ **`10,000` organizations** (`10,000+` concurrent users $\times$ `1–5` active agent streams at `2.5 Hz` = **`25,000–50,000+` stream events/s** & **`2,000–10,000` state mutations/s**).
- **Interactive Budgets:** `<1ms` local optimistic apply; `<16ms` frame budget (`0` dropped frames at 100 tok/s streaming); `<50ms` room delta fanout (+ RTT); `<300 KB` brotli initial JS; `<1s` Vite/Rolldown incremental build.

---

## 2. Forensic Autopsy of `origin/build/hot` (`0d9c655ee`..`1a3d0138c`)
An 8-track audit of the `~1.65M–1.70M` LOC monorepo exposed structural collapse driven by unsupervised mid-tier loops (`Sonnet 5.5` delegating 75% of code/tests to `Qwen`/`Mercury`):

1. **Surface & Ontology Chaos (`src/` = `385k` prod + `107k` test LOC; `scripts/` = `512k` prod + `214k` test LOC; `docs/` = `14.16 MB` > `src/`):**
   - **9 Colliding Nouns:** `Workspace`, `Company/VAC`, `Pod` (4 schemas), `Swarm` (4 meanings), `Team` (4 meanings), `Project` (dual-modeled), `Objective` (3 UIs), `Locus` (MMO octree + file claim), `TBD/Intent`.
   - **Hollow Seams & Self-Lockin:** `/app/swarms/$companyId` returns `null` without `?legacy=true` (`10k+` zombie LOC); `/sessions` makes `0` network calls; `AtlasSteering` roleplays `'Alif'`/`'Ember'` in `useState`; `publication-preflight.mjs` & `native-publication.mjs` **hardcode rejections of non-SIG GitHub repos (`G01`) and non-`SUP-` Linear keys (`G02`)**; web `POST /runs` strips `work_item_id`.
   - **7+ Competing Sync/Presence Engines:** `21` Zustand stores (`11` whole-store `localStorage` `persist`), IDB `SyncEngine` on only `7/306` tables (`24` boot `SELECT *` queries, `17` missing `workspace_id` filters, `5,000`-row truncation), `204` raw `.from()` bypasses, Supabase `postgres_changes` (`25` listeners/tab, `16` unfiltered), single-node Y-Sweet + `800ms` `4 MiB` hex `Y.Doc` SQL autosave (`22.5 GiB/hr` `pg_toast`) + Loro WASM, inert Rocicorp Zero, NATS (`50ms` sleep/msg), and `4` simultaneous presence transports/tab.
2. **Gunther USL Retrograde Collapse ($N_{\text{max}} = 20\text{–}31$ streams, $C(1000) = 0.44$):**
   - **Single `2-vCPU` RDS Postgres:** **`306` tables** (`85` money/hold tables), `756` SQL fns (`77%` `VOLATILE`), `224` triggers, `621` RLS policies, **`143` advisory locks** (`15` global single-key mutexes capping sandbox admission at `83.3 ops/s` + unconditional project-wide `claim_guard()` lock on every task/artifact write), `597` `FOR UPDATE/SHARE` locks.
   - **`85` Deno Edge Functions (`91k` prod LOC on `0.5 vCPU`):** `19` zombies; `6` raw master LLM keys in env. `GET /runs` takes **2 SQL hot-row `UPDATE` locks** (`30–45 rps` cap); `POST /runs` chains `18–31` sequential HTTP hops (`250–700ms`); `1` metered LLM turn runs `41` SQL stmts + `8` dead tuples (`270k` dead tuples/min @ `U=300`); idle Hatchet ate `~80%` of RDS CPU; unfiltered `postgres_changes` triggers `500k` RLS evals/s (`~20` cores) vs Supabase's `5–40 changes/s` RLS cap.
3. **117 Verified $\omega(C \log C)$ Bugs & Supercritical CI ($\rho = 1.233 > 1$):**
   - Sync `localStorage.setItem(JSON.stringify(store))` + $O(T^2)$ full-prefix markdown regex re-scan per streamed AI token; $O(K \cdot N)$ IDB `getAll()` per mutation; $O(N^2 \cdot |D|)$ Gantt drag; `Collator::try_new` inside `.sort_by()`; 3× full-ledger SHA-256 per append; `736` `readFileSync` grep-tests; `+2,559` unshipped commits on `build/hot` (`58.9%` landing red rate, `382s` mean `preverify`).

---

## 3. Proven In-House Rust Primitives & Compute Fleet
- **`keygate` (`/Users/ember/dev/keygate`, `14.8k` LOC Rust):** Sealed RAM secret vault (`Vault::set` lock-free epoch rotation + Aho-Corasick response leak guard), `kgm_` `MacaroonV1` capabilities (`Caveat::MaxSpendMicroUsd`), pessimistic pre-call reservation + local `fdatasync` WAL (`journal.rs`). Zero raw LLM/OAuth keys in workers.
- **`landd` (`/Users/ember/dev/landd`, `18.2k` LOC Rust):** Speculative object-store Git merge train (`compose.rs`, zero worktree lock), `tree-sitter` TS/Rust/Lean dependency-cone cache (`ast-sweep` + `ConeReceipt`), `CustodyEnvelopeV2` (`Ed25519`/`SSHSIG`) at `pre-receive`, `PodLedger` fencing tokens.
- **`cv` (`v0.20`, `~4.6k` LOC task/watch core) & `sessionpipe`:** `O(1)`-heap byte-offset JSONL session tailer, Zstd-Seekable `packs/`, redaction, normalized IR across `Claude`, `Codex`, `AGY`.
- **`obebuilder` (`obb v7`):** Anti-vacuity lints + 3-way implementation / test / `#tooth` (`planted_fault_red`) separation with HMAC `JudgeReceipt`s.
- **SIG Seeds & Fleet:** `services/api-gateway` (`1,120` LOC `axum 0.8` + `deadpool-postgres` + `DashMap` key cache + token-bucket, `5,000–8,000 rps` @ `0.15ms` CPU), `@superintelligent/sdk` (`packages/sdk`), GoTrue/Stripe/GitHub App/Linear domain rules. Fleet: `Mac` (Apple Silicon, Playwright, `cv`), `hbox` (24t, 123 GB RAM, ZFS, `swarm-build`), `bb2` (32c dedicated, 122 GB RAM, NVMe, `swarm-build`), `persvati` (24c, 83 GB RAM, quiet benchmarks).

---

## 4. Non-Negotiable Clean-Slate Laws
1. **$O(C \log C)$ Incremental Law:** Every live UI, sync, stream, ledger, and verify hot path runs in $O(C \log C)$ in delta size $C = |\Delta|$ — never $O(N)$ or $O(T^2)$ in history $N$ or prefix $T$.
2. **Exact Accounting (`10^-12` USD):** Fixed-point `i128` pico-USD (`1e-12` USD) conservation-checked two-phase (`pending` / `post_pending` / `void_pending`) double-entry GL, decoupled from `300ms` steps via `keygate` Macaroon credit-lease tranches.
3. **Symmetric Execution Protocol:** Cloud sandboxes (Firecracker/E2B/Linux userns/`bwrap`) and BYO local harnesses (`Claude`, `Codex`, `AGY` via `@superintelligent/sdk`) speak one identical claim/lease/stream/receipt wire protocol.
4. **`seL4`-Grade Verification (`#tooth`):** Zero `readFileSync` grep tests, zero `*V2` wrappers, zero silent fallbacks; every boundary carries a falsifiable planted-fault `#tooth` test and live binary/Playwright proof.


---

# YOUR ARCHITECTURAL MANDATE & RED-TEAM QUESTIONS

Ember's directive: *"Architect a rewrite that preserves the original design intents that we still think are good (wherever there was any), working together to build new designs where the archeology genuinely is lacking, and figure out a new thing that we can build using different types of technology that are actually capable of achieving our goals and scaling up&out someday ... no fixities or myopias or biases derived from partial/bad readings and constrained smallmodel ideals of what is possible."*

Confront all four architectural axes head-on, take **decisive positions** backed by back-of-the-envelope physics (CPU/RAM/IOPS/network/locks), and **ruthlessly attack common rewrite traps**:

## 1. Greenfield Clean-Room (`sig-v2` repo / clean top-level workspace) vs. In-Place Strangler Fig
- Given `1.65M+` LOC (`512k` `scripts/` + `601` locked proof-policy files, `385k` `src/` with 9 colliding nouns & 7 sync layers, `306` SQL tables with `143` advisory locks, `85` Deno fns, `+2,559` unshipped commits on `build/hot`), **which strategy reaches an investor-ready, external-customer-ready `ALPHA-01` v2 faster with less total rework, and why?**
- Red-team BOTH extremes: Why do naive greenfield rewrites stall ("Second System Syndrome", losing GoTrue/Stripe/GitHub App webhook edge cases), AND why do in-place strangler-figs drown when the host repo's CI/governance (`scripts/`, 306-table triggers, 7-way client sync) has $\rho = 1.233 > 1$?
- Specify the exact **Auth, URL, Webhook, Stripe, and Data Continuity Cutover Protocol** (how existing auth identities, GitHub App installations, Stripe customers, and core workspaces/projects survive or migrate cleanly without dragging 306 tables forward).

## 2. Exact Backend, Compute & Data Stack (`1` Laptop `sigd --dev` $\to$ `10,000` Organizations)
- **State & Storage Engine Confrontation:** Compare and choose decisively between:
  - **(Option A)** Rust `sigd` (`axum` + `tokio`) hosting **per-org/per-workspace single-writer Actors backed by embedded local SQLite WAL (`rusqlite`/`libSQL`/LiteFS/Litestream-style S3 segment replication)** + tiny global control-plane DB, vs.
  - **(Option B)** Rust `sigd` stateful in-memory Room Actors (for `<5ms` sync/claims/presence) backed by **hash-partitioned Postgres (`~20–28` tables, zero triggers/advisory locks, `UNNEST` batch flushes)** + S3/R2 object storage, vs.
  - **(Option C)** FoundationDB / NATS JetStream / ClickHouse / TigerBeetle multi-engine split.
  - *Show the failure modes of the losing options* (e.g., node crash recovery & split-brain fencing for per-org SQLite on NVMe vs. cross-org queries/webhooks/Stripe billing; operational blast radius of FDB/ClickHouse on `--dev` laptop mode; MVCC/connection limits on Postgres).
- **Three-Plane Data Separation:** Show the exact byte/table/object separation between:
  1. **Transactional Authority & Double-Entry Ledger Plane:** `i128` pico-USD (`10^-12` USD) conservation-checked two-phase (`pending` / `post_pending` / `void_pending`) general ledger + `keygate` `MacaroonV1` credit-lease tranches (`$1–$5` slices, `0` DB round-trips per `300ms` LLM/sandbox step; exact reconciliation on lease close, crash, or expiry). Define exact structs/tables and invariant checks!
  2. **Collaborative Workspace Sync Plane (`2.5 Hz` mutations):** Monotonic `seq` delta log, `SyncGroup`/ACL bitmap fanout, optimistic client mutation idempotency, and rich-text/canvas collaboration (`yrs` vs LWW property map).
  3. **High-Rate Agent Token/Tool Telemetry Plane (`50,000+` events/sec):** Append-only `O(C)` chunked Zstd-Seekable streams (`cv` / `sessionpipe` IR) to local NVMe ring + S3/R2 range-fetchable segments, keeping high-volume stdout/tokens 100% out of OLTP tables!
- **Symmetric Runner & Sandbox Architecture:** Define the exact wire protocol (WebSocket + binary/JSON-RPC multiplex + `keygate` Macaroon + `landd` `CustodyEnvelopeV2`) shared identically by:
  - Hosted cloud sandboxes (Firecracker microVMs / E2B vs Linux user-namespaced `bwrap`/`nsjail` + cgroup v2 `MemoryMax` + `SO_PEERCRED` keyless credential proxy), AND
  - BYO local developer harnesses (`Claude Code`, `Codex`, `AGY` running on a user's Mac/Linux box via `@superintelligent/sdk` / `sig connect`).
  - How are adversarial prompt-injected agents prevented from exfiltrating GitHub/Linear/LLM secrets, spoofing receipts, or self-approving PRs?

## 3. Exact Frontend & SDK Stack (`<16ms` Frame Budget, `O(C log C)` Everywhere, `<30k` LOC)
- Choose and justify the UI rendering & reactivity stack (**React 19 + `useSyncExternalStore` fine-grained normalized graph** vs **SolidJS** vs **Preact Signals / Legend / custom signal store**), build tool (**Vite 6 / Rolldown**), and domain ontology (`Workspace → Project → WorkItem → Run`).
- Prove mechanically how the client enforces **$O(C \log C)$** on: (a) 100 tok/s streaming markdown + tool calls (`0` prefix re-scans, `0` sync storage writes), (b) OPFS/IndexedDB delta persistence & instant cold boot, (c) 10,000-item virtualized board/list/DAG/timeline drag (`O(1)` per frame), and (d) `<300 KB` brotli initial bundle & `<25k–35k` total `src/` LOC.
- Define the exact `@superintelligent/sdk` public surface (TypeScript + MCP bridge + CLI).

## 4. Exact `5–7` Crate / Package Map & 14-Day Stage-0 Parallel Build Sequence
- Specify the exact **`5–7` Rust crates and TypeScript packages**, their strict LOC ceilings, dependency DAG (forbidding cyclic dependencies), and core public Rust traits / TS interfaces.
- Show how `keygate`, `landd`, `cv`, and `obebuilder` (`obb`) integrate cleanly (vendor vs path/git workspace vs surgical `50–200` LOC upstream patches).
- Lay out a **day-by-day 14-Day Stage-0 Execution Plan** across **`6–10` parallel frontier lanes** utilizing `Mac`, `hbox` (24t/123GB), `bb2` (32c/122GB), and `persvati` (24c/83GB), culminating in **GP-02 Live Stranger Acceptance** (2 real humans, non-SIG GitHub repo, non-`SUP-` Linear team, real agent PR + signed receipt + two-party approval + reconciled pico-USD ledger, plus planted-fault `#tooth` verification).
