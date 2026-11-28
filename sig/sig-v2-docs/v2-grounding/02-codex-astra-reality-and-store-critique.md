# SIG v2 Reality Check & Unified Workspace-Store Blueprint (`Codex gpt-6.2-astra` × `Gemini 4 Carbon`)

> **Provenance & Grounding:**
> - **Adversarial Review:** [02-codex-raw.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/v2-grounding/02-codex-raw.md) (`codex-cli 0.171.0`, `gpt-6.2-astra`, `reasoning_effort="high"`, `47,119` tokens).
> - **Host & Crate Verification (`macOS Darwin 27.2.1 arm64`):** Verified live tools (`postgres`, `sqlite3`, `git`, `sandbox-exec`, `claude`, `codex`, `agy` installed; `bwrap`, `jj`, `container`, `orb` **absent**) and inspected [cv/Cargo.toml](file:///Users/ember/dev/cv/Cargo.toml), [keygate/Cargo.toml](file:///Users/ember/dev/keygate/Cargo.toml), [landd/Cargo.toml](file:///Users/ember/dev/landd/Cargo.toml), [ast-sweep/Cargo.toml](file:///Users/ember/dev/landd/crates/ast-sweep/Cargo.toml), and [kernels/ledger-claims/src/lib.rs](file:///Users/ember/sig/superintelligent.group/kernels/ledger-claims/src/lib.rs).
> - **Inputs Audited:** [sig_v2_fluid_loom_proposal.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/sig_v2_fluid_loom_proposal.md), [01-human-intent-vs-llm-distortion.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/rewrite-study/01-human-intent-vs-llm-distortion.md), and [08-carbon-beyond-sota-architecture.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/rewrite-study/08-carbon-beyond-sota-architecture.md).

---

## 0. Executive Verdict: The Three Corrections That Make `sig-v2` Real

Ember's three critiques exposed exact fault lines in [sig_v2_fluid_loom_proposal.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/sig_v2_fluid_loom_proposal.md). Combining `gpt-6.2-astra`'s review with direct OS and crate-source inspection yields three decisive corrections:

1. **Physics Correction — Stop Conflating Five Authorities Into `sig join`:**
   `sig_v2_fluid_loom_proposal.md` treats `sig join <room>` as granting **(a) Workspace membership**, **(b) process/stdin control**, **(c) exclusive working-tree ownership**, **(d) pooled credential custody**, and **(e) trusted `Observed` telemetry**. A room token grants *only* (a). Tailing `~/.claude/*.jsonl` gives zero stdin steering, zero visibility into `bash` file reads, and zero per-run git attribution in a shared folder; `bwrap` and `CLONE_NEWNET` do not exist on macOS; proxying consumer OAuth (`Claude Max` / `ChatGPT Pro`) across users violates provider ToS and breaks on single-use refresh tokens and non-dollar rate windows; and peer laptops can forge local exit codes.
2. **Product Correction — Replace the "Pure Perfetto Profiler" With a Durable Workspace HQ:**
   Reacting against v1's walled-garden bloat, the Loom proposal pitched SIG's web app as a 2D Canvas swimlane profiler (`Perfetto` for hackathon rooms). **Companies do not live inside Perfetto.** Teams pay `$40–$100/seat/mo + compute` for a **durable, searchable Workspace headquarters** ("centralized-ish everything-store") holding **Projects/Repos, Channels/Threads, Specs/Docs, Tasks, Runs, Previews/Artifacts, Budgets, and Merge Receipts**—answering *What needs my decision? What changed? Where do I pick up the handoff?* on the home screen, with 60fps trace swimlanes one click inside a run.
3. **Architecture Correction — One Unified Workspace Spine, Four Symmetric Doors, Best-in-Class Tools:**
   An "everything-store" only becomes suffocating corposlop when browser chat or upfront `Mandate` forms are mandatory. Built as **one Event + Relational Entity + CAS Blob + Bare-Git Workspace Store (`sigd`)**, accessed identically via **(1) semantic Web HQ**, **(2) `<20ms` `sig` CLI**, **(3) `sig mcp` + native Claude/Codex/AGY hooks**, and **(4) standard Git**, solo hackers and commercial orgs share the exact same substrate with zero lock-in.

---

## 1. Tearing Apart the Hand-Waving: Harness, OS, Credential & Crate Physics

### 1.1 The "No-Bullshit" Attachment Capability Matrix

`sig-v2` models four distinct attachment tiers in types, API, and UI—never rendering a control (`Steer`, `Pull Run Tree`, `Observed`, `$10 Cap`) that the active mode cannot physically enforce:

| Dimension | Tier 0: Passive Mirror (`sig watch`) | Tier 1: Native Hooks + MCP (`sig mcp` + Hooks) | Tier 2: Supervised Wrapper (`sig wrap -- <cmd>`) | Tier 3: Managed Sandbox (`sig-runnerd` Linux / Cloud) |
| :--- | :--- | :--- | :--- | :--- |
| **User Friction** | Zero restart; opt-in per repo/session tailing `~/.claude`, `~/.codex`, `~/.gemini`. | 1-time `sig init-harnesses` registers `sig mcp` + hooks; keep native TUI/IDE & Max/Pro login. | Launch via `sig wrap [--worktree] -- claude`; spawns child in isolated worktree/env. | Dispatch (`sig run --remote` / Web / MCP) with pinned image, base OID, & budget grant. |
| **Supported Harnesses** | Tested `cv-core` on-disk formats (*import coverage != live wire contract*). | **Claude Code** (hooks+MCP), **Codex** (hooks+MCP+`app-server`), **AGY** (MCP+ACP), **Cursor** (hooks+MCP), **Zed** (ACP+MCP). | CLI/TUI or structured batch (`codex exec --json`, `claude -p --output-format stream-json`). *(GUI binaries often exit after signaling existing app.)* | Headless CLI/SDK or protocol servers (`codex app-server`, `claude -p`, `agy`) inside immutable rootfs. |
| **OS Support** | macOS, Linux, WSL2 (note Windows IDE != WSL `$HOME`). | macOS, Linux, WSL2, Windows native. | macOS (`pty`+`kqueue`+pipe), Linux (`pty`+`cgroup v2`+`bwrap`), WSL2 (`ext4`), Win (`ConPTY`+Job Object). | **Linux** (`hbox`/`bb2`/WSL2 `ext4`), **macOS Linux VM** (`Virtualization.framework`), **Cloud microVM** (`Firecracker`/`Modal`/`Fly`). |
| **Live Telemetry** | Flushed JSONL turns only (delayed; must track partial tail lines, rotation, & gaps). | Exact tool pre/post events, prompt boundaries, & explicit MCP calls (`thread_post`, `handoff`). | Child lifecycle, exit status, PTY/pipe output, structured JSON events, & isolated worktree diffs. | Host-measured exit code, cgroup CPU/RSS/OOM, gateway logs, harness stream, & volume diff. |
| **Mid-Flight Steering** | **NONE to process.** (`O_RDONLY` has no stdin; `TIOCSTI` is disabled on Linux $\ge 6.2$, SIP-blocked on macOS, & corrupts TUIs.) Notes wait in inbox. | **Boundary-clean (`0%` prefix cache bust):** Claude `PreToolUse`/`PostToolUse`/`UserPromptSubmit` `additionalContext`; `codex app-server` `turn/steer` (`expectedTurnId`); MCP `inbox_poll`. | **Protocol steer** in `app-server`/stream-json mode; **NEVER raw PTY keystroke injection** into TUIs (hits permission prompts/shells!). | **Full control:** `turn/steer` RPC, graceful `SIGTERM` $\to$ `cgroup.kill`/VM stop, clean retry. |
| **Footprint Radar** | **Inference only:** tool-logged paths; blind to `bash` `rg`/`cat` or editor reads. | **Structured tool paths + voluntary `claim_scope` MCP intents**; opaque inside `bash`. | **Exact write diff** via isolated worktree; read audit requires optional OS trace (`fs_usage`/fanotify). | **Exact write diff + bounded mounts**; optional fanotify/Landlock/FUSE read trace. |
| **Git Snapshot** | **Shared checkout only:** cannot attribute dirty files across $\ge 2$ local sessions. Explicit checkpoint only. | Same shared-checkout rule unless on dedicated worktree; explicit `handoff_publish` checkpoints. | **Exact per-run tree:** isolated `git worktree` (+ APFS `clonefile` cache seed) pushed to `refs/sig/runs/<id>/checkpoint`. | **Exact & reproducible:** dedicated writable volume captured by host supervisor on exit/timeout/OOM. |
| **Keys & Spend** | Owner's native login; zero spend interception. | Scoped Workspace token for MCP; direct LLM traffic stays on owner's login outside SIG ledger. | Metered **only** when API-key mode routes via `ANTHROPIC_BASE_URL` / `OPENAI_BASE_URL` $\to$ `keygate` (verified by gateway). | **Hard-enforced:** `--unshare-net` / `vsock`-only egress via `keygate`; zero upstream keys in guest; worst-case pre-dispatch hold. |
| **Sandbox** | **None.** | **Cooperative hook policy only** (can block matched tool calls; zero OS jail). | **Local defense-in-depth:** Linux `bwrap`+Landlock; macOS pgrp + optional `sandbox-exec` (or `VZVirtualMachine`). | **Hostile-tenant grade:** Firecracker / Cloud Hypervisor KVM (cloud) or `cgroup v2` + namespaces (team Linux). |
| **Epistemic Rank** | **`Attested`** (`peer_attested`). | **`Attested`** (`peer_attested`), incl. hook outputs. | **`Attested`** (`peer_attested`) — local root controls host kernel. | **`Observed`** (`verified_sandbox`) **only** from enrolled runner supervisor outside guest (or server `landd`). |

---

### 1.2 Fixing the Broken Dirty-Tree & `.git/index.lock` Claim

Claiming `sig join` captures per-run crash dirty trees (`refs/sig/runs/<id>/dirty`) on a laptop fails twice: (1) if `claude`, `codex`, and a human share one checkout, attributing dirty files to one run **fabricates authorship** and leaks unrelated untracked files; (2) running background `git add` races `.git/index.lock` and mutates the user's staged index.

**`sig-v2` Two-Contract Replacement:**
1. **Shared Checkout (`CheckoutCheckpoint` via `sig handoff`):** Never touches `.git/index` or `.git/index.lock`. Uses **`gix` (`gitoxide`)** (or `GIT_INDEX_FILE=<tmp>` seeded via `git read-tree HEAD`) to write tracked modifications + explicitly approved paths into the Git ODB, blocks symlink escapes, and stamps `checkpoint_kind = 'shared_checkout_best_effort'`. **Zero automatic upload of untracked laptop files.**
2. **Owned Run (`sig wrap --worktree` or `sig-runnerd`):** Allocates an exclusive per-run `git worktree` (plus APFS `clonefile(2)` CoW build-cache seeding on macOS, or overlay volume on Linux) *before* launch. Sole-writer checkpoints stamp `checkpoint_kind = 'isolated_worktree_exact'` and update `refs/sig/runs/<id>/checkpoint` via CAS `git update-ref`.

---

### 1.3 Cross-Platform OS & Peer-Compute Physics

Verified directly on this Mac (`Darwin 27.2.1 arm64`): `bwrap` is absent, and `CLONE_NEWNET`, `cgroup.kill`, `Landlock`, and `PR_SET_PDEATHSIG` (thread-scoped even on Linux!) do not exist on XNU or Win32.

| Platform | Supervision Lifeline | Fast Worktree Primitive | Real Sandbox Boundary | Peer `--share-compute` Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Linux (`hbox`, `bb2`, Cloud)** | `PR_SET_CHILD_SUBREAPER` + pipe-EOF lifeline + delegated **cgroup v2 `cgroup.kill`**. | `git worktree` + `OverlayFS` / ZFS / Btrfs clone. | **Team node:** `bwrap --unshare-all` + Landlock + `MemoryMax` + UDS `keygate`. **SaaS:** **Firecracker / Cloud Hypervisor KVM**. | Safe *for host* inside VM (or userns+netns for trusted cofounders). **Reverse-trust law:** host admin can always inspect guest RAM/source! |
| **macOS (`arm64`)** | Process group (`setpgid`) + **`kqueue` (`EVFILT_PROC`, `NOTE_EXIT`)** + `FD_CLOEXEC` pipe-EOF lifeline. | `git worktree` + **APFS `clonefile(2)`** (`<50ms` zero-copy `target/`/`node_modules/`). | **Local `sig wrap`:** optional `/usr/bin/sandbox-exec` (version-fragile local seatbelt). **Peer/Strict:** **Apple `Virtualization.framework` (`VZVirtualMachine` Linux VM)**. | **NEVER run peer jobs on bare macOS.** Requires booting a lightweight Linux VM via `Virtualization.framework` with explicit quota/egress caps. |
| **Windows + WSL2 (`locke`)** | WSL2: Linux cgroup v2 + pipe. Native Win32: **Job Object** (`KILL_ON_JOB_CLOSE`) + `ConPTY`. | **Strictly WSL2 native `ext4` (`/home/...`)**! Block worker fan-out on `/mnt/c` (`9P`/NTFS caused Alif's `31.7 GB` kernel pool leak). | `bwrap` + cgroups inside WSL2 Linux VM. | Require explicit repo operator allowlist before dispatching source to any peer host. |

---

### 1.4 `--share-keys` vs. Subscription OAuth Reality

1. **Workspace API Keys via `keygate` (Ship in `sig-v2`):**
   - Org keys (`Anthropic API`, `OpenAI API`, `Gemini API`, `OpenRouter`, `Bedrock`, `Vertex`) stay sealed in `keygate`. Workers get attenuated `MacaroonV1` caveats (`ws_id`, `run_id`, `grant_id`, `models`, `expires_at`, `tranche_limit_nd`).
   - **Broker Conservation Law:** Macaroons transport authority; **the stateful broker enforces balance.** Before upstream dispatch, `keygate` reserves **worst-case cost** (`(in_tok + max_out_tok + reasoning_tok) * pinned_tariff_nd`). On response completion, it settles actual usage and releases slack. If an upstream call times out *after* request transmission, the hold moves to **`unknown_liability_nd`** (never released to `$0`!) until invoice/usage reconciliation.
2. **Consumer Flat-Rate OAuth (`Claude Max`, `ChatGPT Pro`, `AGY` — Strictly Personal, Never Pooled):**
   - Single-use OAuth refresh tokens race across machines; undocumented client/TLS fingerprints break proxies; 5h/weekly windows **do not map to fungible `$10` balances**; and Anthropic/OpenAI ToS prohibit multi-user credential sharing or third-party consumer token routing.
   - **Rule:** **Exclude `tokeman` and OAuth proxying from SIG.** Users run personal Max/Pro/AGY subscriptions **natively on their own machine** (attached via `sig mcp` + hooks for their own work) and publish results to the Workspace. Pooled team/SaaS runs use **BYOK API keys, enterprise seats, or SIG-billed API credits via `keygate`**.

---

### 1.5 Four Crate & Performance Claims Corrected by Source Audit

| Proposal Claim | Verified Reality | Grounded `sig-v2` Design |
| :--- | :--- | :--- |
| **"`cv` (`v0.20`) implements Zstd-seekable frames"** | **False.** [cv/Cargo.toml:29-32](file:///Users/ember/dev/cv/Cargo.toml#L29-L32) links `ruzstd = "0.8"` (*"decode for Zed's compressed thread blobs; encode used only by tests"*). | Build `crates/sig-stream` (~400 LOC) writing independent `256 KiB` Zstd chunks (`zstd`/`zeekstd`) + chunk manifest in `artifacts`. Use `cv-core` for 22-harness parsing, `redact.rs`, & `distill`. |
| **"Scrub `1 GiB` of logs in `<8ms`"** | **Impossible (`125 GiB/s` bandwidth).** Full scan/decode of `1 GiB` cannot happen in `8 ms`. | Chunk manifest seeks any timestamp/turn in **`<1 ms` ($O(\log F)$)** and decodes **one `256 KiB` viewport frame** in **`3–8 ms` local / `<30 ms` warm HTTP `Range`** inside a Web Worker. |
| **"`merge-tree --write-tree` in RAM `<15ms` + automatic single culprit"** | `--write-tree` **writes objects to bare Git ODB**, disjoint file edits can fail semantically as a pair with **no single culprit**, and candidates can pass by weakening tests! | Server `landd` checks **`test_def_blake3`** (blocking silent test-suite edits), tests the composed commit, and models **`interaction_failed`** / **`flaky_base`** when $A$ and $B$ pass individually but $A \oplus B$ fails. |
| **"Zero-Custody Private Git (`sig push/pull`)"** | Receiving packs, diffs, transcripts, or previews means **SIG has data custody** (it only avoids *GitHub OAuth custody*). | Expose explicit `repos.custody_mode`: **`reference_only`** (OIDs + prose only; zero source uploaded), **`hosted_bare`** (encrypted bare Git on `sigd`), and **`github_mirror`** (scoped single-repo App). |

---

## 2. Beyond Workshop Duct-Tape: Best-in-Class 2026 Stack Choices

| Layer | Lying Around | SOTA Evaluated | Chosen `sig-v2` Synthesis |
| :--- | :--- | :--- | :--- |
| **Harness Control** | `cv` JSONL tailer + `sessionpipe` Node hooks (`~35ms` spawn). | **MCP (`2025-11-25`)**, **Claude/Cursor Hooks**, **`codex app-server` (`turn/steer`)**, **AGY/Zed `ACP`**. | **Single Rust `sig` binary serving `sig mcp` + `<3ms` `sig hook` + `codex app-server` client.** Zero Node; real Workspace tools + boundary steers; `cv-core` for import/distill. |
| **Git Plumbing** | Raw `git` shell-outs; `git2.org` Python/treap. | **`gix` (`gitoxide`)** + **`jj`** lock-free snapshot model + **system `git`** + **`landd-train`**. | **`gix` for `<1ms` ODB reads & lock-free `CheckoutCheckpoint`**; **system `git`** for wire/merge/CAS ref parity; **`landd-train`** (`ast-sweep` has Py/TS/Rust grammars) for batch landing. |
| **Sync Engine** | v1's 7 sync layers (`Zero`, `Electric v1`, `Y-Sweet`, `NATS`, `PostgREST`). | **Linear-style Command Outbox + Monotonic `seq` Log**, Electric Shapes, Loro/Yjs/Automerge. | **Command Outbox (`POST /commands`) + contiguous `(ws_id, seq)` `events` + `WS /live` hints.** Quarantine **`Loro`/`Yrs` CRDTs** strictly to optional Stage-1 rich `Docs` in CAS blobs. |
| **SQL & Money (`Solo` $\leftrightarrow$ `Cloud`)** | PG-only `UNNEST`/`NUMERIC(39,0)` SQL strings vs dual-ORM drift. | **SQLite 3.47 `STRICT` WAL (`rusqlite`)** + **Postgres 17 (`sqlx`)** behind one `WorkspaceStore` trait; **`i64` nanodollars (`10^-9 USD`)**. | **Two small adapters behind one Rust command contract, verified by one conformance suite.** `i64` nanodollars (`±$9.22B` range, `$0.001/1M tok` exact precision) map 1:1 to Rust `i64`, SQLite `INTEGER`, & PG `BIGINT` with zero local Postgres install needed! |
| **Search** | SQL `ILIKE` or ad-hoc `rg`. | **SQLite FTS5 / PG `tsvector` GIN**, **Tantivy**, **Zoekt**. | **Transactional FTS5 / `tsvector` on Day 1** (honoring permissions/deletes); **Tantivy** (`cv-search`) for trace/transcript search; **Zoekt** for multi-repo hosted code search. |
| **Secrets & Ledger** | v1's 85 money tables. | **`keygate`** + **`kernels/ledger-claims`** + **`ReservationLedger.dfy`**. | **Lift `keygate` + `kernels/ledger-claims` directly**, adding nanodollar `unknown_liability_nd` + `127`-byte cross-chunk Aho-Corasick secret holdback. |
| **Cloud Sandboxes** | Linux-only `bwrap` everywhere or Day-1 custom KVM ops. | `cgroup v2 + bwrap + Landlock`; macOS `Virtualization.framework`; **`Firecracker`** vs **`Modal` / `Daytona` / `Fly Machines`**. | **`RunnerBackend` trait:** native `cgroup v2 + bwrap` on Linux mesh; `Virtualization.framework` on Mac; **adopt one managed microVM API (`Modal`/`Fly`) for Week-1 elastic cloud burst**, moving hot pools to owned `Firecracker` bare metal as utilization grows. |
| **Web UI** | v1's `521k` LOC bloat vs pure-Canvas Perfetto app. | **React 19 + Vite + `--sig-*` CSS vars + TanStack Virtual + `useSyncExternalStore`**. | **Accessible semantic DOM (`j/k`, `Cmd+K`, selectable text, deep links) for Workspace HQ (Inbox, Threads, Docs, Tasks, Diffs)**; **2D Canvas + Worker strictly for dense Run Swimlanes.** |

---

## 3. Unifying Fluid Peer Workflows & The Commercial "Everything-Store" Workspace

### 3.1 Architecture: One Workspace Authority, Four Symmetric Doors

```mermaid
flowchart LR
  subgraph Doors["Symmetric Entry Doors (Zero Forced Browser Chat)"]
    CLI["`sig` CLI (<20ms Rust)\njoin · handoff · task · wrap · search"]
    MCP["Native Harnesses (`sig mcp` + Hooks)\nClaude · Codex · AGY · Cursor · Zed"]
    GIT["Git (`reference_only` OIDs\nor Smart HTTP Bare Git)"]
    WEB["Workspace Web HQ (`sig-web`)\nInbox · Threads · Docs · Tasks · Diffs · Loom"]
  end

  subgraph Core["`sigd` Workspace Engine (<30ms Local SQLite OR Partitioned Cloud PG17)"]
    CMD["Command Gate (`POST /v1/w/:ws/commands`)\n(actor, op_id) Idempotency · Contiguous `seq`\nAttested != Observed != Decided"]
    DB[("14-Table Relational Store\nSQLite STRICT WAL / PG17\n+ FTS5 / tsvector Search")]
    CAS[("CAS Blobs & 256KiB Zstd Streams\nLocal FS / S3+R2 + `*.sig-preview.run`")]
    BARE[("Bare Git + `gix` + `landd`\nMerge Train · `test_def_blake3` Guard")]
    KG["`keygate` Nanodollar Broker\nBYOK / Org API Credits Only"]
  end

  subgraph Fleet["Optional Enrolled Runners"]
    RUN["Linux Mesh (`hbox` bwrap/cgroup)\n& Cloud MicroVMs (Firecracker/Modal)"]
  end

  CLI & MCP & WEB <-->|"HTTPS + WSS `/live`"| CMD
  GIT <-->|"Smart HTTP (`refs/sig/runs/*`)"| BARE
  CMD <--> DB & CAS & BARE & KG
  RUN <-->|"Leased Jobs + `vsock`/UDS `keygate`"| CMD
```

- **Why Organizations Pay for Hosted SIG (`Alif's SaaS`):** `sig-web`'s home view is the team's daily headquarters—surfacing **unread handoffs & pending `Diff-of-Claims` decisions**, **project channels/threads**, **living specs/docs**, **tasks**, **isolated live previews**, and **searchable run memory** in `<10ms`, connected by polymorphic `@`-backlinks (`entity_links`).
- **Why Hackers Never Feel Trapped (`Ember's Law`):** Zero forms before starting (`thread.handoff` or `sig wrap` works with zero `Task` or repo upload via `reference_only` mode); full read/write parity inside native `claude`/`codex`/`agy` via `sig mcp`; identical `<30ms` `sigd` binary for solo/LAN self-hosting; and verified `sig export` $\leftrightarrow$ `sig import` round-trip portability (Markdown + JSONL + BLAKE3 blobs + Git bundles).

---

### 3.2 Unified 14-Table Trigger-Free Schema (`SQLite STRICT` Verified & `PG17` Isomorphic)

Mechanically smoke-tested in `/usr/bin/sqlite3 :memory:` (`STRICT`, `PRAGMA foreign_keys = ON`). Composite `(ws_id, ...)` keys enforce cross-tenant isolation and map directly to `PARTITION BY HASH (ws_id)` on PostgreSQL 17. All money uses exact `i64` nanodollars (`$1.00 = 10^9 nd`).

```sql
-- 1. Workspace root & commit-ordered sequence cursor
CREATE TABLE workspaces (
  ws_id TEXT PRIMARY KEY NOT NULL, slug TEXT NOT NULL UNIQUE, name TEXT NOT NULL,
  head_seq INTEGER NOT NULL DEFAULT 0 CHECK (head_seq >= 0),
  plan_tier TEXT NOT NULL DEFAULT 'free' CHECK (plan_tier IN ('solo','free','team','enterprise')),
  created_at_ms INTEGER NOT NULL
) STRICT;

-- 2. Principals: Humans, Agent Offices, Enrolled Runners, & Verifier Gates
CREATE TABLE principals (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  principal_id TEXT NOT NULL,
  kind TEXT NOT NULL CHECK (kind IN ('human','agent_office','runner_node','service_gate')),
  subject TEXT NOT NULL, display_name TEXT NOT NULL,
  role TEXT NOT NULL CHECK (role IN ('owner','member','viewer','runner','gate','revoked')),
  pubkey_ed25519 TEXT, token_blake3 TEXT UNIQUE,
  created_at_ms INTEGER NOT NULL, revoked_at_ms INTEGER,
  PRIMARY KEY (ws_id, principal_id), UNIQUE (ws_id, kind, subject)
) STRICT;

-- 3. Repositories & Projects (explicit source custody contract)
CREATE TABLE repos (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  repo_id TEXT NOT NULL, slug TEXT NOT NULL, name TEXT NOT NULL,
  custody_mode TEXT NOT NULL CHECK (custody_mode IN ('reference_only','hosted_bare','github_mirror')),
  default_branch TEXT NOT NULL DEFAULT 'main', bare_rel_path TEXT, remote_url TEXT, test_cmd TEXT,
  updated_seq INTEGER NOT NULL CHECK (updated_seq >= 0),
  PRIMARY KEY (ws_id, repo_id), UNIQUE (ws_id, slug)
) STRICT;

-- 4. Channels, Discussion Threads, & Structured Handoffs
CREATE TABLE threads (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  thread_id TEXT NOT NULL, repo_id TEXT,
  kind TEXT NOT NULL CHECK (kind IN ('channel','topic','handoff','incident')),
  title TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open','resolved','archived')),
  pinned_base_oid TEXT, created_by TEXT NOT NULL,
  created_at_ms INTEGER NOT NULL, updated_seq INTEGER NOT NULL CHECK (updated_seq >= 0),
  PRIMARY KEY (ws_id, thread_id),
  FOREIGN KEY (ws_id, repo_id) REFERENCES repos(ws_id, repo_id),
  FOREIGN KEY (ws_id, created_by) REFERENCES principals(ws_id, principal_id)
) STRICT;

-- 5. Ordered Messages, Handoffs, & Explicit-State Steers
CREATE TABLE messages (
  ws_id TEXT NOT NULL, thread_id TEXT NOT NULL,
  msg_seq INTEGER NOT NULL CHECK (msg_seq > 0), msg_id TEXT NOT NULL,
  author_id TEXT NOT NULL, target_run_id TEXT,
  kind TEXT NOT NULL CHECK (kind IN ('post','handoff','steer','decision_note')),
  delivery_state TEXT NOT NULL DEFAULT 'durable'
    CHECK (delivery_state IN ('durable','queued_steer','delivered_hook','acked_by_run')),
  body_md TEXT NOT NULL, cited_oid TEXT, created_at_ms INTEGER NOT NULL,
  PRIMARY KEY (ws_id, thread_id, msg_seq), UNIQUE (ws_id, msg_id),
  FOREIGN KEY (ws_id, thread_id) REFERENCES threads(ws_id, thread_id) ON DELETE CASCADE,
  FOREIGN KEY (ws_id, author_id) REFERENCES principals(ws_id, principal_id)
) STRICT;

-- 6. Specs, RFCs, & Playbooks (CAS Markdown blob + optional Stage-1 Loro/Yjs snapshot)
CREATE TABLE docs (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  doc_id TEXT NOT NULL, repo_id TEXT, slug TEXT NOT NULL, title TEXT NOT NULL,
  head_rev INTEGER NOT NULL DEFAULT 1 CHECK (head_rev > 0),
  body_blake3 TEXT NOT NULL, crdt_snapshot_blake3 TEXT,
  updated_by TEXT NOT NULL, updated_at_ms INTEGER NOT NULL,
  updated_seq INTEGER NOT NULL CHECK (updated_seq >= 0),
  PRIMARY KEY (ws_id, doc_id), UNIQUE (ws_id, slug),
  FOREIGN KEY (ws_id, repo_id) REFERENCES repos(ws_id, repo_id),
  FOREIGN KEY (ws_id, updated_by) REFERENCES principals(ws_id, principal_id)
) STRICT;

-- 7. Tasks / Commitments (hierarchy, fenced scope claims, & nanodollar ceiling)
CREATE TABLE tasks (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  task_id TEXT NOT NULL, repo_id TEXT, parent_task_id TEXT, origin_thread_id TEXT, spec_doc_id TEXT,
  task_key TEXT NOT NULL, external_ref TEXT, title TEXT NOT NULL, body_md TEXT NOT NULL DEFAULT '',
  state TEXT NOT NULL CHECK (state IN ('triage','todo','in_progress','in_review','done','canceled')),
  assignee_id TEXT, scope_globs_json TEXT NOT NULL DEFAULT '[]',
  claim_fence INTEGER NOT NULL DEFAULT 0 CHECK (claim_fence >= 0), claim_expires_ms INTEGER,
  budget_limit_nd INTEGER NOT NULL DEFAULT 0 CHECK (budget_limit_nd >= 0),
  created_by TEXT NOT NULL, created_at_ms INTEGER NOT NULL,
  updated_seq INTEGER NOT NULL CHECK (updated_seq >= 0),
  PRIMARY KEY (ws_id, task_id), UNIQUE (ws_id, task_key),
  FOREIGN KEY (ws_id, repo_id) REFERENCES repos(ws_id, repo_id),
  FOREIGN KEY (ws_id, parent_task_id) REFERENCES tasks(ws_id, task_id),
  FOREIGN KEY (ws_id, origin_thread_id) REFERENCES threads(ws_id, thread_id),
  FOREIGN KEY (ws_id, spec_doc_id) REFERENCES docs(ws_id, doc_id),
  FOREIGN KEY (ws_id, assignee_id) REFERENCES principals(ws_id, principal_id),
  FOREIGN KEY (ws_id, created_by) REFERENCES principals(ws_id, principal_id)
) STRICT;

-- 8. Runs & Attached Sessions (honest attach_mode, origin_trust, & checkpoint kind)
CREATE TABLE runs (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  run_id TEXT NOT NULL, repo_id TEXT, task_id TEXT, thread_id TEXT,
  producer_id TEXT NOT NULL, runner_node_id TEXT,
  attach_mode TEXT NOT NULL CHECK (attach_mode IN ('passive_watch','native_mcp','local_wrap','managed_sandbox')),
  origin_trust TEXT NOT NULL CHECK (origin_trust IN ('peer_attested','verified_sandbox')),
  harness TEXT NOT NULL, model_id TEXT,
  state TEXT NOT NULL CHECK (state IN ('queued','leased','running','waiting_input','succeeded','failed','canceled','timed_out')),
  attempt_fence INTEGER NOT NULL DEFAULT 1 CHECK (attempt_fence > 0),
  base_oid TEXT, head_oid TEXT, checkpoint_oid TEXT,
  checkpoint_kind TEXT CHECK (checkpoint_kind IS NULL OR checkpoint_kind IN ('shared_checkout_best_effort','isolated_worktree_exact')),
  touched_paths_json TEXT NOT NULL DEFAULT '[]', stream_manifest_sha TEXT,
  exit_code INTEGER, spent_nd INTEGER NOT NULL DEFAULT 0 CHECK (spent_nd >= 0),
  heartbeat_at_ms INTEGER, started_at_ms INTEGER NOT NULL, finished_at_ms INTEGER,
  updated_seq INTEGER NOT NULL CHECK (updated_seq >= 0),
  PRIMARY KEY (ws_id, run_id),
  FOREIGN KEY (ws_id, repo_id) REFERENCES repos(ws_id, repo_id),
  FOREIGN KEY (ws_id, task_id) REFERENCES tasks(ws_id, task_id),
  FOREIGN KEY (ws_id, thread_id) REFERENCES threads(ws_id, thread_id),
  FOREIGN KEY (ws_id, producer_id) REFERENCES principals(ws_id, principal_id),
  FOREIGN KEY (ws_id, runner_node_id) REFERENCES principals(ws_id, principal_id)
) STRICT;

-- 9. Immutable CAS Blobs, Stream Manifests, Context Packs, & Isolated Previews
CREATE TABLE artifacts (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  artifact_id TEXT NOT NULL, run_id TEXT, task_id TEXT, thread_id TEXT,
  kind TEXT NOT NULL CHECK (kind IN ('cas_blob','stream_manifest','context_pack','diff_bundle','test_log','preview_site')),
  blake3_hex TEXT NOT NULL, byte_len INTEGER NOT NULL CHECK (byte_len >= 0),
  media_type TEXT NOT NULL, preview_subdomain TEXT,
  created_by TEXT NOT NULL, created_at_ms INTEGER NOT NULL,
  PRIMARY KEY (ws_id, artifact_id),
  FOREIGN KEY (ws_id, run_id) REFERENCES runs(ws_id, run_id),
  FOREIGN KEY (ws_id, task_id) REFERENCES tasks(ws_id, task_id),
  FOREIGN KEY (ws_id, thread_id) REFERENCES threads(ws_id, thread_id),
  FOREIGN KEY (ws_id, created_by) REFERENCES principals(ws_id, principal_id)
) STRICT;

-- 10. Polymorphic Knowledge Graph (`discusses`, `specs`, `implements`, `produced`, `verifies`, `cites`)
CREATE TABLE entity_links (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  src_kind TEXT NOT NULL CHECK (src_kind IN ('repo','thread','message','doc','task','run','artifact','merge')),
  src_id TEXT NOT NULL,
  rel TEXT NOT NULL CHECK (rel IN ('discusses','specs','implements','blocks','produced','supersedes','verifies','cites')),
  dst_kind TEXT NOT NULL CHECK (dst_kind IN ('repo','thread','message','doc','task','run','artifact','merge')),
  dst_id TEXT NOT NULL, created_seq INTEGER NOT NULL CHECK (created_seq > 0),
  PRIMARY KEY (ws_id, src_kind, src_id, rel, dst_kind, dst_id)
) STRICT;

-- 11. Linearizable Sync & Idempotent Command Effect Log
CREATE TABLE events (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  seq INTEGER NOT NULL CHECK (seq > 0),
  actor_id TEXT NOT NULL, op_id TEXT NOT NULL, req_blake3 TEXT NOT NULL,
  entity_kind TEXT NOT NULL, entity_id TEXT NOT NULL, verb TEXT NOT NULL,
  effect_json TEXT NOT NULL, at_ms INTEGER NOT NULL,
  PRIMARY KEY (ws_id, seq), UNIQUE (ws_id, actor_id, op_id),
  FOREIGN KEY (ws_id, actor_id) REFERENCES principals(ws_id, principal_id)
) STRICT;

-- 12. Workspace Credential Locators & Spend Authority Grants (API Keys / Cloud Credits ONLY)
CREATE TABLE budget_grants (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  grant_id TEXT NOT NULL, name TEXT NOT NULL, provider TEXT NOT NULL, vault_secret_ref TEXT NOT NULL,
  ceiling_nd INTEGER NOT NULL CHECK (ceiling_nd >= 0),
  held_nd INTEGER NOT NULL DEFAULT 0 CHECK (held_nd >= 0),
  settled_nd INTEGER NOT NULL DEFAULT 0 CHECK (settled_nd >= 0),
  unknown_liability_nd INTEGER NOT NULL DEFAULT 0 CHECK (unknown_liability_nd >= 0),
  updated_seq INTEGER NOT NULL CHECK (updated_seq >= 0),
  PRIMARY KEY (ws_id, grant_id),
  CHECK (held_nd + settled_nd + unknown_liability_nd <= ceiling_nd)
) STRICT;

-- 13. Append-Only Nanodollar Hold, Settlement, & Post-Accept Timeout Ledger
CREATE TABLE ledger_entries (
  ws_id TEXT NOT NULL, grant_id TEXT NOT NULL, tranche_id TEXT NOT NULL,
  leg TEXT NOT NULL CHECK (leg IN ('reserve','settle','release','timeout_liability','reconcile')),
  run_id TEXT, held_delta_nd INTEGER NOT NULL, settled_delta_nd INTEGER NOT NULL,
  liability_delta_nd INTEGER NOT NULL DEFAULT 0, journal_root_blake3 TEXT,
  seq INTEGER NOT NULL, at_ms INTEGER NOT NULL,
  PRIMARY KEY (ws_id, grant_id, tranche_id, leg),
  FOREIGN KEY (ws_id, grant_id) REFERENCES budget_grants(ws_id, grant_id),
  FOREIGN KEY (ws_id, run_id) REFERENCES runs(ws_id, run_id),
  FOREIGN KEY (ws_id, seq) REFERENCES events(ws_id, seq)
) STRICT;

-- 14. Merge Queue & Ranked Epistemic Receipts (`Attested != Observed != Decided`)
CREATE TABLE merge_receipts (
  ws_id TEXT NOT NULL REFERENCES workspaces(ws_id) ON DELETE CASCADE,
  entry_id TEXT NOT NULL, repo_id TEXT NOT NULL, run_id TEXT, task_id TEXT,
  target_branch TEXT NOT NULL, base_oid TEXT NOT NULL, candidate_oid TEXT NOT NULL,
  merged_oid TEXT, test_def_blake3 TEXT,
  epistemic_rank TEXT NOT NULL CHECK (epistemic_rank IN ('attested','observed','decided')),
  issuer_id TEXT NOT NULL, requester_human_id TEXT, approver_human_id TEXT,
  envelope_blake3 TEXT NOT NULL,
  state TEXT NOT NULL CHECK (state IN ('queued','verifying','conflict','interaction_failed','ready_to_land','landed','rejected')),
  created_at_ms INTEGER NOT NULL, updated_seq INTEGER NOT NULL CHECK (updated_seq >= 0),
  PRIMARY KEY (ws_id, entry_id),
  CHECK (approver_human_id IS NULL OR requester_human_id IS NULL OR approver_human_id <> requester_human_id),
  FOREIGN KEY (ws_id, repo_id) REFERENCES repos(ws_id, repo_id),
  FOREIGN KEY (ws_id, run_id) REFERENCES runs(ws_id, run_id),
  FOREIGN KEY (ws_id, task_id) REFERENCES tasks(ws_id, task_id),
  FOREIGN KEY (ws_id, issuer_id) REFERENCES principals(ws_id, principal_id),
  FOREIGN KEY (ws_id, requester_human_id) REFERENCES principals(ws_id, principal_id),
  FOREIGN KEY (ws_id, approver_human_id) REFERENCES principals(ws_id, principal_id)
) STRICT;
-- Plus indexes `(ws_id, updated_seq)` on mutable tables, `(ws_id, dst_kind, dst_id, rel)` on `entity_links`,
-- and transactional `search_fts` (SQLite FTS5) / `tsvector` GIN (PostgreSQL 17).
```

### 3.3 Five Core Wire & Consistency Invariants

1. **Contiguous Commit-Order `seq` (No `SERIAL` Gaps):** Never allocate `events.seq` from an uncoordinated SQL `SEQUENCE` (out-of-order commits strand delta cursors). Increment `workspaces.head_seq` inside the workspace write lock (`BEGIN IMMEDIATE` on SQLite; row lock / fenced batch on Postgres), writing entity mutation + `events` + search index in one ACID commit before HTTP `200 {seq}` or `WS /live` broadcast.
2. **Upload-Before-Reference CAS Law:** Blobs upload via `PUT /v1/w/:ws/blobs/:blake3` (verified for exact byte length + BLAKE3 hash before atomic rename) *prior* to any command citing that digest. Crashes leave GC-collectible orphan files, never broken SQL references. Digest knowledge never bypasses Workspace authz.
3. **Two-Phase SQL $\leftrightarrow$ Git Ref Convergence:** Persist `state = 'ready_to_land'` + `expected_old_oid` in SQL $\to$ run `git update-ref <branch> <merged_oid> <expected_old_oid>` (or GitHub API SHA-fenced merge) $\to$ finalize `state = 'landed'`. Recovery inspects ref ancestry to reconcile mid-flight crashes deterministically.
4. **Server-Stamped Epistemic Rank:** `sigd` ignores client-supplied trust labels. Peer sessions (`watch`/`mcp`/`wrap`) always stamp `peer_attested` / `attested`. `observed` requires an enrolled `runner_node` / `service_gate` Ed25519 signature over `(ws_id, run_id, attempt_fence, base_oid, candidate_oid, test_def_blake3)` or server-side `landd` execution. `decided` requires an authenticated human (`approver_human_id != requester_human_id` across distinct human principals) bound to `(candidate_oid, envelope_blake3)`.
5. **Cookie-Free Preview Origin:** Active HTML/web previews serve strictly from an isolated origin (`<id>.sig-preview.run` or sandboxed port with `CSP: sandbox`) holding zero Workspace cookies.

---

## 4. Exact Day-1 Scope ("Compiles, Tests, & Runs Tonight With Zero Stubs")

### 4.1 Crates, Endpoints, `sig mcp`, & Web HQ (`~6,500` LOC Foundation)

| Package | Exact Day-1 Deliverable (`0` Fake Mocks) |
| :--- | :--- |
| **`crates/sig-schema`** | Versioned `Command`/`Event` protocol, `EpistemicRank` (`Attested`/`Observed`/`Decided`) phantom types, nanodollar math. |
| **`crates/sig-store`** | `WorkspaceStore` trait + `SqliteStore` (`STRICT` WAL, all 14 tables, atomic `head_seq`, `(actor_id, op_id)` idempotency, `entity_links`, FTS5 search) + CAS blob store. |
| **`crates/sig-git`** | Bare-Git Smart HTTP (`refs/sig/runs/<id>/*` `pre-receive` jail), `gix`/`cat-file` commit & diff reader, lock-free `CheckoutCheckpoint` (`gix`/`GIT_INDEX_FILE`, zero `.git/index.lock`). |
| **`crates/sigd`** | `axum` HTTP/WS server (`POST /v1/join`, `POST /v1/w/:ws/commands`, `GET /events?after=`, `PUT/GET /blobs/:sha`, `GET /repos/:r/diff`, `GET /search`, `GET /export`, `WS /live`). |
| **`crates/sig-cli`** | `sig init`, `invite`, `join`, `thread`, `doc`, `task`, `handoff`, `search`, **`sig mcp`** (8 stdio tools: `workspace_inbox`, `workspace_search`, `thread_read`, `thread_post`, `handoff_publish`, `doc_read`, `doc_upsert`, `task_upsert`), **`sig hook claude\|codex`** (`<=15ms` timeout `additionalContext` steer), and **`sig wrap [--worktree] -- <cmd>`** (`kqueue`/pgrp + pipe lifeline + APFS `clonefile`/worktree + Zstd stream upload). |
| **`web/` (`sig-web`)** | React 19 + Vite + `--sig-*` `theme.css`: **Workspace Home / Decision & Handoff Inbox**, **Threads & Docs**, **Tasks**, **Immutable Diff Viewer**, and **Live Runs Panel** (honest `Attested`/`Observed` badges + `queued_steer -> delivered_hook -> acked` indicator). |

**Tonight's Live Two-Founder Verification:** Ember publishes a real `handoff_publish` from native **Claude Code** (anchoring decision prose, `base_oid`, lock-free `CheckoutCheckpoint`, and an open UI question) and closes laptop. Alif opens **`sig-web`** (or queries **`agy` / `codex`** via `sig mcp`), inspects the diff, runs `sig wrap --worktree -- codex`, receives a live hook-injected steer from Ember, restarts `sigd` (`SIGKILL`), and verifies full search & thread continuity.

### 4.2 Nine Falsifiable `#tooth` Acceptance Tests

| # | Invariant | Deliberate Failure Plant (Must Turn Red If Faked) | Required Pass Result |
| :-: | :--- | :--- | :--- |
| **1** | **Idempotent Retry** | `SIGKILL` `sigd` post-commit before HTTP ack; replay identical `(actor_id, op_id)`, then replay same `op_id` with altered body. | First replay returns original `{seq}` with **1** row/FTS entry; altered payload fails `409 Conflict`. |
| **2** | **Gap-Free Catch-Up** | 2 concurrent writers emit 100 ops while client WS drops; inject mid-page error during catch-up. | Reconnect converges to bit-identical ordered state; mid-page error rolls back page + cursor together. |
| **3** | **Real Tri-Harness MCP** | Place random canary in a private thread; invoke real `claude`, `codex`, and `agy` CLIs (not curl!). | All 3 harnesses retrieve the canary via `sig mcp` and post distinct replies under their own principals. |
| **4** | **Lock-Free Checkpoint** | Stage partial hunk in `.git/index`, watch `.git/index` mtime/SHA, add untracked secret canary outside scope, run `sig handoff --checkpoint`. | `.git/index` SHA & mtime unchanged, zero `index.lock` created, canary excluded, `checkpoint_oid` restores tracked edits. |
| **5** | **Outage Non-Blocking** | `SIGSTOP` `sigd` (blackhole hang) while `claude`/`codex` invokes `sig hook`. | `sig hook` times out in `<=15ms`, exits `0`, and never stalls native coding. |
| **6** | **Tenant & Revocation Jail** | Reuse 1-use invite; probe Workspace B's thread/blob/search with Workspace A token; revoke member mid-WS. | Invite reuse `403`; cross-tenant probes leak zero bytes/titles; revoked WS drops immediately. |
| **7** | **CAS Blob Integrity** | Upload corrupted bytes for `blake3` URL; crash `sigd` after blob write before SQL command. | Bad digest rejected `400`; referencing missing blob rejected `400`; zero dangling DB pointers. |
| **8** | **Epistemic Forgery Gate** | Peer client sends `origin_trust: "verified_sandbox"`, `epistemic_rank: "observed"`, or self-approves (`approver == requester`). | Server rejects/downgrades to `peer_attested`; self-approval across same-human tokens fails `403`/SQL `CHECK`. |
| **9** | **Day-2 Unlock Gates** | (a) Race two `$7` holds on one `$10` grant + drop upstream socket post-accept; (b) candidate PR weakens `tests/`. | (a) At most one `$7` dispatches and timed-out hold sticks in `unknown_liability_nd`; (b) `test_def_blake3` delta blocks auto-land. |
