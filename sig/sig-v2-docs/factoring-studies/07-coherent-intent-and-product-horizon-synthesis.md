# Coherent Intent & Product Horizon Synthesis (`sig-v2`)

**Architectural & Product Study 07 · 25 November 2026 · for Ember**

> **Central Question:** Across `~380,157` physical lines of production/app source (`~493K` including tests), `15` Rust crates, `69` top-level `sig` CLI subcommands, `53` `sigd` module groups, `18` built-in `.ts` programs, `28` MCP tool schemas, and `101K` LOC in `apps/web`, **what already has deep coherent intent today, what latent capabilities can *become* coherent product offerings when properly grounded and combined, and what is genuine noise worth cutting cleanly?**

---

## Executive Thesis: The Noun-Explosion Diagnosis & The Three Horizons

`sig-v2` does **not** suffer from lack of real machinery. Unlike thin agent wrappers, its load-bearing organs have genuine teeth: a single `sig-schema` AST driving both `STRICT` SQLite and `FORCE ROW LEVEL SECURITY` PostgreSQL 19; offline-attenuable `SigCapV1` tokens and hardware-bound `SigDischargeV1` receipts; `LinuxBwrap` + `cgroup v2` and default-deny `seatbelt.sb` sandboxes; `EchoScrubber` 13-encoding stream redaction; `Pico(i128) -> NanoUsd(i64)` zero-float metering; `DefKey` signature-drift probes and keyed 3-way AST merges; de Kleer ATMS assumption tracking; and a `<1ms` `oxc` + `rquickjs` TypeScript workflow host.

Why, then, does the organism feel fragmented and overwhelming at intake? **Because parallel implementation waves solved real sub-problems without a Noun Conservation Law:**

1. **Facet-per-Wave Fragmentation in Core Workflows (Tier 1):** Whenever a wave tackled a new aspect of verification, coordination, or session continuity, it minted a **brand-new top-level noun** — a new `SubCmd` variant in `crates/sig-cli/src/main.rs` (`69` top-level variants!), a new `*_api.rs` group in `crates/sigd/src/` (`53` groups sharing a `41`-field `AppState`), a new untyped `workspace_records` JSON collection (`291` call sites across `74` daemon files bypassing `head_seq`), and a new studio card inside `SystemLabSurface.tsx`. As a result, **five coherent core concepts are masquerading as ~45 disconnected features**.
2. **Premature Co-Mingling of Future Product Horizons (Tier 2):** `sig-v2` quietly contains the embryos of **four distinct, category-defining expansion products** — (A) a *Zero-Custody Team Compute & Inference Commons*, (B) an *ATMS-Grounded Institutional Cortex (`cv`)*, (C) *CaMeL-Quarantined Ecosystem Facets & Multi-Human Governance*, and (D) a *Deterministic Multiverse & Formal Assurance Foundry*. Viewed inside Tier 1's daily loop, they look like "half-wired enterprise/research sprawl" because each one is missing **2–3 specific load-bearing invariants** that separate single-daemon scaffolding from a standalone product offering, and because they sit un-modularized inside `sigd` and `SystemLabSurface`.
3. **Accumulated Twin Shims, v1 Marketing Relics & Shadow-Server Fakery (Tier 3):** `~49,000+` LOC across the monorepo (`~40.7K` LOC of public marketing/essays/pixel-art/dual-calculators inside `apps/web/src/`, `~3.4K` LOC of divergent shadow-backend simulation in `packages/sdk/src/demo*`, and `~5K+` LOC of duplicate CLI forwarding shims, verbatim glob/prover clones, `.json` migration shims, and overlapping 30-line trigger toys) serve **neither** Tier 1 nor Tier 2 and actively muddy mental models.

```mermaid
flowchart TB
    subgraph T1["Tier 1 · Core Product Today: Multiplayer Agentic Software Factory (~5 Irreducible Pillars)"]
        P1["I. Loom\nIntent, Specs & @seq Cuts"]
        P2["II. World\nCo-Habitation, DefKey Drift & Merge Algebra"]
        P3["III. Run & Swarm\n4-Tier Harnesses & Ratified TypeSwarm"]
        P4["IV. Evidence\nRungs L0..L3, Debiased Firewall & Witness"]
        P5["V. Custody\nPatchsets r1..rN, Passkey Discharge &MergeTrain"]
        P1 -->|"PlanBinding"| P3
        P3 -->|"Touches & Candidates"| P2
        P2 -->|"Candidate Tree"| P4
        P4 -->|"Observed Receipts"| P5
        P5 -->|"Landed @seq Cut"| P1
    end

    subgraph T2["Tier 2 · Distinct Product Horizons (Modularized Atop Tier 1 Kernel)"]
        H2A["2A. Compute & Keygate Commons\nPooled Keys/OAuth + Fleet Mesh + Burst E2B + Stripe Ledger"]
        H2B["2B. Institutional Cortex (sig-cv)\nTurnCapsules + ATMS Retraction + Dyadic Whispers + X-Ray"]
        H2C["2C. CaMeL Facets & Governance\nQuarantined GitHub/Linear/Matrix/Zulip/Slack + SOC2 Prover"]
        H2D["2D. Assurance Foundry\nSimSqlite/Elle DST + Warm Lean 4 Pool + Skeleton Model Check"]
    end

    H2A -.->|"Meters & Executes"| P3
    H2B -.->|"Compacts & Blames"| P1
    H2B -.->|"Retracts Stale Claims"| P4
    H2C -.->|"Bridges & Quarantines"| P1
    H2D -.->|"Proves Rungs L2/L3"| P4
```

---

## 1. Tier 1 — What Already Has Deep Coherent Intent Today (Fusing ~45 Scattered Nouns Into 5 Irreducible Pillars)

Every daily workflow of a high-velocity software team and its agent fleet reduces to **five orthogonal questions**:
1. **What are we trying to build, and what have we decided?** (`Loom`)
2. **How do concurrent humans and agents share the codebase without colliding or freezing each other?** (`World`)
3. **How do harnesses execute, stream, accept mid-flight steers, and compose into bounded workflows?** (`Run`)
4. **How do we know what a candidate actually changes and whether it works without gaming the gate?** (`Check` / `Evidence`)
5. **Who attested to which exact bytes, and how do they land and ship safely once?** (`Merge` / `Custody`)

Below is how the scattered organs in `/Users/ember/sig/sig-v2` fuse into these **5 Irreducible Pillars**, what unified state machine each pillar owns, how the CLI/MCP/SDK/UI surfaces collapse, and what dead connective tissue disappears.

---

### Pillar I — `Loom`: Unified Conversation, Spec Deliberation & Causal Cuts

#### Scattered Fragments Today
- **14 Top-Level CLI Verbs (`crates/sig-cli/src/main.rs`):** `topic` (`narrow`, `move`, `resolve`), `reply`, `msg`, `inbox`, `board`, `bus` (`send`, `ask`, `reply`, `inbox`, `board`, `listen`), `steer`, `thread-fork`, `anchor-comment`, `doc-upsert`, `plan` (`critique`), `dissent`, `navi`, `search`, `cut`.
- **6 Disconnected `sigd` Subsystems:** `discussions/{mod, narrow, forks, cuts, anchors, repo_anchors, revisions}` (`6,048` prod LOC), `bus_api.rs` (`1,261` LOC), `doc_merge.rs` (`184` LOC), `navi_api.rs` (`578` LOC), `oracle_api.rs` (`658` LOC), `core_api/search` + `sig-store/src/search.rs`.
- **Split Persistence:** Ordinary posts emit `MessageAppended` at `ws.seq`, *while* `bus_api.rs` writes `bus_messages` and `bus_board` into untyped `workspace_records` after the commit (breaking `@seq` cut recovery on crash, Study 02 §B), and `revisions.rs` / `anchors.rs` Layer edits, retractions, moves, and 6-stage code anchors as out-of-band overlays rather than event-projected state.
- **Broken Causal Join (Study 04 Seam 4):** `PlanAndSpikeCard.tsx:224` + `SpikeLauncherBar.tsx:53` pass raw draft prompt strings to `scout-fanout-arbiter.ts` without requiring a ratified `PlanBinding` (`Fact<Decided>`).

#### The Unified Conceptual Model
**One Sequence-Indexed Deliberation Graph (`#channel > topic` at `ws.seq`).**
- Human messages, agent-to-agent `ask`/`reply` coordination, mid-flight `steer`s, inline object transclusions (`/view`, `/run`, `/diff`, `/transcript`, `/decision`), 6-stage line-tracking `CodeAnchor`s (`Exact` -> `Shifted` -> `Fuzzy` -> `Rebased` -> `Orphan`), `@navi` snapshot answers, and `@oracle` cross-family critiques are **all typed edges on the same `#channel > topic` timeline**, indexed by **one monotonic workspace sequence `ws.seq`** (storing `origin_seq` directly on every message so `sig cut @seq` is an $O(\log N)$ index read rather than an $O(\text{seq})$ full-log replay).
- The "Peer Bus" (`bus_api.rs`) is **not** a second messaging database: an agent `bus ask --to peer_b` is simply a `PostMessage` carrying `BusAddressed { to_principal_id, expects_reply: true, reply_to }` folded atomically in the same `WorkspaceEvent` transaction.
- A **Spec** (`Doc` in `#channel > topic`) progresses through a strict state machine: `Draft -> Critiqued (@oracle) -> Ratified (two-party Fact<Decided> producing PlanBinding { decidedFactId, planDocId, planRev, bodyBlake3, baseOid })`, gated by zero open `Dissent`s. Every multi-seat workflow (`Swarm.race`, `Swarm.map`) takes `PlanBinding` as a mandatory admission capability.

#### Collapsed Surface & Eliminated Tissue
- **CLI (`14 verbs -> 3`):**
  - `sig loom` (`post`, `ask`, `reply`, `narrow`, `move`, `resolve`, `fork`, `graft`, `anchor`, `cut`, `navi`) — folds `topic`, `reply`, `msg`, `inbox`, `board`, `bus`, `thread-fork`, `anchor-comment`, `cut`, `navi`.
  - `sig spec` (`upsert`, `revisions`, `critique`, `dissent`, `ratify`) — folds `doc-upsert`, `plan`, `dissent`.
  - `sig search <query>` — unified BM25 + trigram search across Loom, Specs, Runs, and Symbols.
- **UI:** `InboxSurface` (`Attention Set`) + `ThreadsSpecsSurface` (Zulip split-rail + `SpecDocumentPane` + `PlanAndSpikeCard` bound to `PlanBinding` + `CutScrubberBar`).
- **Dead Connective Tissue Deleted:** Retires `bus_messages`, `bus_board`, `message_revisions`, `message_moves`, `topic_redirects`, and `code_anchors` sidecars from `workspace_records`; unifies client/server Zulip narrow evaluation (`packages/sdk/src/narrow.ts` vs `discussions/narrow.rs`); eliminates `~1,150` LOC of parallel bus/overlay plumbing.

---

### Pillar II — `World`: Live Co-Habitation, `DefKey` Conditions & Semantic Merge Algebra

#### Scattered Fragments Today
- **8 CLI Entry Points:** `bus touch`, `bus publish-build`, `guard widen-scope`, `worktree-prep`, `merge-trees`, `analyze probe`, `analyze restart`, `pair`, plus `lab symbol-collisions` and `lab impact-cone`.
- **6 Overlapping Backend Subsystems:**
  1. Pessimistic glob locks: `sig-ledger/src/claims.rs` (`1,206` LOC product-DFA) + `sigd/src/scope_claims.rs` (`1,074` LOC) + `core_api/claims.rs` (`826` LOC).
  2. Ephemeral path touches: `bus_api.rs:733` (`bus_touches` 20-min TTL JSON record) + `sig-cli/src/live_touch.rs` (`855` LOC `refs/sig/live/<topic>`).
  3. Signature-drift Conditions & Restarts: `sig-analyze/src/live_probe/{mod, declarations, resolution, restarts, actuate}.rs` (`2,133` LOC).
  4. Floating Warth *Worlds*: `sigd/src/code_graph_api/image/{mod, worlds}.rs` (`888` LOC — `optimistic`/`typed`/`tested` watermarks, `RoaringBitmap` dependency joins, `world_obligations`).
  5. Keyed AST + Hunk Merge: `sig-vcs/src/conflict_algebra/{mod, keyed}.rs` (`1,506` LOC) + `merge_trees.rs` (`403` LOC) + `bare_host/patch.rs`.
  6. Duplicate client glob matchers: `apps/web/src/components/WorkGraphModels.ts:137-330` (`193` LOC) + `packages/sdk/src/demo-scope-collisions.ts` (`235` LOC).
- **Broken Causal Joins (Study 04 Seams 7–11):** `sig go` still acquires pessimistic file-glob leases up front; `bus touch` neither updates a `World` nor widens a scope; and `world_obligations` (`remaining_callers > 0`) **does not universally gate `MergeQueue` landing!**

#### The Unified Conceptual Model
**One 3-Tier Semantic Co-Habitation Protocol (`World` over Bare Git ODB).**
Instead of choosing between brittle file locks (which serialize swarms) and blind isolated branches (which explode at merge time), all concurrent editing runs over **one `World` state machine**:
1. **Shared Checkout (`sig pair` / CLI peers) vs. Isolated Lane (`refs/sig/worlds/<run_id>`):** Every active run publishes incremental tree checkpoints (`patch_gix_tree` $O(\text{depth} \cdot |\Delta|)$) or shared-tree `touch` intents into the workspace `World` observer, which continuously forward-percolates `trunk` advances via `RoaringBitmap` `touched_defs ∩ dep_defs`.
2. **Commutative `DefKey` Join (Zero Lock):** Edits to disjoint files, commutative `use`/`import` sets, or distinct `DefKey` bodies (`header_hash` unchanged) merge automatically via `conflict_algebra::keyed` with zero human intervention.
3. **Signature Drift -> Executable Restart & `WorldObligation` (Non-Blocking Debt):** Changing a public `DefKey`'s `header_hash` raises a Lisp-style `SignatureDrift` Condition offering three concrete Restarts (`MechanicalRenameCascade`, `CoexistWithForwardingAdapter`, `UpdateCallersChecklist`). Invoking an adapter/checklist commits a candidate tree and records a first-class **`WorldObligation(def_key, remaining_callers)` that blocks final `Land` until `remaining_callers == 0`** (discharged either by the author, a sprint consumer lane, or a peer World synergy join $W_A \bowtie W_B$!).
4. **Same-`DefKey` Body Overlap -> Verified Hunk Resolution (`ConflictTemplate`):** Only true intra-definition or unparseable conflicts surface in `MergeConflictResolver.tsx`, which reconstructs preserved clean regions + chosen hunks **and runs a mandatory pre-enqueue sandbox check** before updating the candidate ref. Exclusive `ScopeClaim` fences remain strictly for binary assets or explicit operator serialization.

#### Collapsed Surface & Eliminated Tissue
- **CLI (`8+ verbs -> 2`):**
  - `sig world` (`status`, `touch`, `claim`, `widen`, `probe`, `restart`, `merge-trees`) — folds `bus touch`, `guard widen-scope`, `worktree-prep`, `merge-trees`, `analyze probe`, `analyze restart`, `lab symbol-collisions`, `lab impact-cone`.
  - `sig pair` — live human+agent local working-tree pairing.
- **UI:** `TerritoryCodeMap` + `FloatingWorldsPanel` + `ConditionRestartCard` inside `Live Runs`, and `MergeConflictResolver` inside `Reviews`.
- **Dead Connective Tissue Deleted:** Deletes `WorkGraphModels.ts`'s 155-LOC duplicate glob engine (Study 01 #26), merges `bus_touches` + `world_obligations` + `fenced_claims` into typed `sig-store` tables, and wires `remaining_callers == 0` directly into `sig-store/src/store/merge_queue.rs` / `merge_api/landing.rs`.

---

### Pillar III — `Run` & `Swarm`: 4-Tier Harness Execution & Ratified `@sig/typeswarm` Choreography

#### Scattered Fragments Today
- **11 CLI Verbs:** `go`, `wrap`, `acp`, `watch`, `sprint`, `campaign`, `program` (`list`, `get`, `put`, `run`, `eval-policy`, `sync`), `view` (`ls`, `get`, `put`, `eval`), `steer`, `guard stop`, `preview`, `tunnel`.
- **5 Separate Harness-Launch Stacks:** `sig-cli/src/go.rs`, `sig-cli/src/wrap.rs`, `sig-cli/src/worker/exec_job.rs`, `sigd/src/step_runner/agent_turn.rs`, and `sigd/src/programs/agent.rs` alongside `sig-exec/src/harness_launch.rs`.
- **Split Rust/TS Workflow Engines (Study 02 §C):** `campaign_api.rs` (`801` LOC) and `sprint_api.rs` (`1,028` LOC) each maintain bespoke Rust task creation, compensation, round projection, and lease recovery around `.ts` programs (`builder-reviewer-loop.ts` and `workspace-sprint.ts`), while `PlanAndSpikeCard` launches `scout-fanout-arbiter.ts` through generic `/programs/{slug}/run`!

#### The Unified Conceptual Model
**One `Run` Primitive Across 4 Attach Tiers (`PassiveWatch` < `NativeMcp` < `LocalWrap` < `ManagedSandbox`), Composed Solely by Ratified `@sig/typeswarm` Programs.**
- **Single `HarnessLaunchSpec` Owner (`sig-exec/src/harness_launch.rs`):** Every local or hosted turn shares one launch contract: CoW checkout (`clone_dir_cow` + `CacheLeaseDir` donor target + `.sig/prepare`), Minute-0 task-biased `RepoMap`, caveated `SigCapV1`, Keygate UDS/loopback proxy, `EchoScrubber` seekable `.zst` frame streaming, live `Pico -> NanoUsd` token metering, and tool-boundary steer/answer delivery.
- **Sprints, Campaigns, Spikes & TDAG Are Just `@sig/typeswarm` topologies:**
  - `Swarm.turn` = single bounded agent turn
  - `Swarm.race` = multi-family spike tournament (`scout-fanout-arbiter.ts`)
  - `Swarm.map` = disjoint parallel sprint with `SignatureDrift` restart handling (`workspace-sprint.ts`)
  - `Swarm.sendback` = adversarial builder↔reviewer loop with `debiasedDiff` + `escalate` Traj-drop (`builder-reviewer-loop.ts`)
  All four run on **one** `PinnedInvocation` + `DurableStepJournal` + `run_leases.rs` 30s generation lease, parking with **$0 held reservation** on `AskHuman` and resuming reactively via a **durable event-log trigger cursor** (fixing Study 01 P0 #08 broadcast lag & P0 #11 multi-daemon startup clobber!).
- **Pure `@seq` Views (`MoldableView`):** `.sig/views/*.ts` are simply pure read-only (`SideEffectClass = 'read'`) programs over `(CodeMirror, TraceMirror)` rendered uniformly in Workspace panels, `ContextInspector` Miller columns, and inline `/view` thread cards.

#### Collapsed Surface & Eliminated Tissue
- **CLI (`11 verbs -> 3`):**
  - `sig go` (`--wrap`, `--acp`, `--task`, `--scope`) — interactive/editor/PTY agent entry.
  - `sig run` (`list`, `stream`, `steer`, `stop`, `preview`, `tunnel`, `spawn <program>`) — unified lifecycle & workflow invocation, replacing top-level `sprint`, `campaign`, `stream`, `steer`, `guard stop`, `preview`, `tunnel`.
  - `sig program` (`list`, `get`, `put`, `run`, `view`, `sync`) — ratified `.sig/programs/*.ts` and `.sig/views/*.ts` management.
- **UI:** Move `MultiModelCampaignCard` out of `SystemLabSurface` into `Live Runs` / `PlanAndSpikeCard` as a standard `@sig/typeswarm` preset; move `ProgramsStudioCard` into Repo/Workspace Automation settings.
- **Dead Connective Tissue Deleted:** Retires `~1,200` LOC of bespoke Rust orchestration in `campaign_api.rs` and `sprint_api.rs` (Study 02 Mechanism C) and consolidates 4 duplicate worktree/env launch builders onto `HarnessLaunchSpec`.

---

### Pillar IV — `Evidence` (`Check`): Unified Progressive Verification, Anti-Gaming Firewall & Differential Witness

#### Scattered Fragments Today (The 9-Noun Explosion!)
1. `sig analyze` (`quality_gate`, `semantic_cone`, `sql_privilege_pass`, `surface_pass`, `map`, `context`, `scip-dead`)
2. `sig analyze ladder` / `sigd/src/verify_ladder` (`L0` static + `rustfix`, `L1` polyglot cone + `LeanPool`, `L2` simulation)
3. `sig firewall` (`debiased-diff`, `erosion`) + `review_firewall_api.rs` (`1,359` LOC) + `escalate-conflict`
4. `sig witness` + `sigd/src/witness/proposal.rs` (`1,198` LOC) + `stdlib/proving-reviewer.ts` (`458` LOC)
5. `sig audition` + `sigd/src/witness/audition.rs` (`1,604` LOC incl. `sealed.rs`) + `stdlib/blinded-audition.ts` (`290` LOC)
6. `sig calibrate-gate` + `sig-exec/src/reflective_gate.rs` (`436` LOC) + `sigd/src/gate_api.rs` (`407` LOC)
7. `sig lab calibrate-rule --fix-commit` (`sig-cli/src/lab_cmd/calibrate_rule.rs`, `103` LOC)
8. `sig guard` (`pre-commit`, `preflight-enqueue`, `tattles`, `act-tattle`) + `$0` `diary_ledger_divergence` (`sig-cv/src/distill/divergence.rs`)
9. `sig lab preview-probe` (`Playwright` runtime DOM/console sensor) + `sig sim sweep`

#### Broken Causal Joins Today (Studies 01 & 04)
- **Calibrated gates are dead on the merge path (Study 04 UX 10b):** `GateCalibratorCard` + `gate_api.rs` persist MAC-signed `CalibratedGateRecord`s, **but neither `merge_api/train.rs` nor `merge-check-selector.ts` ever reads them!**
- **`Logic-Only` breaks rebase-clean patchset interdiffs (Study 04 Seam 16):** Switching `VirtualizedDiffViewer` to `👁 Logic-Only` queries direct `r1..r2` without the upstream-rebase filter, re-introducing unrelated upstream files into human review.
- **`proving-reviewer.ts` is disabled by default & auditions maintain a 1,604-LOC side-silo:** Candidates land without an $F \to P$ differential witness unless manually configured, while `audition.rs` duplicates witness execution with a sealed slot map.

#### The Unified Conceptual Model
**One Monotonic `CandidateEvidence` Ladder Over `(repo_id, base_oid, cand_oid)` + One Non-Vacuity Calibrator.**
All 9 nouns collapse onto **four rungs of one `EvidenceEnvelope`** plus **one meta-calibration verb**:

| Rung | Mechanism (Single Canonical Owner) | Question Answered | Cost / Latency |
|---|---|---|---|
| **L0 · Firewall & Structural Gate** | `sig-analyze` (`debiased_diff` composed with virtual-rebase mask, `erosion`, `quality_gate`, `sql_privilege_pass`, `surface_pass`, `lean_vacuity`) + `sig-cv::divergence` + `guard pre-commit` | *What executable logic actually changed (stripped of prose spin), did complexity/twins/privileges erode, and did the agent lie about running tests?* | `$0` · `<250ms` |
| **L1 · Scoped Toolchain & UI Sensor** | `verify_ladder` (`merge-check-selector.ts` + `TraceIr` 4-gate syscall cache + `CacheLeaseDir` + `LeanPool` + `PreviewProbe` Chromium sensor + ratified `CalibratedGateRecord`s) | *Do affected compilers, linters (`knip`/`clippy`), proofs, unit cones, and rendered DOM pass in an attested sandbox?* | `$0` LLM · `1–30s` |
| **L2 · Differential Witness (`Base × Cand`)** | Unified `WitnessEngine` (`proposal.rs` + `proving-reviewer.ts`; `blinded-audition.ts` is simply an $N$-model blinded `Swarm.race` over `WitnessEngine` with server-sealed slot IDs!) | *Does a synthesized probe fail on `base_oid` (`RED`) and pass on `cand_oid` (`GREEN`) under locked `test_def_blake3`?* | `<$0.15` · `15–60s` |
| **L3 · Composed Train & Multiverse** | `sig-vcs::MergeTrain` speculative prefix composition (`O(log K)` bisection) + `sig-sim` `ChoiceTape` sweep | *Does this candidate compose cleanly with concurrent queue entries and survive deterministic fault injection?* | `$0` LLM · `5–90s` |
| **Meta · `calibrate`** | Unified `GateCalibrator` (`Gold=PASS × {MutantDirs ∪ ParentCommit}=FAIL`) **wired directly into `merge-check-selector`!** | *Does this new lint/test gate actually kill historical bugs/mutants without failing on gold?* | `$0` LLM · `5–30s` |

#### Collapsed Surface & Eliminated Tissue
- **CLI (`9+ verbs -> 2`):**
  - `sig check` (`run [L0..L3]`, `pre-commit`, `diff`, `erosion`, `witness`, `audition`, `preview-probe`, `calibrate`) — folds `firewall`, `witness`, `audition`, `calibrate-gate`, `lab calibrate-rule`, `lab preview-probe`, `analyze ladder`, and `guard {pre-commit, preflight-enqueue, tattles}`.
  - `sig graph` (`map`, `context`, `dead`, `blame`) — code navigation & dead-export graph queries (`G_S \setminus G_D`), unifying hosted `code_graph_api` onto persistent package-tree-keyed SCIP (`Study 04 Seam 1`).
- **UI:** One unified **`ReviewWorkbench`** in `Reviews` (combining `VirtualizedDiffViewer` where `Logic-Only` *composes* with rebase-clean interdiff, `CodeAuditPanel`, `SynthesizedProbePanel`, `SignalTriage`, and `DissentControls`), deleting the standalone `MultiverseWitnessCard` (`1,336` LOC) and `GateCalibratorCard` (`386` LOC) studio detours from daily review!

---

### Pillar V — `Custody` (`Merge`): Canonical Patchsets, Hardware-Bound Two-Party Release & Portable Cuts

#### Scattered Fragments Today
- **15 CLI Verbs:** `init`, `login`, `join`, `invite`, `token`, `repo-add`, `repo-import`, `merge-enqueue` (`enqueue-merge`), `approve`, `merge-train`, `land`, `repo-publish`, `outbox`, `bundle`, `export`, `import`, plus `guard {permissions, me-permissions, receipts, signing-key}`.
- **Triplicate Enqueue Custody Code (Study 02 §A):** `core_api/commands.rs` (`291` LOC), `mcp_http/merge_tools.rs`, and `programs/host_impl.rs` (`1,084` LOC) independently clone `release_gate`, fold `MergeUpserted`, stage JSON into `workspace_records`, and observe enqueue.
- **Patchset Split-Brain (Study 04 Seams 15, 16, 18, 21):** `repo_api/patchsets.rs` (`126` LOC) exists alongside client-grouped `patchset-model.ts` (`browser localStorage` reviewed marks), `PasskeyReview.tsx` binds WebAuthn discharges, and `.sigbundle` offline open in HQ (`CutScrubberBar` while disconnected) is unwired.

#### The Unified Conceptual Model
**One Cryptographic Custody Chain (`WorkspaceKernel::execute` -> `PatchsetSeries r1..rN` -> `SigDischargeV1` -> `MergeTrain` -> `BareHost CAS` -> `IrreversibleOutbox` -> `.sigbundle`).**
- **Single `WorkspaceKernel` Authority (Study 02 Mechanism A):** Every surface (REST, hosted/stdio MCP, QuickJS `ProgramHost`, CLI) enters through typed `KernelOp`s (`EnqueueMerge`, `ApproveMerge`, `LandMerge`, `ProposePublication`) checking `VerifiedAuthority` (session vs. attenuated `SigCapV1` vs. pinned closure vs. human WebAuthn `SigDischargeV1`). Agents structurally lack `ApproveMerge` / `RatifyPlan` / `Declassify` operations.
- **Server-Authoritative `PatchsetSeries`:** Each `entry_id` owns an append-only revision table `r1..rN` `(rev_no, base_oid, cand_oid, tree_oid, debiased_blake3, test_def_blake3)` + server-computed virtual 3-way rebase interdiff + portable per-principal reviewed-blob marks.
- **CONWIP + Two-Party + Obligation Gate:** Queue admission enforces transactional `CONWIP` backpressure; `Land` requires (1) non-proposer human `ApproveMerge` bound to `rN`'s exact WebAuthn preimage, (2) zero open `Dissent`, (3) zero open `WorldObligation` (`remaining_callers == 0`), (4) `test_def_blake3` match (or explicit owner ratification), and (5) `Observed` `MergeTrain` green receipt on the composed target tip.
- **Portable Offline Truth (`.sigbundle`):** Exporting a `.sigbundle` captures contiguous signed `WorkspaceEvent`s, verified CAS blobs, publication nullifiers (demoted inert on restore), and `SIG-V2-MERGE-RECEIPT-V2` Ed25519 signatures — and **mounts directly in browser HQ via `packages/sdk/src/effect/bundle-layer.ts`** so anyone can scrub `@seq` cuts offline with zero server!

#### Collapsed Surface & Eliminated Tissue
- **CLI (`15 verbs -> 4`):**
  - `sig auth` (`init`, `login`, `join`, `invite`, `token`, `permissions`, `signing-key`)
  - `sig repo` (`add`, `import`)
  - `sig merge` (`enqueue`, `patchsets`, `approve`, `train`, `land`, `publish`, `outbox`)
  - `sig bundle` (`export`, `import`, `verify`) — deletes duplicate top-level `sig export` and `sig import`!
- **Dead Connective Tissue Deleted:** Deletes 2 of the 3 `EnqueueMerge` implementations (`~-650` LOC), retires `release_gate` whole-collection JSON blobs into generation-checked SQL rows, and bridges `ArchiveOpen.tsx` + `bundle-layer.ts` into `CutScrubberBar` (`+120` LOC to close Seam 21).

---

### Summary of Tier 1 CLI Collapse (`69` Top-Level `SubCmd`s $\to$ `14` Core + `3` Tier-2 Namespaces)

*(All legacy top-level spellings remain parseable via `#[command(hide = true)]` aliases for 100% script backward compatibility while cutting visible cognitive load by 75%.)*

| Pillar | Canonical Verbs (`sig --help`) | Absorbed Top-Level Verbs (Hidden Aliases) |
|---|---|---|
| **Bootstrap & Auth** | `init`, `auth`, `repo` | `login`, `join`, `invite`, `token`, `repo-add`, `repo-import`, `mcp`, `mcp-config`, `hook` |
| **I. Loom** | `loom`, `spec`, `search` | `topic`, `reply`, `msg`, `inbox`, `board`, `bus`, `thread-fork`, `anchor-comment`, `doc-upsert`, `plan`, `dissent`, `navi`, `cut`, `events`, `blob`, `status` |
| **II. World** | `world`, `pair` | `worktree-prep`, `merge-trees` (+ `bus touch`, `guard widen-scope`, `analyze {probe,restart}`) |
| **III. Run & Swarm** | `go`, `run`, `program` | `wrap`, `acp`, `sprint`, `campaign`, `steer`, `view`, `preview`, `tunnel` (+ `guard stop`) |
| **IV. Evidence** | `check`, `graph` | `analyze`, `firewall`, `witness`, `audition`, `calibrate-gate`, `guard`, `lab` |
| **V. Custody** | `merge`, `bundle` | `merge-enqueue`, `approve`, `merge-train`, `land`, `repo-publish`, `outbox`, `export`, `import` |
| **Tier 2 Modules** | `session`, `fleet`, `sim` | `watch`, `import-session`, `turns`, `stream`, `veteran`, `handoff`, `doctor`, `worker`, `keygate`, `facet` |

---

## 2. Tier 2 — Latent Capabilities That Can *BECOME* Coherent Intent / Distinct Product Offerings

Right now, four large capability clusters sit half-wired inside `sig-v2`. Dismissing them as "enterprise bloat" or "research creep" would throw away `sig-v2`'s deepest long-term moats; pretending they are finished Tier 1 features today violates the `seL4` bar. **Each cluster is actually a distinct Tier 2 product horizon** waiting for (1) **2–4 missing load-bearing invariants** and (2) **a clean crate/feature boundary** so Tier 1 stays lean and rock-solid.

---

### Horizon 2A — Capability-Metered Compute & Keygate Commons (`sig-commons` / "Team Fleet & Inference Broker")

#### Scattered Organs Gesturing Toward One Offering (`~16,950` LOC today)
- **Vault & Streaming Proxy:** `crates/sig-exec/src/gateway/{mod, proxy, metering, sse, pool, sigv4, bedrock, egress}.rs` (`5,950` LOC) + `vault.rs` (`716` LOC) + `crates/sigd/src/keygate_pool_api.rs` (`231` LOC) + `publish_keygate_api/{keygate_providers, bedrock_provider, run_grants}.rs` (`851` LOC).
- **Peer Workstation & Build-Box Sharing:** `crates/sig-cli/src/worker/{mod, enroll, exec_job, poll_loop, host_health, share, sandbox, git_sync}.rs` (`3,230` LOC — `sig worker --share-compute --share-keys --share-oauth-file`) + `crates/sigd/src/mesh_analyze_api/{mod, workers, jobs, signing}.rs` (`1,819` LOC).
- **Elastic Cloud Burst:** `crates/sigd/src/cloud_dispatch/{mod, lifecycle, providers, runner}.rs` (`2,684` LOC — pinned E2B Firecracker templates + `WorkerQueue` fallback + `CostObserver`).
- **Zero-Float Double-Entry Ledger & Prepaid Top-Up:** `crates/sig-ledger/src/unified/{mod, holds, settlement}.rs` (`1,578` LOC) + `crates/sigd/src/pricing.rs` (`891` LOC) + `crates/sigd/src/stripe_billing/{mod, checkout, webhooks, portal}.rs` (`1,816` LOC).

#### What Coherent Product Offering This Becomes
**A Zero-Custody Team Compute & Inference Commons** (surpassing LiteLLM/Portkey + Buildkite Agents + Modal/E2B glue):
- Every lab and engineering team has stranded heterogeneous capacity: idle Apple Silicon laptops (`MacSeatbelt`), owned Linux build servers (`LinuxBwrap` + `TraceIr` + `CacheLeaseDir`), pooled Anthropic/OpenAI/Z.AI API keys, OAuth Pro/Max subscriptions with refresh tokens, AWS Bedrock IAM credentials (`SigV4`), and burst Firecracker cloud sandboxes (`E2B`), funded by BYOK or prepaid Stripe team credits.
- **One Unifying Promise:** Contributors run `sig fleet share --compute --keys`; raw keys are ChaCha20-Poly1305 sealed in the vault and **never enter any agent environment or laptop disk** (`EchoScrubber` strips 13 encodings across chunk boundaries); every local agent, remote mesh worker, and E2B microVM receives **only an attenuated `SigCapV1` capability token**; and **both compute-seconds (`nd/s`) and LLM prompt/cache/output tokens (`Pico -> NanoUsd`) settle into one conservation-checked double-entry ledger** (`cash` vs. `notional_api_equiv` vs. `unknown_liability_nd`).

#### Missing Load-Bearing Invariants Required to Make It Real
1. **Multi-Replica Shared Pool & Hold State (Eliminating Local-Disk Split-Brain):** Today `keygate_pool_api.rs:74-78` saves pooled slots to local files (`keygate/vault.bin` + `pools.bin`), `gateway/mod.rs:252` keeps audit entries in a per-process ring buffer, and `cloud_dispatch.rs:190` tracks live holds in a process-static `OnceLock<DashMap>`. On multi-replica PG19 `sigd`, replica B cannot route over credentials pooled on replica A or observe replica A's in-flight SSE holds! **Fix:** Move KMS/master-key-wrapped credential envelopes, slot health/429-cooldown leases, and active `UnifiedHold` reservations into typed PG19/SQLite tables with lease-fenced heartbeats.
2. **Sub-500ms Human-Return Preemption on Shared Workstations:** `worker/host_health.rs:227` checks macOS `IOHIDSystem` `HIDIdleTime` and battery **only before polling a job** — once a 5-minute Rust compile starts, returning to the keyboard leaves the laptop sluggish! **Fix:** Background `host_health` monitor during active job execution that issues `SIGSTOP` / Linux `cgroup.freeze` within `500ms` of human input or thermal pressure, releasing or checkpoint-yielding the mesh lease (`RequeuedPreempted`) cleanly.
3. **Wire-Lossless `NanoUsd` Across JS/JSON (Study 01 P0 #10):** `packages/sdk/src/types/core.ts` types `NanoUsd` as JS `number`, silently losing 1-nanodollar precision above `2^53 - 1` (`$9,007,199.25`). **Fix:** Serialize wire money as exact decimal strings (accepting safe historical integers on read) and aggregate in `bigint` across `@superintelligent/sdk`.
4. **Contributor Fair-Share & Upstream Rate-Limit Attribution:** Record per-slot token/dollar attribution (`contributed_by`, `429` retry-after backoff windows, OAuth refresh rotation receipts) so cofounders/teams see exact pool utilization and contributor balances without ever exposing raw tokens.

#### Clean Modularization & Staging Boundary
- Extract **`crates/sig-commons`** (enabled via Cargo feature `commons` on `sigd` and `sig fleet` on `sig-cli`), moving `cloud_dispatch`, `stripe_billing`, `keygate_pool_api`, and `mesh_analyze_api/{workers, jobs}` behind a narrow `ExecutionBroker` + `MeteredGateway` trait.
- **Tier 1 Core (`default`)** keeps single-node BYOK `CapabilityGateway` + `LocalWrap`/`LinuxBwrap` sandbox + `NanoUsd` run caps with **zero** Stripe, E2B, or multi-machine pool setup required at minute 0.

---

### Horizon 2B — Cybernetic Memory, Trajectory Provenance & Veteran Continuity (`sig-cv` / "Institutional Cortex")

#### Scattered Organs Gesturing Toward One Offering (`~20,900` LOC today)
- **Core Crate:** `crates/sig-cv/src/` (`16,996` LOC — `turns.rs`, `time_travel.rs`, `obs_mask.rs`, `obs_trim.rs`, `distill.rs`, `distill/divergence.rs`, `assumptions.rs`, `blame.rs`, `transcript_pack.rs`, `ingest/{mod, parsers, redact, sqlite}.rs`, `veteran/{mod, packs, briefs, compaction, dyadic}.rs`).
- **Daemon & CLI Silos:** `sigd/src/veteran_api/*` (`3,093` LOC), `sigd/src/handoff_api.rs` (`834` LOC), `sigd/src/stream_api/{capsules, continuation, differential, fork}.rs` (`2,689` LOC), `sig-cli/src/session/*` (`2,098` LOC), `sig-cli/src/doctor_cmd.rs` (`761` LOC), `veteran-domain-steward.ts` (`496` LOC).
- **7 Overlapping CLI Verbs:** `watch`, `import-session`, `turns`, `stream`, `session`, `veteran`, `handoff`, `doctor`.

#### What Coherent Product Offering This Becomes
**An Active, Self-Invalidating Institutional Cortex for Agentic Teams** (a generational leap beyond static Git-trailer tools like Entire.io or vector-RAG memory):
- **Ingests any harness** (`Claude Code`, `Codex`, `Antigravity` SQLite/JSONL, `sig wrap` PTY) with `Origin::Import` isolation (never misfiring live triggers on historical imports).
- **Compacts without lobotomizing or breaking prompt caches:** Frozen-stride `obs_mask` + structural JSON `obs_trim` (`245 KiB -> 15 KiB`) + Dabirsiaghi 4-gram extrusion firewall + `[WITHDRAWN]` hypothesis tombstones so retracted dead-ends never resurrect after compaction.
- **Truth-maintained domain memory (`ATMS` + `$0` Divergence):** Every distilled claim carries `AssumptionAtom`s (`BlobAt`, `SymbolSigAt`, `SessionAt`, `TaskSeqAt`) that **automatically retract in `$0`** when code moves; `divergence.rs` catches agents claiming `"all tests pass"` without a matching `Observed` receipt at `$0` LLM cost.
- **Closed-loop human-to-agent pedagogy:** `dyadic.rs` mines `(Mistake -> Human Steer -> Verified Pivot)` bricks into symbol-scoped hook whispers, while `sig doctor` measures **5-turn uptake** and auto-mutes whispers agents ignore!
- **First-class `[WS-XRAY]` Transclusion &Trajectory Blame:** Curate, `splice`, `fold` (DAG-deduplicating shared ancestor turns!), embed inline `TranscriptPackV1` cards in threads, fork counterfactually from Turn $k$, and run `sig blame <file>:<line>` to see the exact commit, run, human steer, and rejected hypotheses behind every line of code.

#### Missing Load-Bearing Invariants Required to Make It Real
1. **Default Continuation Execution on Handoff (Eliminating `ChildDispatch::NotConfigured`):** `handoff_api.rs:631` records `RunHandoffRecorded` and `ContextPack`, then strands the child run unless an external dispatcher was wired (Study 04 Seam 18 / `02:35`). **Fix:** Wire `handoff_api` directly to `HarnessLaunchSpec` / `ProgramHost` so `spawn_child_run: true` launches the `peer` / `escalate` (Traj-drop) / `downshift` child run and awaits its first checkpoint witness.
2. **Live ATMS Retraction Wired Into Run Readiness & Merge Gates:** Today `assumptions.rs` computes staleness on read, **but `readiness.rs` and `merge_api/train.rs` do not block a run or merge candidate whose supporting `AssumptionAtom`s or `PlanBinding` were invalidated by a concurrent `trunk` advance!** Connecting ATMS invalidation to `readiness` closes the cybernetic loop.
3. **Unbounded Incremental `turn_index` & Block-Hash Move Blame:** Remove `stream_api.rs:336`'s `256 MiB` prefix re-read ceiling (Study 01 #23) by persisting byte-offset turn cursors + bounded LRU cache, and add AST declaration-body BLAKE3 indexing so `sig blame` tracks provenance cleanly across `<1,600` LOC file splits.
4. **Explicit Native-Cache vs. Adopted-Markdown Fidelity Badge:** Never conflate native harness session continuation (`claude --resume` preserving KV cache) with cross-harness `TranscriptPackV1` markdown adoption (`ContinuationFidelity::NativeSession | AdoptedMarkdown`).

#### Clean Modularization & Staging Boundary
- Keep **`crates/sig-cv`** pure and standalone-capable; collapse all 7 CLI session/veteran/stream verbs into **`sig session`** (`watch`, `import`, `turns`, `stream`, `pack`, `splice`, `fold`, `adopt`, `handoff`, `obligations`, `doctor`) + **`sig graph blame`**.
- Unify `RunHandoffPanel.tsx`, `VeteranContinuityCard.tsx`, and `TurnTimeTravelPanel.tsx` into one **Trajectory & Continuity Inspector** attached directly to every `Run` and `[WS-XRAY]` pill (removing the separate `veterans` tab from `SystemLabSurface`).
- **Standalone Wedge:** A team can adopt `sig session` + `sig mcp` in 60 seconds on top of existing GitHub repos *before* migrating CI or bare Git custody!

---

### Horizon 2C — High-Assurance Multi-Human Governance & `CaMeL`-Quarantined Ecosystem Facets (`sig-facet` / "Regulated Co-Steer & Protocol Bridge")

#### Scattered Organs Gesturing Toward One Offering (`~16,800` LOC today)
- **Chat & Appservice Bridges:** `crates/sig-facet/src/{zulip/*, zulip_outbound, matrix, notify, chat_inbound}.rs` (`5,971` LOC) + `crates/sigd/src/facets_api/*` (`1,386` LOC) + `discussions/bridges.rs` (`801` LOC).
- **Forge Bridges:** `crates/sigd/src/forge/{mod, deliveries, github, github/pull_requests, linear, linear_policy, linear_session}.rs` (`5,453` LOC) + `identity_api/linear_oauth.rs` (`844` LOC).
- **Hardware Custody & Offline Prover:** `crates/sigd/src/identity_api/{webauthn, account_security/*}.rs` (`2,443` LOC) + `packages/prover/src/{custody, ed25519}.ts` (`1,044` LOC).

#### What Coherent Product Offering This Becomes
**CaMeL-Quarantined Ecosystem Facets + Hardware-Attested Two-Party Engineering Governance** (built for security-critical startups, OSS maintainers facing untrusted PRs/issues, and SOC2/regulated engineering orgs):
- **Meet every human where they already live:** Zulip (`zulip-terminal` `/api/v1`), Matrix (`Tuwunel` AS), Slack, Discord, GitHub PRs/Issues, and Linear Agent Sessions act as **bi-directional protocol facets** over the single SIG Loom & Merge Train.
- **Defeat the Prompt-Injection Lethal Trifecta (`CaMeL` Quarantine):** Every external issue, PR comment, or bridged chat message enters under a `quarantined:<provider>:<id>` principal (`$0` compute cap, `untrusted_external_taint = true`). Reading quarantined data inside `.ts` workflows taints the execution context, **physically forbidding secret-bearing, write, or external-egress effects until an authorized human executes an explicit `Declassify` / `Approve` transition!**
- **Hardware-Attested Non-Proposer Custody:** WebAuthn passkeys (`review_actions.rs`) sign the exact canonical `(action, entry_id, cand_oid, test_def_blake3)` preimage, minting single-use `SigDischargeV1` tokens and offline-verifiable `SIG-V2-MERGE-RECEIPT-V2` bundles (`@superintelligent/prover`).

#### Missing Load-Bearing Invariants Required to Make It Real
1. **Transactional Outbox Reservation Before Remote Send & Atomic Facet Cursors (Study 01 P0 #03, #04, #05):** `zulip_outbound.rs:127` and `notify.rs` currently fire external HTTP requests *before* persisting durable reservations, `FacetCursor` read-modify-writes can move backwards under concurrency, and a failed `message_revisions` read causes Zulip to serve **retracted message text**! **Fix:** Route all outbound chat/forge deliveries through `IrreversibleOutbox` (`reserve frozen payload + idempotency key -> send -> bind remote message ID -> suppress inbound echo`), advance `(acked_seq, state_json)` atomically inside `update_workspace_record`, and fail closed when revision/retraction overlays cannot be decoded.
2. **Exact Versioned Preimage Reporting in `@superintelligent/prover` (Study 01 P0 #06 & #29):** Return *only* the 15 V1-attested fields when verifying a legacy V1 receipt (never claiming unsigned V2 fields were signed!) and replace `matches_expected_workspace_key: true` on `expectedPkHex == null` with an explicit `'unpinned' | 'matched' | 'mismatched'` tri-state.
3. **1-Click GitHub App Manifest & Threaded Bi-Directional Reply Correlation:** Complete GitHub App manifest registration flow and bind remote `(channel, thread_ts / issue_number / pr_review_id)` bi-directionally so replying in Slack/Discord/GitHub lands on the exact SIG code anchor or Loom topic once.

#### Clean Modularization & Staging Boundary
- Consolidate `sigd/src/forge/*` + `sigd/src/discussions/bridges.rs` + `sigd/src/facets_api/*` into **`crates/sig-facet`** (gated by Cargo feature `facets`), leaving `sigd` with only generic `IrreversibleOutbox` + `CaMeL` taint enforcement in `ProgramHost`. All triage/routing policy lives in ratified `.ts` stdlib programs.

---

### Horizon 2D — Deterministic Multiverse Simulation, Polyglot Proof Pool & Static Swarm Verification (`sig-sim` + `LeanPool` + `TypeSwarm` / "Software Assurance Foundry")

#### Scattered Organs Gesturing Toward One Offering (`~14,500` LOC today)
- **Deterministic Simulation & Bijection:** `crates/sig-sim/src/{seed, tape, runner, bisect, assertions, faults, elle, suites, fold_bijection/*}.rs` (`7,348` LOC) + `packages/sim/src/{universe, fold-bijection}.ts` (`3,343` LOC) + `sigd/src/witness/sweep.rs` (`1,049` LOC).
- **Incremental Lean 4 Server & Repair:** `crates/sigd/src/verify_ladder/{lean_pool.rs, lean_pool/protocol.rs, workspace/lean_repair.rs}` (`906` LOC) + `sig-analyze/src/lang_adapters/lean_vacuity.rs` (`246` LOC).
- **Static Workflow Verification:** `packages/sdk/src/{typeswarm, typeswarm-handles, typeswarm-host, typeswarm-env-dts, effect/typeswarm-effect}.ts` (`2,411` LOC).

#### What Coherent Product Offering This Becomes
**An Embedded Antithesis + Formal Proof + Verified-Workflow Foundry** for high-consequence software (financial ledgers, consensus/storage engines, security kernels, verified Rust/TS/Python/Lean stacks):
- **Multiverse DST (`sig sim`):** Explores thousands of seeded fault-injected schedules (`ChoiceTape`), shrinks counterexamples via $O(\log N)$ bisection, detects `Elle` serializability anomalies, and proves **Cross-Language State-Machine Bijection** (`Rust SQLite == PG19 == TypeScript SDK` fold equivalence).
- **Sub-Second Proof Loop (`LeanPool`):** Keeps `blake3(imports)`-keyed `lean --server` processes warm inside `LinuxBwrap`/`MacSeatbelt`, blocks vacuous `sorry`/`axiom`/`native_decide`/`P -> P` theorems in `<5ms`, and runs bounded `R = 1` compiler-guided tactic micro-repair.
- **Verified-by-Construction Swarms (`@sig/typeswarm`):** Proves `worstCase(swarm) <= budget`, parallel width bounds, and `SideEffectClass` ceilings statically at `Swarm.define` time, keyed by prompt-invariant `skeletonHash`.

#### Missing Load-Bearing Invariants Required to Make It Real
1. **Eliminate Proxy Metrics, Wall-Clock Leaks & Incomplete Bijection Rows (Study 01 #15, #16, #30, #33):**
   - `witness/sweep.rs:804-820` currently substitutes `universes` for `causal_edges_covered` on external repo sweeps; `transport.ts:484` floored edges at `4`. Report *measured* state/branch edges only (`None` when uninstrumented).
   - Thread `SimClock` through every command reducer (`packages/sdk/src/demo-commands.ts` / offline kernel) so `Date.now()` never leaks into simulated leases.
   - Generate `fold_bijection` canonical row comparators directly from `sig-schema` table definitions (fixing the omitted `scope_globs` column on `CanonicalTask`!) and decouple scan-order perturbation from `set_ephemeral_no_sync` so search-index durability faults are actually tested!
2. **True Copy-on-Write `SimSqlite` Page Snapshots & General `Elle` Histories:** Replace `faults.rs:165`'s full SQLite online-backup copy with CoW page-table snapshots over `sqlite3_serialize` ($O(\text{dirty pages})$ per forked universe) and extend `elle.rs` from `list-append` to general rw-register + predicate dependency graphs.
3. **Host-Enforced Declarative `TypeSwarm` Mode (Closing Imperative Escape Hatches):** Today `Swarm.define` checks the combinator AST, **but an installed `.ts` file can still invoke raw `ctx.spawnAgent` outside `Swarm.run`!** Add strict `SwarmModule` enforcement in `sig-programs` where a declarative swarm export locks `SigdProgramHost` to *only* the step keys, effect classes, and per-node `NanoUsd` slices authorized by its verified `skeletonHash`.
4. **Workspace-Resident Content-Addressed `LeanPool`:** Promote `LeanPool` from a per-checkout local `VecDeque` (`lean_pool.rs:114`) to a daemon-managed, sandbox-jailed pool keyed by `(repo_id, lake_lock_blake3, import_header_blake3)` so interactive proof turns hit warm elaborated imports in `<200ms`.

#### Clean Modularization & Staging Boundary
- Keep `crates/sig-sim` + `packages/sim` + extracted `crates/sig-lean` behind a clean `AssuranceProvider` trait (Cargo features `sim-foundry`, `lean-prover`), keeping default Tier 1 builds lightweight while offering a turnkey Formal & DST Foundry for systems teams.

---

## 3. Tier 3 — Genuine Noise, Duplicate Shims & Contradictory Leftovers Worth Cutting Cleanly

Applying the `seL4` / *Naming IS Faking* razor: **every item below serves neither Tier 1's 5 Pillars nor Tier 2's 4 Product Horizons.** Cutting or extracting them eliminates split-brain bugs, shrinks compile/bundle times, and restores a 1-to-1 correspondence between nouns in the code and truths in reality.

| # | Concrete Leftover / Contradiction | Exact Paths in `/Users/ember/sig/sig-v2` | Net `-LOC` Cut / Extracted | Why It Hurts & Exact Disposition |
|---|---|---|---:|---|
| **1** | **v1 "Minions" Persona, Pixel-Art Matrices & Duplicate Public Pages Inside `apps/web`** | `apps/web/src/site-home/{MinionsPage.tsx (600), minion-sprite.tsx (96), CofounderPage.tsx (161), FleetRuntimePage.tsx (182)}`, `apps/web/src/site-home/home/{MinionWorld.tsx (941), ScopedWorkPixel.tsx (202), pixel/* (1,793)}` | **`-3,975` LOC** deleted (and remaining **`~36.7K` LOC** of `site-home` + `site-research` split out of `apps/web` HQ into `apps/site`) | `@minion` does not exist in `sig-v2` (`PrincipalKind::AgentOffice` + `Run`); pixel-art arrays and v1 marketing CSS (`site.css` fighting `theme.css`) bloat the HQ frontend by `40%`. Split marketing/essays into `apps/site` and delete the v1 Minion persona layer. |
| **2** | **Two Competing Public Queueing/GPU Calculators Inside the Product Web App** | `apps/web/src/site-research/calculator/{FleetCalculator.tsx (417), LineChart.tsx (291), templates.ts (223)}` + `apps/web/src/public-calculator/{hardware.ts (1,035), fleet-types.ts (77)}` vs. `site-home/ScalingCalculator.tsx (883)` + `public-calculator/model.ts (835)` | **`-2,043` LOC** deleted (`-3,773` LOC moved out of `apps/web`) | Two separate calculators (one v1 GPU/VRAM estimator up to `8B` agents, one Hopp-Spearman queueing model) live inside the product app bundle tree. Delete the v1 GPU calculator; move `ScalingCalculator` to `apps/site`. |
| **3** | **Shadow-Server Fakery in `DemoEngine` (`SHA-1` Comment-Splicing Steers, Regex `live-image.ts`, Fake Green Ladder)** | `packages/sdk/src/demo-engine.ts` (`552` — esp. `materializeSteerPatch` `:133-189`), `packages/sdk/src/demo-engine/{live-image.ts (596), query-handlers.ts (385), seed-fixtures.ts (477)}`, `packages/sdk/src/demo-commands.ts` (`528`), `packages/sdk/src/effect/{demo-routes.ts (214), demo-service.ts (220), demo-layer.ts (62), transport.ts:325-541}` | **`-2,850` to `-3,380` LOC** | Source of **7 P1 truthfulness bugs** in Study 01 (`#13–#18, #38`): fabricates `SHA-1` commits by splicing comments, mints fake `verified_sandbox` `Observed` facts, returns `verified_green` on missing repos, and maintains a divergent regex clone of Rust `live_probe`. Replace with genuine signed `.sigbundle` replay (`bundle-replay.ts` + `bundle-layer.ts`), simultaneously closing **Seam 21** (offline HQ scrubber)! |
| **4** | **Duplicate Top-Level CLI Forwarding Shims, Copy-Pasted `LabCmd` Structs & Misplaced `guard` Barnacles** | `crates/sig-cli/src/main.rs` (`SubCmd::{Export, Import, Msg, Inbox, Board, Watch, Audition, Witness, Sim, CalibrateGate, Campaign, Turns, Stream, Veteran}`), `crates/sig-cli/src/cli_dispatch.rs:579-614, 762-785, 1350-1362`, `crates/sig-cli/src/lab_cmd.rs:45-131, 244-311`, `crates/sig-cli/src/guard_cmd.rs:50-115` | **`-1,450` LOC** | `export`/`import` are 100% duplicates of `bundle {export, import}`; 10 commands are defined twice on `SubCmd` and `LabCmd` (with copy-pasted Clap arg structs for `Turns`, `Stream`, `CalibrateGate`, and `SessionCmd` -> `VeteranCmd`); `guard` hides `stop`, `widen-scope`, `permissions`, `receipts`, `tattles`, and `signing-key`. Collapse to the 14+3 canonical verbs with hidden aliases. |
| **5** | **Verbatim Cloned Glob & Custody Verifier Implementations** | `apps/web/src/components/WorkGraphModels.ts:137-330` (70-line clone of `packages/sdk/src/demo-scope-collisions.ts:12-186`) + `packages/prover/src/custody.ts:248-457` (71-line sync/async clone) + `crates/sigd/src/{core_api.rs:395, review_firewall_api.rs:770, discussions/mod.rs:661}` (43-line `AppState` test clones) | **`-360` LOC** | Causes board-vs-host collision disagreement (`null`-repo wildcard bug, Study 01 #26) and unpinned-key `true` bug (`#29`). Delete clones; import single owner. |
| **6** | **Provenance-Inventing View Starters, Toy Template & Overlapping 30-Line Event Stewards** | `apps/web/src/components/MoldableViewRenderer.tsx:25-46` (`STARTER_TEMPLATES`), `crates/sig-programs/templates/custom-triage-bot.ts` (`15`), `crates/sig-programs/stdlib/{pr-coach.ts (24), ci-bisect.ts (40), flaky-quarantine.ts (40)}` | **`-160` LOC** (plus `18 -> 14` cleaner built-in programs) | `MoldableViewRenderer` starter views invent `"seq"` lineage edges between unrelated array items and fake `src/lib.rs` spans (Study 01 #36); `custom-triage-bot.ts` is a 15-line toy; `pr-coach.ts` races `webhook-issue-triage.ts` on `forge_event_received` (fold into `webhook-issue-triage.ts`); `ci-bisect.ts` + `flaky-quarantine.ts` are two 25-line rules of one Merge Train Steward. |
| **7** | **Legacy `.json`-File Startup Migration Shims, PG Inline Doc Fallback & Unscoped Token Scan** | `crates/sigd/src/main.rs:1195-1199` (`migrate_legacy_campaigns`, `migrate_legacy_witnesses_and_auditions`, `migrate_legacy_publications`, `migrate_legacy_mesh`, `McpHub::open_and_migrate`), `crates/sig-store/src/cas.rs:315-371` (`legacy_doc_body`), `crates/sig-store/src/store/membership.rs:808-854` ($O(W)$ unscoped token scan) | **`-480` LOC** | Pre-SQLite loose `.json` file migrations and PG-only inline event-JSON blob fallbacks create backend divergence (Study 01 #27, #28) for pre-v2 dev directories that no longer exist. |
| **8** | **Triplicate `EnqueueMerge` Custody Transitions, Axum `body_of` Loopback Serialization & Bespoke Rust Sprint/Campaign Lifecycles** | `crates/sigd/src/{core_api/commands.rs, mcp_http/merge_tools.rs, programs/host_impl.rs, programs/workspace_ops.rs}` + `crates/sigd/src/{campaign_api.rs, sprint_api.rs, witness/audition.rs}` + `workspace_records` generic CRUD (`291` call sites) | **`~-8,350` to `-16,100` net LOC** (Study 02 Mechanisms A+B+C) | Eliminates transport-level custody drift, unifies authority under `WorkspaceKernel::execute`, retires generic `workspace_records` in favor of cut-recoverable `sig-schema` projections, and moves sprint/campaign/audition choreography cleanly onto `@sig/typeswarm`. |
| **9** | **`SystemLabSurface.tsx` 8-Card Junk-Drawer Navigation & Lingering Internal Jargon** | `apps/web/src/components/SystemLabSurface.tsx` (`263` LOC + studio wrapper glue), `tooth_check` / `ToothCheck` (`112` files incl. `BlamePopover.tsx:16`), `frustum` (`42` files), `golden-e14` (`2` files), `eclosion` (`scripts/ci-local.mjs:889`) | **`~-400` LOC** + wire/UI vocabulary cleanup | Dissolve `SystemLabSurface` by placing Campaigns/Spikes in `Live Runs`, Witnesses in `Reviews`, Continuity in `Run`/`Loom` Inspector, and Fleet/Keygate/Integrations/Programs in **Workspace Settings**. Rename wire-visible `tooth_check` -> `boundary_probe` and `frustum` -> `access_scope`. |

> **Total Tier 3 Footprint Impact:** **`~47,000+` LOC removed from the active `sigd` / `sig-cli` / `@superintelligent/sdk` / `apps/web` HQ product surface** (`~40.7K` LOC extracted/pruned from `apps/web` marketing/calculators/minions + `~3.1K` LOC cut from `DemoEngine` + `~2.4K` LOC cut from CLI/clones/legacy shims + `~8.3K–16.1K` net Rust/daemon reduction across `WorkspaceKernel`, `workspace_records` retirement, and `.ts` lifecycle consolidation).

---

## 4. Staged Product Horizon Architecture (`v2.0` Core $\to$ `v2.1–v2.4` Offerings)

By separating **Tier 1 (Core Coherent Intent)** from **Tier 2 (Modular Product Horizons)** and cutting **Tier 3 (Noise)**, `sig-v2` gains a crystal-clear product and crate architecture where every layer earns its complexity:

| Release Horizon | Coherent Customer Promise | Owning Crates & Packages | Non-Negotiable Exit Gate (`Full-Organism Symphony`) |
|---|---|---|---|
| **`v2.0` · SIG Core (The 5-Pillar Multiplayer Software Factory)** | 2–20 engineers + 10–100 agents co-inhabit repos: `#channel > topic` Loom -> `@oracle` critique -> two-party `PlanBinding` -> 4-tier `sig go`/`Swarm` runs -> `DefKey` `World` co-habitation & executable Restarts -> `Debiased` Logic-Only + `L0..L3` `Evidence` -> WebAuthn two-party `MergeTrain` -> offline-verifiable `.sigbundle` (playable in browser HQ!). | `sig-proto`, `sig-schema`, `sig-store`, `sig-pg`, `sig-vcs`, `sig-analyze`, `sig-programs`, core `sig-exec` + `sig-ledger`, slimmed `sigd` (`WorkspaceKernel`), `14`-verb `sig-cli`, `@superintelligent/sdk` + `prover`, `58K`-LOC `apps/web` HQ (`4` rooms + Settings). | **Symphony `S01–S10`, `S12–S15` green** with zero assisted edges: `PlanBinding` enforced on spikes, canonical server `PatchsetSeries r1..r2` preserving rebase-clean mask under `Logic-Only`, `remaining_callers == 0` gating `Land`, durable trigger cursor, and direct offline `.sigbundle` scrubbing in HQ. |
| **`v2.1` · Institutional Cortex (`sig session` / `cv`)** | Zero-setup harness memory & provenance (`Claude`, `Codex`, `Antigravity`, PTY): role-typed `TurnCapsule`s, `$0` diary-vs-ledger divergence, ATMS auto-retraction of stale beliefs, 5-turn measured hook whispers, `[WS-XRAY]` pack transclusion, and `sig graph blame`. | `crates/sig-cv` + `sig session` CLI + `TrajectoryInspector` UI (standalone-adoptable on any repo before `hosted_bare` custody!). | Guaranteed child dispatch on `sig session handoff` (`NotConfigured` eliminated), live ATMS invalidation blocking stale runs/merges in `readiness`, unbounded incremental `turn_index`, and move-preserving AST block blame. |
| **`v2.2` · Team Compute & Keygate Commons (`sig fleet`)** | Pool cofounder/team API keys, OAuth Max/Pro seats, Bedrock IAM, idle workstations (`--share-compute --share-keys`), and burst E2B Firecracker VMs behind zero-custody `SigCapV1` tokens and Stripe-settled `bigint` `NanoUsd` accounting. | Extracted `crates/sig-commons` (`feature = "commons"`): `gateway/pool`, `mesh` workers/jobs, `cloud_dispatch`, `stripe_billing`, `sig fleet` CLI. | Multi-replica PG19 shared vault/pool/hold tables, `<500ms` `HIDIdleTime` workstation `SIGSTOP`/`cgroup.freeze` preemption on human return, string/`bigint` wire `NanoUsd`, and per-contributor fair-share ledger. |
| **`v2.3` · Regulated Governance & `CaMeL` Ecosystem Facets** | Bi-directional Zulip, Matrix, Slack, Discord, GitHub PR, and Linear bridges with strict `CaMeL` untrusted-input taint quarantine, explicit human `Declassify`, and SOC2 offline receipt verification. | Consolidated `crates/sig-facet` (`feature = "facets"`, absorbing `sigd/src/forge/*` + `discussions/bridges.rs`) + `.ts` facet policies + `@superintelligent/prover`. | Outbox-first durable reservation on every outbound facet (`zero` crash-duplicate messages), atomic `(acked_seq, state_json)` facet cursors, fail-closed retraction overlays, and strict V1/V2 preimage separation in `prover`. |
| **`v2.4` · Software Assurance Foundry (`sig sim` & `LeanPool`)** | Antithesis-grade deterministic multiverse simulation, cross-language `Rust == PG19 == TS` state-machine bijection, `<200ms` warm Lean 4 proof pool with `R = 1` repair, and model-checked `TypeSwarm` skeletons. | `crates/sig-sim` + `packages/sim` + extracted `crates/sig-lean` (`feature = "assurance"`) + strict declarative `SwarmModule` host lock. | CoW `sqlite3_serialize` page snapshots, `sig-schema`-generated full-column fold bijection, `SimClock` across all reducers, real coverage/edge counters (zero proxy numbers), and host-enforced `skeletonHash` effect locks. |

---

## 5. Immediate Co-Design Decisions for Mainline Execution

Before dispatching write lanes, four crisp architectural choices unlock the entire convergence sequence cleanly:

1. **Ratify the `69 -> 14 (+3)` CLI Collapse with Hidden Aliases:** Keep every existing `sig <verb>` working via Clap `#[command(hide = true)]` aliases so zero tests or muscle-memory commands break, while reorganizing `sig --help`, docs, and MCP tool descriptions around the **5 Core Pillars** (`loom`, `spec`, `world`, `go`/`run`/`program`, `check`/`graph`, `merge`/`bundle`) + **3 Horizon Namespaces** (`session`, `fleet`, `sim`).
2. **Replace `DemoEngine`'s Shadow Server with Signed `.sigbundle` Replay:** Instead of maintaining `3,380` LOC of fake TypeScript VCS/analyzer/ladder logic in `packages/sdk/src/demo*`, back `?demo=1` and `ArchiveOpen` with `bundle-replay.ts` + `effect/bundle-layer.ts` over a real recorded `settlement-notebook.sigbundle`. One stroke deletes 7 truthfulness bugs *and* delivers offline time-travel in HQ.
3. **Split `apps/site` (`site-home` + `site-research`) from `apps/web` (Workspace HQ) & Dissolve `SystemLabSurface`:** Let `apps/web` be an uncompromising `480 Hz` engineering instrument (`4` rooms + `ContextInspector` + `Settings`), retiring the v1 Minion persona/pixel-art and dual-calculator weight from the product bundle.
4. **Execute Study 02's Pilot Pair (`WorkspaceKernel::EnqueueMerge` + Event-Projected `Loom` Bus) First:** Proving those two vertical slices establishes the exact pattern for retiring generic `workspace_records` sidecars and extracting `sig-commons` / `sig-facet` cleanly behind `WorkspaceKernel` traits.
