# Full `sig-v1` → `sig-v2` Product-Offering Completeness & Surpass Matrix

> **Auditor:** Carbon Pillar 8 (`cd8dcca0`) · **Date:** `2026-11-24`
> **Ground-Truth Baselines Inspected:**
> - **`sig-v1`:** `/Users/ember/sig/superintelligent.group` @ `origin/build/hot` (`721fa81376379d9dd2b1de0004f8fd70b02f6fab`) — routes, features, `packages/{cli,sdk,python-sdk,sdk-python,host-broker,artifacts,glasses-pager}`, `services/{api-gateway,discord-bridge,memory-graph}`, `supabase/{functions,migrations,schemas}`, `shared/`, and commits `664f9e211..721fa8137`.
> - **`sig-v2`:** `/Users/ember/sig/sig-v2` (`crates/{sig-proto,sig-ledger,sig-stream,sig-vcs,sig-store,sig-exec,sig-cv,sigd,sig-cli}`, `packages/sdk`, `apps/web`).

---

## 0. North-Star Product Frame & Executive Findings

### Dual Directives
1. **Ember's Product-Completeness Directive:**
   > *"btw lets also ensure that sig-v2 isn't losing steam on any of the directions of growth&elaboration that the sigv1 was, we're trying to surpass it and build out not just a robust demo but an actual product offering."*
2. **Alif's (`Singularity [CRBS]`, `00:17`) Playable Supercoordinator Bar:**
   > *"key things for demo: co-steering; any harness can download sig cli or use its mcp (hosted) to work together on sig workspaces (supercoordinator); show that it can contribute to real repos in a governed manner w/ real-time fleet lane view, probably some other things as well. other things are cherry on top, but these should be core so people can play with it?"*

### Brutally Honest Top-Level Diagnosis
`sig-v2` has **decisively surpassed `sig-v1` in substrate integrity, epistemic soundness, local latency, and browser performance**: a single safe-Rust (`#![forbid(unsafe_code)]`) daemon (`sigd`), linearizable idempotent `CommandRequest -> WorkspaceEvent(seq)` state, phantom-typed `FactId<Attested | Observed | Decided>` rank separation, exact `Pico(i128)` / `NanoUsd(i64)` fixed-point money, real cross-family Builder ↔ Reviewer send-back (`campaign_api.rs`), a speculative batch Merge Train with `test_def_blake3` tamper guards (`sig-vcs`), `<50ms` trajectory blame with rejected hypotheses (`sig-cv`), and a `<165 KB` SolidJS WCAG 2.2 AA+ Workspace HQ + 120fps Canvas/ARIA `treegrid` Swimlane Loom.

**However, `sig-v2` today is an extraordinary local/LAN single-node workbench—NOT yet a self-serve commercial product offering, and it currently misses two halves of Alif's "core so people can play with it" bar:**

1. **Five "Unwired Crate Islands" Inside `sig-v2` (Built in Rust Libraries & Advertised in Docs, Zero Live Product Wiring):**
   - **Live Dev-Server Preview Proxy (`PreviewRouter` / `PreviewProxyServer`):** Implemented in [crates/sig-exec/src/preview.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs#L495-L896), **only called in tests** (`tooth_exec.rs`). [crates/sigd/src/preview_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L70-L120) only reads static files committed to `preview/<path>` in bare Git with `connect-src 'none'`, and `PreviewRouter` does not tunnel WebSockets (Vite HMR / Next.js).
   - **`keygate` Loopback Proxy & Budget Grants (`CapabilityGateway` + `budget_grants` / `ledger_entries`):** Implemented in [crates/sig-exec/src/gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L516-L667) and [crates/sig-store/src/store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2772-L2940), **only called in tests**. Zero `WorkspaceCommand` variants, zero `sigd` routes, zero `sig wrap` flags (`wrap.rs:336` hardcodes `spent_nd: NanoUsd::ZERO`), and zero Web UI surfaces mint grants or proxy keys.
   - **GitHub Mirror Custody (`RepoCustodyMode::GithubMirror`):** Defined in [crates/sig-proto/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L479-L481) and described as shipped in `docs-content.tsx`, **but hard-rejected with `422 Unprocessable Entity`** by both [crates/sigd/src/campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L404-L412) and [crates/sigd/src/merge_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L355-L360). Zero GitHub App, OAuth, PR creation, or remote push sync exists.
   - **Lossless Portability (`export_workspace` / `import_workspace`):** Implemented in [crates/sig-store/src/portability.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs#L200-L295), **absent from `sig-cli` (`SubCmd`) and `sigd`**.
   - **PostgreSQL 19 Multi-Tenant Store (`postgres_ddl()`):** Verified in [crates/sig-store/src/schema.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/schema.rs#L364-L371), **unwired in `sigd`** (`AppState.store` is hardcoded `SqliteWorkspaceStore`).
   - *(Note: `ARCHITECTURE.md` also mentions `@ark-ui/solid`, `@pierre/*`, and `@xterm/xterm@6.0.0`, none of which are installed in [apps/web/package.json](file:///Users/ember/sig/sig-v2/apps/web/package.json#L14-L32).)*

2. **Playable Supercoordinator & Commercial SaaS Loops Present in `sig-v1` That Are Still Missing in `sig-v2`:**
   - **No Hosted Streamable HTTP MCP on `sigd`** (`sig mcp` is local `stdio` only; cloud/web harnesses like Claude.ai, ChatGPT, Codex Cloud, and remote Cursor cannot attach without compiling Rust locally).
   - **No Zero-Friction CLI Distribution or Agent Self-Onboarding** (no `curl .../install.sh | sh`, no prebuilt GitHub Release binaries, no `npx @superintelligent/cli`, no `/agents.md`, `/llms.txt`, or 1-click `AgentInstructionsButton`).
   - **No Real User Identity / OAuth / Passkeys / `sig login` Browser Handoff / Multi-Workspace Orgs** (only per-workspace bearer tokens in `sessionStorage` / `~/.config/sig/credentials.json`).
   - **No Multi-Node SIG Mesh (`sig-runnerd` Remote Node Enrollment)** (`v1` pooled idle macOS laptops, Windows+WSL2 4090 desktops, and Linux boxes with battery/load guards and pinned `proverImages`; `v2`'s `sigd` only executes on `localhost`).
   - **No External Ecosystem Loops** (GitHub App & real PR publication, Linear 2-way issue sync, Discord/Slack/AgentMail bridges, Stripe subscriptions & credit checkout, Tasks/Projects/Objectives/Critical-Path Gantt UI, `@navi` workspace intelligence, standing scheduled Routines, or `build/hot` `664f9e211..721fa8137` homepage & `D-U02-1` design polish).

```mermaid
flowchart TB
  subgraph Surpassed["✅ Already Surpassed in sig-v2 (Keep & Build On)"]
    S1["Linearizable Event Log + Tantivy/Roaring <5ms Search\n(sig-store + sig-proto)"]
    S2["Attested < Observed < Decided + 2-Party ReleaseGate\n+ Common Ground Checkpointed Uptake"]
    S3["Cross-Family Builder x Reviewer Campaigns\n+ Speculative Merge Train + Push Jail"]
    S4["<50ms Line-to-Trajectory Blame w/ Rejected Hypotheses\n+ zeekstd Seekable Scrubbed Streams"]
    S5["<165KB SolidJS Workspace HQ + 120fps Canvas/ARIA Loom\n+ Pico(i128)/NanoUsd(i64) Math"]
  end

  subgraph Islands["⚠️ Unwired Crate Islands & Thin Stubs (Wire Next)"]
    I1["PreviewRouter (sig-exec) -> Wire into sigd + Add WS HMR"]
    I2["CapabilityGateway + budget_grants -> Wire into sigd/wrap/UI"]
    I3["GithubMirror Enum -> Real GitHub App + PR Sync"]
    I4["Tasks Table -> Kanban/Project/Critical-Path Gantt UI"]
    I5["postgres_ddl() & portability.rs -> Cloud PG + sig export/import"]
  end

  subgraph Missing["🚨 Missing Commercial & Playable Pillars (P0 -> P2)"]
    M0["P0: Hosted Streamable HTTP MCP + curl install.sh / npx\n+ /agents.md + build/hot 664f9e211 Visual Parity"]
    M1["P1: OAuth/Passkey + sig login Handoff + Orgs/RBAC\n+ SIG Mesh v2 Remote Runners + Stripe Billing + @navi + Linear/Slack"]
    M2["P2: Prover Lanes (dregg/Lean/Dafny) + Standing Routines\n+ Cloud Firecracker Pool + Browser PTY + Bounties/Marketplace"]
  end

  Surpassed --> Islands --> Missing
```

---

## Part I: Exhaustive Ground-Truth Audit of `sig-v1` (`origin/build/hot` @ `721fa8137`)

Below we separate **`sig-v1`'s real product offering, user workflows, and commercial loops** (which `sig-v2` must preserve and surpass) from **`sig-v1`'s accidental implementation debt** (which `sig-v2` rightly left behind).

### Pillar 1: Onboarding, Auth & Multi-Tenant Orgs / Companies
- **Real Product Capabilities in `sig-v1`:**
  - **Multi-Provider Authentication & MFA:** Google, GitHub, and Apple OAuth (`src/features/auth/constants.ts`, `OAuthButtons.tsx`), Email/Password + Magic-Link/OTP email templates (`public/auth/email-templates/{confirmation,invite,magic-link,recovery}.html`), TOTP two-factor verification (`src/features/auth/components/MFAVerification.tsx`, `src/lib/auth/mfaSession.ts`), and hardened post-login `safeReturnTo` redirect validation (`3f2b6bb35..82a95dba1`).
  - **Browser-to-CLI Session Handoff:** `/auth/cli-handoff` (`src/features/auth/CliHandoffPage.tsx`) verifies an MFA-cleared browser session and posts a one-shot token to `http://127.0.0.1:<port>/callback` so terminal users never copy-paste raw tokens.
  - **Guided Multi-Step Onboarding:** `/welcome` (`src/features/onboarding/WelcomePage.tsx` + `OrganizationStep`, `WorkspaceStep`, `PlanStep`, `IntegrationStep`, `TeamStep`).
  - **Multi-Tenant Hierarchy & Workspace Switcher:** Users belong to multiple workspaces/organizations (`WorkspaceSwitcher.tsx`) and create **Companies** (`src/features/companies/components/company/CompanyDashboard/CompanyDashboard.tsx` with Overview, Agents, Projects, Sandboxes, VAC Config, and Settings tabs), guarded by migration `924_member_insert_owner_pin.sql`.
  - **Enforced RBAC (`owner`, `admin`, `member`, `viewer`):** `supabase/functions/_shared/workspace-role-gate.ts` (`SUP-234`) blocks `viewer` principals from starting billable runs (`workspace_role_forbidden`) while granting full read visibility; `invite-workspace-member`, `delegate-workspace-invitation`, `update-member-role`, and `remove-workspace-member` manage team lifecycle.
  - **Reusable Shareable Join Links (Migration `923`):** `supabase/migrations/20261124003000_923_workspace_invite_links.sql` + `/join/$token` (`JoinWorkspaceLinkPage.tsx`) + prominent top-of-rail `WorkspaceInviteBlock.tsx` (`2096c44db`): SHA-256 hashed at rest (`token_hash` excluded from column `SELECT` grants), configurable expiry ($\le 30$ days) and `max_uses`, owner/admin revocation, and automatic invalidation if creator leaves.
- **Accidental Debt in `sig-v1` (Do Not Copy):** 450+ incremental SQL migrations with `api-dev` vs declarative schema drift, four overlapping grouping nouns (`organizations`, `workspaces`, `companies`, `collectives`), and historic client-side role-trust bugs fixed late (`c688837e4`).

### Pillar 2: Supercoordinator & Universal Harness Attachment
- **Real Product Capabilities in `sig-v1`:**
  - **Hosted Streamable HTTP MCP + Local `stdio` MCP:** `sig compute mcp-http` (`scripts/mcp/sig-compute-http-server.mjs`) exposes stateless `NodeStreamableHTTPServerTransport` over HTTP authenticated per-request via `Authorization: Bearer <sig_agent_key>` alongside local `stdio` servers (`sig-compute-server.mjs` and 11-tool `sig-workspace-server.mjs`), plus `sig compute mcp-config --client <client> --transport stdio|http` (`packages/cli/lib/sig-mcp-config.mjs`).
  - **Publishable CLI, Interactive TUI & Multi-Language SDKs:** `@superintelligent/cli` (`packages/cli/package.json`), `sig install --shims` (`packages/cli/lib/sig-install.mjs`), interactive terminal TUI (`packages/cli/lib/tui/*`), TypeScript SDK (`packages/sdk`), and Python sync/async SDKs (`packages/sdk-python`, `packages/python-sdk`).
  - **Zero-Friction Agent Self-Onboarding:** `src/components/AgentInstructionsButton.tsx` copies a curated bootstrap prompt pointing any LLM/agent to `https://superintelligent.group/agents.md` (`public/agents.md`) and `https://superintelligent.group/llms.txt` (`public/llms.txt`).
  - **Rich Workspace Chat Commands & Live Presence:** `src/features/workspace/chatCommands/chatCommandRegistry.ts` (`30121902e..55c6e3b34`) supports `/help`, `/nick <name>` (uniqueness-checked against co-members, zero email leak), `/username <handle>`, `/me`, `/edit` (multi-line Markdown modal `ChatDraftEditor.tsx`), `/invite`, `/agent <goal>`, `/pod <name>`, and `/swarm <name>`, paired with live room presence (`WorkspaceHumanPresenceRoom.tsx`, `WorkspacePresenceDirectory.tsx`, `WorkspacePointerLayer.tsx`).
  - **Ambient Workspace Intelligence (`@navi` & `/cofounder`):** `supabase/functions/chat/index.ts` and `copilot/index.ts` power `@navi` in workspace threads—answering workspace questions and emitting structured, confirmable action proposal cards—plus `/app/query?mode=cofounder` for company/fleet planning.
  - **Governed Pods (`sig pod`):** Multi-minion objective teams (`packages/cli/lib/sig-pod*.mjs`, `PodObjectiveConsolePage.tsx`, `PodObjectiveSpine.tsx`, `pod-checkpoint`, `pod-restore`, `manage-pod-topology`) supporting `sig pod ls|status|why|message|cancel|review|replan|attach|activate`.
  - **Standing Routines & Autonomous WatchLoops:** `apex-watch` durable background watcher (`6288f2ca7`, logon task installer), `sig ops loop` (`packages/cli/lib/sig-ops-loop.mjs`), `sig prove watch` per-worktree background prover, and scheduled edge observers (`cleanup-stale-jobs`, `e2b-cost-observer`, `price-authority-watch`, `billing-maintenance`).
- **Accidental Debt in `sig-v1` (Do Not Copy):** `@navi` hardcoded to `'qwen3.5-9b'` (`workspaceChatModel.ts:4`), 380-module Node CLI cold start (`c02bc9769`), duplicate Python SDK packages (`python-sdk` vs `sdk-python`), and split JSONL bus vs DB pod state.

### Pillar 3: Real Repo Lifecycle & External Integrations
- **Real Product Capabilities in `sig-v1`:**
  - **GitHub App (`Minion`) & Scoped Repo Authority:** `supabase/functions/{github-app-register,github-app-webhook,github-oauth,github-api,github-webhook}`, `GitHubAppSetupPage.tsx`, `RepoSelector.tsx`, and `workspaceIntegrationModel.ts` tracking installation health, selected repo authority, and project-to-repo/branch bindings.
  - **Governed GitHub PR & Branch Publication:** `supabase/functions/native-publication/index.ts` + `packages/cli/lib/native-publication*.mjs` + `shared/feature-publication.mjs` turning verified agent worktrees into real GitHub branches and pull requests with provenance receipts.
  - **Linear Two-Way Sync & Local Mirror:** `supabase/functions/{linear-oauth,linear-webhook,linear-api}` + `880_linear_mirror.sql` + `889_sup2163-team-linear-binding.sql` + `packages/cli/lib/sig-linear*.mjs` (`sig linear list|get|search|board|usage|resync`) providing fast mirror-first reads, parent/leaf completion rollups, and bi-directional task sync.
  - **Discord, Slack & AgentMail Bridges:** Rust Discord Gateway/REST bridge (`services/discord-bridge` + `supabase/functions/discord-bridge`), Slack project webhook cards (`src/features/projects/tabs/IntegrationsTab.tsx`), AgentMail inbound/outbound email (`supabase/functions/{agentmail-api,agentmail-webhook}`), and an explicit human gate for external writes (`supabase/functions/external-write-approval` + `shared/external-side-effect-gate.ts`).
  - **Cloud Preview Hosting (`hosting-control`):** `supabase/functions/hosting-control/index.ts` (Magnolia Pillar 07) provisioning live sandbox preview URLs (`e2b.superintelligent.group/sandbox/<id>`) with TTL reaper and rate-card cost metering.
- **Accidental Debt in `sig-v1` (Do Not Copy):** `publication-preflight.mjs:415,483` and `review-verifier.mjs:349-353` hardcoded `'Superintelligent-Group/superintelligent.group'` and `^wt\/native-[a-f0-9]{32}$`, breaking external repos!

### Pillar 4: Compute, Fleet Mesh & Sandboxes
- **Real Product Capabilities in `sig-v1`:**
  - **SIG Mesh (Idle Team Compute Pooling):** 20 modules under `packages/cli/lib/sig-mesh*.mjs` (`~/.sig/mesh/nodes.json`) pooling macOS laptops (`pmset` AC + `HIDIdleTime`), Windows+WSL2 GPU desktops (`GetLastInputInfo` + `Win32_Battery`), and Linux boxes (`/proc/loadavg` + `/sys/class/power_supply`), enforcing `<30%` battery refusal (`LOW_BATTERY_PERCENT = 30`), load ceilings, warm worktree slot pools (`sig-mesh-pool.mjs`), shallow git sync, automatic GC, and pinned `proverImages` (`sig mesh prover-image`).
  - **Managed Cloud Sandboxes:** `supabase/functions/e2b-sandbox` + `config/e2b-template-catalog.json` + `packages/cli/lib/e2b-sandbox.mjs` capturing cryptographic git status/patch receipts inside isolated cloud VMs.
  - **Bounded Compute Terminal Sessions & `SupIDE`:** `sig compute session` (`scripts/mcp/ops/compute/compute-terminal-session.mjs`) wrapping local `codex`/`claude-code`/`opencode` TUI runs in pre-reserved budget leases, plus `/app/supide` (`SupIDEPage.tsx`: SDK Playground, live request builder, editor, and `ModelTournamentPage.tsx`) and `@superintelligent/glasses-pager` (Even Realities G2 smart-glasses Realtime governance HUD).
- **Accidental Debt in `sig-v1` (Do Not Copy):** Brittle multi-layer SSH/PowerShell/bash string escaping across mesh scripts (`d18a1c3d9`) and browser-only StackBlitz WebContainer limits in `SupIDE`.

### Pillar 5: Planning, Objectives & Governance
- **Real Product Capabilities in `sig-v1`:**
  - **Full Planning Hierarchy (Objectives → Projects → Tasks/TBDs → Fleet Gantt):** `ObjectivesPage.tsx` + `885_north_star_intent_revisions.sql` (versioned North Star commitments), `src/features/projects/*` (Kanban `BoardSurface.tsx`, list view, milestones, labels, story points, subtask cycle detection, `ProjectDigestCenter.tsx`, Linear/GitHub task bindings), and `src/features/fleet-schedule/FleetSchedulePage.tsx` (`FleetGantt.tsx` forward/backward pass computing **critical path** and **slack** across capacity-limited lanes!).
  - **Common Ground & Proposal Rollout Specs:** `docs/specs/common-ground/*`, `PlanProposalLedger.tsx`, `PlanRollout.tsx`, and closed reference branches `wt/SUP-3377-live-co-steering` & `wt/SUP-3378-worker-evidence`.
  - **Durable Multi-Voter Action Cards (Migration `921`):** `20261124000000_921_workspace_action_votes.sql` (`418711d70..8ba2265fa`): saved `approve | block | abstain | override` votes with inline reasons, append-only `workspace_action_vote_history`, compact `"2 approve · 1 block"` tally (proposer's vote uncounted), active `block` hard-gates Apply unless an `owner`/`admin` writes an audited `override` with mandatory reason, and frozen `workspace_action_outcomes`.
  - **Gate-Minted Agent Capabilities & Reputation:** `46_agent_reputation.sql` + `50_agent_capabilities.sql` (`manage-agent-capability`, `award-agent-reputation`) — explicit capability grants never auto-escalated from self-reports (ADR-047).
  - **Formal Verification & Prover Lanes (`/prover` & `sig prove`):** `src/pages/ProverPage.tsx` (`LemmaScript` + Dafny `reserve.ts` contract workflow, Claimcheck, Crosscheck, Guard, Seal), `specs/dafny/prover-pilot/`, `specs/lean/prover-benchmark/`, and `packages/cli/lib/sig-prove.mjs` (`sig prove watch|status|report`).
- **Accidental Debt in `sig-v1` (Do Not Copy):** Unapplied `pending/project-co-steering.sql` paired with the simulated `AtlasSteering.tsx` roleplay modal on `DiscussionTab`, and 12-commit internal proof-gate gridlock.

### Pillar 6: Commercial & FinOps Engine
- **Real Product Capabilities in `sig-v1`:**
  - **Stripe Self-Serve Billing, Subscriptions & Prepaid Credits:** `supabase/functions/{create-checkout-session,create-billing-portal,purchase-credits,stripe-webhook,manage-subscription,subscription-seat}`, `BillingPage.tsx` (`ProfileUsageTab` + `ProfileBillingTab`), and `shared/credit-packages.ts` (`$5`, `$20`, `$50`, `$100` credit packs).
  - **Server-Enforced Plan Quotas:** `919_admin_unlimited_plan_limits.sql` + `922_user_resource_limit_server_only.sql` + `useResourceGuard` enforcing Hobby/Pro/Team/Enterprise limits in Postgres triggers.
  - **BYOK + Managed Key Broker (`keygate`) & Compute Governance UI:** `packages/cli/lib/harness/keygate-gateway.mjs` (`kgm_` macaroons, dialect routing, secret env stripping), `supabase/functions/{manage-agent-key,developer-api-keys,swarm-credentials}`, and `ComputeGovernancePage.tsx` (`ComputeActivityTab`, `ComputeBudgetsTab`, `ComputeCapacityTab`).
  - **Escrowed Bounties & Capability Marketplace:** `supabase/functions/bounties-api/index.ts` (escrowed TBD bounties with single-payee or reputation-weighted multi-payee `settle_bounty` payouts) and `supabase/functions/marketplace/index.ts` + `915_install_capability_settlement_binding.sql` (browse/fork/publish/paid-install for `tool | agent | workflow | vac_template` with atomic `1.30×` seller/platform split).
  - **Admin FinOps & Security Audit Console:** `/admin/finops` (`FinopsPage.tsx` with `Sankey.tsx` revenue-to-provider-cost flow, `cost-dashboard`, `detect-token-anomalies`) and `/admin/audit` (`AuditLogPage.tsx`).
- **Accidental Debt in `sig-v1` (Do Not Copy):** IEEE-754 float/numeric drift across legacy billing helpers and sprawling 18-route `/admin/*` surface.

### Pillar 7: Homepage & Interactive Visual Storytelling (`origin/build/hot` `664f9e211..721fa8137`)
- **Real Product & Brand Craft in `sig-v1` (`664f9e211..721fa8137`):**
  - **Tactile Press Physics & `D-U02-1` ("Selected Is Not an Action"):** `src/design-system/interactions/{workspaceControlStyles,buttonHitArea,premiumButtonFeel}.ts` — `1px solid #030303` frame + `3px 3px 0 #030303` hard shadow snapping in `65ms` to `translate3d(4px, 4px, 0)` with `-6px` hit-area compensation (`buttonHitArea.ts` preventing hover-edge jitter), brand green strictly reserved for primary actions while selected tabs/buttons sit latched-flat (`boxShadow: 'none'`) on neutral active surface.
  - **Self-Measuring Compressible Pill Header & Sibling Product Pages:** `src/components/header/HomeHeader.tsx` measures child `offsetWidth` sums (`navFits`) for breakpoint-free collapse, compresses into a compact mission-control pill on scroll or hero compose, and links to `/cofounder` (`CofounderPage.tsx`), `/fleet-runtime` (`FleetRuntimePage.tsx`), and `/prover` (`ProverPage.tsx`).
  - **Interactive Technical Storytelling (`664f9e211`):** `ScopedWorkAnimation.tsx` (`4×4` ordered Bayer-dithered pixel-art scenes in `scopedWorkSceneArt.ts` / `scopedWorkHeroArt.ts` + `FleetReadout` sparklines), `FactoryStory.tsx`, 52-week `EngineeringYear.tsx` / `WeeklyEngineeringArchive.tsx` scrubber, `FleetRuntime.tsx` check-reuse matrix, `FleetRoutingExplorer.tsx` $O(N^2)$ vs $O(\log N)$ routing comparator, `SupercoordinatorSection.tsx` (`SupercoordinatorScene.tsx` + `SupercoordinatorLightField.tsx`), `DocsSearch.tsx`, and the Jan/Oct 2026 `technical-deep-dive` engineering posts.

---

## Part II: Exhaustive `sig-v1` → `sig-v2` Product Gap & Surpass Matrix

### Summary Scorecard Across All 7 Pillars

| Pillar | Already Surpassed in `sig-v2` | Partial / Thin Stub / Unwired Crate in `sig-v2` | Missing Entirely in `sig-v2` (Highest Priority) |
| :--- | :--- | :--- | :--- |
| **1. Onboarding, Auth & Orgs** | Hashed `blake3` invite codes (`invites`), zero-OAuth repo-safe pairing, strict `Viewer` mutation refusal | Session-only browser auth (`sessionStorage`), `--dev` loopback persona switcher, no invite list/revoke UI | **P1:** OAuth/Passkey/Magic-Link accounts, `sig login` CLI handoff, Multi-Workspace Switcher & Orgs/Companies |
| **2. Supercoordinator & Harnesses** | `<20ms` Rust `sig` CLI, 7-tool `<=2KB` `stdio` `sig mcp`, `<150ms` fail-open hooks, `sig-cv` session import & `<50ms` blame, Cross-Family Campaigns | Local-only `/nick` (unpersisted), run-heartbeat-only presence, single-line `TerminalComposer` (no `/edit` or `@` popup) | **P0:** Hosted Streamable HTTP MCP on `sigd`, `install.sh` / `npx` CLI binaries, `/agents.md` + `AgentInstructionsButton`<br>**P1:** `@navi` Workspace Intelligence, Python SDK<br>**P2:** Standing Routines / Cron Agents |
| **3. Repo Lifecycle & Integrations** | Smart-Git HTTP + pre-receive push jail (`^refs/heads/sig/*`), `ext::`-safe repo import, 3-way conflict algebra, `tree-sitter` footprints | Static git-blob previews (`preview_api.rs`) while `PreviewRouter` sits unwired & lacks WS HMR; `GithubMirror` enum rejected (`422`) | **P0:** Live dev-server preview proxy + GitHub App / `GithubMirror` branch & PR sync (any repo!)<br>**P1:** Linear 2-way sync, Slack/Discord/AgentMail + outbound approval gate |
| **4. Compute, Fleet Mesh & Sandboxes** | macOS Seatbelt + APFS `clonefile`, Linux `bwrap` + `cgroup v2`, Win Job/ConPTY, `EchoScrubber`, `zeekstd` `.zst` Range streams, 120fps ARIA Loom | `sigd` only executes on `localhost` (`LOCAL_RUNNER_ID`); no remote runner protocol | **P1:** **SIG Mesh v2** (`sig-runnerd` remote node enrollment, idle/battery guards, `proverImages`)<br>**P2:** Cloud Firecracker pool, browser `@xterm/xterm` PTY attach |
| **5. Planning, Objectives & Governance** | `FactId<Attested\|Observed\|Decided>`, 2-party `ReleaseGate`, Common Ground plan ratification + checkpointed worker uptake, Speculative Merge Train, Reflective Gate Calibrator | `tasks` table has zero Kanban/List/Project UI in Web HQ; single-approver ratification (no multi-voter tally or owner override) | **P1:** Tasks/Projects/Objectives UI + Critical-Path Fleet Gantt + `"2 approve · 1 block"` vote tally<br>**P2:** Prover lanes (`dregg`/Lean/Dafny) + Agent Capability ACLs |
| **6. Commercial & FinOps Engine** | `Pico(i128)` / `NanoUsd(i64)` exact math, Dafny-checked `sig-ledger`, live campaign token/cache metering + hard budget kill, `cash` vs `notional` honesty | `CapabilityGateway` (`keygate`) & `budget_grants`/`ledger_entries` completely unwired; `plan_tier` unenforced; `PricingPage` says manual founder provisioning | **P1:** Wire `keygate` BYOK vault & grant UI, Stripe subscriptions + credit packs, server-enforced plan quotas, FinOps dashboard<br>**P2:** Escrowed Bounties & Capability Marketplace |
| **7. Homepage & Visual Craft (`build/hot`)** | `<165KB` SolidJS split bundles, WCAG 2.2 AA+ (`0` `axe-core`), 19 public/research routes, accurate v2 CLI/MCP/SDK docs | Pre-`664f9e211` homepage layout; static `PublicChrome` header; `/prover` only an anchor (`#prover`) | **P0:** `D-U02-1` tactile press physics, compressible pill header, `ScopedWorkAnimation` Bayer pixel art, `FactoryStory`, `EngineeringYear`, `FleetRuntime`, `FleetRoutingExplorer`, `/cofounder` |

---

### Bucket A: Already Surpassed in `sig-v2` (Exact File Citations)

1. **Unified Linearizable Event Log & `<5ms` Hybrid Search (`v1` Zero/Y-Sweet/Supabase split → `v2` single WAL authority):**
   - [crates/sig-store/src/schema.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/schema.rs#L21-L360) & [crates/sig-store/src/store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs): 14 `STRICT` tables, `(ws_id, actor_id, op_id)` idempotent command deduplication with `req_blake3` conflict detection, gap-free WebSocket catch-up + `Lagged` recovery ([crates/sigd/src/core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L490-L557)), and `Tantivy` BM25 + `Roaring` trigram search ([crates/sig-store/src/search.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs)).
2. **Cryptographic Epistemic Rank Separation (`Attested < Observed < Decided`) & Two-Party Release Gate:**
   - [crates/sig-proto/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L196-L417): Phantom-typed domain-separated `FactId<R>` prevents agent prose (`Attested`) from ever impersonating runner measurements (`Observed`) or human ratifications (`Decided`).
   - [crates/sig-ledger/src/release.rs](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/release.rs) & [crates/sig-cli/src/mcp.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/mcp.rs#L5): `approver != requester` enforced in Rust + SQL `CHECK` constraints, and `sig_approve` is structurally absent from MCP tools.
3. **Real Common Ground Deliberation & Checkpointed Worker Uptake (`v1` broken `pending/project-co-steering.sql` + fake `AtlasSteering` → `v2` live authority):**
   - [crates/sig-proto/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L1072-L1094) (`RatifyPlan`, `ResolveDissent`, `BindRunPlanCheckpoint`) + [apps/web/src/components/ThreadsSpecsSurface.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/ThreadsSpecsSurface.tsx#L39-L301): Durable non-proposer plan ratification bound to `base_oid` + `expected_blake3`, blocking `Dissent` records, and an audited `UptakeTable` verifying `observed_plan_blake3` against worker git checkpoints.
4. **Repo-Agnostic Cross-Family Adversarial Campaigns (`v1` hardcoded `superintelligent.group` → `v2` works on any imported repo):**
   - [crates/sigd/src/campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L1-L578) & [apps/web/src/components/MultiModelCampaignCard.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/MultiModelCampaignCard.tsx#L98-L350): Enforces distinct model families (`Z.ai` / `OpenAI` / `Anthropic` / `Google`), isolates the Reviewer on a clean checkout with **only** task prompt + `git diff` + `test_cmd` output (zero builder self-report), loops `SIG_VERDICT: SEND_BACK` automatically, and kills process groups immediately on `budget_limit_nd` overrun.
5. **Speculative Merge Train, Supply-Chain Push Jail & Reflective Gate Calibration:**
   - [crates/sig-vcs/src/jail.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs), [crates/sig-vcs/src/merge_train.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs), [crates/sigd/src/merge_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L1-L742), & [crates/sigd/src/gate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/gate_api.rs): Pre-receive hook confining pushes to `refs/heads/sig/*` and blocking `.github/**`, `CODEOWNERS`, `.gitmodules`, `.gitattributes`, `.husky/**`; speculative batch testing with binary bisection (`interaction_failed`) and `test_def_blake3` lock; gold-vs-mutant gate calibration.
6. **`<50ms` Trajectory Blame (`Why Line Exists`) & Scrubbed Seekable `.zst` Streams:**
   - [crates/sig-cv/src/blame.rs](file:///Users/ember/sig/sig-v2/crates/sig-cv/src/blame.rs), [crates/sigd/src/repo_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/repo_api.rs#L303-L371), & [crates/sig-stream/src/scrubber.rs](file:///Users/ember/sig/sig-v2/crates/sig-stream/src/scrubber.rs): Joins `git` line attribution to originating `Run`, `Thread`, `Spec`, `Observed`/`Decided` receipts, and **rejected hypotheses** (failed commands prior to the fix), backed by 127-byte boundary-safe secret scrubbing and `zeekstd` HTTP `Range` log packs.
7. **Exact Fixed-Point Money (`Pico` / `NanoUsd`) & 120fps Accessible Browser Loom:**
   - [crates/sig-proto/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L35-L186), [crates/sig-ledger/src/double_entry.rs](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/double_entry.rs), & [apps/web/src/components/SwimlaneLoomSurface.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/SwimlaneLoomSurface.tsx#L157-L400): Zero IEEE-754 float drift, virtualized 2D Canvas swimlanes paired with a spatially aligned ARIA `role="treegrid"` Mirror DOM, `hidden="until-found"` collapsed tool traces, and `4s` `LiveRegionCoalescer`.

---

### Bucket B: Partially Present / Thin Stub / Unwired Crate Islands in `sig-v2` (Needs Real Depth)

1. **Live App Previews — Static Git Blob Reader vs Unwired `PreviewRouter`:**
   - *Where it lives:* [crates/sigd/src/preview_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L70-L120) vs [crates/sig-exec/src/preview.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs#L495-L896).
   - *Exact Gap:* `sigd` serves only static files committed under `preview/` in `run.head_oid` with `connect-src 'none'`. `PreviewRouter` (`<run>--<port>.preview.localhost` live HTTP reverse proxy) is never instantiated by `sigd` or `sig wrap`, and `PreviewRouter::handle_request` buffers finite HTTP responses (`bounded_response_body`) without HTTP `101 Switching Protocols` WebSocket tunneling for Vite HMR, Next.js, or full-stack dev servers.
2. **`keygate` Capability Broker & Budget Ledger — Unwired Library Code:**
   - *Where it lives:* [crates/sig-exec/src/gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L516-L667) & [crates/sig-store/src/store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2772-L2940) vs [crates/sig-cli/src/wrap.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs#L336).
   - *Exact Gap:* Neither `sigd` nor `sig wrap` starts `CapabilityGateway`; `WorkspaceCommand` has no commands to register vault secrets, mint `budget_grants`, or reconcile `unknown_liability_nd`; `sig wrap` hardcodes `spent_nd: NanoUsd::ZERO`; Web HQ has zero Budget/Keygate management UI.
3. **`RepoCustodyMode::GithubMirror` — Unimplemented Enum Variant:**
   - *Where it lives:* [crates/sig-proto/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L479-L481) vs [crates/sigd/src/campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L404-L412) & [crates/sigd/src/merge_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L355-L360).
   - *Exact Gap:* `GithubMirror` is advertised in public docs (`docs-content.tsx`), yet `campaign_api` and `merge_api` reject any repo where `custody_mode != HostedBare`. There is no GitHub credential store, fetch/push mirror loop, or PR creation.
4. **Tasks & Project Management — Relational Table Without a Product Surface:**
   - *Where it lives:* `tasks` table in [crates/sig-store/src/schema.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/schema.rs#L121-L149) and `/task` slash command in [apps/web/src/state/slash-commands.ts](file:///Users/ember/sig/sig-v2/apps/web/src/state/slash-commands.ts#L99-L109).
   - *Exact Gap:* Web HQ (`WorkspaceShell.tsx`) has 5 surfaces (`Inbox`, `Common Ground`, `Repos & Previews`, `Runs & Loom`, `Merge Train`) and **zero Tasks/Kanban/Projects surface**—users cannot browse, filter, reprioritize, assign, or inspect `parent_task_id` hierarchies or scope globs visually.
5. **Authentication & Invites — Ephemeral Tab Tokens Without Account Identity or Invite Management:**
   - *Where it lives:* [crates/sigd/src/core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L85-L239) & [apps/web/src/components/HeaderOmnibar.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/HeaderOmnibar.tsx#L10-L141).
   - *Exact Gap:* Browser invite redemption stores a bearer token in tab-local `sessionStorage` (closing the tab loses membership!). Owners cannot list active invite links, revoke a leaked invite, choose `Viewer` vs `Member` role in the UI modal (`create_invite_handler` hardcodes `PrincipalRole::Member`), or revoke a member principal from Web HQ.
6. **Workspace Chat Composer, `/nick`, Presence & Vote Tallies:**
   - *Where it lives:* [apps/web/src/components/TerminalComposer.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/TerminalComposer.tsx#L17-L164), [apps/web/src/components/HeaderOmnibar.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/HeaderOmnibar.tsx#L174-L202), & [apps/web/src/components/ThreadsSpecsSurface.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/ThreadsSpecsSurface.tsx#L39-L216).
   - *Exact Gap:* `/nick` only mutates a local browser signal (teammates never see it, no uniqueness check); human presence only lights up if a human has an active `Run` heartbeat within 2 minutes (humans reading/reviewing in Web HQ appear `idle`!); `TerminalComposer` lacks `@mention` autocomplete popup and `/edit` multi-line Markdown drawer; plan governance supports single non-proposer ratification + dissent rather than multi-voter `"2 approve · 1 block"` tallies and audited owner overrides.
7. **Workspace Portability (`sig export` / `sig import`) & Multi-Tenant PostgreSQL (`postgres_ddl()`):**
   - *Where it lives:* [crates/sig-store/src/portability.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs) & [crates/sig-store/src/schema.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/schema.rs#L364-L371).
   - *Exact Gap:* Neither `sig export`/`sig import` CLI subcommands nor a `PostgresWorkspaceStore` trait implementation for `sigd` are wired.

---

### Bucket C: Missing Entirely in `sig-v2` — Ranked `P0` / `P1` / `P2` by User & Commercial Leverage

#### `P0` — Core Playable Supercoordinator & Demo-to-Trial Conversion (Must Ship Immediately)

1. **`P0.1` Hosted Streamable HTTP MCP Endpoint on `sigd` (`POST /v1/w/{ws}/mcp` + One-Command Client Config):**
   - **Why `P0`:** Directly named by Alif (*"any harness can download sig cli or use its mcp (hosted) to work together on sig workspaces"*). Cloud/web harnesses (`Claude.ai`, `ChatGPT`, `Codex Cloud`, remote `Cursor`, CI agents) cannot spawn local `sig mcp` over `stdio`.
   - **What to build:** Mount the exact 7 JSON-RPC tools from `sig-cli/src/mcp.rs` onto `sigd` at `POST /v1/w/{ws}/mcp` (Streamable HTTP, `Authorization: Bearer <sig_tok_...>`, `<= 2 KiB` bounded replies, `sig_approve` excluded) plus `sig mcp-config --client <claude|codex|agy|cursor|zed> --transport <stdio|http>` and copyable config snippets inside Web HQ's `+ Invite` modal.
2. **`P0.2` Zero-Friction `sig` CLI Distribution + `/agents.md`, `/llms.txt` & `AgentInstructionsButton`:**
   - **Why `P0`:** Directly named by Alif (*"any harness can download sig cli"*). Requiring `cargo build --release` on Rust `1.96` blocks 99% of evaluators.
   - **What to build:** Cross-compiled release workflow (macOS `arm64`/`x86_64`, Linux `x86_64`/`aarch64`, Windows `x86_64`), `GET /install.sh` (`curl -fsSL https://superintelligent.group/install.sh | sh`) + thin npm binary launcher (`npx @superintelligent/cli`), plus `/agents.md`, `/llms.txt`, and 1-click `AgentInstructionsButton` on Homepage & Workspace HQ so pasting one prompt into any agent attaches it to the workspace.
3. **`P0.3` Real GitHub Repo Connection, Branch Push & Governed PR Publication (`GithubMirror` Made Real):**
   - **Why `P0`:** Directly named by Alif (*"contribute to real repos in a governed manner"*). Teams live on GitHub; local-only `hosted_bare` repos cannot open PRs on a team's real GitHub repository.
   - **What to build:** Wire `RepoCustodyMode::GithubMirror` end-to-end: scoped GitHub App installation (or fine-grained PAT bootstrap for self-hosted `sigd`), automatic fetch into `sigd`'s bare object store so `Campaigns` and `MergeTrain` work identically on mirrored repos, jailed branch push (`refs/heads/sig/<entry_id>`) enforced by `sig-vcs/src/jail.rs`, and governed GitHub Pull Request creation/update carrying the cryptographic `Observed` + `Decided` Verification Receipt table (with **zero** hardcoded repo names!).
4. **`P0.4` Live Dev-Server Preview Tunneling (`PreviewRouter` Wired into `sigd` + WebSocket HMR):**
   - **Why `P0`:** Static HTML blobs from Git (`preview_api.rs`) cannot preview real full-stack web apps, APIs, or Vite/Next.js dev servers that agents build.
   - **What to build:** Wire `sig_exec::PreviewRouter` into `sigd` (`<run>--<port>.preview.localhost` and `/preview-live/{ws}/{run}/{port}/...` with `spt_` host-bound tickets and parent cookie stripping), add bidirectional HTTP `Upgrade: websocket` splicing for HMR, and add `--preview-port <port>` to `sig wrap` / `SandboxRuntime`.
5. **`P0.5` `origin/build/hot` (`664f9e211..721fa8137`) Visual & Interactive Storytelling Parity:**
   - **Why `P0`:** `sig-v2` forked its public site from a pre-`664f9e211` snapshot and is missing Alif's signature visual/interaction work on `build/hot`.
   - **What to build:** Port to SolidJS in `apps/web/src/site-home` & `styles/theme.css`: (a) `D-U02-1` tactile press physics (`1px solid #030303` + `3px 3px 0 #030303`, `65ms` press, `-6px` hit-area anti-jitter, neutral latched selected state); (b) self-measuring `ResizeObserver` compressible pill header + `/cofounder` and `/fleet-runtime` pages; (c) `ScopedWorkAnimation` (`4×4` Bayer pixel art + `FleetReadout`), `FactoryStory` + 52-week `EngineeringYear` scrubber, `FleetRuntime` check-reuse matrix, and `FleetRoutingExplorer` $O(N^2)$ vs $O(\log N)$ comparator; (d) Workspace `TerminalComposer` `@mention` popup + `/edit` Markdown drawer + prominent top-of-rail Invite Link block.

---

#### `P1` — Commercial Multi-Tenant SaaS, Fleet Mesh & Team Daily Driver

6. **`P1.1` Real User Accounts (GitHub/Google OAuth, Passkeys, Magic Link), `sig login` CLI Handoff & Multi-Workspace Orgs:**
   - **Why `P1`:** Tab-scoped `sessionStorage` tokens cannot support returning SaaS customers, org admins, or multi-workspace switching.
   - **What to build:** Account identity layer (`users`, `organizations`, persistent HttpOnly/Secure session cookies with CSRF protection, GitHub/Google OAuth + WebAuthn Passkeys), `sig login` loopback PKCE browser handoff (surpassing `v1`'s `CliHandoffPage.tsx`), Workspace Switcher, and full Member/Invite RBAC management UI (`Owner | Admin | Member | Viewer` + invite revocation).
7. **`P1.2` Multi-Tenant PostgreSQL Backend (`PostgresWorkspaceStore`) + `sig export` / `sig import` CLI:**
   - **Why `P1`:** Hosted cloud `superintelligent.group` needs multi-tenant Postgres with connection pooling and row/tenant isolation while solo/on-prem keeps `<2ms` SQLite WAL.
   - **What to build:** Extract a `WorkspaceStore` backend trait in `sig-store`, implement `PostgresWorkspaceStore` over the already-verified `postgres_ddl()`, and expose `sig export <dir>` / `sig import <dir>` in `sig-cli`.
8. **`P1.3` SIG Mesh v2 — Remote `sig-runnerd` Enrollment, Idle/Battery/Load Guards & Worktree Pools:**
   - **Why `P1`:** `v1`'s **SIG Mesh** (`sig-mesh*.mjs`) is one of SIG's sharpest structural differentiators: pooling a team's idle MacBooks, Windows/WSL2 4090 desktops, and Linux servers (`hbox`/`bb2`) without cloud markup.
   - **What to build:** `sig runner enroll` / `sig runner start` daemon mode in `sig-cli` / `sig-exec` connecting outbound over multiplexed WebSocket/HTTP2 to `sigd` (zero SSH quoting fragility!), reporting cross-platform idle/AC/battery/load telemetry (`pmset`/`HIDIdleTime`, Win32 `GetLastInputInfo`/`Win32_Battery`, Linux `/proc/loadavg` + `/sys/class/power_supply`), leasing queued `Run`s/`Campaign`s into warm `bwrap`/Seatbelt/WinJob worktree slots, streaming scrubbed `.zst` frames live, and attesting `proverImages` toolchain digests.
9. **`P1.4` End-to-End `keygate` BYOK Broker + Stripe Subscriptions, Prepaid Credits & FinOps Dashboard:**
   - **Why `P1`:** Turns `sig-v2` into a revenue-generating product (`PricingPage.tsx` currently tells buyers *"Self-serve card checkout is not wired in this build"*).
   - **What to build:** Wire `sig_exec::CapabilityGateway` + `SealedVault` + `budget_grants`/`ledger_entries` into `sigd` and `sig wrap --keygate`; add Workspace Compute & FinOps UI (vault secret upload, per-seat/per-run `NanoUsd` grant caps, `unknown_liability_nd` reconciliation, model/project burn-rate breakdown); integrate Stripe Checkout + Customer Portal + webhook settlement into `NanoUsd` workspace credit balances; enforce `plan_tier` quotas server-side.
10. **`P1.5` Tasks, Projects, Objectives & Critical-Path Fleet Schedule Surface + Linear Two-Way Sync:**
    - **Why `P1`:** Engineering teams need a daily planning home connecting North Star Objectives → Specs → Tasks → Active Lanes, plus bi-directional sync with existing Linear issues.
    - **What to build:** Dedicated `Tasks & Schedule` surface in Web HQ over `sig-store`'s `tasks` + `entity_links` (Kanban/list, `parent_task_id` trees, scope-glob collision badges, and `v1`'s forward/backward critical-path & slack Gantt from `FleetSchedulePage.tsx`), paired with a clean Rust Linear OAuth + webhook mirror (`external_ref` <-> `SUP-123`).
11. **`P1.6` Frontier `@navi` Workspace Intelligence & Multi-Voter Proposal Cards (`"2 approve · 1 block"`):**
    - **Why `P1`:** Gives every channel/thread an ambient workspace cofounder grounded in `<5ms` `sig-store` search + trajectory blame (running on real frontier models via `keygate`, never `qwen3.5-9b`), whose proposed task/plan/campaign batches carry `v1` migration `921`'s durable multi-voter tally (`approve | block | abstain`, proposer uncounted, audited owner override with mandatory reason).
12. **`P1.7` Slack, Discord & AgentMail Notification / Approval Bridges + Python SDK:**
    - **Why `P1`:** Meets teams where they already coordinate—posting `AskHuman` cards, `ReadyForApproval` receipts, and dissent alerts to Slack/Discord/email with signed interactive callbacks and an explicit outbound side-effect gate, plus shipping `@superintelligent/sdk` for Python (`packages/sdk-python` parity).

---

#### `P2` — Verification Moat, Autonomous Routines & Ecosystem Network Effects

13. **`P2.1` First-Class Prover Lanes (`dregg` / Lean 4 / Dafny / `LemmaScript`) & Standalone `/prover` Studio:**
    - **Why `P2`:** Realizes SIG's deep formal-verification moat (`ProverPage.tsx`, `sig prove watch`, `ObservedPayload::ProofCheck`)—attaching machine-checked Lean 4 / Dafny / `dregg` proof obligations and `proverImages` attestations as `Observed` merge-train gates alongside `#tooth` tests, plus restoring `/prover` as a dedicated interactive page rather than an anchor on `/platform#prover`.
14. **`P2.2` Standing Routines & Event-/Cron-Triggered Autonomous Agents:**
    - **Why `P2`:** Replaces `v1`'s ad-hoc `apex-watch` / `sig ops loop` scripts with first-class governed `routines` in `sig-store` (cron schedules, `main` push triggers, CI-red triggers, dependency-update triggers) bounded by per-period `NanoUsd` spend caps and automatic `Inbox` escalation.
15. **`P2.3` Multi-Tenant Cloud Firecracker MicroVM Pool & Browser Interactive PTY Attach (`@xterm/xterm`):**
    - **Why `P2`:** Lets zero-install web users launch full Linux sandboxes in `<500ms` (`AF_VSOCK` guest agent earning `OriginTrust::VerifiedSandbox`) and pop open an accessible `@xterm/xterm` (`screenReaderMode: true`) WebSocket terminal (`ConPTY` / `portable-pty`) directly inside `ContextInspector` to Pair-Debug a stuck run.
16. **`P2.4` Escrowed Bounties, Scoped Agent Capability ACLs & Capability Marketplace:**
    - **Why `P2`:** Brings forward `v1` Magnolia Pillars 03/05/06 (`bounties-api`, `manage-agent-capability`, `marketplace`) onto `sig-ledger`'s exact `NanoUsd` double-entry engine—enabling funded open-source/external-contributor bounties and curated Pod/Gate/Workflow templates without float bugs or replay holes.

---

## Part III: Actionable Execution Sequence (Demo Core → Commercial Launch)

| Wave | Target Milestone | Concrete Deliverables in `sig-v2` |
| :--- | :--- | :--- |
| **Wave 1 (`P0` Core)** | **Playable Supercoordinator & Link Ventures / Public Trial Ready** | 1. Mount 7-tool **Streamable HTTP MCP** at `POST /v1/w/{ws}/mcp` + `sig mcp-config`.<br>2. Ship `install.sh` + GitHub Release binaries + `npx @superintelligent/cli` + `/agents.md` + `/llms.txt` + `AgentInstructionsButton`.<br>3. Wire `sig_exec::PreviewRouter` into `sigd` + WebSocket HMR upgrade + `sig wrap --preview-port`.<br>4. Implement `GithubMirror` (GitHub App/PAT fetch + jailed `refs/heads/sig/*` push + receipt-bearing GitHub PR creation on any repo).<br>5. Port `build/hot` `664f9e211..721fa8137` (`D-U02-1` press physics, compressible pill header, `ScopedWorkAnimation`, `FactoryStory`, `EngineeringYear`, `FleetRuntime`, `FleetRoutingExplorer`, `/cofounder`, `/edit` drawer & `@mention` autocomplete). |
| **Wave 2 (`P1` SaaS)** | **Paid Team Product & Multi-Machine Fleet** | 1. OAuth/Passkey accounts + `sig login` browser-to-CLI handoff + Multi-Workspace Orgs + Invite/Member RBAC UI.<br>2. `PostgresWorkspaceStore` + `sig export` / `sig import` CLI.<br>3. **SIG Mesh v2** (`sig runner enroll/start` outbound WS runner pool with macOS/Win-WSL/Linux idle & battery guards).<br>4. Wire `CapabilityGateway` (`keygate`) + `budget_grants` UI + Stripe Checkout/Portal/Webhooks + `plan_tier` enforcement.<br>5. `Tasks & Critical-Path Fleet Schedule` HQ surface + Linear 2-way sync + frontier `@navi` + `"2 approve · 1 block"` vote tallies + Slack/Discord bridges + Python SDK. |
| **Wave 3 (`P2` Moat)** | **Enterprise & Autonomous Organization Platform** | 1. Prover lanes (`dregg` / Lean 4 / Dafny `ProofCheck` receipts + standalone `/prover`).<br>2. Standing cron/webhook `Routines` with `NanoUsd` period budgets.<br>3. Cloud Firecracker microVM pool + browser `@xterm/xterm` live PTY attach.<br>4. Escrowed `NanoUsd` Bounties, per-office Capability ACLs, and Capability Marketplace. |
