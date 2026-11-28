# Where the workspace should get smaller

**Study 03 · Solid workspace and Effect SDK · 25 November 2026**

Cards should specify queries, actions and rendering. Many also own session readiness, cancellation, refusal recovery, navigation and keyboard policy.

**Start with the Solid resource/command bridge, then presentation objects. Migrate the offline kernel in independently tested slices.** 

| Design | First result | Main cost |
|---|---|---|
| Resource/command | An old mesh response cannot overwrite the new actor's data. | Owner cleanup and session ordering |
| Event kernel | Seed + commands + faults reproduce an export and replica at the same cut. | Custody, side records and migration |
| Presentation objects | A merge in a pill, search result or keyboard selection opens the same review. | Shared identity, provenance and focus rules |

## What was measured

Counts use one working-tree snapshot at `2c97f866e9f7fd306b7b3f6729cde4302a2313f8` with concurrent edits. I counted LF bytes, including comments, blanks, markup and literals. Snapshot SHA-256 `38dcdb999fe8675b81ff6f86d3f166b0b18f651e99032ba639d8586728484c98` over web then SDK, sorted relative paths + NUL + file contents.

| `apps/web/src`, disjoint categories | Files | LOC | What lives there |
|---|---:|---:|---|
| `site-home/**` excluding CSS | 48 | 23,669 | Home, public chrome, calculator, docs, illustrations, style string, 33-line route test |
| `site-research/**` excluding CSS | 73 | 11,487 | Research routes, essay/blog content, readers, discovery and calculator |
| `components/**/*.tsx` | 93 | 32,099 | Rooms, editors, dialogs, inspector, diff/stream, login |
| Component models by filename | 23 | 6,029 | 17 `*Models.ts` (5,039 lines), six `*-model.ts` (990). This measures a naming convention. |
| Other `components/**/*.ts` | 25 | 3,889 | Parsers, timeline state, inspector focus, review, row DOM, and layout helpers |
| `state/workspace/**` | 17 | 2,827 | Commands, loaders, subscriptions, navigation, and context types |
| `state/workspace-context.tsx` | 1 | 1,195 | Provider assembly, selectors, session startup, command UI, and value publication |
| Other `state/*.ts` | 4 | 692 | Coordination, slash syntax, spend meter, and document merge |
| `runtime/**` | 19 | 4,872 | Router, frames, entity cells, rings, worker, diff/lexer, search |
| All standalone `.css`, including public site | 10 | 7,987 | Eight HQ/shared sheets (4,360), platform (658), research (2,969) |
| App/main, a11y, font entry, worker entry | 5 | 583 | 405 + 152 + 21 + 5 |
| **All source files** | **318** | **95,329** | **167 TSX + 140 TS + 10 CSS + one MJS** |

`.ts`/`.tsx` alone gives **87,309 in 307 files**, 128 lines below the brief. Both public directories together contribute **38,783 LOC including their own CSS**. Research content alone is 4,741 lines in 30 files. `DocsPage.tsx` and four `docs-*.tsx` modules add 3,543. [App routing](../../sig-v2/apps/web/src/App.tsx)

`styles/theme.css` is 2,866 lines. `site-home/site-styles.ts` adds 1,219 in the public TS row and explains why public buttons counteract global workspace rules. Scope workspace controls before retiring neutralizers. Factor card/row/field recipes in the existing `sig-*` vocabulary. Keep fixed row geometry, focus rings, forced colors and reduced motion in the specialized sheets. [Theme](../../sig-v2/apps/web/src/styles/theme.css) · [Public styles](../../sig-v2/apps/web/src/site-home/site-styles.ts)

| `packages/sdk/src`, disjoint categories | Files | LOC | Counting rule |
|---|---:|---:|---|
| Client surface, method groups and sessions | 15 | 4,672 | `client.ts` + `client/**` |
| Effect services, transport, runtime, offline routes, workflows | 18 | 4,755 | Everything under `effect/**` |
| Demo engine, command decisions, fixtures, seed, demo helpers | 10 | 4,330 | All `demo*` paths + `seed.ts` |
| Normalized projection and derived queries | 8 | 3,927 | `store*.ts`, `readiness.ts`, `narrow.ts`, `slab.ts` |
| Wire types | 7 | 3,104 | `types.ts` and `types/**` |
| Bundle/custody/identity | 3 | 1,515 | `bundle-replay.ts`, `blake3.ts`, `prover.ts` |
| TypeSwarm contracts, handles, environment declarations | 3 | 1,761 | `typeswarm*.ts` |
| Other top-level SDK APIs and exports | 15 | 4,789 | Account security, capabilities, coordination, cuts, packs, programs, SDK index, etc. |
| **Total** | **79** | **28,853** | All TypeScript |

The SDK is 248 lines and one file below the brief. `git show HEAD:packages/sdk/src/demo-engine/mutation-handlers.ts` yields 853 lines. In the working tree its methods had moved into the 862-line `demo-engine.ts`. The 4,330 demo lines include 991 in `seed.ts` (captured bundle **and** revision/diff/blame helpers), 587 of lexical repo analysis in `demo-engine/live-image.ts` and 235 of scope-collision logic also exported to SDK users.

TypeSwarm plus `effect/typeswarm-effect.ts` costs **2,373 LOC**. Keep `worstCase` budget/effect bounds, passed-check receipts, Promise program handles and sandbox declarations. The adapter uses the shared `Swarm.run`. Similarly, five client method groups already define operations once and project them through `ClientKernel` using `PromiseSurface` and `EffectSurface`. Bind typed subsets of `client.eff` at the UI edge. [Workflows](../../sig-v2/packages/sdk/src/effect/typeswarm-effect.ts) · [Method groups](../../sig-v2/packages/sdk/src/client/method-groups.ts)

## Where old code actually costs us

Non-public web TS/TSX has **723 `createSignal` calls in 93 files, 115 `createEffect` in 56, 10 `createResource` in six, 121 `useWorkspaceHQ` in 84**. `WorkspaceHQContextValue` declares **182 top-level members**. Calls to `setBusy/setError/setLoading` total 81/53/11. Eighteen `*Card.tsx` files contain 9,388 lines. Input signals and graph algorithms serve distinct purposes.

A conservative runtime module walk from `main.tsx` (imports/re-exports, lazy literals, two Vite globs, worker URL, `?inline` CSS) accounted for **315/318 files**. The remainder were `routes.test.mjs` and two type-only modules. This cannot prove every branch/export executes. It points the old-code hunt toward *overlapping live implementations*.

| Missing contract | Evidence in current callers |
|---|---|
| Read ownership | `MeshAndAnalyzerCard.tsx:50–70` leaves a Promise live on principal change. `GateCalibratorCard.tsx:61–84` combines keyed interruption with loading callbacks. `MoldableViewRenderer.tsx:150` guards bootstrap with a sequence. |
| Write settlement | `client/core.ts:514` records pending ops and absorbs acks. `control-plane.ts` interprets five refusal tags. Cards still toggle busy/error, announce and refresh. |
| Row subscription | `reactive-store.ts` has per-id cells. `WorkGraphSurface.tsx` reads five whole collections for provenance. Keep whole-graph logic where the answer spans the graph. |
| Noun translation | `PresentationTokens`, `InspectorFocus`, `entity-jump`, `InlineThreadSyntax` and `omnibar.ts` each resolve a different subset. |
| Focus scope | Eight direct `keydown` registrations in seven HQ files, including two in `HeaderOmnibar`. The shell owns a 900 ms `g` chord and F6 zones. |

`WorkspaceHQProvider` owns lifecycle, constructs domains, then republishes their fields. `Pick<WorkspaceHQContextValue,…>` makes extracted action modules depend on the composition root. The cost is dependency direction and coarse selectors. Solid context lookup itself is cheap. [Provider](../../sig-v2/apps/web/src/state/workspace-context.tsx) · [Interface](../../sig-v2/apps/web/src/state/workspace/types.ts)

## Alternative 1 · Let Solid own the observer and Effect own the operation

`SigWorkspaceClient` already owns a forwarding backend and `SigEffectRuntime`. `Op<A>` needs `SigBackendService` and fails with `SigError`. `control.latest` already calls `runLatestTask` with Solid `batch`. The missing contract is **one observable result per mounted reader and one execution identity per submitted write**. [Client kernel](../../sig-v2/packages/sdk/src/client/core.ts) · [Control plane](../../sig-v2/apps/web/src/state/workspace/control-plane.ts)

### Proposed public contract

At a card call site `backend` is the typed `client.eff` façade. Its operations look up the real `SigBackend` service when run.

```ts
import { Clock, Context, Effect, Fiber, FiberMap, Layer, ManagedRuntime } from "effect"
import type { Accessor } from "solid-js"
import type { SigWorkspaceClient } from "@superintelligent/sdk"
import type { SigBackend, SigError } from "@superintelligent/sdk/effect"

type BackendOps = SigWorkspaceClient["eff"]
type Atom<A> = Accessor<A>                         // a synchronous Solid read
type ReadState<A> =
  | { tag: "idle" }
  | { tag: "loading"; previous?: A }
  | { tag: "ready"; value: A }
  | { tag: "failed"; error: SigError; previous?: A }

interface Resource<A> {
  state: Atom<ReadState<A>>
  refresh(): void
}
interface Ticket {
  readonly id: string
  readonly epoch: number                           // bound workspace + actor + auth session
}
type CommandResult<A> =
  | { tag: "done"; value: A }
  | { tag: "refused"; error: SigError }
  | { tag: "uncertain"; id: string; error: SigError }
  | { tag: "unavailable"; reason: string }

interface Overlay<I> {
  stage(input: I, ticket: Ticket): void
  remove(ticket: Ticket): void
}
interface Command<I, A> {
  pending: Atom<boolean>
  result: Atom<CommandResult<A> | undefined>
  submit(input: I): Promise<CommandResult<A>>
}
declare function createSigCommand<I, A>(spec: {
  label: string
  admit(input: I): string | null                  // null when available
  run(backend: BackendOps, input: I, ticket: Ticket): Effect.Effect<A, SigError, SigBackend>
  optimistic?: Overlay<I>
  onDone?(value: A, input: I): void
}): Command<I, A>
```

Use stable scalar keys. `null` disables the read. Prefix keys with session epoch. A mounted reader owns a separate symbol slot so two cards can read the same run independently. Retain previous data only for the same key/epoch. Clear visible data and queued retries immediately on workspace, actor, credentials or mode change.

The Solid side can be this small. `postRead` is the control plane's keyed task mailbox. Passing a slot without work cancels its read. Its scope reports defects to the error boundary.

```ts
import { batch, createEffect, createSignal, onCleanup } from "solid-js"
declare function useReadScope(): { ops: BackendOps; epoch: Accessor<number>
  postRead(slot: symbol, work?: () => Effect.Effect<void, never, UiEnv>): void }

function createSigResource<K extends string, A>(key: Accessor<K | null>,
  read: (backend: BackendOps, key: K) => Effect.Effect<A, SigError, SigBackend>): Resource<A> {
  const scope = useReadScope(), slot = Symbol()
  const [revision, refresh] = createSignal(0)
  const [state, write] = createSignal<ReadState<A>>({ tag: "idle" })
  createEffect(() => {
    revision()
    const epoch = scope.epoch(), k = key()
    let live = true
    onCleanup(() => { live = false; scope.postRead(slot) })
    const publish = (s: ReadState<A>) => Effect.sync(() => {
      if (live && epoch === scope.epoch()) batch(() => write(() => s))
    })
    write(k === null ? { tag: "idle" } : { tag: "loading" })
    if (k !== null) scope.postRead(slot, () => Effect.suspend(() => read(scope.ops, k)).pipe(
      Effect.matchEffect({ onFailure: error => publish({ tag: "failed", error }),
        onSuccess: value => publish({ tag: "ready", value }) })))
  })
  return { state, refresh: () => { refresh(n => n + 1) } }
}
```

### Runtime ownership and cancellation

The key handler holds the dispatcher directly. `SigClock` supplies the same clock used by Effect sleeps and retry schedules.

```ts
class SigClock extends Context.Tag("sig.workspace/Clock")<
  SigClock, Clock.Clock
>() {}
interface Keys { dispatchKey(event: KeyboardEvent): boolean }
class SigKeymap extends Context.Tag("sig.workspace/Keymap")<
  SigKeymap, Keys
>() {}
type UiEnv = SigBackend | SigClock | SigKeymap
type UiRuntime = ManagedRuntime.ManagedRuntime<UiEnv, never>

function makeWorkspaceLayer(tag: Context.Tag<SigBackend, SigBackend>,
  service: SigBackend, clock: Clock.Clock, keys: Keys) {
  return Layer.mergeAll(Layer.succeed(tag, service),
    Layer.succeed(SigClock, clock), Layer.setClock(clock),
    Layer.succeed(SigKeymap, keys))
}

type ForkRead = (slot: symbol, work: Effect.Effect<void, never, UiEnv>) =>
  Fiber.RuntimeFiber<void, never>

function ownReadScope(runtime: UiRuntime, install: (f: ForkRead) => void) {
  return runtime.runFork(Effect.scoped(Effect.gen(function* () {
    const fork = yield* FiberMap.makeRuntime<UiEnv, symbol, never, void>()
    yield* Effect.sync(() => install(fork))
    yield* Effect.never
  })))
}
```

Pass the tag from SDK `effect/backend-tag.ts` and the client's forwarding service. A runtime value import of the full `SigBackend` layer catalog reaches the demo constructor. Check the live chunk graph. Inject a runtime factory at `ClientKernel`'s existing construction point, retain the backend-only SDK default, and expose a narrow runner interface to the kernel. Interrupt the parent read fiber and dispose the managed runtime at workspace teardown. Validate demo import/`ready` before binding an infallible service because `SigBackend.Demo` itself can fail. Reuse layer identities and the SDK's failed-build recovery. [Effect v3 runtime](https://effect.website/docs/v3/runtime) · [Installed FiberMap](../../sig-v2/packages/sdk/node_modules/effect/src/FiberMap.ts)

1. Observe key, epoch and refresh revision under `createEffect(on(...))`. Invalidate the old lease synchronously, set idle/loading, register `onCleanup` in the same computation, and enqueue one latest-only **control task** for the slot.
2. In that task recheck the lease. Cancel even when the replacement key is null. `fork(slot, work)` replaces the previous read. Fold expected failures into values with `Effect.matchEffect`. Both continuations recheck lease/epoch before one Solid `batch`. A superseded interrupt publishes nothing. Defects reach the workspace error boundary and end loading.
3. Cancel only the captured handle on cleanup. The lease covers late transports and stale cleanup. `FiberMap.join` can latch a child failure. Observe individual children. Preserve the public `runLatest` guarantee when old finalizers overlap two replacements.
4. First implement the API on `runLatestTask`, then evolve that runtime to a scoped map. One registry owns each operation. Preserve abort, active-key observers and public Promise behavior. [Cleanup](https://docs.solidjs.com/reference/lifecycle/on-cleanup) · [Interruption tests](../../sig-v2/packages/sdk/test/effect-sdk.test.ts)

Writes are session-owned. Mark a control pending on admission. Two distinct controls get different tickets. Extend `control.command`'s boolean settlement with a discriminated outcome, retaining the old adapter. Route actionable tags through `describeRefusal` for queue-behind-holder, dissent and passkey recovery. Revalidate actor, payload/preimage and readiness on retry. Changed intent needs a fresh ticket.

`recordOptimisticCommand` stores a pending record. For `update_task_state` layer a pending desired state over `taskCell(id)()`, keyed by ticket. `client.dispatch(command,ticket.id)` owns pending-op cleanup and ordered ack absorption. Remove only that overlay on refusal or when committed state is visible so a peer's intervening edit survives. On unknown outcome reconcile by op/entity id before resending. Route POSTs need their own dedup contract. Unmount detaches observation. Approvals and signed results stay authoritative.

### What happens to a real 420-line card

`MeshAndAnalyzerCard.tsx` has 12 signals, three async lifecycles and **296 lines from the JSX return to EOF**. The SDK normalizes fleet status and catches up after analyzer POST. Retain repo preference, command-touched defaults, priority clamping, public-host read gate, custody eligibility and the six-job disclosure.

```ts
import type { EnqueueMeshJobRequest } from "@superintelligent/sdk"

interface MeshSession {
  meshReadKey: Accessor<string | null>
  jobRefusal(input: EnqueueMeshJobRequest): string | null
  analysisRefusal(repoId: string): string | null
}
function meshControls(s: MeshSession, pendingJob: Overlay<EnqueueMeshJobRequest>) {
  const fleet = createSigResource(s.meshReadKey, backend => backend.fetchMeshStatus())
  const enqueue = createSigCommand({
    label: "Enqueue mesh check",
    admit: s.jobRefusal,
    optimistic: pendingJob,
    run: (backend, input, ticket) =>
      backend.enqueueMeshJob({ ...input, job_id: input.job_id ?? ticket.id }),
    onDone: () => fleet.refresh()
  })
  const analyze = createSigCommand({
    label: "Analyze repository",
    admit: s.analysisRefusal,
    run: (backend, repoId: string) => backend.analyzeRepo(repoId, "HEAD")
  })
  return { fleet, enqueue, analyze }
}
```

Refresh calls `fleet.refresh`. Submit snapshots repo/revision/command/priority. Bind analysis results to that target or invalidate them when selection changes. Replace the pending job with the returned server row or keep its overlay until refetch sees the same id. Epoch-check UI callbacks after navigation.

**420 → 110 is a shell estimate.** Allow 22 lines for composition/defaults, 28 for form binding, 20 for resource/action state, and 40 for lists, analyzer results and controls. Reusable accessible fields and receipt/list presentation are prerequisites. Another ~190–235 specialized lines still display worker leases, fact ids, diagnostics and rule chips. True deletion is ~75–120 before shared infrastructure. Count moved markup in the denominator. [Card](../../sig-v2/apps/web/src/components/MeshAndAnalyzerCard.tsx) · [Operations](../../sig-v2/packages/sdk/src/client/review-and-continuity.ts)

### The context after the first migration

`useSession` owns auth/readiness. `useRuns/useTasks` expose `ids`, `cell(id)`, selection and domain operations. `useDiscussion` owns drafts/posting. `useReview` owns custody. `useWorkspaceNavigation` owns room/focus. Bind `const run = runs.cell(id)` once per row, then read `run()` synchronously. The `Atom` type above is the existing Solid accessor. A second reactive cache or `SubscriptionRef` per row would duplicate state.

Migrate one room at a time. Replace reverse `Pick` dependencies with domain interfaces and remove the old fields at their last consumer. Retest invite bootstrap, back/forward, demo activation and actor switching. Count remaining consumers alongside LOC.

## Alternative 2 · One offline decision and projection kernel

`reduceDemoCommand` handles 19 of 24 TS verb tags and refuses unsupported commands by default. `DemoEngine.dispatch` decides, signs, rechecks head, then `BundleEventLog.applyEvent` calls the store fold. Sim already constructs a demo server plus a separate replica. `verifyWorkspaceBundle` already verifies into a projection. The browser fold lives in `store.ts`. `packages/sim/src/fold-bijection.ts` is an independent cross-language oracle. The snapshot has no SDK `fold.ts`.

Drift lives beside that seam. `putView` writes `this.views`. Mesh mutates maps and a counter. `after(post_message)` schedules steer binding. Ratification may trigger checkpoint commands. Export serializes revisions, views, capsules, mesh, grants and ledger rows. Import rebuilds these maps alongside the event fold. Retain `live-image.ts`'s lexical analyzer and `readiness.ts`'s derived queries. [Decider](../../sig-v2/packages/sdk/src/demo-commands.ts) · [Side records](../../sig-v2/packages/sdk/src/demo-engine/seed-fixtures.ts) · [Sim](../../sig-v2/packages/sdk/src/effect/sim-layer.ts)

**Executed probe.** Posting a message in the `ws_aurora` seed advanced head 18 to 19. Send a different body under the same actor/op id → seq 19 with `replayed_idempotent` true and the first body intact. Rust compares `req_blake3` and returns conflict. Next `putView("study-view",…)` leaves head 19 but adds a `workspace_views` record to the export. The 19 events cannot identify which view existed at which cut. [Rust lookup](../../sig-v2/crates/sig-store/src/store/commands.rs) · [Demo dispatch](../../sig-v2/packages/sdk/src/demo-engine.ts)

### A pure decision with a fallible edge

Pass actor, clock instant, ids, read-only projection and CAS inputs explicitly. The pure decision produces candidate events or a typed refusal. Signing uses exact preimages at the edge. Give each follow-on its own stable op id/sequence and return the primary command's ack.

```ts
import type { CommandRequest, WorkspaceEvent, WorkspaceCommand } from "@superintelligent/sdk"
import type { NormalizedWorkspaceStore } from "@superintelligent/sdk"

type Snapshot = {
  readonly wsId: string
  readonly head: number
  thread(id: string): Readonly<import("@superintelligent/sdk").Thread> | undefined
  lastMessageSeq(threadId: string): number
  // Other verb families get narrow readers over the same projection.
}
type Input = Readonly<{ req: CommandRequest; actor: string; atMs: number }>
type Decision =
  | { tag: "refused"; error: SigError }
  | { tag: "accepted"; events: readonly WorkspaceEvent[] }

declare function decide(state: Snapshot, input: Input): Decision
function project(state: NormalizedWorkspaceStore, events: readonly WorkspaceEvent[]): number {
  return state.applyEventsBatch(events)
}

// Representative append after admission, using the committed thread and the allocated envelope.
function appendPost(s: Snapshot, input: Input,
  args: Extract<WorkspaceCommand, { verb: "post_message" }>["args"],
  thread: NonNullable<ReturnType<Snapshot["thread"]>>): WorkspaceEvent {
  const seq = s.head + 1
  return { ws_id: s.wsId, seq, actor_id: input.actor, op_id: input.req.op_id,
    at_ms: input.atMs, effects: [
      { effect: "message_appended", data: { ...args, ws_id: s.wsId,
        msg_seq: s.lastMessageSeq(thread.thread_id) + 1, author_id: input.actor,
        delivery_state: args.kind === "steer" ? "queued_steer" : "durable", created_at_ms: input.atMs } },
      { effect: "thread_upserted", data: { ...thread, updated_seq: seq } }
    ] }
}
```

`project` is `state.applyEventsBatch(events)`. Demo commands follow `decide → seal/validate → commit → project`. Import enters at validation with **recorded events**. Re-deciding history would change its meaning. Commands after import use the same decider. Sim runs it on the authoritative side. Identical envelopes cross the faulty transport to a distinct replica. Server queries see commits, client selectors see delivered state.

Index `(workspace,actor,op_id)` with host-compatible request bytes/digest, including the client ack cache. Identical retry returns the original ack, changed payload conflicts. Enforce actor, lease, receipt sequence, dissent and two-party approval. Prepare CAS/signatures outside the synchronous commit. Recheck epoch/head/key/dedup before append. Re-decide and re-sign on conflict using the original operation identity. Stage the entire batch, records, CAS and indexes before notifying. Keep signing refusal for unavailable imported keys. Schedule steer binding as an explicit causal follow-on and drain it before settled export. Replay its recorded result.

**Why a format decision matters.** `WorkspaceEffect` has no variant for saving a view or enrolling a mesh worker.

- **Compatible slice.** Unify supported verbs and append/replay. Load v1 side tables at their known cut. Mark side-record history unavailable before that baseline. Preserve named-workspace signing, lazy fixture loading, tenant/receipt/fact/CAS/outbox/legacy-tattle validation and failure-atomic import.
- **Full shared fold.** Add typed, versioned record changes to the canonical Rust/TS wire algebra, starting with views and mesh jobs. Fold into named indexes. Large immutable values reference CAS. Validate per collection. Preserve unknown portable records on round-trip, gate older readers and emit new events only *after* the v1 baseline. Never invent historical sequences or signatures for old side tables. Simulated output retains its fixture provenance. Live execution, credentials and human decisions keep their existing authority. [Archive verifier](../../sig-v2/packages/sdk/src/bundle-replay.ts)

Inject virtual time and deterministic ids around the kernel. Today's Sim JSON/raw handlers nest `Effect.runPromise`. Command dispatch forwards a log tail captured before the ack. Overlapping calls can cover the same tail. Route writes can miss that publication path. Subscribe once to commits independently of ack delivery. Carry parent runtime/signal, honor `applyToStore:false`, repair dropped ranges before advancing the contiguous cursor. Coalesce meter display only after replication accounts for the events.

**1,200 handwritten kernel LOC target.** 500 decisions + 160 append/dedup/sealing + 190 record indexes + 150 import/seed adoption + 120 inputs/follow-ons + 80 bindings. The existing verifier, store, query algorithms, fixture data, crypto and transport remain charged to project totals. `4,330 − 1,200 = 3,130` assumes all demo lines are shims. A true −3,000 requires additional route/fixture/projection deletions with parity for resume packs, programs, live image, budget and custody. Moving TS literals to JSON earns zero.

## Alternative 3 · Presentation objects as the unit of interaction

A search result for `m_81` should still be that entry after a worker, palette and inspector have handled it. `OmnibarTarget`, `PresentationTarget`, `InspectorCrumb`, inline specs and selection signals each carry part of the identity. `PresentationPill` already resolves hover/focus and opens the inspector. `InspectorFocus` already bounds trails at eight and collapses cycles. `ContextualViews` runs installed views. Unify the object passed between them. [Pill](../../sig-v2/apps/web/src/components/moldable/PresentationPill.tsx) · [Inspector views](https://book.gtoolkit.com/inspector-views-59974yxnj0txylwrjryp4uc1b)

Pass structured refs across component and worker boundaries. Parse text only where input is text. Use SDK field types, `DefKey` and ranked facts. Validate tenant, id, revision and cut at construction. Labels are presentation, never identity.

```ts
import type { DefKey, Run, Task, Thread, MergeReceipt, Principal,
  TattleRecord, WireFact } from "@superintelligent/sdk"
import type { JSX } from "solid-js"

type FactIdentity<F extends WireFact> = F extends WireFact ? Pick<F, "id" | "rank"> : never
type Payload = {
  run: { id: Run["run_id"] }; task: { id: Task["task_id"] }
  thread: { id: Thread["thread_id"] }; merge: { id: MergeReceipt["entry_id"] }
  principal: { id: Principal["principal_id"] }; tattle: { id: TattleRecord["tattle_id"] }
  fact: FactIdentity<WireFact>
  commit: { repo: string; oid: string }
  symbol: { repo: string; rev: string; key: DefKey }
  file: { repo: string; rev: string; path: string; first: number; last: number }
  repo: { id: string }; doc: { id: string }; world: { repo: string; candidate: string }
}
type Kind = keyof Payload
type Ref<K extends Kind = Kind> = {
  [P in K]: { kind: P; ws: string; at: number | "live" } & Payload[P]
}[K]
type Gate = { ok: true } | { ok: false; reason: string }
type Verb<K extends Kind> = {
  id: string; label: string; available: (ref: Ref<K>) => Gate
} & ({ mode: "local"; perform: (ref: Ref<K>) => void }
   | { mode: "command"; submit: (ref: Ref<K>) => Promise<CommandResult<unknown>> })
type Lens<K extends Kind> = {
  id: string; matches(ref: Ref<K>): boolean; render(ref: Ref<K>): JSX.Element
}
type Presenter<K extends Kind> = {
  preview(ref: Ref<K>): Accessor<string>
  verbs: readonly Verb<K>[]
  lenses: readonly Lens<K>[]
}
type Registry = { [K in Kind]: Presenter<K> }
type Binding = { scope: "workspace" | "room" | "widget" | "modal"; chord: readonly string[]
  commandId: string; allowInEditor: boolean; repeat: boolean }
interface Keymap extends Keys { mount(bindings: readonly Binding[]): () => void }
```

For `Ref<"merge">`, `open` batches entry/run selection and the review room. `inspect` pushes a column in place. `approve` opens the verified-preimage flow for the bound actor/receipt sequence. Recheck availability on invocation and retain `RowActions`' payload confirmation. Workers and installed views return data, never executable handlers. [Palette](../../sig-v2/apps/web/src/state/workspace/omnibar.ts) · [Row actions](../../sig-v2/apps/web/src/components/moldable/RowActions.tsx)

| Noun | Preview and useful lens | Contextual action with a real destination |
|---|---|---|
| RunId | State/model and latest checkpoint, timeline, transcript | Steer a supported live run or cite a selected turn |
| TaskId | Human key, title, state, blockers and claims | Inspect holder or submit a fenced claim |
| ThreadId | Channel/topic, archive flag, timeline at cut | Open discussion at the preserved message/cut |
| MergeEntryId | Candidate and gate state, review, receipt, dissent | Open that exact patchset and human sign-off |
| SymbolKey | Definition at repo/rev, callers, signature drift | Open pinned code or inspect a condition's restarts |
| CommitOid | Unique full OID in repo, changed paths/worlds | Compare with the selected base |
| PrincipalId | Display name/kind, active runs or authored events | Narrow discussion by sender |
| FactId | Rank, issuer/approver, subject, custody/support | Inspect verified support or jump to its subject |
| TattleId | Evidence anchors, confidence, resolution, calibration | Open evidence or invoke the authorized resolution flow |

Ambiguous SHA prefixes or symbols stay inert or offer a bounded chooser. `resolvePresentationToken` currently scans runs/merges for OIDs and runs for touched symbols. Index on structural changes or resolve once in the worker on deliberate focus. One shared hover/menu anchor serves visible rows. Release it on virtual-row reuse. Shift+F10 and focus expose the pointer verbs.

**Citation.** “Copy link” serializes an escaped workspace/ref/revision/cut and round-trips through `InlineThreadSyntax`. “Cite evidence” needs an immutable capsule or stored pack. `CiteTurn` requests a pack, verifies id/digest, workspace, slice and capsule, then inserts `[WS-XRAY-<pack_id>]` into the captured editor, discussion or clipboard. Revalidate actor and destination after awaiting. A tattle may offer evidence turns to choose from. A task without evidence offers its link and a reason the pack verb is unavailable. [CiteTurn](../../sig-v2/apps/web/src/components/CiteTurn.tsx) · [Parser](../../sig-v2/apps/web/src/components/InlineThreadSyntax.ts)

**Keyboard.** Install one workspace listener and order mounted scopes dialog → focused widget → room → workspace. The first eligible binding consumes once. Modal scopes block background mutations, including on unbound keys. Respect composition, native editors, OS shortcuts, repeat policy and `defaultPrevented`. Expire `g` after 900 ms, blur or scope/actor change. `g m` opens Reviews, `j` moves inside the review list, and a draft retains typing. One command label/availability powers palette, help and menus. Preserve F6 zone cycling and native focus handling. [Shell](../../sig-v2/apps/web/src/components/WorkspaceShell.tsx)

Reuse Miller trail, contextual views and focus return. Evaluate existing activation tags with the precise subject id, repo/rev and cut. Replace ordinary navigation callbacks such as `TerritoryCodeMap.onSelectRun/onSelectFile`, retaining specialized passkey, conflict and draft editors. Deletion estimates cover their surrounding glue.

## 480 Hz audit · what can run during a frame

At 480 Hz the display interval is **2.083 ms** and the application JS budget is **≤0.35 ms**. The snapshot already has a 0.35 ms scheduler, reused chunk/FIFO, visibility fallback, `runCell`, `createSelector`, `laneOffsets`, populated-worker bootstrap and a Sim timer heap. The UX blueprint's Miller trail, contextual views and typed pills are also deployed in source. Build on these owners. [Performance study](../2026-11-25-480hz-ui-diff-and-effect-pitfalls-study.md) · [UX blueprint](../2026-11-25-powerful-ux-and-meat-on-bones-blueprint.md)

| Alternative | Last operation allowed on hot path | First work across the boundary | How to falsify the boundary |
|---|---|---|---|
| 1 · Resource | Indexed cell read or bounded slot invalidation in a Solid flush | A later task drains the dirty slots and starts/interrupts fibers | Run a terminal transition and an actor switch while a read is outstanding. Record every control-runner entry and assert zero inside frame/scroll/stream callbacks, including nested Solid observers. |
| 2 · Kernel | Consume a bounded slice of already ordered render deltas and set keyed cells once per changed entity | Admit command, sign, verify/import, repair gaps, fold long histories, serialize worker data on control task/worker | Replay a large signed bundle during continuous output and measure foreground JS and queue lag. Count log gaps, duplicate acks, final byte offset and matched replica head. |
| 3 · Presentation | Read an already resolved visible label and draw a pooled row. A pointer move can update a bounded hit target. | Resolve ambiguous ids, open a lens, fetch a preview, create a pack, execute a command on deliberate focus/activation | Scroll a 20k-line diff past 1k token-shaped strings. Assert zero lookups/requests/fibers per newly exposed glyph, bounded DOM, and exactly one preview request for settled focus. |

The hot chain is `live-session → enqueueDelta → runSlice → applyEventsBatch → reactive-store → EntityCellTable → row`. Terminal output follows `openRunLiveStream → StreamFrameBatcher → requestJob → ring/visible rows`. Diff scroll moves a fixed-height viewport. Keep Effect, schema decoding, large diff/lex/token work and per-row subscriptions to asynchronous services off those stacks.

`run-turn-loader` observes `selectedRun()?.updated_seq`. Leading-edge `createThrottle.request` can call `control.latest` inside a Solid flush. Store listeners waiting on lease release can also resume work. An empty Effect import graph at `frame-scheduler.ts` is insufficient. Mark dirty synchronously and cross a coalesced **task boundary** before forking, interrupting or resuming. Throttle turn refreshes outside the slice. Inline `offloaded.read` can synchronously compute a stale report. Precompute or bound it. Long control tasks still compete for the next vblank.

**Measured baseline.** The TypeScript sketches passed strict no-emit checking against the captured SDK, Effect 3.22.5 and Solid 1.9.20. Eight existing scheduler/budget tests passed in the isolated tree. The worker-mode rerun took **0.015 / 0.039 / 0.060 / 0.191 ms** p50/p95/p99/max, 2,800 flush slices, 500 runs, 200 threads, 10k messages. Node used browser Solid and a structured-clone worker double. DOM/layout and physical presentation were outside the measurement. The scheduler may enlarge batches above 512 ordered events and cannot preempt one expensive frame job. For a hard cap, slice these jobs, preserve order, bound queue age with upstream flow control and report misses. [Scheduler](../../sig-v2/apps/web/src/runtime/frame-scheduler.ts) · [Budget fixture](../../sig-v2/apps/web/test/unit/sub1ms-frame-budget.test.ts)

Release evidence needs Chromium/WebKit traces on specified hardware with both themes, actual terminal/diff scrolling and worker on/off. Measure rAF plus pre-paint microtasks, layout/GC, missed presentations, queue age, command latency and final convergence. Report max and count over 350 µs alongside percentiles. Instrument runner entry inside nested callbacks. Zero entries is a separately testable architectural invariant. Hardware/browser performance of the proposals remains unmeasured.

## In-place sequence and deletion ledger

W = `apps/web/src`, S = `packages/sdk/src`. Estimates charge replacement production code and exclude added tests. A move earns zero credit. Delete each old path only as its last consumer migrates.

| Stage | Change in the canonical owners | Estimated net LOC | Narrow refutation before continuing |
|---|---|---:|---|
| A · Bridge pilot | W `state/workspace/control-plane.ts`, `components/MeshAndAnalyzerCard.tsx`, `components/GateCalibratorCard.tsx`, S `effect/workspace-runtime.ts`, `client/core.ts` | **+80 to +220** | Two mounted readers of one key, late completion after logout, interruptible fetch, slow finalizer, held write after unmount. Preserve diagnostic rows and both themes. |
| B · Domain uptake | W `state/workspace-context.tsx`, `state/workspace/types.ts`, `state/workspace/{run-turn-loader,task-actions,program-actions}.ts`, `components/{MoldableViewRenderer,ProgramsStudioCard,SettingsIntegrationsCard}.tsx`, `components/inspector/ContextualViews.tsx` and remaining repeated loaders | **−900 to −1,650** | Remove each old field with its last import. Test current-principal switch, invite bootstrap, optimistic rollback over peer edit and queued refusal recovery. |
| C · Presentations | W `components/moldable/{PresentationTokens.ts,PresentationPill.tsx,RowActions.tsx}`, `components/inspector/InspectorFocus.ts`, `state/workspace/{entity-jump,omnibar}.ts`, `runtime/omnibar-catalog.ts`, `components/{WorkspaceShell,HeaderOmnibar,CiteTurn}.tsx` | **−300 to −700** | Same merge from palette and pill opens same entry, ambiguous OID stays unresolved, nested dialog consumes Escape once, a stale pack never enters another draft. |
| D · Kernel | S `demo-commands.ts`, `demo-engine.ts`, `demo-engine/{query-handlers,seed-fixtures}.ts`, `bundle-replay.ts`, `effect/{demo-service,demo-layer,sim-layer}.ts` | **−300 to −650** | Changed payload under same id conflicts. Import failure leaves old state usable. Timeout after commit yields one event. Same seed/tape yields byte-equal events. |
| E · Side records and routes | S `types/core.ts`, `store.ts`, `seed.ts`, `effect/{demo-routes,domain-programs-and-admin,domain-repos-and-runs}.ts`, `crates/sig-proto/src/events.rs` and `crates/sig-store/src/portability.rs` charged here | **−450 to −1,050** | Import v1, edit, export, reopen. Compare query results, ordered events, CAS, custody, views, grants and ledger. A Sim replica disconnected during a route mutation must converge. |
| F · Shared presentation CSS | W `styles/{theme,workspace-triage,review-tools}.css`, `site-home/site-styles.ts`, repeated card markup only where recipes match | **−120 to −320** | Render real rooms/public chrome, keyboard focus and both theme axe checks. Fixed row sizes and stream/diff allocation stay stable. |

**The six stages would remove 1,850–4,290 production LOC**, counting each once. The kernel contributes −750 to −1,700. Its −3,000 stretch needs 1,300 further proven redundant lines beyond the best ordinary case. Compare retired route families against live responses/refusals, signed fixtures and fault tapes. Preserve old public methods, links and archives.

Use `packages/sdk/test/{effect-sdk,client-effect-unification,bundle-replay}.test.ts`, `packages/sim/test/fold-bijection.test.ts` and `apps/web/test/unit/{control-plane,moldable-inspector-and-dag,sub1ms-frame-budget}.test.ts`. Verify room behavior in `apps/web/test/e2e/{protocol-refusal,cite-turn,loom-a11y-perf,work-graph}.spec.ts`. Start with A and validate the merge translator in C. The demonstrated historical-view gap is the reason to fund E.

**Concurrent changes.** During the study the live tree gained `createInspectorFocus(setInspectorOpen)`, world/tattle crumbs, and omnibar merge dispatch through `jumpToEntityToken('merge:' + target.entryId)`. TypeSwarm gained `packages/sdk/src/typeswarm-host.ts`. The counts, probes and LOC ranges above use the fixed snapshot. Credit those changes in stage C. Test target parity first, then unify remaining verbs, key scopes and evidence citation. An inspector-provider extraction is already in place.
