# sig-v2 @ 85fe985a: productability, demo and next-wave audit

**Verdict:** the ledger, merge and receipt core is real, but nothing captures a real agent's turns, spend or context without the agent doing the bookkeeping itself. The two headline demos therefore run on fixtures (co-steering) or sit disabled in the sandbox (Prove-It). ( ㆆ_ㆆ)

This is from reading the code, not running it. I did not open `seed.ts`, the `site-home/home/*` hero sections, the bodies of `InlineThreadObjects.tsx`, or the keygate card internals, so claims about those are limited to their wiring.

## 1. The 10-minute rejection test

**Headwind**

- **43 top-level subcommands, no `go`.** `SubCmd` runs from `crates/sig-cli/src/main.rs:40` to `:481`. The happy path is `init` → `repo-add`/`repo-import` → `wrap` → `handoff` → `merge-enqueue` → `approve` → `merge-train`; `merge-enqueue` alone has 11 flags (`main.rs:332-363`).
- **`sig init` defaults are personal.** `--owner ember`, `--slug aurora` (`main.rs:45-50`).
- **README has no quickstart.** The only commands in it are `pnpm`/`cargo` (`README.md:14-28`).
- **Hooks are hand-installed.** The attach snippets emit only the MCP command plus `sig wrap --worktree . -- claude` (`packages/sdk/src/mcp-config.ts:195,205`); the hook JSON lives only in docs prose (`docs-content.tsx:214-218`).
- **Every tool boundary pays an HTTP poll.** `sig hook` polls the inbox on PreToolUse, PostToolUse and UserPromptSubmit (`hooks.rs:70-76`) with a 1,500 ms deadline (`hooks.rs:13`). `agents.md:19` says 150 ms and `FactoryStory.tsx:108` says "<3ms".
- **Two MCP vocabularies.** `sig_inbox_poll` (`crates/sig-proto/src/mcp.rs:154`) and `sig_poll_inbox` (`:261`) sit in the same file.
- **Mesh worker cold-clones.** `clone --bare --no-hardlinks` over HTTP per job (`worker.rs:631-640`). `sig wrap --worktree` is fine: it uses `--bare --shared` (`wrap.rs:86-96`).

**Shallow or theater**

- **`sig wrap` is a byte pipe.** It registers `HarnessKind::Custom`, `model_id: None`, `thread_id: None` (`wrap.rs:630-640`) and finishes with `spent_nd: NanoUsd::ZERO` and empty `touched_symbols` (`wrap.rs:911-914`). It sets three `SIG_*` env vars and never points the child at the gateway (`wrap.rs:732-734`), so a wrapped Claude run shows $0. The only place `ANTHROPIC_BASE_URL` is injected is the sandbox (`sig-exec/src/sandbox.rs:770`).
- **`sig watch` does not watch.** It is `import_session(..., true)`: one read, upload, exit (`main.rs:1644-1662`, `session.rs:112-238`).
- **`sig stream` is read-only**, with a six-condition flag check to choose an output shape (`main.rs:1704`).
- **TurnCapsules are never auto-captured.** The only writers are `POST /capsules` and `sig_report_checkpoint` (`stream_api.rs:1379`, `mcp_http.rs:2359`). The model must paste its own `context_messages` (`mcp_http.rs:2288-2300`); otherwise the capsule is the previous prefix plus steer bodies (`mcp_http.rs:2324-2354`). Turns are already parsed from the stream on demand (`stream_api.rs:847`); nothing connects that to capsules. The UI empty state tells the user to call the API (`TurnTimeTravelPanel.tsx:282-284`).
- **Counterfactual fork forks a ledger row.** It registers a run, copies capsules and posts a steer to a run with no process (`stream_api.rs:1663-1794`); nothing executes.
- **`@superintelligent/prover` is unused by the web app.** `SigClient.prove()` exists (`client.ts:1646`) with zero callers under `apps/web/src`. `ProveItStudioCard` redeclares the wire types (`:4-71`) and uses raw `fetch` (`:141,286`), so the receipt signature is printed truncated (`:538-539`) and never verified, though `verifyProofReceiptSignature` exists (`kernel-checker.ts:156`).
- **CoW flag misreports on Linux.** `cp --reflink=auto` success sets `cow_reflink_used: true` even when it fell back to a full copy (`sandbox.rs:293-306`). No read-set tracing exists anywhere in `crates/`.
- **Wired, credit due:** `InlineThreadObjects` (`ThreadsSpecsSurface.tsx:21,987`) and `BriefingDigestCard` with real approve/steer actions (`BriefingDigestCard.tsx:67-108`).

## 2. Major-demo tear-down

**(A) Co-steering**

- **Seven nav items whose labels do not match their pages.**

  | Nav label (`WorkspaceShell.tsx:289-307`) | Page title |
  |---|---|
  | Overview | "Inbox & Pulse" (`InboxSurface.tsx:154`) |
  | Agents | "Agent Runs & Software Loom" (`SwimlaneLoomSurface.tsx:569`) |
  | Discussions | "Discussions & Specs" → "Streams & Topics" → "Living Specs & Plans" (`ThreadsSpecsSurface.tsx:665,674,992`), and "Common Ground" from the inbox (`InboxSurface.tsx:456`) |
  | Merges | "Speculative Merge Train" (`MergeTrainSurface.tsx:192`) |

- **The Lab badge is a constant.** `'3'`/`'8'` renders as a notification count (`WorkspaceShell.tsx:307`).
- **Studio cards leak onto every surface.**
  - `MultiverseWitnessCard`: default-open on Agents (`SwimlaneLoomSurface.tsx:882`) and Merges (`MergeTrainSurface.tsx:254-261`), and in Lab.
  - `MultiModelCampaignCard`: Inbox `:480`, Agents `:880`, Lab.
  - `ProgramsStudioCard`: Inbox `:498`, Agents `:904`, Lab.
- **The steer payoff is a canned string.** The fixture "acknowledges" 110 ms later with "Demo Sandbox: fixture run … acknowledged the steer" (`demo-engine.ts:1968-1980`); no diff changes.
- **Every demo run has the same three capsules.** One template (`demo-engine.ts:3585-3668`), with `integrity_verified: true` hardcoded (`:3705`).
- **Time-travel is not in the tour.** The four acts are Steer, Connect, Ship, Prove (`GuidedTour.tsx:14-51`). The panel sits below the full turn list (`SwimlaneLoomSurface.tsx:853-873`).
- **Two scrubbers on one page**: the `role="slider"` div (`:817-850`) and the capsule range input (`TurnTimeTravelPanel.tsx:323`).
- **Jargon on first paint.**
  - Merges subtitle: "[a] Approve (Decided, approver != requester) → ready_to_land" (`MergeTrainSurface.tsx:194`).
  - "Active Scope Collisions (GET /collisions)" (`:111`).
  - "CAS O(1) prefix dedup · counterfactual /fork" (`TurnTimeTravelPanel.tsx:251`).
  - "⚠ HEADS UP: N active cone overlap(s)" (`WorkspaceShell.tsx:72`).
- **Smaller bugs.** `theme-toggle` and `verbosity-toggle` testids are duplicated (`HeaderOmnibar.tsx:239-242` and `:623-627`). The footer and header both cycle the rail (`WorkspaceShell.tsx:625-633`). The empty state says "Launch the 4-agent sprint… or `sig mcp`" as plain text with no button (`SwimlaneLoomSurface.tsx:652`).

**(B) Prove-It**

- **Tour Act 4 is a dead click in the sandbox.** The card disables itself in demo mode (`ProveItStudioCard.tsx:216-218`), and `stepDone` can never be true for step 3 (`GuidedTour.tsx:73-78`).
- **It is the 7th nav item, stacked above seven other studios.** The default lab tab is "All Studios" (`SystemLabSurface.tsx:37,85-115`).
- **Title and button read like internals.** "Formal Prove-It Studio · Live Z3 QF_LIA & UTF-8 Product DFA · GET/POST /v1/w/:ws/prove" (`:333-335`); the button is literally `[Run Verifier & Sign Receipt]` (`:482`).
- **The counterexample is a JSON dump.** `JSON.stringify(z3_valuation)` and `JSON.stringify(ops)` (`:554-556`). The best line, the real Rust kernel's outcome, is the last `<dd>` (`:560`).
- **No repair step.** A refusal ends the flow; any select change wipes the receipt (`:229-243`), so gold and broken runs cannot be compared.
- **`/prover` tells a different story.** It sells LemmaScript and Dafny and says "in development" (`ProverPage.tsx:26-62,112-118`), with a hardcoded "119 verification tasks, 0 errors, 14,496 operations" (`:159`), while the live Z3 studio is unmentioned.

## 3. Wave N+1: six builds

| # | Build | Cone | Bar |
|---|---|---|---|
| 1 | **Capsule auto-capture.** Make `sig watch` tail the harness JSONL and emit one capsule per turn through the existing recorder (`stream_api.rs:1103`); `sig wrap` locates the session file and does this by default. | `sig-cli/session.rs`, new `sig-cv/capsule_ingest.rs` | Both |
| 2 | **Observation masking.** A pure function next to `distill_session` (`distill.rs:110`): keep role-typed blocks, replace tool outputs older than a window with one-line `cas:<blake3>` pointers, prefix byte-stable. Reuse `superseded_read_turns` (`turns.rs:80`). Tooth: prefix hash unchanged across turns. | new `sig-cv/mask.rs` | Longevity |
| 3 | **Speculative overlay with read-set validation.** `clone_dir_cow` (`sandbox.rs:238`) plus a `(path, blake3)` read set recorded at run time, re-hashed against the target tree at accept; mismatch means re-run. Fix the `:305` flag while there. | new `sig-exec/spec_overlay.rs` | Longevity |
| 4 | **`sig go "<task>"`.** One command: infer the repo from cwd, register it if absent, wrap the harness, enqueue the merge on exit 0. Also `sig init --hooks` writes the harness config, with one batched poll per turn instead of three. | new `sig-cli/go.rs`, `hooks.rs` | Longevity |
| 5 | **Co-steering story.** One Run page: turn list left, capsule scrub and fork right, steer box pinned. Demo fixture gets per-run capsules and a fork that produces a different diff. Add a tour act for it; remove studios from Inbox, Agents and Merges. | `SwimlaneLoomSurface`, `TurnTimeTravelPanel`, `GuidedTour`, a demo-engine capsule module | Demo |
| 6 | **Prove-It repair loop.** Three panes: contract, counterexample rendered as a stepped trace with weakened versus real Rust side by side, then "apply fix" re-running gold with the receipt verified in-browser via `checkKernelObligation`. Record real receipts as the sandbox fixture. Give it its own nav entry. | `ProveItStudioCard`, `packages/prover`, `client.ts:1646` | Demo |

Build 5 depends on build 1's capsule shape staying as is; the others are disjoint.

## 4. Delete or simplify now

- **Studio mounts outside Lab**: `InboxSurface.tsx:479-504`, `SwimlaneLoomSurface.tsx:879-907`, `MergeTrainSurface.tsx:253-264`.
- **"All Studios" default** (`SystemLabSurface.tsx:37`): open on Prove-It; move campaigns, mesh, multiverse and gates behind an operator toggle.
- **One name per surface**: pick Inbox, Runs, Threads, Merges and rename the titles and files to match.
- **One scrubber**: drop the custom slider (`SwimlaneLoomSurface.tsx:817-850`).
- **CLI**: fold `watch` into `import-session --follow`; hide `sim`, `witness`, `audition`, `calibrate-gate`, `campaign`, `program`, `analyze` and `worker` under `sig lab`.
- **One MCP tool list**: delete the `sig_inbox_poll` variant (`sig-proto/src/mcp.rs:154`).
- **`SIG_STEER_FILE` and the 200 ms poller** (`wrap.rs:644-698`): no harness reads the file; only an e2e shell script does (`e2e_public_host_worker_and_cli_lifecycle.rs:258`).
- **Endpoint paths and hash jargon in headings**, the hardcoded lab badge, and the duplicate theme/verbosity buttons.
- **`/prover` page**: rewrite around the live studio or remove it until build 6 lands.
