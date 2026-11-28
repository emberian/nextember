Read-only again. Three findings from this round's code checks change the plan: the scrubber fix you proposed already exists, `TrancheBroker` is itself an unwired island, and the `anchor_states` key as written loses the history its own lookup needs.

## 1. Remaining seams

### `EchoScrubber`: holdback is already dynamic

- `process_buffer` (`scrubber.rs:600–680`) emits every byte that cannot start a match, using `start_byte_mask`.
- It holds back only when the current tail is a live prefix of a registered variant (`exact_can_extend`) or of an open credential-prefix rule.
- So an SSE `\n\n` is not delayed unless a secret contains newlines. No change is needed for gateway streaming.
- One real gap for transcripts: a model reciting a secret across several SSE text deltas defeats byte-stream scrubbing, because JSON framing sits between the fragments.
  - This is harmless for the gateway, since the model never saw the upstream key.
  - It matters for `sig-stream` transcripts. Scrub again at the reassembled-text level, where `scrub_json_value` already operates.

### `TrancheBroker`: a sixth island, and the right ledger

- Nothing outside `sig-ledger` uses it; `sigd` imports only `ClaimTable` and `ReleaseGate`.
- `GatewayLedger` in `sig-exec` is a second, parallel hold implementation. With `budget_grants` in the store, that makes three accountings.
- Delete `GatewayLedger`'s own accounting and give the gateway a `TrancheShard`. The mapping is close to exact:

| Gateway moment | `TrancheCmd` | Store leg |
|---|---|---|
| Run starts | `Lease { shard, amount }` | `reserve` |
| Request admitted | `Reserve { mode: ProviderEstimate }` | none |
| Dispatch (`Hold<Dispatched>`) | `BindSession` | none |
| Each stream chunk | `RefreshSession`, optionally `Spend` | none |
| Clean end | `SettleAt { actual_cost }` | none |
| Drop or lost worker | `SweepBoundBackstop`, giving `ReconciliationRequired` | `timeout_liability` |
| Run ends | `GiveBack` | `settle` and `release` |
| Late receipt | `Reconcile` | `reconcile` |

- "Bound holds leave reserved only by settlement" is the same invariant as the `Hold<Dispatched>` typestate.
- `TrancheCmd` is serializable. Journal it to a CAS blob and put the chain root in the existing `ledger_entries.journal_root_blake3` column.
- Two adaptations are needed:
  - The broker takes a fixed `num_shards`, so runs need a shard pool.
  - `ResId` is `u64` and gateway hold IDs are `Uuid`.

### Corrections to your Round 3 answers

- **`anchor_states` needs `seq` in its key.** With `PRIMARY KEY (ws_id, anchor_id, thread_id)`, a parent row overwritten at seq 150 destroys the state a fork cut at 140 must read. Make it append-only: `PRIMARY KEY (ws_id, anchor_id, thread_id, seq)`.
- **Grafted resolutions.** Human resolutions carry up as they are. Tattler resolutions require a replay on `candidate_oid`.
- **`GraftFork` must satisfy the child's own resolve gate.** Review and purge forks require observed support, so the graft's promoted facts are that support. Otherwise `decide` refuses its own status change.
- **`MessageKind::Graft` changes a `CHECK`.** Fold it, and `system`, into the one planned `messages` rebuild.
- **`sig internal netns-bridge`.**
  - The `sig` binary must be bind-mounted into the sandbox and should be statically linked on Linux.
  - The runner handshake should carry a protocol version and the `SURFACE` hash to catch skew.
- **L2 budget.** Agreed on the split. Treat the seed count as an outcome and wall time as the limit, since the throughput is unmeasured.

### Workspace HQ: one narrow, five lenses

The shell has five surfaces today: `inbox`, `threads`, `repos`, `runs` and `merge`, on `g`-chords. I would add no tabs.

- **The narrow is global state in the URL.** Each surface becomes a projection of it:

| Surface | Shows, for the current narrow |
|---|---|
| Inbox | `is:unresolved` items addressed to you |
| Threads | Messages |
| Repos | Live-line diff and anchors |
| Runs (Loom) | Runs and forks as lanes |
| Merge | Receipts |

- **Left rail** holds `#channel > topic` with unresolved counts, replacing the flat thread list inside `ThreadsSpecsSurface`.
- **Right context pane** is a split that opens when you click an anchor, and shows code at the projected span. It is the same component the Repos surface uses.
- **The Loom is the fork tree.** Its x-axis is workspace `seq`, each fork is a lane, and each fork point is a branch.
- **Keys.** Keep the `g`-chords. Add `/` for the narrow bar, inside the existing omnibar.
  - Bare `t` and `c` need care: `g t` is taken, and `WorkspaceShell` already has single-key handling.

## 2. The `SURFACE` table

Conventions:
- `+` marks new work.
- The SDK method is always `client.cmd.<camelCase(verb)>`, generated; only the store slice is listed.
- Existing teeth cite the file. New teeth name the property.
- I did not read the SDK client, so its current method names are not verified.

**Core (existing)**

| ID | Proto | Crate | `sigd` | CLI / MCP | SDK slice | Web `data-testid` | Tooth |
|---|---|---|---|---|---|---|---|
| `ws.bootstrap` | `WorkspaceCreated`, `PrincipalUpserted` | `sig-store` | `/v1/workspaces`, `/join`, `/invites` | `init`, `join`, `invite` | `principals` | `workspace-slug` | `tooth_store.rs` |
| `thread.post` | `CreateThread`, `PostMessage` | `sig-store` | `/commands` | `reply` / `sig_thread_read` | `threads`, `messages` | `thread-reply-submit` | `e2e_spine.rs` |
| `handoff` | `PublishHandoff` | `sig-store`, `sig-vcs` | `/commands` | `handoff` / `sig_handoff` | `messages` | `thread-messages` | `e2e_sigd_cli_mcp.rs` |
| `steer` | `PostMessage{steer}`, `AckSteer` | `sig-store` | `/steers` | `reply` / `sig_inbox_poll` | `messages` | `steer-submit-btn` | `e2e_spine.rs` |
| `doc.plan` | `UpsertDoc`, `RatifyPlan`, `ResolveDissent` | `sig-store` | `/commands` | `doc-upsert`, `dissent`; ratify **Absent** | `docs`, `facts` | `spec-save-btn`, `resolve-dissent-confirm` | `astra_common_ground_and_blindspots.rs` |
| `task` | `CreateTask`, `ClaimTask`, `UpdateTaskState` | `sig-store`, `sig-ledger` | `/commands`, `/collisions` | CLI **Absent** / `sig_footprints` | `tasks` | (verify) | `tooth_store.rs` |
| `run` | `RegisterRun`, `UpdateRunProgress` | `sig-store`, `sig-stream` | `/runs/{run}/stream`, `/turns` | `wrap`, `watch`, `import-session` | `runs` | `swimlane-treegrid`, `turn-scrubber` | `tooth_and_prop.rs` |
| `merge` | `EnqueueMerge`, `ApproveMerge`, `FinalizeMerge` | `sig-vcs` | `/merges/run-train` | `merge-train`, `approve` / `sig_enqueue_merge` | `merges` | `run-merge-train-btn` | `sig_vcs_teeth.rs` |
| `search` | none (read) | `sig-store::search` | `/search` | `search` / `sig_memory_search` | `searchHits` | `omnibar-trigger` | `tooth_store.rs` |
| `blame` | none (read) | `sig-cv` | `/repos/{repo}/blame` | `blame` | none | `why-line-card` | (verify) |
| `gate.calibrate` | `RecordFact{ToothCheck}` | `sig-exec::reflective_gate` | `/gates/calibrate` | `calibrate-gate` | `facts` | `gate-verdict` | `tooth_exec.rs` |
| `campaign` | `RegisterRun`, `EnqueueMerge` | `sigd::campaign_api` | (verify) | `campaign` | `runs` | `same-family-warning` | `e2e_multi_model_campaign.rs` |

Two rows already show what the table is for. Ratifying a plan and all task operations have no CLI or MCP path today. Each needs wiring or a declared `Absent` with a reason.

**Discussion loom (new)**

| ID | Proto | Crate | `sigd` | CLI / MCP | SDK slice | Web | Tooth |
|---|---|---|---|---|---|---|---|
| `+channel` | `CreateChannel` / `ChannelUpserted` | `sig-store::decide::channel` | `/commands` | `channel new` | `channels` | `channel-rail` | Slug is unique per workspace |
| `+topic.move` | `MoveMessages`, `RenameTopic` / `MessagesMoved` | `decide::topic` | `/commands` | `topic move` | `threadEntries` | `topic-move-dialog` | A→B→A is the identity; exactly one live home |
| `+topic.resolve` | `ResolveTopic` | `decide::topic` | `/commands` | `topic resolve` | `threads` | `topic-resolve-btn` | An incident refuses without observed support |
| `+topic.fork` | `ForkTopic` / `TopicForked` | `decide::fork`, `sig-vcs` | `/commands` | `fork` / `+sig_topic_fork` | `threadLineage` | `fork-here-btn` | The fork view is unchanged by later parent moves and edits |
| `+topic.graft` | `GraftFork` | `decide::fork` | `/commands` | `graft` | `messages` | `graft-card` | Fork then graft with no child posts changes only the card |
| `+message.revise` | `EditMessage`, `RetractMessage`, `ExpungeMessage` | `decide::message` | `/commands` | `edit`, `retract` | `messageRevisions` | `message-edit-btn` | Expunge removes the body from every cut |
| `+narrow` | `Narrow` (read) | `sig-store::narrow` | `/messages?narrow=`, `/live?narrow=` | `ls --narrow` / `sig_inbox_poll` | `narrowView` | `narrow-bar` | SQL, in-memory and TS evaluators agree |
| `+snapshot` | `RecordTopicSnapshot` | `sig-vcs::live` | `/commands`, git HTTP `refs/sig/live/*` | hook-driven | `topicSnapshots` | `live-diff-pane` | The jail admits participants only; the chain is reachable from the tip |
| `+anchor` | `PlaceAnchor`, `ResolveAnchor` / `AnchorUpserted` | `sig-vcs::anchor` | `/commands`, `/anchors/project` | `comment` / `+sig_anchor` | `anchors`, `anchorStates` | `anchor-pane` | Projection is the identity on an unedited blob; a blocking anchor gates the merge |
| `+share` | invite scope (store method; make it a command) | `sig-store` | `/invites` | `share`, `join <link>` | `invites` | `share-btn` | A topic-scoped token cannot read another topic |
| `+mcp.http` | none | `+sig-mcp` (`trait SigApi`) | `/v1/w/{ws}/mcp` | `mcp` (same dispatch) | none | **Absent** (no UI) | Stdio and HTTP return identical results for the same tape |

**Islands and facets**

| ID | Proto | Crate | `sigd` | CLI / MCP | SDK slice | Web | Tooth |
|---|---|---|---|---|---|---|---|
| `preview` | `RecordFact{PreviewReady}` | `sig-exec::preview` | `/preview/…`, upgrade, `+/runner/tunnel` | `wrap --preview` | `runs.preview_url` | `preview-escape-btn` | A cross-origin WebSocket is refused; a splice dies with its ticket |
| `gateway` | `+ApplyLedgerLeg` | `sig-exec::gateway`, `sig-ledger::tranche` | Unix socket per run | `wrap`, `internal netns-bridge` | `budgetGrants`, `ledger` | `+spend-meter` | A dropped stream becomes liability; no egress inside the netns |
| `github` | `+AuthorizePublication`, `+RecordPublication` | `+sig-facet::github` | `/hooks/github`, `publications` outbox | `repo-add --mirror` | `publications` | `+publication-row` | The merged tree equals the composed tree; the reconciler is idempotent under crash |
| `portability` | all effects | `sig-store::portability` | `/export`, `/import` | `export`, `import` | none | **Absent** (CLI-only) | SQLite → Postgres → SQLite is snapshot-equal |
| `postgres` | none | `sig-store::pg` | config | `sigd --store pg` | none | **Absent** | Differential fold against SQLite |
| `+matrix` | inbound `PostMessage{op_id: mx:…}` | `+sig-facet::matrix` | appservice transactions, outbox | `facet matrix` | none | `+facet-status` | Delete the sidecar database and rebuild from events |

**Sci-fi pillars**

| ID | Proto | Crate | `sigd` | CLI / MCP | SDK slice | Web | Tooth |
|---|---|---|---|---|---|---|---|
| `+sim` | `ObservedPayload::{SimViolation, SimReplay}` | `+sig-sim`, `packages/sim` | job is a `run` | `sim run`, `purge` | `facts` | `+seed-replay-btn` | Folding effects equals the tables; a seed replays across architectures |
| `+analyze` | `ObservedPayload::AnalyzeReport` | `+sig-analyze` | merge-train judge | `analyze check\|codegen\|surface\|rules` | `facts` | receipt card | `codegen --check` is clean; the tenant rule catches a planted query |
| `+mesh` | `RegisterRun{runner_node_id}`, `VerifyLadder` | `+sig-mesh` | `/runner/tunnel`, lease on `runs` | `runner enroll\|start` | `runs`, `runnerNodes` | `+ladder-chip` | Admission refuses over the memory budget; disk floor refuses, never deletes |
| `+script` | effect trace (artifact) | `+sig-sandbox-rt` | invoked by `sim` and witnesses | `script run` | `artifacts` | **Absent** in v1 | The same tape gives the same trace; an op outside the macaroon is refused |

## 3. Swarm playbook

**Wave 0 is serial, with two deputies and no one else.** Everything later depends on its output being frozen.

1. **Store steward.**
   - Split `store.rs` into `decide/<domain>.rs` and `project/<backend>.rs`.
   - Add the migration ladder.
   - This also makes a shared worktree possible: today every lane would edit one 4,600-line file.
2. **Contract steward.**
   - Build `TableDef`, the codegen and the `SURFACE` table.
   - Land every command and effect type from this dialogue.
   - Declare every unbuilt row as `Absent { planned }`.

A later lane's job is then mechanical: flip its rows from `Absent` to wired, with `sig analyze surface` as the gate.

**Wave 1 lanes run in parallel, each owning disjoint files.**

| Lane | Owns | Narrowest refuter |
|---|---|---|
| Discussion | `decide/{channel,topic,fork,message}.rs`, `narrow.rs` | The move, fork and narrow teeth |
| Live code | `sig-vcs/{live,anchor}.rs`, `jail.rs`, `PublicationPermit` | Projection properties; confinement rule |
| Money | `gateway.rs`, tranche adoption, netns bridge | Liability and egress teeth |
| Sim | `sig-sim`, `packages/sim` | The fold property, which then audits every other lane continuously |
| Script | `sig-sandbox-rt` | Trace determinism |

**Wave 2:**
- Mesh and the preview tunnel.
- The web and SDK lane, on generated types.
- GitHub publications.
- `sig purge`.

**Wave 3:**
- The ambient ladder.
- The Matrix sidecar.
- The Zulip facet.
- WASM reactor forking.

**Protocol**
- **Trees by coupling, not one per lane.**
  - A spine tree holds the stewards, discussion and live code.
  - An edge tree holds money and mesh.
  - New crates sit in whichever tree is quiet.
- **`sig-proto` and `schema.rs` are single-writer.** Other lanes ask the contract steward. After any change there, the steward builds the whole workspace, because per-file green hides broken downstream consumers.
- **Commits.** Named files only. No stashing and no `git add -A`.
- **Every brief** carries real signatures and absolute paths, the lane's `SURFACE` rows, and its one refuter command. Tests are always filtered, never a bare `-p <crate>`.
- **Heavy builds** go to `hbox` under `swarm-build`.
- **Diagnose-then-fix stays with one agent.** The deputy that finds a red fixes it.
- **Astra audits, it does not build.** It reads the statements of the teeth and rejects vacuous ones. Green plus a self-report is not the gate.
- **Wave gate.** The fold test is green, `surface` shows zero undeclared rows, and the whole tree builds.
- **Dogfood from Wave 1.** Once topics and forks land, each lane is a topic and each handoff is a `sig handoff`.

**Decision for Ember: target directories.** Cargo's build lock serializes concurrent builds in a shared worktree. Per-lane target directories remove that contention but multiply disk use. Under your disk rule this is your call; I would measure one lane's `target` size first.

## 4. One spark: the cut link

Every link carries a seq: `sig://ws/ledger/tranche-expiry@512`.

- **One address names the moment.** Because one number names a cut, the link pins the conversation, the worktree, the anchors and the facts together.
- **`sig join <link> --fork`** drops you into a fork with the worktree materialized at exactly that cut.
- **Append `?seed=0x4a91`** and the same command opens the failing universe replaying on that tree.
- **In the web UI**, the existing turn scrubber drags the seq. Every pane follows, and "fork here" sits on the scrubber handle.

A bug report, a review comment and a design disagreement all become the same pasteable, reproducible thing.

```
one number for the thread, the tree, the proof —
paste it, and you're standing where I stood.
```

( ˘▾˘ ) Ready for you to write the canonical document.
