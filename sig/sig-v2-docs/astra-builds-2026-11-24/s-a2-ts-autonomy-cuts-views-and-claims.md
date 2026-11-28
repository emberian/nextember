# TypeScript orchestration, workspace cuts, views and claim queues

Local commit `3027a74` is unsigned under the autonomous-work signing policy.

## Using cuts and views

`sig cut 42` opens a workspace cut. `sig cut 42 --thread-id th_design` scopes it to one thread. Pass the returned `cut_uri` to `sig cut` to reopen that topic at its original sequence. A URI belongs to the workspace selected by the active credentials. If two visible topics encode to the same URI, supply the thread ID.

`sig view ls` lists the visible views. `sig view eval scope-drift-audit --repo repo_main` evaluates an installed view. `sig view eval --file counts.ts --input '{"title":"Runs"}'` evaluates a local source file against the caller’s projected mirrors. `sig view put counts counts.ts --promote-repo-id repo_main` commits a view to the default branch. Evaluation returns the spec and timing in microseconds.

Both MCP transports advertise `sig_cut_get` and `sig_view_eval`. A cut accepts `{"seq":42,"thread_id":"th_design"}` or `{"uri":"sig://workspace/channel/topic@42"}`. A view accepts an installed slug or inline `source_ts`, with optional input and repository scope. Both tools share the authenticated HTTP implementation.

## Running programs

The program runtime journals `pollSteers`, `upsertTask`, `claimScope` and `completePrompt` by step key. `spawnAgent` can bind its run to a task and thread. A resumed program reads completed outputs from the journal. For a pending mutation, the host looks up a committed effect receipt. A provider call with an unknown billing outcome requires reconciliation before it can be dispatched again.

The campaign route selects the enabled `adversarial-sendback-campaign` program at launch. The TypeScript owns builder/reviewer ordering, retries, steer uptake, round receipts and the decision to request enqueue. The host owns checkouts, model execution, spend, verification and admission to the merge queue. The existing campaign record remains the HTTP progress projection. A committed enqueue survives restart. Interruption before enqueue ends the campaign and cancels its task.

A direct Navi question and a committed mention use `navi-steward` with the request principal’s visible context. One `completePrompt` call issues one provider turn and reserves workspace and Keygate spend before dispatch. The provider implementation currently supports the Navi Z.ai model. The HTTP reply retains its citations, usage and cost fields.

The development sprint runs an embedded `demo-sprint.ts`. Its private host provides the scripted harnesses, real checkouts and approvals used by the fixture. Each attempt has its own journal. Retrying an unfinished sprint starts a new attempt.

## Git source ownership

A repository-backed program or view reports `git_source` with `repo_id`, repository-relative `path`, and full `blob_oid`. Reads resolve the current default-branch source. An unmerged proposal branch has no effect on the installed version. For programs, explicit sync records the administrator’s enablement decision. Discovered programs start disabled. For a promoted view, subsequent edits must go through Git or another explicit promotion. SQLite retains installation metadata and execution history.

## Responding to a scope refusal

An overlap returns `scope_conflict`, a queue message ID and `disjoint_remainder_globs`. The refusal posts a structured entry to the repository topic in `#claims` and moves the blocked run to `waiting_input` in the same transaction. When there is a useful disjoint remainder, request that scope with the same run ID to continue working. A fencing token is issued only for the granted lease.

Release targets the first eligible waiter with a durable inbox message. The message invites the run to retry. Acquisition checks the current claim table again, since another writer may already have acquired some of the paths. The HTTP and MCP acquisition paths both reap stale leases.

## Verification

- On the build host, the two-round campaign passed with exact four-turn usage accounting, reviewer send-back, midflight steer uptake, reviewer retry, budget cutoff, signed custody, approval and landing. Tests used deterministic provider fixtures.
- All four programs E2Es passed, including replay of committed task and claim effects and default-branch replacement and removal of installed sources. Focused runtime checks covered journal replay without rebilling, built-in program compilation and read-only views.
- Both hosted MCP E2Es passed. The CLI and hosted MCP returned identical cuts and view specs. The sample count view reported 931 µs of evaluation on the final run. This measurement excludes transport time and covers one workload. The stdio MCP handoff, CLI help, tool registry, historical visibility, and move/fork/graft checks also passed.
- Queue tests covered refusal, the disjoint remainder, wake-up on release, and dead-lease reaping. Sprint checks covered physical checkouts, rollback and retry. Navi checks exercised grounding, metering, concurrent enrollment, redaction and provider refusal.
- Locally, the SDK build, workspace typecheck and all 119 unit tests passed. The dedicated 3.3 GB remote build directory was removed after verification.

The TypeScript programs own the orchestration decisions. Rust still provides execution, custody, metering, receipts and route-specific recovery. An interrupted campaign resumes from a confirmed enqueue as ready for approval. Automatic continuation of a campaign interrupted before enqueue remains unsupported.
