# 15b: Stage-1 store, ViewLens, origin and .sigbundle review (2026-11-27)

Base `847d38a5` (clean tree). No builds run in this lane. Every edit stays inside the owned slice.

## Files touched

| File | What changed |
|---|---|
| `crates/sig-store/src/shard/projection.rs` | Unrestricted directed events go through a lazily computed graph. Thread heads are recomputed in the unrestricted snapshot path. |
| `crates/sig-store/src/shard/projection/rows.rs` | Graph-free wish redaction. |
| `crates/sig-store/src/frustum.rs` | `AllReplied` semantics: `all_replied_satisfied`, `message_answers_prompt`. Re-export added. |
| `crates/sig-store/src/frustum/projection.rs` | `event_has_directed_message_or_wish_for_non_owner` is now `pub(crate)`, with a doc comment. |
| `crates/sig-store/src/frustum/projection/effect_policy.rs` | New `EffectPolicy::redact_without_graph`. |
| `crates/sig-store/src/decider/chat.rs` | Barrier validation, automatic release, release authorization, the reply-target oracle fix, and the `completed_all_replied_prompts` helper. |
| `crates/sig-store/src/store/rows.rs` | `load_released_barriers_tx` also finds releases committed inside `post_message` events. |
| `crates/sig-store/src/portability.rs` | Asset size caps, streaming hashes, verified copy, symlink-checked destinations, and a no-clobber rule for repositories. |
| `crates/sig-store/src/shard/projection/tests.rs` | Fixed the round-2 fixture (it is now invalid under the new validation) and added two refuting assertions. |
| `crates/sigd/src/programs/triggers.rs` | Loop-breaker for tainted steward writes. |
| `crates/sigd/src/programs/agent.rs` | The runner's 5 direct `apply_command` writes now carry `host.emitted_event_origin()`. |
| `crates/sigd/src/publish_keygate_api/mod.rs` | Tranche lease rollback, cleanup of tranches for finished runs, and logged hydration errors. |

## 1. ViewLens leaks closed

**L1. Unrestricted `/live` frames could not see barrier status.** This was the main leak and the main liveness bug.
- `Committed::visible_frame` / `unrestricted` / `project_events` gave an unrestricted non-owner (a normal Member agent) only the static per-effect `EffectPolicy::unrestricted`. That policy fixes `has_unreleased_barrier` when the frame is packed.
- Result: the reply that completes `AllReplied` was hidden on `/live`. A barrier message stayed hidden in event replay forever, even after release.
- Fix: when `event_has_directed_message_or_wish_for_non_owner(ev, p)` holds, the shard builds a scratch `RestrictedView` graph with `VisibilityGraph::compute` over the current snapshot. It does this at most once per page or batch, and decides with `policy.decide`.
- Events that only touch the bus keep the graph-free fast path.

**L2. Whisper existence leaked through sibling rows in the frames path.** With no graph, the hidden `MessageAppended` row was dropped, but its `LinksReplaced{src_kind: Message}` and `CodeAnchorRecorded` rows went out unchanged. They named the hidden `msg_id`. The JSON path already dropped them. The frames path now uses the graph from L1, so `vis.link_visible` and `vis.hidden` drop them.

**L3. Wish frames broke `/live` for agent viewers.** `EffectPolicy::Wish::unrestricted` returns `Redact` for an `AgentOffice` viewer. `rows::select` with `vis = None` then failed with "nested redaction needs a visibility graph", so the whole frames page errored for any agent once a witness-bearing `WishUpserted` was in range.
- Fixed in two layers. Non-owner viewers now take the graph route from L1. For any remaining graph-free `Redact`, the new `EffectPolicy::redact_without_graph` blinds the wish from its payload alone.

**L4. Wish blinding differed between live and snapshot.** The snapshot path blinds holders of active claims (`viewer_blinded_from_wish_in_snapshot`). The unrestricted live policy blinded only `AgentOffice`. A Human member with a live task claim therefore got an unblinded `WishUpserted` frame. Live now goes through the graph (`vis.blinded_wishes`), so both paths agree.

**L5. `Thread.updated_seq` side channel.** Folding a hidden whisper or withheld reply bumps its thread's `updated_seq`. Narrow sorts by it, so an unaddressed viewer could see "this thread moved".
- `Committed::snapshot_for` (unrestricted, directed path) now uses `project_with_thread_heads` with the shard's message and thread clocks, exactly like restricted views. It no longer calls the plain `project_snapshot_for_principal`.

**L6. Message-id existence oracle.** `PostMessage{reply_to_msg_id}` and the `AllReplied` prompt check resolved against the full snapshot. An unaddressed unrestricted agent could confirm a guessed whisper id by getting Ok instead of NotFound. Both checks now require `message_whisper_and_barrier_visible(m, actor, snap)`.

## 2. VisibilityBarrier semantics

**AllReplied completion.**
- Old rule: any message by the participant after the prompt counted as a reply (the `prompt_seq < msg_seq` heuristic). A participant could post "hmm" and read every sibling answer before committing its own.
- New rule (`all_replied_satisfied` and `message_answers_prompt`): a participant has answered when it posts, in the prompt's thread, a message that either has `reply_to_msg_id == prompt` or carries `AllReplied{prompt_msg_id: prompt}`. The prompt itself never counts.
- A whispered answer counts, because the participant has committed to it.

**Empty `participants`.** `PostMessage` now rejects it with a validation error. It also requires that every participant principal exists, and that the prompt is in the same thread and visible to the author. Older rows that already have an empty set are treated as satisfied, since nobody's answer is pending.

**Release lands at the completing `@seq`.**
- `chat.rs::completed_all_replied_prompts` runs when a `PostMessage` completes a barrier. The release is the same event: `VisibilityBarrierReleased{released_by: completing author, at_seq}`, appended to its effects.
- "Complete" means every barrier message for that prompt has its participant set satisfied, and the barrier is not already released.
- Effects: the release is durable and folded into `released_barriers`, so later projections short-circuit and skip the O(P·M) scan. `/live` subscribers also receive a `visibility_barrier_released` frame.
- Persistence gap closed: `load_released_barriers_tx` only selected `verb = 'release_visibility_barrier'`, so automatic releases would have disappeared on SQL reload. It now also matches `effect_json LIKE '%visibility_barrier_released%'`. The decoded effect stays the authority. This is the same LIKE pattern `projector.rs` already uses, and `effect_json` is TEXT on both backends.

**`ReleaseVisibilityBarrier` authorization.**
- It still requires a Human or Owner.
- New: a non-owner listed in the `participants` of an `AllReplied` barrier on that prompt gets `Forbidden`, because it is the one being held back. This covers Human panelists too.
- The existence check is now scoped to the thread. It used to match a `prompt_msg_id` from any thread.
- Releasing twice returns `Conflict`.

**New assertions in the existing test.** An agent participant's release attempt gets `Forbidden`, and the completing `op_panel_b` event contains `VisibilityBarrierReleased{th_loom:m1}`. The round-2 fixture used a nonexistent participant and prompt, which is now invalid; it now uses `{agent_a, agent_b}` behind the prompt `msg_panel_b`.

## 3. min_fact_rank and code_view

- `has_observer_restrictions()` includes `code_view != Full` and a rank floor above Attested. Rank-floored viewers therefore always take the graph path.
- `VisibilityGraph::fact_visible` checks `allows_fact_rank`, and both the snapshot and the effect-policy paths use it.
- Both columns are persisted on `principals` and `invites` for SQLite and PG (`schema.rs:293-294, 422-433`, `membership.rs`).
- No defect found.

## 4. EventOrigin loops and taint

**T1. A tainted chain could loop without bound.**
- A taint-confined program stamps `ExternalFacet{tainted: true}` on its writes, and that origin carries no `depth`.
- The dispatch guard only stopped steward writes whose origin was `Human`, so a tainted steward write could re-trigger programs indefinitely, out of `MAX_TRIGGER_DEPTH`'s sight.
- The guard is now `actor == PROGRAM_STEWARD_ID && !origin.is_program_trigger()`.
- Quarantine-actor writes were already stopped (`FORGE_QUARANTINE_ID`).
- Taint is never converted to an untainted `ProgramTrigger`: `emitted_event_origin` keeps `ExternalFacet{tainted}` whenever the run is `quarantine_confined`, and `run_unattended` sets confinement from `trigger_origin`.

**T2. Runner writes from program-hosted `spawnAgent` were stamped `Human`.** These are run registration, AckSteer, plan binding, budget cancel and the failure write in the `RegisteredAgent` drop. All five now use `apply_command_with_origin(.., host.emitted_event_origin(), ..)`, which is `ProgramTrigger{depth+1}`. Without this, a program's spawned runs re-triggered programs at depth 0.

## 5. .sigbundle assets

**Already sound.** `git_bundle_file` and `stream_asset_file` reject `..`, `/`, `\`, `:` and empty components, and they go through `checked_child`, which refuses a symlink at every component. Manifest keys must match known `repo_id`s and `run_id`s.

**Gaps fixed:**
- **Unbounded reads.** Whole assets were read into RAM with `fs::read`. Now `hash_asset` streams the file, requires a regular file (no symlink, directory or FIFO), and caps size at 16 GiB per bundle and 2 GiB per stream file. The cap also catches a file that grows past it during the read.
- **Destination traversal.** Destination paths are now built with `checked_child`: `repos_root/<ws>/<repo>.git` and `streams_root/<ws>/<file>`. Before this, a planted symlink in the target store was followed by `fs::write`.
- **Swap after verification.** Restore and export use `copy_verified`, which writes a sibling temp file, re-hashes the bytes actually written, then `rename`s. A file swapped between verification and copy never lands.
- **Clobbering a live repo.** Restore refuses if `<repo>.git/HEAD` already exists. A forced `+refs/*:refs/*` fetch would have overwritten a live repository's refs on this host.

## 6. GatewayLedger tranches

- **K1.** `open_durable_run_tranche` leased in memory and then persisted. If persisting failed, the step failed but the in-memory lease stayed held until expiry. It is now given back on failure.
- **K2.** Restart hydration re-leased crash-orphaned tranches for runs that were already terminal or missing, holding budget until expiry. Those rows are now deleted during hydration.
- **K3.** `hydrate_run_tranche` errors were dropped with `let _`. They are now logged (the run will see `run_tranche_required`).

## For the Integrator (outside this slice, or a design decision)

1. **Compile risk spots:**
   - `chat.rs`: `completed_all_replied_prompts` and the `in_thread` closure (`&&Message`).
   - `shard/projection.rs`: `snapshot_for` now returns `project_with_thread_heads(..)?`.
   - `portability.rs`: the new `Read` import, and `blake3::Hasher` used as an `io::Write` sink. This needs blake3's default `std` feature.
2. **Narrow refuting run:** `-E 'test(stage1_wish_blinding_whisper_zero_leak_all_replied_barrier_and_verified_artifact_trust) | test(trigger_event_origin_enforces_non_reentrancy) | test(/portab/) | test(/frames/)'` on sig-store and sigd.
3. **Missing test.** An unrestricted Member agent reads frames through `frames_page_for` over a whisper, a barrier and a witness-bearing wish. Expected: no `LinksReplaced` row naming the hidden msg, no error on the wish, and the Nth reply visible.
4. **Released messages are not re-sent on `/live`.** Subscribers receive `visibility_barrier_released`, but the newly visible N-1 sibling `MessageAppended`s are not re-emitted. The client (TS fold, Stage 3 WASM) must refetch the thread on that frame, or the effect should gain a `released_msg_ids` list (a sig-proto change).
5. **`AtSeq` has no release event.** It is evaluated against `head_seq` at projection time, so live subscribers never see it unlock. A Stage-2 `WorkspaceKernel` scheduler should emit `VisibilityBarrierReleased` when the head crosses `seq`.
6. **Remaining side channels.**
   - Per-thread `msg_seq` gaps: m3 then m5 reveals that m4 is a whisper.
   - Workspace `head_seq` and `/live` seq gaps for unrestricted viewers.
   - `require_new_message` returns Conflict on a guessed whisper id.

   All three come from global id and sequence namespaces. Closing them needs a protocol decision: for example, whispers taking `msg_seq` from a separate per-recipient space, or server-minted ids.
7. **Owner sees whispers.** Owner role bypasses `whisper_to`, which matches the bible's "Owners/humans see in-flight". If whispers must be private even from the owner, that is a one-line change in `message_whisper_and_barrier_visible` and `effect_policy`.
8. **`WorkspaceKernel` and `ProgramAuthority` have no origin parameter.** The `claimScope` and `enqueueMerge` program paths (`host_impl.rs:968, 1175`, `execution.rs:637`) commit as the runner with `Human` origin and can re-trigger at depth 0. This needs an `origin` field on `ProgramAuthority` (`workspace_kernel.rs`, Stage 2).
9. **`ExternalFacet` has no `depth`.** A tainted chain whose writes do not come from the steward or quarantine actors has no depth bound. Recommend adding `depth: u8` to `ExternalFacet` in sig-proto.
10. **Other open items.**
    - `record_durable_run_tranche_delta` does a non-atomic read-modify-write and drops negative deltas. Hydration takes the max with ledger entries, so it errs on the conservative side, but concurrent deltas can be lost.
    - `restore_git_and_stream_assets` runs after the DB commit, so a failed asset restore leaves a workspace imported without its repositories.
    - Recovery does not delete the tranche rows of runs it fails, so cleanup waits for the next restart (K2) or expiry.
