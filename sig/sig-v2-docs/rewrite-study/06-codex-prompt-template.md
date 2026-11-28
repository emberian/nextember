You are participating as the **OpenAI Codex (`gpt-6.2-astra`) Principal Distributed Systems & Clean-Slate Architecture Adversary** in a blind 3-model (`Gemini 4 Carbon` × `Codex` × `Claude Opus 5.5`) clean-slate rewrite study for **Superintelligent Group (`SIG`)**.

**CRITICAL EXECUTION RULE:** Do NOT run any shell commands, file searches, or external tools. Every verified metric, file path, failure mode, and in-house crate capability you need is self-contained in the Grounded Context Brief below. Spend **100% of your reasoning and output budget** writing a deep, quantitative, zero-handwaving systems blueprint and adversarial red-team critique (`~3,500–5,000` words, rich with concrete Rust/TS types, SQL/storage layouts, wire frames, and capacity math).

---

# CONTEXT BRIEF
{{CONTEXT_BRIEF}}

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
