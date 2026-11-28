# Hydrogen $\omega(C \log C)$ Complexity Rake — Full-Constellation Audit (`SCP-5173`)

> [!IMPORTANT]
> **Audit Law:** Every incremental path in a live product, sync engine, daemon, linter, or proof kernel must run in **$O(C \log C)$ time and space/IO or better**, where $C = |\Delta|$ is the size of the change since the algorithm last ran — **never** $O(N)$, $O(N \log N)$, $O(N^2)$, or $O(N^3)$ in accumulated history $N$, total corpus size, or token prefix length $T$.
>
> Across **8 parallel Gemini 4 Hydrogen (`flash`) rakes** covering all `2.30M LOC` (`superintelligent.group` + 10 sister repos), we verified **117 distinct $\omega(C \log C)$ violations**. Full raw per-lane reports (`77.5 KB`) are archived in [hydrogen-oclogc-rakes.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/hydrogen-oclogc-rakes.md).

---

## Executive Severity Matrix

```mermaid
flowchart LR
  C["1-Unit Delta (C = 1 token / 1 row / 1 commit)"] --> UI["Frontend & Chat Stream\nO(T^2) token reparse + sync localStorage JSON.stringify"]
  C --> SYNC["Sync & IndexedDB Outbox\nO(K * N) IDB getAll() per 1-op transition"]
  C --> OPS["MCP, Proof & Ops Daemons\nO(N^2) journal rewrites + 3M file reads + 4C git spawns"]
  C --> SQL["Postgres RLS & Edge Fns\nUnindexed SUM() under xact lock + O(K * H) history pulls"]
  C --> KERN["Rust / Lean / ZK Kernels\nCollator::try_new inside sort_by + no-hysteresis log rewrite"]
```

| Rake | Scope | Verified $\omega(C \log C)$ Bugs | Worst Measured / Asymptotic Blowup |
| :--- | :--- | :---: | :--- |
| **Rake 1** (`05e205ed`) | `scripts/mcp/` & `scripts/ops/` | **15** | `closure-walk\|history` exp **`1.22`** (`64,096` ops); `485 MB` `proof-events` byte-0 scan; $O(N^2)$ `work-ledger` |
| **Rake 2** (`eb79f04e`) | `packages/` & `shared/` | **15** | **$3M$ (`216×`)** full `events.jsonl` parses per `sig pod status`; $O(K^2 F^2)$ `reflectReviews`; 64 MiB byte-0 `sig-gate-store` |
| **Rake 3** (`09f5c0fd`) | `src/{services,stores,hooks,lib}/` | **13** | **2× sync `JSON.stringify` + `localStorage.setItem` per streamed AI token** ($O(T \cdot N)$); $O(K \cdot N)$ IDB `getAll()` in `useWriteState` |
| **Rake 4** (`2c3a9c18`) | `src/{features,pages}/` (Chat, Gantt, Canvas) | **14** | $O(N^2 \cdot |D|)$ Gantt drag per pixel; $O(T^2)$ `scanMarkdownBlocks` + `actionBlockParser` per token; `816k` `distanceTo`/frame |
| **Rake 5** (`cb9f97ab`) | `supabase/{schemas,migrations,functions}/` | **15** | Unindexed full-table `SUM()` inside `BEFORE INSERT` under global advisory lock; $O(K \cdot H)$ epoch history pull in `rep-attribution` |
| **Rake 6** (`f3b6b7ae`) | `crates/`, `kernels/`, & CI/lint/docs scripts | **13** | `icu_collator::Collator::try_new` **inside `.sort_by(...)` comparator**; $O(K \cdot N)$ `readFileSync` in `check-schema-narrowing` |
| **Rake 7** (`741b619b`) | `sessionpipe`, `codex-harness`, `swarm-sandbox` | **15** | **3× full-ledger SHA-256 rehash per append** ($O(N^2)$); `25ms` byte-0 transcript `readFileSync` in `sessionpipe` |
| **Rake 8** (`4ddeab90`) | `DreggNet`, `obend`, `guardians`, `perry`, `typeswarm` | **15** | Zero-hysteresis `maybe_compact` rewriting full JSONL **on every append** (`dreggnet-logs`); $O(L \log L)$ double `fsync` in `umem` |

*(Plus the 2 Wave-5 exemplars already fixed in PR [#3402](https://github.com/Superintelligent-Group/superintelligent.group/pull/3402): `sig-ops-loop.mjs` **`171.5x` smaller** $O(C)$ delta journal & **`21.0x` smaller** `--mcp-profile lean`.)*

---

## Tier 1 — Interactive Main-Thread Freezes (UI, Streaming Chat, Sync, CRDTs)

1. **Synchronous Whole-Store `localStorage.setItem` + 2× `Map` Clone & Sort on Every Streamed Token — $O(T \cdot (N + M \log M))$**
   - [store.ts](file:///Users/ember/sig/superintelligent.group/src/stores/agentPanel/store.ts#L9-L27), [sharedAgentChatEvents.ts](file:///Users/ember/sig/superintelligent.group/src/services/sync/realtime/sharedAgentChatEvents.ts#L215-L243)
   - Every SSE delta (`agent.chat.delta`) fires **two** Zustand `setState` transitions (`appendSharedAgentDelta` + `patchThreadPreview`), cloning the entire thread `Map`, sorting all $M$ threads, and synchronously running `persist`'s `JSON.stringify` + `localStorage.setItem` over all historical messages on the browser main thread.
   - **$O(C)$ Fix:** Split transient streaming buffers out of `persist` (`partialize` excluding active stream deltas, flushing to storage only on `turn.completed` / `visibilitychange`), and keep an incremental `unreadCount` + O(1) MRU thread promotion.

2. **Streaming Markdown & Tool-Block Full-Prefix Re-Scanning on Every Token Commit — $O(T^2)$**
   - [ChatMessage.tsx](file:///Users/ember/sig/superintelligent.group/src/features/aiAgents/components/rendering/ChatMessage.tsx#L63-L67), [actionBlockParser.ts](file:///Users/ember/sig/superintelligent.group/src/features/aiAgents/tools/adapters/actionBlockParser.ts#L110-L143), [StreamingMarkdown.tsx](file:///Users/ember/sig/superintelligent.group/src/features/aiAgents/components/rendering/StreamingMarkdown.tsx#L85-L95), [scanMarkdownBlocks.ts](file:///Users/ember/sig/superintelligent.group/src/features/aiAgents/markdown/scanMarkdownBlocks.ts#L40-L122), [useSupIDEChat.ts](file:///Users/ember/sig/superintelligent.group/src/features/swarm/hooks/useSupIDEChat.ts#L89-L98)
   - Every token commit runs 5 full-string regex passes + `JSON.parse()` on completed fences from byte 0 (`stripWorkspaceToolBlocksFromText`) AND `raw.split('\n')` from line 0 (`scanMarkdownBlocks`), allocating quadratic strings across long reasoning/code outputs.
   - **$O(C)$ Fix:** Advance a stateful cursor `(frozenBlocks, tailOffset, fenceState)` over only `content.slice(tailOffset)`.

3. **IndexedDB Outbox $O(K \cdot N)$ `store.getAll()` Broadcast Storm on Every Single Mutation**
   - [outbox.ts](file:///Users/ember/sig/superintelligent.group/src/services/sync/engine/outbox.ts#L139-L195), [writeState.ts](file:///Users/ember/sig/superintelligent.group/src/services/sync/engine/writeState.ts#L36-L60), [localSystemEvents.ts](file:///Users/ember/sig/superintelligent.group/src/services/control-plane/localSystemEvents.ts#L314-L328)
   - Every 1-op `SyncEngine` transition notifies all $K$ mounted `useWriteState(table, rowId)` hooks; each calls `outbox.list()` (`store.getAll()` across all pending + retained failed IDB rows). Meanwhile `drainPendingLocalSystemEvents` calls `setStoredSyncState` (`JSON.parse` + `JSON.stringify` + `localStorage.setItem`) **inside** its `for` loop ($O(C \cdot N)$).
   - **$O(1)$ / $O(C)$ Fix:** Maintain an in-memory `Map<`${table}:${rowId}`, WriteStateSummary>` updated on outbox transitions with per-key `useSyncExternalStore` subscriptions; compound IDB index `[status, createdAt]`; hoist `setStoredSyncState` once after the loop.

4. **Gantt Drag $O(N^2 \cdot |D|)$ Per-Pixel Dependency Traversal & `BoardTab` $O(N^2)$ Drag-End Commit**
   - [timelineModel.ts](file:///Users/ember/sig/superintelligent.group/src/features/projects/tabs/timeline/timelineModel.ts#L166-L239), [GanttView.tsx](file:///Users/ember/sig/superintelligent.group/src/features/projects/tabs/timeline/GanttView.tsx#L615-L618), [BoardTab.tsx](file:///Users/ember/sig/superintelligent.group/src/features/projects/tabs/BoardTab.tsx#L585-L613)
   - Every `mousemove` pixel during Gantt bar drag calls `getDependentTasks(dragState.taskId)` **inside the row render loop** (`group.tasks.map`), where `findDeps` itself scans all $N$ tasks per dependency hop ($O(N^2 \cdot |D|)$/frame). In `BoardTab`, dropping 1 card calls `tasks.find(...)` inside `for (const [id, updates] of updatesById)` ($O(N^2)$).
   - **$O(C)$ Fix:** Precompute `dependentsByTaskId` once per `tasks` change and `draggedDependentIds: Set<string>` once on drag start ($O(1)$ per row); use `taskById.get(id)` in `BoardTab`.

5. **Yjs / Y-Sweet Full-Document Re-Encoding & `SwarmPoints` `816,000` `distanceTo`/Frame**
   - [useYjsRecovery.ts](file:///Users/ember/sig/superintelligent.group/src/services/artifacts/useYjsRecovery.ts#L45-L63), [workspaceWritingAutosave.ts](file:///Users/ember/sig/superintelligent.group/src/services/artifacts/workspaceWritingAutosave.ts#L130-L162), [useYSweetCanvas.ts](file:///Users/ember/sig/superintelligent.group/src/features/vac-canvas/hooks/useYSweetCanvas.ts#L64-L72), [SwarmPoints.tsx](file:///Users/ember/sig/superintelligent.group/src/features/swarm/simulation/SwarmPoints.tsx#L296-L465)
   - Every 1-keystroke autosave clones full `Y.encodeStateAsUpdate(ydoc)` into two throwaway `new Y.Doc()` instances; `useYSweetCanvas` re-materializes all $N$ `Y.Map` nodes on a 1-node remote delta; `SwarmPoints` allocates ~26,000 Three.js objects and runs $2000 \times 408 = 816{,}000$ linear `distanceTo` checks every 16ms frame.

---

## Tier 2 — Proof, Ops, CLI & Harness Complexity Bombs

1. **`sig-evidence` Rust Kernel: Constructing `icu_collator::Collator` Inside `.sort_by(...)` Comparator!**
   - [canonical.rs](file:///Users/ember/sig/superintelligent.group/crates/sig-evidence/src/canonical.rs#L79-L84), [recursive.rs](file:///Users/ember/sig/superintelligent.group/crates/sig-evidence/src/recursive.rs#L52-L59), [aggregate.rs](file:///Users/ember/sig/superintelligent.group/crates/sig-evidence/src/aggregate.rs#L82-L119)
   - `sort_utf16` instantiates `Collator::try_new(Default::default(), options)` **on every single $O(K \log K)$ key comparison** across recursive JSON canonicalization! Meanwhile `recursive.rs` runs an $O(N^2)$ prefix scan `claims[..i].iter().any(...)` immediately after sorting, and `aggregate.rs` runs $O(M \cdot N)$ nested `.find`/`.any` scans.
   - **$O(C \log C)$ Fix:** Cache `Collator` in `thread_local!` / `LazyLock`, check adjacent duplicates via `.windows(2)` on the sorted slice ($O(N)$), and index `Claim`s in `HashMap`/`HashSet`.

2. **Superlinear Receipt Closure Walks (`exp = 1.22`), `485 MB` `proof-events` Scans & $O(N^2)$ `work-ledger`**
   - [evidence-store.mjs](file:///Users/ember/sig/superintelligent.group/scripts/mcp/ops/lib/evidence-store.mjs#L179-L207), [proof-events.mjs](file:///Users/ember/sig/superintelligent.group/scripts/mcp/ops/lib/proof-events.mjs#L492-L519), [work-ledger.mjs](file:///Users/ember/sig/superintelligent.group/scripts/mcp/ops/swarm/work-ledger.mjs#L588-L671), [vitest-closure.mjs](file:///Users/ember/sig/superintelligent.group/scripts/mcp/ops/lib/vitest-closure.mjs#L897-L914)
   - `evidence-store.find()` calls `readdirSync(<base>/<obligationKey>)` even when `exact = true` and `inputHash` is known; `readProofEvents` parses all `485 MB` of `events-YYYY-MM.jsonl` from byte 0 before checking `sinceMs`; `enrichWorkEntries` runs `entries.filter(...)` inside an `entries` loop ($O(N^2)$); `closureKeyAt` spreads and sorts `[...blobs]` (all 11k repo files) twice per test ($O(T \cdot N)$).

3. **`sig-pod` $3M$ (`216×`) Full `events.jsonl` Reads + $O(E \cdot T)$ Replay + Byte-0 `sig-gate-store`**
   - [sig-pod.mjs](file:///Users/ember/sig/superintelligent.group/packages/cli/lib/sig-pod.mjs#L100-L124), [reputation-bridge.mjs](file:///Users/ember/sig/superintelligent.group/packages/cli/lib/reputation-bridge.mjs#L93-L109), [sig-gate-store.mjs](file:///Users/ember/sig/superintelligent.group/packages/cli/lib/sig-gate-store.mjs#L117-L144), [sig-work.mjs](file:///Users/ember/sig/superintelligent.group/packages/cli/lib/sig-work.mjs#L767-L845)
   - `sig pod status`/`board` calls `agentScore(member)` per pod member, each reading & JSON-parsing `~/.sig/agents/events.jsonl` **3 separate times** ($216$ full parses on a 72-member pod!). `projectStateFromEvents` scans `tasks.values()` on every event ($O(E \cdot T)$). `sig-gate-store.readEvents` accepts a `since` byte cursor yet calls `fs.readFileSync` on every rotated 64 MiB segment from byte 0!

4. **Sister Repo Bugs: Zero-Hysteresis Compaction (`DreggNet`) & 3× Full-Ledger SHA-256 (`codex-harness`)**
   - [lib.rs](file:///Users/ember/sig/DreggNet/dreggnet-logs/src/lib.rs#L537-L571), [session-ledger.mjs](file:///Users/ember/sig/superintelligent-codex-harness/src/session-ledger.mjs#L26-L56), [claude-code.ts](file:///Users/ember/sig/sessionpipe/packages/core/src/adapters/claude-code.ts#L580-L605)
   - `dreggnet-logs` `maybe_compact` trims `kept` to `max_lines` (`h.line_count = max_lines`), so **every single subsequent `append` (`line_count == max_lines + 1`) rewrites the entire log file from scratch** ($O(N \cdot M)$)!
   - `superintelligent-codex-harness` `appendLedgerEvent` calls `verifyLedger(ledger)` (`0..N` canonicalize + SHA-256), appends 1 event, and calls `saveLedger`, which calls `verifyLedger` **twice more** before rewriting the whole JSON file ($O(N^2)$)!

---

## Tier 3 — Postgres SQL, RLS & Edge Function Hotspots

1. **Unindexed Full-Table `SUM(reserved_upper_bound_usd)` Under Global `pg_advisory_xact_lock` on Every Sandbox Admission**
   - [86_provider_estimate_admission.sql](file:///Users/ember/sig/superintelligent.group/supabase/schemas/parts/86_provider_estimate_admission.sql#L4-L16), [60_sandbox_runtime_cost_authority.sql](file:///Users/ember/sig/superintelligent.group/supabase/schemas/parts/60_sandbox_runtime_cost_authority.sql#L37-L39)
   - `BEFORE INSERT` trigger `provider_estimate_exposure_admission_guard` seq-scans all historical `compute_spend_reservations` (`status IN ('reserved', 'reconciliation_required')` without `user_id`) while holding global transaction advisory locks.

2. **Unbounded Epoch History Pull + $2K$ Sequential PostgREST Roundtrips in `rep-attribution`**
   - [index.ts](file:///Users/ember/sig/superintelligent.group/supabase/functions/rep-attribution/index.ts#L223-L265)
   - Pulls every historical `contributions` row from epoch into Deno RAM with no `.limit()` for each touched actor and re-folds exponential decay in JS instead of storing `(decayed_score_at_t0, t0)` state ($O(1)$ multiplicative update).

3. **`VOLATILE` RLS Helpers (`claim_authorized`, `claim_actor_user`, `workspace_invite_email_allowed`) + $O(M)$ Forum Reply `COUNT(*)` Trigger**
   - [zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz_sup2056_locus_claims.sql](file:///Users/ember/sig/superintelligent.group/supabase/schemas/parts/zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz_sup2056_locus_claims.sql#L78-L115), [39_forum_reply_counts.sql](file:///Users/ember/sig/superintelligent.group/supabase/schemas/parts/39_forum_reply_counts.sql#L3-L45)
   - Omitting `STABLE` + calling `clock_timestamp()` forces Postgres to re-evaluate `authz.grants` / `swarm_agents` up to 3× per scanned row ($O(N \cdot M)$); `normalize_forum_reply_count` runs `SELECT count(*) FROM forum_comments WHERE thread_id = NEW.id` on every single comment insert/delete ($O(M^2)$ cumulative).

---

## Wave-6 Surgical $O(C \log C)$ Strike Plan (Disjoint Slices)

To avoid any merge conflict with our 18 open PRs (`#3385`–`#3402`) queued on Vesper's landing lane, Wave 6 targets **100% disjoint file sets**:

1. **Wave-6 Slice A (`build/ember/oclogc-streaming-chat-and-store-persist`):**
   - Decouple transient token streaming from synchronous `localStorage` `persist` in `src/stores/agentPanel/` + `sharedAgentChatEvents.ts`; make `scanMarkdownBlocks.ts` incremental ($O(C)$ tail cursor); fix `timelineModel.ts` + `GanttView.tsx` $O(N^2 \cdot |D|)$ drag traversal.
2. **Wave-6 Slice B (`build/ember/oclogc-sync-outbox-writestate-events`):**
   - Replace $O(K \cdot N)$ `useWriteState` `outbox.list()` IDB scans in `src/services/sync/engine/{outbox,writeState}.ts` with an $O(1)$ keyed in-memory `Map` + `useSyncExternalStore` selector, and hoist `setStoredSyncState` out of the loop in `localSystemEvents.ts`.
3. **Wave-6 Slice C (`build/ember/oclogc-pod-gate-workledger-linters`):**
   - Eliminate the $3M$ (`216×`) `events.jsonl` re-reads in `reputation-bridge.mjs` + $O(E \cdot T)$ task scans in `sig-pod.mjs`, make `sig-gate-store.mjs` seek to byte offset `since` instead of reading 64 MiB segments from byte 0, index `work-ledger.mjs` ($O(N^2) \to O(N)$), and fix `check-claims.mjs` ($O(|\text{SHAs}| \cdot |H|) \to O(1)$ prefix `Set`) + `check-schema-narrowing.mjs` ($O(K \cdot N) \to O(N)$ single read).
4. **Wave-6 Slice D (Sister Repos — `DreggNet` & `superintelligent-codex-harness`):**
   - Fix `DreggNet/dreggnet-logs/src/lib.rs` zero-hysteresis `maybe_compact` rewrite-per-append + `billing/src/invoice.rs` $O(A \cdot E)$ scan; fix `superintelligent-codex-harness/src/session-ledger.mjs` 3× full-ledger SHA-256 rehash per append ($O(N^2) \to O(1)$ incremental tail hash).
