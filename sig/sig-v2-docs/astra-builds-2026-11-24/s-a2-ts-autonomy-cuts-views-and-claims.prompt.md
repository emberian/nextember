# Astra Deep-Craft Build S-A2: Retire Fixed-Function Rust Orchestrators Into `.ts` Programs, Event-Backed `#claims` Queueing (`M1`), & Agent CLI/MCP Access to Cuts & Views

You are working in isolated git worktree `/Users/ember/sig/v2-pool/slot-3` on branch `astra/s-a2-retire-rust-campaigns-sprint-navi-to-ts`.

## Hard Rules (`GEMINI.md` & `~/swarm/RULES.md`)
- **NEVER run `cargo` or `rustc` on macOS!** Sync via `rsync` to `bb2:/home/build/sig-astra-sa2` (`TMPDIR=/home/build/tmp`, `SWARM_MEM_MAX=14G swarm-build`), run narrow refuting checks/tests there, and delete `/home/build/sig-astra-sa2` when done. Run `pnpm --filter @superintelligent/sdk build && pnpm typecheck && pnpm test:unit` locally.
- **Zero Public Hygiene Leaks**: No internal swarm/model codenames (`astra`, `fable`, `carbon`, `neon`, `stage2`, `wave`, `shard`, `trench`, `tokeman`), no `#tooth` strings, no `Co-Authored-By:` trailers, and never `git add -A` or `git stash`.

## Context & Problem Statement
Read `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/fable-post-meadows-1-autonomy-loom-cockpit.md` (lines 52–70, 99–145) first!

`claude-fable-5-2`'s audit caught three major architectural gaps where `sig-v2` didn't live up to its reflective TypeScript & multiplayer Loom ideals:
1. **Hardcoded Rust Orchestration Bloat (`Cuts C, D, E` — ~4,000+ LOC)**: `campaign_api.rs`, `sprint_api.rs`, and `navi_api.rs` still run bespoke Rust state machines (with 4 different crash-recovery schemes!) because `ProgramHost` lacked `ctx.pollSteers`, `ctx.upsertTask`, `ctx.claimScope`, and Keygate-metered `ctx.completePrompt`.
2. **Agents Are Blind to `@seq` Cuts & Moldable Views**: The Zulip `@seq` Cut Links (`/cuts/:seq`, `move-messages`, `graft`) and Moldable Views (`/views`, `/views/eval`) have **zero CLI subcommands and zero MCP tools** — only humans in a browser can use them!
3. **`M1` Scope-Claim Refusal Creates Ghost Runs Without a Queue**: When `ClaimTable::acquire` refuses an overlapping scope, the claimant's run sits registered with zero paths and zero visibility instead of transitioning cleanly to `WaitingInput` (`queued` behind the holder in `#claims > <repo>/<glob>` and returning the disjoint remainder so non-overlapping work can proceed without a mainframe lock wall!).

## Mission
1. **Upgrade `ProgramHost` (`crates/sig-programs/src/host.rs` + `crates/sigd/src/programs_api.rs`) & Dissolve Hardcoded Rust Loops**:
   - Add `ctx.pollSteers`, `ctx.upsertTask`, `ctx.claimScope`, and Keygate-metered single-turn `ctx.completePrompt` to `ProgramHost` (journaled deterministically!).
   - Express `@navi` (`navi-steward.ts` reactive trigger) and multi-round Builder↔Reviewer campaigns (`adversarial-sendback-campaign.ts`) cleanly over `sig-programs`, contracting duplicated orchestration loops in `navi_api.rs` and `campaign_api.rs` while keeping existing HTTP routes & E2E wire contracts 100% compatible!
   - Also make Git `.sig/programs/*.ts` and `.sig/views/*.ts` authoritative on `default_branch` (resolving live `(repo_id, path, blob_oid)` on `default_branch` advance rather than freezing stale copies in SQLite forever — Fable Lap 1 line 68 & 144!).
2. **Give Agents First-Class CLI & MCP Access to Cuts & Moldable Views**:
   - Add `sig cut <seq_or_uri>` & `sig view {ls, eval, put}` in `crates/sig-cli` and `sig_cut_get` & `sig_view_eval` on MCP (`crates/sig-proto/src/mcp.rs` + `crates/sigd/src/mcp_http.rs`) so agents can time-travel `@seq` workspace cuts and run `<5ms` read-only Moldable Views over `CodeMirror` + `TraceMirror`!
3. **Solve `M1` Without a Lock Wall (`core_api.rs` / `mcp_http.rs` / `claims`)**:
   - Unify scope-claim acquisition (`Fable Cut F`), reap expired/dead run leases on HTTP acquire as well as MCP pulse, and on `ScopeConflict`: post a structured topic entry in `#claims > <repo>` naming requester, holder, overlapping globs, and `disjoint_remainder_globs`, transition the blocked run cleanly to `WaitingInput` (never a ghost `Running` row!), and notify the first queued waiter's inbox when the holder releases!
4. **Verify & Document**:
   - Verify narrow tests on `bb2` (`sig-programs`, `sig-cli`, `e2e_multi_model_campaign`, `e2e_programs`, `e2e_hosted_mcp_and_steer`) + local `pnpm typecheck && pnpm test:unit`, commit cleanly, and write `/Users/ember/sig/sig-v2-docs/astra-builds-2026-11-24/s-a2-ts-autonomy-cuts-views-and-claims.md`!
