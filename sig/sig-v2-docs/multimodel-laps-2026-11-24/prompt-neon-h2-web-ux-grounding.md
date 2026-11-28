# Neon Hyphae Builder H2: Web HQ Core UX Grounding, Token-Leak Closure, & Zero Green-Washing

You are a write-enabled `gemini-4-neon-xhigh` frontend & full-stack systems engineer working in isolated git worktree `/Users/ember/sig/v2-pool/slot-4` on branch `feat/hyphae-web-ux-grounding-and-zero-greenwash` (based at `f1296bd`).

## Hard Rules (`GEMINI.md`)
- **Strict File Cone (pure TS/SolidJS cone — touch ONLY these files so sibling lanes merge with 0 conflicts!):**
  - `packages/sdk/src/client.ts`
  - `apps/web/src/App.tsx`
  - `apps/web/src/runtime/router.ts`
  - `apps/web/src/state/{workspace-context.tsx,slash-commands.ts}`
  - `apps/web/src/components/{WorkspaceShell,HeaderOmnibar,AttachHarnessDrawer,InboxSurface,BriefingDigestCard,BriefingDigestModels,SwimlaneLoomSurface,WorkGraphSurface,ReposPreviewsSurface,TurnTimeTravelPanel,SpeedBugStrip,TerminalComposer,InlineThreadObjects,InlineThreadObjectModels,ContextInspector,GuidedTour}.tsx` (and `.ts` models)
  - `apps/web/test/unit/*.test.ts`
- **Fast Velocity**: Pure TS/Web cone — do NOT run `cargo` or `bb2`! Run `pnpm --filter @superintelligent/sdk build && pnpm typecheck && pnpm test:unit && pnpm -C apps/web build` + Playwright (`npx playwright test test/e2e/loom-a11y-perf.spec.ts test/e2e/attach-harness-mcp.spec.ts` or relevant specs), stage named files, and commit cleanly (`0` model/swarm codenames, `#tooth`, or `Co-Authored-By:`).

## Mission: Wire Every Core Web HQ Action Straight Down to Ground (`neon-hyphae-full-surface-grounding-audit.md` Section 1)
Read `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/neon-hyphae-full-surface-grounding-audit.md` (lines 25–117, 236–249) first!

1. **Close P0 #2 & #3 — Human-Token Leak in `AttachHarnessDrawer`, `InviteDialog` Inversion, & Slug `TenantMismatch`**:
   - **`AttachHarnessDrawer.tsx:32-59, 65-97, 289`**: NEVER paste the human Owner's session bearer token into agent MCP configs! Always mint a dedicated `allowed_kind: 'agent_office'` invite/credential (`createWorkspaceInvite('member', 1, ..., 'agent_office')`), surface invite errors honestly instead of claiming `"using current session token"` when `null`, and invalidate cached invites if revoked/used!
   - **`HeaderOmnibar.tsx:25-34, 138-156` & `workspace-context.tsx:2300-2310`**: Clearly separate **"Invite Human Teammate"** (`allowed_kind: 'human'` when Owner; show clear Owner-required notice if non-Owner) vs **"Invite Coding Agent (`sig join`)"** (`allowed_kind: 'agent_office'`), and use `hq.workspace()?.ws_id ?? client.wsId` (canonical `ws_...`, never URL slug!) in `RecordFact` (`workspace-context.tsx:1400, 2155` & `client.ts:2259`)!
   - **`client.ts:3117`**: Fix `importWorkspaceBundle` to post to `POST /v1/bundles/import` (matching `main.rs:763`, not the disabled `/v1/w/{ws}/bundle/import` stub!).
2. **Close P0 #5 — Kill `TurnTimeTravelPanel` & `SpeedBugStrip` Green-Washing**:
   - **`TurnTimeTravelPanel.tsx:89-91, 263-266, 302-316, 875-878`**:
     1. Remove `?? 'Verified PASS'` at `:876`! When `cmp().forkChecks.coneText` is null, render neutral **`Queued — not yet verified`**; in `summarizeChecks` (`:302-316`), check `exit_code === 0 && failed === 0` (render red failure badge when non-zero!).
     2. Add an **`Execute sandboxed continuation`** checkbox/option passing `execute_continuation: true` (on non-public operator hosts) to `/capsules/:turn/fork` via `client.ts`!
     3. Stop the 1.5s refresh loop (`:89-91`) from yanking `selectedSeq` back to the latest turn while the user has manually scrubbed to an earlier turn!
   - **`SpeedBugStrip.tsx:250-293`**:
     1. Rename/rewire `"Modify & Approve"` to **`"Steer & Hold"`** — send the steer and **NEVER** call `approveMergeEntry` on the unmodified pre-steer `candidate_oid`!
     2. Fix the silent no-op at `:250-269` when `props.receipt === undefined` on a `passive_watch` run (surface clear feedback or fork from latest capsule!).
3. **Wire Real `UpdateThreadTopic` Archiving, `AskHuman` `q_...` Inbox Cards, `⌘K` Server Search, & Surface Fixes**:
   - **`workspace-context.tsx:428-477`**: Dispatch real `WorkspaceCommand::UpdateThreadTopic { thread_id, status: 'archived' | 'open' }` instead of `localStorage`-only archiving!
   - **`InboxSurface.tsx:22-23, 116-123, 157-174, 245` & `BriefingDigestCard.tsx:28-34` & `BriefingDigestModels.ts:315`**: Scan **all** unanswered `ask_human` facts across `store.factsById` (even when `subject_id` is `q_...` rather than a `run_id`!), display `conflict` / `merge_blocked` merge cards on `InboxSurface` instead of hiding them, call `hq.clearPendingBrief()` on Quick-Dispatch submit (`:170`), and hide dev-only `/demo-sprint` button unless `hostCapabilities()?.dev_mode`!
   - **`workspace-context.tsx:1168-1329` (`⌘K` Omnibar & `jumpToEntityToken`)**: Query server `GET /search` (`Tantivy`) alongside local fuzzy matches, wire `File` hits to `jumpToCodeLocation`, parse canonical `@task:`/`@doc:`/`@thread:`/`@run:` tokens (`:2343` & `RichMentionText`), and hide Principal Switcher when `!dev_mode`!
   - **`SwimlaneLoomSurface.tsx:52, 517, 844`**: Remove hardcoded `props.turn.seq > 18` auto-expand, include steers across all threads targeting `activeRun`, and disable the inline steer form on terminal runs (`succeeded`/`failed`/`canceled`)!
   - **`ReposPreviewsSurface.tsx:316-395, 930-933`**: Use typed `hq.client` GitHub identity methods instead of raw `fetch()`, and allow configured isolated preview origins (`*.sigpreview.run` / `*.preview.localhost` / `preview_origin`) in `iframeSrc` instead of blocking cross-origin subdomain previews!
   - **`TerminalComposer.tsx:90-163` + `slash-commands.ts` + `InlineThreadObjects.tsx:798-845`**: Only clear composer draft *after* `await` succeeds, allow `/diff`, `/program`, `/decision` slash commands, route `InlineThreadObjects` `onSteerRun` through `hq.sendSteerToRun` (`POST /runs/:run/steer`), and make `App.tsx` + `router.ts` react to intra-workspace `?surface=`/`?lab=` URL changes!

Verify `pnpm --filter @superintelligent/sdk build && pnpm typecheck && pnpm test:unit && pnpm -C apps/web build` + Playwright specs, commit cleanly, and write `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/neon-h2-web-ux-grounding-report.md`!
