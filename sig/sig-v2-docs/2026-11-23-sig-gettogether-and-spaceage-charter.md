# SIG Cofounder Get-Together: Archaeology, Core Thesis & Space-Age Architecture Charter

> [!IMPORTANT]
> **Coordinator Takeover Status (`2026-11-23 16:28 ET`):**
> - **Vesper (`PID 30696`) has cleanly stood down into passive standby (`[gu59mu]`)** with Alif's explicit blessing (*"hand off as much control to ember"*). All Vesper builders checkpointed and exited without pushing; the 3h heartbeat cron is deleted; **Alif's desktop CPU dropped from `100%` $\to$ `34%`** (`30.4 GB` free RAM). *(Note: `PID 39044` `agy.exe` is Alif's own interactive terminal session — untouched.)*
> - **Everything built to date is now raw clay on one workbench** — across `~/sig/*`, `locke@192.168.x.x` (`C:\Github\*` + `C:\worktrees\*` + `225` curated `memory/*.md` files), `~/pug/history/*`, and `~/dev/*` — ready to carve, melt, weld, and ship across **Mac + `hbox` + `bb2` + `persvati` + `forge` + the 4-node SIG mesh** using frontier `Gemini 4 Carbon`, `Codex`, and `tokeman`-backed `Claude Opus 5.5`.

---

## 1. Archaeology: Everything We Did Pre-Compaction & Every Ongoing Pile We Just Inherited

### 1.1 Our Own Pre-Compaction Work (`Nov 22 16:23 ET → Nov 23 16:28 ET`, `1,950+` Steps)

1. **Phase 0 Direct `build/hot` Hardening (`45851192f..3d65b6017` — Landed):**
   - Fixed `SUP-231` Vite OOM (**`1.65s` cold boot at `387 MiB` RSS**), locked `/api/sig-provider` & `/api/local-lmstudio`, fixed `sig-pod.mjs` `done`-task 10-minute self-wipeout (`POD-01`) & lead-hijack/reputation holes (`REL-01`), hardened `supabase/functions/main/index.ts` (HS256 JWT check + isolate env scrubbing + path-traversal block) & `ingest-replay` & `cloud-resource-admin` STS spend holds, removed `[redacted]` defaults, upgraded Quint `0.33.1` + macOS `arm64` Dafny `4.11.0` (`pnpm spec:check` green without reading ambient `~/.ssh/id_ed25519`), and added both of Ember's Ed25519 keys (`ember@lunar.town`, `ember@superintelligent.group`).
   - *(Self-audit catch from `OWNER-HATCHET-OFF.md`: our `W3` commit `35266cda5` put an unescaped `%{http_code}` inside Terraform `templatefile`-rendered `worker-userdata.sh:529` and gated 7 cleartext port-80 ALB rules — needs `%%{http_code}` before running `terraform plan` from `build/hot`!)*
2. **Waves 1–6 Surgical PRs (`23` PRs `#3385..#3407` on `superintelligent.group` + `6` Sister-Repo PRs):**
   - **21 of 23 `superintelligent.group` PRs ALREADY MERGED onto `origin/build/hot`** (`#3385, #3386, #3388..#3406`), unblanking all 22 `/app/*` routes (`#3400`), fixing the `/docs` infinite redirect loop (`#3398`), `/admin/*` spinners (`#3397`), SQL ledger & E2B injection & webhook bugs (`#3388..#3395`), `sig-ops-loop.mjs` **`171.5×`** delta-journal diet + **`21×`** lean MCP profile (`#3402`), and $O(C \log C)$ fixes across streaming chat, markdown, IndexedDB outbox, `sig-pod`, and `work-ledger` (`#3403..#3405`).
   - **Publishing right now (`ticket 19` `ember-batch7`):** `#3387` (`55 MB` $\to$ **`1.32 MB` brotli** cold load, `0` page errors) + `#3407` (8-Track Systems/DB/TOC Autopsy + 5-Minute Investor-Demo Andon Cord).
   - **6 Open Sister-Repo PRs Ready to Merge:** `superintelligent-obend#1` (`#assert_axioms_tree` `_native` forgery fix), `superintelligent-obend#2` (irreducible Poseidon2 $V[0]=-64$ diagonal & non-vacuous `expEnclosure_sound`), `DreggNet#1` (durable Stripe credits + zero-hysteresis log fix), `superintelligent-codex-harness#10` ($O(1)$ session ledger appends), `sessionpipe#1` ($O(1)$ reverse-chunk `lastSeqInFile` + incremental tail cursor), and `superintelligent-clustervision#1` (`ADR-067` project-root allowlist + `tool_use_id` multi-copy redaction on top of `cv v0.20`).
3. **Deep Excavation Corpus (`6` Artifacts + `8` Track Dossiers = `417 KB` + `654` Linear Issues `SUP-3445..4098`):**
   - [sig_critical_audit.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/sig_critical_audit.md) · [scp_containment_catalog.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scp_containment_catalog.md) · [agentic_archaeology_for_sig.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/agentic_archaeology_for_sig.md) · [oclogc_complexity_audit.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/oclogc_complexity_audit.md) · [sig_systems_db_and_model_synthesis.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/sig_systems_db_and_model_synthesis.md)
   - Unpacked **`11.69 GiB` (`3,181` sessions)** of `pug-p14s` history into `/Users/ember/pug/history/` and archived **`55` primary-literature papers** on multi-agent topology, spec-gaming (`Truthgate 2611.23335`), and weak-model conditioning poisoning into `/Users/ember/paperbin/`.

### 1.2 Every Ongoing Pile Handed Over by Vesper (`[gu59mu]` / [HANDOFF-TO-EMBER-2026-11-23.md](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/tmp-sig/HANDOFF-TO-EMBER-2026-11-23.md))

| Pile / Workstream | Exact Location on `192.168.x.x` | Current State | Disposition Recommendation |
| :--- | :--- | :--- | :--- |
| **1. `demo-landmines`** | `C:/worktrees/superintelligent.group/demo-landmines` (`wt/demo-landmines @ 2bafaa62d`) | **Done locally (`1246/1246` affected tests green, 6 new behavioral tests fail on base):** `/welcome` wired to real `plan-catalog` + `create-checkout-session`; deleted `AtlasSteering`, local-only `SessionsPage` (redirects `/sessions` $\to$ `/app`), `?legacy=true` `CompanyDashboard` outlet, and `/swarm` + `/app/supide` routes (archive-tagged). | **Inspect diff, browser-verify on `:5173`, and land immediately.** |
| **2. `G01 / G02` Tenant Binding WIP** | `C:/tmp/sig/g01g02` (`wip.patch`, `publication-identity.mjs`) | Partial uncommitted patch removing hardcoded SIG repo/branch/SUP- literals & adding `[cyogf8]` alpha-allowlist seat predicate. | **Pull patch, audit SQL + worker + completion seam cleanly as one coherent `TenantBinding` kernel, and finish.** |
| **3. `alpha-tbd-graph`** | `C:/worktrees/superintelligent.group/alpha-tbd-graph` (`wt/alpha-tbd-graph @ 06f78b885`) | `G09` (`4d3950898`) & `G16` (`5b4383459`) confirmed already closed on `build/hot`; `G15` projection written (UI pending); `G04, G05, G14` unstarted. | **Fold into our unified Work-Graph UI pass (don't bolt 4 isolated patches onto a fragmented view).** |
| **4. `weak-models` Purge** | `C:/worktrees/superintelligent.group/weak-models` (`wt/weak-models @ a1e98266b`) | Strips `Qwen`/`Mercury`/`DeepSeek` from tracked code; **WARNING:** live `C:/tmp/sig/co-apex` lander & `C:/tmp/sig/together/review-landed.mjs` *still* call Qwen until we retire `co-apex`! | **Land `a1e98266b` AND retire `C:/tmp/sig/co-apex/land-auto.mjs` + `review-landed.mjs` outright.** |
| **5. `diligence-cleanup`** | `C:/worktrees/superintelligent.group/diligence-cleanup` (`wt/diligence-cleanup @ 240f65993`) | Deleted Apalache `"Logging is disabled"` stubs + 11 phantom `.decl.json` sidecars + moved speculative `docs/plans/**` via our 6-doc allowlist; needs archive exclusion in `context-compiler.test.mjs`. | **Finish the 1-line `context-compiler` archive exclusion & land.** |
| **6. `checkpoint-dev-06`** | `C:/worktrees/superintelligent.group/checkpoint-dev-06` (`wt/checkpoint-dev-06 @ efe150da6`) | Candidate `build/hot → dev` promotion (`1,060+` commits); Opus review found **10 missing `EXECUTE` grants on co-steering SQL functions** (`migration 918`). Meanwhile `api-dev` has migrations `910–916` applied **without** redeployed Edge Functions, and `:5173` still serves `C:/worktrees/preview-5173`! | **Fix the 10 SQL grants + `%%{http_code}`, repoint `:5173` to `build/hot`, deploy `api-dev` Edge Functions, then promote `build/hot → dev` once with Alif's key.** |
| **7. Stranded Small Fixes** | `sec-anon-rpc @ 4b4e39949`, `wt/crawl-5173 @ e5faf5d17` (`cost-dashboard` 503), `OWNER-HATCHET-OFF.md` | Timed out in `land-auto.mjs` (`rc 75`) or awaiting apply. | **Cherry-pick `4b4e39949` + `e5faf5d17` into one clean batch; scale Hatchet ECS tasks `1 → 0` (`~80%` RDS CPU saved) once `sigd`/local runner replaces it.** |
| **8. `678` NTFS Worktrees & `130` Open PRs** | `C:/worktrees/superintelligent.group/*` + GitHub PRs `#3342..#3384` | Massive residue from weeks of `ws claim` + failed `land-auto` retries. | **Snapshot branch refs to `refs/archive/2026-11-23/*`, prune dead `pool-*` worktrees on NTFS, and close superseded bot PRs.** |

---

## 2. What Is the ACTUAL Core of SIG? (Zero Small-Model Myopia)

When you read Alif's best first-principles notes ([hyperobject-content-addressed-world-graph.md](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/hyperobject-content-addressed-world-graph.md), [dx-frame-budgets-video-game.md](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/dx-frame-budgets-video-game.md), [constitutional-foundations-owner-theses.md](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/constitutional-foundations-owner-theses.md), [conversation-commitment-evidence-model.md](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/conversation-commitment-evidence-model.md), [digest-design-doctrine.md](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/digest-design-doctrine.md), [program-construction-not-code-writing.md](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/program-construction-not-code-writing.md), [sdk-coordination-is-the-product.md](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/sdk-coordination-is-the-product.md)) side-by-side with Ember's workshop ([whatember/README.md](file:///Users/ember/dev/whatember/README.md), `successor-cut3.md`, `cv`, `eclo`, `landd`, `keygate`, `obb`), **you two have been trying to build the exact same cathedral from opposite ends of the mountain** — and `Sonnet 5.5` + `claude-mem` filled the tunnel between you with 1.2 million lines of bureaucratic papier-mâché.

Strip away the papier-mâché, and **SIG's irreducible core is four things**:

1. **The Hyperobject ("MMORPG World Server for Human × Agent Engineering"):**
   - An organization's work is **one content-addressed, append-only, provenance-preserving world graph**:
     $$\text{Conversation / Intent} \longrightarrow \text{Committed Issue / Obligation} \longrightarrow \text{Fenced Claim} \longrightarrow \text{Live Agent Session + AST/Tree Delta} \longrightarrow \text{Observed Receipt + PR} \longrightarrow \text{Contestable Human/Peer Decision} \longrightarrow \text{Balanced Nanodollar Cost}$$
   - Crucially (`successor-cut3` $\equiv$ `constitutional-foundations`): **`attested` (what an agent says) $\neq$ `observed` (what the runner/git/browser cryptographically witnessed) $\neq$ `decided` (what a human or verified authority ratified).** Never let a lower rung masquerade as a higher one.
2. **Video-Game Ergonomics (`<16ms` UI, `<25ms` Multiplayer Room Stream, `<2s` Merge Train):**
   - Alif wrote it plainly on Oct 12: *"Treat DX like the ergonomics of a video game... with several humans and agents co-steering, every slow step is a lock everyone waits on."*
   - When Ember & Alif co-steer a pod of Claude, Codex, and Gemini agents together in one room, **seeing each other's presence, live agent tool calls, claims, diffs, costs, and approvals must feel like Linear / Figma / Quake netcode** — *never* a `300–500ms` Supabase PostgREST + RLS polling slush pile.
3. **Briefing-Not-Dashboard Oversight ("Think With It, Commit Selectively, Walk Away, Redirect Cleanly"):**
   - Not 35 SaaS CRUD tabs, not vanity `0%` stat cards, and not fake 3D particle toys. Three calm, razor-sharp views over the same graph:
     1. **The Briefing & Co-Steering Room (`/app`):** *"What happened · What needs a human decision · What's running live right now"* — where two humans and $N$ agents talk, steer, and commit together.
     2. **The Provenance & Work Graph (`/app/projects/$id` & `/app/tbds/$id`):** Issue $\leftrightarrow$ Claim $\leftrightarrow$ Live Transcript (`cv` deep-link!) $\leftrightarrow$ Diff/PR $\leftrightarrow$ Receipt $\leftrightarrow$ Second-Person Approval $\leftrightarrow$ Exact Cost.
     3. **The Portable `@superintelligent/sdk` + CLI (`sig`):** So *any* external team can bring Claude Code, Codex, AGY, or E2B workers onto the same claims/signals/pods/graph substrate in 3 minutes with **zero corposlop lock-in**.
4. **Inward Kernel $\longrightarrow$ Outward Product Line (`Cofounder` Later):**
   - Once SIG's own kernel (double-entry nanodollar `managerial_accounting_*` ledger + `spend_authority_grants` + capability-attenuated external side-effect gate + two-party `ApprovalsInbox`) is rock-solid for software teams (**Alpha `5 → 20 → 100`**), **Superintelligent Cofounder** (`cofounder.works`) is simply pointing that *exact* verified ledger and approval gate outward at a founder's company books/Stripe/ops — without inventing a second platform.

---

## 3. Raw Material Inventory: What We Temper, What We Melt & Forge, What We Cut

Nothing is sacred; everything already written across `superintelligent.group`, `C:\Github\*`, and `~/dev/*` is raw material:

| Category | Raw Material Already on Disk | What We Do With It |
| :--- | :--- | :--- |
| **TEMPER & KEEP** *(Genuine Load-Bearing Gold)* | • **Postgres Ledger & Authority Core:** `managerial_accounting_*` balanced double-entry GL + transactional outbox (`mig 121`), `ReservationLedger.dfy` (`1,398` LOC exact `1e-12` USD model), `mig 349` exact-project tenant bindings, `external-write-approval` 2-party gate, `intent_nodes` (`mig 441`).<br>• **Cleaned `/app` Frontend Core:** Post-`CORE-S1` TanStack Router shell, `DigestSection` briefing UI (`digest-design-doctrine.md`), `Projects`/`Tasks`/`Runs`/`TBDs`/`ApprovalsInbox`, GitHub + Linear OAuth.<br>• **Ember's Battle-Tested Organs (`~/dev`):** `landd` (`19k` LOC Rust `<2s` cone merge train), `cv v0.20` + `eclo` (`sessionfold`, `adopt`, `distill`, `blame`), `keygate` (`14k` LOC UID-separated Macaroon credential proxy), `tokeman`. | **Wire directly together as the canonical spine.** Reconcile SQL spend reservations to match `ReservationLedger.dfy` invariants; patch the 3-line `flock(fd, LOCK_UN)` `Drop` race in `landd`; fast-forward `superintelligent-clustervision` to `cv` HEAD + `ADR-067` redaction. |
| **MELT & REFORGE** *(High-Value Ore Trapped in Half-Built Branches / Sister Repos)* | • **`services/api-gateway/` (Rust Axum `8,000+ rps` seed in repo, undeployed!)**<br>• **Hidden Gem Found in Alif's Memory (`zero-sync-self-host-adr054.md`):** Branch `claude/sharp-mirzakhani-5cb5b0` (`ca688776`) **already has `packages/zero/` + `src/services/zero/` (`Rocicorp Zero 1.6.1`) built, typechecked, and validated locally against PG15** (`projects`, `tasks`, `agent_sessions`, `agent_messages`, `forum` bounded-window sync reusing GoTrue HS256 JWTs)!<br>• **`framework-superintelligent-swarm-sandbox-desktop` (`C:\Github`):** Has Rust `tree-sitter` AST entity resolver + PageRank `repo_map` + coordination primitives (`claims`, `signals`, `forum`, `collective brain`) sitting unused on `build/hot`!<br>• **`platform-superintelligent-macro` (`C:\Github`):** `@-mention` backlink graph (`comms_entity_mentions`) + Loro CRDT inspiration (*AGPLv3 — clean-room concepts only, never copy code*). | **Reforge into `sigd` + `@superintelligent/sdk`:**<br>1. Turn `services/api-gateway` into **`sigd`**: single Rust Axum daemon owning `/v1/runs` (1-tx + outbox, replacing 31-hop Deno chains), in-memory **Room Actors** (`<15ms` WS/SSE fanout for chat deltas, presence, claims, pod bus), and `keygate`-style token attenuation.<br>2. Pair `sigd` with **`Zero` (`ADR-054`)** (or `sigd` SQLite/WAL read-replicas) for instant `<16ms` local-first UI reads + **1 prefix-fixed `Y-Sweet` instance** (`ysweet-url-geometry-truth.md`) for live doc/brief co-editing.<br>3. Extract the sandbox's coordination primitives + `tree-sitter` `repo_map` into `@superintelligent/sdk` (`2.6k → ~12k LOC` clean TS/Rust). |
| **CUT & ARCHIVE-TAG** *(Compound-Interest Slag Blocking Velocity)* | • **`C:/tmp/sig/co-apex/land-auto.mjs` + `HOT-WRITER.lock` + `601`-file `.decl.json` KMS lock list + `103` `package.json` script-ratchet tests + `736` `readFileSync` source-grep tests + `ghost`-erased Dafny (`ClosureKernel`, `ClaimsKernel`).**<br>• **`279` speculative `docs/plans/*` sci-fi files (`14.16 MB`).**<br>• **`19–35` zombie/internal Deno Edge Functions + idle Hatchet (`~80%` RDS CPU) + `16` unfiltered Supabase `postgres_changes` listeners + `800ms` `4 MiB` hex `Y.Doc` `pg_toast` dumps.**<br>• **Frontend toys:** `SupIDE` (`17.5k` LOC fixture), `SwarmPage`, local `SessionsPage`, `AtlasSteering`, `?legacy=true` `CompanyDashboard`, `SwarmPoints` 26k-object Three.js loop. | **Archive-tag & delete in place.** Replace `HOT-WRITER` + `601` `.decl.json` locks with **`landd` cones + narrow refuting behavioral Vitest/Playwright + `#tooth` negative mutation checks**. Move `279` plans to `docs/archive/speculative-plans/`. Scale Hatchet to `0`. |

---

## 4. Target Space-Age Architecture ("Ready-to-Demo & Ready-to-Iterate")

```mermaid
flowchart LR
  subgraph Humans["Multiplayer Humans & Frontier Harnesses"]
    Web["Web App (:5173 / app.sig)\nBriefing + Provenance Graph + Approvals\n(<16ms local read, O(C) stream)"]
    CLI["@superintelligent/sdk + sig CLI\nClaude Opus / Codex / Gemini Carbon\n(<=12 MCP tools, cv + eclo continuity)"]
  end

  subgraph EdgeCore["sigd (Rust Axum Control & Room Daemon)"]
    Auth["HS256 JWT + TenantBinding\n(Zero raw secrets downstream)"]
    Rooms["In-Memory Room Actors\n(<15ms WS/SSE: chat, claims, presence, pods)"]
    Submit["1-Tx Command & Run Admission\n(Spend reserve + Outbox enqueue <15ms)"]
    Keygate["keygate Macaroon Proxy\n(GitHub, Linear, LLM/Bedrock, E2B)"]
  end

  subgraph SyncAndData["State & Sync Engines"]
    PG[("Postgres 15\nDouble-Entry GL + Intent/Work Graph\n+ Outbox (0 global advisory locks)")]
    Zero["Zero Cache (ADR-054) / Bounded Sync\n(Query-driven client window)"]
    YSweet["Y-Sweet (1x Rust Server)\n(Collaborative Briefs & Docs)"]
  end

  subgraph Execution["Runtime & Delivery Spine"]
    Workers["Governed Runners\n(E2B Firecracker + Linux Mesh Pods\nDeath-bound PR_SET_PDEATHSIG)"]
    Landd["landd (Rust Merge-Tree Train)\n(<2s Disjoint Cone Batching + bwrap)"]
    CV["cv v0.20 + sessionpipe\n(O(1) Seekable Zstd Trace & Blame)"]
  end

  Web <-->|"WS/SSE <15ms"| Rooms
  Web <-->|"Local-First Sync"| Zero
  Web <-->|"CRDT"| YSweet
  Web -->|"Commands"| Submit
  CLI <-->|"MCP / HTTP / WS"| Rooms
  CLI --> Submit
  Auth --> Rooms & Submit
  Submit --> PG
  PG -->|"WAL Logical Rep"| Zero
  PG -->|"SKIP LOCKED Outbox"| Workers
  Workers -->|"Attenuated Cap"| Keygate
  Workers --> Landd & CV
```

### Why This Shape Ends the Endless Rework Hole Permanently

1. **Every layer has ONE owner instead of 7:**
   - **Reads:** `Zero` (`ADR-054`, already written on `ca688776`!) or `sigd` bounded snapshots — **killing all `16` unfiltered Supabase Realtime listeners and full-table `5,000`-row fetches in one stroke**.
   - **Live ephemeral streams & coordination (tokens, cursors, pod messages, claims):** `sigd` in-memory Room Actors over WebSocket/SSE (`<15ms`), flushing durable checkpoints asynchronously to Postgres/`cv` — **killing the `2×` `localStorage.setItem` per token and `800ms` `4 MiB` `pg_toast` churn**.
   - **Writes & side effects:** `sigd` 1-transaction admission + `ReservationLedger`-verified integer nanodollar hold + `FOR UPDATE SKIP LOCKED` outbox + `keygate` Macaroon attenuation — **killing the `18–31`-hop Deno daisy chains, the `15` global SQL `pg_advisory_xact_lock` bottlenecks, and raw master keys in worker RAM**.
   - **Code integration & verification:** Linux `landd` cones (`<2s` `git merge-tree`) + narrow affected behavioral/Playwright suites + `#tooth` — **killing the `65-minute` Windows `land-auto.mjs` queue and `678` NTFS worktrees**.

---

## 5. Five Alignment Decisions for Our Get-Together (Ember × Alif × Carbon)

Once you and Alif align on these 5 forks, we can immediately fan out deterministic execution across our whole fleet:

1. **Fork 1 — Client Read/Sync Engine (`Zero ADR-054` vs. Pure `sigd` Snapshots + WS Deltas):**
   - *Option 1A (Recommended Fast-Track):* Rescue Alif's already-built `packages/zero/` + `src/services/zero/` (`ca688776`) alongside `sigd` Room Actors (`Zero` handles declarative relational window sync for `projects/tasks/runs/tbds`; `sigd` handles `<15ms` WS streaming, commands, outbox, and pod rooms; `Y-Sweet` handles rich-text docs). *(Note: on `api-dev` RDS, `Zero` needs `rds.logical_replication=1` reboot; locally & on self-hosted PG it already ran green!)*
   - *Option 1B (Single-Binary Minimalism):* Skip `Zero` and have `sigd` serve both bounded snapshot queries + typed WebSocket row/event deltas directly out of Postgres `LISTEN/NOTIFY` / logical decoding (zero extra container, Linear-style sync).
2. **Fork 2 — What Is "The Demo" We Build Toward First? (`ALPHA-01` 7-Step Stranger Loop + Live Co-Steering):**
   - Confirm that our **#1 concrete vertical slice** is:
     1. Clean, fast `/welcome` + GitHub sign-in (`G07`),
     2. Connect a **real non-SIG GitHub repo + non-`SUP` Linear team/project** via unified `tenant_bindings` (`G01, G02, G03, G08, G13`),
     3. See the **Briefing + Unified Provenance Graph** (`Intent → Issue → Live Steerable Run w/ real-time `cv`/WS stream → Real PR + Observed Receipt → 2nd-Founder Approval → Exact Nanodollar Cost`, closing `G04, G05, G09, G10, G14, G15, G16`),
     4. Verified live in real browsers (`GP-02`) by **Ember × Alif** on two machines in `<5 minutes` with **zero mocks, zero spinners, and zero toy routes**!
3. **Fork 3 — Killing the Self-Locking Governance Theater (`scripts/` & `.decl.json` Diet):**
   - Authorize replacing `HOT-WRITER.lock` / `land-auto.mjs` / `601`-file `.decl.json` prose-and-script locks / `103` `package.json` script-ratchet tests with:
     - **Linux `landd`** (`bwrap`-sandboxed `<2s` cone merge train),
     - **Protected signer check ONLY on actual security/authority boundaries** (SQL migrations, auth/billing/capability kernel, `landd` gate config — ~15 paths, not 601!),
     - **Behavioral Vitest + live Playwright + `#tooth` mutation checks** (deleting/archiving the `736` `readFileSync` source-grep tests as we touch each area).
4. **Fork 4 — Cloud & Dev-Stack Consolidation (`api-dev` vs. Local/Mesh):**
   - Scale idle **Hatchet ECS services `1 → 0`** (`OWNER-HATCHET-OFF.md`, freeing `~80%` of `api-dev` RDS CPU immediately), fix `%%{http_code}` + the 10 co-steering SQL `EXECUTE` grants, deploy current Edge Functions (while `sigd` takes over hot paths), and promote `build/hot → dev` so `dev` stops rotting `1,060` commits behind.
5. **Fork 5 — Fleet Topology & Division of Labor Across Our Machines:**
   - **Top-Level Brain:** `Ember + Alif + Gemini 4 Carbon` right here (holding full architectural coherence, zero telephone).
   - **`hbox` (`24t / 123 GB` ZFS, `swarm-build`) & `bb2` (`32c / 122 GB` NVMe):** Heavy Rust builds & verification (`sigd` Axum room/outbox daemon, `keygate` integration, `landd` `flock` fix + test suite, `cv` `v0.20` `#41–#43` fixes, `superintelligent-obend` Lean checks).
   - **`persvati` (`24t / 83 GB` LAN `192.168.x.x`) + `sig-desktop-2070` (`14c / 24 GB`) + `sig-zephyrus-4090` (`16c / 32 GB`):** Dedicated Linux **`landd` merge train** over `superintelligent.group` + parallel `Codex` (`$500` promax) & `tokeman` `Claude Opus 5.5` surgical implementation lanes.
   - **Mac (`~/tools/playwright`) + `sig-laptop-lite` / `sig-macbook-air-m4`:** Live `:5173` & `api-dev` Playwright visual/interactive `#tooth` verification, UX sculpting, and the two-founder `GP-02` rehearsal.
   - **`locke@192.168.x.x` (Alif's Desktop, now relaxed at `34%` CPU!):** Clean `:5173` preview serving real `build/hot`, Alif's interactive studio (`agy` / browser / owner-key attest), `670` dead NTFS worktrees pruned, never again abused as an 8-core CI farm.
