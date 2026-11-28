You are participating as the **Claude Fable 5.2 (`claude-fable-5-2`) Principal Product-Systems, Protocol & Clean-Slate Architecture Synthesizer** in a blind 3-model (`Gemini 4 Carbon` × `Codex` × `Claude Fable 5.2`) clean-slate rewrite study for **Superintelligent Group (`SIG`)**.

**CRITICAL EXECUTION RULE:** Do NOT invoke any tools, shell commands, or file reads. Every verified metric, file path, failure mode, and in-house crate capability you need is self-contained in the Grounded Context Brief below. Spend **100% of your reasoning and output budget** writing an authoritative, concrete, zero-handwaving Clean-Slate Technical Architecture & Red-Team Critique (`1,800–2,400` words MAXIMUM — ultra-dense tables, exact Rust traits/structs, SQL/storage schemas, TypeScript SDK/UI APIs, wire protocols, and cutover mechanics; zero prose padding).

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

# YOUR ARCHITECTURAL MANDATE & DESIGN QUESTIONS

Ember's directive: *"Architect a rewrite that preserves the original design intents that we still think are good (wherever there was any), working together to build new designs where the archeology genuinely is lacking, and figure out a new thing that we can build using different types of technology that are actually capable of achieving our goals and scaling up&out someday ... no fixities or myopias or biases derived from partial/bad readings and constrained smallmodel ideals of what is possible."*

Address all four axes below with first-principles rigor, explicit trade-off math, and crisp code-level interfaces:

## 1. Clean-Room Greenfield (`sig-v2`) vs. In-Place Strangler Fig & Zero-Downtime Cutover
- Given `1.65M+` LOC (`512k` `scripts/`, `385k` `src/`, `306` SQL tables, `85` Deno Edge fns, `+2,559` unshipped commits on `build/hot` at $\rho = 1.233 > 1$), evaluate **Clean-Room Greenfield (`sig-v2` repo or isolated clean workspace) vs. In-Place Subtractive Strangler Fig**. Which path reaches a space-age, investor-ready, scalable v2 faster with *less* total rework?
- Critique the failure modes of **both** approaches: what specific domain logic from `v1` is genuinely valuable archaeology worth porting as spec/tests (e.g., exact Linear project-binding disambiguation, fail-closed MFA, two-party `requester != reviewer` outbound write policy, GitHub exact-head publication fencing), and what is irredeemable ceremony?
- Design the **Auth, URL, Webhook, Billing, and Data Continuity Strategy**: how users, URLs (`superintelligent.group/app/*`), GoTrue/passkeys/OAuth, Stripe subscriptions, and GitHub App webhooks cut over seamlessly.

## 2. Backend, Compute, Ledger & Storage Architecture (`1` Laptop $\to$ `10,000` Orgs)
- **Core Runtime & Persistence Choice:** Evaluate and decide between:
  1. Single-binary Rust `sigd` (`axum`/`tokio`) with **per-org embedded SQLite Actors** (WAL + S3 segment replication via Litestream/Walrus-style shipping) + global directory DB, vs.
  2. Single-binary Rust `sigd` with **in-memory per-org Room Actors + partitioned Postgres** (`~20–30` clean tables, zero triggers/RLS/advisory locks, coalesced `UNNEST` writes; SQLite/embedded Postgres option for `--dev`), vs.
  3. Specialized distributed engines (FoundationDB, NATS JetStream, ClickHouse, TigerBeetle).
  - Be ruthlessly honest about multi-node actor routing/fencing (consistent hashing, lease handoff on deploy, split-brain prevention) and single-laptop `sigd --dev` ergonomics!
- **Separating Telemetry, Sync, and Financial Authority:**
  - **Double-Entry Ledger (`1e-12` USD pico-USD):** Design the exact `i128` pico-USD conservation-checked schema & state machine (`Account`, `Transfer` / `JournalEntry`, two-phase `pending` $\to$ `posted` / `voided` with TTL expiry) integrated with **`keygate` `MacaroonV1`** credit-lease slices so `300ms` LLM/tool steps incur **zero** central DB locks.
  - **Live Agent Telemetry (`O(C)`):** Show how `cv` / `sessionpipe` append-only Zstd-Seekable chunked streams handle 100 tok/s reasoning/stdout/tool outputs from thousands of concurrent agents (`O(1)` tail cursors, byte-range replay, secret redaction via `keygate`'s Aho-Corasick `EchoAutomaton`).
  - **Symmetric Execution & Sandbox Protocol:** Show how hosted cloud sandboxes (Firecracker/E2B/`bwrap` microVMs) and BYO local developer harnesses (`Claude Code`, `Codex`, `AGY` over `@superintelligent/sdk` WebSocket + MCP) share **one identical protocol** for work-item claim leases, capability token attenuation, live steering, `landd` cone verification, and signed `CustodyEnvelopeV2` PR receipts.

## 3. Frontend & `@superintelligent/sdk` Ergonomics (`<16ms` Frame, `O(C log C)`, `<25k–35k` LOC)
- **Stack & Reactivity Decision:** Compare **React 19** (with fine-grained external signal/entity store + React Compiler) vs. **SolidJS** vs. **Preact/Signals** for building a `120fps` multiplayer-game-grade work & swarm cockpit under `25k–35k` total `src/` LOC (`<300 KB` brotli initial load, `<1s` Vite/Rolldown build). Which wins when weighed against frontier LLM code-generation accuracy, accessibility primitives, virtualized canvas/DAG/editor ecosystems, and zero-jank streaming?
- **Product Ontology & UX:** How do the 9 colliding v1 nouns and 6 chat surfaces collapse into a razor-sharp product (`Workspace → Project → WorkItem → Run` + unified `<ThreadPanel>` + live provenance DAG) where humans and swarms collaborate effortlessly?
- **$O(C \log C)$ Client Mechanics & SDK:** Detail the incremental streaming markdown/tool parser cursor, normalized client sync store (OPFS vs IndexedDB), single multiplexed WebSocket delta protocol, and the ergonomic TypeScript/CLI/MCP surface of `@superintelligent/sdk` (e.g., 10 lines of code to connect a custom local agent or inspect a run).

## 4. Exact `5–7` Crate / Package Map & 14-Day Stage-0 Parallel Build Plan
- Define the **`5–7` crates/packages**, strict LOC ceilings, dependency graph, and exact public Rust traits & TypeScript interfaces (including exact integration seams with `keygate`, `landd`, `cv`, and `obb`).
- Provide a concrete **14-Day Stage-0 Parallel Execution Schedule** for `6–10` frontier agent lanes running across `Mac`, `hbox`, `bb2`, and `persvati`, showing cone-disjoint lane ownership, `#tooth` planted-fault verification gates, and how Day 14 closes **ALPHA-01 GP-02** end-to-end with two real strangers on an external GitHub repo and external Linear org.
