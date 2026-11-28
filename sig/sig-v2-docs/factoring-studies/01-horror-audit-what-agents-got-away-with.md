# What autonomous lanes got away with in SIG v2

**Start with the records that tell a retry its work is done.** The SDK can remember an event it failed to fold. SQLite can checkpoint a search index past a missing document. Two outbound adapters record delivery only after the remote call. All three can look healthy on the second attempt. Findings 01, 03 and 07 identify the write that must move.

## Scope and evidence

The source sweep covered **380,157 physical lines** across 474 Rust files in crate `src/` directories (263,995 lines), 307 web TS/TSX files (87,309) and 79 SDK TS files (28,853). A separate search covered 83 Rust files with a `/tests/` path component, 30 TS package test files and 53 web test files. Nested crate tests overlap the source count. The scan used ripgrep for calls and consumers, ast-grep for syntax shapes and Python for line inventories and exact trimmed-line clone matching. Manual traces and six in-memory Bun probes used source copied outside the checkout. No live PG19, browser or external delivery was exercised.

**All source ranges refer to commit `2c97f866e9f7fd306b7b3f6729cde4302a2313f8`, inclusive, relative to the repository root.** They were matched back to the code inspected in the November 25 working tree so citations survive concurrent moves. One earlier finding was repaired during the study and is marked in its heading. The deployed frequency of the other error paths is unknown. The ledger ranks observed behavior and reachable failure paths.

| Literal search in audited trees | Rust across crates | SDK source | Web source |
| --- | ---: | ---: | ---: |
| `#[allow(` | 96 | — | — |
| `.unwrap_or_default()` | 368 | — | — |
| `let _ =` | 701 | — | — |
| `.ok()` | 863 | — | — |
| `as unknown as` | — | 9 | 5 |
| `sig-allow-empty-catch` | 5 | 12 | 9 |
| `workspace_snapshot(` | 124 | — | — |

Counts include comments, embedded programs and tests. For example, `let _ = load_workspace_tx(&tx, ws_id)?` propagates failure, while `let _ = self.index_effect(ws_id, effect)` discards it. P0 covers authority, custody or correctness. P1 covers divergent implementations, hot-path costs and proof gaps. P2 covers UI and structural debt. **−LOC** estimates net production lines, or test lines where marked. Estimates overlap. Clone lengths count identical trimmed lines, excluding blanks and comment-led lines.

**Review by failure category.** Compatibility and twins 14, 18, 26–29, 38, 40–41. Dropped errors and lint gaps 01–05, 07–08, 17, 19, 33, 35. Test gaps 13, 30–33, 37, 39. Hot-path cost and retention 19–26, 28, 34, 42. UI-to-store traces 12, 34–36. Backend divergence 07, 09–10, 14–15, 18, 22, 26–27. Copy-paste and file splits 26, 29, 38–40.

## P0 · Correctness, custody and recovery

### 01 · The SDK can acknowledge an event it failed to fold

`packages/sdk/src/effect/live-layer.ts:209–215, 356–364` `packages/sdk/src/store.ts:239–259`

```typescript
const last = batch[batch.length - 1]!;
if (last.seq > contiguousSeq) contiguousSeq = last.seq;
if (applyToStore) store.applyEventsBatch(batch);
void emit.chunk(Chunk.fromIterable(batch));
```

The live receiver checks that `seq` is a number, casts the object to `WorkspaceEvent` and advances its cursor before the store succeeds. The store remembers the op ID and advances its head before iterating effects. In a source probe a malformed next event threw at head 1. A corrected retry with the same ID returned false. An earlier effect can also remain applied after a later effect fails.

**Repair.** Validate the entire event before changing state, or stage its effects. Commit the head, op ID, optimistic acknowledgement and transport cursor together. Reuse the decoder for HTTP catch-up. Test a failing second effect followed by a corrected retry. **−LOC 0.**

### 02 · Reading a permissions record can silently install the default landing policy

`crates/sigd/src/governance_and_tattler_api.rs:68–83, 232–239`

```rust
if let Ok(Some(row)) = state.store.get_workspace_record(ws_id, PERMISSIONS_COLLECTION, PERMISSIONS_RECORD_ID) {
    if let Ok(cfg) = serde_json::from_str::<WorkspacePermissionsConfig>(&row.payload_json) { return cfg; }
```

A read error and an undecodable existing permissions row both reach the fresh-workspace constructor. Its default permits member landing. The member landing check uses that value, so a stored prohibition loses its effect at this check. Other landing gates still apply. The loader also computes role spend ceilings from an optional budget read.

**Repair.** Return a store result. Construct defaults only for a successfully confirmed absent row. Propagate lookup and decode failures through mutation callers. Exercise a restrictive config, a missing config and an unreadable existing config, then read back merge state. **−LOC 0–10.**

### 03 · Notification and Zulip sends cross the durable boundary in the wrong order

`crates/sigd/src/facets_api.rs:598–619` `crates/sigd/src/facets_api/zulip_outbound.rs:127–150`

```rust
if s.store.get_workspace_record(ws_id, ZULIP_OUTBOUND_DELIVERIES_COLLECTION, &receipt_id).ok().flatten().is_some() { tally.skipped += 1; continue; }
let (outcome, http_status, remote_message_id, error_code) = match deliver_zulip_message(&client, &url, &cfg.bot_email, &key, message).await {
```

Both delivery loops treat an unreadable receipt as absent. They send HTTP, then record success. A crash after the remote acknowledgement leaves a retry unable to distinguish an unsent item from one already visible to the recipient. Two reconcilers can also see the same absence. Clean second-pass deduplication cannot resolve either case.

**Repair.** Reserve the target/message identity and frozen payload transactionally before sending. Bind completion to the reservation. Use recipient idempotency where supported and persist an ambiguous outcome otherwise. Share the delivery transition across both handlers. Interrupt the local receipt write after remote acknowledgement. **−LOC 15–45.**

### 04 · Facet cursors can move backwards and keep the wrong projection metadata

`crates/sigd/src/facets_api.rs:156–162, 527–549` `crates/sig-facet/src/lib.rs:53–63` `crates/sig-store/src/store/queries.rs:202–232`

```rust
let cur = FacetCursor { ws_id: ws_id.to_owned(), facet: facet.to_owned(), acked_seq: acked_seq.max(load_cursor(s, ws_id, facet).acked_seq), state_json, updated_at_ms: now_ms() };
```

The maximum is computed across separate read and write operations. Two writers can read one old cursor and write their advances in descending order. Even sequentially, a stale caller can pair the higher stored sequence with its older state_json, including a Matrix projection digest. A malformed row or failed read instead becomes an initial cursor.

**Repair.** Use the existing transactional update_workspace_record closure to compare and replace the entire sequence/metadata pair. Serialize deliberate resets. Preserve the newer pair on stale writes, and reject unreadable existing records. Test two writers completing out of order. **−LOC 0–8.**

### 05 · Zulip can render the original body when the retraction overlay cannot be read

`crates/sigd/src/facets_api.rs:174–181, 184–189` `crates/sig-facet/src/zulip/messages.rs:247–270`

```rust
let mut effective_body = msg.body_md.clone();
if let Some((rev_body, retracted)) = latest_revisions.get(&msg.msg_id) {
    if *retracted {
        continue;
```

A failed revisions query becomes an empty vector. An individual decode error drops that revision. The Zulip projector starts with the original body and suppresses it only when a matching retraction is present. An otherwise successful view can therefore show withdrawn text. Moves and redirects have the same missing-data convention.

**Repair.** Project effective messages and overlays at one explicit store sequence. Return the collection and record ID on decode failure. Reuse that projection for chat consumers. A retracted message with an unreadable revision must never yield its former body in a successful response. **−LOC 15–35.**

### 06 · A V1 receipt returns a V2-sized “committed tuple”

`packages/prover/src/custody.ts:139–151, 162–209, 330–345, 441–456`

```typescript
judgment_summary: buildJudgmentSummary(tuple, effectivePkHex, domainTag),
committed_tuple: tuple,
```

Legacy serialization signs 15 fields. Both offline verifiers return the full current tuple after successful V1 verification, including diagnostic text, conflict paths and sequence that appear only in the current preimage. The cryptographic check can be correct while the API overstates exactly which information those bytes attest.

**Repair.** Derive signing bytes and returned signed fields from the same versioned projection. Keep legacy verification and report unsigned metadata separately. Assert the exact field set for a genuine receipt of each version. **−LOC 20–45**, overlapping with finding 29.

### 07 · SQLite can persist a search watermark for effects that never reached the index

`crates/sig-store/src/store/commands.rs:329–365` `crates/sig-store/src/store/queries.rs:74–116` `crates/sig-store/src/store.rs:839–857, 870–894`

```rust
for effect in &event.effects {
    let _ = self.index_effect(ws_id, effect);
}
```

The SQLite command commits, releases the writer and discards search-index errors. Flush persists the search index but records database heads as its watermarks. Reopen accepts a matching head and a nonempty index, so a missing item can survive restart. Flush can also interleave between commit and indexing. PostgreSQL has an applied cursor and read-time event catch-up.

**Repair.** Reuse the cursor-based consumer on SQLite. Persist the actual applied position with its index generation. Keep command durability independent of search, then catch up or report lag on reads. Interrupt indexing in a nonempty workspace, flush, reopen and query the missing term. **−LOC 30–65.**

### 08 · A committed event can disappear between the store and its trigger

`crates/sigd/src/programs/triggers.rs:12–49, 296–321, 438–449` `crates/sig-store/src/live.rs:26–47`

```rust
Err(tokio::sync::broadcast::error::RecvError::Lagged(_)) => continue,
```

On a lagged bounded broadcast receiver the listener resumes after the missing rows. Its trigger window also returns false for both duplicates and fresh work above the per-minute limit. The dispatcher includes workflow resumption on a durable human answer. The answer can survive while the notification that would resume work disappears.

**Repair.** Wake a durable log consumer from broadcasts. Record each eligible effect’s disposition before advancing its cursor. Queue or explicitly refuse excess work, and retain the origin filters. Key admission by program, event and effect ordinal. Test lag and restart between admission and scheduling. Durable queuing may add code. **−LOC 0.**

### 09 · Browser readiness overlooks a depleted grant attached to a run

`crates/sig-store/src/readiness/gates.rs:219–241, 837–852` `packages/sdk/src/readiness.ts:302–312, 665–705` `apps/web/src/runtime/worker-bridge.ts:60–66` `crates/sigd/src/core_api/host.rs:602–615`

```rust
&& g.held_nd
    .0
    .saturating_add(g.settled_nd.0)
    .saturating_add(g.unknown_liability_nd.0)
    >= g.ceiling_nd.0
```

Rust totals held, settled and unknown liability against a grant ceiling, follows ledger entries to runs and blocks the affected active run. The browser worker calls a TS evaluator whose corresponding condition consults only workspace exhaustion. With workspace headroom and an exhausted linked grant, the replica can omit the host’s budget blocker at the same event head.

**Repair.** Project exhausted-grant membership by run. Use it in both evaluators, or consume the server invalidation where the local inputs are unavailable. Compare reports for a healthy workspace and a single grant exhausted by unknown liability. **−LOC 0.**

### 10 · The TypeScript money boundary loses valid Rust nano-dollars

`crates/sig-proto/src/lib.rs:66–74` `packages/sdk/src/types/core.ts:27–33` `packages/sdk/src/store-delta.ts:148–160` `packages/sdk/src/readiness.ts:302–311`

```typescript
this.runCount++;
this.totalSpentNd += next.spent_nd;
```

Rust stores signed 64-bit nano-dollars. The SDK aliases the unit to number. Adding two exactly representable spends of 9,007,199,254,740,992 and 1 in the actual aggregate returned 9,007,199,254,740,992. JSON parsing can also round a single nonrepresentable wire value. The demonstrated loss is in client accounting and comparisons.

**Repair.** To preserve the existing i64 domain, version money on the wire as decimal strings, accept safe historical numbers, and aggregate with bigint. Round at display. Test adjacent values and a total crossing the precision boundary. **−LOC 0.**

### 11 · Starting a daemon declares every visible running program interrupted

`crates/sigd/src/main.rs:1189–1197` `crates/sigd/src/programs/mod.rs:376–392, 400–425, 853–875`

```rust
if rec.state == ProgramRunState::Running {
    rec.state = ProgramRunState::Interrupted;
```

Startup scans all visible workspaces, marks each running record interrupted and assigns a finish time. The transition has no expired lease or instance-owner predicate. Under shared PostgreSQL a new daemon can interrupt the durable record of a surviving peer. Even if the write fails, it warns and installs the changed record in its own map.

**Repair.** Make hydration read-only. Claim abandoned runs using a durable owner generation, lease and conditional transition. Preserve durable state when recovery fails. Start a second daemon against a live lease, then expire the lease and check exactly one interruption. **−LOC 0–15.**

### 12 · Save Program enables the program and replaces its trigger subscriptions

`apps/web/src/components/ProgramsStudioCard.tsx:203–215, 530–540` `apps/web/src/state/workspace/program-actions.ts:86–92` `packages/sdk/src/client/programs-and-views.ts:83–87` `crates/sigd/src/programs/routes.rs:139–165` `crates/sigd/src/programs/mod.rs:362–373, 500–526` `crates/sig-store/src/store/queries.rs:174–195`

```rust
enabled: req.enabled,
seeded: existing.as_ref().is_some_and(|e| e.seeded),
trigger_effects: req.trigger_effects.unwrap_or_else(|| default_trigger_effects(&compiled)),
```

For a workspace-authored program, Save sends `enabled=true` and omits trigger subscriptions. The handler reconstructs and persists the record with compiled default subscriptions. Editing a disabled hourly trigger can enable it and remove its schedule in one save. Git-bound programs are refused earlier.

**Repair.** Preserve enabled state and subscriptions on source-only edits, resolving omitted fields within the store update. Set defaults on creation and make activation explicit. Save a disabled hourly trigger through the UI, then read back source, schedule and enabled state. **−LOC 0–8.**

## P1 · Divergent implementations, expensive reads and weak tests

### 13 · The verification ladder reports three passing stages for a missing repository

`packages/sdk/src/effect/transport.ts:522–541` `packages/sdk/src/effect/sim-layer.ts:298–301` `packages/sdk/test/effect-sdk.test.ts:625–646`

```typescript
status_chip: { state: 'verified_green', repo_id: repoId, rev },
```

In a copied SDK store containing no repos, an absent repo and absent revision returned verified_green and three passing stages. The snapshot ID hashes the input strings and store head. No revision is resolved, stage executed or receipt read. Sim exposes this projection through the normal backend interface.

**Repair.** Remove the unconditional receipt constructor. Replay stage evidence bound to repo, revision and input digest, or return a capability error. Exercise a missing repo and a failing stage in the backend substitution test. **−LOC 12–20.**

### 14 · Demo, Sim and the host assign different meanings to the same claim command

`packages/sdk/src/demo-commands.ts:188–203` `crates/sig-store/src/decider/tasks_runs.rs:326–365` `packages/sdk/src/effect/sim-layer.ts:130–145`

```typescript
...task, assignee_id: cmd.args.assignee_id, claim_fence: task.claim_fence + 1,
claim_expires_ms: now + Math.max(1_000, cmd.args.ttl_ms),
state: task.state === 'todo' || task.state === 'triage' ? 'in_progress' : task.state, updated_seq: seq,
```

The demo reducer checks conflicting live holders, increments the fence and clamps TTL to at least a second. Rust also validates the assignee, a positive TTL up to 24 hours, triage authority and terminal state. The actual demo reducer emitted a new fence and 1,000 ms lease for a completed task with zero TTL. Sim shares the demo service.

**Repair.** Derive pure validation and effects from the claim transition contract. Keep independent Rust/TS cases for a valid 1 ms lease, terminal task, conflicting assignee and expired holder. Delete duplicate validation once both produce the same effects and refusals. **−LOC 8–18.**

### 15 · The deterministic clock stops at the command boundary

`packages/sdk/src/effect/sim-layer.ts:103–117, 130–145, 207–220` `packages/sdk/src/demo-commands.ts:40–48, 188–201` `packages/sdk/src/demo-engine/seed-fixtures.ts:88–97`

```typescript
const now = Date.now();
```

Sim provides virtual time to Effect timers and a separate server store to the demo host. The command reducer timestamps from Date.now(), as does default event emission. Rerunning the same command tape on a different date changes domain timestamps. Advancing the simulated clock alone need not expire a lease evaluated against wall time.

**Repair.** Add a clock to the existing host interface. Supply universe time in Sim, browser time in Demo and one timestamp per command. Hold seed, actor and op ID fixed across two real clock offsets and compare expiry and event bytes. **−LOC 0–10.**

### 16 · Rehearsal reports publish measurements that no computation made

`packages/sdk/src/demo-engine/mutation-handlers.ts:404–432` `packages/sim/src/universe.ts:550–558` `packages/sdk/src/effect/transport.ts:484–518` `apps/web/src/components/MultiverseWitnessCard.tsx:762–775`

```typescript
causal_edges_covered: Math.max(4, tsReport.causalEdgesCovered), assertions,
```

The simulator returns an edge count. The adapter floors it at four and the card calls the result “state transitions.” The erosion adapter sets both masses to 100 and counts tree entries as evaluated functions. Its deletion and forbidden-text checks do run. They do not measure these other quantities.

**Repair.** Pass through measured edges including zero. Make unmeasured fields absent or explicitly unsupported. Replay a real analyzer report if the UI needs a full example. Exercise a zero-edge run and trees with different function counts. **−LOC 12–28.**

### 17 · The demo review diff can quietly substitute a different revision

`packages/sdk/src/effect/transport.ts:368–394, 397–419`

```typescript
} catch {
  /* sig-allow-empty-catch: synthetic branch OIDs fall back to default fixture diff */
  return engine.repoDiff(repoId, null, null);
}
```

Any diff-resolution exception substitutes the default fixture pair. Any file-read exception becomes empty content. The adapter marks executable code changed when the entire stripped head file is nonempty, including after a comment-only edit. It passes through the original patch as debiased. An empty-catch justification assumes deletion without checking the error.

**Repair.** Resolve both requested OIDs and distinguish deleted paths from missing blobs. Use analyzer output bound to that pair, or report unsupported analysis. Remove the whole-file heuristic and line stripper. Check a comment-only edit and an unavailable revision separately. **−LOC 35–60.**

### 18 · Listing blocking discussions in Sim hardcodes the answer

`packages/sdk/src/effect/transport.ts:325–364` `packages/sdk/src/narrow.ts:363–370` `crates/sigd/src/discussions/narrow.rs:548–567, 625–630, 685–696` `packages/sdk/src/effect/sim-layer.ts:298–301`

```typescript
code_anchor_count: anchors.length,
open_blocking_anchor_count: 0,
moved_to_thread_id: null,
```

The host counts open blocking anchors and uses that count for filters. The demo/Sim adapter counts code anchors but returns false for blocking, zero open blockers and null for every redirect. Its include-redirected option filters the null it just supplied. Providing more message text cannot reconstruct these missing relations.

**Repair.** Feed anchor state and redirects from the existing demo topic operations into one discussion index. Use that index for filtering and result decoration. Compare an open blocker, its resolution and a redirected thread under both inclusion options. **−LOC 8–20.**

### 19 · “Bounded” pulse reads all candidates and can return clean-looking incomplete data

`crates/sig-store/src/store/hot_queries.rs:28–42, 103–109, 1235–1281` `crates/sig-store/src/store/queries.rs:23–65` `crates/sigd/src/mcp_http/workspace.rs:12–22, 95–104`

```rust
let raw_collisions = self.active_scope_collisions(ws_id).unwrap_or_default();
```

The collision query decodes every candidate’s patterns, then checks A(A−1)/2 pairs including pairs from different repos. An error becomes zero collisions. The restricted pulse builds a visibility snapshot that includes messages and tasks, truncates after projection, then silently drops tasks whose individual hydration fails. A small reply bounds neither work nor missing data.

**Repair.** Maintain candidate lists by repository and update witnesses when footprints change. Page visibility-scoped tasks before hydration. Propagate read errors or explicitly mark an incomplete section. Count work across unrelated repos and inject a collision-query failure. **−LOC 20–50.**

### 20 · Resolved during audit — the inbox queried a maximum that could never change its answer

`crates/sig-store/src/store/hot_queries.rs:1198–1232`

```rust
out.head_seq = projected_snap.workspace.head_seq.max(extra_max as u64).min(
    if actor.frustum.has_observer_restrictions() {
        projected_snap.workspace.head_seq
    } else {
        snap.workspace.head_seq
```

At the cited revision unrestricted actors have already returned. With P the projected head, the remaining expression equals max(P, extra_max).min(P), identically P. Three aggregate scans can fail the inbox but cannot change its successful answer. The function also clones a snapshot, then clears its messages immediately before dropping it.

**Repair.** Assign the projected head directly. Compute the inbox before moving the snapshot into its projector, remove the aggregates and final clear. During the audit a concurrent change removed the aggregate and used the projected head directly. Remaining verification is a restricted inbox with an invisible later ledger entry. **Original −LOC estimate 17–24.**

### 21 · A 16-connection pool limits idle connections only

`crates/sig-store/src/database.rs:13–18, 172–199, 221–232`

```rust
let maybe_conn = self.idle.lock().expect("pg pool mutex poisoned").pop();
let conn = match maybe_conn {
    Some(c) if c.is_healthy() => c,
    _ => Connection::postgres(&self.url)?,
};
```

An empty idle vector opens a new connection. The limit of 16 is enforced only when a connection returns. Fifty concurrent checkouts with no returns can open fifty sessions, each with a socket driver and prepared statements. External database limits may intervene, but this pool provides no checkout backpressure.

**Repair.** Bound active plus idle connections at checkout, or replace the implementation with a compatible bounded pool. Release capacity on connection failure and taint. Hold 16 leases and check the seventeenth before any are returned. Preserve per-borrower tenant scope. **−LOC 0–25.**

### 22 · The PostgreSQL iterator has already read every row

`crates/sig-store/src/database.rs:334–367` `crates/sig-store/src/database/postgres.rs:327–341`

```rust
Self::Postgres(stmt) => {
    let rows = stmt.query(params.into_values()?)?;
    Ok(Box::new(
        rows.into_iter()
            .map(move |row| decode(&Row::Postgres(&row))),
```

SQLite steps its mapped iterator as consumed. PostgreSQL collects all rows into a vector before returning an identically shaped iterator. Even query_row first obtains the vector and then takes its first row. Unique predicates are cheap. An unbounded collection query can retain raw PG rows alongside the growing decoded collection.

**Repair.** Separate first-match lookup from streamed collection reads. Use a bounded portal or row stream for large PG reads and SQL limits for first-match callers. Preserve existing empty/multirow semantics. Measure rows pulled when iteration ends early. **−LOC 0.**

### 23 · The turns endpoint repeatedly reads a prefix and eventually cannot see new turns

`crates/sigd/src/stream_api.rs:65–69, 533–570, 895–909` `crates/sigd/src/state.rs:64–72`

```rust
let bytes = state
    .run_streams
    .read(ws_id, run_id, 0, total.min(MAX_TURN_PARSE_BYTES))?;
```

A stream length change invalidates the session. Rebuilding always reads from byte zero up to 256 MiB. After the cap, every append invalidates the cache but gives the parser the same prefix. Later turns cannot appear. The map retains each queried workspace/run session with no byte budget or eviction found. The neighboring blame cache has a cap.

**Repair.** Persist consumed offsets and incomplete-record state. Page turns from an indexed archive and bound cached sessions by bytes. Distinguish unrecognized nonempty input from silence. Append a turn beyond the old cap and verify it appears without rereading the prefix. **−LOC 0.**

### 24 · Sorted indexes spend linear time moving entries after logarithmic lookup

`packages/sdk/src/store-index.ts:66–85, 121–144` `packages/sdk/src/store.ts:464–497`

```typescript
  for (let i = oldIdx; i < insertAt; i++) arr[i] = arr[i + 1]!;
} else {
  for (let i = oldIdx < 0 ? arr.length : oldIdx; i > insertAt; i--) arr[i] = arr[i - 1]!;
}
```

Binary search costs logarithmic comparisons. Moving the last of W runs shifts W−1 neighbors. A counted call on the copied SDK with W=1,000 performed 1,000 index writes including the replacement. Out-of-order message insertion likewise splices and repairs the ID-to-position map for the suffix. The advertised batch bound omits the dominant memory traffic for a large move.

**Repair.** Use O(1) live move-to-front links plus a batched sorted replay path, or an order-statistic index if readers require ranks. Preserve equal-sequence ID ordering. Count assignments for a warm tail-to-head update, independently of comparisons. **−LOC 0–15.**

### 25 · Readiness recomputes and copies a transitive closure on the worker

`crates/sig-store/src/readiness/scoring.rs:65–90, 117–148` `packages/sdk/src/readiness.ts:948–974, 992–1014` `apps/web/src/runtime/worker-bridge.ts:64–89`

```typescript
for (let iter = 0; iter <= nodes.size; iter++) {
  let changed = false;
  const snapInvs = new Map<string, InvalidatedSupport[]>();
  for (const [id, list] of effectiveInvs) snapInvs.set(id, [...list]);
```

Grounding scans the node map repeatedly. A reverse-ordered dependency chain may settle one node per pass. Blocker propagation takes snapshots of known invalidations and moves reasons one edge per iteration. Even one blocker and linear output can require quadratic node visits. The worker incurs this cost before sending its patch to the UI.

**Repair.** Index reverse edges and queue newly grounded nodes and new reason IDs. Preserve per-edge draft suppression and downstream-of-cycle semantics. Compare both evaluators on chains and diamonds. Count evaluations per edge on the one-blocker case. **−LOC 10–35.**

### 26 · The work graph carries its own 150-line family of glob functions

`apps/web/src/components/WorkGraphModels.ts:137–285, 287–310, 321–330` `packages/sdk/src/demo-scope-collisions.ts:12–86, 125–186` `packages/sdk/src/index.ts:15–20` `crates/sig-store/src/store/queries.rs:51–61`

```typescript
export function workScopeGlobsOverlap(globA: string, globB: string): boolean {
  const ea = expandAndNormalize(globA);
  const eb = expandAndNormalize(globB);
  return ea.some((pa) => eb.some((pb) => normalizedPatternsOverlap(pa, pb)));
}
```

The scan found 70 consecutive identical nonblank, noncomment lines in web and SDK glob handling. Both implement brace expansion, segment intersection and an overlap wrapper. The SDK already exports general and literal-path operations. Web treats an absent repo as a wildcard for task pairs. The host compares optional repo IDs for equality. The board and host can report different collisions.

**Repair.** Delete the web glob implementation. Use SDK literal matching for touched paths and pattern intersection for declared scopes. Specify null-repo semantics explicitly. Name any broader board warning separately. Test two scopes versus a literal filename and null versus named repo. **−LOC 135–155.**

### 27 · PostgreSQL has a second live source of document blob bytes

`crates/sig-store/src/cas.rs:315–331, 348–371, 374–398`

```rust
Self::legacy_doc_body(conn, ws_id, digest)?.ok_or_else(|| StoreError::NotFound {
```

On a PG blob-table miss, a join through current docs and historical event JSON supplies an inline body. Even contains can execute the recovery query. SQLite requires a file and a workspace marker. Recovered bytes are hash-checked on read, but the same missing primary blob can appear present only on PG, depending on the current doc head.

**Repair.** Migrate referenced legacy bodies, including supported historical revisions, into the authoritative CAS and verify digest/length. Track migration completion before deleting the history fallback. Verify old bundles through export and reopen. **−LOC 20–35** after migration retirement.

### 28 · Unrouted token misses enumerate the workspace directory

`crates/sig-store/src/store/membership.rs:757–772, 808–854, 883–913` `crates/sig-store/src/store/queries.rs:580–605`

```rust
for ws in self.list_workspaces()? {
    if let Some(principal) = self.principal_by_digest(&ws.ws_id, &legacy_hex)? {
```

Routed tokens and cache hits are fast. An unscoped, cold legacy miss lists all workspaces and probes each digest index. A miss costs one directory read plus W lookups. The targeted-workspace method already avoids enumeration when it receives a scope.

**Repair.** Pass known scope from callers. For genuinely unscoped legacy credentials, migrate a protected digest-to-workspace routing index or provide explicit token reissue. Keep principal and revocation checks tenant-scoped. Measure cold misses at 1 and 200 workspaces before retiring the scan. **−LOC 15–35.**

### 29 · Both offline custody verifiers own the same validation policy

`packages/prover/src/custody.ts:248–324, 326–345, 368–439, 441–457`

```typescript
matches_expected_workspace_key: expectedPkClean !== null ? effectivePkHex === expectedPkClean : true,
judgment_summary: buildJudgmentSummary(tuple, effectivePkHex, tag),
committed_tuple: tuple,
```

The async and sync verifiers share 71 consecutive substantive lines of key selection, mismatch checks and signature decoding, then independently build results. Both return matches_expected_workspace_key=true when no expected key was supplied. The live review UI separately requires a pin, but the library conflates an unchecked pin with a match.

**Repair.** Share input preparation and result construction while keeping separate backend invocation. Represent an unchecked pin explicitly. Run the same malformed, unpinned, mismatched and valid fixtures through both APIs. **−LOC 75–105**, overlapping finding 06.

### 30 · The cross-language fold “bijection” cannot see loss of a task’s scope

`crates/sig-sim/src/fold_bijection/mod.rs:112–125` `crates/sig-sim/src/fold_bijection/vector_check.rs:100–116` `packages/sim/test/fold-bijection.test.ts:82–95, 105–130`

```typescript
if (hadDrops) {
  store.applyEventsBatch(events);
}
```

CanonicalTask contains a fence and expiry but omits `scope_globs`. I folded a shipped vector into two SDK stores and changed only one task’s scopes. The canonical digests stayed identical. The transport harness also calls replaying an event prefix “snapshot hydration,” and replays the full original array when the injector reports a drop. Neither operation crosses the claimed production boundary.

**Repair.** Compare normalized wire rows with a reviewed exclusion list. Keep derived invariants separate. Exercise the actual snapshot decoder and recovery pager, and alter a scope to verify the comparator detects it. **−LOC 40–100 harness LOC** if shadow row shapes are retired.

### 31 · The live ratification test accepts a broken server

`apps/web/test/e2e/live-sigd.spec.ts:60–89, 126–135`

```typescript
if (ratify.status() >= 400) {
  // e.g. sig-store without Common Ground yet: the refusal is shown, the plan stays Draft.
  await expect(page.getByTestId('action-feedback')).toHaveAttribute('data-kind', 'error');
```

The surrounding test correctly checks message author IDs against the event log. For an authorized non-proposer, any HTTP error passes if feedback shows an error and the plan stays Draft. An internal server error therefore passes the ratification step. The campaign-list check later asserts only status 200.

**Repair.** Seed a valid base commit and require the Decided ratification and revision on readback. Test the invalid-base refusal separately with its expected code. Decode the campaigns response and assert its relevant contents. **−LOC 0–5 test LOC.**

### 32 · A PG19 differential test can report success after zero PG19 operations

`crates/sig-pg/tests/differential_pg19_lockstep.rs:1019–1033` `crates/sig-schema/tests/schema_sqlite_and_pg19_teeth.rs:393–406` `scripts/ci-local.mjs:804–811`

```rust
eprintln!(
    "[sig-pg] Docker unavailable on this host; skipping live PG19 differential suite"
);
return;
```

With the required flag unset and the fixture unavailable, the availability branch prints a skip and returns normally. Rust counts it as passed. The Linux CI launcher sets the required flag, and the configured suites exercise real engines. The false positive is interpreting an ordinary local pass as evidence of PG19 parity.

**Repair.** Select an explicitly ignored PG19 target in the provisioned job or require a disposable database URL for that target. Share provisioning logic and assert engine version plus completed workload count. **−LOC 12–30 test/harness LOC.**

### 33 · The fast fold sweep disables the production effect that its static gate also misses

`crates/sig-sim/src/fold_bijection/mod.rs:1194–1205` `crates/sig-store/src/cuttlefs_guard.rs:329–341` `crates/sig-store/src/store/commands.rs:341–346` `crates/sig-analyze/src/quality_gate.rs:23–39, 412–428, 526–548`

```rust
self.cas().set_ephemeral_no_sync(true);
```

The simulation helper enables reverse scan order, disables SQLite synchronization and sets a CAS flag. That same flag suppresses SQLite’s entire post-commit search-index update. The static discarded-result pass matches a list of callee names that omits index_effect. Running more seeds or the static gate cannot exercise the failed index write in finding 07. The fast sweep can still establish its scoped fold properties.

**Repair.** Decouple scan-order perturbation from durability and indexing. Keep the inexpensive sweep and run a small deterministic case through normal commit, search, flush and reopen. Check a durable watermark after index failure. Replace name-only coverage at that owner with an enforced result contract and a behavioral test. **−LOC 0–8 harness LOC.**

## P2 · Misleading controls and mechanical splits

### 34 · The review drawer loses comments and repeats a workspace read per selected thread

`apps/web/src/components/review/review-diff-tools.ts:42–43, 125–145, 150–168` `packages/sdk/src/client/repos-and-discussions.ts:270–276` `crates/sigd/src/main.rs:685–689` `crates/sigd/src/discussions/anchors.rs:815–821, 833–838` `crates/sig-store/src/store/rows.rs:331–340`

```typescript
// A thread whose anchors cannot be projected onto this candidate simply shows none.
.catch(() => []),
```

The review overlay selects the 12 newest repo threads plus the run thread. Each request reconstructs one thread from a principal-projected workspace snapshot. Every failed request becomes an empty array. Thirteen workspace projections can omit an older open blocker on the exact file being reviewed, even when all requests succeed. This concerns displayed evidence, independently of the landing gate.

**Repair.** Extend the existing anchor query to page by repo, candidate and changed paths with the same visibility and fork rules. Show failed pages as unavailable. Delete the browser sort, cutoff and fan-out. Test an old blocker behind 13 newer irrelevant threads. **−LOC 15–30.**

### 35 · The signed-gate history makes a read failure indistinguishable from an empty history

`apps/web/src/components/GateCalibratorCard.tsx:61–83, 332–342` `packages/sdk/src/ops-and-facets.ts:347–353` `crates/sigd/src/gate_api.rs:249–275` `crates/sig-store/src/store/queries.rs:272–285`

```rust
.filter_map(|r| serde_json::from_str::<CalibratedGateRecord>(&r.payload_json).ok())
```

The list route silently drops undecodable signed-gate rows, then returns success. The UI drops request errors and shows the section only if it has rows. On initial failure it looks empty. After a successful earlier load, stale rows and key can remain visible. Submission itself still performs a real calibration.

**Repair.** Propagate row errors with IDs, or explicitly report a partial result. Scope list state to the request identity and render ready-empty, stale and error distinctly. Exercise a malformed row and a failed refresh after a successful load. **−LOC 0–5.**

### 36 · Two promotable view templates invent provenance in live workspaces

`apps/web/src/components/MoldableViewRenderer.tsx:25–46, 292–304, 451–465` `packages/sdk/src/client/programs-and-views.ts:263–270` `crates/sigd/src/views_api.rs:573–588, 598–616` `apps/web/src/components/moldable/CodeSpanPanel.tsx:22–24, 48–56`

```typescript
const edges = nodes.length > 1 ? nodes.slice(1).map((n: any, i: number) => ({ from: nodes[i].id, to: n.id, label: "seq" })) : [];
return { kind: "dag", title: "Execution Lineage DAG", nodes, edges };
```

“Execution Lineage DAG” connects adjacent array entries and creates a verified node for empty input. “Top-Level Symbol Anchors” fabricates line ranges, source excerpts and an empty-input src/lib.rs. The scratch source can be persisted as a real workspace view. The renderer makes each apparent line clickable. Neither adjacency nor file metadata establishes the provenance shown.

**Repair.** Draw edges only from lineage evidence. Display a file catalog until a pinned source excerpt and coordinates exist. Return empty projections for empty inputs. Preserve user-saved views. Verify starter output with unrelated runs and a non-Rust repo. **−LOC 3–10.**

### 37 · A test extracts “server definitions” from Rust string literals

`packages/sdk/test/mcp-tool-list.test.ts:11–27, 37–43`

```typescript
const defined = new Set([...rust.matchAll(/"name": "(sig_[a-z_]+)"/g)].map((m) => m[1]));
expect(MCP_DEFAULT_TOOL_NAMES.filter((name) => !defined.has(name))).toEqual([]);
```

The SDK test regex-parses constant declarations and searches Rust source for tool-name strings. It checks spelling, ordering and uniqueness but can accept an unregistered definition and fail on harmless formatting. An English substring check cannot establish the registry’s authority rules.

**Repair.** Compare the SDK manifest with actual tools/list output or a manifest emitted by the runtime registry. Exercise governance at that registry boundary. Delete the source parser and keep an ordering assertion. **−LOC 10–20 test LOC.**

### 38 · The demo engine is split by inheritance while sharing one mutable implementation

`packages/sdk/src/demo-engine.ts:13–21` `packages/sdk/src/demo-engine/mutation-handlers.ts:36–41` `packages/sdk/src/demo-engine/query-handlers.ts:24–40` `packages/sdk/src/demo-engine/seed-fixtures.ts:59–97, 104–116`

```typescript
export abstract class DemoEngineQueries extends DemoEngineFixtures {
```

At the pinned commit the engine inherits mutations, queries and fixtures. During the audit the leaf absorbed the mutation subclass and still inherited queries and fixtures. The fixture base owns programs, runs, grants, capsules and publications. It emits events and exports bundles. A query subclass inherits all mutation and persistence facilities. The file split did little to identify which representation owns a change.

**Repair.** Keep one engine and explicit state owner. Make fixture construction call normal operations. Pass read handlers only their needed state. Move one domain at a time and verify export/import after each. **−LOC 20–50** in forwarding, accessors and fixture-specific wiring.

### 39 · Test setup duplicates the server’s entire field inventory

`crates/sigd/src/core_api.rs:395–437` `crates/sigd/src/review_firewall_api.rs:770–812` `crates/sigd/src/discussions/mod.rs:661–696` `crates/sigd/src/main.rs:1228–1252`

```rust
blame_cache: DashMap::new(),
session_cache: DashMap::new(),
verify_ladders: Default::default(),
repo_locks: DashMap::new(),
run_spend_locks: DashMap::new(),
```

Two test constructors share 43 consecutive exact substantive lines. A third shares 36. They independently initialize maps, caches, limits and runtime handles. Adding a production field changes unrelated suites, which then have to decide for themselves what a realistic initial state means.

**Repair.** Use an internal constructor for shared state and a test factory for temporary paths, listeners and injected dependencies. Keep differing authority settings visible at each call site. Delete the repeated literals. **−LOC 90–150 test LOC** across these constructors.

### 40 · Two public transcript-pack methods repair a type disagreement with a double cast

`packages/sdk/src/analysis-and-cuts.ts:336–345, 364–371` `packages/sdk/src/transcript-packs.ts:81–94, 157–163` `packages/sdk/src/client/administration.ts:313–315, 356–358` `crates/sigd/src/veteran_api/packs.rs:502–520`

```typescript
return composeTranscriptPack(request, req) as unknown as Promise<CreateTranscriptPackResponse>;
```

The methods use one compose endpoint. One declares pack an arbitrary record. Its wrapper promises a structured pack without reading any property. The server returns a typed pack. The defect is the loss of compiler checking at the place where those interfaces meet, irrespective of whether current responses happen to match.

**Repair.** Give compose the existing concrete response type, keep create as a typed compatibility forwarder and delete the independent interface and assertion. Check the pack address and slices through both public methods. **−LOC 9–18.**

### 41 · Suppressing a dead type alias keeps a compatibility contract with no caller

`crates/sigd/src/publish_keygate_api/bundles.rs:19–37, 180–190, 346–352`

```rust
#[allow(dead_code)]
pub type WorkspaceBundle = WorkspacePortableBundle;
```

The daemon endpoints use WorkspacePortableBundle. The shorter Rust alias appears only at its definition within sigd. Compatibility here is determined by serialized fields and import versions. The alias changes neither, and its own lint suppression keeps it alive.

**Repair.** Delete the alias and its attribute. Keep the serialized wire type and existing import compatibility. **−LOC 2.**

### 42 · Opening one run subscribes its steer list to every workspace message

`apps/web/src/components/SwimlaneLoomSurface.tsx:516–525` `packages/sdk/src/store.ts:365–387`

```typescript
hq.messagesVersion();
const out = [...hq.client.store.messagesById.values()].filter(
  (m) => m.kind === 'steer' && m.target_run_id === id,
);
```

The selected-run memo subscribes to the global message version, copies all M messages, filters for its S steers and sorts those matches. An unrelated message costs O(M + S log S) on invalidation. Virtualizing the run cards cannot bound this work.

**Repair.** Maintain target-run steer IDs while folding messages and subscribe to that run’s slice. Preserve timestamp and equal-time ordering. Count visits after appending to a different run. **−LOC 0–6.**
