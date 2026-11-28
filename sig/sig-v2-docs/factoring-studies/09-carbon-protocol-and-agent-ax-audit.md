# 09 — Carbon Wire-Protocol, Daemon & Agent-Experience (AX) Forensic Audit

**Auditor:** `carbon-protocol-and-agent-ax-auditor` (`gemini-4-carbon-high`)  
**Target:** `/Users/ember/sig/sig-v2` (`sig-proto`, `sig-schema`, `sig-store`, `sig-exec`, `sigd`, `sig-cli`, `@superintelligent/sdk`)  
**Scope:** End-to-end adversarial protocol & AX walk across wire schemas, `/commands` + `/events` + `/live` WebSocket framing, Hosted & `stdio` MCP (`2025-11-25`), local CLI & harness hooks (`sig go`, `sig wrap`, `sig hook`, `sig pair`, `sig acp`, `sig bus`, `/SKILL.md`), `SigCapV1` / `SigDischargeV1` capabilities, Keygate SSE metering, and Smart-Git HTTP push-jail custody.

---

## Executive Diagnosis

SIG v2's core architectural spine—one linearizable per-workspace `CommandRequest -> WorkspaceEvent(seq)` log, rank-separated `Attested < Observed < Decided` facts, chained BLAKE3 `SigCapV1` capability tokens, worst-case Keygate holds, and bare-Git quarantine `pre-receive` hooks—has genuine bones. **Where it sins is at the seams where multi-wave agent builds welded HTTP, JSON-RPC, WebSocket, CLI, and filesystem-timestamp shims onto that spine without checking end-to-end protocol physics or how real LLM harnesses (`Claude Code`, `Codex`, `Gemini/Antigravity`, `Cursor`, `Zed`) actually execute.**

Across a full source walk of all `26` `WorkspaceCommand` variants, `21` `WorkspaceEffect` variants, `28` MCP tool schemas, `sig-cli` harnesses, Keygate SSE proxy paths, and Smart-Git HTTP handlers, we uncovered **24 concrete protocol/security bugs (Part A)** and **14 high-friction Agent-Experience (AX) footguns (Part B)**, distilled into **8 bounded, verification-ready worker packets (Part C)**.

### Headline Findings (Top 10 Sins)

1. **Streamable HTTP MCP Protocol Corruption on `steer_pending` & Policy Refusals (`crates/sigd/src/mcp_http/transport.rs:765-801`, `crates/sigd/src/policy_stages.rs:430-446`):** When `sig_enqueue_merge` hits `steer_pending` or `enqueue_policy_refused` (or when `workspace_cap_exceeded` fires), `sigd` returns **HTTP `409 Conflict` / `403 Forbidden`** on `POST /v1/w/{ws}/mcp` AND injects non-standard top-level `"ok": false, "code": ...` fields onto the JSON-RPC 2.0 envelope. Real Streamable HTTP MCP clients (`@modelcontextprotocol/sdk` in Claude Code, Codex, Cursor, AGY) treat non-2xx HTTP statuses as **transport failures**, discarding the `CallToolResult` (`isError: true`) payload so the coding agent never sees `unread_steer_msg_ids`!
2. **Visitor Governance Privilege Escalation & Cross-Frustum Write/Oracle (`crates/sigd/src/governance_and_tattler_api.rs:298-323`, `crates/sigd/src/policy_stages.rs:531-542`):** When `visitor_can_create_task` or `visitor_can_steer` is enabled, `execute_visitor_command_if_permitted` and `execute_visitor_steer_if_permitted` execute `store.apply_command` **as `&runner.principal_id` (`p_runner` — an unrestricted supervisor!)** without checking the visitor's `CapabilityFrustum`. A restricted visitor can steer hidden runs in private repos, create tasks bound to hidden repos/threads/docs, probe hidden IDs, and forge `author_id = "p_runner"` provenance.
3. **Unauthenticated Disk-Exhaustion / Key-Creation Gadget on `GET /v1/signing-key` (`crates/sigd/src/governance_and_tattler_api.rs:350-359`, `crates/sigd/src/cap_auth/mod.rs:109-112`):** `get_server_signing_key_handler` calls `peek_unverified_ws_id(&tok)` on an unverified `sig_cap_...` bearer header and passes the attacker-chosen `ws_id` straight into `load_or_create_workspace_key(&state.data_dir, &resolved_ws)`, minting and persisting a new Ed25519 key file on disk per unauthenticated request.
4. **Duplicate `reconcile_keygate_liability_handler` in `main.rs` Permanently Leaks Workspace Spend Cap & Wipes Sibling Liabilities (`crates/sigd/src/main.rs:183-332` vs `crates/sigd/src/publish_keygate_api/discharge_verify.rs:46-156`):** `main.rs` defines a shadow wrapper around `discharge_verify::reconcile_keygate_liability_handler`. Whenever `grant_id` is passed in the JSON body, `main.rs:213-332` bypasses `workspace_cap_cell`, **never releases the `HoldPhase::ReconciliationRequired` hold on `WorkspaceCapShard` (`workspaces.budget_held_nd` leaks forever!)**, and writes `liability_delta_nd: -current_liability` across the entire grant even when `hold_id` named only one of multiple timed-out holds.
5. **The `sig_list_all_tools` / `SIG_MCP_COMPACT=1` Mirage (`crates/sig-proto/src/mcp.rs:595-616, 659-690`):** `sigd` assumes an LLM can call any MCP tool even if omitted from `tools/list`. In reality, Claude Code, Codex, Gemini/Antigravity, and Cursor bind `tools/list` into LLM API function declarations **once at session start** and reject calls to undeclared tools at the harness/API layer. In `compact` mode (`7` tools), agents literally **cannot call** `sig_report_checkpoint`, `sig_poll_inbox`, `sig_complete_run`, `sig_read_common_ground`, or `sig_ask_human`; in `default` mode (`25` tools), `sig_list_all_tools` burns up to `64 KiB` advertising 3 hidden duplicate tools (`sig_program_eval`, `sig_transcript_pack`, `sig_image_read`) the harness refuses to invoke.
6. **`sig hook post-tool` Silently Drops All Steers & Transcripts on Real Workspaces (`crates/sig-cli/src/hooks.rs:390-406, 884-888, 975, 1110-1125`):**
   - `read_hook_stdin_nonblocking` caps `stdin` at `256 KiB` with a `35ms` timeout (`hooks.rs:396-399`); any `PostToolUse` carrying a `>256 KiB` `Read`/`Bash` `tool_response` truncates mid-JSON, fails `serde_json::from_str`, and drops `session_id`, `transcript_path`, and `live_touch`.
   - When a steer *is* pending, `fetch_and_render_steers_first` (`hooks.rs:885`) downloads the **entire workspace `GET /snapshot`** inside the `260ms` steer budget just to look up the author's role—timing out on any multi-MB workspace and silently returning `{}` (zero steers delivered, ever!).
   - On every `Edit`/`Write`, `compute_post_tool_symbol_preflight_nudge` (`hooks.rs:975, 1146`) walks and parses up to `1,024` repo files **outside any timeout** before printing `{}` to `stdout`.
7. **`sig wrap` Terminal `spent_nd: 0` Regression Leaves Wrapped Runs Stuck in `Running` + Broken `/tmp` `atime` Steer Ack (`crates/sig-cli/src/wrap.rs:178-215, 746-774`):** At process exit, `sig wrap` sends `UpdateRunProgress` with hardcoded `attempt_fence: 1`, `preview_url: None`, and `spent_nd: tail_summary.spent_nd` (`0` in PTY TUI mode because PTY stdout is ANSI, not JSONL). If the wrapped agent reported any spend via MCP `sig_report_checkpoint` or `sig hook`, `commands.rs:128` rejects `wrap:finish` with `400 spent_nd must be monotonic`, stranding the finished run in `Running` until it is reaped as `TimedOut`! Meanwhile, sidecar steer delivery relies on OS filesystem `atime` on `/tmp/sig-wrap-steers-*/steers.jsonl`, which never updates on `noatime` Linux mounts (leaving steers permanently unacked and blocking `sig_enqueue_merge`).
8. **Frustum Snapshot `visible_head_seq` vs `/live` `hidden_event_placeholder` Paradox (`crates/sig-store/src/frustum.rs:675-691` vs `crates/sigd/src/core_api/live.rs:398-477, 819-821`):** `GET /snapshot` rewrites `workspace.head_seq` down to `visible_head_seq` (hiding activity in unpermitted repos/channels), while `GET /events` and `WS /live?after=<visible_head_seq>` emit empty `hidden_event_placeholder` frames for every hidden `seq`—both **leaking real-time hidden mutation cadence** AND forcing a restricted client whose repo was last updated at `seq=5` in a `50,000`-event workspace to re-scan and receive **49,995 empty frames on every page load**. Worse, `sidecar_rx` `RecvError::Lagged` (`live.rs:819`) **forcibly closes the WebSocket**, losing unlogged sidecar deltas, and `live.rs:769-784` broadcasts DM `BusMessageCard` previews workspace-wide.
9. **`SigCapV1` `RunBound` & `MaxSpendNd` Bypasses (`crates/sigd/src/cap_auth/caveats.rs:624, 764, 827`, `crates/sigd/src/mcp_http/checkpoints.rs:187-212`, `crates/sigd/src/bus_api.rs:835`):**
   - `sig_report_checkpoint` drops `rtok` before pricing `input_tokens`/`output_tokens`, letting a `RunBound` token with `MaxSpendNd($0.50)` charge arbitrary server-priced token spend when `spent_nd` is omitted.
   - `caveats.rs:827` allows `RunBound` tokens unrestricted access to `sig_bus`, letting a quarantined run create arbitrary `#coordination` topics, broadcast to `@all`, and overwrite workspace-wide `latest_build` (`publish_build`).
10. **Keygate Streaming Cost & Liability Traps (`crates/sig-exec/src/gateway/sse.rs:226, 248-354`, `crates/sig-exec/src/gateway/proxy.rs:196, 299-324`):** Keygate never injects `stream_options: {"include_usage": true}` on OpenAI streaming calls; since OpenAI omits `usage` by default on SSE streams, `final_provider_cost` (`sse.rs:226`) **bills the full worst-case output-token hold on every short streaming reply**. Furthermore, `stream_events` withholds `message_stop`/`[DONE]` in RAM until upstream TCP EOF (turning post-`[DONE]` socket resets into failed turns + `unknown_liability_nd`) and quarantines 100% of the worst-case hold into `unknown_liability_nd` whenever a user Ctrl-Cs mid-stream.

---

## Complete Command & Effect Protocol Matrix

Every variant of `WorkspaceCommand` (`26` variants in [commands.rs](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/commands.rs#L12-L239)) and `WorkspaceEffect` (`21` variants in [events.rs](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/events.rs#L11-L61)) was audited across `sig-proto`, `sig-store/src/decider`, `sigd/src/core_api/commands.rs`, `mcp_http`, and `packages/sdk`:

| # | `WorkspaceCommand` Variant | Wire Deserializable? | Emitted `WorkspaceEffect`(s) | CAS / Fence / Authz Sin? |
|---|---|---|---|---|
| 1 | `RegisterRepo` | Yes | `RepoUpserted` | `commands.rs:195` initializes bare repo on disk **before** `apply_command` idempotency/store commit. |
| 2 | `CreateThread` | Yes | `ThreadUpserted`, (`MessageAppended`, `LinksReplaced`) | Channel parsed implicitly from `#ch > tp` title (`entities.rs:402`); `normalize_channel_slug` maps emoji/symbol-only names to `"general"`. |
| 3 | `PostMessage` | Yes | `MessageAppended`, `LinksReplaced` | `commands.rs:281` fires `dispatch_message_mentions` (`@navi`) **even when `ack.replayed_idempotent == true`**! |
| 4 | `PublishHandoff` | Yes | `ThreadUpserted`, `MessageAppended`, `LinksReplaced` | Prepends YAML frontmatter into `body_md` (`decider/chat.rs:315`) instead of structured field on `Message`. |
| 5 | `RecordRunHandoff` | `#[serde(skip_deserializing)]` | `ArtifactRegistered`, `LinksReplaced`, `RunHandoffRecorded` | Internal-only variant living in public wire enum (`commands.rs:51`); omitted from TS `WorkspaceCommand`. |
| 6 | `AckSteer` | Yes | `MessageDeliveryUpdated` | Monotonic rank (`0..=4`), but `RunnerNode` (`supervises_run`) is excluded from `authorize_steer_ack` (`chat.rs:180`) unlike `authorize_run_progress`. |
| 7 | `UpsertDoc` | Yes | `DocUpserted`, `LinksReplaced` | When `if_rev: Some(_)` rebates via 3-way merge (`doc_merge.rs`), `apply_rebased_doc` (`store/commands.rs:20`) mutates `rev` + `body_md` while storing `req_blake3` of original unmerged request. |
| 8 | `CreateTask` | Yes | `TaskUpserted`, (`LinksReplaced`) | `budget_limit_nd: NanoUsd(i64)` > `2^53 - 1` breaks JS `S.Int` event decode (`event-decode.ts:38`, `live-wire-schema.ts:123`). |
| 9 | `EditTask` | Yes | `TaskUpserted`, `LinksReplaced`* | Not included in `commands.rs:66-90` `task_key -> task_id` resolution (unlike `ClaimTask` / `UpdateTaskState`). |
| 10 | `UpsertTask` | `#[serde(skip_deserializing)]` | `TaskUpserted`, (`LinksReplaced`) | Internal-only variant in public wire enum (`commands.rs:94`). |
| 11 | `ClaimTask` | Yes | `TaskUpserted` | Separate lease table from `fenced_claims` (`POST /claims` / `sig_claim_scope`) — two parallel lease systems (`tasks.claim_fence` vs `fenced_claims`). |
| 12 | `UpdateTaskState` | Yes | `TaskUpserted` | Works; clears `claim_expires_ms` on terminal state. |
| 13 | `RegisterRun` | Yes | `RunUpserted`, (`LinksReplaced`) | `HarnessKind` in Rust (`lib.rs:581`) lacks `Glm`, while TS (`core.ts:388`, `live-wire-schema.ts:130`) declares `'glm'`. |
| 14 | `UpdateRunProgress` | Yes | `RunUpserted` | **Skips `enforce_claim_fence` completely when `checkpoint_oid` is `None`** (`commands.rs:148`), allowing out-of-scope `touched_paths` writes! |
| 15 | `RecordFact` | Yes | `FactRecorded`, (`DocUpserted`) | `FactId` canonical JSON depends on Rust tuple serialization (`merge_facts.rs:288`, `loom_tools.rs:550` vs `759` — inconsistent tuple shapes across fact kinds!). |
| 16 | `EnqueueMerge` | Yes | `MergeUpserted`, `LinksReplaced`, `PatchsetRevisionAdded` | **Unverified `envelope_blake3` on `/commands`** (`enqueue.rs:321`, `merge_facts.rs:508`); `commands.rs:87` `task_key` rewrite invalidates caller-computed `envelope_blake3`. |
| 17 | `SetFileReviewed` | Yes | `FileReviewUpdated` | No MCP or CLI surface; REST `/commands` only. |
| 18 | `ApproveMerge` | Yes | `MergeUpserted`, `FactRecorded` | CAS `expected_receipt_seq` lives only in out-of-band HTTP header `x-sig-expected-receipt-seq` (`commands.rs:238`), excluded from `req_blake3`. |
| 19 | `FinalizeMerge` | Yes | `MergeUpserted` | `commands.rs:239` **drops `x-sig-expected-receipt-seq` to `None`** for `FinalizeMerge` before passing `expected_seq` to `commit_release_command` (`line 261`)! Also `state: Rejected | Conflict | InteractionFailed | Verifying` bypass `commit_release_command` (`line 260`), skipping `ReleaseGate` update! |
| 20 | `RatifyPlan` | Yes | `DocUpserted`, `FactRecorded` | Good two-party subject check (`merge_facts.rs:736`). |
| 21 | `ResolveDissent` | Yes | (`DocUpserted`), `FactRecorded` | Only original dissenter can resolve (`merge_facts.rs:793`)—if dissenter principal is revoked/departed, dissent is **permanently unresolvable** even by Workspace Owner! |
| 22 | `BindRunPlanCheckpoint` | Yes | `RunUpserted` | Requires live `task.claim_expires_ms` (`tasks_runs.rs:648`), failing if run claimed via `sig_claim_scope` (`fenced_claims`) without `ClaimTask`! |
| 23 | `UpdateThreadTopic` | Yes | `ThreadUpserted` | **Zero ownership/creator/role check** (`chat.rs:462`) — any member/agent can rename, move, or archive any visible thread. |
| 24 | `PostAnchoredComment` | Yes | `MessageAppended`, `LinksReplaced` | Does not emit `SidecarLivePayload::CodeAnchorUpdated` when called via `/commands` (unlike `discussions/anchors.rs`). |
| 25 | `ForkThread` | Yes | `ThreadUpserted`, `MessageAppended`, `LinksReplaced`×2 | Allowed via `/commands` on public hosts even though `POST /threads/{id}/fork` is gated behind `require_operator_mode` (`main.rs:703`)! |
| 26 | `FileTattle` / `ResolveTattle` | Yes | (`FactRecorded`), `TattleUpserted` | **`FileTattle` never checks `observer_id == ctx.actor.principal_id`** (`tattles.rs:37-125`), allowing any peer to spoof `observer_id` and poison sensor demotion calibration! |

*(Note: Effects `WorkspaceCreated`, `PrincipalUpserted`, `BudgetGrantUpserted`, `LedgerEntryRecorded`, `MessageRevised`, and `TopicSnapshotRecorded` are emitted by dedicated store methods outside `WorkspaceCommand`.)*

---

## Part A — Wire, Daemon, Capability, Keygate & Git Protocol Sins

### A1. Wire Serialization, Schema Drift, Idempotency & CAS Sins

1. **`NanoUsd(i64)` & `u64` Raw JSON Integer Precision Loss Bricks `decodeWireEvent` (`crates/sig-proto/src/lib.rs:99`, `crates/sig-proto/src/mcp.rs:198,258`, `packages/sdk/src/event-decode.ts:38,70,75-76`, `packages/sdk/src/generated/live-wire-schema.ts:123,160,339-342`):**
   - While `Pico(i128)` serializes safely as a decimal string (`lib.rs:227-238`), `NanoUsd(pub i64)` derives raw JSON integer serialization, and MCP schemas explicitly advertise `"maximum": 9223372036854775807` (`i64::MAX`, `mcp.rs:198,258`).
   - Any `NanoUsd` (or `u64` sequence/byte_len/fence) exceeding `Number.MAX_SAFE_INTEGER` (`9,007,199,254,740,991` = `~$9,007,199.25`, e.g. an "uncapped" task/grant set to `i64::MAX`) loses precision in `JSON.parse`, fails `Number.isSafeInteger` (`S.Int` in `live-wire-schema.ts` and `'int'` in `event-decode.ts:38`), and throws `MalformedWorkspaceEventError`—**permanently bricking event folding and `/live` replication for the entire workspace**.
2. **Broken Cross-Language `req_blake3` Idempotency Digest (`crates/sig-store/src/store/commands.rs:45-47, 211-213` vs `packages/sdk/src/command-idempotency.ts:11-36`):**
   - Rust computes `req_blake3 = blake3(serde_json::to_vec(&CommandRequest))` in **struct field declaration order** (`{"op_id":...,"command":{"verb":...,"args":{...}}}`).
   - TypeScript's `commandRequestDigest` (`command-idempotency.ts:11-26`) sorts object keys **alphabetically** (`{"command":{"args":{...},"verb":...},"op_id":...}`). The two digests **never match** on any command!
3. **`EnqueueMerge` Signs Arbitrary Unverified `envelope_blake3` Blobs & Mutates `task_key` Before Hashing (`crates/sigd/src/merge_api/enqueue.rs:321-330`, `crates/sig-store/src/decider/merge_facts.rs:508`, `crates/sigd/src/core_api/commands.rs:66-90`):**
   - When `EnqueueMerge` is submitted to `POST /v1/w/{ws}/commands`, `enqueue.rs:321` and `store/commands.rs:229` check only that `envelope_blake3` *exists* in CAS—**never deserializing the blob or checking that it matches `MergeEnvelope` for `(entry_id, repo_id, base_oid, candidate_oid, test_def_blake3)`** before signing the Ed25519 `MergeReceipt`!
   - Conversely, if a well-behaved client *does* upload a valid `MergeEnvelope` using a human `task_key` (`"GH-111"`) and sends `EnqueueMerge { task_id: Some("GH-111"), ... }`, `commands.rs:87` mutates `task_id` in-place to `"tsk_..."`, causing `replay_enqueue` (`enqueue.rs:418`) to mismatch its own stored envelope.
4. **`x-sig-expected-receipt-seq` Out-of-Band CAS Header Dropped on `FinalizeMerge` & Unbound from Idempotency (`crates/sigd/src/core_api/commands.rs:238-264`):**
   - `commands.rs:239` parses `x-sig-expected-receipt-seq` **only** for `ApproveMerge | EnqueueMerge`, silently setting `expected_seq = None` on `FinalizeMerge` right before passing `expected_seq` into `commit_release_command` (`line 261`)!
   - Moreover, `FinalizeMerge` with `state: Rejected | Conflict | InteractionFailed | Verifying` falls through `line 260` to raw `store.apply_command` (`line 278`), **skipping `ReleaseGate` custody updates**!
   - Because `x-sig-expected-receipt-seq` is an HTTP header rather than a field on `ApproveMerge` / `EnqueueMerge` / `FinalizeMerge`, `req_blake3` does not commit to the CAS precondition.
5. **Rust vs TypeScript Wire Schema Drift & Missing Protocol Versioning (`crates/sig-proto/src/lib.rs:581`, `crates/sig-proto/src/entities.rs:28`, `packages/sdk/src/generated/live-wire-schema.ts:13-23, 130`):**
   - `HarnessKind` in Rust (`lib.rs:581`) has 6 variants (`Claude, Codex, Agy, Cursor, Zed, Custom`), whereas TypeScript (`core.ts:388`, `live-wire-schema.ts:130`) has `'glm'`—sending `harness: "glm"` in `RegisterRun` from the TS SDK fails Rust serde deserialization with `400`!
   - Rust `Principal` (`entities.rs:28`) serializes `frustum: CapabilityFrustum`, which is completely absent from TypeScript's `Principal` interface (`core.ts:407`) and `live-wire-schema.ts:13`.
   - Neither `WorkspaceEvent`, `CommandRequest`, `/live` WebSocket handshake, nor `SidecarLiveDeltaWire` carries a wire schema version field.

---

### A2. `/v1/w/{ws}/live` WebSocket, `sidecar_delta` Split-Brain & Frustum Replay Paradox

1. **`sidecar_rx` `RecvError::Lagged` Forcibly Disconnects Every Slow WebSocket (`crates/sigd/src/core_api/live.rs:819-821`, `crates/sigd/src/state.rs:154`):**
   - `PresenceHub::sidecar_tx` is a `256`-slot broadcast channel (`state.rs:154`). Unlike `rx` (which catches up from SQLite on `Lagged` at `live.rs:698`) and `presence_rx` (which re-sends `presence_snapshot` on `Lagged` at `live.rs:741`), `sidecar_rx` executes **`Err(RecvError::Lagged(_)) => break;` (`live.rs:819-820`)**, tearing down the WebSocket connection whenever >=256 bus touches/acks/messages burst!
   - Upon reconnect (`packages/sdk/src/effect/live-replication.ts:148-151`), `makeLiveReplica` replays `/events`, which **does not contain `sidecar_delta`s** (touches, build updates, cursor acks, anchor updates)—leaving client sidecar state stale unless the UI separately re-polls `/bus/board`.
2. **`sidecar_delta` Broadcasts Private DM Previews Workspace-Wide (`crates/sigd/src/bus_api.rs:574-590`, `crates/sigd/src/core_api/live.rs:769-784`):**
   - When Alice sends a direct bus message `to: "bob"` (`to_principal_id: Some("p_bob")`), `bus_send` emits `SidecarLivePayload::BusMessagePosted` containing `preview` (140 chars of message text), `from_name`, `to`, and `topic`.
   - `live.rs:769-784` checks **only** channel frustum (`!restricted` -> `true`), streaming every DM's `BusMessageCard` preview over `/live` to **every connected browser/agent in the workspace**.
3. **Frustum `visible_head_seq` vs `hidden_event_placeholder` Timing Leak & O(N) Re-Replay Bomb (`crates/sig-store/src/frustum.rs:675-691`, `crates/sigd/src/core_api/live.rs:29-37, 398-477`):**
   - `project_snapshot` (`frustum.rs:675-691`) clamps `snap.workspace.head_seq` to `visible_head_seq` so restricted principals cannot observe hidden activity counts.
   - Immediately afterward, `GET /events?after=<visible_head_seq>` and `WS /live?after=<visible_head_seq>` emit `hidden_event_placeholder` (`seq: k, effects: []`) for **every single hidden event** (`live.rs:398-409, 470, 684`)! This both leaks the exact real-time timestamp and count of every hidden mutation AND forces any restricted viewer whose permitted repo was last touched at `seq = 5` in a `50,000`-event workspace to scan and download `49,995` empty placeholder frames on **every page reload**.
4. **Non-Atomic 3-Transaction Split-Brain & Blocking Async I/O in `bus_api.rs` (`crates/sigd/src/bus_api.rs:412-590, 721-776`):**
   - `bus_send` (`bus_api.rs:539-572`) commits `PostMessage` in Transaction 1 (emitting the live `MessageAppended` event before `BusMeta` exists!), writes `bus_messages/<msg_id>` in Transaction 2, and updates `bus_board/state` in Transaction 3—ignoring `store.apply_command_with_records` (`store/commands.rs:138`). Any `InboxScan` or `/live` consumer reading between Tx 1 and Tx 2 sees `read_bus_meta == None` and misclassifies a `Question` or `Answer` as an uncloseable `plain_envelope` (`bus_api.rs:947`).
   - Every handler in `bus_api.rs` (`bus_send_handler`, `bus_touch_handler`, `bus_inbox_handler`, `bus_board_handler`, `bus_publish_build_handler`) executes synchronous `WorkspaceStore` reads and `BEGIN IMMEDIATE` writes **directly on Tokio async worker threads** without `async_db::run_{read,write}_blocking`!

---

### A3. HTTP Routing, Error Envelope & Middleware Sins

1. **Non-2xx HTTP Statuses + Top-Level Envelope Pollution Break Streamable HTTP MCP (`crates/sigd/src/mcp_http/transport.rs:765-801`, `crates/sigd/src/policy_stages.rs:430-446`):**
   - JSON-RPC `tools/call` domain errors (`steer_pending`, `enqueue_policy_refused`, `workspace_cap_exceeded`, `steer_policy_refused`, `visitor_permission_denied`) return HTTP `409` or `403` instead of HTTP `200 OK` with `result: { content: [...], isError: true }`, causing standard MCP HTTP transports to throw an HTTP error before parsing `result`.
2. **JSON-RPC Batch Collapse in `governance_and_policy_stage_middleware` (`crates/sigd/src/policy_stages.rs:545-643`):**
   - When `POST /v1/w/{ws}/mcp` receives a JSON-RPC batch array `[call_1, call_2, call_3]` and any item triggers visitor refusal or steer quarantine/refusal (`lines 570, 585, 616, 626, 635`), the middleware immediately `return`s a **single JSON-RPC object** instead of a batch array, dropping all sibling calls in the batch and violating JSON-RPC 2.0 §6.
3. **Five Read-Only `GET` Endpoints Accidentally Locked Behind `require_operator_mode` (`crates/sigd/src/main.rs:573-579, 608-614, 745-751, 776-782, 802-808, 966-972`):**
   - Chaining `.get(...).post(...).route_layer(require_operator_mode)` (or `.get(...).put(...)`) blocks read-only `GET /v1/w/{ws}/programs/{slug}`, `GET /campaigns`, `GET /witnesses`, `GET /auditions`, `GET /sprints`, and `GET /keygate/providers` with `403` on public hosts—even though their sibling detail/list routes (`GET /programs`, `GET /campaigns/{id}`, `GET /witnesses/{id}`, `GET /auditions/{id}`, `GET /keygate/slots`) and MCP `sig_program_list { slug }` are open!
4. **Error Envelope & Side-Effect Idempotency Leaks (`crates/sigd/src/error_envelope.rs:57`, `crates/sigd/src/core_api/commands.rs:281`, `crates/sigd/src/policy_stages.rs:381`):**
   - `v1_error_envelope_middleware` (`error_envelope.rs:57`) only covers `/v1/*`, leaving `/git/*` (mixed plain-text and JSON errors), `/_matrix/sig/v1/*`, and `/preview/*` inconsistent; meanwhile `ResidentSpendError::Other` (`state.rs:234`) omits `"code"` even on `/v1/*` JSON responses (which `is_structured` skips!).
   - `commands.rs:281` and `loom_tools.rs:433` call `navi_api::dispatch_message_mentions` unconditionally after `apply_command`, re-triggering `@navi` LLM spend on idempotent retries (`ack.replayed_idempotent == true`).
   - `persist_quarantined_steer_value` (`policy_stages.rs:381`) mints a fresh random `Uuid` `msg_id`/`op_id` on every call, duplicating quarantined messages on retry.
   - `ResolveDissent` (`decider/merge_facts.rs:793`) restricts resolution strictly to `dissent.approver_id == ctx.actor.principal_id`; if that human is revoked, no Workspace Owner can ever clear the dissent.

---

### A4. Capability (`SigCapV1`), Discharge, Keygate SSE & Smart-Git Push-Jail Sins

1. **Visitor Command Execution Runs as Unrestricted `p_runner` (`crates/sigd/src/governance_and_tattler_api.rs:298-323`):**
   - `execute_visitor_command_if_permitted` and `execute_visitor_steer_if_permitted` submit visitor commands under `runner.principal_id` (`p_runner`), bypassing `authorize_scope` frustum checks and stamping system supervisor identity on visitor mutations.
2. **Unauthenticated `GET /v1/signing-key` Arbitrary Key-File Creation (`crates/sigd/src/governance_and_tattler_api.rs:350-359`):**
   - Uses `peek_unverified_ws_id` without MAC verification or workspace existence check before calling `load_or_create_workspace_key(&state.data_dir, &resolved_ws)`.
3. **`SigCapV1` Enforcement Holes Across MCP, `/commands`, and `authenticate_mutator` (`crates/sigd/src/cap_auth/{mod,caveats}.rs`, `crates/sigd/src/state.rs:887`):**
   - **Token-priced checkpoint bypass (`caveats.rs:624, 764` + `mcp_http/checkpoints.rs:187-212`):** `report_checkpoint` does not receive `rtok`; passing `input_tokens`/`output_tokens` without `spent_nd` bypasses `rtok.max_spend_nd`.
   - **Non-`RunBound` multi-run spend amplification (`caveats.rs:308-356, 603-651`):** An attenuated `SigCapV1` with `MaxSpendNd(X)` and `ScopeGlobs` (without `RunBound`) is never tracked in `cap_spend_scopes` across `UpdateRunProgress`/`sig_report_checkpoint`/`sig_complete_run`, can spend `X` on arbitrarily many runs, and can invoke `sig_program_put` / `sig_program_run` or `CreateTask` ignoring `ScopeGlobs` and `MaxSpendNd`.
   - **`RunBound` escape via `sig_bus` (`caveats.rs:827`, `cap_auth/mod.rs:647`):** Every `RunBound` token gets `#coordination` access and unrestricted `sig_bus` access—allowing it to broadcast to `@all`, create arbitrary `#coordination` threads, and spoof workspace-wide `publish_build` status.
   - **Anti-monotonic `authenticate_mutator` (`state.rs:887-891` + `cap_auth/mod.rs:300-307`):** A `SigCapV1` with `RequireHumanDischarge` + `ExpiresAtMs` passes `authenticate_mutator` (`is_delegated == false`), **until** the holder narrows it with `AllowedRepos(["repo_a"])`, which flips `is_delegated = true` and causes `authenticate_mutator` (`publish`, `land`, etc.) to reject the *more* restricted token with `403`!
   - **`normalize_channel_slug` non-idempotence & emoji widening (`entities.rs:372-390`, `capability_token.rs:347`):** Attenuating `AllowedChannels(vec!["🔒"])` normalizes `"🔒"` to `"general"`, silently granting `#general` access instead of rejecting an empty slug; 49+ char slugs with `-` at byte 48 truncate with a trailing `-` (`f(f(x)) != f(x)`).
4. **`SigDischargeV1` Stranded `PENDING` on `5xx`/Cancel & Burned on MCP Tool Errors (`crates/sigd/src/cap_auth/mod.rs:257-269`):**
   - If a handler returns `5xx` (`!response.status().is_server_error()` is `false`) or the client drops the connection while `next.run(rebuilt).await` is in flight, `finish_discharges` never runs—stranding the one-shot discharge in `pending_discharges` permanently (`409 replayed_human_discharge` on retry).
   - Conversely, on MCP (`POST /v1/w/{ws}/mcp`), rejected tool calls return HTTP `200 OK` (`is_success() == true`) with `isError: true`, so `finish_discharges(..., true)` permanently burns the human discharge on a failed call.
5. **Duplicate `reconcile_keygate_liability_handler` Corrupts Workspace Cap & Grant Liabilities (`crates/sigd/src/main.rs:183-332`):**
   - Passing `grant_id` to `POST /v1/w/{ws}/keygate/reconcile-liability` hits the shadow handler in `main.rs`, skipping `WorkspaceCapShard` reconciliation (leaking `workspaces.budget_held_nd` forever) and subtracting `-current_liability` for the entire grant even when reconciling a single `hold_id`.
6. **Keygate SSE Streaming Overcharge, Premature Buffering & Ctrl-C Liability Lockup (`crates/sig-exec/src/gateway/sse.rs:226, 248-354`, `crates/sig-exec/src/gateway/proxy.rs:196, 299-324`):**
   - OpenAI `/v1/chat/completions` (`stream: true`) omits `usage` unless `"stream_options": {"include_usage": true}` is set; Keygate never injects it, so `final_provider_cost` (`sse.rs:226`) charges the **entire worst-case hold** on every OpenAI stream.
   - `finishes_event_stream` (`sse.rs:248-274`) stops forwarding bytes to the client as soon as `finish_reason` or `message_stop` appears, buffering the tail until upstream TCP EOF; an upstream connection reset after `[DONE]` drops the buffered completion and quarantines the full hold into `unknown_liability_nd` even when `usage` was already parsed!
   - Client mid-stream disconnect (`sse.rs:325`) drops `GatewayDispatch`, quarantining 100% of `reserved_nd` into `unknown_liability_nd` instead of settling observed/streamed token lower-bound or bounding cancellation liability.
7. **Smart-Git HTTP Push Jail Bypassed by Human Credentials & Blind `403` Errors (`crates/sigd/src/git_http.rs:485-486, 543-548, 862-883`, `crates/sig-cli/src/wrap.rs:731`):**
   - `need_foreign_claim_precheck` (`git_http.rs:486, 862`) is gated on `actor.kind == PrincipalKind::AgentOffice`! Because `sig wrap` (`wrap.rs:731`), `sig go`, `sig pair`, and local CLI profiles push using the parent human's `credentials.json` (`PrincipalKind::Human`), **all local `sig wrap`/`sig go` pushes completely ignore foreign live fenced scope claims**!
   - When `git_http.rs:547` or `870` rejects a push pre-CGI with HTTP `403` JSON (`scope_held_by_other` / `allowed_ref_prefix`), Git's `remote-curl` client discards the `403` body and prints only `The requested URL returned error: 403`—hiding the exact path and holder that the `pre-receive` hook's `remote:` sideband was built to show!

---

## Part B — Agent-Experience (AX) Friction, Lies & Harness Footguns

Walking SIG v2 through the eyes of an actual coding agent (`Claude Code`, `Codex`, `Gemini/Antigravity`, `Cursor`) reveals why agents experience friction or fall off the happy path:

### B1. MCP Tool Discovery, Output Truncation & Session Lifecycle

1. **The `sig_list_all_tools` / `SIG_MCP_COMPACT=1` Mirage (`crates/sig-proto/src/mcp.rs:595-656`):**
   - Real MCP harnesses register `tools/list` as static tool schemas in the LLM API request at startup; they do **not** let the model invent undeclared tool names mid-conversation after reading JSON text from `sig_list_all_tools`.
   - `COMPACT_TOOL_NAMES` (`7` tools) omits `sig_poll_inbox`, `sig_report_checkpoint`, `sig_complete_run`, `sig_read_common_ground`, `sig_post_thread`, `sig_blob_get`, and `sig_ask_human`—crippling any agent launched with `?compact=1` / `SIG_MCP_COMPACT=1`.
   - Meanwhile, the full `28`-tool catalog has bloated overlapping tools (`sig_image_read` is 100% subsumed by `sig_symbol_context` `span`/`def_key` at `mcp_http/mod.rs:131-134`; `sig_program_eval` duplicates `sig_program_list` + `sig_program_run` + `sig_program_eval_policy` at `coordination_tools.rs:80-89`; `sig_post_thread` and `sig_handoff` overlap on plain handoffs). Contracting `28 -> ~14` orthogonal tools eliminates `sig_list_all_tools` and `compact` mode completely!
2. **Destructive Mid-JSON Output Truncation (`crates/sig-proto/src/mcp.rs:13-14, 29-53`, `crates/sigd/src/mcp_http/transport.rs:752-758`):**
   - Most HTTP MCP tools are hard-capped at `MAX_HTTP_TOOL_OUTPUT_BYTES = 8_192` (`8 KiB`, and `MAX_STDIO_TOOL_OUTPUT_BYTES = 2_048` in `sig-cli`). When a response is `8,193` bytes (e.g. `sig_program_list { slug }` on a 250-line TypeScript program, `sig_workspace_pulse` on an active workspace, or `sig_cut_get`), `bound_output_with_limit` **throws away the valid JSON object** and returns `{"truncated": true, "full_bytes": 9412, "next_action": "Narrow the query (lower limit, a specific thread_id or run_id)...", "preview": "{\"ok\":true,..."}`—giving impossible advice on tools that have **no** `limit`/`offset` parameter and forcing the LLM to parse double-escaped broken JSON fragments out of `"preview"`.
3. **Hosted MCP `30m` Session Reaper vs Long-Thinking Agents (`crates/sigd/src/state.rs:1001-1022`, `crates/sigd/src/mcp_http/transport.rs:383-404, 589-614`):**
   - `sig mcp-config` (`mcp.rs:784-844`) configures all four harnesses (`claude`, `codex`, `cursor`, `agy`) to connect directly to Hosted Streamable HTTP (`/v1/w/{ws}/mcp`), **not** `sig mcp` stdio.
   - If an agent spends 31 minutes reading code and running local tests before calling `sig_report_checkpoint`, `reap_idle_sessions_and_locks` evicts its `Mcp-Session-Id` (`IDLE_TTL_MS = 30m`), returning `404 Not Found` (`transport.rs:398`). Harnesses without automatic 404 session re-init fail the tool call outright; harnesses that *do* re-init get a new `session_id`, changing `derive_deterministic_mcp_op_id` (`transport.rs:589`) across the retry boundary.
   - Note: `McpSession` (`transport.rs:30-36`) stores **only** `(session_id, ws_id, principal_id, created_at_ms, last_seen_ms)`—zero stateful resources! Rejecting a valid bearer-authenticated `tools/call` with `404` solely because an idle timestamp Map entry expired serves no purpose when bearer auth already authenticates `(ws_id, principal_id)` on every request.

---

### B2. Peer Coordination Bus (`sig_bus`) & `/SKILL.md` Footguns

4. **`sig_bus` `touch` / `send` Piggybacked `ambient_unread` Silently Eats Unread Inbox Messages (`crates/sigd/src/bus_api.rs:689-719, 1202, 1249-1256`):**
   - Calling `sig_bus { action: "touch", files: ["src/foo.rs"] }` defaults to `ambient: true`, which scans up to 20 unread `to_me` messages, truncates each to `2,000` bytes, attaches them to the `touch` response, **and immediately calls `bus_ack` (`bus_api.rs:708`) advancing the caller's `to_me` cursor**!
   - An agent calling `touch` to check file overlap—and then calling `sig_bus { action: "inbox", to_me_only: true }`—finds **0 unread messages**, because `touch` silently marked them read!
5. **`sig_bus` `touch` `repo_id` Asymmetry Hides Overlapping Peers (`crates/sigd/src/bus_api.rs:794`):**
   - `overlapping_peers` filters by `touch.repo_id == repo_id` (`Option<String>` equality). In a single-repo workspace where Agent A runs `sig bus touch src/lib.rs` (CLI omits `repo_id` -> `None`) and Agent B calls MCP `sig_bus { action: "touch", files: ["src/lib.rs"], repo_id: "repo_main" }` (`Some("repo_main")`), **`None != Some("repo_main")` evaluates to `false` and BOTH agents are told `"0 peers in these files"` while editing the exact same file!**
6. **`/SKILL.md` Lies About the Zero-Ceremony "Fast Path" (`crates/sigd/src/onboarding_api.rs:448`):**
   - `/SKILL.md` instructs Hosted HTTP MCP agents: *"Fast Path: Skip `sig_propose_plan` and `sig_claim_scope`. Edit and test directly, check `sig_poll_inbox`, then record `sig_report_checkpoint` (`checkpoint_oid`), submit via `sig_enqueue_merge`, and close cleanly with `sig_complete_run`."*
   - **Trap 1 (Missing `run_id`):** Hosted HTTP MCP agents (configured via Section 1 of `/SKILL.md`) have no `$SIG_RUN_ID` env var! If they skip `sig_claim_scope`, they have **no `run_id`** to pass to `sig_poll_inbox`, `sig_report_checkpoint` (`required: ["run_id", "checkpoint_oid"]`), or `sig_complete_run` (`required: ["run_id"]`), forcing them to hallucinate a `run_id`!
   - **Trap 2 (Missing Git Push Recipe):** `sig_report_checkpoint` and `sig_enqueue_merge` on hosted repos fail with `commit_not_pushed` unless the commit is pushed to `refs/heads/sig/<run_id>` on `{server_url}/git/{ws}/{repo_id}.git`, yet `/SKILL.md` never mentions the `/git/` URL, `refs/heads/sig/<run_id>` ref jail, or `Authorization: Basic` git credential setup!
   - **Trap 3 (`repo_id` vs `slug` Trap on `sig_enqueue_merge`):** `sig_workspace_pulse` and `sig_symbol_context` accept repo `slug`s, whereas `merge_api/enqueue.rs:193` only resolves repo `slug`s when `program_run_id.is_some()`—so an MCP agent passing `repo_id: "my-repo"` (slug) to `sig_enqueue_merge` gets `404 repository not found`!

---

### B3. Local CLI & Harness Lifecycle (`sig hook`, `sig wrap`, `sig go`, `sig pair`, `sig acp`)

7. **`sig hook` `35ms`/`256 KiB` Stdin Truncation + Full-Snapshot Steer Timeout + Unbounded AST Scan (`crates/sig-cli/src/hooks.rs:39-44, 390-406, 746, 884-888, 975, 1146`):**
   - Every `PostToolUse` with tool output `> 256 KiB` fails JSON parsing in `read_hook_stdin_nonblocking`, silently disabling transcript capsules and `live_touch`.
   - Every pending steer triggers `client.snapshot().await` inside a `260ms` timeout (`hooks.rs:885, 1111`), dropping steers on large workspaces (`GET /steers` should return `author_kind`, `author_role`, `author_revoked`, and `thread_quarantined` directly!).
   - `compute_post_tool_symbol_preflight_nudge` (`hooks.rs:975`) scans and parses up to `1,024` files synchronously before `stdout` flush without any timeout guard.
   - `inbox.rs:38-44` vs `checkpoints.rs:388`: `sig_poll_inbox` uses cursor key `principal:<pid>:run:<rid>` for `RunBound` tokens while `sig_report_checkpoint` advances `run:<rid>`, leaving `sig_poll_inbox` cursors unadvanced after checkpoint binding; meanwhile `mcp_http/mod.rs:203` dispatches mutating `poll_inbox` onto `run_read_blocking` instead of `run_write_blocking`, and `checkpoints.rs:497` appends duplicate `TurnCapsule`s on idempotent checkpoint retries.
8. **`sig wrap` Terminal `spent_nd` Regression & `/tmp` `atime` Fragility (`crates/sig-cli/src/wrap.rs:178-215, 746-774`):**
   - `wrap.rs:746` finishes the run using `attempt_fence: 1`, `preview_url: None`, and `spent_nd: tail_summary.spent_nd` (`0` on interactive PTY sessions), failing with `400 spent_nd must be monotonic` whenever the wrapped agent recorded spend via MCP or hooks!
   - `$SIG_STEER_FILE` confirmation via filesystem `atime` fails completely on `noatime` `/tmp` mounts.
9. **`sig go --wait-claim` `200ms` Write-Quota Suicide (`crates/sig-cli/src/go.rs:433-452`):**
   - Polls mutating `POST /v1/w/{ws}/claims` every `200ms` (`300` `event_write`s/min), burning through quota and crashing on `429` instead of waiting on `/live` or a read-only long-poll.
10. **CLI Output & Protocol Inconsistencies (`crates/sig-cli/src/bus_cmd.rs:615, 633, 650`, `crates/sig-cli/src/acp_cmd.rs:411, 522`, `crates/sig-cli/src/pair_cmd.rs:454-463`):**
    - `sig bus send`, `ask`, and `reply` accept `--json` (`lines 110, 127, 141`) but ignore it and always dump pretty JSON, whereas `inbox`, `board`, `touch`, and `publish-build` print human text unless `--json` is passed.
    - `sig acp` polls `GET /events` over HTTP every `250ms` (`acp_cmd.rs:411`) instead of subscribing to `/live`, and spawns `--delegate-cmd` via `sh -c` (`acp_cmd.rs:522`) without minting a run-scoped `sig_cap_...` `SIG_CONFIG_FILE`.
    - `sig pair` (`pair_cmd.rs:455-462`) hardcodes `attempt_fence: 1` and `preview_url: None` on `pair_*` run heartbeats.

---

## Part C — Concrete Protocol Contraction & Cleanup Specs (Worker-Ready)

Each packet below is self-contained, file-disjoint where possible, and ready to farm to supervised implementation workers with crisp falsifiable tests.

### `WP-P1`: Fix Streamable HTTP MCP JSON-RPC Compliance, Batch Middleware & Tool Contraction (`28 -> 15` Tools)
- **Files:** `crates/sig-proto/src/mcp.rs`, `crates/sigd/src/mcp_http/{mod,transport,coordination_tools}.rs`, `crates/sigd/src/policy_stages.rs`, `crates/sigd/src/state.rs`
- **Changes:**
  1. In `mcp_http/transport.rs:765-801` and `policy_stages.rs:430-446`, **always return HTTP `200 OK`** for JSON-RPC `tools/call` domain/policy/cap refusals (`steer_pending`, `enqueue_policy_refused`, `workspace_cap_exceeded`, `steer_policy_refused`, `visitor_permission_denied`), keeping all structured error fields (`ok: false`, `code`, `unread_steer_msg_ids`) inside `result.content[0].text` with `result.isError = true` and removing non-standard top-level `"ok"`/`"code"` keys from the JSON-RPC envelope (update any integration tests asserting HTTP `409` on `/mcp` to assert `200` + `result.isError == true`).
  2. In `policy_stages.rs:545-643`, evaluate JSON-RPC batch arrays **per-item** and return a JSON array of replies matching the batch, never collapsing a batch into a single object.
  3. In `mcp_http/transport.rs:383-404, 589-614`, auto-vivify expired `Mcp-Session-Id`s on authenticated non-`initialize` calls (or extend `IDLE_TTL_MS` to `24h`) and remove `session_id` from `derive_deterministic_mcp_op_id` so retries across reconnects stay idempotent.
  4. Raise `MAX_HTTP_TOOL_OUTPUT_BYTES` from `8 KiB` to `32 KiB` (`MAX_STDIO_TOOL_OUTPUT_BYTES` to `32 KiB`), and contract duplicate MCP tools in place: delete `sig_image_read` (subsumed by `sig_symbol_context`), delete `sig_program_eval` (subsumed by `sig_program_*` or fold `list`/`put`/`run`/`eval_policy` into one `sig_program` tool), remove broken `COMPACT_TOOL_NAMES` + `sig_list_all_tools` so `tools/list` always registers the complete callable toolset with the LLM harness.
- **Verification:** `cargo test -p sig-proto mcp` && `cargo test -p sigd --test e2e_hosted_mcp_and_steer`

### `WP-P2`: Seal Visitor `p_runner` Privilege Escalation, Unauthenticated `/v1/signing-key` DoS & Public-Host `GET` Route Layers
- **Files:** `crates/sigd/src/governance_and_tattler_api.rs`, `crates/sigd/src/policy_stages.rs`, `crates/sigd/src/main.rs`
- **Changes:**
  1. In `governance_and_tattler_api.rs:298-323`, **never execute visitor commands or steers as `p_runner`!** Pass an explicit visitor-allowance flag into `store.apply_command` / `authorize_scope` so the command executes as `actor.principal_id` (enforcing `actor.frustum` on repos/threads/docs/runs and recording honest `actor.principal_id` authorship), and clamp visitor task `budget_limit_nd` to `visitor_agent_max_spend_nd`.
  2. In `governance_and_tattler_api.rs:350-359` (`get_server_signing_key_handler`), authenticate the token (or verify `state.store.get_workspace(&ws_id).is_ok()`) and call a **read-only** `load_existing_workspace_key`—never creating key files for unauthenticated/non-existent workspace IDs.
  3. In `policy_stages.rs:381-402`, derive deterministic `msg_id` / `op_id` from caller `op_id` on quarantined steers so retries are idempotent.
  4. In `main.rs:573, 608, 745, 776, 802, 966`, apply `require_operator_mode` **only** to `post(...)` / `put(...)` method handlers, leaving read-only `GET /programs/{slug}`, `GET /campaigns`, `GET /witnesses`, `GET /auditions`, `GET /sprints`, and `GET /keygate/providers` accessible on public hosts.
- **Verification:** `cargo test -p sigd --test e2e_public_ship_governance_and_presence` && `cargo test -p sigd --test e2e_frustum_and_outbox`

### `WP-P3`: Seal `SigCapV1` / `SigDischargeV1` Enforcement Gaps & Channel Slug Widening
- **Files:** `crates/sig-proto/src/{entities,capability_token}.rs`, `crates/sigd/src/cap_auth/{mod,caveats}.rs`, `crates/sigd/src/mcp_http/{mod,checkpoints,run_tools}.rs`, `crates/sigd/src/state.rs`
- **Changes:**
  1. Pass `rtok: Option<&RunTokenCaveats>` into `WorkspaceKernel::report_checkpoint` (`checkpoints.rs`) and `run_tools::complete_run`; enforce `rtok.max_spend_nd` **after** computing `target_spent_nd` (covering server-priced `input_tokens`/`output_tokens`), and persist cumulative spend into `cap_spend_scopes` for non-`RunBound` tokens with `MaxSpendNd`.
  2. Fix `checkpoints.rs:388` to advance the exact same cursor scope key (`inbox::scope_key_for(actor, Some(&run_id))`) that `sig_poll_inbox` reads, guard `record_turn_capsule_for_run` (`checkpoints.rs:497`) with `if !replayed_idempotent`, and dispatch `sig_poll_inbox` (`mcp_http/mod.rs:203`) on `run_write_blocking`.
  3. In `cap_auth/caveats.rs:827`, restrict `RunBound` tokens on `sig_bus`: forbid `publish_build`, enforce `rtok.scope_globs` + `rtok.repo_id` on `touch`, and tag/restrict `send`/`ask` so a quarantined `RunBound` token cannot spoof workspace builds or escape channel quarantine. Also block `sig_program_put`/`sig_program_run` on attenuated `SigCapV1` tokens (`rtok.run_id.is_empty()`).
  4. In `entities.rs:372-390`, `trim_matches(['-', '.', '_'])` **after** slicing to 48 chars so `normalize_channel_slug` is idempotent, and in `capability_token.rs:642` reject `AllowedChannels` entries whose normalized slug would collapse from non-empty punctuation/emoji to empty (`"general"` fallback must never fire inside capability caveats!).
  5. In `cap_auth/mod.rs:257-269`, wrap `RequestDischargeScope` in a drop guard that releases `PENDING` reservations on `5xx` (when no mutation committed), and inspect MCP JSON-RPC reply `isError` / `error` so failed MCP tool calls release rather than consume one-shot `SigDischargeV1` tokens.
- **Verification:** `cargo test -p sigd --test e2e_unified_sigcap_attenuation` && `cargo test -p sigd --test e2e_readiness_and_run_tokens`

### `WP-P4`: Unify Keygate Liability Reconciliation & Fix SSE Streaming Overcharge / Premature Buffering
- **Files:** `crates/sigd/src/main.rs`, `crates/sigd/src/publish_keygate_api/discharge_verify.rs`, `crates/sig-exec/src/gateway/{proxy,sse}.rs`
- **Changes:**
  1. **Delete** the broken shadow `reconcile_keygate_liability_handler` in `crates/sigd/src/main.rs:169-332` and route `/v1/w/{ws}/keygate/reconcile-liability` directly to `publish_keygate_api::reconcile_keygate_liability_handler` (`discharge_verify.rs:46`), extending it cleanly if grant-level batch iteration over unresolved `hold_id`s is needed so **every** reconciliation goes through `workspace_cap_cell` + `reconcile_journaled_liability` + `commit_keygate_bill`.
  2. In `sig-exec/src/gateway/proxy.rs` (`prepare_gateway_request`), when forwarding a streaming (`"stream": true`) JSON request to `/v1/chat/completions` (`openai`-compatible), inject `"stream_options": {"include_usage": true}` if absent so OpenAI streams always report exact `usage` instead of charging the full worst-case hold!
  3. In `sig-exec/src/gateway/sse.rs:276-355`, stream `message_stop` / `[DONE]` lines directly to `client` without withholding them until upstream TCP EOF, and if `usage` was already extracted from `message_delta` / final chunk before an upstream EOF reset, settle `usage` cleanly rather than quarantining the full hold into `unknown_liability_nd`.
- **Verification:** `cargo test -p sig-exec` && `cargo test -p sigd --test e2e_zero_islands_publish_preview_keygate`

### `WP-P5`: Fix Wire `NanoUsd` Safe-Int / String Codec, `MergeEnvelope` Verification, CAS Preconditions & Decider Guards
- **Files:** `crates/sig-proto/src/{lib,commands}.rs`, `crates/sig-store/src/{store/commands,decider/merge_facts,decider/chat,decider/tattles}.rs`, `crates/sigd/src/{core_api/commands,merge_api/enqueue}.rs`, `packages/sdk/src/{command-idempotency,event-decode}.ts`, `packages/sdk/src/types/core.ts`
- **Changes:**
  1. Enforce a ceiling `MAX_SAFE_NANO_USD: i64 = 9_007_199_254_740_991` (`~$9.007M`, fitting IEEE-754 safe integer) on wire `NanoUsd` inputs (or accept both integer and decimal string in serde + Effect schema) and clamp MCP JSON Schema `"maximum"` to `9007199254740991` so JS clients and `decodeWireEvent` never brick on `i64::MAX`. Sync `HarnessKind` (`Glm`) and `Principal.frustum` between `sig-proto` and `@superintelligent/sdk`.
  2. Align `commandRequestDigest` in `packages/sdk/src/command-idempotency.ts` with Rust canonical request hashing (hash canonical sorted-key JSON on both Rust and TS sides).
  3. In `merge_api/enqueue.rs:188-202, 321-330`: resolve repo `slug` for **all** callers (not just `program_run_id.is_some()`), resolve `task_key -> task_id` *before* computing/verifying `MergeEnvelope`, and **always load and verify `matches_stored_envelope`** when `envelope_blake3` is supplied on `/commands`!
  4. Move `expected_receipt_seq: Option<u64>` onto `ApproveMerge` / `FinalizeMerge` / `EnqueueMerge` (keeping header fallback), honor it for `FinalizeMerge` (`commands.rs:239`), route all `FinalizeMerge` states through `commit_release_command`, enforce `enforce_claim_fence` on `UpdateRunProgress` whenever `touched_paths` is non-empty (even when `checkpoint_oid.is_none()`), skip `dispatch_message_mentions` when `ack.replayed_idempotent`, enforce `observer_id == ctx.actor.principal_id` in `FileTattle` (`tattles.rs:52`), allow Workspace `Owner` to resolve orphaned dissents from revoked principals (`merge_facts.rs:793`), and require thread creator / supervisor / owner on cross-channel `UpdateThreadTopic` moves.
- **Verification:** `cargo test -p sig-store` && `cargo test -p sigd --test e2e_signed_receipts_and_fenced_release` && `pnpm --filter @superintelligent/sdk test`

### `WP-P6`: Cure `/live` WebSocket Lag Disconnects, DM Sidecar Leaks, Frustum Catch-Up Storm & Atomic `sig_bus`
- **Files:** `crates/sigd/src/core_api/live.rs`, `crates/sigd/src/bus_api.rs`, `crates/sig-store/src/frustum.rs`, `packages/sdk/src/effect/live-replication.ts`
- **Changes:**
  1. In `live.rs:819-821`, **never `break` the WebSocket on `sidecar_rx` `RecvError::Lagged`**! Instead emit `{"type": "sidecar_delta", "kind": "reconnected"}` (already in `SidecarLiveDeltaWire` at `live-wire-schema.ts:659`!) so the client refreshes sidecar state without dropping its event socket.
  2. In `live.rs:769-784`, filter `SidecarLivePayload::BusMessagePosted` so non-broadcast messages with `to_principal_id: Some(target)` are pushed **only** to `target` and `from_principal_id` (or channel-permitted recipients when broadcast).
  3. Separate `sync_cursor_seq` (true head `seq` used for `/events?after=` and `/live?after=`) from `visible_head_seq` on `GET /snapshot` so restricted viewers resume `/live` at current `head_seq` in `O(1)` instead of re-scanning `50,000` old events on reload, and suppress `hidden_event_placeholder` emissions on live tail (advancing cursor only on visible events or coarse periodic sync watermark).
  4. Refactor `bus_api.rs`: wrap all DB work in `async_db::run_{read,write}_blocking`, commit `PostMessage` + `bus_messages` + `bus_board` atomically in **one** `store.apply_command_with_records` transaction, default `ambient_unread` on `touch`/`send` to **peek (`ack: false`)** (returning `unread_to_me_count` + previews without silently advancing `to_me` cursor!), and match `touch` overlaps when either side's `repo_id` is `None` in a single-repo workspace (or auto-resolve default repo).
- **Verification:** `cargo test -p sigd --test e2e_peer_bus` && `cargo test -p sigd --test e2e_frustum_and_outbox`

### `WP-P7`: Fix Smart-Git Push Jail Claim Enforcement & Git-Visible `remote:` Refusal Diagnostics
- **Files:** `crates/sigd/src/git_http.rs`, `crates/sig-cli/src/wrap.rs`
- **Changes:**
  1. In `git_http.rs:485-486, 640, 862`, enforce `foreign_claims` for **every** push (`Human` and `AgentOffice` alike, exempting only the run/principal that owns the claim!), and in `wrap.rs:731` push checkpoints using the run's minted `child_profile.token` (`sig_cap_...`) rather than the parent human's un-attenuated token!
  2. When a Smart-Git `POST .../git-receive-pack` push is refused by `allowed_ref_prefix`, `scope_held_by_other`, or `evaluatePush`, **return a valid Smart-Git `application/x-git-receive-pack-result` pkt-line `unpack` / `ng <ref> <reason>` + sideband-2 `remote: ...` response (or let `git http-backend` invoke `pre-receive` with the refusal reason in env)** instead of raw HTTP `403` JSON that `git push` swallows!
- **Verification:** `cargo test -p sigd --test e2e_authz_and_git_truth`

### `WP-P8`: Fix `sig hook`, `sig wrap`, `sig go` & `/SKILL.md` Local Harness Lifecycle
- **Files:** `crates/sig-cli/src/{hooks,wrap,go,bus_cmd,acp_cmd,pair_cmd}.rs`, `crates/sigd/src/{core_api/live,onboarding_api}.rs`
- **Changes:**
  1. **Fix `sig hook` (`hooks.rs`):** Stream-parse `stdin` (or extract top-level header fields / raise cap to `8 MiB` with `150ms` read budget) so large `PostToolUse` tool outputs never truncate JSON; enrich `GET /v1/w/{ws}/steers` (`live.rs:203-222`) to include `author_kind`, `author_role`, `author_revoked`, and `quarantined` directly on each steer item, **deleting `client.snapshot().await` from `hooks.rs:885` and `wrap.rs:369`**; wrap `compute_post_tool_symbol_preflight_nudge` inside a `60ms` timeout using cached git-tracked index rather than cold directory walk.
  2. **Fix `sig wrap` (`wrap.rs`):** Before sending `wrap:finish:{run}` (`wrap.rs:746`), fetch `GET /runs/{run}` (or current run row) and use `attempt_fence = cur.attempt_fence`, `spent_nd = cur.spent_nd.max(tail_summary.spent_nd)`, and `preview_url = cur.preview_url` so MCP/hook spend or preview registration during the run never causes `400 spent_nd must be monotonic` or wipes `preview_url`! Replace `/tmp` `atime` steer guessing with explicit `sig hook` / MCP cursor receipts (falling back to leaving sidecar steers in `DeliveredHook` rather than guessing from filesystem `atime`).
  3. **Fix `sig go --wait-claim` (`go.rs:418-453`):** Replace `200ms` mutating `POST /claims` spin-loop with `/live` WebSocket wakeup (or exponential backoff `GET /claims` read polling `1s..5s`) so waiting never burns `event_write` quota.
  4. **Fix `/SKILL.md` (`onboarding_api.rs:379-478`) & CLI polish:** Document how Hosted HTTP MCP agents obtain a `run_id` (auto-minted on first `sig_report_checkpoint` when `run_id` is omitted, or via `sig_claim_scope`) and the exact Smart-Git push one-liner (`git push ... HEAD:refs/heads/sig/<run_id>`); honor `--json` in `sig bus send/ask/reply` (`bus_cmd.rs:615,633,650`).
- **Verification:** `cargo test -p sig-cli` && `cargo test -p sigd --test e2e_sigd_cli_mcp`
