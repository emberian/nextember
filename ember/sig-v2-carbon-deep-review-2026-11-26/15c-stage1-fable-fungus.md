# 15c — Stage 1 SDK wire, projection parity and contraction readiness (Claude Fable 5.2)

Tree: `/Users/ember/sig/sig-v2`, `HEAD = 847d38a5` plus peers' uncommitted Rust edits.
**Nothing here was compiled or run** (lane rule). Every claim below is from reading source; the
integrator's checks are listed in §5.

Files touched (all inside the slice):

| File | Change |
|---|---|
| `packages/sdk/src/effect/event-frame.ts` | origin separator and origin defaults |
| `packages/sdk/src/event-writer.ts` | canonical optional fields, exact `parent_seq`, one mask constant |
| `packages/sdk/src/store-fold.ts` | barrier status, visibility mirror, reactive dirtying, scar ordering |
| `packages/sdk/src/store-model.ts` | `BarrierStatus` |
| `packages/sdk/src/store.ts` | `at_seq` hook, work-item selectors |
| `packages/sdk/src/work-items.ts` (new) | unified task/wish model |
| `packages/prover/src/mux.ts` (new) | mux types and WASM-backed codecs |
| `packages/prover/src/human-custody.ts`, `index.ts` | `TransitionTarget`, `SignedTransition`, two WASM wrappers |

`types/*.ts` and `scripts/live-wire-schema.mjs` are unchanged, so `generated/live-wire-schema.ts`
needs no regeneration.

## 1. Frame parity: what checked out

- `EFFECT_MASK_HAS_ORIGIN` is bit 31 on both sides (`layout_specs.rs:25`, `0x80000000` in TS). The
  TS test `(mask & 0x80000000) !== 0` is correct (the `&` goes negative, not zero).
- Tags and default masks match `event_rows.rs`: `57` = `EVENT|WISH` (131080), `58` = `EVENT|SCAR`
  (262152), `59` = `EVENT|MESSAGE` (2056). Field order matches: wish `wish_id, repo_id, title,
  updated_seq, attributes`; scars `repo_id, attributes`; barrier `thread_id, prompt_msg_id,
  released_by, at_seq, attributes`.
- Origin JSON key order matches the Rust `serde_json::to_value` (sorted) form for all three
  non-human kinds; a human origin sets no bit and is dropped on read on both sides.
- `canonicalFactPayloadJson` (`blake3.ts`) matches Rust declaration order for `approve_transition`,
  `TransitionTarget` and `verified_artifact`.

## 2. Wire bugs fixed

1. **Origin separator disagreed with Rust (`event-frame.ts`).** A peer changed
   `event_wire/decode.rs` to `rsplit_once('\0')`; TS still split on the first NUL. An `op_id`
   containing NUL would decode to a different `op_id` and an unparsable origin in the browser.
   TS now uses `lastIndexOf('\0')`. The origin JSON escapes NUL, so the last one is always the
   separator.
2. **Origin defaults (`event-frame.ts`).** Rust now parses the origin into the typed enum and
   re-emits it, which fills `turn_seq: 0` and `tainted: false`. TS returned the raw object. TS now
   fills the same two defaults, so both decoders return one shape. Unknown kinds pass through the
   reader and are rejected by `isWireEvent`, as before.
3. **`null` / `undefined` / default on skip fields (`event-writer.ts`).** The writer msgpack-encoded
   whatever the object held, so `wish_id: null`, `whisper_to: []`, `fork_point: null`,
   `clear_preview_url: false` and friends produced a `nil`/empty entry where Rust omits the key:
   different bytes for the same event. New `canonicalEffectFields` mirrors each `[skip]` in
   `event_wire.rs` and each `skip_serializing_if` on the JSON-routed rows:
   - omitted when `null`/`undefined`: thread `fork_point`; message `code_anchor`,
     `reply_to_msg_id`, `to_principal_id`, `withhold_until`; task `wish_id`; merge
     `approver_signature`, `requester_signature`, `tree_oid`; snapshot `run_id`; run-progress
     `checkpoint_kind`, `checkpoint_oid`, `head_oid`, `preview_url`, `repo_id`, `thread_id`; bus
     `via_run_id`; the ten optional `WishRecord` fields; scar `slot`, `compressedIntoId`,
     `archiveReason`, `graduatedRuleHint`, `graduatedProgramRunId`; witness `consumer_scope_glob`.
   - omitted when empty: message `whisper_to`; run-progress `added_paths`, `added_symbols`; scar
     `droppedNotes`; witness `overlay_files`, `expected_stdout_substrings`.
   - omitted when `false`: `clear_plan_binding`, `clear_preview_url`.
   - frustum: `code_view` omitted when `full`, `min_fact_rank` omitted when absent.
   - defaults written: `message_revised.secret_expunged = false`, snapshot `base_commit_oid = ''`
     and `changed_paths = []`, `human_release.released = false`.
   - sets sorted and deduplicated in code-point order (the `BTreeSet` byte order): `whisper_to`,
     `all_replied.participants`, frustum `allowed_repos` / `allowed_channels`.

   I deliberately did **not** switch msgpack to `ignoreUndefined`. For fields Rust always writes as
   nullable (`plan_status`, bus `to_principal_id`, scar `repoId` / `headOid` / `checkFactId`, ...)
   an `undefined` already encodes as `nil`, which is what Rust writes. Dropping it would have
   broken those.

   Behaviour change to know about: an event built in TS with an explicit `null` on a skip field
   now re-reads without that key. Rust does the same. `bundle-binary.ts` compares
   `readEventFrame(encode(e))` to `e` and falls back to the packed-JSON frame when they differ, so
   such events still archive correctly, in the larger form.
4. **`program_trigger.parent_seq` lost digits above 2^53 (`event-writer.ts`).** It went through
   `Number(bigint)`. The origin JSON is now written with the bigint's own digits.
5. **Two copies of `EFFECT_MASK_HAS_ORIGIN`.** The writer now imports the reader's constant and
   re-exports it (public name unchanged).

## 3. Fold and store

**Fixed**

1. **`repo_scars_updated` had no ordering guard.** Each effect carries the repo's whole list
   (`store/scars.rs:125`), so a late older event replaced newer scars. Now guarded per repo by
   event seq, the same way `links_replaced` is. Snapshot hydration (seq 0) is unaffected.
2. **Barrier changes did not reach per-message subscribers.** `visibility_barrier_released` and a
   completing sibling reply only dirtied `thread:<id>` and the `messages` slice. The fold now
   indexes messages carrying `withhold_until` per thread and dirties `message:<id>` for each of
   them on every append to that thread and on every release, plus `message:<prompt_msg_id>`.
3. **`at_seq` barriers never notified anyone.** They open when the head passes a sequence, which
   no effect on the thread signals. The fold keeps the pending ones and the store dirties them
   after each batch once `headSeq >= seq`.
4. **No client-side barrier state at all.** `releasedBarriers` was folded but nothing read it.
   Added `barrierStatus(msg)` and `isMessageVisibleTo(msg, viewer)`, a line-for-line mirror of
   `message_whisper_and_barrier_visible` in `frustum.rs` (explicit release by message id or by
   prompt id, `human_release.released`, `head_seq >= seq`, and the `all_replied` rule including
   the "any later message in the thread by that participant" fallback). `BarrierStatus` names who
   an `all_replied` barrier is still waiting on, so an owner's UI can show "waiting on X".

   Limit, stated in the doc comment: only an owner's store holds every reply. A non-owner author
   sees its own withheld reply but not its siblings', so `waitingOn` there can list someone who
   has replied.

**Checked, no change needed**

- `wish_upserted` is idempotent and order-safe (`updated_seq` guard; the host sets `updated_seq`
  to the event seq in `commit_wish_event_tx`).
- `visibility_barrier_released` is a set insert; replay is a no-op. Snapshot hydration replays
  `released_barriers` pairs and `repo_scars` correctly.

**Unified work model (`work-items.ts`, `store.getWorkItems()`, `getWishForTask()`,
`getOrderedWishes()`)**

`selectWorkItems(tasks, wishes)` returns one list where a task and its wish are a single item:
`grade: 'quick' | 'contracted'`, one `phase` (`proposed, open, in_progress, in_review,
awaiting_witness, verified, refuted, done, retired`), `open`, and both rows attached. The link is
read from both `Task.wish_id` and `WishRecord.task_id` (the host writes both; a frustum can hide
one). The item key stays `task:<id>` when a quick task graduates, so keyed lists do not remount.
It reads folded rows only; no fetch. Nothing in `apps/web` calls it yet (outside my slice):
`WishesRoom.tsx` still uses its own path.

## 4. Prover: mux and transition surface

`@superintelligent/prover` (and `@superintelligent/sdk/prover`) now export:

- Types: `MuxChannel`, `MuxFrame`, `SpatialLocus`, `LiveTreeOverlayDelta`, `DraftCrdtDelta`,
  `StreamCreditGrant`, `MuxEphemeralPayload`, `TransitionTarget`, `SignedTransition`.
  `VerifiedArtifact` already exists as the `verified_artifact` arm of the SDK's `ObservedPayload`.
- Codecs, all bytes from WASM: `encodeMuxFrame`, `decodeMuxFrame`, `encodeMuxEphemeral`,
  `decodeMuxEphemeral`, `muxChannelId`, `muxChannelFromId`.
- Custody: `canonicalTransitionCustodyBytes`, `verifyTransitionCustodyAgainstAllowedSigners`.

No new npm dependency, no JS crypto. The TS side only marshals JSON: `epoch` and `credit_bytes`
are `bigint` in TS and follow the host's `wire_u64` rule (number up to 2^53 − 1, decimal string
above); `update_bytes` is `Uint8Array` in TS and base64 in the JSON handed to WASM.

`TransitionTarget` now exists in both the prover and `sdk/types/core.ts` with the same shape. The
SDK depends on the prover, not the reverse, and the wire-schema generator resolves the name from
`core.ts` (parsed later), so the generated schema is unchanged. Folding them into one declaration
means teaching `live-wire-schema.mjs` about re-exports; I left that for the integrator's call.

## 5. For the integrator

Refuting checks, narrowest first:

1. `packages/sdk`: `live-frames.test.ts` (re-encode Rust vectors byte for byte: proves the
   canonical-field pass is a no-op on host JSON) and `fold-bijection.test.ts`.
2. `tsc` on `packages/sdk` and `packages/prover`.
3. A new vector worth adding to `live-frames.jsonl`: an event whose `op_id` contains `\0` with a
   non-human origin, and an `agent_turn` origin.

Things I found outside my slice and did not touch:

- **Generated WASM bindings are stale.** `sig-proto-wasm/src/lib.rs` exports
  `transition_custody_namespace`; `packages/prover/src/generated/sig-proto-wasm-bg.d.ts` does not
  have it. I did not wrap it for that reason. Peers were also changing `mux.rs` and the WASM
  crate while I read (`to_channel_id` became fallible, 8 MiB frame cap, `TrailingData`,
  `WrongChannel`). Rebuild the WASM before trusting the mux wrappers; their JSON contract is
  `mux_frame_decode → {channel_id, channel, flags, payload_hex}`.
- **Released messages may never reach peers over `/live`.** A withheld `message_appended` is
  dropped from a peer's projected event. On release the peer receives
  `visibility_barrier_released`, but I found no code that re-sends the withheld messages, and
  none when an `all_replied` barrier completes by itself (no event is emitted for that at all).
  The bible says release "naturally streams the newly visible messages". As far as I can read,
  a peer only gets them from a fresh snapshot. The TS store now signals the right entities, but
  it cannot show rows it was never sent. This needs a Rust-side answer before Stage 2 leans on
  barriers.
- **Wishes on the log are always blinded.** `commit_wish_event_tx` emits
  `wish.blinded_for_builder()` for everyone, while the SQL row keeps the witnesses. So an owner
  hydrated from a snapshot sees `witness_count = N`, and the next `wish_upserted` for that wish
  sets it to 0 until the next snapshot. The in-memory shard fold has the same split from the SQL
  projector. I did not paper over it in the TS fold.
- **Nested signature maps may not be key-sorted on the Rust side.** `merge_upserted` writes
  `approver_signature` through the derived serializer (declaration order); TS sorts every map
  key. If no golden vector carries a signed receipt, add one; the two encoders may disagree.
- `live-frames.jsonl` uses the op id `stage1-spine`. It is fixture data, not source, but it is an
  internal stage name in a checked-in file.
- Map keys are sorted by UTF-16 unit in `@msgpack/msgpack` and by byte in Rust. They differ only
  for keys mixing astral and high-BMP characters (possible in `overlay_files` paths). Not fixed.
- `Principal.frustum` is optional in TS; Rust always writes it. A TS-built principal without one
  encodes `frustum: nil`.

## 6. Stage 3 contraction readiness

- `store-fold.ts` is the file Stage 3 deletes. What I added to it is small and has a direct Rust
  source: `barrierStatus` / `isMessageVisibleTo` are `message_whisper_and_barrier_visible`; export
  that function from `sig-proto-wasm` and the TS copy goes with the fold.
- `work-items.ts` is a pure function over two maps with no store dependency. It can run on
  `EntityCell` patches in the worker or main thread as is, or move to Rust as a `narrow`-style
  projection.
- The entity keys the fold now dirties (`message:<id>` on barrier changes) are the patch keys a
  Rust `WorkspaceFold` must emit for the same events; the list in §3 is the contract.
- `canonicalEffectFields` exists only because TS re-implements the Rust encoder. Once the worker
  encodes and decodes frames through WASM, `event-writer.ts`, the hand-written origin parser in
  `event-frame.ts` and this table all go in the same cut.
- The prover's mux wrappers pass JSON and hex across the WASM boundary. That is fine for
  correctness and tests, and wrong for a 60–120 Hz channel: Stage 3 should give `mux_frame_decode`
  a zero-copy return (payload view plus header fields) and take `MuxEphemeralPayload` as msgpack
  bytes, not JSON.
