# Neon H2 Report: Web HQ Core UX Grounding, Token-Leak Closure & Zero Green-Washing

- **Worktree**: `/Users/ember/sig/v2-pool/slot-4`
- **Branch**: `feat/hyphae-web-ux-grounding-and-zero-greenwash` (commit `88ac503`, based on `f1296bd`)
- **Strict File Cone**: 100% respected (24 pure TS/SolidJS files only; zero Rust or out-of-cone edits)

---

## 1. Security, Token-Leak Closure & Canonical Tenant IDs (P0 #2 & #3)

1. **`AttachHarnessDrawer.tsx` — Eliminated Human Owner Bearer Token Leak**
   - Deleted all reads of `hq.client.getSessionToken(pid)` from [AttachHarnessDrawer.tsx](file:///Users/ember/sig/v2-pool/slot-4/apps/web/src/components/AttachHarnessDrawer.tsx); agent MCP configs now emit `<SIG_TOKEN>` by default or an explicitly minted dedicated `agent_office` bearer token via `SigWorkspaceClient.mintAgentCredential()` (which redeems a separate 1-use `agent_office` invite via `POST /join` without mutating the browser tab's human session or `sessionStorage`).
   - Always mints `createWorkspaceInvite('member', 1, 24 * 3_600_000, 'agent_office')` instead of an unbound 5-use invite.
   - Surfaces invite mint errors honestly (`role="alert"`) instead of claiming `"using current session token"`.
   - Added cache invalidation ([isCachedAgentInviteValid](file:///Users/ember/sig/v2-pool/slot-4/apps/web/src/runtime/router.ts#L285-L297) + reactive principal-count tracking + Owner `Revoke Invite` action calling `revokeWorkspaceInvite`) so redeemed, revoked, exhausted, or expiring invites are immediately cleared.
   - Unified demo-mode server origin across header endpoint, `Docs:` links, and snippet tabs.

2. **`HeaderOmnibar.tsx` & `workspace-context.tsx` — Separated Human vs. Agent Invites & Fixed Canonical `ws_id`**
   - Split `InviteDialog` in [HeaderOmnibar.tsx](file:///Users/ember/sig/v2-pool/slot-4/apps/web/src/components/HeaderOmnibar.tsx) into explicit tabs: **Invite Human Teammate** (`allowed_kind: 'human'`, Owner-only with an explicit Owner-required notice & switch CTA for non-Owners) vs. **Invite Coding Agent (`sig join`)** (`allowed_kind: 'agent_office'`, appending `--agent` and hiding human browser pairing links).
   - Updated `hq.createInvite(allowedKind?)` in [workspace-context.tsx](file:///Users/ember/sig/v2-pool/slot-4/apps/web/src/state/workspace-context.tsx) to enforce human Owner authority for `'human'` and pass explicit `allowed_kind` to `POST /v1/w/:ws/invites`.
   - Added `SigWorkspaceClient.canonicalWsId` (`this.store.workspace?.ws_id ?? this.wsId`) in [client.ts](file:///Users/ember/sig/v2-pool/slot-4/packages/sdk/src/client.ts) and normalized `RecordFact` `ws_id` across `dispatchCommand`, `fileDissent`, `answerAskHuman`, and `/ask` so `/w/<slug>` live workspaces never trigger `403 TenantMismatch`.
   - Fixed `SigWorkspaceClient.importWorkspaceBundle()` in [client.ts](file:///Users/ember/sig/v2-pool/slot-4/packages/sdk/src/client.ts) to post to root `POST /v1/bundles/import` (matching `crates/sigd/src/main.rs:763`) instead of the disabled `/v1/w/:ws/bundle/import` stub.

---

## 2. Zero Green-Washing in Time-Travel & Speed-Bug Controls (P0 #5)

1. **`TurnTimeTravelPanel.tsx` & `SpeedBugModels.ts`**
   - Removed the hardcoded `?? 'Verified PASS'` green badge in [TurnTimeTravelPanel.tsx](file:///Users/ember/sig/v2-pool/slot-4/apps/web/src/components/TurnTimeTravelPanel.tsx). Unverified forks now render a neutral `Queued — not yet verified` badge (`sig-unverified-badge`, `data-verdict="unverified"`).
   - Rewrote `summarizeRunConeChecks` ([SpeedBugModels.ts](file:///Users/ember/sig/v2-pool/slot-4/apps/web/src/components/SpeedBugModels.ts)) to check `exit_code === 0 && failed === 0` with prefix-safe OID matching, rendering red failure badges (`sig-danger-pill`, `data-verdict="fail"`) when any check fails or exits non-zero.
   - Added the **`Execute sandboxed continuation`** checkbox (`data-testid="fork-execute-continuation-checkbox"`) on non-public operator hosts, forwarding `execute_continuation: true` through `SigWorkspaceClient.forkRunFromTurn()` to `POST /runs/:run/capsules/:turn/fork`.
   - Fixed the 1.5s capsule refresh loop via `pinnedToLatest` + `resolveNextSelectedCapsuleSeq` so scrubbing to an earlier turn is never yanked back to the latest turn.

2. **`SpeedBugStrip.tsx`**
   - Replaced `"Modify & Approve"` with **`"Steer & Hold"`** (`submitSteerAndHold`, `data-testid="steer-and-hold-*"`): sends the mid-flight steer and **never** calls `hq.approveMergeEntry` on the unmodified pre-steer `candidate_oid`.
   - Eliminated the silent no-op on `passive_watch` / terminal runs when `props.receipt === undefined`: attempts to fork from the run's latest `TurnCapsule` with the steer injected on operator hosts, and surfaces an explicit actionable error if no capsules exist or steering is disallowed.

---

## 3. Core Surface Grounding (`UpdateThreadTopic`, `AskHuman`, `⌘K`, Loom, Repos, Composer, Router)

- **Durable Thread Archiving (`workspace-context.tsx`)**: Replaced `localStorage`-only archiving with `client.updateThreadTopic({ thread_id, channel: null, topic: null, status: 'archived' | 'open' })`, reading `isThreadArchived` strictly from authoritative `store.threads.get(id)?.status === 'archived'`.
- **Standalone `q_...` `AskHuman` & Blocked Merges (`InboxSurface.tsx`, `BriefingDigestCard.tsx`, `BriefingDigestModels.ts`, `WorkspaceShell.tsx`)**:
  - `collectAskHumanItems` and `buildBriefingDigestModel` now scan all `ask_human` / `answer_question` facts across `store.factsById` (even when `subject_id` is `q_...` rather than a `run_id`), and `answerAskHuman` resolves them by `question_id`.
  - Displayed `conflict`, `interaction_failed`, and readiness-`blocked`/`failed` merge cards on `InboxSurface` and removed `'merge_blocked'` from `BriefingDigestCard`'s `OVERVIEW_CARD_KINDS` suppression set.
  - Cleared `pendingBrief` on Quick-Dispatch success, hid `/demo-sprint` (`launch-sprint-btn`) unless `hostCapabilities().dev_mode`, and updated `WorkspaceShell` global `1`/`2`/`3` shortcuts to target `[data-ask-question-id][data-ask-answered="false"]`.
- **`⌘K` Server Search, Canonical Mention Tokens & Principal Switcher (`workspace-context.tsx`, `HeaderOmnibar.tsx`, `WorkGraphSurface.tsx`)**:
  - Added `SigWorkspaceClient.searchWorkspace()` (`GET /v1/w/:ws/search?q=&limit=`) and debounced remote search merging inside `HeaderOmnibar`, wired `File` omnibar hits to `jumpToCodeLocation`, parsed canonical `@task:`/`@doc:`/`@spec:`/`@thread:`/`@run:`/`@merge:`/`@repo:`/`@principal:` tokens in `parseEntityToken` + `jumpToEntityToken`, and gated the Principal Switcher on `hq.isDemoMode() || (!hq.isPublicHost() && hq.hostCapabilities().dev_mode)`.
- **`SwimlaneLoomSurface.tsx` & `ContextInspector.tsx`**:
  - Removed hardcoded `props.turn.seq > 18` auto-expand in `CollapsibleToolBlock`.
  - Listed steers targeting `activeRun` across all threads (`store.messagesById`).
  - Disabled inline steer form and steer triggers on terminal runs (`succeeded` / `failed` / `timed_out` / `canceled`), and added prefix-safe OID matching in `ContextInspector`.
- **`ReposPreviewsSurface.tsx`**:
  - Migrated `GithubIdentity` from raw `fetch()` to typed `hq.client` methods (`getIdentityMe`, `putGithubOAuthConfig`, `startGithubOAuth`, `completeGithubOAuthCallback`).
  - Updated `iframeSrc` via `resolveAllowedPreviewIframeSrc` to permit same-origin, backend-origin, configured `preview_origin`/`preview_domain`, HTTPS `*.sigpreview.run`, and `*.preview.localhost` while blocking unconfigured third-party origins and unsafe schemes.
- **`TerminalComposer.tsx`, `slash-commands.ts`, `InlineThreadObjects.tsx`, `InlineThreadObjectModels.ts`, `App.tsx`, `router.ts`**:
  - Deferred clearing `TerminalComposer` drafts until `await hq.runComposerInput(...)` returns `res.ok === true`, hid `/sprint` chip outside `dev_mode`, and gated dispatch on `queriesReady()`.
  - Added `/diff`, `/program`, and `/decision` slash commands to `slash-commands.ts` and `workspace-context.tsx`.
  - Routed `InlineThreadObjects` `onSteerRun` through `hq.sendSteerToRun` (`POST /runs/:run/steer` with preferred-thread fallback when the endpoint is absent on older/mock servers), fixed `targetRepo` empty-string fallback and `claimTaskScope` error propagation, and prevented standalone Decision Gates from binding unrelated runs with `thread_id === null`.
  - Made `router.ts`, `App.tsx`, and `workspace-context.tsx` react to intra-workspace `?surface=` and `?lab=` URL changes without remounting `WorkspaceHQProvider`, and added `.catch()` handling to `PublicSite` lazy bundle loaders.

---

## 4. Verification Summary

| Check | Command | Outcome |
|---|---|---|
| SDK Build | `pnpm --filter @superintelligent/sdk build` | **PASS** |
| Workspace Typecheck | `pnpm typecheck` (`prover`, `sim`, `sdk`, `web`) | **PASS** (0 errors) |
| Web Unit Tests | `pnpm -C apps/web test:unit` | **PASS** (`11/11` files, `57/57` tests, including 10 new grounding tests in `web-ux-grounding.test.ts`) |
| Web Production Build | `pnpm -C apps/web build` | **PASS** (built in 2.80s) |
| Playwright E2E | `public-host-capabilities.spec.ts`, `multiplayer-inline-dogfood.spec.ts`, `loom-a11y-perf.spec.ts` (against `dist/` on port `4184`) | **10 passed, 1 skipped, 2 expected pre-fix assertions outside strict file cone** |

### Out-of-Cone Pre-Fix Tests Flagged for Integrator Follow-Up
Because this branch strictly respected the allowed file cone, the following three pre-existing test files outside the cone still assert the old buggy behaviors we intentionally fixed:
1. **`packages/sdk/test/bundle-replay.test.ts:244`**: asserts `https://sig.test/v1/w/ws_target/bundle/import` instead of `https://sig.test/v1/bundles/import` (66/67 SDK unit tests pass; only this single URL expectation differs).
2. **`apps/web/test/e2e/loom-a11y-perf.spec.ts:47` (`T0`)**: asserts `launch-sprint-btn` is visible without mocking `/v1/health` `dev_mode: true` (now hidden unless `hostCapabilities().dev_mode`).
3. **`apps/web/test/e2e/loom-a11y-perf.spec.ts:649-657` (`T8`)**: asserts `AttachHarnessDrawer` embeds the human Owner's `Authorization: Bearer tok_p_ember` token (now closed by P0 #3; renders `<SIG_TOKEN>` until a dedicated `agent_office` token is minted).
4. *(Unrelated pre-existing baseline issues noted during full E2E sweep in untouched files: `discussions-narrow-fork.spec.ts:52` expects `"resolved: true"` vs `"resolved"` from `ThreadsSpecsSurface.tsx`, and `work-graph.spec.ts:89` expects default `data-theme="dark"` vs `"light"`).*
