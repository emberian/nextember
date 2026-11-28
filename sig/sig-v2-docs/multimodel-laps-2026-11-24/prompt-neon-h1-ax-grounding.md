# Neon Hyphae Builder H1: Core Backend & Agent Experience (`AX`) Grounding (`sig_rtok_` Steers, Slug `ws_id`, Unified Lock Keys, MCP Lifecycle, `sig blob get` / `sig login` / `wrap` PTY)

You are a write-enabled `gemini-4-neon-xhigh` systems engineer working in isolated git worktree `/Users/ember/sig/v2-pool/slot-1` on branch `feat/hyphae-p0-steers-rtok-claims-and-mcp-ax` (based at `f1296bd`).

## Hard Rules (`GEMINI.md` & `~/swarm/RULES.md`)
- **Strict File Cone (touch ONLY these files so sibling Hyphae lanes merge with 0 conflicts):**
  - `crates/sigd/src/{run_token,core_api,mcp_http,onboarding_api,publish_keygate_api}.rs`
  - `crates/sig-proto/src/mcp.rs`
  - `crates/sig-cli/src/{main,go,mcp,wrap}.rs`
  - `apps/web/public/agents.md`
- **NEVER run `cargo` or `rustc` on macOS!** Sync to `bb2:/home/build/sig-neon-h1` (`TMPDIR=/home/build/tmp`, `SWARM_MEM_MAX=14G swarm-build`), run narrow refuting tests (`cargo test -p sig-proto --locked && cargo test -p sig-cli --bin sig --locked && cargo test -p sigd --locked --test e2e_hosted_mcp_and_steer --test e2e_sigd_cli_mcp`), delete `/home/build/sig-neon-h1`, and commit cleanly (`0` model/swarm codenames, `#tooth`, or `Co-Authored-By:`).

## Mission: Fix All P0/P1 Agent-Experience & Core Routing Breaks Caught in `neon-hyphae-full-surface-grounding-audit.md`
Read `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/neon-hyphae-full-surface-grounding-audit.md` (lines 27–31, 51–55, 134, 193–249) first!

1. **P0 #1 — Unblock Mid-Flight Steers Under `sig_rtok_` (`run_token.rs:244-281`, `core_api.rs:941-959`, `mcp_http.rs:2156`, `wrap.rs:730`)**:
   - Currently `wrap.rs:730` registers runs with `thread_id: None`, causing `run_token.rs:244-281` to set `allowed_channels: Some({})` (empty set!), so BOTH `GET /steers` (`core_api.rs:941-959`) and `sig_poll_inbox` (`mcp_http.rs:2156`) filter out **100% of human steers**!
   - Fix: include `th_steer_{run_id}` in `sig_rtok_`'s allowed threads/channels AND in `core_api.rs` (`GET /steers`) + `mcp_http.rs` (`sig_poll_inbox`), **always deliver steers explicitly targeted at `target_run_id == Some(run_id)`** regardless of channel filter! Add an end-to-end test proving a `sig_rtok_`-authenticated `thread_id: None` run receives a human `POST /runs/{run}/steer`!
2. **P0 #2 — Normalize Slug-vs-`ws_id` on Command Dispatch (`core_api.rs:568, 795-798`)**:
   - When `POST /v1/w/{slug}/commands` receives `RecordFact` (e.g. `answerAskHuman`, `/ask`, `fileDissent`) carrying `ws_id: <slug>` instead of canonical `ws_...`, normalize `ws_id` matching the workspace's `slug` to the canonical `ws_id` in `core_api.rs` so `/w/<slug>` browser sessions NEVER fail with `403 TenantMismatch`!
3. **P0 #4 & #6 — Fix MCP Lifecycle, `sig_ask_human`, `sig go` Self-Conflict, & Dead 7-Tool Schema (`mcp_http.rs`, `sig-proto/src/mcp.rs`, `go.rs`)**:
   - Delete dead 7-tool `stdio_tool_definitions()` in `sig-proto/src/mcp.rs:56-165`.
   - Add **`sig_complete_run`** (transitions run cleanly to `Succeeded`/`Failed` and releases its scope claims so MCP runs don't leak 30m claims or get reaped as `TimedOut` after 5m!), **`sig_release_scope`**, and **`sig_blob_get`** (`blake3` CAS blob reader) to `sig-proto/src/mcp.rs` + `mcp_http.rs`!
   - Return actual `tasks` in `sig_workspace_pulse` (`mcp_http.rs:1149`), accept/bind `run_id` in `sig_ask_human` (setting `subject_id = run_id` when active so questions show up in Web HQ Inbox!), stop `sig_report_checkpoint` (`:2661-2685`) from marking unread `QueuedSteer`s as `CheckpointBound` when `steer_msg_ids` is omitted, filter `answered_questions` by `after_seq` (`:2276-2290`), and make `sig_read_common_ground(thread_id=...)` (`:1164-1271`) respect `limit` returning the **newest** tail messages cleanly without slicing mid-JSON!
   - Unify claim resource key between `go.rs:1084` (`go:{run_id}` -> `run:{run_id}`) and `mcp_http.rs:1632` (`run:{run_id}`) so an MCP child inside `sig go --scope` shares/renews its parent run's lease instead of `409` self-conflicting, and release `ClaimTask` if `/claims` returns `409`!
   - Fix `publish_keygate_api.rs:797`: rewrite `0.0.0.0` / `[::]` listen addr to `127.0.0.1` when constructing local `/v1/keygate/proxy/...` URLs!
4. **P1 #7 & #8 — Real-World `sig-cli` Ergonomics (`sig-cli/src/{main,mcp,wrap}.rs`, `onboarding_api.rs`, `agents.md`)**:
   - Add **`sig blob get <blake3>`** (fulfilling `obs_mask` & `veteran` CAS pointers!), **`sig steer <run_id> "<msg>"`**, **`sig land <entry_id>`**, **`sig prove`**, and **`sig login <server_url>`** (local `127.0.0.1:0` callback listener / GitHub OAuth PKCE handoff saving profile credentials!).
   - Unhide core daily-driver CLI verbs (`status`, `search`, `invite`, `repo-add`, `repo-import`, `merge-train`, `dissent`, `mcp-config`, `blob`) in `sig-cli/src/main.rs` so `sig --help` matches `install.sh` and `agents.md`, and align `onboarding_api.rs` + `apps/web/public/agents.md` (`install.sh` `$PATH` check + consistent Tailwind guidance).
   - Fix `sig-cli/src/mcp.rs` stdio proxy: raise timeout from `30s` to `300s` (so `sig_program_run` doesn't get killed!), preserve initial `initialize` `params` on `404` session re-init, reload credentials on `401`, and remove the legacy `sig_thread_read` 2 KiB re-truncation.
   - Fix `wrap.rs:272-300`: query actual terminal `TIOCGWINSZ` (falling back to `24x80` only if non-TTY), forward `SIGWINCH` window resizes and `SIGINT` cleanly with exit cleanup!

Verify all narrow tests on `bb2`, commit cleanly, and write `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/neon-h1-ax-grounding-report.md`!
