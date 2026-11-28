Four parallel read-only audit lanes are running, one per cone (programs/views/journal, loom/cuts/anchors, cockpit/CLI loop, claims/public-edge/consolidation). When they report, I'll spot-check the top findings against the source myself before writing the three-part report. ( ˘▾˘ )

A-lane is in and its two top findings check out against source (journal reconciliation has zero call sites outside `journal.rs`; `/views/eval` compiles and builds the mirror bundle before its semaphore). Waiting on the other three lanes.

Cockpit lane is in and its headline findings verify (`live_touch` has no callers; steers are acked inside the GET; unexecuted forks render "Verified PASS"). Two lanes still running.

Loom lane is in; its top findings verify too (message "move" re-posts steers as fresh `QueuedSteer` under the mover's identity; cut git state falls back to the live default branch). One lane left (claims / public edge / consolidation map).

# Lap 1 audit: `audit/fable-post-meadows-unified` @ `ae8fa62`

Everything below is from reading source; nothing was built or run. Four parallel lanes read the cone. I re-read the cited lines myself for items marked ✔; the rest rest on a lane's end-to-end read.

**Headline:** the kernels are mostly sound: view confinement, cut replay from the event log, `anchor.rs` panic-safety and the public-edge filter all hold. The breakage is at the joints: the journal's crash reconciliation, `live_touch.rs`, message revisions and scope-claim refusals each exist on disk with no caller or no producer.

## Part 1: Bugs, holes and unwired joints

### P0

| # | Defect | Evidence | Fix |
|---|---|---|---|
| 1 ✔ | **Journal reconciliation is unwired; crash-resume is bricked.** `open_or_reconcile`, `open_backed_cas_or_reconcile`, `reconcile_pending_with`, `compute_step_op_id` and `record_completed_cas` have zero call sites outside `journal.rs`. Production opens the `Custom` backend, whose `persist_cas` ignores `expected_rev`. Host effects mint random ids, so nothing in sig-store is keyed by step `op_id`. Any run interrupted mid-`spawnAgent`/`runCheck` leaves a pending marker and resume then always fails with "unconfirmed host effect". | `programs_api.rs:3153`, `:1940`, `:2304`, `:2401`, `:2215`; `journal.rs:233-237`, `:332-334`; `runtime.rs:830`, `:870` | Thread `op_id` through every mutating `ProgramHost` method and derive run/msg/entry ids and `CommandRequest.op_id` from it. Open with `open_backed_cas_or_reconcile`. Resolve pending steps against the store's applied-op table. Clear the marker on pre-write host failure. |
| 2 | **Resume clobbers the prior run before validating.** There is no `prev.state` check, and `start_program_run` upserts a blank `Running` record before the journal opens. Resuming a Succeeded run can replace its output with `Failed`. | `programs_api.rs:3727-3770`, `:3093`; MCP twin `:4628-4673` | Require `Interrupted`/`BudgetExceeded`; validate the journal before the upsert. |
| 3 ✔ | **Steers are acked before the harness sees them.** `GET /steers?ack=1` applies `AckedByRun` inside the GET. The hook runs capsule upload and then the drain under one 400/900 ms timeout. A slow upload means the steer is consumed, the UI says acked, and the agent never saw it. | `core_api.rs:960-977`; `hooks.rs:317`, `:347`, `:485-498` | Make the GET non-mutating (at most `delivered_hook`). The hook's post-flush `AckSteer` becomes the only path to `AckedByRun`. Drain before upload, with separate budgets. |
| 4 ✔ | **Moving messages re-injects steers, re-authored as the mover.** "Move" is a re-post of `PostMessage{kind, target_run_id}` under the mover's principal, and the store re-queues any `Steer` as `QueuedSteer`. An Owner tidying a topic turns a peer's old comment into a live Owner steer. | `discussions_api.rs:1551-1564`; `store.rs:1950-1974` | Add a real `MoveMessages` store command that re-parents rows and preserves author and delivery state. Interim: force moved copies to `Durable` with `target_run_id: None`. |
| 5 ✔ | **`live_touch.rs` is a dead module, and the path that does run reports false data.** It is declared at `main.rs:12` and called nowhere; `hooks.rs:316` discards the tool payload. The inline tracker that does run counts `Read` as a touch and ships raw absolute paths outside the cwd. Two agents reading `Cargo.toml` show as CONTESTED, and a read of `~/.aws/credentials` is broadcast as a tile. Hook-attached runs never send `UpdateRunProgress`. | `session.rs:349`, `:386-388`, `:1448`; `SpeedBugModels.ts:189`, `:415` | Replace the inline tracker with `live_touch::extract_touched_paths_from_hook_or_jsonl`, edits only. Emit `UpdateRunProgress` from `PostToolUse` and flush on `Stop`. Scrub paths server-side. |
| 6 ✔ | **Counterfactual fork (peer finding confirmed).** A steer-only fork parks `Queued` and nothing picks it up. The steer message is posted only if the source run has a `thread_id`, which BYO runs never have. The UI shows `✓ Forked` and `✓ Verified PASS` with zero facts, and maps `queued` to "Running". | `stream_api.rs:2818`, `:2847-2892`, `:2981-2983`; `TurnTimeTravelPanel.tsx:263-266`, `:812`, `:875-877`; `SwimlaneLoomSurface.tsx:537` | Gate the verdict on a real `cone_verify` fact. Add an explicit "Queued, not executed" state. Dispatch a continuation or return a `sig resume <fork>` command. Send `op_id` from the UI. |

### P1

- **M5c confirmed ✔.** The injected text is `format!("From {}: {}", author_id, body_md)` with no role, delimiter or escaping, so a body containing `\nFrom <owner>:` forges a line (`hooks.rs:373-377`). The campaign side labels any author's steer "MANDATORY human" (`campaign_api.rs:2151-2161`).
  - Any mutator can read and ack another run's steers (`core_api.rs:936-977`; no producer check at `store.rs:2145-2197`).
  - Fix: the server stamps `author_role`/`kind`, the hook renders a fenced id-tagged block, and ack is restricted to the run's producer or an Owner.
- **View row actions fire steers unconfirmed.** A merged `.sig/views/*.ts` can label a button "Refresh" and deliver an arbitrary Owner steer on click (`view_spec.rs:549-553`, `MoldableViewRenderer.tsx:590-594`). Fix: add a confirm step and tag the steer `via_view`.
- **Wrapped agents get the wrapper's full bearer.** `SIG_CONFIG_FILE` points at the user's real profile (`wrap.rs:396-398`, `:844-846`); `run_token.rs` exists and is unused here.
- **`/views/eval` does unbounded work before its gate ✔.** `compile_program` (`views_api.rs:1176`) and `build_frustum_mirror_bundle` (`:1205`) run before the semaphore (`:1222`), on the async executor, for any authenticated token on a public host.
  - The bundle reads up to 48 blobs with no size pre-check (`:769`) and has uncapped runs/tasks/merges arrays.
  - The 50 ms deadline starts before mirror parse and deep-freeze (`runtime.rs:329`, `:393`, `:414`), so a large workspace likely fails every view (threshold not measured).
  - The view sandbox itself is sound: frozen JSON only, no host bridge.
- **Cuts.** Messages, threads, runs and facts are genuinely replayed from events ≤ seq; they do not leak via `updated_seq`. Around that:
  - Git state falls back to today's default branch when no as-of oid exists ✔ (`discussions_api.rs:3662-3665`).
  - Cross-repo anchors always project onto the current tip (`:3693`).
  - Repo existence reads the mutable `updated_seq` row (`:3752`).
  - Message- and fact-level frustum is skipped, so a repo-A-restricted principal gets repo-B anchor snippets (`:3519-3588` against `frustum.rs:526-548`).
  - Task and artifact facts never appear (`:3745-3755`).
  - The web shows live messages under a "Cut @N" badge during load or on error (`ThreadsSpecsSurface.tsx:663-668`), and the SDK fabricates history on a malformed 200 (`client.ts:3155`).
- **`anchor.rs`.** No panics found: slicing is at line boundaries and arithmetic is saturating. The problem is confident false anchors.
  - A one-line `}` anchor re-anchors to any other `}` at 10 000 bps (`anchor.rs:811-822`, `:920`).
  - A deleted function lands on a near-duplicate neighbour with no second-best margin (`:920-941`).
  - Empty borders auto-pass (`:585-588`, `:319-321`).
  - `git mv` orphans every anchor in the file (`discussions_api.rs:2032`).
  - Fix: minimum-entropy floor, best-vs-second margin, and a blob-oid rename lookup.
- **Organs with no producer.**
  - `MESSAGE_REVISIONS_COLLECTION` is read-only; there is no edit command.
  - Topic snapshots and `refs/sig/live/*` are written once at fork and never advanced.
  - Blocking anchors have no CLI, web or MCP way to be created.
  - Cuts, moves and grafts have no CLI or MCP route, so agents cannot use the loom's MVCC at all.
  - `MoldableViewRenderer` is mounted only inside `ProgramsStudioCard` (`:794`). Three of four row verbs just set a status string, and there is no `sig view` command or `sig_view_*` tool.
  - `TerritoryCodeMap` and `SpeedBugStrip` are mounted only in `MergeTrainSurface` (`:55`, `:242`), not `SwimlaneLoomSurface` ✔. `SpeedBugStrip` only ever gets `receipt=`, so the stall sensor exists only after the run is over.
- **Blocking gate is bypassable.** `{op:"move_topic", channel:"general", resolved:true}` resolves a `#reviews` topic with open blocking anchors (`discussions_api.rs:1165`, `:439-442`). The agent under review can self-resolve (`:2282-2431`).
- **M1.** `ClaimTaskScope` does not exist ✔. The web's "fenced scope claim" button sends `ClaimTask`, an assignee lease that never looks at globs (`WorkGraphSurface.tsx:356`; `store.rs:2401-2462`).
  - `ScopeConflict` comes only from `ClaimTable::acquire` (`claims.rs:290-312`), which is an off-ledger JSON blob with no seq and no event.
  - On refusal the run is already registered and becomes a ghost with no claim, message or fact (`mcp_http.rs:1559-1581`, `:1824-1875`).
  - The refusal does not fence: a run with no table entry falls through to `Ok(())` ✔ (`mcp_http.rs:882-922`).
  - Dead holders are reaped only when some MCP agent calls pulse (`:970`, `:1485`), never on HTTP acquire (`core_api.rs:2369`).
- **Program run gate asymmetry ✔.** HTTP `run` needs only `authenticate_mutator` (`programs_api.rs:3661`); the MCP twin needs `program_admin` (`:4552`). Host effects run with steward authority. The stdlib is not directly exploitable, because `spawnAgent` refuses non-admins first.
- **Program agents bypass the keygate ceiling** that campaigns mint; they inherit sigd's ambient provider credentials (`programs_api.rs:2011-2019`, `:2986` against `campaign_api.rs:1413-1478`).
- **Capability headers are opt-in and nobody opts in.** `mirrors.rs:259-261` returns `Ok` when not enforced, and none of the seven stdlib programs declares `export const capabilities`.
- **SQLite and Git fork silently.** `sync-programs` freezes a DB copy, later merges are never picked up, and deleted files stay enabled (`programs_api.rs:755`, `:4205-4232`). Promoted views are pinned to the DB row forever (`views_api.rs:250-261`, `:1108`).
- **Triggers are lossy.** Runs are awaited inline in the receive loop, `Lagged(_) => continue` has no cursor, and a 64/min window drops silently (`programs_api.rs:923-949`, `:1096`). Campaign meter ticks flood `run_upserted` subscribers.
- **Failed campaigns leave a permanent `**` phantom collision** (`campaign_api.rs:1193`, `:2290-2306`).
- **A sigd restart closes every live stream, and wrap then marks exit-0 runs Failed** (`stream_api.rs:316-320`, `wrap.rs:1029-1037`).
- **Wrap PTY** has no raw mode, no SIGWINCH and no signal forwarding; Ctrl-C leaves the run `running`.
- **Shared cwd misattribution.** The tailer binds to the newest JSONL in the project dir, so a sibling session's turns and spend land on the wrong run (`session.rs:1244`).
- **`sig guard pre-commit` becomes a lock wall.** The first unread steer blocks every later commit for the rest of the run (`guard_cmd.rs:177-186`, `:654`). Any agent's red check at the same HEAD blocks everyone (`:412-417`).

### P2

- Preview before "Run View" is a hardcoded TS reimplementation of three builtins (`MoldableViewRenderer.tsx:429-523`).
- Views probably see the oldest 200 facts, not the newest (`views_api.rs:645`; query order not checked).
- `saveSession` is not quarantine-gated (`programs_api.rs:2462`).
- A never-settling promise holds a run slot for 600 s (`runtime.rs:1212`).
- Fork is non-atomic and `update-ref` has no expected-old value (`stream_api.rs:2735`, `:2755-2795`).
- Capsule listing is workspace-wide on every POST (`stream_api.rs:1212`).
- All 11 sidecar writes in `discussions_api.rs` use `let _ =`.
- The scrubber swaps only messages and anchor cards; the composer stays armed on history.
- The stream WS accepts `?token=` (`stream_api.rs:3078`).

### Public-host Owner seeding ✔

`require_operator_mode` is `public_host_mode && method ∉ {GET, HEAD, OPTIONS}` (`public_edge.rs:134-135`). It never looks at role, token or peer, so an Owner over loopback is blocked. Not trusting loopback is correct behind a proxy; no bypasses were found.

Consequences:
- An Owner cannot install, enable or edit any program or save a view.
- Seeded triggers and policies still govern every tenant.
- `sig go` discards its seeding push result (`go.rs:362`), so a failed push leaves an empty hosted repo silently.

Fix: block at the effect instead. `spawn_agent` and `run_check` refuse on a public host (`programs_api.rs:1838`, `:2198`). Then drop the route layer from program and view routes, keeping the Owner checks. Add a distinct `X-Sig-Operator-Token` for the routes that really touch the host. Propagate the push failure.

## Part 2: Consolidation map

LOC figures are estimates from line ranges.

**Duplicates and conflicts:**
- **Builder↔reviewer loop** exists twice: `campaign_api.rs:2444-3399` and `builder-reviewer-loop.ts:77-315`.
- **Metered agent subprocess** exists twice (`campaign_api.rs:1699-2060`, `programs_api.rs:2797-3054`). Only the campaign copy has the keygate and records capsules.
- **HTTP and MCP program put/run** are about 380 LOC of copy-paste with auth drift (`programs_api.rs:3542-3860` against `:4360-4781`).
- **Four crash-recovery schemes:** the programs journal, the `campaigns` collection, a sprint JSON file and a navi pending file.
- **Three claim writers:** `core_api.rs:2368`, `mcp_http.rs:1748`, `sprint_api.rs:1126`.
- **Three service-principal enrolments, three context packers, three glob matchers.**
- **`@navi` is answered on two paths and missed on a third** (MCP).
- **Narrow** is implemented in Rust (`discussions_api.rs:449-1079`) and re-implemented in TS with different semantics (`CutScrubberBar.tsx:146-286`).

**Cuts, in an order that should keep the tree green:**

| Cut | Change | Rust LOC |
|---|---|---|
| A | MCP twins call one `put_program`/`run_program` core with one gate | −380 |
| F | One `acquire_scope_claim`/`release_scope_claim` in `custody_sign.rs`, event-emitting | −250 |
| B | One `harness_exec.rs`, always keygate + capsule | −300 |
| G | One `ensure_service_principal` | −150 |
| C | `POST /campaigns` becomes a shim over `builder-reviewer-loop.ts`. Needs new host ops `ctx.pollSteers` and `ctx.upsertTask`, and `spawnAgent` taking `threadId`/`taskId` | −2,300 |
| E | Navi as a `navi.ts` trigger on `message_appended`. Needs `ctx.complete` through the keygate | −900 |
| D | Sprint as `demo-sprint.ts` plus a test helper. Last, because three e2e suites depend on it. Needs `ctx.claimScope` | −1,984 |
| H | Delete the legacy file→SQLite migrations, if no pre-SQLite data dirs remain | −230 |
| L | Moves as a store command, single narrow implementation | −1,400 |

That is roughly −7,900 Rust LOC. `MultiModelCampaignCard` becomes a Moldable View plus `runProgram`, which first requires program runs in `TraceMirrorSnapshot` (`mirrors.rs:582-698`).

## Part 3: Next moves, in order

1. **Make steers trustworthy end to end** (P0-3, P0-4, M5c, the view-action steer, the wrap bearer). Build one `pollSteers` primitive with a server-stamped role, a fenced render and client-side ack, shared by `sig hook`, campaigns and programs. Until then co-steering is both lossy and forgeable.
2. **Wire the journal** (P0-1, P0-2). Reflective autonomy rests on resumable runs, and Cut C routes all campaign traffic through this path.
3. **Cuts A, F, B.** These are pure dedup with no design risk and close the gate asymmetry, the keygate bypass and the claim reaping gap.
4. **M1 without a lock wall**, inside Cut F:
   - A refusal posts to `#claims > <repo>/<held_glob>` with requester, holder and the witness path already computed at `core_api.rs:2462`.
   - The claimant goes `WaitingInput` with its wanted globs visible.
   - The queue is the topic's "want" posts in seq order.
   - Release posts a message targeted at the first waiter's run, which lands in the inbox it already polls.
   - The response returns the disjoint remainder so the claimant keeps working.
   - Fencing stays at checkpoint and merge only.
5. **Public-host effect-level gate.** This is what lets an Owner shape policy and views on the hosted product at all.
6. **Light the cockpit for real.** Call `live_touch` from hooks and session, mount the map and strip in `SwimlaneLoomSurface` with `run=`, and mount views on run/merge/repo surfaces with real ids.
7. **Give agents the loom.** Add `sig cut`, `sig view` and matching MCP tools. Today the MVCC loom and Moldable Views are human-web-only.
8. **Make Git authoritative** for programs and views (`repo_id, path, blob_oid`), and require capability headers on new workflow installs.

**Not covered:**
- Workspace-event SSE/WS resume by seq, which lives in `core_api::live_ws_handler`, outside the listed cone.
- Tests inside the audited files.
- Read only in part: `host.rs:1-380`, `ProgramsStudioCard.tsx`, `SpeedBugStrip.tsx`, `InboxSurface.tsx`, `WorkspaceShell.tsx` and `InlineThreadObjects.tsx:111-779`.
