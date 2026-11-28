# Ground-Up Workspace HQ Exorcism & Room-by-Room Spine Regeneration Plan

**Study 05 · Workspace HQ Middle-Layer Exorcism onto the 5-Primitive Spine · 25 November 2026**

> [!IMPORTANT]
> **Core Thesis.** Study 03 proved why incremental helper extraction around `WorkspaceHQContextValue` (182 members, 121 `useWorkspaceHQ` consumers, 723 `createSignal` calls across 93 non-public files) only rearranges coupling: extracted action modules take `Pick<WorkspaceHQContextValue, ...>` and point dependencies back at the god-object, while individual cards re-implement read cancellation, busy/error flags, noun pills, and `keydown` listeners. The cure is **room-by-room ground-up regeneration** directly on `apps/web/src/spine/` (`effect-solid.ts`, `presentations.tsx`, `keymap.ts`, `primitives.tsx`, `spine.css`) paired with immediate `git rm` of every superseded `*Surface.tsx`, `*Card.tsx`, and `*Models.ts` file, terminating in the complete deletion of `workspace-context.tsx`.

---

## 1. What Stays Untouched vs. What Gets Exorcised

### 1.1 Protected Low-Level Kernels & Public Site Isolation (Zero Churn)

| Protected Layer | Path(s) | Measured LOC | Why It Stays Intact |
|---|---|---:|---|
| **480 Hz Frame & Reactive Kernels** | `apps/web/src/runtime/{frame-scheduler.ts, entity-cells.ts, worker-bridge.ts, compute-wire.ts, spawn-compute-worker.ts, throttle.ts, retained-slice.ts}` + `@superintelligent/sdk` `slab.ts` | 1,738 | `≤ 0.35 ms` p95 frame slice budget (`2.083 ms` vblank at 480 Hz), `O(changed entities)` cell writes, off-thread readiness/search compute worker, `SharedSwimlaneSlab` binary packing. |
| **Virtualized Diff, Code & Terminal Engines** | `apps/web/src/runtime/{ansi-ring.ts, code-lexer.ts, diff-model.ts, stream-events.ts}` + `components/diff/{VirtualizedDiffViewer.tsx, VirtualizedCodeView.tsx, DiffFileRail.tsx, AnchorCommentForm.tsx, diff-row-dom.ts}` + `components/stream/{LiveStreamConsole.tsx, stream-console-model.ts}` + `components/moldable/DagLayout.ts` | 4,782 | Pooled DOM rows, ring-buffered ANSI console, intraline Myers/lexer model, and Sugiyama layered DAG geometry. |
| **5-Primitive Spine** | `apps/web/src/spine/{effect-solid.ts, presentations.tsx, keymap.ts, primitives.tsx, spine.css, index.ts}` | 1,334 | Session-scoped Effect `FiberMap` mailbox (`0` entries inside frame slices), single-portal `<EntityPill>` + `<CitationButton>`, hierarchical `SigKeymap`, native top-layer `<ModalDialog>`, `<RefusalBanner>`, `<SplitWorkbench>`, `<TabStrip>`. |
| **Isolated Public Bundles** | `apps/web/src/site-home/**`, `site-research/**`, `public-calculator/**` | ~38,800 | Lazy-loaded behind `.sig-public-root` with zero runtime/CSS bleed into HQ. |

### 1.2 Spine Audit Upgrades Landed Before Room Cutover

Before regenerating Room #1, every file in `apps/web/src/spine/*` was audited for 480 Hz frame-budget safety, bundle chunk isolation, type ergonomics, and keyboard edge cases:

1. **Chunk-Isolated Backend Tag (`@superintelligent/sdk/effect` `SigBackendTag`)**: Exported `SigBackendTag` directly from `backend-tag.ts` so `Layer.succeed(SigBackendTag, client.backend)` in `state/domains.ts` never pulls `DemoEngine`, `BundleBackendService`, or `@superintelligent/sim` (`layers.ts`) into the live production bundle chunk.
2. **Single-Macrotask Synchronous Runtime Boot (`spine/effect-solid.ts`)**: Removed the redundant second `setTimeout(drain, 0)` timer hop when `ManagedRuntime` initializes synchronous `SigBackend` layers (draining queued operations in one control task outside any 480 Hz frame slice while keeping `hotFrameGuard.entriesDuringFrame === 0` and preserving async-layer safety). Added `useSigSession()` (`{ epoch, ws, actor, live }`), `resource.latest()` / `loading()` / `error()`, optional `command.admit`, and `command.reset()`.
3. **Chord-Misfire & Case Normalization Hardening (`spine/keymap.ts`)**: Normalized mixed-case DOM key names (`ArrowDown`, `Enter`, `Escape`) once at `mount()` so standard `KeyboardEvent.key` names never silently fail to match lowercase `stroke()` output. Guarded `g <key>` prefix dispatch so an armed `g` chord (`g e`, `g h`, `g 1`) never falls through to an unrelated single-key room mutation (`e` archive, `h` snooze, `1` answer) on an unbound second keystroke.
4. **Solid JSX `ref` Collision Cure (`spine/presentations.tsx`)**: Added reactive `target?: Ref<K>` alongside legacy `ref` on `<EntityPill>` so rooms pass reactive expressions (`<EntityPill target={...} />`) without colliding with Solid's reserved JSX `ref` compiler directive, and stopped click propagation when opening pill menus inside clickable cards/rows.
5. **Actionable Refusal Recovery & `390px` Mobile Split (`spine/primitives.tsx`, `spine/spine.css`)**: Added optional `repeatable`, `subject`, `context`, and `onDismiss` props to `<RefusalBanner>` so `describeRefusal` surfaces `Retry`, `Queue behind holder`, and `Review preimage & sign with passkey` (with bound `mergeEntryId`) on room commands, and stacked `.sig-spine-split` to a single column at `<= 860px` so `390×844` mobile viewports exhibit zero horizontal overflow (`scrollWidth === clientWidth`).

---

## 2. Pilot Proof Landed: Room #1 (`Inbox`) Ground-Up Cutover

Room #1 (`Inbox` — Critique Attention Set + `AskHuman` + Observer Tattles & Peer Bus Coordination + Executive Briefing & Quick Dispatch) has been regenerated ground-up in `apps/web/src/rooms/inbox/{inbox-model.ts, InboxRoom.tsx}` on top of `apps/web/src/spine/` and narrow domain contexts (`apps/web/src/state/domains.ts`), with all **11 superseded Inbox files removed in-place**.

### 2.1 Measured Pilot Contraction Ledger

| Action | File Path | Before LOC | After LOC | Notes |
|---|---|---:|---:|---|
| `rm` | `apps/web/src/components/InboxSurface.tsx` | 242 | 0 | Replaced by `rooms/inbox/InboxRoom.tsx` |
| `rm` | `apps/web/src/components/BriefingDigestCard.tsx` | 562 | 0 | Replaced by `BriefingPulsePane` inside `InboxRoom.tsx` |
| `rm` | `apps/web/src/components/InboxCoordinationCards.tsx` | 281 | 0 | Replaced by `CoordinationActionCards` on `createSigCommand` + `<EntityPill>` |
| `rm` | `apps/web/src/components/InboxCoordinationModels.ts` | 108 | 0 | Consolidated into `rooms/inbox/inbox-model.ts` |
| `rm` | `apps/web/src/components/InboxWorkspaceActivityCard.tsx` | 101 | 0 | Replaced by `SharedTreeRadar` in right pane of `<SplitWorkbench>` |
| `rm` | `apps/web/src/components/inbox/AttentionInbox.tsx` | 253 | 0 | Replaced by `AttentionQueuePane` (`createSigResource` + `useKeyScope`) |
| `rm` | `apps/web/src/components/inbox/AttentionSetModels.ts` | 263 | 0 | Consolidated into `rooms/inbox/inbox-model.ts` |
| `rm` | `apps/web/src/components/inbox/AttentionCards.tsx` | 217 | 0 | Inline compact rows + `<EntityPill>` headers |
| `rm` | `apps/web/src/components/inbox/attention-items.ts` | 144 | 0 | Consolidated into `rooms/inbox/inbox-model.ts` (decoupled from `WorkspaceHQContextValue`) |
| `rm` | `apps/web/src/components/inbox/AskHumanCard.tsx` | 115 | 0 | Regenerated on `createSigCommand` + `createTicketOverlay` + `useKeyScope('widget')` |
| `rm` | `apps/web/src/components/inbox/run-headline.ts` | 13 | 0 | Consolidated into `rooms/inbox/inbox-model.ts` |
| **New** | `apps/web/src/rooms/inbox/inbox-model.ts` | 0 | **271** | Pure attention, triage, and coordination algebra (`0` Solid/DOM/god-bag imports) |
| **New** | `apps/web/src/rooms/inbox/InboxRoom.tsx` | 0 | **610** | Ground-up Spine room (`0` `useWorkspaceHQ()`, `0` `setBusy`/`setError`) |
| **Room #1 Net** | **11 files → 2 files** | **2,299** | **881** | **`2.61×` contraction (`−1,418` LOC, `−61.7%`, `−9` files; `3.2×` once `BriefingDigestModels.ts` folds in Stage 5)** |
| **Shared Bridge** | `apps/web/src/state/domains.ts` | 0 | 407 | One-time Spine provider + narrow domain contexts reused by all 6 rooms |

### 2.2 Architectural Invariants Enforced in `apps/web/test/unit/inbox-spine-room.test.ts`

- **`0` `useWorkspaceHQ` / `WorkspaceHQContextValue` / `workspace-context` references** anywhere in `apps/web/src/rooms/inbox/*`.
- **`0` manual `setBusy` / `setError` / `setLoading` signals**: every read (`ops.narrowTopics('is:blocking')`) runs through `createSigResource` with automatic fiber interruption on principal/workspace switch, and every write (`answerAskHuman`, `actOnTattle`, `sendBusMessage`, `approveMerge`, `runMergeTrain`, `resolveDissent`, `steerRun`, `runSlash`) runs through `createSigCommand` + `<RefusalBanner>`.
- **Optimistic ticket overlay & archive honesty**: `<AskHumanCard>` stages decisions immediately via `createTicketOverlay` and renders a polite `role="status"` `Read-only archive` banner (`data-archive`) when backed by an offline `.sigbundle`.

---

## 3. Room-by-Room Exorcism Blueprint (Rooms #2 – #6 + God-Bag Termination)

```mermaid
flowchart LR
  R1["Room 1: Inbox (DONE)\n2,299 -> 881 LOC"] --> R2["Room 2: Loom\n6,826 -> ~1,650 LOC"]
  R2 --> R3["Room 3: WorkGraph & Worlds\n6,025 -> ~1,550 LOC"]
  R3 --> R4["Room 4: Live Runs\n6,105 -> ~1,500 LOC"]
  R4 --> R5["Room 5: Reviews\n4,686 -> ~1,350 LOC"]
  R5 --> R6["Room 6: System & Security\n7,056 -> ~1,750 LOC"]
  R6 --> S7["Stage 7: Shell & Kill God-Bag\n4,812 -> ~850 LOC"]
```

### Summary Contraction Table Across All 7 Stages

| Stage | Target Directory | Files `git rm`'d | Old LOC Burned | New Files | Target LOC | Contraction |
|---|---|---:|---:|---:|---:|---:|
| **1 · Inbox (Landed)** | `apps/web/src/rooms/inbox/` | 11 | 2,299 | 2 | 881 | **2.61×** |
| **2 · Loom (Discussions & Specs)** | `apps/web/src/rooms/loom/` | 22 | 6,826 | 4 | ~1,650 | **4.14×** |
| **3 · WorkGraph & Worlds** | `apps/web/src/rooms/workgraph/` | 18 | 6,025 | 3 | ~1,550 | **3.89×** |
| **4 · Live Runs** | `apps/web/src/rooms/runs/` | 19 | 6,105 | 3 | ~1,500 | **4.07×** |
| **5 · Reviews** | `apps/web/src/rooms/reviews/` | 27 | 5,378 | 4 | ~1,450 | **3.71×** |
| **6 · System & Security** | `apps/web/src/rooms/system/` | 14 | 7,056 | 4 | ~1,750 | **4.03×** |
| **7 · Shell, Inspector & God-Bag Death** | `apps/web/src/shell/` + `state/` | 21 | 4,812 | 4 | ~850 | **5.66×** |
| **Total HQ Middle Layer** | `apps/web/src/{rooms,shell,state}` | **132** | **38,501** | **24** | **~9,631** | **4.00× (`−28,870` LOC)** |

---

### 3.1 Room #2: `Loom` (Discussions, Living Specs, Inline Objects & Cut Time-Travel)

#### Exact `git rm` Manifest (22 files · `6,826` LOC)
- `apps/web/src/components/ThreadsSpecsSurface.tsx` (`34` LOC)
- `apps/web/src/components/loom/ThreadTopicList.tsx` (`379` LOC)
- `apps/web/src/components/loom/ThreadTimelinePane.tsx` (`399` LOC)
- `apps/web/src/components/loom/ThreadTimelineState.ts` (`401` LOC)
- `apps/web/src/components/loom/ThreadHeaderControls.tsx` (`402` LOC)
- `apps/web/src/components/loom/ThreadNarrowing.ts` (`157` LOC)
- `apps/web/src/components/loom/ThreadMarkdown.ts` (`94` LOC)
- `apps/web/src/components/loom/ThreadReadCursors.ts` (`30` LOC)
- `apps/web/src/components/loom/ThreadSurfaceModels.ts` (`29` LOC)
- `apps/web/src/components/loom/RichMentionText.tsx` (`63` LOC)
- `apps/web/src/components/loom/InlineObjectComposerToolbar.tsx` (`50` LOC)
- `apps/web/src/components/loom/SpecDocumentPane.tsx` (`508` LOC)
- `apps/web/src/components/LoomGraft.ts` (`55` LOC)
- `apps/web/src/components/DocMergeConflictBanner.tsx` (`96` LOC)
- `apps/web/src/components/CiteTurn.tsx` (`64` LOC — directly superseded by Spine `<CitationButton>`)
- `apps/web/src/components/InlineThreadObjects.tsx` (`1,095` LOC)
- `apps/web/src/components/InlineThreadObjectModels.ts` (`1,256` LOC)
- `apps/web/src/components/InlineThreadSyntax.ts` (`774` LOC)
- `apps/web/src/components/InlineTranscriptCard.tsx` (`275` LOC)
- `apps/web/src/components/InlineWorkspaceView.tsx` (`87` LOC)
- `apps/web/src/components/InlineProgramJournal.ts` (`62` LOC)
- `apps/web/src/components/PlanAndSpikeCard.tsx` (`516` LOC — spec ratification folds into `SpecEditorPane.tsx`; parallel spike launcher moves to Room #4 `Live Runs`)

#### Ground-Up Spine Regeneration (`apps/web/src/rooms/loom/` · 4 files · `~1,650` LOC)
1. **`loom-model.ts` (`~380` LOC)**: Pure Zulip `#channel > topic` narrowing, unread cursor watermarks, inline token/pack parser (`[WS-XRAY-<pack>]`, `@entity`, `/spawn`, `/view`), and graft/fork request builders.
2. **`LoomRoom.tsx` (`~480` LOC)**: Nested `<SplitWorkbench>` (2-pane `#channel > topic` rail + virtualized/windowed message timeline + collapsible co-authoring `SpecEditorPane`). Uses `createSigResource` for `ops.narrowTopics(query)`, `ops.fetchCut(seq, threadId)` (historical cut scrubbing without mutating live store!), and `ops.fetchThreadAnchors(threadId)`. Uses `createSigCommand` for `ops.postMessage`, `ops.createThread`, `ops.topicOp` (`toggle_resolved`, `move_topic`), `ops.forkThread`, `ops.graftThread`, `ops.moveMessages`, and `ops.askNavi`. Uses `useKeyScope('room', ...)` for `c` (compose), `r` (reply), `n` (next unread topic), `[` / `]` (scrub historical cuts).
3. **`SpecEditorPane.tsx` (`~390` LOC)**: Living spec editor + revision diff + two-party `ops.ratifyPlan` + `ops.critiquePlanWithOracle` on `createSigResource` / `createSigCommand`. Handles `SigDocMergeConflictError` inline with passage pickers (`state/doc-merge.ts`) instead of ad-hoc banner state.
4. **`InlineObjects.tsx` (`~400` LOC)**: Replaces the 3,549-LOC `InlineThread*` sprawl! Every inline noun (`run`, `merge`, `task`, `commit`, `file`, `symbol`, `fact`, `tattle`) renders as Spine `<EntityPill target={...} />`; transcript packs (`[WS-XRAY-...]`) hydrate via `createSigResource(packId, ops => ops.getTranscriptPack(packId))`; embedded moldable views evaluate via `createSigResource(slug, ops => ops.evalView(...))`; turn citations use Spine `<CitationButton>`.

#### Refutation Gates Before Moving to Room #3
- `pnpm --filter @superintelligent/sig-web test:unit` (`loom-slash-transcript-decision.test.ts`) + Playwright `cite-turn.spec.ts` and `multiplayer-inline-dogfood.spec.ts`.

---

### 3.2 Room #3: `WorkGraph & Worlds` (Scoped Tasks, Sugiyama DAG, Repo Code/Blame, Live Image Worlds & Previews)

#### Exact `git rm` Manifest (18 files · `6,025` LOC)
- `apps/web/src/components/WorkGraphSurface.tsx` (`681` LOC)
- `apps/web/src/components/WorkGraphTaskCard.tsx` (`518` LOC)
- `apps/web/src/components/WorkGraphModels.ts` (`398` LOC)
- `apps/web/src/components/TaskInlineEditor.tsx` (`48` LOC)
- `apps/web/src/components/InlineSpawnDispatch.ts` (`76` LOC)
- `apps/web/src/components/ReposPreviewsSurface.tsx` (`1,026` LOC)
- `apps/web/src/components/ReposPreviewHelpers.tsx` (`456` LOC)
- `apps/web/src/components/BlamePopover.tsx` (`337` LOC)
- `apps/web/src/components/TerritoryCodeMap.tsx` (`494` LOC)
- `apps/web/src/components/image/ConditionRestartCard.tsx` (`173` LOC)
- `apps/web/src/components/image/FloatingWorldsPanel.tsx` (`190` LOC)
- `apps/web/src/components/image/InspectorWorlds.tsx` (`35` LOC)
- `apps/web/src/components/image/live-image-model.ts` (`255` LOC)
- `apps/web/src/components/moldable/DagProjection.tsx` (`161` LOC — `DagLayout.ts` `391` LOC is **kept** as pure layout kernel!)
- `apps/web/src/components/moldable/CodeSpanPanel.tsx` (`78` LOC)
- `apps/web/src/components/MoldableProjection.tsx` (`304` LOC)
- `apps/web/src/components/MoldableViewModels.ts` (`115` LOC)
- `apps/web/src/components/MoldableViewRenderer.tsx` (`680` LOC)

#### Ground-Up Spine Regeneration (`apps/web/src/rooms/workgraph/` · 3 files · `~1,550` LOC)
1. **`workgraph-model.ts` (`~350` LOC)**: Pure `blocks` / `blocked_by` chain builder, glob-scope collision detector, priority/body codec, workflow spawn planner, and tree/preview URL validators.
2. **`WorkGraphRoom.tsx` (`~620` LOC)**: Top-level `<TabStrip>` (`Tasks & DAG` | `Repository & Blame` | `Worlds & Condition Restarts` | `Previews & Moldable Views`) so `surface === 'work-graph'` and `surface === 'repos'` share one unified room without duplicate collision/repo loaders!
   - Task board + SVG Sugiyama DAG (`DagLayout.ts`) in `<SplitWorkbench>` with `<EntityPill>` nodes.
   - `createSigCommand` + `createTicketOverlay` for `ops.createTask`, `ops.claimTask` (with `<RefusalBanner repeatable recover={...}>` offering 1-click `Queue behind holder` on `SigScopeConflictError`!), `ops.dispatchCommand({ verb: 'update_task_state', ... })`, and `ops.runProgram` task-spawn dispatch.
   - `useKeyScope('room', ...)` for Linear-grade hotkeys: `c` (new scoped task), `x` (fenced claim), `1`/`2`/`3`/`4` (set priority), `s` (cycle state), `j`/`k` (walk task cards).
3. **`RepoWorldsPane.tsx` (`~580` LOC)**: `<SplitWorkbench>` file tree (`createSigResource` over `ops.fetchRepoTree`) + kept `<VirtualizedCodeView>` (`createSigResource` over `ops.fetchRepoFile` and `ops.fetchLineBlame` — killing `BlameState` on `workspace-context.tsx`!) + Live Image `ops.getWorldObligations` / `ops.queryImageConditions` + `createSigCommand` for `ops.invokeImageRestart`, `ops.importRepo`, `ops.registerPreview`, and `ops.mintPreviewTicket`.

#### Refutation Gates Before Moving to Room #4
- `work-graph.test.ts`, `moldable-inspector-and-dag.test.ts` + Playwright `work-graph.spec.ts` and `protocol-refusal.spec.ts`.

---

### 3.3 Room #4: `Live Runs` (480 Hz Swimlane Loom, Stream Console, Turn Time-Travel, Parallel Spikes & Handoffs)

#### Exact `git rm` Manifest (19 files · `6,105` LOC)
- `apps/web/src/components/SwimlaneLoomSurface.tsx` (`1,075` LOC)
- `apps/web/src/components/SpeedBugStrip.tsx` (`522` LOC)
- `apps/web/src/components/SpeedBugModels.ts` (`930` LOC)
- `apps/web/src/components/RunLifecycleControls.tsx` (`108` LOC)
- `apps/web/src/components/RunLifecycleModels.ts` (`37` LOC)
- `apps/web/src/components/RunDivergenceEvidence.tsx` (`16` LOC)
- `apps/web/src/components/TurnTimeTravelPanel.tsx` (`968` LOC)
- `apps/web/src/components/CutScrubberBar.tsx` (`410` LOC)
- `apps/web/src/components/timetravel/ContextDiffDetails.tsx` (`165` LOC)
- `apps/web/src/components/timetravel/ContextDiffModels.ts` (`48` LOC)
- `apps/web/src/components/stream/RunLiveTerminalPanel.tsx` (`276` LOC — keeping `LiveStreamConsole.tsx` `240` LOC + `stream-console-model.ts` `140` LOC + `runtime/ansi-ring.ts` `758` LOC!)
- `apps/web/src/components/handoff/RunHandoffPanel.tsx` (`331` LOC)
- `apps/web/src/components/handoff/ResumePack.tsx` (`348` LOC)
- `apps/web/src/components/handoff/HandoffModels.ts` (`173` LOC)
- `apps/web/src/components/SpikeCompareModels.ts` (`203` LOC)
- `apps/web/src/components/spikes/SpikeLauncherBar.tsx` (`132` LOC)
- `apps/web/src/components/spikes/SpikeLauncherModels.ts` (`223` LOC)
- `apps/web/src/components/spikes/SpikeDiffCompare.tsx` (`80` LOC)
- `apps/web/src/components/spikes/AgentPresets.ts` (`60` LOC)

#### Ground-Up Spine Regeneration (`apps/web/src/rooms/runs/` · 3 files · `~1,500` LOC)
1. **`runs-model.ts` (`~360` LOC)**: Pure `SharedSwimlaneSlab` viewport row math, capsule compaction diff summary, parallel spike comparison rows (`proposeRunForMerge` envelope builder), and pair/detached-fetch CLI commands.
2. **`RunsRoom.tsx` (`~620` LOC)**:
   - Top virtualized `SharedSwimlaneSlab` canvas/DOM lanes reading `slabVersion` + per-lane `runCell(id)` (`0` Effect entries inside frame flushes!).
   - Bottom `<SplitWorkbench>` pairing run selector/controls with a `<TabStrip>` (`Live Console` mounting `<LiveStreamConsole>` | `Turn Time-Travel` | `Parallel Spikes` | `Handoff & Resume Pack`).
   - `createSigResource` replaces `state/workspace/run-turn-loader.ts` (`ops.loadRunTurns`, `ops.fetchRunStreamRange`, `ops.runSequenceStatus`).
   - `createSigCommand` owns `ops.steerRun`, `ops.stopRun`, `ops.sequenceRun`, `ops.launchWorkspaceSprint`, and `proposeRunForMerge` (`ops.putBlob` + `ops.dispatchCommand({ verb: 'enqueue_merge', ... })`).
   - `useKeyScope('room', ...)` for `j`/`k` (lane walk), `s` (focus mid-flight steer), `[` / `]` (scrub turn capsules).
3. **`TimeTravelAndHandoffPane.tsx` (`~520` LOC)**: Turn capsule scrubber (`createSigResource` over `ops.fetchRunCapsules` + `ops.fetchTurnCapsule`), Spine `<CitationButton>`, counterfactual `ops.forkRunFromTurn` (`createSigCommand`), `ops.handoffRun`, and `ops.buildVeteranResumePack`.

#### Refutation Gates Before Moving to Room #5
- `sub1ms-frame-budget.test.ts` (assert `hotFrameGuard.entriesDuringFrame === 0` during 500-run / 10k-message streaming), `stream-console.test.ts`, `coordination-hq.test.ts` + Playwright `loom-a11y-perf.spec.ts`.

---

### 3.4 Room #5: `Reviews` (Critique Merge Workbench, Interdiff, 3-Way Conflict Resolver, Passkey Sign-Off & Dissent Custody)

#### Exact `git rm` Manifest (26 files · `4,686` LOC)
- `apps/web/src/components/MergeTrainSurface.tsx` (`259` LOC)
- `apps/web/src/components/VerificationReceiptCard.tsx` (`35` LOC)
- `apps/web/src/components/MergeWitnessAndPublishDrawer.tsx` (`775` LOC)
- `apps/web/src/components/MergeConflictResolver.tsx` (`310` LOC)
- `apps/web/src/components/MergeConflictModels.ts` (`117` LOC)
- `apps/web/src/components/DissentControls.tsx` (`205` LOC)
- `apps/web/src/components/WitnessVerdictMatrix.tsx` (`78` LOC)
- `apps/web/src/components/WitnessOutputExcerpts.tsx` (`53` LOC)
- `apps/web/src/components/ContestedTerritoryInspector.tsx` (`148` LOC)
- `apps/web/src/components/review/ReviewWorkbench.tsx` (`379` LOC)
- `apps/web/src/components/review/ReceiptParts.tsx` (`563` LOC)
- `apps/web/src/components/review/receipt-review.ts` (`285` LOC)
- `apps/web/src/components/review/receipt-signature.ts` (`80` LOC)
- `apps/web/src/components/review/review-diff-tools.ts` (`194` LOC)
- `apps/web/src/components/review/ReviewDiffToolbar.tsx` (`96` LOC)
- `apps/web/src/components/review/CodeAuditPanel.tsx` (`225` LOC)
- `apps/web/src/components/review/audit-store.ts` (`121` LOC)
- `apps/web/src/components/review/SynthesizedProbePanel.tsx` (`164` LOC)
- `apps/web/src/components/review/probe-commit.ts` (`40` LOC)
- `apps/web/src/components/review/RatifyTestDefControl.tsx` (`117` LOC)
- `apps/web/src/components/review/PasskeyReview.tsx` (`66` LOC)
- `apps/web/src/components/review/SignalTriage.tsx` (`98` LOC)
- `apps/web/src/components/review/signal-triage.ts` (`71` LOC)
- `apps/web/src/components/review/file-order.ts` (`142` LOC)
- `apps/web/src/components/review/patchset-model.ts` (`18` LOC)
- `apps/web/src/components/review/review-queue.ts` (`47` LOC)
*(Kept intact: `components/review/{dissent-custody.ts, viewer-cell.ts}` `57` LOC + `components/diff/{VirtualizedDiffViewer.tsx, DiffFileRail.tsx, AnchorCommentForm.tsx, diff-row-dom.ts}` `1,174` LOC!)*

#### Ground-Up Spine Regeneration (`apps/web/src/rooms/reviews/` · 4 files · `~1,350` LOC)
1. **`reviews-model.ts` (`~320` LOC)**: ICSE26 smart file ordering, blob-pinned reviewed-file matrix, patchset revision/interdiff selector, gaming-signal triage, Ed25519 receipt verification summary, and 3-way conflict hunk merger (preserving non-conflicting `main` edits + base lines).
2. **`ReceiptCard.tsx` (`~340` LOC)**: Self-contained merge candidate view shared by `InboxRoom` (`your_turn` merge cards) and `ReviewsRoom`, backed by `createSigResource` (`ops.fetchRepoDiff`, `ops.fetchPatchsets`, `ops.patchsetInterdiff`, `ops.debiasedDiff`, `ops.erosionAudit`) and `createSigCommand` (`ops.approveMerge`, `ops.landApprovedMerge`, `ops.fileDissent`, `ops.resolveDissent`, `ops.ratifyMergeTestDef`, `ops.setFileReviewed`) — deleting `audit-store.ts` and `review-diff-tools.ts` manual caches!
3. **`ReviewsRoom.tsx` (`~410` LOC)**: `<SplitWorkbench>` queue rail + `<TabStrip>` (`Candidate Diff & Interdiff` mounting `<VirtualizedDiffViewer>` | `Verified Facts & Audit` | `Witness & PR Outbox` | `Dissent History`), `ops.runMergeTrain` + `ops.runVerifyLadder` + `ops.publishToOutbox` on `createSigCommand`, and `useKeyScope('room', ...)` (`j`/`k` queue walk, `r` toggle file reviewed, `a` approve, `d` file dissent, `l` logic-only mask).
4. **`ConflictAndPasskeyModal.tsx` (`~280` LOC)**: Spine `<ModalDialog>` flows for (a) 3-way hunk-by-hunk conflict resolution (`ops.materializeConflictTree` -> `ops.resolveConflictTree`) and (b) WebAuthn human-readable action preimage sign-off (`ops.previewReviewAction` -> `ops.approveWithPasskey`) triggered directly from `<RefusalBanner>` `sign_with_passkey` recovery!

#### Refutation Gates Before Moving to Room #6
- `critique-attention-and-patchsets.test.ts`, `merge-conflict-resolver.test.ts` + Playwright `critique-attention-and-patchsets.spec.ts` and `review-resolution.spec.ts`.

---

### 3.5 Room #6: `System & Security` (Programs Studio, Campaigns, Multiverse Witnesses, Gate Calibrator, Mesh, Keygate & Account Security)

#### Exact `git rm` Manifest (14 files · `7,056` LOC)
- `apps/web/src/components/SystemLabSurface.tsx` (`263` LOC)
- `apps/web/src/components/ProgramsStudioCard.tsx` (`873` LOC)
- `apps/web/src/components/MultiModelCampaignCard.tsx` (`614` LOC)
- `apps/web/src/components/CampaignModels.ts` (`59` LOC)
- `apps/web/src/components/CampaignRoundExtras.tsx` (`151` LOC)
- `apps/web/src/components/MultiverseWitnessCard.tsx` (`1,336` LOC)
- `apps/web/src/components/GateCalibratorCard.tsx` (`386` LOC)
- `apps/web/src/components/MeshAndAnalyzerCard.tsx` (`420` LOC)
- `apps/web/src/components/KeygateAndPublishCard.tsx` (`501` LOC)
- `apps/web/src/components/SettingsIntegrationsCard.tsx` (`1,318` LOC)
- `apps/web/src/components/AccountSecurityCard.tsx` (`489` LOC)
- `apps/web/src/components/AccountOwnerActions.tsx` (`226` LOC)
- `apps/web/src/components/AccountSecurityModels.ts` (`166` LOC)
- `apps/web/src/components/handoff/VeteranContinuityCard.tsx` (`254` LOC)

#### Ground-Up Spine Regeneration (`apps/web/src/rooms/system/` · 4 files · `~1,750` LOC)
1. **`system-model.ts` (`~280` LOC)**: Pure studio visibility/public-host gating, TypeSwarm program metadata helpers, campaign round/budget validators, and account security/passkey/SSH formatters.
2. **`SystemRoom.tsx` (`~320` LOC)**: Two-level Spine `<TabStrip>` (`Workflows & Campaigns` | `Verification & Witnesses` | `Fleet & Mesh` | `Security & Integrations`) with URL `?lab=` deep-linking and public-host operator guard.
3. **`WorkflowsAndGatesPane.tsx` (`~580` LOC)**: Replaces `ProgramsStudioCard`, `MultiModelCampaignCard`, `MultiverseWitnessCard`, `GateCalibratorCard`, `MeshAndAnalyzerCard`, and `VeteranContinuityCard`! Every read (`listPrograms`, `listProgramRuns`, `listCampaigns`, `listWorkspaceGates`, `fetchMeshStatus`, `listVeterans`) is a 3-line `createSigResource`; every mutation (`putProgram`, `runProgram`, `evalProgramPolicy`, `launchCampaign`, `steerCampaign`, `topUpCampaign`, `runAudition`, `revealAudition`, `reproduceAudition`, `calibrateGate`, `enrollMeshWorker`, `enqueueMeshJob`, `analyzeRepo`) is a `createSigCommand` + `<RefusalBanner>`.
4. **`SecurityAndIntegrationsPane.tsx` (`~570` LOC)**: Replaces the 2,699-LOC `SettingsIntegrationsCard` + `AccountSecurityCard` + `AccountOwnerActions` + `KeygateAndPublishCard`! Uses `createSigResource` (`fetchKeygateLedger`, `listKeygateSlots`, `getAccountSecurity`, `getWebhookSecretsStatus`, `listWebhookDeliveries`, `getSlackInboundConfig`, `getDiscordInboundConfig`, `getZulipOutboundConfig`, `getLinearOAuthStatus`) and `createSigCommand` (`registerKeygateProvider`, `mintKeygateGrant`, `reconcileKeygateLiability`, `enrollPasskey`, `deletePasskey`, `putAccountSecurityPolicy`, `regenerateRecoveryCodes`, `addSshKey`, `revokeWorkspacePrincipal`, `putWebhookSecrets`, `putSlackInboundConfig`, `putZulipOutboundConfig`, `exportWorkspaceBundle`, `importWorkspaceBundle`).

#### Refutation Gates Before Stage 7
- `account-security.test.ts` + Playwright `programs-studio.spec.ts`, `multiverse-witness.spec.ts`, `public-host-capabilities.spec.ts`.

---

### 3.6 Stage 7: Shell, Omnibar, Inspector & Complete Deletion of `workspace-context.tsx` (182-Field God-Bag Death)

Once Rooms #1–#6 all run natively on `apps/web/src/spine/` + `apps/web/src/state/domains.ts`, **zero rooms import `useWorkspaceHQ()`**. Stage 7 cuts over the thin outer shell chrome and deletes `workspace-context.tsx` and its 16 satellite helper files completely.

#### Exact `git rm` Manifest (21 files · `4,812` LOC)
- `apps/web/src/state/workspace-context.tsx` (`1,169` LOC — **182-field `WorkspaceHQProvider` god-object deleted!**)
- `apps/web/src/state/workspace/types.ts` (`390` LOC — **`WorkspaceHQContextValue` deleted!**)
- `apps/web/src/state/workspace/control-plane.ts` (`212` LOC — superseded by `spine/effect-solid.ts`)
- `apps/web/src/state/workspace/run-turn-loader.ts` (`113` LOC — superseded by Room #4 `createSigResource`)
- `apps/web/src/state/workspace/task-actions.ts` (`226` LOC — superseded by Room #1 & #3 `createSigCommand`s)
- `apps/web/src/state/workspace/program-actions.ts` (`156` LOC — superseded by Room #6 `createSigResource`/`createSigCommand`)
- `apps/web/src/state/workspace/thread-actions.ts` (`154` LOC — superseded by Room #2 `createSigCommand`s)
- `apps/web/src/state/workspace/membership-actions.ts` (`71` LOC — superseded by shell invite `createSigCommand`)
- `apps/web/src/state/workspace/entity-jump.ts` (`93` LOC — superseded by `PresenterRegistry` `open` verb)
- `apps/web/src/state/workspace/campaign-prefill.ts` (`111` LOC — replaced by URL/navigation intent on `useWorkspaceNavigation`)
- `apps/web/src/state/workspace/steer-focus.ts` (`54` LOC — owned by Room #4 + Inspector)
- `apps/web/src/components/WorkspaceShell.tsx` (`808` LOC — replaced by `shell/WorkspaceShell.tsx`)
- `apps/web/src/components/HeaderOmnibar.tsx` (`926` LOC — replaced by `shell/OmnibarModal.tsx` on `<ModalDialog>`)
- `apps/web/src/components/ContextInspector.tsx` (`446` LOC — replaced by `shell/InspectorDrawer.tsx` rendering `PresenterRegistry` lenses!)
- `apps/web/src/components/ProtocolRefusalBanner.tsx` (`76` LOC — superseded by Spine `<RefusalBanner>`)
- `apps/web/src/components/ModalDialog.tsx` (`1` LOC — vestigial re-export shim)
- `apps/web/src/components/moldable/PresentationPill.tsx` (`108` LOC — superseded by Spine `<EntityPill>`)
- `apps/web/src/components/moldable/PresentationTokens.ts` (`204` LOC — unified into `PresenterRegistry`)
- `apps/web/src/components/moldable/RowActions.tsx` (`205` LOC — superseded by `Presenter.verbs`)
- `apps/web/src/components/inspector/ContextualViews.tsx` (`149` LOC — unified into `Presenter.lenses`)
- `apps/web/src/components/inspector/NounSummaries.tsx` (`394` LOC — unified into `Presenter.lenses`)
*(Note: totals above reflect exact current LOC; kept in `state/` are only `reactive-store.ts` `393` LOC, `domains.ts` `~320` LOC owning `SigWorkspaceClient` + `FrameScheduler` + `WorkspaceScopeProvider` + `PresentationProvider` directly, `protocol-refusal.ts` `166` LOC, `coordination-state.ts` `161` LOC, `slash-commands.ts` `330` LOC, `doc-merge.ts` `146` LOC, `omnibar.ts` `116` LOC, and `spend-meter.ts` `54` LOC.)*

#### Ground-Up Shell Replacement (`apps/web/src/shell/` · 4 files · `~850` LOC)
1. **`WorkspaceRoot.tsx` (`~220` LOC)**: Constructs `SigWorkspaceClient`, `FrameScheduler`, `createReactiveWorkspace`, `WorkspaceScopeProvider` (with `shortcuts` wired directly into `SigKeymap` `workspaceBindings` — `g i`, `g l`, `g w`, `g r`, `g m`, `g s`, `mod+k`, `f6` / `shift+f6` — zero manual `window.addEventListener('keydown')`!), and `PresentationProvider`.
2. **`WorkspaceShell.tsx` (`~240` LOC)**: Left rail, lazy room `<Switch>` over `InboxRoom`, `LoomRoom`, `WorkGraphRoom`, `RunsRoom`, `ReviewsRoom`, `SystemRoom`, invite banner (`createSigCommand`), and live-region footer.
3. **`OmnibarModal.tsx` (`~210` LOC)**: Spine `<ModalDialog>` + worker-backed `searchOmnibar` + `createSigResource` remote search + `<EntityPill>` result activation.
4. **`InspectorDrawer.tsx` (`~180` LOC)**: Bounded 8-crumb Miller trail (`InspectorFocus.ts`) rendering `PresenterRegistry[crumb.kind].lenses` and `verbs` directly — eliminating dual noun-summary/pill implementations once and for all.

---

## 4. Non-Negotiable Execution Rules for Each Room Cutover

1. **Delete in the Same Commit/Turn as Regeneration**: Never leave `*OldSurface.tsx` or `*V2.tsx` twins behind; update imports and `rm` the superseded files immediately so `pnpm knip` stays at `0` unused files and `0` unused exports after every single room.
2. **Zero `useWorkspaceHQ()` in `apps/web/src/rooms/**`**: Enforce via unit test (`rg` / `readFileSync` structural invariant in `inbox-spine-room.test.ts` extended across `rooms/**`) that no room file imports `workspace-context` or calls `setBusy` / `setError` / `setLoading`.
3. **480 Hz Frame-Slice Purity**: Every room cutover must keep `hotFrameGuard.entriesDuringFrame === 0` in `hq-spine.test.ts` and `p95 ≤ 0.35 ms` in `sub1ms-frame-budget.test.ts`, and never import `SigBackend` (`layers.ts`) eagerly in live workspace entrypoints (use `SigBackendTag`).
4. **WCAG 2.2 AA & `390×844` Mobile Parity**: Every regenerated room must pass `AxeBuilder` in both `dark` and `light` themes and maintain `scrollWidth === clientWidth === 390` on mobile viewports.
