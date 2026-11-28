# SIG Stage 0 architecture decision

Build `sig-v2` as a clean top-level workspace. Cut over **one organization at a time**, with exactly one authority for each organization. Choose **Option B**. PostgreSQL commits claims, approvals, money, and replayable workspace changes. Rust room actors distribute committed changes and handle ephemeral presence. Agent output takes a separate path from runner to trace storage. Ship the same `sigd` binary and schema on a laptop and in production.

The first milestone is an external customer opening a governed PR. The second is proving what happens when SIG crashes **after GitHub accepts the PR but before SIG records its number**. Both belong in the first week. That failure crosses more of the actual product than a dashboard demo does.

## 1. Replace the runtime, preserve customer continuity

A strangler inside `build/hot` inherits a queue whose offered verification work already exceeds capacity by 23.3%. Even an isolated new route can lose `work_item_id` through an old adapter, trigger project-wide locking, or publish through an unfiltered subscription. Conversely, a greenfield team can spend fourteen days designing a vocabulary and then discover that changing GitHub Apps requires every customer to reinstall. Preserve provider identities and observed behavior. Give the new runtime independent CI, storage, and deployment.

| Boundary | Cutover protocol |
|---|---|
| Identity | Keep GoTrue issuer, OAuth clients, callbacks, passkey RP ID, and SSO configuration. Map verified `(issuer, subject)` to a stable principal. Preserve provider identity links. Never join accounts by email. Require fresh authentication for approval. |
| URLs | Keep the customer origin. Resolve old workspace/project/issue URLs through an imported immutable alias map. Route reads and writes by organization ownership epoch. Redirect bookmarks only after authorization. OAuth callbacks and webhook URLs stay stable. |
| Webhooks | One ingress verifies signatures against original bytes, durably inserts `(provider, endpoint, delivery_id, body_hash, payload_ref)`, then acknowledges. Resolve installation/team/customer through binding records. Quarantine ambiguous bindings. Re-fetch canonical provider state on reordered notifications. Deduplicate Stripe business effects independently of delivery IDs. |
| Stripe | Preserve customers, subscriptions, prices, invoice IDs, and original idempotency keys. Import open invoices and outstanding holds by reference. Assign each billable period and operation one writer. Reconcile provider totals, currency, and rounding residuals before enabling charges. |
| Data | Import memberships, workspaces, projects, work items, threads, active bindings, open runs and monetary obligations from a consistent snapshot. Replay changes through a recorded source watermark. Drain or explicitly fence old runs. Freeze tenant writes, drain inbox, compare ID sets, role mappings and per-account balances, then atomically advance routing epoch. Old writers must reject that epoch before reopening traffic. |

Before the first new write, rollback is a routing change. Afterward, freeze and replay a verified reverse mapping or repair forward. Keep immutable legacy history readable. An unexplained cent, orphan owner, or unrevoked legacy writer blocks that tenant’s cutover. A new external organization needs none of the historical import machinery.

## 2. Authority, distribution, and failure physics

Run `sigd --dev` with managed local PostgreSQL, filesystem objects, loopback keygate and the production migrations. Offline development uses explicit fixture adapters. Real GitHub and Linear acceptance requires those providers. Option A makes local operation attractive, but asynchronously shipping SQLite WAL leaves an acknowledged-loss interval. Safe promotion additionally needs exclusive volume ownership, a fencing authority and recovery of the last acknowledged offset. Cross-workspace organization credit then needs allocation or distributed settlement. Option C buys specialized engines before identifying a bottleneck that justifies their recovery, backup and version-skew matrix.

Use 24 logical tables across organization-routed PostgreSQL shards:

```text
principal org member workspace project item thread_entry binding alias
run claim approval artifact receipt command delta inbox outbox
account transfer resolution tranche usage_evidence checkpoint
```

Keep provider routing and principal lookup in a small control partition. Colocate all monetary accounts for one organization. Hash partitioning inside one PostgreSQL instance provides maintenance isolation only. **Independent primaries** supply additional write capacity. Use bounded connection pools, transactions with deterministic account lock order, and batched `UNNEST` inserts for independent commands. Reads never update access timestamps. No triggers or advisory locks.

```sql
-- org-scoped keys and references throughout; abbreviated column declarations
command(org, principal, mutation_id, request_hash, result, PRIMARY KEY(org,principal,mutation_id))
claim(org, item, run, fence bigint, expires_at timestamptz, PRIMARY KEY(org,item))
delta(org, sync_group, seq bigint, mutation_id, patch bytea, PRIMARY KEY(org,sync_group,seq))
account(org, id, available numeric(39,0), reserved numeric(39,0), PRIMARY KEY(org,id))
transfer(org, id, debit, credit, amount numeric(39,0), PRIMARY KEY(org,id))
resolution(org, transfer_id, posted numeric(39,0), voided numeric(39,0),
           evidence_root bytea, PRIMARY KEY(org,transfer_id))
```

**Money.** Rust uses `struct Pico(i128)` with checked arithmetic. SQL domains constrain signed values to i128 bounds, transfers to positive amounts, and distinct debit/credit accounts. One transaction creates a pending transfer and moves its amount from payer available to reserved, conditional on sufficient funds. Resolution requires `posted + voided = amount`, both nonnegative. `post_pending` credits the payee, `void_pending` restores the remainder, and together they consume the reservation exactly once. A unique resolution references the original transfer. Every transaction preserves the sum of available plus reserved balances across all accounts, including clearing accounts. Restrict balance writes to the ledger transaction interface. Rebuild balances independently from transfers and resolutions.

Reserve $1–$5 per keygate tranche. Issue `MacaroonV1` restricted to run, fence, broker audience, expiry, operations and `MaxSpendMicroUsd`. Keep the exact pico balance at the broker. Round the capability ceiling down to whole micro-USD. Only one broker incarnation can spend a tranche. Before forwarding a call, durably reserve its maximum billable usage at a pinned tariff, including output limits. Persist call ID and final metering evidence. No OLTP round trip per 300 ms step. Refill asynchronously. On crash, fence the broker, recover its journal and reconcile provider usage. Expiry stops admissions. **Unknown charges remain reserved** until evidence resolves them. A local `fdatasync` cannot survive permanent disk loss. Require replicated journal durability before external spend where that failure is in scope. Measure that latency separately.

**Workspace.** An actor indexes subscribers by `SyncGroup` and membership bitmap. A transaction checks membership and current fence, records command result, advances the group sequence and appends the patch. Same mutation ID with different bytes is an error. Confirm only after commit. Use database time for expiry and increment fence on every regrant. Presence and speculative previews can meet a <5 ms local target. Durable claim latency includes commit. Reconnect with per-group cursors. Revocation invalidates subscriptions and queued sends before further delivery. Use `yrs` updates for bounded shared text documents and per-property LWW registers ordered by server sequence for canvas geometry. Snapshot off the interaction path.

**Telemetry.** `sessionpipe` normalizes runner bytes, `cv` tails by offset. Append redacted, numbered frames to an NVMe ring and pack independently compressed seekable blocks into immutable objects with offset indexes and hashes. A live cursor may lead the durable cursor. Runner retains frames until the durable acknowledgement, retransmitting by `(run, epoch, offset)`. Never overwrite unacknowledged data. Backpressure or explicitly stop a run at spool quota. Store only artifact roots and checkpoints in SQL.

| Sizing assumption | Consequence to verify on fleet |
|---|---|
| 50k frames/s × 512 B | 25.6 MB/s raw, 92 GB/hour. At assumed 3:1 compression, 30.7 GB/hour before replication. Ten minutes of raw outage buffer needs 15.4 GB. Five viewers per stream imply 128 MB/s payload egress. |
| 10k users × five streams × 2.5 Hz | Upper corner is **125k frames/s**. Repeat tests at 64 MB/s ingress and 320 MB/s five-viewer egress. Bound queues per subscriber and resume slow readers by offset. |
| 10k mutations/s, eight primaries, batches of 16 | Average 1,250 mutations/s and 78 batch commits/s per primary. At assumed 2 KiB WAL/mutation, 20.5 MB/s aggregate before replication. Measure WAL amplification, vacuum lag, fsync tails and skew. A single hot group still serializes. |
| Gateway seed at 0.15 ms CPU/request | 10k requests/s consumes 1.5 cores for seed work alone. Benchmark authorization, serialization, TLS, compression and fanout independently. At 10k rooms × 64 KiB baseline, actor memory is 625 MiB before indexes and queues. |

## 3. Runner and publication trust

Both `sig connect` and a hosted supervisor initiate outbound TLS WebSockets. JSON-RPC controls and binary trace frames share the connection with independent flow-control windows.

```rust
struct Lease { org: Uuid, item: Uuid, run: Uuid, fence: u64, expiry_ms: i64 }
struct Command { id: Uuid, lease: Lease, expected_rev: u64, body: Action }
// Binary header, network byte order
// kind:u8 | version:u8 | run:16B | epoch:u64 | offset:u64 | len:u32 | payload
```

Negotiate `hello/resume → claim → grant → start → frame/ack → propose → verify → publish → approve → merge → settle`. Allow `steer`, heartbeat and cancellation during execution. Bind the macaroon to the authenticated supervisor and keep provider keys in keygate. Use Firecracker for mutually untrusted hosted tenants, cgroup v2 limits and deny-by-default egress. Reserve `bwrap` for explicitly trusted local execution. Authenticate Unix proxy peers with `SO_PEERCRED` plus a run-bound session. BYO machines control their own filesystem and can fabricate local observations. Label runner assertions by origin.

The broker exposes typed, repository-scoped operations. It never hands an agent a reusable GitHub credential. Leak filtering supplements destination and operation controls. Independently verify the base/head tree, run `landd` cone checks, and sign `CustodyEnvelopeV2` over immutable evidence. Publish through a durable outbox using a deterministic branch and operation ID. After an ambiguous timeout, inspect GitHub for the expected head and PR before retrying. Approval binds distinct authenticated requester/reviewer principals, head SHA and receipt digest. Head changes invalidate approval. Merge against the expected SHA, then read back the merged identity. Customer branch protection must cover publication paths outside SIG for repository-wide enforcement.

## 4. Client and SDK

Choose React 19 with `useSyncExternalStore` per entity/field and Vite/Rolldown. Solid and Preact signals can both meet fine-grained invalidation requirements. React lets Stage 0 use ordinary component tooling while keeping subscriptions measurable. Canonical ownership is `Organization → Workspace → Project → WorkItem → Run`. Thread entries belong to work items. PRs, artifacts, receipts, approvals and cost reference runs.

| Interaction | Implementation and falsifier |
|---|---|
| Streaming markdown | Worker consumes each byte once, retaining lexer state and a bounded open block. Append text nodes once per animation frame. Virtualize sealed blocks and tool cards. Define streaming markdown semantics for unresolved references and oversized blocks. Count bytes parsed while doubling transcript history. |
| Cold start | Paint cached bounded first viewport and cursor, then page by indexed key. IndexedDB worker commits changed records and cursor atomically. First-ever boot fetches a bounded snapshot. Kill during persistence and compare resumed graph with server replay. |
| 10k-item board/DAG | Fixed viewport budget, indexed pages, one transform for drag preview, bounded visible edges. Resolve target and commit rank at drop. Defer layout changes outside pointer frames. Instrument DOM writes and frame intervals at 100 tok/s. |
| Complexity and size | Strict history-independent work requires bounded keys, viewport, documents and subscribers per fanout shard. Ordinary B-tree lookups cost `log N`, delivery costs at least recipient count. Report these terms explicitly. Gate initial Brotli JS at 300 KB, local apply at 1 ms, frame at 16 ms, fanout at 50 ms plus RTT and incremental build at 1 s. Lazy-load editor, DAG and trace viewer. |

```ts
interface Sig {
  graph(group: string, cursor?: string): AsyncIterable<Delta>
  claim(item: string, envelope: Envelope, id: string): Promise<Lease>
  connect(lease: Lease, harness: Harness): Promise<ReceiptRef>
  steer(run: string, instruction: string, id: string): Promise<Ack>
  approve(receipt: ReceiptRef, head: string): Promise<Decision>
  receipt(run: string): Promise<VerifiedReceipt>
}
```

CLI and MCP expose these same operations with schema-generated inputs. Agent credentials lack approval authority. Interactive approval requires the reviewer’s human session.

## 5. Build boundary and fourteen-day decision

Six packages, **28k maximum first-party source LOC**, including handwritten adapters. Pin external crates by commit. Keep `CustodyEnvelopeV2` as the existing wire type. Use upstream 50–200-line patches only for demonstrable missing seams.

| Package | Ceiling | Dependencies and contract |
|---|---:|---|
| `sig-protocol` | 2k | Leaf. Wire types, canonical bytes, generated TS schema |
| `sig-state` | 6k | Protocol. `Authority::apply(Command)`, ledger and migrations |
| `sig-runner` | 4k | Protocol, keygate, sessionpipe/cv. `Harness::execute(Lease)` |
| `sigd` | 6k | State, protocol, landd, gateway seed. Routing, rooms, provider reconciliation |
| `@superintelligent/sdk` | 3k | Generated protocol. SDK, CLI and MCP |
| `sig-web` | 7k | SDK. Normalized subscriptions and customer surfaces |

Eight parallel lanes pair authority/ledger and replication/load on `bb2`, runner/custody and provider/cutover on `hbox`, client and stranger-path automation on Mac, and protocol/fault judging and isolated benchmarks on `persvati`. Reserve exclusive benchmark windows. `obb` separates implementer, executable test and planted-fault judge.

| Day | Integrated exit |
|---:|---|
| 1 | Freeze wire fixtures, ontology, external acceptance script and dependency budgets. |
| 2 | Boot local stack. Resolve two real identities and bind an external installation. |
| 3 | Claim from CLI and browser. Race two claimants and reject stale fences. |
| 4 | Run both supervisors against one protocol fixture. Stream and resume by offset. |
| 5 | Reserve tranche, meter calls, post partial spend and void remainder. Crash at each transition. |
| 6 | Publish external PR. Kill dispatcher after provider success and recover the same PR. |
| 7 | Verify cone, signed receipt and independent approval. Reject changed head and requester approval. |
| 8 | Bind non-`SUP-` Linear project. Replay duplicated, reordered webhooks through cutover ingress. |
| 9 | Exercise snapshot migration, held funds, URL aliases and tenant freeze under concurrent writes. |
| 10 | Measure cold boot, browser frames, local apply, bundle and incremental build on Mac. |
| 11 | Sweep 25k/50k/125k frames/s and 2k/10k mutations/s, reporting saturation and hot-tenant tails. |
| 12 | Partition broker, revoke reviewer, exhaust ring and restart primary. Judge each planted fault against a live binary or browser. |
| 13 | Rehearse from an empty customer account. Fix first-run friction and rerun affected boundaries. |
| 14 | **GP-02** observes two unassisted humans, customer repo/team, real agent PR, independent approval, merge, replayable receipt and exact settlement. Record elapsed time, evidence roots and residual holds. |

Two humans establish one end-to-end acceptance case. Establishing the **<15-minute median** requires repeated independent stranger cohorts. Report that distribution separately from the investor demonstration and publish measured capacity beside the sizing assumptions.