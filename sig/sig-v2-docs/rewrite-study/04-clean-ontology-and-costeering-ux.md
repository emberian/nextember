# SIG v2 Clean-Slate Study — Lane 4: Canonical Ontology, Product & Multiplayer Co-Steering UX

> **Study Role:** Lane 4 (Canonical Ontology, Product & 60fps Multiplayer Human × Agent UX)  
> **Audited Baseline:** `superintelligent.group` @ `0d9c655ee` (`385k` prod `src/` LOC, `306` SQL tables, `85` Edge fns, `130` route files)  
> **Inputs:** [arch-critique-ui-and-product-flows.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/arch-critique-ui-and-product-flows.md), [ALPHA-01-golden-path-map.md](file:///Users/ember/sig/superintelligent.group/docs/plans/ALPHA-01-golden-path-map.md), [successor-cut3.md](file:///Users/ember/pug/xray/design/successor-cut3.md), [agentic_archaeology_for_sig.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/agentic_archaeology_for_sig.md), and owner theses (`digest-design-doctrine`, `conversation-commitment-evidence-model`, `constitutional-foundations-owner-theses`, `cofounder-product-direction`).

---

## 0. Product Thesis: What SIG v2 Actually Is

Beneath `385k` lines of un-retired UI pivots in SIG v1 lies a category-defining product idea that neither Linear, Cursor/Devin, GitHub, nor Slack has built:

> **Superintelligent Group (`SIG`) is the multiplayer coordination institution where 1–20 humans and 5–100 heterogeneous frontier agents think together, selectively crystallize conversation into bounded Commitments, execute in fenced lanes with seekable transcripts, and settle work only on cryptographically Observed evidence and human Decided ratification—with exact nanodollar attribution.**

### 0.1 Preserving Genuine Crown-Jewel Intents vs. Excising Accretion

| Original Intent Worth Preserving | Source | v1 Failure | SIG v2 Realization |
| :--- | :--- | :--- | :--- |
| **"One Graph, Many Views"** — intent, chat, diff, proof, approval & cost on one spine | [ALPHA-01](file:///Users/ember/sig/superintelligent.group/docs/plans/ALPHA-01-golden-path-map.md#L22-L27) | Split across `tbds`, `tasks`, `swarm_jobs`, `pods`, `forum` & `85` money tables | **5 Primitives (`10` SQL tables)** projected into Stream, Board, Spine, Scrubber & Ledger |
| **Conversation Steers, Commitments Authorize, Evidence Corrects** | [conversation-commitment-evidence](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/conversation-commitment-evidence-model.md#L11-L22) | 6 chat silos; prompts vanished in `localStorage` or spawned 32 `*-00.md` novels | **`Explore Mode` (`ReadOnly` Macaroon) in `Room`s**; writes require a human `Decided` `Commitment` |
| **Epistemic Hygiene (`Attested != Observed != Decided`) & Contestability** | [successor-cut3.md](file:///Users/ember/pug/xray/design/successor-cut3.md#L28-L65), [owner-theses](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/constitutional-foundations-owner-theses.md#L14-L21) | `useTbdDispatch.ts:63` mapped worker `"completed"` to `"Shipped"` (`G05`); `683` grep-tests | **Phantom-typed `EpistemicRank`** in Rust, SQL, TS & UI CSS; dissents kept at full rank |
| **Briefing, Not Dashboard (`Attention = Scarcest Resource`)** | [digest-design-doctrine.md](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/digest-design-doctrine.md#L21-L35) | Vanity zero-cards, `26,000` Three.js allocs/frame in `/mmo`, Linear email spam | **One honest headline sentence**, zero-suppression, `SUP-1883` Escalation cards |
| **Video-Game Frame Budgets (`60fps` Co-Steering)** | [dx-frame-budgets](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/dx-frame-budgets-video-game.md#L11-L25) | `24` unfiltered `SELECT *` boot queries, `wal2json` collapse at `31` streams, `5s` clobbers | **Local `ObjectPool` (`<1ms` optimistic)** + Rust `sigd` `RoomActor` (`<10ms` WS `seq` deltas) |
| **Inward $\to$ Outward Kernel Reuse (`cofounder.works`)** | [cofounder-direction](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/cofounder-product-direction.md#L12-L33) | `32` fintech specs while `/welcome` wrote `selected_plan` to a dead column | **Same 5 primitives** run Engineering Pods (`v2.0`) & Prepare-Only CFO Books (`v2.x`) |

```mermaid
flowchart LR
    A["1. Explore in Room (Humans + ReadOnly Architect)"] -->|"Crystallize (Decided Mandate)"| B["2. Commitment (Scope + #tooth Bar + Budget)"]
    B -->|"sigd Reserves Nanos + Mints MacaroonV1"| C["3. Fenced Run(s) (Sandbox or CLI + cv Stream)"]
    C -->|"Mid-Flight Steer (Redirect vs Widen)"| C
    C -->|"obb Cone + #tooth Plant + Git/API Readback"| D["4. Fact<Observed> Receipts (@ head_oid)"]
    D -->|"Maker != Checker Human or Policy Gate"| E["5. Fact<Decided> Ratification (Or Dissent)"]
    E -->|"Merge/Execute + Post Pending Transfer"| F["6. Settled Commitment + Nanodollar Ledger"]
    F -.->|"Zero-Suppressed Briefing"| A
```

---

## 1. Ontological Collapse: `16+` v1 Nouns $\to$ `5` Irreducible Primitives

### 1.1 The Constitutional Frame & The 5 Domain Primitives

Every workspace operates inside a two-sort frame: **`Workspace`** (tenant root holding `Constitution`, connectors, and ledger books) and **`Principal`** (`Human` member, versioned `AgentOffice` with lineage reputation, or deterministic `ServiceVerifier` like `obb`, `landd`, `keygate`, or GitHub readback). Per [constitutional-foundations-owner-theses.md](file:///Users/ember/sig/coordinator-snapshot-2026-11-23/memory/constitutional-foundations-owner-theses.md#L19), **an agent is a versioned Office** (`@architect:opus-4.7@v3`, `@surgeon:codex-6.2@v5`, `@synthesizer:gemini-4-carbon@v2`), never a fake human.

Inside a `Workspace`, **every workflow reduces to 5 irreducible primitives** carrying the 15 relations of [successor-cut3.md](file:///Users/ember/pug/xray/design/successor-cut3.md#L27-L66):

| # | Primitive | Role & Boundary | `successor-cut3` Relations | Realization |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **`Room`** | Multiplayer chat & project arena binding connectors (repos, Linear, books) + standing `Principal` roster. | `R4 ANSWERABLE`, `R10 BOUNDARY`, `R15 LIVENESS` | `rooms` + `room_turns` + `sigd` `RoomActor` |
| **2** | **`Commitment`** | Versioned owed outcome with accountable human, delegate office, and `MandateSpec` (scope, ceiling, budget, `SupportFormula`). | `R3`, `R4`, `R6`, `R8`, `R9`, `R12`, `R14` (debt) | `commitments` DAG; `state` = pure `reconcile()` view |
| **3** | **`Run`** | Fenced attempt (sandbox or `sig attach` CLI) with `MacaroonV1` tranche, `LeaseFence`s & seekable `cv` transcript. | `R5` (fence), `R7`, `R10`, `R11`, `R14` (queue/hb/lease) | `runs` + `resource_leases` + `refs/sig/runs/<id>` + `cv` |
| **4** | **`Fact<Rank>`** | BLAKE3 content-addressed record ranked `Attested` (claim/offer), `Observed` (stamped receipt), or `Decided` (ratification/dissent). | `R1 WITNESS`, `R2 CURRENT`, `R6`, `R13 SUPPORT` | Append-only `facts` + CAS blob store |
| **5** | **`Transfer`** | Two-phase (`Pending -> Posted \| Voided`) double-entry nanodollar movement inside an isolated `LedgerBook`. | `R7 INTENT`, `R11 FUNDING` | `ledger_accounts` + `ledger_transfers` + `keygate` WAL |

### 1.2 Disposition of Every v1 Noun (Including the `"TBD"` Postmortem)

> [!IMPORTANT]
> **Why was SIG v1's flagship noun called `"TBD"`?**  
> In [28_tbd_rpcs.sql](file:///Users/ember/sig/superintelligent.group/supabase/schemas/parts/28_tbd_rpcs.sql#L2-L15), the `"Magnolia"` slice coined `"TBD"` for **"To-Be-Done"** (after *Jobs-to-Be-Done*). In English, **"TBD"** means **"To Be Determined"**—unfinished placeholder copy! Worse, v1 exposed `/app/tbds` while relabeling the same rows `"Intent"`, `"Objectives"`, and `"work-item"`, synced circularly (`tasks.tbd_id <-> tbds.primary_task_id`) with `public.tasks`. **In v2, `"TBD"` is permanently retired into `Commitment`.**

| v1 Noun | v1 Sprawl | v2 Action | Mapping in the 5-Primitive Model |
| :--- | :--- | :--- | :--- |
| **`Organization`** | Dead `profiles.organization_name` | **Delete** | Folded into `Workspace` root. |
| **`Workspace`** | `workspaces`, hidden-DOM `WorkspaceSessions` | **Keep (Frame)** | Tenant root; delete hidden-DOM frame cache. |
| **`Company` / `VAC`** | `companies`, `?legacy=true`, `/create` | **Delete** | Workspace = company; squads = `Room`s. Cut 27 VAC cards. |
| **`Swarm` (`×4`)** | `SwarmsHub`, `swarm_jobs`, `/swarm` toy IDE | **Delete Noun** | Fan-out = `1 Commitment -> N child Runs`. Cut `/swarm` toy. |
| **`Pod` (`×4`)** | `pods`, `agent_pods`, `coordination_pods`, CLI JSONL | **Collapse** | Roster/bindings $\to$ **`Room`**; execution $\to$ **`Run`** (Web + CLI). |
| **`Team` (`×4`)** | Invites, VAC `agents`, templates, Linear teams | **Disambiguate** | Actors $\to$ **`Principal`**; Linear team $\to$ **`Room`** binding. |
| **`Project`** | `projects` + `metrics.__companyOrg` JSONB | **Merge $\to$ `Room`** | `Room` hosts both stream and `Commitment` Board/Graph. |
| **`TBD`** | `tbds`, `tbd_ledger`, `tbd_intent_revisions` | **Rename & Merge** | Unified with `Task` & `Objective` into **`Commitment`**. |
| **`Task` & `Milestone`** | `tasks` (`6` write paths), `milestones`, 2 Kanbans | **Merge $\to$ `Commitment`** | Hierarchy via `parent_id`; Board/Graph are stateless views. |
| **`Intent` & `Objective`** | `NewIntentDialog`, `/app/objectives`, `pod_objective` | **Split / Project** | Chat $\to$ `RoomTurn`; mandate $\to$ `Commitment`; Fleet = root `Commitment`s. |
| **`Forum` / `Chat` (`×6`)** | `workspace_messages`, `forum_*`, `AtlasSteering`, `Navi` | **Collapse $\to$ `Room`** | Single `room_turns` + `<RoomStream>`. Cut `AtlasSteering` & `SessionsPage`. |
| **`Session` / `Run` / `Job`** | `swarm_jobs` (strips `work_item_id`), `discovery_runs` | **Unify $\to$ `Run`** | Covers cloud sandboxes, streaming chat, and `sig attach` local CLI. |
| **`Locus` (`×2`)** | `/mmo` 3D octree `loci` vs `system_events` locks | **Cut / Collapse** | Delete `/mmo`; file cones $\to$ `LeaseFence` on **`Run`**. |
| **`Artifact` / `Approval`** | `artifacts*`, `approval_requests`, `task_governance` | **Unify $\to$ `Fact<R>`** | Diffs/receipts $\to$ `Observed`; escalations $\to$ `Attested`; approvals/dissents $\to$ `Decided`. |
| **`85` Money Tables** | `85` hold/wallet/sandbox/FinOps/bounty/market tables | **Collapse $\to$ `Transfer`** | **2 tables (`ledger_accounts`, `ledger_transfers`)** + `keygate` WAL. |

### 1.3 Complete Rust & TypeScript Domain Definitions (`Attested != Observed != Decided`)

In `crates/sig-schema` (Rust) and `@superintelligent/schema` (TypeScript), **epistemic rank is a phantom/branded type parameter**, making it a compile-time error for `Attested` agent claims to satisfy `Commitment` settlement bars, release external gates, or post `Transfer` rows:

```rust
// crates/sig-schema/src/lib.rs — Complete 5-Primitive & Epistemic Rank Algebra
use serde::{Deserialize, Serialize};
use std::marker::PhantomData;
use uuid::Uuid;

mod sealed { pub trait Sealed {} }
pub trait EpistemicRank: sealed::Sealed + Copy + Eq + 'static { const TAG: RankTag; }

#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum RankTag { Attested, Observed, Decided }

#[derive(Debug, Clone, Copy, PartialEq, Eq)] pub struct Attested; // Actor prose, draft, escalation
#[derive(Debug, Clone, Copy, PartialEq, Eq)] pub struct Observed; // Signed runner/git/obb/API receipt
#[derive(Debug, Clone, Copy, PartialEq, Eq)] pub struct Decided;  // Human WebAuthn/session sig, gate, dissent
impl sealed::Sealed for Attested {} impl EpistemicRank for Attested { const TAG: RankTag = RankTag::Attested; }
impl sealed::Sealed for Observed {} impl EpistemicRank for Observed { const TAG: RankTag = RankTag::Observed; }
impl sealed::Sealed for Decided  {} impl EpistemicRank for Decided  { const TAG: RankTag = RankTag::Decided; }

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
pub struct FactId<R: EpistemicRank> { pub blake3: [u8; 32], #[serde(skip)] _r: PhantomData<R> }

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Room { // 1. ROOM
    pub id: Uuid, pub workspace_id: Uuid, pub slug: String,
    pub bindings: Vec<ConnectorBinding>, // GitHubRepo | LinearTeam | LedgerBookRef (`keygate` vault IDs)
    pub roster_ids: Vec<Uuid>,           // [0] = standing rota (`R4 ANSWERABLE`)
    pub last_seq: u64,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Commitment { // 2. COMMITMENT
    pub id: Uuid, pub workspace_id: Uuid, pub room_id: Uuid, pub key: String,
    pub parent_id: Option<Uuid>, pub blocked_by: Vec<Uuid>,
    pub origin: CommitmentOrigin,        // HumanMandate(FactId<Decided>) | StandingBreach { condition_id, open: FactId<Observed> }
    pub answerable_human_id: Uuid,       // R4: chain ALWAYS terminates in a person
    pub delegate_id: Option<Uuid>,       // Assigned AgentOffice or Human
    pub mandate_rev: u32, pub mandate: MandateSpec,
    pub state: CommitmentState,          // Pure `reconcile()` view—never mutated by prose!
    pub settlement_due_ms: Option<i64>,  // Clock 4: debt target (lapsing notifies, NEVER deletes)
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct MandateSpec {
    pub objective: String, pub scope_cones: Vec<String>,
    pub effect_ceiling: EffectCeiling,   // ReadOnly | PrepareOnly | ScopedWrite | ExternalAct
    pub budget_ceiling_nanos: i64,       // R11 FUNDING
    pub settlement_bar: SupportFormula,  // R6 & R13: set on Commitment, NEVER by worker!
}

#[derive(Debug, Clone, Serialize, Deserialize)] // Disjunctive normal form; CANNOT reference FactId<Attested>!
pub struct SupportFormula { pub any_of: Vec<AllOfSupport> }
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct AllOfSupport { pub observed: Vec<ObservedReq>, pub decided: Vec<DecidedReq> }

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Run { // 3. RUN (+ Fenced Leases & Clocks 1–3)
    pub id: Uuid, pub commitment_id: Uuid, pub parent_run_id: Option<Uuid>,
    pub mandate_rev: u32, pub executor_office_id: Uuid,
    pub runtime: RuntimeSpec,            // CloudSandbox { id, image } | LocalCli { host, pid, boot_id }
    pub cv_session_id: String, pub git_recovery_ref: Option<String>, // `refs/sig/runs/<id>`
    pub tranche_transfer_id: Uuid,       // Pending Transfer backing `keygate` MacaroonV1
    pub leases: Vec<LeaseFence>,         // Monotonic `fence_token: u64` checked at resource
    pub queue_expires_ms: i64, pub heartbeat_expires_ms: Option<i64>, pub state: RunState,
}
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct LeaseFence { pub resource_key: String, pub fence_token: u64, pub lease_expires_ms: i64 }

#[derive(Debug, Clone, Serialize, Deserialize)] // 4. FACT<R>
pub struct ObservationStamp { pub source: String, pub head_oid: String, pub base_oid: Option<String>, pub cone_blake3: [u8; 32] }
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Fact<R: EpistemicRank> {
    pub id: FactId<R>, pub workspace_id: Uuid, pub subject_id: Uuid, pub witness_id: Uuid,
    pub stamp: Option<ObservationStamp>, // Required when R = Observed (R2 CURRENT)
    pub support: Vec<FactId<Observed>>,  // Seen evidence snapshot when R = Decided (R13 SUPPORT)
    pub payload: FactPayload<R>,
}

#[derive(Debug, Clone, Serialize, Deserialize)] // 5. TRANSFER (Two-Phase Nanodollar Double-Entry)
pub struct Transfer {
    pub id: Uuid, pub workspace_id: Uuid, pub idempotency_key: String,
    pub debit_account_id: Uuid, pub credit_account_id: Uuid, pub amount_nanos: i64,
    pub phase: TransferPhase,            // Pending { expires_ms } | Posted { parent_pending } | Voided
    pub commitment_id: Option<Uuid>, pub run_id: Option<Uuid>,
}

/// Compile-time guarantee: `Fact<Attested>` cannot be passed to settlement evaluation!
pub fn evaluate_settlement(c: &Commitment, head_oid: &str, obs: &[Fact<Observed>], dec: &[Fact<Decided>]) -> CommitmentState {
    // 1. Stale `obs` (`stamp.head_oid != head_oid` on touched cones) => `Unknown`.
    // 2. `dec` must satisfy `witness_id != maker_id` & every `support` ID still current on `head_oid`.
    // 3. `StandingBreach` commitments cannot be cancelled; settle ONLY when `settlement_bar` holds.
    todo!("Pure deterministic fold in sigd")
}
```

On the TypeScript client and SDK side, branded discriminated unions enforce identical invariants down to React props:

```typescript
// packages/schema/src/facts.ts
export type Brand<T, B extends string> = T & { readonly __brand: B };
export type FactId<R extends 'attested' | 'observed' | 'decided'> = Brand<string, `Fact:${R}`>;

export type EpistemicFact =
  | { readonly rank: 'attested'; readonly id: FactId<'attested'>;
      readonly witness: { id: string; handle: string; kind: 'agent_office' | 'human' };
      readonly payload:
        | { kind: 'claim_note'; markdown: string }
        | { kind: 'draft_journal_batch'; lines: ProposedJournalLine[] }
        | { kind: 'escalation'; decision: string; recommended: OptionSpec; alternative: OptionSpec;
            evidence_ids: ReadonlyArray<FactId<'observed'>>; uncertainty: string; safe_meanwhile: string }; }
  | { readonly rank: 'observed'; readonly id: FactId<'observed'>;
      readonly witness: { id: string; tool: 'obb' | 'landd' | 'keygate' | 'github' | 'playwright' | 'statement_ingest' };
      readonly stamp: { source: string; head_oid: string; base_oid: string | null; cone_blake3: string };
      readonly current_on_head: boolean; // False => UI renders `◈ Stale`
      readonly payload:
        | { kind: 'cone_verify'; passed: number; failed: number; duration_ms: number }
        | { kind: 'tooth_mutation'; plant_id: string; planted_fault_red: boolean; test_name: string }
        | { kind: 'diff_bundle'; pr_number?: number; pr_url?: string; files: string[]; patch_oid: string }
        | { kind: 'statement_import'; book_id: string; period: string; sha256: string; ending_nanos: bigint }; }
  | { readonly rank: 'decided'; readonly id: FactId<'decided'>;
      readonly witness: { id: string; handle: string; kind: 'human' | 'constitutional_gate' };
      readonly support_snapshot: ReadonlyArray<FactId<'observed'>>;
      readonly payload:
        | { kind: 'mandate_ratified'; commitment_id: string; rev: number; mandate: MandateSpec }
        | { kind: 'approval'; target_id: FactId<'observed'> | FactId<'attested'>; maker_id: string }
        | { kind: 'dissent'; target_id: FactId<'decided'> | FactId<'observed'>; grounds: string }; };
```

### 1.4 Complete PostgreSQL Schema (`10` Tables Replacing `306`) & Lifecycle State Machine

Sub-second telemetry (`300ms` cursors, live `cv` turns, `keygate` per-turn token reservations) stays in `sigd`'s per-workspace `RoomActor` RAM + local WAL, flushing coalesced durable checkpoints to PostgreSQL (`workspace_id` on every table for shard-readiness; zero `wal2json` subscriptions; zero `pg_advisory_xact_lock` hot paths):

```sql
-- SIG v2 Complete Durable Schema: 10 Tables (replaces 306 v1 tables & 85 financial tables)
CREATE TYPE principal_kind AS ENUM ('human', 'agent_office', 'service_verifier');
CREATE TYPE commitment_origin AS ENUM ('human_mandate', 'standing_breach', 'external_sync');
CREATE TYPE commitment_state AS ENUM ('draft', 'open', 'active', 'needs_decision', 'verifying', 'settled', 'blocked', 'cancelled');
CREATE TYPE run_state AS ENUM ('queued', 'leased', 'running', 'paused_escalation', 'succeeded', 'failed', 'stranded', 'cancelled');
CREATE TYPE epistemic_rank AS ENUM ('attested', 'observed', 'decided');
CREATE TYPE book_kind AS ENUM ('platform_compute', 'external_entity');
CREATE TYPE transfer_phase AS ENUM ('pending', 'posted', 'voided');

CREATE TABLE workspaces (
  id uuid PRIMARY KEY, slug text UNIQUE NOT NULL, name text NOT NULL,
  tenant_kind text NOT NULL CHECK (tenant_kind IN ('internal', 'synthetic', 'design_partner', 'stranger')),
  constitution_json jsonb NOT NULL, created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE principals (
  id uuid PRIMARY KEY, workspace_id uuid NOT NULL REFERENCES workspaces(id),
  kind principal_kind NOT NULL, handle text NOT NULL,
  office_config jsonb, user_id uuid, role text NOT NULL DEFAULT 'member',
  UNIQUE (workspace_id, handle)
);

CREATE TABLE rooms (
  id uuid PRIMARY KEY, workspace_id uuid NOT NULL REFERENCES workspaces(id),
  slug text NOT NULL, name text NOT NULL,
  bindings_json jsonb NOT NULL DEFAULT '[]', roster_ids uuid[] NOT NULL DEFAULT '{}',
  last_seq bigint NOT NULL DEFAULT 0, UNIQUE (workspace_id, slug)
);

CREATE TABLE room_turns (
  workspace_id uuid NOT NULL, room_id uuid NOT NULL REFERENCES rooms(id),
  seq bigint NOT NULL, parent_seq bigint, author_id uuid NOT NULL REFERENCES principals(id),
  body_md text NOT NULL, embedded_ref jsonb, created_at timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (workspace_id, room_id, seq)
);

CREATE TABLE commitments (
  id uuid PRIMARY KEY, workspace_id uuid NOT NULL REFERENCES workspaces(id),
  room_id uuid NOT NULL REFERENCES rooms(id), key text NOT NULL,
  parent_id uuid REFERENCES commitments(id), blocked_by uuid[] NOT NULL DEFAULT '{}',
  origin commitment_origin NOT NULL,
  answerable_id uuid NOT NULL REFERENCES principals(id), delegate_id uuid REFERENCES principals(id),
  mandate_rev integer NOT NULL DEFAULT 1, mandate_fact_id bytea, mandate_json jsonb NOT NULL,
  state commitment_state NOT NULL DEFAULT 'draft', settlement_due_at timestamptz,
  external_ref jsonb, updated_seq bigint NOT NULL DEFAULT 0, UNIQUE (workspace_id, key)
);

CREATE TABLE runs (
  id uuid PRIMARY KEY, workspace_id uuid NOT NULL REFERENCES workspaces(id),
  commitment_id uuid NOT NULL REFERENCES commitments(id), parent_run_id uuid REFERENCES runs(id),
  mandate_rev integer NOT NULL, executor_office_id uuid NOT NULL REFERENCES principals(id),
  runtime_spec jsonb NOT NULL, cv_session_id text NOT NULL, git_recovery_ref text,
  tranche_transfer_id uuid NOT NULL, state run_state NOT NULL DEFAULT 'queued',
  queue_expires_at timestamptz NOT NULL, heartbeat_expires_at timestamptz,
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE resource_leases (
  workspace_id uuid NOT NULL REFERENCES workspaces(id), resource_key text NOT NULL,
  holder_run_id uuid REFERENCES runs(id), fence_token bigint NOT NULL DEFAULT 1,
  lease_expires_at timestamptz, PRIMARY KEY (workspace_id, resource_key)
);

CREATE TABLE facts (
  workspace_id uuid NOT NULL REFERENCES workspaces(id), blake3_id bytea NOT NULL,
  rank epistemic_rank NOT NULL, subject_kind text NOT NULL, subject_id uuid NOT NULL,
  witness_id uuid NOT NULL REFERENCES principals(id),
  observation_stamp jsonb, support_fact_ids bytea[] NOT NULL DEFAULT '{}',
  payload_json jsonb NOT NULL, created_at timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (workspace_id, blake3_id),
  CHECK (rank <> 'observed' OR observation_stamp IS NOT NULL)
);
CREATE INDEX idx_facts_subject ON facts (workspace_id, subject_kind, subject_id, created_at DESC);

CREATE TABLE ledger_accounts (
  id uuid PRIMARY KEY, workspace_id uuid NOT NULL REFERENCES workspaces(id),
  book book_kind NOT NULL, book_entity_id text NOT NULL DEFAULT 'sig_compute',
  code text NOT NULL, account_class text NOT NULL, enforce_non_negative boolean NOT NULL DEFAULT false,
  debits_pending_nanos bigint NOT NULL DEFAULT 0, debits_posted_nanos bigint NOT NULL DEFAULT 0,
  credits_posted_nanos bigint NOT NULL DEFAULT 0,
  UNIQUE (workspace_id, book, book_entity_id, code),
  CHECK (NOT enforce_non_negative OR (debits_posted_nanos + debits_pending_nanos <= credits_posted_nanos))
);

CREATE TABLE ledger_transfers (
  id uuid PRIMARY KEY, workspace_id uuid NOT NULL REFERENCES workspaces(id),
  idempotency_key text NOT NULL,
  debit_account_id uuid NOT NULL REFERENCES ledger_accounts(id),
  credit_account_id uuid NOT NULL REFERENCES ledger_accounts(id),
  amount_nanos bigint NOT NULL CHECK (amount_nanos > 0 AND debit_account_id <> credit_account_id),
  phase transfer_phase NOT NULL, parent_pending_id uuid REFERENCES ledger_transfers(id),
  expires_at timestamptz, commitment_id uuid REFERENCES commitments(id), run_id uuid REFERENCES runs(id),
  authority_fact_id bytea, metadata_json jsonb NOT NULL DEFAULT '{}',
  created_at timestamptz NOT NULL DEFAULT now(), UNIQUE (workspace_id, idempotency_key)
);
```

```mermaid
stateDiagram-v2
    [*] --> Draft: Mentioned in Room or Synced from Linear
    Draft --> Open: Fact<Decided> MandateRatified (Human ⌘↵)
    [*] --> Open: Fact<Observed> StandingBreach (Auto-assigned to Room Rota)

    Open --> Active: sigd Reserves Pending Transfer + Grants LeaseFence (fence++)
    Active --> NeedsDecision: Fact<Attested> Escalation OR MandateWideningRequest
    NeedsDecision --> Active: Fact<Decided> Steer / OptionChosen / AmendmentRatified

    Active --> Verifying: Run Emits Candidate DiffBundle (Fact<Attested> NEVER settles!)
    Verifying --> Active: Fact<Observed> Cone Red OR #tooth Plant Green (Fix-in-place)
    Verifying --> NeedsDecision: Fact<Observed> Cone + #tooth Green (Awaiting Maker!=Checker)
    NeedsDecision --> Settled: Fact<Decided> Approval (Support Matches Current head_oid)

    Active --> Open: Run Lease/Heartbeat Expires (fence++, refs/sig/runs/<id> saved, Debt Stays Open!)
    Open --> Cancelled: Fact<Decided> Withdrawn (Forbidden if origin == standing_breach!)
    Settled --> [*]
```

---

## 2. Multiplayer Co-Steering UX & 60fps Interaction Architecture

SIG v1 never solved **multiplayer co-habitation**: how `2–5` humans (Ember + Alif) and `5–50` heterogeneous frontier agents (`Opus 4.7`, `Codex 6.2`, `Gemini 4 Carbon`) share a live repo or business without drowning in notifications, colliding on branches, or busting `$6.74` (`420k`-token) prompt caches.

### 2.1 Complete URL Route Map (`8` Routes Total vs. `130` Route Files in v1)

Every route renders from a client-side IndexedDB/OPFS **`ObjectPool`** synchronized via `sigd` `SyncPacket`s (`seq`-ordered WebSocket deltas). `localStorage` stores **zero domain entities**.

| # | Route | Surface | Job-To-Be-Done | Budget |
| :-: | :--- | :--- | :--- | :--- |
| **1** | `/` | **Entry Gate** | Unauthenticated landing + GitHub login; authenticated `<10ms` redirect to `/:workspace` (`0` CRDTs). | `<150ms` FCP |
| **2** | `/:workspace` | **Briefing & Inbox** | **Home:** 1 honest headline, zero-suppressed **Needs Your Judgment** queue, **Live Fleet Strip**. | `<16ms` warm |
| **3** | `/:workspace/rooms/:slug` | **Multiplayer Room** | Humans + `ReadOnly` architect think, crystallize **Commitments**, toggle **Board / DAG / Roster** drawer. | `<1ms` local, `<10ms` WS |
| **4** | `/:workspace/c/:key` | **Commitment Spine** | Joined spine (`LAT-42`): Mandate, child `Run` cones, `Diff + #tooth`, truth-ladder, approval, `$` cost. | `<16ms` (`j/k` nav) |
| **5** | `/:workspace/runs/:runId` | **Seekable `cv` Run** | 120fps 2D Canvas `cv` scrubber, live cone diff, **Steer Bar**, `Fork / Rewind / Adopt` controls. | `<8ms` scrub (`0` allocs) |
| **6** | `/:workspace/ledger` | **Unified Ledger** | Nanodollar economics (`PlatformCompute` burn + `keygate` tranches + optional `ExternalEntity` CFO books). | `<30ms` pivot |
| **7** | `/:workspace/constitution` | **Constitution & Offices** | Constitutional gates, versioned `AgentOffice` configs + reputation, `keygate`-sealed bindings. | `<50ms` view |
| **8** | `/auth/callback` | **OAuth Callback** | Idempotent GitHub Auth, GitHub App server readback, and Linear OAuth exchange. | `<800ms` readback |

### 2.2 Loop 1 — The Multiplayer Room (`Explore -> Crystallize -> Fan-Out`)

Inside `/:workspace/rooms/core-runtime`, **chat and work tracking share one coordinate system**:

1. **Sub-10ms Presence & Heterogeneous Roles:** Header pills show live human focus (`Ember · Run #84`, `Alif · typing`) and standing `AgentOffice`s (`@synthesizer · Gemini 4` for 2M-token repo synthesis, `@architect · Opus 4.7` for design/deputy review, `@surgeon · Codex 6.2` for byte-exact systems + `#tooth` surgery) over **one** `RoomActor` WebSocket (retiring v1's 4 presence layers).
2. **Hardware-Fenced `Explore Mode` (`ReadOnly`):** Summoning `@architect` or `@synthesizer` in Room chat mints a turn-scoped `MacaroonV1` (`EffectCeiling::ReadOnly`, `$0.25` cap). Brainstorming in chat **physically cannot write files, open PRs, or emit 32 spec novels**; agents answer in prose or emit an inline **Draft Commitment Card**.
3. **Selective Crystallization (`⌘↵`):** Highlighting turns or editing a Draft Commitment Card shows 4 fields inline: *(1) Scope Cone* (`crates/keygate/**`), *(2) Effect Ceiling* (`PrepareOnly: PR`), *(3) Settlement Bar* (`◈ obb cone green ∧ ◈ #tooth red ∧ ✦ 1 cofounder != maker`), and *(4) Budget & Roster* (`$2.50` · `@surgeon` + `@architect`). Pressing **`⌘↵`** writes `Fact<Decided>::MandateRatified`, reserves `2.5e9` nanos, syncs `SIG-214` to Linear (`assignee = Ember`, `delegate = @surgeon`), and anchors **one calm `48px` live Run Strip** inline—zero chat spam!
4. **Stateless Right Drawer (`⌘B`):** Toggles `Board | Dependency DAG | Roster` over the same in-memory `Commitment[]` pool (`Blocked` items stay visible, never hidden like `BoardTab.tsx:60`).

### 2.3 Loop 2 — Attention Physics, Mid-Flight Co-Steering & The 60fps `cv` Scrubber

- **Interrupts `Needs Your Judgment` (`/:workspace`):** *Only* (1) **`SUP-1883` Escalations** (Decision, Option A, Option B, linked `◈ Observed` facts + uncertainty, *"Safe meanwhile: paused, `$0/hr` cache held"*), (2) **Mandate Widening Amendments**, (3) **Ready-to-Ratify `maker != checker` Gates**, and (4) **Unacknowledged Standing Breaches** (routed to `Room.roster_ids[0]` first).
- **Zero-Suppressed:** Routine tool turns, subagent forks, `eclo` folds, passing intermediate checks. Calm 20-agent headline: **`"All clear — 6 commitments active ($4.12 reserved), 0 waiting on you."`**
- **Epistemic Badge Grammar:** `◇ Attested` *(dashed, muted: unverified claim; never settles)* · `◈ Observed` *(solid mono `@ head a1b2c3d`; auto-dims to `◈ Stale` if `head_oid` advances)* · `✦ Decided` *(filled seal + human/policy sig; or permanent `⚡ Dissent`)*.

#### Two-Tier Mid-Flight Co-Steering (`Redirect` vs. `Widen`)

```mermaid
sequenceDiagram
    participant E as Ember (Browser)
    participant A as Alif (Browser)
    participant S as sigd RoomActor (Rust)
    participant W as Worker (@surgeon)

    W->>S: Stream cv Turn #11 (Edit crates/keygate-broker/src/vault.rs)
    S-->>E: <10ms WS SyncPacket (Scrubber tick #11 + live cone diff)
    S-->>A: <10ms WS SyncPacket (Scrubber tick #11 + live cone diff)

    rect rgb(235, 248, 240)
        Note over E,W: Tier 1 — Redirect Within Mandate (0% Cache Bust, Instant)
        E->>S: Steer("Reuse Vault::set at line 468; don't add a second RwLock")
        S->>S: Within Mandate rev 1 cone & $2.50 ceiling -> Record Delivery
        S->>W: Inject at Turn #11 PostToolUse boundary (identical tool schema = $0 cache bust)
        W-->>S: Ack Delivery in Turn #12 record (Relation 10 BOUNDARY)
        S-->>A: Inline badge: "Ember steered @ Turn #12 (acked)"
    end

    rect rgb(255, 244, 230)
        Note over E,W: Tier 2 — Widen Mandate (Means May Expand; Mandate May Not)
        E->>S: Steer("Also update infrastructure/ecs-services.tf and raise ceiling to $6.00")
        S->>S: Blocks direct injection! `infrastructure/**` outside cone & $6.00 > $2.50
        S-->>A: Push Co-Sign Card ("infrastructure/** requires 2nd cofounder ratification")
        A->>S: Click [Ratify Mandate rev 2] -> Fact<Decided>
        S->>S: Reserve +$3.50 Pending Transfer + mint rev-2 MacaroonV1
        S->>W: Deliver Mandate rev 2 + Steer at Turn #14 boundary
    end
```

#### 120fps 2D Canvas `cv` Scrubber & Footprint Cone Radar (Zero Three.js Particles)

Replacing `/mmo`'s `26,000` allocs/frame, `/:workspace/runs/:runId` gives instant temporal/spatial clarity:
- **`64px` 2D Canvas Scrubber (`0` allocs/frame):** Renders a `Uint32Array` ring buffer from `cv watch` (`Read`, `Edit`, `Verify`, `Subagent Fork`, `eclo Fold`, `Human Steer`). Scrubs `2,000+` turns at `120fps`; condensed tool outputs (`13.4k -> 829` tokens) expand via `cv cat <sid> <tool_use_id>`.
- **Footprint Cone Radar (`obb` / `ast-sweep`):** Shows active `LeaseFence` cones across sibling `Run`s—**Green (`Disjoint`)** when composable in `0ms` by `landd`, **Amber (`Adjacent Import`)** when cones touch.
- **Rescue Verbs:** **`Fork & Ask (`cv rewind`)`** (`can_use_tool` deny preserves 100% prompt cache!) and **`Adopt Stranded Lane (`cv adopt`)`** (rescues `refs/sig/runs/<id>` + `cv distill` `21.5/24` recall under a bumped `fence_token` in `<3s`).

### 2.4 Loop 3 — Stranger-Tenant 5-Minute Magic Moment (`0:00 -> 5:00`)

Unassisted journey for cofounders **Maya** and **Liam** (`lattice.dev`, `github.com/lattice-hq/api`, Linear `LAT`), closing every `ALPHA-01` blocker (`G01`–`G15`):

1. **`0:00–0:35` (1-Click Entry):** Maya clicks **Continue with GitHub** on `/`. `/auth/callback` creates `Workspace("lattice")`, default `Constitution`, and an atomic `$5.00` (`5e9` nanos) starter `Transfer` in `Book::PlatformCompute`, landing directly in `/lattice` (eliminating `/welcome`'s dead `organization_name` & `selected_plan` columns).
2. **`0:35–1:20` (Verified Bindings & Invite):** Maya installs the SIG GitHub App on `lattice-hq/api` (server readback verifies repo & base branch `main`, fixing `G01`, `G13`), connects Linear team `LAT` (team-wide scope without mandatory sub-projects, fixing `G03`), and sends a 1-click invite to Liam (live in presence at `1:10`). OAuth refresh tokens stay sealed in `keygate` `Vault`; `#api` `Room` imports `LAT`'s 14 open issues as `Draft` `Commitment`s (`1.1s`).
3. **`1:20–2:10` (Explore $\to$ Crystallize):** Maya selects `LAT-42` (*"Fix duplicate Stripe webhook retry race"*) and asks `@architect` (*Opus 4.7*) to scope it. Under `ReadOnly` Explore Mode (`$0.06`), `@architect` inspects `src/webhooks/stripe.ts` and emits a Commitment Card (`cone: src/webhooks/**`, `ceiling: $1.50`, `bar: ◈ cone green ∧ ◈ #tooth red ∧ ✦ 1 human != maya`). Maya hits **`⌘↵`**.
4. **`2:10–3:40` (Fenced Run + Co-Steer + `#tooth`):** `@surgeon` (*Codex 6.2*) edits in a sandbox under `LeaseFence #1`. At `2:50`, Liam scrubs the live diff and steers: *"Return HTTP 200 on settled event IDs so Stripe stops retrying"*—injected at Turn `#7` boundary (`Within Mandate`, `0%` cache bust). At `3:25`, `obb` verifies the test cone (`1.3s` green) **and** runs the `#tooth` fault-plant (`planted_fault_red: true`), opening real PR `lattice-hq/api#19` with verified `head_sha = 9f4e2a1` readback (fixing `G01`, `G02`). Status shows **`◈ Observed · Needs 2nd-Person Decision`**—never faking `"Shipped"` (`G05`)!
5. **`3:40–5:00` (2nd-Person Ratification & Cost):** Liam (`witness != maker`) opens **Needs Your Judgment**, verifies the 26-line diff, `#tooth` proof, and `$0.41` cost, and clicks **`Approve & Merge PR #19`**. `sigd` records `Fact<Decided>::Approval`, merges `PR #19`, posts `412_600_000` nanos (`$1.0874` released), marks Linear `LAT-42` `Done` with receipt link, and updates `/lattice` Briefing: **`"All clear — LAT-42 merged (PR #19, $0.41, ratified by @liam). $4.53 credit remaining."`**

---

## 3. Extensibility: `Superintelligent Cofounder` (`cofounder.works`) & `@superintelligent/sdk`

### 3.1 Zero-New-Table Proof: Engineering Pods (`v2.0`) vs. Prepare-Only CFO Pods (`v2.x`)

`FOUNDER-22` established two truths: **double-entry balance (`debits == credits`) does NOT prevent balanced-but-wrong LLM categorizations**, and **SIG must never custody customer funds** (FinCEN MTL boundary). Our 5 primitives run **Prepare-Only Bookkeeper & CFO Pods (`cofounder.works`)** with **zero new SQL tables** and **zero core UI bloat**:

| Primitive | Software Engineering Pod (`v2.0`) | Prepare-Only Bookkeeper / CFO Pod (`v2.x` `cofounder.works`) |
| :--- | :--- | :--- |
| **1. `Room`** | `#api` (`github:lattice-hq/api` + `linear:LAT`); Founders + `@architect`, `@surgeon`. | `#books-fy26` (`keygate` read-only `stripe`, `plaid:mercury`, `ExternalEntity("lattice_inc")`); Founder + **Free CPA Seat** + `@cfo-preparer`. |
| **2. `Commitment`** | `LAT-42` (*"Fix webhook retry"*), `PrepareOnly (PR)`, `$1.50` cap. | `FIN-2026-11` (*"Reconcile Nov cash & Stripe"*), `PrepareOnly (Draft Journal)`, `$0.80` cap. |
| **3. `Run`** | Codex sandbox + `obb`; seekable `cv` shell/edit transcript. | `@cfo-preparer` matching payouts & transfer traps; seekable `cv` audit trail. |
| **4. `Fact<Rank>`** | `Attested`: Summary/escalation · `Observed`: `obb` cone + `#tooth` + PR SHA · `Decided`: Teammate approval | `Attested`: **LLM CoA `DraftJournalBatch`** + 3 escalations · `Observed`: CSV `sha256` + `TrialBalanceZeroDiff` · `Decided`: **Founder/CPA `Bless Close`** (`maker != checker`) |
| **5. `Transfer`** | Settles `412.6M` nanos (`$0.41`) in `BookKind::PlatformCompute`. | On `Fact<Decided>`, posts balanced lines into **`ExternalEntity("lattice_inc")`** (`1010_cash`, `4000_rev`, `4090_fees`) in the *same* 2 ledger tables! |

> [!CAUTION]
> **Non-Custodial Outbound Money Gate (`v2.x+`):** SIG never custodies customer funds. `@cfo-preparer` is capped at `PrepareOnly`. Any `ExternalAct` payment requires a **WebAuthn passkey `Fact<Decided>`** from a human distinct from the preparer (`DualControlApproval` above owner thresholds).

### 3.2 Unified `@superintelligent/sdk` v2 & `sig` CLI Contract

Replacing v1's `work_item_id`-stripping `/swarm-api/runs` client, duplicate Python SDKs, and `62k`-LOC internal CLI, **one typed `@superintelligent/sdk` v2** serves external apps, CI verifiers, and `sig attach` (`<5k` LOC):

```typescript
// packages/sdk/src/v2.ts — Unified External & Local CLI (`sig attach`) Contract
import type { Commitment, EpistemicFact, FactId, MandateSpec, RoomTurn, Run, SyncPacket, Transfer } from '@superintelligent/schema';
export interface CallOpts { idempotencyKey: string; signal?: AbortSignal; }

export interface SuperintelligentClient {
  readonly rooms: {
    postTurn(slug: string, input: { bodyMd: string; parentSeq?: number }, opts: CallOpts): Promise<RoomTurn>;
    subscribe(slug: string, fromSeq: number, onPacket: (pkt: SyncPacket) => void): () => void;
  };
  readonly commitments: {
    propose(slug: string, draft: { key?: string; title: string; mandate: MandateSpec }, opts: CallOpts): Promise<Commitment>;
    ratify(key: string, input: { mandateRev: number; webauthnAssertion?: string }, opts: CallOpts): Promise<FactId<'decided'>>;
    getSpine(key: string): Promise<{ commitment: Commitment; runs: Run[]; facts: EpistemicFact[]; transfers: Transfer[] }>;
  };
  readonly runs: {
    dispatch(key: string, input: { executorHandle: string }, opts: CallOpts): Promise<{ run: Run; macaroon: string }>;
    steer(runId: string, input: { instruction: string; widenMandate?: Partial<MandateSpec> }, opts: CallOpts): Promise<
      { applied: 'injected_at_boundary'; turn: number } | { applied: 'requires_ratification'; proposalId: FactId<'attested'> }>;
    attachWorker(runId: string, fenceToken: bigint): WorkerSession; // Shared by E2B, CI & `sig attach` CLI
  };
  readonly facts: {
    attest(subjectId: string, payload: Extract<EpistemicFact, { rank: 'attested' }>['payload'], opts: CallOpts): Promise<FactId<'attested'>>;
    recordObservation(subjectId: string, stamp: { source: string; headOid: string; baseOid?: string; coneBlake3: string },
      payload: Extract<EpistemicFact, { rank: 'observed' }>['payload'], verifierSig: string, opts: CallOpts): Promise<FactId<'observed'>>;
    decide(subjectId: string, supportSnapshot: ReadonlyArray<FactId<'observed'>>,
      payload: Extract<EpistemicFact, { rank: 'decided' }>['payload'], opts: CallOpts): Promise<FactId<'decided'>>;
  };
  readonly ledger: {
    balance(book?: { kind: 'platform_compute' } | { kind: 'external_entity'; entityId: string }): Promise<
      { availableNanos: bigint; reservedPendingNanos: bigint; postedSpendNanos: bigint }>;
  };
}
```

### 3.3 Constitutional Anti-Accretion Ratchets (`successor-cut3` Relation 15 `LIVENESS`)

1. **Hard Schema & Route Ceiling:** Adding an 11th core SQL table or 9th top-level route fails CI without dual-cofounder `Fact<Decided>` ratification naming what existing primitive failed and what code is deleted in trade.
2. **Relation 15 `LIVENESS` Reaper:** Every route, RPC, and standing `Condition` logs non-test calls (`tenant_kind != 'synthetic'`); `0` real uses in 30 days opens an automatic deletion `Commitment` to its owner.
3. **Zero Unwired Prose Plans:** `docs/plans/` is capped at `<= 5` active runbooks; every spec must ship with a live `#tooth` negative mutation test in the same week.
