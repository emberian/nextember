# Forge Vault Extraction, Real Linear `AgentSession`, & Cloud Dispatch Execution Report

**Branch:** `feat/forge-vault-carve-and-real-linear-cloud` (worktree `/Users/ember/sig/v2-pool/slot-2`)  
**Base:** `7335bdf` (`neon-base`)  
**Strict File Cone:**
- `crates/sigd/src/secrets_vault.rs` *(new)*
- `crates/sigd/src/forge_webhooks.rs`
- `crates/sigd/src/cloud_dispatch.rs`
- `crates/sigd/src/stripe_billing.rs`
- `crates/sigd/src/outbox.rs`
- `crates/sigd/src/main.rs` *(+1 line: `pub(crate) mod secrets_vault;`)*
- `crates/sigd/tests/e2e_forge_webhooks_and_quarantine.rs`
- `crates/sigd/tests/e2e_outbox_cloud_and_billing.rs`

---

## 1. Extracted `crates/sigd/src/secrets_vault.rs` & Deleted Omnibus Secrets Duplication

- **Carved `forge_webhooks.rs` (`5,727` -> `5,402` LOC, `-325` net LOC even after adding the full real Linear `AgentSessionEvent` lifecycle; `-1,129` LOC extracted/deleted before adding new Linear session execution & teardown).**
- Moved all shared secret custody, constant-time HMAC, credential origin binding, and outbound SSRF/HTTPS egress machinery into `crates/sigd/src/secrets_vault.rs`:
  - `SealedVault` per-workspace secret custody (`webhooks_vault.bin` + `master.key` keyed BLAKE3 fingerprints): `WebhookSecretRecord`, `save_workspace_webhook_hmac_secret`, `unseal_workspace_webhook_secret`, `seal_named_vault_secret`, `unseal_named_vault_secret`, plus sealed GitHub App (`GithubAppConfigRecord`, `UnsealedGithubAppCredentials`, `save_github_app_config`, `load_unsealed_github_app_credentials`) and Linear API (`LinearConfigRecord`, `linear_authorization_header_value`, `save_linear_config`, `resolve_linear_graphql_and_auth`).
  - Constant-time RFC 2104 HMAC-SHA256 (`hmac_sha256`, `is_plausible_hmac_sha256_header`, `verify_hmac_sha256_signature`).
  - `CredentialOrigin`, `ProviderCredential`, `validate_provider_endpoint_url`, `validate_provider_endpoint_url_ext`, and unified `EgressClient::for_url`:
    - Canonical IPv4/IPv6 SSRF rejection (`ip.to_canonical()`, blocking private, link-local, metadata, CGNAT, documentation, NAT64, IPv4-mapped IPv6, unspecified, multicast, and `sigd`/`keygate` loopback ports).
    - Mandatory `https://` for non-loopback targets.
    - Async DNS resolution (`tokio::net::lookup_host`) with every resolved IP validated and pinned via `reqwest::ClientBuilder::resolve_to_addrs`.
    - Disabled proxies/redirects and redacted upstream error formatting (`EgressClient::redacted_status_error`, no raw upstream body echo).
  - Replaced every hand-built `reqwest::Client::builder()` across `forge_webhooks.rs`, `cloud_dispatch.rs`, `stripe_billing.rs`, and `outbox.rs` with `EgressClient::for_url` (`rg "reqwest::Client::builder"` matches only `secrets_vault.rs:289` across all five modules).
- Deleted the redundant omnibus provider credential fields (`github_app_*`, `linear_api_*`, `e2b_*`, `stripe_*`) and ~240 lines of duplicate handler logic from `PUT/GET /v1/w/{ws}/webhooks/secrets`, keeping a compact compatibility delegator strictly for inbound webhook HMAC secrets (`github_secret`, `linear_secret`) and adding optional `webhook_secret` support to the dedicated per-provider `PUT /v1/w/{ws}/forges/github-app` and `PUT /v1/w/{ws}/forges/linear/config` endpoints.

---

## 2. Real Linear `AgentSessionEvent` Execution & Teardown (`forge_webhooks.rs`)

- **Durable session state (`LinearAgentSessionRecord` in `workspace_records` collection `linear_agent_sessions`, key `ags_<blake3[..32]>`):** binds `agent_session_id` to `(issue_id, issue_identifier, thread_id, task_id, run_id, repo_id, mesh_job_id, state)`.
- **`created` & `prompted` (non-blocking `<5s` SLA + real execution):**
  - Calls `programs_api::ensure_workspace_programs` + `programs_api::ensure_trigger_listener` prior to committing session commands so reactive workspace `.ts` `onEvent` triggers fire reliably.
  - Creates/binds a durable `#linear > <identifier>` thread (`channel == "linear"`), durable `Task`, and durable `Run` transitioned to `RunState::Queued` (bound to `task_id`, `thread_id`, `repo_id`, and `model_id = "linear-session:<session_id>"`), plus a structured `forge_event_received` `FactRecorded` event (`op_id = "forge_event_received:linear_session:..."`).
  - When a repository and enrolled remote `sig worker` mesh nodes exist, automatically enqueues a `Queued` worker `CheckJob` bound to the session run.
  - Preserves P0-3 safety: only Owner-enrolled `linear_user_principal_map` human actors can emit live `MessageKind::Steer` messages; unverified external actors remain quarantined (`0 nd` budget, `<untrusted-external-input>` envelope).
  - Spawns outbound Linear GraphQL `agentActivityCreate(type: "thought")` asynchronously (`tokio::spawn`) so webhook HTTP `200` always returns immediately (`<5s`, verified `<1.5s` against a `2.5s`-stalled mock Linear endpoint) while delivering the `thought` activity within `<10s`.
- **`stopped` (complete real teardown):**
  - Cancels all active bound runs at `attempt_fence + 1` with `RunState::Canceled`, immediately revoking any active `sig_rtok_...` run capability tokens (`403 run_token_caveat_refused`) and fencing stale producers.
  - Releases all `ClaimTable` scope leases held by canceled/bound runs via `custody_sign::workspace_claims_state` -> `release_dead_run_holders` + `persist_claims_state`, returning `released_claims`.
  - Calls `cloud_dispatch::cancel_cloud_dispatch_for_run` for every bound run (sending `DELETE /sandboxes/{id}`, canceling queued/leased mesh jobs, and settling/refunding both workspace `UnifiedShard` and `BudgetGrant` spend holds) and cancels any standalone session `mesh_job_id`.
  - Preserves `OutboxState::UncertainReconcileRequired` on interrupted in-flight outbox rows (never duplicating pushes on retry).
  - Marks `LinearAgentSessionRecord.state = "stopped"` and emits **exactly one** terminal Linear `response` activity via a `2.5s`-bounded `oneshot` over `tokio::spawn` (returning `activity_id` inline on healthy endpoints while still guaranteeing `<5s` webhook return if Linear stalls).

---

## 3. Real `cloud_dispatch.rs` Command Dispatch, Public Server URL, & Durable Holds

- **Reachable `public_server_url` resolution:**
  - Added `public_server_url` to `CloudSandboxConfigRecord` / `PutCloudConfigReq` (`PUT/GET /v1/w/{ws}/cloud/config`), with fallback to `SIG_PUBLIC_URL`.
  - Allows falling back to local `http://{listen_addr}` **only** in `--dev` or local loopback mock mode (`is_loopback_provider_url(e2b_api_url)`).
  - Fails closed (`422 Unprocessable Entity`) before reserving spend or calling upstream when targeting a remote E2B API without a reachable non-loopback `https://` `public_server_url` / `SIG_PUBLIC_URL`.
- **Real sandbox command dispatch (`POST /sandboxes/{id}/commands`):**
  - After `POST /sandboxes`, immediately `POST`s `{ cmd, background: true, envs }` where `cmd` is `req.command` (or default `sig worker once --server <server_url> --ws <ws_id> --run <run_id>`), passing `SIG_SERVER_URL`, `SIG_RUN_TOKEN=sig_rtok_...`, `SIG_KEYGATE_URL`, `SIG_KEYGATE_PROXY_URL`, `KG_MACAROON`, and ephemeral zeroized `X-Access-Token` from `envdAccessToken` (never stored or returned in SIG responses).
  - If command dispatch fails, immediately sends `DELETE /sandboxes/{id}`, marks the `Run` `Failed`, releases the hold on confirmed deletion (or quarantines reconciliation if `DELETE` fails), and returns `502 Bad Gateway` (`code: "sandbox_command_dispatch_failed"`).
- **Durable SQLite cloud hold recovery across `sigd` restarts:**
  - Persists every active hold as `DurableCloudHoldRecord` in `workspace_records` (`cloud_dispatch_holds` / `hold:<run_id>`), updated monotonically on heartbeats and marked settled on settlement.
  - On `sigd` boot (`spawn_cloud_cost_observer`) and before sweep/heartbeat/settlement, `recover_durable_cloud_holds_for_workspace` carves unsettled persisted holds cleanly out of `WorkspaceCapShard`'s aggregate orphaned hold (`ResId = 1`) into live tracked `UnifiedHold`s (`HoldPhase::Dispatched`) while preserving `UnifiedShard::check()` invariants (`settled_spent + sum(open.held) == reserved <= granted`).
  - Completing, terminating, or TTL-expiring a cloud run after a full `sigd` restart settles the recovered hold, syncs SQLite totals, refunds unused `NanoUsd` back to `remaining_nd`, and leaves `reconciliation_liability_nd == 0`.

---

## 4. Verification Results (`bb2`, `SWARM_MEM_MAX=14G swarm-build`)

All builds and tests ran remotely on `bb2:/home/build/sig-neon-n2` (0 `cargo`/`rustc` invocations on macOS); `/home/build/sig-neon-n2` was deleted after verification.

| Check / Test Suite | Result | Details |
|---|---|---|
| `cargo check -p sigd --tests --locked` | **PASS** | 0 errors, 0 warnings in modified files |
| `secrets_vault::tests` | **2/2 PASS** | RFC 4231 HMAC-SHA256 + canonical IPv4/IPv6 SSRF blocking |
| `cloud_dispatch::tests` | **1/1 PASS** | `public_server_url` remote-VM loopback/HTTP rejection |
| `forge_webhooks::tests` | **4/4 PASS** | CaMeL quarantine, RFC 3339/canonical Linear digest, HTML comment stripping, repo full-name lookup |
| `stripe_billing::tests` | **2/2 PASS** | Exact fixed-point USD parser + constant-time Stripe signature/300s window |
| `e2e_forge_webhooks_and_quarantine` | **5/5 PASS** | Including new `linear_agent_session_async_ack_triggers_execution_and_stopped_releases_claims_holds_and_tokens` (verified `<1.5s` async ack against 2.5s slow Linear mock, async `thought` delivery, `#linear > ENG-404` thread + task + `Queued` run, reactive `.ts` `onEvent` trigger execution, and `stopped` run cancel at `attempt_fence=2` + `sig_rtok_` `403` revocation + `ClaimTable` release + E2B `DELETE` + `$1.00` hold settlement + single `response` activity) |
| `e2e_outbox_cloud_and_billing` | **3/4 PASS** *(1 pre-existing base failure outside file cone)* | **PASS:** `linear_two_way_issue_to_task_merge_and_capsule_outbox_writeback`, `public_host_e2b_cloud_dispatch_rtok_and_stripe_hmac_credits_replay_nullifier` (including real `POST /sandboxes/{id}/commands` assertions for explicit `req.command` and default `sig worker`), and new `e2b_durable_cloud_hold_survives_sigd_restart_and_command_exec_guards` (remote E2B `422` guard, command-failure `502` + `DELETE` + zero hold leak, explicit `public_server_url` env injection, full `sigd` kill/restart with `active_holds_nd == 1.5B` & `reconciliation_liability_nd == 0`, and post-restart settlement refund). |

### Pre-Existing `neon-base` Failure Observed (Outside Strict File Cone)

`github_mirror_landing_dissent_toctou_rs256_draft_pr_and_drift_reconcile` passed Steps 1–4 (all sealed GitHub App custody, `IrreversibleOutbox` RS256 Draft PR + Check Run via `EgressClient`, and `/outbox/reconcile` drift detection), then failed at Step 5 (`POST /merges/run-train`) with HTTP `500`:

```
merge train failed: judge error: sandbox failed to run test_cmd:
writable mount /home/build/tmp/.tmp.../sigd-data/exec/ws_.../train-repo_mirror_svc-0-.../wt
overlaps denied secret path /home/build/tmp/.tmp.../sigd-data/exec
```

**Root cause in `neon-base` (`ea97fb1`):** `crates/sigd/src/state.rs:1408` added `"exec"` to `denied_read_paths_for_data_dir`, while `AppState::exec_dir` at `crates/sigd/src/state.rs:1385` places every merge-train sandbox worktree under `<data_dir>/exec/<ws_id>/<name>/wt`. On Linux `bwrap`, `LinuxBwrapDriver` refuses any writable mount overlapping a denied read prefix. Because `crates/sigd/src/state.rs` and `crates/sig-exec/src/sandbox.rs` are strictly outside this branch's file cone, no workaround was applied and the failure is recorded transparently for the sandbox-allowlist branch (`feat/sandbox-allowlist-uds-gateway-and-traceir`).
