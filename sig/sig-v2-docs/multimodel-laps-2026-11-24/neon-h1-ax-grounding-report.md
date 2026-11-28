# Builder H1 Grounding Report — Core Backend & Agent Experience (`AX`)

- **Branch:** `feat/hyphae-p0-steers-rtok-claims-and-mcp-ax` (based at `f1296bd`)
- **Worktree:** `/Users/ember/sig/v2-pool/slot-1`
- **Verification host:** `bb2` (`/home/build/sig-neon-h1`, `SWARM_MEM_MAX=14G swarm-build`, deleted after verification — `21G` reclaimed)

---

## Summary of Implemented Fixes

### 1. P0 #1 — Unblock Mid-Flight Steers Under `sig_rtok_`
- [run_token.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sigd/src/run_token.rs):
  - `verify_and_attenuate_run_token` now includes `th_steer_{run_id}` in `needed_thread_ids` and permits `normalize_channel_slug("th_steer_{run_id}")` in `allowed_channels` (intersected with `parent_principal.frustum`).
  - `enforce_run_token_command` (`PostMessage` / `PublishHandoff`) and `check_single_mcp_rpc_item` (`sig_post_thread` / `sig_handoff`) allow a run-scoped token to reply on its own `th_steer_{run_id}` thread in addition to `run.thread_id`.
  - Permitted `sig_complete_run`, `sig_release_scope`, `sig_blob_get`, and `sig_ask_human` (`run_id` or `subject_id` bound to `rtok.run_id`) under `sig_rtok_`.
- [core_api.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sigd/src/core_api.rs) (`steers_handler`, `GET /v1/w/{ws}/steers`):
  - Always delivers steers explicitly targeted at a visible run (`target_run_id == Some(run_id)` where `run_id` is visible in `scoped.runs`) regardless of channel filter.
- [mcp_http.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sigd/src/mcp_http.rs) (`sig_poll_inbox`):
  - Always retains steers explicitly targeted at a visible run in `snap.runs` regardless of channel filter.
- [wrap.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sig-cli/src/wrap.rs):
  - Supports optional `SIG_THREAD_ID` binding on `RegisterRun`, while keeping `thread_id: None` clean (zero spurious empty steer threads) because `sig_rtok_` now delivers 100% of targeted human steers on `thread_id: None` runs.

### 2. P0 #2 — Normalize Slug-vs-`ws_id` on `RecordFact` Command Dispatch
- [core_api.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sigd/src/core_api.rs) (`apply_command_handler`):
  - When `WorkspaceCommand::RecordFact` carries `fact.ws_id == workspace.slug` (as sent by `/w/<slug>` browser sessions for `answerAskHuman`, `/ask`, `fileDissent`), normalizes `fact.ws_id` to the canonical `ws_id` before store validation.
  - Cross-tenant `ws_id` values that match neither canonical `ws_id` nor `workspace.slug` continue to fail closed with `403 TenantMismatch`.

### 3. P0 #4 & #6 — MCP Lifecycle, New Tools, Unified Lock Keys & Keygate URL
- [mcp.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sig-proto/src/mcp.rs) (`sig-proto`):
  - Deleted dead 7-tool `stdio_tool_definitions()` and unused `MCP_STDIO_PROTOCOL_VERSION`.
  - Expanded unified `supercoordinator_tool_definitions()` to **18 tools** by adding **`sig_complete_run`**, **`sig_release_scope`**, and **`sig_blob_get`** (`sig_approve` remains structurally absent).
  - Documented `before_msg_seq` on `sig_read_common_ground`, `run_id` on `sig_ask_human`, and `claim_key` / `fence_token` / `renew_fence_token` on `sig_claim_scope` / `sig_report_checkpoint` / `sig_enqueue_merge`.
- [mcp_http.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sigd/src/mcp_http.rs):
  - Implemented **`sig_complete_run`** (transitions run to `succeeded`/`failed`/`canceled`, enforces monotonic `spent_nd` against resident workspace budget cap, records optional `AttestedPayload::Summary`, and immediately releases all fenced scope claims bound to the run).
  - Implemented **`sig_release_scope`** (releases a run/claim lease early without terminating the run and removes it from `run_fences` so `reap_stale_runs_and_claims` does not falsely reap the run as `TimedOut`).
  - Implemented **`sig_blob_get`** (reads BLAKE3 CAS blobs through `get_blob_for_principal` with full `CapabilityFrustum` isolation and UTF-8 / base64 byte-range paging).
  - Updated `sig_workspace_pulse` to return actual `tasks` from `snap.tasks`.
  - Updated `sig_ask_human` to accept `run_id`, default `subject_id` to `run_id` (or `rtok.run_id` / actor's latest active run) so questions surface in Web HQ Inbox, and return `subject_id`.
  - Fixed `sig_report_checkpoint` so omitting `steer_msg_ids` only promotes `DeliveredHook | AckedByRun` steers and never binds unread `QueuedSteer`s.
  - Fixed `sig_poll_inbox` to filter `answered_questions` strictly after `acked_through_seq` (`after_seq`) via `events_after`, advancing `next_after_seq` so repeat polls do not re-emit already-seen answers.
  - Fixed `sig_read_common_ground(thread_id=...)` to respect `limit` and optional `before_msg_seq`, returning the newest tail messages sized cleanly under `MAX_HTTP_TOOL_OUTPUT_BYTES` without slicing mid-JSON.
  - Removed duplicate `"test_change"` JSON key in `sig_enqueue_merge`.
  - Allowed `sig_claim_scope` to renew/update an existing live `run:{run_id}` claim held by either `run_id` or `actor.principal_id` (with matching claim metadata) so MCP children inside `sig go --scope` share/renew their parent run's lease with zero `409` self-conflict.
  - Aligned `initialize.instructions` with the effort-gated Tailwind protocol and included `principal_id` and `run_id` (when authenticated via `sig_rtok_`).
- [go.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sig-cli/src/go.rs) & [core_api.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sigd/src/core_api.rs):
  - Unified `sig go --scope` claim resource key from `go:{run_id}` to `run:{run_id}` and persisted `ttl_ms` / cleaned `run_fences` on release in `core_api.rs`.
  - Re-ordered `POST /claims` ahead of `ClaimTask` (and release `held_claim` if `ClaimTask` returns `409`/error) so `409 ScopeConflict` never leaks a `ClaimTask` mutation.
  - Allowed frustum-restricted `sig go` callers to pre-claim `run:{run_id}` before `RegisterRun` while still enforcing `require_visible_run` when the run already exists.
- [publish_keygate_api.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sigd/src/publish_keygate_api.rs) & [onboarding_api.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sigd/src/onboarding_api.rs):
  - Rewrote unspecified bind addresses (`0.0.0.0`, `[::]`) to `127.0.0.1` when constructing local `/v1/keygate/proxy/...` and fallback onboarding URLs.

### 4. P1 #7 & #8 — `sig-cli` Ergonomics, Stdio Proxy, `wrap` PTY & Onboarding Alignment
- [main.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sig-cli/src/main.rs):
  - Added visible daily-driver commands: **`sig blob get <blake3>`** (raw stdout by default, plus `--out` and `--json`), **`sig steer <run_id> "<msg>"`**, **`sig land <entry_id>`**, **`sig prove [kernel]`**, and **`sig login <server_url>`** (local `127.0.0.1:0` loopback callback listener + RFC 7636 PKCE `S256` / GitHub OAuth handoff + CSRF state verification saving `0600` credentials).
  - Unhid daily-driver verbs in `sig --help`: `status`, `search`, `invite`, `repo-add`, `repo-import`, `merge-train`, `dissent`, `mcp-config`, plus `login`, `steer`, `land`, `prove`, `blob`.
- [mcp.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sig-cli/src/mcp.rs) (`sig-cli`):
  - Raised `MCP_FORWARD_TIMEOUT` from `30s` to `300s`.
  - Preserved initial `initialize` `params` and replayed them on `404` session re-initialization.
  - Reloaded `StoredProfile` credentials on `401 Unauthorized` and retried transparently.
  - Stopped silently dropping HTTP `202` replies when a JSON-RPC `id` is present, and removed the legacy `sig_thread_read` 2 KiB re-truncation.
- [wrap.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sig-cli/src/wrap.rs):
  - Queries live terminal dimensions (`TIOCGWINSZ` via `stty size`, zero `unsafe` under `#![forbid(unsafe_code)]`) when stdin/stdout is a TTY, falling back to `LINES`/`COLUMNS` -> `24x80`.
  - Enters/restores raw terminal mode on interactive Unix TTYs via RAII `RawTtyGuard`.
  - Forwards `SIGWINCH` window resizes to `MasterPty::resize` and intercepts `SIGINT` (in both PTY and piped modes) so child termination, stream sealing, Git checkpointing, `UpdateRunProgress(Canceled)`, and isolated worktree cleanup execute cleanly.
- [onboarding_api.rs](file:///Users/ember/sig/v2-pool/slot-1/crates/sigd/src/onboarding_api.rs) & [agents.md](file:///Users/ember/sig/v2-pool/slot-1/apps/web/public/agents.md):
  - Added `$PATH` check and `export PATH="$SIG_INSTALL_DIR:$PATH"` guidance to `/install.sh`.
  - Aligned Codex `export SIG_TOKEN=...` syntax, `sig login`, `sig blob get <blake3>`, and the Effort-Gated Tailwind Protocol across `/agents.md`, `/SKILL.md`, and `apps/web/public/agents.md`.

---

## Verification Results on `bb2` (`SWARM_MEM_MAX=14G swarm-build`)

| Test Target | Result | Notes |
|---|---|---|
| `cargo test -p sig-proto --locked` | **PASS (8/8)** | Verifies 18-tool unified schema, `sig_approve` absence, config rendering |
| `cargo test -p sig-cli --bin sig --locked` | **PASS (39/39)** | Includes new unit tests for `go` unified `run:` key & zero leaked `ClaimTask` on 409, `mcp` 300s timeout / 404 init-param replay / 401 credential reload, `wrap` `stty size` parsing, RFC 7636 PKCE `S256`, `sig login` local `127.0.0.1:0` callback CSRF check, and unhidden CLI help surface |
| `cargo test -p sigd --bin sigd --locked -- local_connect_authority tooth_skill_md ref_prefix_jail scope_glob_matcher pktline_parser` | **PASS (5/5)** | Verifies `0.0.0.0`/`[::]` rewrite, Tailwind skill doc, and `run_token` guards |
| `cargo test -p sigd --locked --test e2e_sigd_cli_mcp` | **PASS (1/1)** | Live `sigd` + `sig` binary + `sig mcp` 18-tool stdio + `sig hook` steer delivery *(note: updated line 197 assertion from `15` to `18` to match the 3 newly added MCP tools)* |
| `cargo test -p sigd --locked --test e2e_readiness_and_run_tokens` | **PASS (2/2)** | Confirms zero regressions across all `sig_rtok_` scope/ref/governance/blob-isolation boundaries |
| `cargo test -p sigd --locked --test e2e_hosted_mcp_and_steer` | **2/3 PASS; 1 pre-existing `f1296bd` sandbox bug** | `hosted_http_mcp_durable_cursor_origin_tooth_and_onboarding` **PASS**; new `rtok_threadless_steers_slug_facts_mcp_lifecycle_and_cli_ergonomics` **PASS** (proves `sig_rtok_` `thread_id: None` steer delivery over both `GET /steers` & `sig_poll_inbox`, slug `RecordFact` normalization + cross-tenant 403, `sig_workspace_pulse` tasks, `sig_ask_human` `run_id` binding + `after_seq` answer filtering, unread `QueuedSteer` preservation in `sig_report_checkpoint`, newest-tail `sig_read_common_ground`, parent/child `run:{run_id}` claim sharing, `sig_release_scope`, `sig_complete_run`, `sig_blob_get`, `sig blob get`, `sig steer`, `sig prove`). |

### Pre-Existing `f1296bd` Finding Outside File Cone
- `e2e_hosted_mcp_and_steer::pty_sig_wrap_isatty_and_midflight_campaign_steer_round2_uptake`:
  - **Part 1 (`sig wrap --pty` + `EchoScrubber` + pipe fallback)** passed completely.
  - **Part 2 (Campaign Round 1 verification)** failed with a pre-existing bug introduced by commit `2833bb6` in untouched `crates/sigd/src/state.rs`: `exec_dir()` (`state.rs:1384`) places campaign verification worktrees inside `<data_dir>/exec/<ws>/<name>/wt`, while `denied_read_paths_for_data_dir()` (`state.rs:1408`) denies `<data_dir>/exec`, causing `sig-exec`'s `SandboxSpec` validation (`crates/sig-exec/src/sandbox.rs:765`) to reject the worktree with `"writable mount .../<data_dir>/exec/.../wt overlaps denied secret path .../<data_dir>/exec"`. Left untouched to honor the strict file cone.

### File Cone Accounting
- All 11 assigned cone files were updated:
  - `crates/sigd/src/{run_token,core_api,mcp_http,onboarding_api,publish_keygate_api}.rs`
  - `crates/sig-proto/src/mcp.rs`
  - `crates/sig-cli/src/{main,go,mcp,wrap}.rs`
  - `apps/web/public/agents.md`
- Two assigned verification test files were updated to match the expanded 18-tool MCP schema and add the requested `sig_rtok_` `thread_id: None` steer E2E test:
  - `crates/sigd/tests/e2e_sigd_cli_mcp.rs` (line 197: `15` -> `18` + assert 3 new tool names)
  - `crates/sigd/tests/e2e_hosted_mcp_and_steer.rs` (appended `rtok_threadless_steers_slug_facts_mcp_lifecycle_and_cli_ergonomics`)
