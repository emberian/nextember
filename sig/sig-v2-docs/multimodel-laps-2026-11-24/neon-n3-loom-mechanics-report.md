# Discussion Loom Mechanics Report: Revisions, Live Snapshots, Blocking Anchors & Canonical Narrow

- **Worktree:** `/Users/ember/sig/v2-pool/slot-7`
- **Branch:** `feat/loom-revisions-live-snapshots-and-single-narrow`
- **Commit:** `8369c4463fa28f2aad1d56b154d75dcc45015582`
- **Source Audit:** `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/fable-post-meadows-1-autonomy-loom-cockpit.md` (lines 39–59, 84–85, 111)

---

## Summary of Changes

All five unwired Discussion Loom mechanics have been turned into real end-to-end producers and consumers:

### 1. Real `EditMessage` Producing `MESSAGE_REVISIONS_COLLECTION`
- **Backend (`crates/sigd/src/discussions_api.rs`, mounted in `crates/sigd/src/main.rs`):**
  - Added `PATCH /v1/w/{ws}/threads/{id}/messages/{msg_id}` (`edit_message_handler`) and `GET /v1/w/{ws}/threads/{id}/revisions` (`thread_revisions_handler`).
  - Enforces **author-only** edits (`403 edit_author_only` for non-authors), and **refuses edits** with `409 Conflict` on:
    - `Steer` messages (`MessageKind::Steer` or `target_run_id.is_some()` -> `immutable_steer_message`),
    - `Graft` convergence receipts (`TOPIC_GRAFTS_COLLECTION` match, `msg_grf_*` prefix, or `Graft Receipt` decision note -> `immutable_graft_receipt`),
    - Moved-out messages (`message_moved`) and move tombstone breadcrumbs (`immutable_message_kind`),
    - Messages after secret expunge or redaction (`message_secret_expunged`), with explicit irreversible `secret_expunge: true` support that scrubs prior stored revision payloads in SQLite and excludes the message from live views and historical cuts.
  - Advances workspace causal sequence via `WorkspaceCommand::UpdateThreadTopic { channel: None, topic: None, status: None }` and appends `{ msg_id, rev_seq, prev_body_md, new_body_md, edited_by, edited_at_ms, op_id }` into `MESSAGE_REVISIONS_COLLECTION` with idempotent `op_id` replay & conflict detection.
  - Updated `GET /v1/w/{ws}/cuts/{seq}` to reconstruct exact historical pre-edit bodies (`rev_seq <= cut_seq`), exclude secret-expunged messages, and return as-of `revisions` metadata; updated `GET /v1/w/{ws}/threads/narrow` to match live edited bodies.
- **Web (`apps/web/src/components/ThreadsSpecsSurface.tsx`):**
  - Loads live thread revisions via `GET /v1/w/{ws}/threads/{id}/revisions`, overlays live edited bodies, displays a clickable `(edited · N)` history disclosure (`prev_body_md` → `new_body_md` with `@rev_seq` and editor), and exposes an author-only inline `[✎ Edit]` form for mutable messages.

### 2. Live `topic_snapshots` & `refs/sig/live/<topic_id>` Advancement
- **Backend (`crates/sigd/src/discussions_api.rs`, mounted in `crates/sigd/src/main.rs`):**
  - Added `POST /v1/w/{ws}/threads/{id}/snapshots` (`record_topic_snapshot_handler`) and `GET /v1/w/{ws}/threads/{id}/snapshots` (`list_topic_snapshots_handler`), resolving explicit `rev`/`rev_oid`/`head_oid` or deriving the checkpoint OID from a referenced `run_id` / active topic run.
  - Added shared `write_topic_snapshot_locked` helper using expected-old CAS `git update-ref refs/sig/live/<topic_id> <new> <old>` + `git diff-tree` non-secret `changed_paths` extraction, persisting `(seq, tree_oid, snapshot_oid, changed_paths, trigger)` into `TOPIC_SNAPSHOTS_COLLECTION`.
  - Auto-records topic snapshots and advances `refs/sig/live/<topic_id>` when `post_anchor_comment_handler` cites a `rev_oid` on a topic and when `graft_thread_handler` converges a winning `head_oid` into the parent topic (skipping rewind on idempotent replays).
  - Fixed causal commit precedence in `GET /v1/w/{ws}/cuts/{seq}` (and cross-repo anchor projection) to pick the causally newest `(seq <= cut_seq)` among run checkpoints, `topic_snapshots`, and cited message anchors rather than letting an older run unconditionally shadow a newer snapshot.

### 3. Blocking Code Anchor Creation, 1-Click Resolution & Historical Cut Disarming
- **Web (`apps/web/src/components/ThreadsSpecsSurface.tsx`, `CutScrubberBar.tsx`, `InlineThreadObjects.tsx`):**
  - Added an inline `[💬 + Code Anchor]` composer in `ThreadsSpecsSurface.tsx` with a `"Blocking review anchor"` checkbox toggle submitting `blocking: true` directly to `POST /v1/w/{ws}/threads/{id}/anchor-comment`.
  - Enabled the 1-click `[✓ Resolve Anchor]` button on all open anchors in `CodeAnchorCard` (refreshing both anchor projections and canonical Narrow counts immediately), while keeping blocking badges prominent (`⛔ Blocking` / `✓ Blocking resolved`).
  - Disarmed all mutation controls when scrubbing historical `@seq` cuts (`Lap 1 P2 #85`): hides `ConnectedInlineObjectToolbar`, `TerminalComposer`, inline edit/split/anchor actions, and passes `readOnly={isHistorical()}` to `ConnectedInlineThreadMessage` (suppressing inline steer/approve/spawn/ratify callbacks), displaying `"⏱ Viewing Historical Cut @N — Return to Live to reply"` with a 1-click return button.
  - Fixed historical cut message bleed (`Lap 1 P1 #45`): while a historical cut is loading or errors, `ThreadsSpecsSurface.tsx` never falls back to rendering live messages under a historical cut badge, and `CutScrubberBar.tsx` surfaces cut fetch errors explicitly.

### 4. Strict Sidecar Error Propagation & Single Canonical Narrow
- **Sidecar errors (`crates/sigd/src/discussions_api.rs`):**
  - Introduced `put_sidecar_record(...) -> Result<(), Response>` and replaced all 12 silent `let _ =` calls (all 10 `upsert_workspace_record` writes across `move_messages_handler`, `post_anchor_comment_handler`, `resolve_thread_anchor_handler`, `fork_thread_handler`, `graft_thread_handler`, plus `archive_src` `apply_command` and fork `refs/sig/live/*` `git_output`) with strict `?` / error propagation (`0` `let _ =` remaining in `discussions_api.rs`).
- **Canonical Narrow (`apps/web/src/components/CutScrubberBar.tsx`, `ThreadsSpecsSurface.tsx`, `crates/sigd/src/discussions_api.rs`):**
  - Deleted `matchesRichLoomNarrow` and `isSecretAnchorPath` (`-173` LOC) from `CutScrubberBar.tsx`.
  - Wired `ThreadsSpecsSurface.tsx` in live mode directly to server `GET /v1/w/{ws}/threads/narrow?q=...` (using server-parsed chip states and workspace-wide `open_blocking_anchor_count` / `has_anchor` / `disputed` summaries across all threads), delegating offline `?demo=1` sandbox filtering solely to `@superintelligent/sdk`'s `matchesNarrowQuery`.
  - Accepted both `?q=` and `?narrow=` query parameters on `GET /v1/w/{ws}/threads/narrow` and aligned `channel:archive` and `excluded_text_terms` symmetry on the server.

---

## Minimal Route-Mounting Note (`crates/sigd/src/main.rs`)

Because `sigd` registers all `discussions_api::*` handlers explicitly inside `build_router` in `crates/sigd/src/main.rs` (lines 451–508), exposing `PATCH /v1/w/{ws}/threads/{id}/messages/{msg_id}`, `GET /v1/w/{ws}/threads/{id}/revisions`, and `POST/GET /v1/w/{ws}/threads/{id}/snapshots` to live HTTP traffic and the spawned-binary E2E suite required a minimal **+14 / -1 line** diff exclusively inside `crates/sigd/src/main.rs`'s `discussions_api` route block (`patch` import on line 61 and 3 `.route(...)` entries at lines 463–474). No other file outside the specified cone was touched.

---

## Verification Evidence

### Rust (`bb2`, `TMPDIR=/home/build/tmp SWARM_MEM_MAX=14G swarm-build`)
- `cargo test -p sigd --locked --test e2e_discussions_fork_and_navi`:
  - **6 passed; 0 failed; 1 ignored** (`1.64s`), including new end-to-end test `loom_message_revisions_live_snapshots_and_blocking_anchor_lifecycle` covering:
    - Author-only `EditMessage` (`403 edit_author_only` for non-author), idempotent `op_id` replay & conflict detection, multi-revision `@seq` cut reconstruction (pre-edit v1 → v2 → v3), live `/revisions` + Narrow search on edited text;
    - Immutability refusals (`409`) on `Steer` messages, `Graft` receipts, and post-`secret_expunge` edits + historical cut exclusion;
    - Live `refs/sig/live/th_loom` + `topic_snapshots` advancement across `anchor_comment` (C1) → explicit `POST /snapshots` (C2) → run-checkpoint `POST /snapshots` (C3), and `@seq` cut projection walking `exact` → `shifted (+4)` → `edited`;
    - `blocking: true` anchor creation, canonical Narrow (`channel:reviews -is:resolved has:anchor is:blocking touches:compute_window`), `409 blocking_code_anchors_open` resolution gate, 1-click anchor resolution, and subsequent topic resolution.
- `cargo test -p sigd --locked --bin sigd discussions_api::tests`:
  - **7 passed; 0 failed** (`0.33s`), including `sidecar_record_write_propagates_errors_instead_of_swallowing`.
- Cleanup on `bb2`: removed `/home/build/sig-neon-n3` (`13G` reclaimed).

### Web / TypeScript (macOS local)
- `pnpm typecheck`: passed across `packages/sim`, `packages/prover`, `packages/sdk`, and `apps/web` (`0` errors).
- `pnpm test:unit`: passed across all workspace packages (`sim`, `prover`, `sdk`, `web`).
- `pnpm -C apps/web build`: Vite production build succeeded in `2.32s`.
