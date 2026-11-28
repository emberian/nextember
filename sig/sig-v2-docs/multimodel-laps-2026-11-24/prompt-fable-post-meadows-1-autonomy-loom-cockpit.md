# Fable Deep Architectural & Adversarial Audit — Lap 1: Reflective `.ts` Autonomy, Moldable Views, Zulip MVCC Loom & Sensemaking Cockpit

You are auditing the unified `sig-v2` post-Meadows codebase in `/Users/ember/sig/v2-pool/slot-3` (branch `audit/fable-post-meadows-unified`, which combines `main @ 7cab6a9` + `B1–B6` + `M1–M3`).

Read the **actual primary source files** directly using `Read`, `Grep`, and `Glob` — never guess from filenames or module comments. Cite exact `path:line` numbers for every finding.

## Context & Engineering Philosophy
- We are building `sig-v2` (multiplayer trajectory, scope, and custody control for mixed human + BYO-harness software teams) for **long-horizon architectural durability and constructive interference**, NOT brittle demo-script theater or bureaucratic governance headwind.
- Core laws from our empirical literature & systems work:
  1. **Tailwind over Headwind**: Agents waste 70% of walltime when forced through chat relays or bureaucratic rituals; silent append-only stigmergy (`seq`, `#channel > topic`, `FACT`/`FAIL` nogoods, `0`-byte-on-pass guards) wins.
  2. **Reflective TypeScript Over Fixed-Function Rust**: Capabilities, custody, sandboxes, and cryptographic floors belong in Rust; orchestration topologies, triage triggers, custom policies, and task-specific analytical views belong in capability-jailed TypeScript (`crates/sig-programs` + `.sig/programs/*.ts` + `.sig/views/*.ts`).
  3. **No "Naming-is-Faking" or Unwired Organs**: If a component exists on disk (`TerritoryCodeMap.tsx`, `live_touch.rs`, `MoldableViewRenderer.tsx`, `journal.rs` `S-Commit`, `CodeAnchors`) but isn't wired end-to-end into the real user/agent loop, call it out ruthlessly.

## Primary Modules in Your Cone (Inspect Directly in `/Users/ember/sig/v2-pool/slot-3`)
1. **Reflective `.ts` Autonomy & Newspeak Mirror / Moldable Views (`B1` + `M2`)**:
   - `crates/sig-programs/src/{lib,compiler,runtime,host,journal,mirrors,view_spec,stdlib}.rs`
   - `crates/sigd/src/{programs_api,views_api,mcp_http}.rs`
   - `crates/sig-cli/src/{programs_cmd,mcp}.rs`
   - `apps/web/src/components/{ProgramsStudioCard,MoldableViewRenderer}.tsx`
2. **Zulip `#channel > topic` MVCC Code Loom, 6-Stage `CodeAnchors` & `@seq` Cuts (`B2`)**:
   - `crates/sig-vcs/src/anchor.rs`
   - `crates/sigd/src/discussions_api.rs`
   - `apps/web/src/components/{ThreadsSpecsSurface,CutScrubberBar,InlineThreadObjects}.tsx`
3. **Joint-Cognitive Sensemaking Cockpit & BYO CLI Loop (`M3` + `W1/W3/W5`)**:
   - `crates/sig-cli/src/{live_touch,hooks,session,go,wrap,guard_cmd}.rs`
   - `crates/sigd/src/stream_api.rs`
   - `apps/web/src/components/{TerritoryCodeMap,SpeedBugStrip,SwimlaneLoomSurface,TurnTimeTravelPanel,WorkspaceShell,InboxSurface}.tsx`

## Specific Questions to Answer With `file:line` Precision

1. **Unwired Seams & "Almost-Connected" Bricks (Check Every Joint!)**:
   - Are `TerritoryCodeMap.tsx` and `SpeedBugStrip.tsx` actually mounted in `SwimlaneLoomSurface.tsx` / `MergeTrainSurface.tsx`, and is `live_touch.rs` actually wired into `hooks.rs` and `session.rs` so real `sig go` / `sig wrap` / `sig hook` runs light up the 2D territory map live?
   - Does `MoldableViewRenderer.tsx` + `views_api.rs` (`POST /views/eval`, `.sig/views/*.ts`) genuinely execute `<50ms` capability-confined QuickJS views over live workspace state (safe on `SIG_PUBLIC_HOST=1`), or are there capability leaks in `mirrors.rs`, `Promise.all` budget/hang bugs in `runtime.rs`, or SQLite-vs-Git fork drift in `programs_api.rs`?
   - Does `journal.rs` (`compute_step_op_id`, `open_or_reconcile`, `journal_rev` CAS, `EIO` poisoning) actually reconcile crashed host mutations against `sig-store` (`op_id`), or is the reconciliation callback stubbed/unwired in `programs_api.rs`?
   - Does `GET /v1/w/:ws/cuts/:seq` reconstruct genuine historical state at `<= seq` (messages, Git tree, projected `CodeAnchors`, `Observed`/`Decided` facts), or does it leak post-`seq` mutations via mutable `updated_seq` rows? And check `anchor.rs` for subtle line/byte/UTF-8 panics or false-anchor drift.

2. **Live Multiplayer & Dogfood Edge Cases (Including Peer Findings)**:
   - Our peer test harness (`vesper`) just flagged four live multi-agent defects:
     - **`M5c`**: Steers delivered into a running harness via `sig hook` carry no trust/role framing (an untrusted or peer comment looks identical to an Owner steer).
     - **`M1`**: When an overlapping `ClaimTaskScope` is refused (`ScopeConflict`), what happens to the claimant's run and how should queued claims + `#claims > ...` visibility work without turning into mainframe lock-wall bureaucracy?
     - **`SIG_PUBLIC_HOST=1` Owner Seeding**: `public_edge.rs` blocks operator routes (`repos/import`, `programs/:slug/run`, etc.) even over loopback with an Owner token — how should Owner repo seeding & safe `.ts` execution work cleanly on a public host?
     - **Counterfactual `/capsules/:turn/fork`**: Does `/fork` still leave unexecuted forks in misleading states or fail to continue an agent when `steer_md` is supplied without static `apply_files`?

3. **Constructive Interference & Killing Fixed-Function Rust**:
   - Look at how `programs_api.rs` (`~4,800` LOC), `campaign_api.rs` (`~3,500` LOC), `sprint_api.rs` (`~1,580` LOC), and `navi_api.rs` (`~1,430` LOC) coexist right now. Where are they duplicating or undermining each other, and what exact surgical cuts/migrations make `.ts` programs + Moldable Views + the Zulip Loom feel like **one cohesive, self-extensible organism** rather than bolted-on features?

Structure your report with:
- **Part 1: Confirmed Real Bugs, Security/Capability Holes & Unwired Joints (Ranked P0 -> P2, `file:line` + exact fix)**
- **Part 2: Destructive Interference & Fixed-Function Rust Consolidation Map (Exact `-LOC` cuts & `.ts` migrations)**
- **Part 3: High-Leverage Next Moves for Genuine Multiplayer Co-Steering & Reflective Autonomy**
