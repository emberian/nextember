# 16b: WorkspaceKernel, SessionSeed epistemics, and daemon twin exorcism

Lane scope: `sig-cv/{session_seed,obligations,assumptions,transcript,lib}.rs`, `sigd/{workspace_kernel,seed_api,coordination_api,discussions/mentions,mesh_analyze_api/*,witness/*}`.
Nothing was built or run, per the lane rules. Every claim below comes from reading the source.

## Edits landed (2 files, +84 / −20, net **+64 LOC**)

### 1. Seed event projection leaked to unrestricted non-owners (`seed_api.rs::load_visible_snapshot_and_events`)
If `!actor.frustum.has_observer_restrictions()`, the function returned the **raw** event log. A non-owner `AgentOffice` principal with no repo, channel or rank restriction is the common case. Its seat obligations (`seat_events_from_workspace_events`) were therefore built from:
- whispers addressed to other principals,
- unreleased `VisibilityBarrier` peer replies,
- foreign bus cards,
- unblinded wish witnesses.

The store already handles this case: `project_unrestricted_event` / `event_has_directed_message_or_wish_for_non_owner` exist for it. The short-circuit skipped them.

**Fix:** every caller now goes through `sig_store::frustum::project_events_for_principal`. That is one batched `VisibilityGraph`, so restricted catch-up costs no extra quadratic work. This applies to `list_veterans`, `run_obligations`, `compile_session_seed` and the fork seed.

### 2. Retracted message bodies leaked into every seed (`build_projected_affordances`)
The synthetic `sig status --json` affordance printed `recent_messages[].body_md` from `snap.messages`, and that is the **original** body. `hydrate_parent_seed_turns` already looked up `discussion.revisions` for the same reason, but the affordance builder did not. So a `[WITHDRAWN]` or secret-expunged message reached the agent verbatim, in every preset including FreshEyes.

**Fix:** a new `current_message_body(discussion, msg_id, original)` returns the latest revision, or the canonical tombstone via `substitute_withdrawn_message`. `discussion` is now threaded into `build_projected_affordances` at both call sites.

### 3. Unfinished: assumption pinning was client-only
Only `MessageNotWithdrawn` atoms were pinned, and only on parent user prompts. `BlobAt` came from `ReadFile` turns, but no hydrator ever sets `repo_id` / `blob_oid`. `FactAt` and `SymbolSigAt` were **never produced by daemon code**. They appear only in `sig-cv/tests/session_seed.rs` and in caller-supplied `req.assumptions`. The fork path passed `assumptions: Vec::new()`. So the oracle's `fact_valid_at` arm was real but never reached in production.

**Fix:** `build_projected_affordances` now returns `(affordances, atoms)`:
- `FactAt { fact_id, head_oid: None }` for every surfaced `Observed` / `Decided` fact. Attested facts are left out because unverified lore cannot ground a seed.
- `MessageNotWithdrawn` for every surfaced live message.

`compile_session_seed_handler` merges these with `req.assumptions`. The fork seed now pins them too, where before it pinned nothing.

### 4. Agent monologue was replayed as user prompts (`hydrate_parent_seed_turns`)
Every thread message became `HydratedSeedTurn::UserPrompt`, including the seat's own posts (`author_id == run.producer_id`). FreshEyes keeps user prompts, so it kept the agent's prior monologue as if a human had typed it. That breaks the "strip 100% of prior assistant monologue" guarantee.

**Fix:**
- The seat's own posts become `AssistantProse`. Continue and Starred keep them; FreshEyes drops them; retracted ones are skipped.
- Turns are now stable-sorted by `at_ms`. Before, all thread posts came ahead of all capsule blocks, so the obs-mask "tail" was not the most recent turns.

### 5. Claude `stop_reason` (`transcript.rs::claude_assistant_message`)
Assistant records that carry `tool_use` blocks now say `stop_reason: "tool_use"` instead of `"end_turn"`, which matches what Claude Code writes. The ingest parsers do not read `stop_reason` (grep shows no matches), so the round-trip tests are unaffected.

## Audit results with no edit needed
- **jsonl validity** (`transcript.rs`):
  - The Claude `parentUuid` chain is linear through `claude_record`.
  - Every assistant record carries `usage`.
  - Every `tool_use` id is paired with a `tool_result` written right after it, for Bash, Read and Write.
  - Codex writes `session_meta` and `turn_context`, then `item_completed`.
  - AGY step indices are monotonic.
- **FreshEyes**:
  - It drops all parent Command, Read and Write turns and all assistant prose.
  - It still injects the affordances, now with tombstoned bodies (see §2).
  - The fact floor is raised to `Observed`.
- **`min_fact_rank`**: respected through `effective_min_fact_rank()`.
- **Wishes**: they come from `workspace_snapshot_for_principal`, which applies `blinded_for_builder()` for `AgentOffice` (`frustum` lines 29 and 196).
- **Oracle arms**: all four arms are real (BlobAt, SymbolSigAt, FactAt, MessageNotWithdrawn).
  - The BlobAt and SymbolSigAt arms resolve against `refs/heads/<default_branch>`, not the run's world branch. A seed for a run on a world branch therefore reports drift against the default branch. Fixing this needs the run's `world_ref` passed into `LiveAssumptionOracle`; it is a follow-up, not done here.
  - `fact_valid_at` treats a *resolved* dissent fact as stale. That is defensible, but a surfaced resolved dissent is born stale. Your call.
- **`coordination_api.rs` / `record_live_touch`**:
  - The mutator check, channel frustum and repo frustum are all enforced.
  - The touch ring is in memory, so `run_read` is correct.
  - The inbox `wait_ms` path re-validates the caller after the wait, before it returns the page, so a token revoked mid-wait leaks nothing.

## Bugs found outside my slice (for the integrator)
1. **EventOrigin reset on agent progress commits.** `WorkspaceKernel::commit_progress_scoped` (`workspace_kernel.rs` ~L245-275) honours `self.origin` only on the no-records, no-spend path. Its records path calls `store.apply_command_with_records`, and its spend-hold path calls `store.apply_command_with_snapshot_records`. Both route through `commit_command`, which **hard-codes `EventOrigin::Human`** (`sig-store/src/store/commands.rs` ~L551). Every metered agent progress commit therefore lands as `Human`, which defeats trigger-depth and taint checks.
   - Store fix: add `pub fn apply_command_with_snapshot_records_and_origin(.., origin, ..)` that calls `commit_command_with_origin`.
   - Kernel fix: call it with `self.origin.clone()` in both branches. This is a ~15-line change in `sig-store`. I left it alone because `sig-store` is outside this lane's slice.
2. **Whisper and barrier sends are unreachable over HTTP.** `BusSendWireRecord` (`sig-proto/src/operations/wire.rs:1183`) has no `whisper_to` or `withhold_until` fields, so `bus_send_handler` can never set them (MCP can, through `CoordinationSendReq` serde). `CoordinationSendReq` also has no `to_principal_id`; it is derived from `to`. The fix is to add both fields to the wire record (sig-proto) and pass them through in `bus_send_handler`.

## Not done: the twin exorcism (bible §2 Stage 2 item 1)
On disk, `discussions/mentions.rs` is 1,474 LOC and `mesh_analyze_api/mod.rs` is 2,752 LOC. `witness/mod.rs` is 2,037 LOC; the brief calls it `witness/audition.rs`, and that file does not exist. `.sig/programs/` contains only `code-policy.ts`, and there is no `stdlib/blinded-audition.ts` to collapse onto.

I did **not** do this contraction. Moving roughly 6,000 LOC of agent and analysis state machines into `.ts` programs, while keeping the HTTP and kernel route contracts byte-compatible, cannot be done honestly in a no-build, ten-minute lane. A half-port would leave both twins alive, and the bible forbids that. Recommended shape for a dedicated lane:
1. Write `.sig/programs/navi-steward.ts` and `mesh-analyze.ts` against the real `SigdProgramHost` ctx surface.
2. Keep the Rust routes as one-call adapters into `ProgramAuthority::with_origin(ProgramTrigger{..})`.
3. Delete the Rust state machines in the same cut.
4. Gate on the existing mention and mesh e2e traces (trace-diff audit), not on a green suite.

## Integrator compile notes
- `seed_api.rs`:
  - The new import `substitute_withdrawn_message` is already re-exported from `sig_cv::lib`.
  - The `build_projected_affordances` signature changed; both call sites are updated.
  - `project_events_for_principal` must be `pub` from `sig_store::frustum`. It is declared `pub fn`; check the re-export path if it fails to resolve.
  - `HydratedSeedTurn::at_ms` is a `pub fn(&self) -> i64` and is used as the `sort_by_key` key.
- `transcript.rs`: the new local `calls_tool` uses `Value` indexing (`i["type"] == "tool_use"`), which is `PartialEq<&str>` on `Value` and needs no new imports.
- Narrow tests to run:
  - `cargo nextest run -p sig-cv -E 'test(session_seed) | test(every_harness_dialect_round_trips) | test(derived_from_survives)'`
  - the sigd tests that match `seed` or `veteran` (`-E 'test(seed) | test(veteran) | test(obligation)'`)

Expect any sigd seed test that asserted `assumptions == []` on fork, or exact assumption counts, to change, because surfaced facts and messages are now pinned.

## Unfenced Pass: Closed Punts

Nothing was built or run, per the lane rules. The only generator run was `node scripts/workspace-operations.mjs`, once, after the `main.jsonl` edit (announced on xbus).

### 1. EventOrigin on every agent commit path
`stage2c-uplift` had already added `apply_command_with_records_and_origin` and `apply_command_with_snapshot_records_and_origin`, and switched `commit_progress_scoped` to them. That alone changed nothing in practice: **no sigd code ever built `EventOrigin::AgentTurn`**, and every kernel that run-token callers used started as `Human`.

What I landed:
- `workspace_kernel.rs`:
  - new `run_token_origin(rtok)`: `AgentTurn { run_id }` when a run-scoped token binds the call, else `Human`;
  - new `WorkspaceKernel::run_token_scoped(rtok)`, which never overwrites a program or external origin.
- `core_api.rs` (generic `/commands`):
  - `GatedCommand` carries `origin`, and `PreparedShardCommand::AsyncShard` carries it too;
  - the async lane uses `apply_command_async_with_origin`, the sync lane `apply_command_with_origin`;
  - the progress kernel uses `.with_origin(origin)`.
- `mcp_http/run_tools.rs`:
  - `report_checkpoint` commits through `run_token_scoped(rtok)`, including the first-checkpoint `RegisterRun`, which committed straight to the store as `Human`;
  - `complete_run`'s kernel is also run-token-scoped.
- `step_runner/mod.rs::report_running`: commits as `AgentTurn { run_id, turn_seq: progress_seq }`.
- `mcp_http/loom_tools.rs`: `post_thread` (all four of its commits) and `file_dissent` take `rtok` and commit with its origin. `mcp_http/mod.rs` passes `c.caveats()`. `ask_human` already had `rtok`; it now uses it for the origin.
- `coordination_api.rs::mcp_bus`: the kernel takes `AgentTurn` from `via_run_id`.

Still `Human`:
- `propose_plan`, which goes through `doc_merge::upsert_doc_with_merge`. That function needs an origin parameter.
- Direct `store.apply_command` sites in `governance_and_tattler_api`, `scope_claims`, `merge_api`, `outbox`, `publish_keygate_api` and `discussions/*`. They are owner or human HTTP paths, or they sit behind a kernel that could carry the origin. Not audited one by one.

### 2. Whisper, barrier and explicit-recipient sends over HTTP and the CLI
- **Wire**: the `main.jsonl` `/bus/send` request gains three fields, and the generator emits them into `BusSendWireRecord` and the TS `BusSendWireRequest`:
  - `to_principal_id: Option<String>`
  - `whisper_to: Vec<String>`
  - `withhold_until: Option<VisibilityBarrier>`
- **`bus_send_handler`**: passes all three through.
- **`CoordinationSendReq`**: gains `to_principal_id`.
- **Kernel**:
  - `to_principal_id` must name an active principal (404 otherwise) and overrides `to`.
  - `whisper_to` entries and `AllReplied.participants` resolve like `to`: principal id or unique handle; 404 if unknown, 409 if ambiguous. Before, a handle like `@alice` reached the decider and failed with an opaque principal-not-found.
  - An `AllReplied` barrier needs participants and a `prompt_msg_id`.
- **CLI** (`sig bus send`):
  - new flags `--to-principal-id`, `--whisper-to <P>` (repeatable), `--withhold-for-human`, `--withhold-until-seq N`, `--withhold-until-replied <PROMPT_MSG_ID>` (participants = `--whisper-to`);
  - matching `--json-stdin` keys `to_principal_id`, `whisper_to`, `withhold_until`;
  - `to` no longer silently reads `to_principal_id`.
  - These ride `sig_post` → `sig_bus`, whose args already deserialize into `CoordinationSendReq`.

### 3. The staleness oracle judges the run's own branch; resolved dissents are not born stale
- `LiveAssumptionOracle` takes `run_world: Option<(repo_id, ref)>`:
  - the compile handler gets it from the newest capsule with a `world_ref` (`run_world_ref`);
  - the fork gets the new fork world, else the source run's world.
- `BlobAt` and `SymbolSigAt` resolve through `head_of`, in this order: the world ref (in that repo), then `refs/heads/<default_branch>`, then `HEAD`.
- `fact_valid_at` no longer treats a resolved dissent as stale. Only facts under an **open** dissent are stale.
- New `fresh_surfaced_atoms` drops surfaced atoms that are already invalid at compile time, such as a fact under open dissent, so seeds are not born stale. Caller-supplied atoms are never filtered.

### 4. Stream-recorded runs splice their trajectory; `AtSeq` releases reach `/live`
- **Converter**: `sig_cv::stream_seed_turns(bytes, run_id, scrubber)` (exported, with cap `MAX_STREAM_SEED_TURNS = 400`).
  - The ingest parser supplies turn structure.
  - Prompt, prose, command, output and read text are re-read from each turn's own record, so outputs are not cut to the one-line summaries.
  - Exit codes come from the parser's `exit N:` summary.
  - `Read`/`read_file`/`view_file` become `ReadFile`.
  - A call with no recorded result is dropped rather than given an invented output.
  - All text is scrubbed.
- **Wiring**: `hydrate_parent_seed_turns` takes `stream: Option<&[u8]>` and splices it when the capsules yield no context block.
  - The compile handler reads `read_bounded_run_stream`; errors or oversize mean no splice.
  - `compile_fork_seed` reads the stream only when the fork has no prefix capsules.
- **Test**: `sig-cv/tests/session_seed.rs::stream_turns_splice_full_outputs_across_dialects` checks Claude, Codex and AGY for the prompt, the prose, the command with exit code 3 and its *last* output line, and the read content.
- **AtSeq release** (`sig-store/src/decider.rs`): `decide_resolved` now appends `VisibilityBarrierReleased` at the commit that takes `head_seq` to an `AtSeq` barrier's `seq`. The release is keyed by the withheld message's own id, which the frustum already honours, and carries `released_messages: [msg]` with `released_by` = the author. This works the same way as `AllReplied`, and both backends get it because both use `decide_resolved`.
  - Assumption: every head advance goes through `decide_resolved`. A path that bumped `head_seq` without it would skip the release, though visibility would still flip.

### Integrator compile notes
- Exact narrow runs:
  - `cargo nextest run -p sig-cv -E 'test(stream_turns_splice) | test(session_seed) | test(every_harness_dialect)'`
  - sigd: `-E 'test(seed) | test(bus_send) | test(whisper) | test(barrier) | test(checkpoint) | test(complete_run) | test(origin)'`
  - sig-store: `-E 'test(barrier) | test(at_seq)'`
- Signature changes and their callers:

  | Change | Callers updated |
  |---|---|
  | `hydrate_parent_seed_turns(+stream)` | 2 |
  | `LiveAssumptionOracle::new(+run_world)` | 2 |
  | `loom_tools::post_thread(+rtok)` | 1 |
  | `loom_tools::file_dissent(+rtok)` | 1 |
  | `PreparedShardCommand::AsyncShard{+origin}` and `GatedCommand{+origin}` | all in `core_api.rs` |

- `run_tools.rs::report_checkpoint`: the closure now hangs off `ckpt_kernel.commit_progress_scoped(...)`, so rustfmt will re-indent it.
- Expected test churn:
  - events from run-token callers now serialize `origin_json`;
  - any test that asserted `EventOrigin::Human` on agent progress, or exact effect lists at an `AtSeq` crossing, will change.
