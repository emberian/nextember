# Common Ground: port from v1 to sig-v2 (Alif ruling, 2026-11-23)

Alif's decision was "Port it into v2". The v1 Common Ground work stops here. sig-v2 takes over the design, the tests and the lessons. The v1 code stays on `build/hot` until Ember's landmine cut removes the Atlas surfaces, and every v1 branch is kept as history.

## What Common Ground is
Governed deliberation. A proposal goes through these steps:
1. Evidence and dissent, each attributed to a person or agent.
2. A decision by an authenticated human. That person must not be the requester, and the decision is bound to the exact revision and plan base.
3. Uptake: which workers adopted the approved revision, which kept going, and which paused. This is proven by worker checkpoints, not by delivery or acknowledgement.

The load-bearing constraint is "Amplify, not automate". The AI never decides for the group. It mediates and surfaces positions. The design comes from the Habermas Machine (Tessler et al., *Science* 386, 2024).

## Sources (on the desktop, C:/Github/superintelligent.group)
- Spec package: `docs/specs/common-ground/` (SPEC, HUMAN-ARCHITECTURE, GOVERNANCE, IN-PERSON, THREATS, EVALUATION, RFC, WORKED-EXAMPLE, ROADMAP M0–M5, PRIOR-ART, CROSS-CULTURAL, DEFERRED-PLANS, FUTURE-WORK, AGENTS).
- Plan: `docs/plans/COORD-01-common-ground.md`.
- Already landed on `build/hot` (v1 reference implementation):
  - UI: `src/features/projects/components/{SteeringDialog,AtlasSteering*,atlasSteeringModel}.ts(x)` and `src/features/projects/components/collective/CollectiveRehearsal*`.
  - Schema: `supabase/migrations/pending/project-co-steering.sql`. It holds the plan tables, the named-reviewer RPC and the exact-plan grants.
  - Tests: `AtlasSteering.test.tsx`, `CollectiveRehearsal.test.tsx` and `collectiveRehearsalModel.test.ts`, plus 2 SQL tests from SUP-3377.
- Not landed. These are closed PRs whose branches are kept on origin:
  - **#3384 / SUP-3377**, branch `wt/SUP-3377-live-co-steering` @ `86a788bb6`. Authenticated co-steering approval and rollout-evidence projection, 69 files. The tests are in that diff.
  - **#3383 / SUP-3378**, branch `wt/SUP-3378-worker-evidence` @ `f3c2507db`. Binds worker checkpoints to an approved plan revision. It includes `sig pod status --run-id … --json` → `outcome.observed_plan_input`, which recomputes the intent and outcome digests and refuses mismatched base, input or lease. 82 focused tests.
- Today's v1 primitives in workspace chat (`build/hot`), which you can mirror:
  - `7fe88a8a1`: inline approve/block reasons on proposed actions.
  - `wt/durable-votes` (in flight): votes persist in `workspace_action_votes`; an active block gates Apply; an owner override requires a reason; the proposer's approval doesn't count.

## Mapping to sig-v2 primitives
| Common Ground concept | sig-v2 home |
|---|---|
| Approver ≠ requester, exact-revision decision | `sig-ledger` two-party `ReleaseGate` (`approver != requester`) |
| Evidence ranks (claim vs measured vs decided) | `FactId<Attested \| Observed \| Decided>` in `sig-proto` |
| Dissent and block reasons, durable votes | `WorkspaceCommand → WorkspaceEvent(seq)` in `sig-store`; render Verified Facts above Agent Summary |
| Worker uptake of an approved plan | `sig-exec` supervisor measurements (Observed rank). Only ManagedSandbox earns Observed directly. |
| Plan base binding | `sig-vcs` checkpoints (`IsolatedWorktreeExact`) |

## Acceptance bar for v2, carried over from SUP-3377
At least one real decision with:
- an authenticated named reviewer who is not the proposer;
- the decision bound to an exact base;
- dissent recorded with reasons;
- at least two worker checkpoints proving which revision each worker ran.

Simulated actors don't satisfy it. Negative witnesses: mismatched base, input digest, project or lease must each be refused.

## Lessons from v1, so they don't repeat
- v1 votes were a realtime broadcast held in React state: they vanished on reload and gated nothing. Make votes durable and authoritative from day one.
- v1 Atlas was a simulation that looked like the real thing. Keep any rehearsal mode clearly labelled and separate from the authority path.
- The v1 proof gates (signed reuse, exact-head local proof) made this feature slow to land: 12+ commits per PR. Ship the authority path small, with one behavioural test per invariant.
