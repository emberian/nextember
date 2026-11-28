# SIG v2: Clean-Slate Architecture and Red-Team Critique (Claude Fable 5.2)

Capacity and bundle figures marked *est.* are my estimates, to be measured on `persvati` by Day 3. All other numbers come from the brief.

## 1. Greenfield vs strangler

**Decision: greenfield code in a new `sig-v2` repo, with strangler-style traffic cutover at the edge.** v1 becomes a read-only spec quarry.

| | In-place strangler | Greenfield `sig-v2` |
|---|---|---|
| CI | ρ = 1.233, so the queue diverges. Expected green land = 382 s / (1 − 0.589) = 929 s. Draining 2,559 commits serially = 660 h = 27.5 days before any new work. | Empty queue. Filtered `#tooth` gates target under 60 s. |
| Schema | New code inherits 224 triggers, 621 RLS policies, 143 advisory locks and `claim_guard()`. | About 24 tables, no triggers, RLS or advisory locks. |
| Agent contamination | 1.65M LOC is the prompt, so lanes imitate the nine nouns and seven sync engines. | Lanes see only `sig-proto` and pasted real signatures. |
| Failure mode | Never converges; every deletion re-enters the red train. | Second-system creep and lost implicit rules. Mitigated by LOC ceilings and the ported spec below. |

**Port as executable conformance spec (rules, not code):**

| v1 archaeology | v2 form |
|---|---|
| Linear project-binding disambiguation | `sig-bind::linear::resolve()` table tests from v1 cases |
| Fail-closed MFA | Session `aal` checked in the actor; missing means deny |
| Two-party outbound writes | `CHECK (approver_id <> requester_id)` plus actor guard |
| GitHub exact-head publication fencing | Approval binds `head_sha`; any push voids it |
| GoTrue subs, Stripe customer ids, GitHub installation ids | Imported verbatim as stable keys |

**Irredeemable:** the 85 money tables, 85 Edge functions, Hatchet, Y-Sweet/Loro/Zero/NATS, 21 Zustand stores, the `G01`/`G02` hardcodes, `scripts/` (512k LOC), the 736 grep-tests and the MMO octree.

**Continuity (per-workspace flag `directory.ws.cutover_at`):**

| Surface | Mechanism |
|---|---|
| URL | `sigd` fronts `superintelligent.group`. `/app/*` goes to v2 if the workspace is cut over, otherwise it proxies to v1. Old deep links get a static 301 map. |
| Auth | Phase A: `sigd` verifies GoTrue JWTs via JWKS, so `sub` is unchanged. Phase B: import users, identities and WebAuthn credentials. The same RP ID (`superintelligent.group`) and the same GitHub OAuth client id and callback mean passkeys and OAuth survive with no re-enrolment. |
| GitHub App | Same App. The webhook URL moves to `sigd /hooks/github`, deduplicated on `X-GitHub-Delivery` and teed to v1 for workspaces not yet cut over. |
| Stripe | Same account, customers and subscriptions. Add a second endpoint deduplicated on `event.id`. At cutover, freeze v1 spend and write one `opening_balance` transfer reconciled to v1's balance. A mismatch blocks the cutover. |
| Data | Import members, bindings and open WorkItems. v1 history stays a read-only archive. Rollback means clearing the flag before the first v2 ledger post. |

## 2. Backend

### 2.1 Runtime decision

**Option 2: single-binary `sigd` with in-memory per-workspace actors over hash-partitioned Postgres. Postgres is the only dialect.**

| Option | Verdict |
|---|---|
| Per-org SQLite + async WAL shipping | Best laptop story, but async shipping gives RPO > 0 on node loss, which money cannot accept. Synchronous shipping plus placement plus handoff means writing a database. Rejected. |
| **Actors + Postgres** | v1 died of locks, triggers and RLS, not of Postgres. At 10k mutations/s coalesced, load is trivial (*est.*). Actors are disposable caches, so failover is a reload. |
| FoundationDB / JetStream / ClickHouse / TigerBeetle | No laptop story and four operational surfaces. The ledger keeps TigerBeetle's shape behind `trait Ledger` so it can be swapped later; ClickHouse can read the packs later. |

**`sigd --dev`:** supervises a bundled local `postgres` child in `~/.sig/pg` and uses a local directory as the object store. A SQLite dev backend is rejected because a second dialect is a silent fallback (Law 4).

**Write path:** an actor applies each mutation in memory and appends it to a node-level batcher. Every 5 ms or less, one transaction carries all workspaces' rows via `UNNEST`. That is about 200 transactions/s per node regardless of workspace count.

**Fencing (no clocks):**

```sql
WITH own AS (
  UPDATE ws_lease l SET seq = b.new_seq
  FROM unnest($1::uuid[],$2::bigint[],$3::bigint[],$4::bigint[]) b(ws,epoch,old_seq,new_seq)
  WHERE l.ws_id=b.ws AND l.epoch=b.epoch AND l.seq=b.old_seq
  RETURNING l.ws_id)
INSERT INTO op SELECT o.* FROM unnest(...) o JOIN own USING (ws_id);
```

A workspace missing from `own` has lost its lease, so its actor drops state and its clients get `Redirect`. A split brain cannot commit.

**Routing:** rendezvous hash over live nodes. Any node accepts the WebSocket and proxies to the owner. On deploy, the node drains, flushes, bumps `epoch` and sends `Redirect{node}`; clients resume with `Sub{since_seq}`. Target is under 200 ms per workspace (*est.*).

**Honest weakness:** a node crash loses the unflushed 5 ms. This is safe because client acks are sent only after commit.

### 2.2 Ledger (pico-USD)

Rust uses `i128`. Postgres uses `numeric(39,0)`, since `bigint` tops out near $9.2M in pico.

```sql
CREATE TABLE account(
  ws_id uuid, id uuid, kind smallint,   -- wallet|run_hold|provider_cost|revenue|suspense
  debits_pending numeric(39,0) NOT NULL DEFAULT 0, debits_posted numeric(39,0) NOT NULL DEFAULT 0,
  credits_pending numeric(39,0) NOT NULL DEFAULT 0, credits_posted numeric(39,0) NOT NULL DEFAULT 0,
  no_overdraft bool NOT NULL,
  PRIMARY KEY(ws_id,id),
  CHECK (NOT no_overdraft OR debits_pending+debits_posted <= credits_posted));
CREATE TABLE transfer(                  -- append-only, never updated
  ws_id uuid, id uuid,                  -- id = idempotency key
  kind smallint NOT NULL,               -- 0 posted | 1 pending | 2 post_pending | 3 void_pending
  debit_id uuid NOT NULL, credit_id uuid NOT NULL,
  amount numeric(39,0) NOT NULL CHECK(amount>0),
  pending_id uuid, expires_at timestamptz, run_id uuid, evidence bytea,
  PRIMARY KEY(ws_id,id),
  UNIQUE(ws_id,pending_id)              -- exactly one resolution per pending
) PARTITION BY HASH(ws_id);
```

```rust
pub struct Pico(pub i128);
pub trait Ledger: Send + Sync {
  async fn pend(&self, t: Pending) -> Result<TransferId, LedgerError>;
  async fn post(&self, pending: TransferId, used: Pico) -> Result<(), LedgerError>; // used <= pending, rest released
  async fn void(&self, pending: TransferId) -> Result<(), LedgerError>;
  async fn check_conservation(&self, ws: WsId) -> Result<(), Imbalance>; // sum debits_posted == sum credits_posted
}
```

**Tranche flow:**

1. Dispatch pends `wallet → run_hold` for one tranche (default $2, TTL 15 min).
2. `keygate` mints a `MacaroonV1` with caveats `{RunId, MaxSpendMicroUsd, Expires}`.
3. Each LLM or tool step reserves pessimistically in `journal.rs` (local `fdatasync`). **No central writes.**
4. At 80% used or at expiry, `Settle{tranche, used_pico, journal_hash}` triggers `post(used)` and the next `pend`.

This costs about one ledger write per run-minute (*est.*). If a node is lost for good, the TTL sweeper moves the tranche to `suspense` for reconciliation against the provider invoice. Exposure is at most one tranche per run on that node.

### 2.3 Telemetry

Stream bytes never touch Postgres or the actor's op log.

| Stage | Mechanism | Cost |
|---|---|---|
| Redact | `keygate` `EchoAutomaton`, with automaton state carried across deltas and `max_secret_len − 1` bytes held back so split secrets are caught | O(C) |
| Append | `sessionpipe` normalized IR into Zstd-seekable frames (256 KiB or 2 s) in `packs/{run}/{n}` | O(C) |
| Index | `run_frame(run_id, frame_no, byte_off, first_seq)`, one row per frame | O(1) per frame |
| Tail | Cursor `(run_id, byte_off)`. Live subscribers get coalesced 400 ms frames from a per-run ring buffer. | O(1) heap |
| Replay | Binary-search the frame index, then one ranged GET | O(log F + C) |

### 2.4 Symmetric execution protocol

There is one `sig-harness` binary. A hosted run is the same binary inside Firecracker or `bwrap`, dialling out. Workers hold no GitHub or LLM keys.

```rust
pub enum ExecFrame {                    // CBOR over WS /v1/exec; TS types generated from this enum
  Hello{harness: HarnessKind, proto: u16, pubkey: Ed25519Pub},
  Claim{work_item: WorkItemId, scope: Vec<PathGlob>, envelope: SpendEnvelope},
  Lease{run: RunId, fence: u64, macaroon: MacaroonV1, expires: Ts},   // server → harness
  Heartbeat{fence: u64},
  Delta{run: RunId, off: u64, ir: Bytes},                             // sessionpipe IR
  Steer{run: RunId, from: MemberId, body: String},                    // server → harness
  Cone{receipt: ConeReceipt},
  Receipt{envelope: CustodyEnvelopeV2},
  Settle{tranche: TransferId, used: Pico, journal_hash: [u8;32]},
  Revoke{reason: RevokeReason},
}
```

**Publication:** the harness pushes to a `landd` remote. `pre-receive` verifies the `CustodyEnvelopeV2` signature and the `PodLedger` fence. `landd` emits a `ConeReceipt`. `sigd` then opens the PR with a GitHub App installation token at the exact `head_sha`. Merge requires an approval bound to that SHA from a different member.

## 3. Frontend and SDK

**Decision: React 19 + Compiler, an external normalized store, and hot paths outside the framework.**

| | React 19 | SolidJS | Preact/Signals |
|---|---|---|---|
| LLM codegen accuracy | Highest (largest corpus) | Reactivity-loss footguns | React-compat edge cases |
| Accessibility primitives | React Aria / Radix | Thin | Via compat, fragile |
| Virtualization, DAG, editor | Deepest ecosystem | Partial | Via compat |
| Raw reactivity | Worst | Best | Good |

Solid's advantage disappears because the two hot paths bypass the framework. Token streams go to an imperative DOM appender, and the DAG goes to a canvas. React renders only chrome, through `useSyncExternalStore(selectEntity(id))`.

Initial load target is under 300 KB brotli (*est.*). The editor and DAG are lazy chunks.

**Ontology collapse:**

| v1 noun | v2 |
|---|---|
| Workspace, Company/VAC, Organization | `Workspace` (the single tenant and billing row) |
| Team | `Member.role` |
| Project (dual-modeled) | `Project{binding: Linear \| Native}` |
| Objective, TBD/Intent | `WorkItem{kind, intent, parent}` |
| Swarm | A view: the Runs under one WorkItem |
| Pod | `Run.executor` |
| Locus | `Lease.scope` path globs |

The six chat surfaces become one `<ThreadPanel subject={WorkItemId | RunId}>`. A thread is 1:1 with a WorkItem, run stream entries interleave, and steering is a message addressed to a live Run.

**Client mechanics:**

- **Markdown cursor:** state is `{committedOff, openBlock, fenceState}`. Closed blocks are frozen DOM. A delta appends a text node to the open block and re-parses inline spans on the current line only. Cost is O(|Δ|), with no prefix rescans.
- **Store:** `Map<Id, Entity>` plus ordered indexes with binary insert. Mutations are optimistic with a pending queue rebased onto server deltas. The server is authoritative; there are no CRDTs. Descriptions use field-level last-writer-wins with a base version.
- **Persistence:** an OPFS append-only delta log plus snapshot in a Worker. Boot reads the snapshot and tail, then sends `Sub{since}`. Without OPFS, the client boots cold from a server snapshot, with no IndexedDB fallback.
- **One WebSocket.** Topics are `ws:{id}` (graph rows), `item:{id}` (thread) and `run:{id}` (stream):

```ts
type C2S = {t:'sub',topic:Topic,since:Cursor} | {t:'unsub',topic:Topic} | {t:'mut',id:MutId,op:Op};
type S2C = {t:'delta',topic:Topic,seq:number,ops:Op[]} | {t:'ack',id:MutId,seq:number}
         | {t:'nack',id:MutId,why:Reject} | {t:'stream',run:RunId,off:number,ir:Uint8Array}
         | {t:'presence',topic:Topic,who:MemberId[]} | {t:'redirect',node:string};
```

**SDK:**

```ts
import { connect } from '@superintelligent/sdk';
const sig = await connect({ token: process.env.SIG_TOKEN });
const lease = await sig.claim('WI-123', { scope: ['src/**'], maxUsd: 5 });
lease.onSteer(m => agent.inject(m.body));
for await (const ev of agent.run(lease.intent, { llm: lease.llm })) lease.emit(ev);  // lease.llm = keygate proxy
await lease.publish({ branch: 'sig/wi-123' });   // landd cone → PR → signed receipt
```

The CLI is `sig claim | run --harness claude|codex|agy | tail <run> | receipt <run>`. The MCP tools are `sig_claim`, `sig_emit`, `sig_steer_poll` and `sig_publish`.

## 4. Package map and 14-day plan

| # | Package | Ceiling | Depends on | Owns |
|---|---|---|---|---|
| 1 | `sig-proto` | 2.5k | none | Ids, `Op`, `ExecFrame`, client frames, TS codegen |
| 2 | `sig-ledger` | 3k | proto | `Ledger`, sweeper, conservation |
| 3 | `sig-core` (+ `sigd` binary) | 11k | proto, ledger | Actors, batcher, fencing, gateway, approvals |
| 4 | `sig-exec` | 6k | proto, `keygate`, `sessionpipe`, `landd` | Exec server, `sig-harness`, sandbox drivers, packs |
| 5 | `sig-bind` | 5k | proto | Auth, GitHub App, Linear, Stripe, webhooks |
| 6 | `@superintelligent/sdk` | 4k | proto (generated) | TS client, CLI, MCP |
| 7 | `web` | 30k | sdk | Cockpit |

Total is at most about 62k LOC, or 3.7% of v1. `obb` gates every package with the implementation / test / `#tooth` split and `JudgeReceipt`s.

```rust
pub trait SandboxDriver { async fn spawn(&self, lease: &Lease, image: ImageRef) -> Result<SandboxHandle, ExecError>; }
pub trait Binding { async fn resolve(&self, ws: WsId, ext: ExternalRef) -> Result<ProjectId, BindError>; }
pub trait Publisher { async fn open_pr(&self, run: RunId, head: Sha, cone: &ConeReceipt) -> Result<PrRef, PubError>; }
```

**Lanes** (cone-disjoint by package; hbox and bb2 builds run under `swarm-build`; tests are always filtered):

| Lane | Machine | Cone | `#tooth` (planted fault must go red) |
|---|---|---|---|
| L1 proto | Mac | `sig-proto` | Reordered enum variant breaks the TS decode golden |
| L2 ledger | persvati | `sig-ledger` | One-sided transfer; double post of one pending |
| L3 actor/store | bb2 | `sig-core/actor,store` | Stale-epoch writer commits |
| L4 gateway/sync | bb2 | `sig-core/gateway` | Dropped `seq` goes undetected on resume |
| L5 exec/stream | hbox | `sig-exec` | Secret split across deltas reaches a pack |
| L6 publish | hbox | `sig-exec/publish` + landd seam | PR opened on a stale `head_sha`; non-SIG repo rejected (`G01` regression) |
| L7 bind/auth | Mac | `sig-bind` | Self-approval accepted; MFA-absent session allowed; non-`SUP-` Linear key rejected (`G02` regression) |
| L8 sdk/CLI/MCP | Mac | `sdk` | Harness continues after `Revoke` |
| L9 web | Mac (Playwright) | `web` | Long task over 16 ms at 100 tok/s; full re-parse on delta |

| Day | Gate |
|---|---|
| 1–2 | L1 freezes `sig-proto`. All other lanes get the real signatures pasted in. |
| 3 | persvati baseline: batcher mutations/s, fanout p99, ledger transfers/s. This replaces every *est.* above. |
| 5 | Walking skeleton on `sigd --dev`: claim, fake harness, stream, thread. |
| 7 | Real Claude Code and Codex harnesses via the SDK; keygate tranche settles; conservation is green. |
| 9 | External repo: landd cone, PR, `CustodyEnvelopeV2` receipt. |
| 11 | Linear binding, two-party approval, Stripe top-up, hosted `bwrap` sandbox on the same protocol. |
| 12 | Load test on persvati: 50k stream events/s and 10k mutations/s across 3 nodes, with a rolling deploy and node kill. An adversarial audit reads every tooth statement. |
| 13 | Dry run with internal strangers; fix only what blocks the path. |
| 14 | **ALPHA-01 GP-02:** two real strangers, an external GitHub repo and an external Linear org complete steps 1–7, timed against the 15-minute target. |

## 5. Red-team of this design

| Risk | Why it is real | Counter |
|---|---|---|
| Postgres as single authority | One primary is one blast radius | Hash partitions leave a path to sharding by `ws_id`; nothing crosses workspaces except the directory |
| Hot workspace | One actor is one core | Streams bypass the actor; split runs into child actors only when measured |
| No CRDT | Concurrent long-form edits lose data | Field-level LWW with a conflict prompt; revisit only if the editor becomes core |
| Tranche exposure | A lost node leaves `suspense` balances | Bounded by tranche size and reconciled to the invoice |
| Bundled Postgres in dev | Heavier than SQLite | Accepted, because one dialect matters more than install size |
| 14 days | L6 and L7 depend on external APIs | They start on Day 1 against real sandboxes, never mocks |

( •̀ᴗ•́ )و