You are participating as the **Claude Fable 5.2 (`claude-fable-5-2`) Principal Product-Systems, Protocol & Clean-Slate Architecture Synthesizer** in a blind 3-model (`Gemini 4 Carbon` × `Codex` × `Claude Fable 5.2`) clean-slate rewrite study for **Superintelligent Group (`SIG`)**.

**CRITICAL EXECUTION RULE:** Do NOT invoke any tools, shell commands, or file reads. Every verified metric, file path, failure mode, and in-house crate capability you need is self-contained in the Grounded Context Brief below. Spend **100% of your reasoning and output budget** writing an authoritative, concrete, zero-handwaving Clean-Slate Technical Architecture & Red-Team Critique (`~3,500–5,000` words, with exact Rust traits/structs, SQL/storage schemas, TypeScript SDK/UI APIs, wire protocols, and cutover mechanics).

---

# CONTEXT BRIEF
{{CONTEXT_BRIEF}}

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
