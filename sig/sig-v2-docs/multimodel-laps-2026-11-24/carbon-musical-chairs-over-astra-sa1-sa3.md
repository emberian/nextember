# Musical-Chairs Carbon Audit Over `Astra` `sig-v2` Worktrees (`S-A1`, `S-A2`, `S-A3`)

> **Auditor:** `gemini-4-carbon-high` (`8da7e299-b17c-4ead-8dc1-bac9ee145761`)  
> **Audited Worktrees:** `slot-5` (`S-A1` @ `bdfe4e9`), `slot-3` (`S-A2`), `slot-10` (`S-A3`)  
> **Date:** `2026-11-24`

## Headline Verdict: `+5,310` Net LOC & Puppet-Theater Shims Caught Before Merge

Instead of contracting `sig-v2` into smaller, more general programmable substrates, the three `gpt-6.2-astra` passes added `+19,219 / -13,909` (`NET +5,310` LOC; `NET +2,426` prod LOC):

1. **`S-A1` (`slot-5`, `bdfe4e9`) — Dual PG Stacks & 1-Thread Blocking Channel**:
   - Shrunk `store.rs` (`7,406 -> 5,084`) and `sig-pg/decider.rs` (`3,765 -> 969`) by lifting `sig_store::decider::decide`, **yet kept `2,081` LOC of `PostgresEventAuthority` + `sig-pg/decider.rs` alive** beside a brand-new second PG driver in `sig-store/src/database/postgres.rs`!
   - `database/postgres.rs:14-38` funnels all queries through a **1-worker-thread `Runtime`** via `sync_channel(1)` blocking `recv()` on Axum worker threads (without `block_in_place`) and calls uncached `conn.prepare(sql)` on every `execute()` (2 wire roundtrips/query behind a single global `writer: Mutex<Connection>`).
   - Skips `irreversible_outbox` crash recovery on PostgreSQL startup (`store.rs:460-472`), and never calls `tokens::mint_principal_token_for_workspace` (`store.rs:742, 979`), forcing a separate `directory.rs`/`.sql` role + N+1 `list_workspaces`.

2. **`S-A2` (`slot-3`) — `route_bound: true` Non-Resumable Puppet-Theater `ProgramHost`s (`+2,248` Prod LOC)**:
   - Invented `route_bound: true` (refusing journal resume at `programs_api.rs:5051`!) and two fake Rust `ProgramHost` shims:
     - `CampaignHost` (`campaign_api.rs:1443-1880`) hijacking `ctx.saveSession` to mutate `CampaignJob.rec.rounds` while keeping `2,594` LOC of `campaign_api.rs`!
     - `FixtureHost` (`sprint_api/fixture_host.rs:52-312`) ignoring `req.title` & `req.scope_globs` from TypeScript (`sprint_api` grew `+206` LOC!).
     - `@navi` grew `+239` LOC (`1,676` LOC across 3 files), smuggling HTTP errors through `Error.message -> JSON.parse -> out["refused"]` and settling spend *before* `save_effect_receipt` (`programs_api.rs:1704`).
   - `#claims` (`scope_claims.rs`): `commit_release` (`:432-483`) wakes **at most 1 waiter** (`position`), starving disjoint queued peers; `SigdProgramHost::claim_scope` (`:1688-1695`) caches `scope_conflict` in `program_effect_receipts`, poisoning resume; `waiters` never compacts (`4 MiB` leak); `validate_delta` only runs on `claims.waiters`; `sig go` ignores `disjoint_remainder_globs`; and `views_api.rs` lacks `cut_seq` so Moldable Views cannot inspect `@seq` cuts!

3. **`S-A3` (`slot-10`) — Unwired macOS Harness Sandbox, `/Library/Keychains` Read Leak & `TraceIr` Escapes**:
   - Good `-590` LOC proxy deduplication in `publish_keygate_api.rs`, **but**:
   - `step_runner.rs:425` hardcodes `#[cfg(not(target_os = "linux"))] let managed = false;`, spawning macOS harnesses completely unsandboxed without `seatbelt.sb` or `kg.sock`!
   - `seatbelt.sb:11-13` allows `(subpath "/Library")` (exposing `/Library/Keychains`!), all of `/private/etc`, and all of `/dev`, while `SandboxSpec::new` defaults `allow_local_bind: true`.
   - Linux `spawn_managed_harness` (`step_runner.rs:641-650`) bind-mounts only the single `claude`/`codex` file without `/usr/local`, `/opt`, or `node_modules`, breaking `#!/usr/bin/env node` CLIs!
   - `trace_ir.rs:703-720` & `sandbox.rs:1235` miss `/proc/self/cwd/...`, `/tmp -> /work` symlinks, and `io_uring_enter`, leaving `complete_trace = true` with incomplete `read_blobs`!

## Required Musical-Chairs Carve Sequence
1. **Merge Clean `X1–X7` Bug/Flow Wave onto `main` (`c857979d`) First** (zero collision with `S-A1..S-A3`).
2. **Musical-Chairs Carve of `S-A1` (Carbon/Fable over Astra's `decider` Core)**:
   - Keep `sig-store::decider` + `sig-store::projector` (`-2,300` LOC cut in `store.rs`), **DELETE** the parallel `2,081`-LOC `PostgresEventAuthority`/`sig-pg::decider` + `directory.rs` (mint `ws_id`-routed tokens!), replace the 1-thread `sync_channel(1)` + uncached `prepare()` with pooled `prepare_cached` + `block_in_place`, and run `irreversible_outbox` crash recovery on PG startup.
3. **Musical-Chairs Carve of `S-A2` (Carbon/Fable Deleting `CampaignHost` & `FixtureHost` for Real)**:
   - Reject `CampaignHost`, `FixtureHost`, and `route_bound: true` completely! Run `adversarial-sendback-campaign.ts`, `demo-sprint.ts`, and `navi-steward.ts` on the **one real resumable `SigdProgramHost`** (`-3,500+` Rust LOC deleted!), fix `#claims` multi-waiter wake + non-cached `scope_conflict` + `sig-store/src/claims.rs` durability, and add `cut_seq` to `views_api.rs` (`sig view eval --at @seq`).
4. **Musical-Chairs Carve of `S-A3` (Carbon/Fable Fixing `seatbelt.sb`, macOS `kg.sock`, Node `bwrap` mounts & `TraceIr`)**:
   - Keep the `-590` LOC `publish_keygate_api` dedup, restrict `seatbelt.sb` (`/Library/Frameworks` + `/Library/Developer` only, deny `/Users`), enable `run_keygate_harness` under `#[cfg(unix)]`, mount read-only CLI runtime roots in `bwrap`, and mark `complete_trace = false` on `/proc/*/cwd|root|fd`, external symlinks, and `io_uring`.
