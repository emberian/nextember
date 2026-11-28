# Neon Anti-Puppetry Builder N3: Turn Read-Only Loom Skeletons Into Real End-to-End Mechanics & Delete Duplicate Narrow Parser

You are a write-enabled `gemini-4-neon-xhigh` systems engineer working in isolated git worktree `/Users/ember/sig/v2-pool/slot-7` on branch `feat/loom-revisions-live-snapshots-and-single-narrow`.

## Hard Rules (`GEMINI.md` & `~/swarm/RULES.md`)
- **Strict File Cone**: Touch ONLY `crates/sigd/src/discussions_api.rs`, `apps/web/src/components/{ThreadsSpecsSurface,CutScrubberBar,InlineThreadObjects}.tsx`, and `crates/sigd/tests/e2e_discussions_fork_and_navi.rs`.
- **NEVER run `cargo` or `rustc` on macOS!** Sync to `bb2:/home/build/sig-neon-n3` (`TMPDIR=/home/build/tmp`, `SWARM_MEM_MAX=14G swarm-build`), run `cargo test -p sigd --locked --test e2e_discussions_fork_and_navi` on `bb2`, delete `/home/build/sig-neon-n3`, run `pnpm typecheck && pnpm test:unit && pnpm -C apps/web build` locally, and commit cleanly (`0` model/swarm codenames, `#tooth`, or `Co-Authored-By:`).

## Mission: Eliminate All 5 "Skeleton Organs With No Producer" in the Discussion Loom
Read `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/fable-post-meadows-1-autonomy-loom-cockpit.md` (lines 39–59, 84–85, 111) first!

1. **Real `EditMessage` Producing `MESSAGE_REVISIONS_COLLECTION` (`discussions_api.rs` + `ThreadsSpecsSurface.tsx`)**:
   - Today `MESSAGE_REVISIONS_COLLECTION` is read-only dead code with zero edit route!
   - Add `PATCH /v1/w/{ws}/threads/{id}/messages/{msg_id}` (author-only, refusing edits on `Steer`/`Graft` receipts or after secret expunge): appends a revision entry `{ msg_id, rev_seq, prev_body_md, new_body_md, edited_by, edited_at_ms }` so `@seq` cuts (`<= cut_seq`) reconstruct the exact historical pre-edit message body while live topic views show the edited body + `(edited)` history indicator in `ThreadsSpecsSurface.tsx`!
2. **Advance `topic_snapshots` & `refs/sig/live/<topic_id>` on Real Checkpoints (`discussions_api.rs`)**:
   - Today `topic_snapshots` and `refs/sig/live/<topic_id>` are written once at fork and never advance!
   - Add `POST /v1/w/{ws}/threads/{id}/snapshots` (and auto-record when an anchored comment or run checkpoint cites a `rev_oid` on the topic) advancing `refs/sig/live/<topic_id>` + `topic_snapshots` `(seq, tree_oid, head_oid)` so `@seq` CutScrubber time-travel walks real intermediate code states!
3. **Wire `blocking: true` Code Anchor Creation End-to-End (`ThreadsSpecsSurface.tsx` + `discussions_api.rs`)**:
   - The backend checks `blocking` anchors when resolving `#reviews`/`#incidents`, **yet `ThreadsSpecsSurface.tsx` has zero toggle to post a `blocking: true` code anchor!** Add a clean `"Blocking review anchor"` toggle on inline anchor creation + a 1-click `"Resolve Anchor"` button on open anchors in `ThreadsSpecsSurface.tsx`, and disarm the message composer (showing a `"Viewing Historical Cut @N — Return to Live to reply"` banner) when scrubbing historical cuts (`Lap 1 P2 #85`)!
4. **Stop Swallowing Sidecar Errors (`let _ =`) & Unify Narrow Filtering (`discussions_api.rs` + `CutScrubberBar.tsx`)**:
   - Replace all 11 silent `let _ = state.store.put_workspace_record(...)` sidecar writes in `discussions_api.rs` with proper `?` error propagation!
   - Delete divergent client-side Narrow re-implementation bloat in `CutScrubberBar.tsx` / `ThreadsSpecsSurface.tsx` where it disagrees with server `/threads?narrow=...` (`-is:resolved`, `has:anchor`, `touches:<sym>`, `channel:<slug>`), keeping one clean canonical Narrow semantics!
5. **Verify & Document**:
   - Test `EditMessage` historical `@seq` cut pin + `blocking` anchor creation/resolution + live `topic_snapshots` in `e2e_discussions_fork_and_navi.rs` on `bb2` and `pnpm typecheck && pnpm test:unit` locally, commit cleanly, and write `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/neon-n3-loom-mechanics-report.md`!
