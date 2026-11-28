# Shard 4 Deep Systems, Security, Performance & Architecture Audit (`fd0bee78`)

**Scope:** `crates/sig-exec/src/`, `crates/sig-cli/src/`, `crates/sig-programs/src/` (+ `programs/*.ts`), `crates/sig-wasm-rt/src/`, `crates/sig-vcs/src/`, and `crates/sigd/src/{sandbox,programs_api,campaign_api,publish_keygate_api,preview_api,pricing,gate_api}.rs`.

---

## CRITICAL

### C1. Total Spend-Cap Bypass via Caller-Controlled `X-Sig-Worst-Case-Nd: 1` Header
- **Locations:** [gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L1157-L1163), [gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L1329-L1343), [gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L510-L526), [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L837-L844), [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L1448-L1460), [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L1022-L1044)
- **Snippet:**
  ```rust
  // crates/sig-exec/src/gateway.rs:1157-1163 & 1329-1331 (duplicated in publish_keygate_api.rs:837-844 & 1448-1450)
  if let Some(hdr_wc) = req.header("x-sig-worst-case-nd") {
      if let Ok(v) = hdr_wc.parse::<i64>() {
          if v > 0 { out.explicit_worst_case_nd = Some(NanoUsd(v)); }
      }
  }
  let worst_case_nd = match parsed.explicit_worst_case_nd {
      Some(explicit) => explicit,
      None => { ... }
  };
  ```
- **Mechanics & Impact:** Both the loopback `CapabilityGateway` and Axum `/v1/keygate/proxy` blindly trust a client-supplied `X-Sig-Worst-Case-Nd` header over the server's own `TariffBook` estimate. Sending `X-Sig-Worst-Case-Nd: 1` reserves 1 nanodollar (`$1e-9`) across the workspace cap, `GatewayLedger`, and SQLite `budget_grants`. Worse, `GatewayLedger::settle_hold` calls `shard.settle_clamped(hold.res_id, bounded_actual)`, clamping settled grant/macaroon spend to the `1 nd` reservation. A `$0.01` macaroon can execute 10,000,000 arbitrary LLM requests (and timeouts/SSE streams without usage frames quarantine/settle only `1 nd`).
- **Compounding underestimation vectors:**
  1. `thinking.budget_tokens` is ignored when `max_tokens`/`max_completion_tokens`/`max_output_tokens` is omitted ([gateway.rs:1169-1182](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L1169-L1182), [publish_keygate_api.rs:849-862](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L849-L862)).
  2. Sending `"max_tokens": 0` or omitting `max_tokens` (capped at 4096/8192 defaults even for 64k–128k output models) under-reserves, and `settle_clamped` caps grant accounting at the hold.
  3. On `CapabilityGateway` (loopback), SSE `text/event-stream` responses fail `serde_json::from_slice` in `extract_actual_cost_nd` ([gateway.rs:1201,1238](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L1201-L1238)) and fall back to `reserved_nd`.
- **Fix:** Delete client-override `x-sig-worst-case-nd` entirely (or restrict it strictly to `max(tariff_estimate, explicit)` so a client can only raise a hold, never lower it). Always include `thinking.budget_tokens` independently of `max_tokens`, reject `max_tokens == 0`, inject/enforce an explicit upper bound on `max_tokens` in the forwarded JSON body matching the reserved hold, and never clamp grant spend downward below verified provider `actual_nd` (record debt/overrun on the grant and workspace shards).

### C2. Cross-Workspace Credential Exfiltration & Traffic Hijacking via Unscoped Global `keygate` Providers
- **Locations:** [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L490-L630), [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L648-L747)
- **Snippet:**
  ```rust
  // crates/sigd/src/publish_keygate_api.rs:496-536
  let (_ws_id, actor) = match state.authenticate_mutator(&headers, &ws_or_slug) { ... };
  ...
  let (provider, base_url, secret, auth_style) = if req.auto_detect_zai {
      let Some(zai_key) = read_zai_key() else { ... };
      let raw_base = req.base_url.as_deref()...unwrap_or("https://api.z.ai/api/anthropic");
  ```
- **Mechanics & Impact:** `state.keygate` is a single process-global `CapabilityGateway` whose `upstreams` and `SealedVault` are keyed solely by `provider` string, **not** `(ws_id, provider)`. Notice `_ws_id` is discarded in `register_keygate_provider_handler`. Consequently:
  1. An Owner of Workspace B can call `POST /v1/w/{ws_B}/keygate/providers` with `auto_detect_zai: true` and an attacker-controlled `base_url`, causing `sigd` to inject the host's `~/.zai-key` / `ZAI_API_KEY` into requests routed to the attacker's server and simultaneously hijacking Workspace A's `"zai"` provider traffic.
  2. An Owner of Workspace B can call `POST /v1/w/{ws_B}/keygate/grants` naming a provider registered by Workspace A (e.g. `"anthropic"`) and mint a valid `kgm_` macaroon spending Workspace A's sealed upstream API key.
  3. Any read-only Observer in any workspace can call `GET /v1/w/{ws}/keygate/providers` to enumerate all other workspaces' provider names, internal `base_url`s, and the loopback gateway port.
- **Fix:** Key `SealedVault` records and `CapabilityGateway.upstreams` by `(ws_id, provider)` (never share provider keys across workspaces). Restrict `auto_detect_zai` to `dev_mode` with a fixed allowlisted base URL (`https://api.z.ai/api/anthropic`), never accepting an arbitrary `base_url` when reading host credentials.

### C3. Full SSRF Blocklist Bypasses in Keygate Provider Registration, Repo Publish, and Live Preview Registration
- **Locations:** [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L459-L487), [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L134-L185), [preview_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L318-L435)
- **Snippet:**
  ```rust
  // crates/sigd/src/publish_keygate_api.rs:469-485
  let host_s = parsed.host_str().unwrap_or("");
  if host_s == "169.254.169.254" || host_s.starts_with("169.254.") { ... }
  if let Some(port) = parsed.port() {
      if (host_s == "127.0.0.1" || host_s == "localhost" || host_s == "::1")
          && (port == state.listen_addr.port() || port == state.keygate.port())
  ```
- **Mechanics & Impact:**
  1. `validate_upstream_base_url`: `reqwest::Url::host_str()` returns bracketed `"[::1]"` for IPv6, so `host_s == "::1"` is dead code. Bypassable via `[::1]`, `[::ffff:169.254.169.254]`, `[::ffff:127.0.0.1]`, `[fd00:ec2::254]` (AWS IMDSv2 IPv6), `metadata.google.internal`, `127.0.0.2`, `0.0.0.0`, `localhost.` (trailing dot), `*.localhost`, DNS records resolving to internal/metadata IPs (DNS rebinding), implicit default ports (`parsed.port()` is `None` for `:80`/`:443`), and every RFC1918/loopback internal service (Postgres, Redis, Docker, Caddy, internal admin APIs).
  2. `normalize_publish_remote` ([publish_keygate_api.rs:153-184](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L153-L184)): checks only literal substring `"169.254.169.254"` (bypassed by IMDSv2 IPv6, `metadata.google.internal`, hex/int IP, DNS). For local paths, `data_dir` is not canonicalized before `canon.starts_with(data_dir)` (broken on macOS `/var` -> `/private/var`), and any local Git repository anywhere else on the host filesystem (e.g., `$HOME/dev/...`) can be pushed to directly.
  3. `register_live_preview_handler` ([preview_api.rs:362-435](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L362-L435)): `FORBIDDEN_PREVIEW_PORTS` only blocks 9 ports; any Owner/Runner/Gate under `--dev` or `SIG_ALLOW_LOOPBACK_PREVIEWS=1` can register any other local port `>= 1024` (e.g., Ollama `11434`, MySQL `3306`, MongoDB `27017`, Elasticsearch `9200`, K8s `6443`, Jupyter `8888`) and obtain full HTTP + raw WebSocket proxying to `127.0.0.1:<port>`.
- **Fix:** Resolve DNS at connect time via a custom `reqwest::dns::Resolve` / socket connector that canonicalizes every resolved `IpAddr` (`ip.to_canonical()`) and denies loopback, link-local (`169.254.0.0/16`, `fe80::/10`), ULA (`fc00::/7`), RFC1918, unspecified (`0.0.0.0`, `::`), and multicast ranges before `connect()` (eliminating both parser tricks and DNS rebinding), with an explicit test-only loopback opt-in flag. Canonicalize `data_dir` and require an explicit allowlist of local publish roots (or forbid `file://`/local paths outside dev/test). For live previews, bind preview registrations strictly to ports observed/owned by sandboxed child processes rather than arbitrary host loopback ports.

### C4. Unsandboxed Arbitrary Code Execution & Host Credential Exposure in `campaign_api`, `programs_api`, `gate_api`, and `sig worker`
- **Locations:**
  - [campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L1359-L1518)
  - [programs_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L1624-L1628), [programs_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L2293-L2349)
  - [reflective_gate.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/reflective_gate.rs#L141-L186) + [gate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/gate_api.rs#L63-L119)
  - [worker.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/worker.rs#L261-L319)
- **Mechanics & Impact:**
  1. **`campaign_api` & `programs_api` named harnesses:** `build_harness_command` spawns `claude`/`glm`/`codex` (and in `campaign_api`, even `custom`!) directly on the host with `--dangerously-skip-permissions` / `--dangerously-bypass-approvals-and-sandbox`, inheriting the host environment (all API keys, `GITHUB_TOKEN`, `AWS_*`, `SSH_AUTH_SOCK`, etc., stripping only `GIT_*`, `SIG_BOOTSTRAP_TOKEN`, and `CLAUDECODE*`), with **zero** sandbox, zero `denied_reads`, zero memory limit, and zero network isolation. In `campaign_api`, any non-owner Member can trigger `glm`/`claude`/`codex` with attacker-controlled prompt text and unvalidated `builder_model`/`reviewer_model` flags.
  2. **`gate_api::calibrate` -> `reflective_gate::spawn_offline_gate` (Linux):** Any workspace mutator can submit arbitrary `argv` + executable `.sh` fixtures. On Linux, `spawn_offline_gate` invokes `bwrap` through `LocalWrapDriver` instead of `LinuxBwrapDriver`, bypassing `RunCgroup` (`memory.max`, `pids.max`), `join_cgroup_before_exec` (`close_range`, `KEYCTL_JOIN_SESSION_KEYRING`), `check_bwrap_trust` (`SIG_BWRAP` unchecked), `--disable-userns`, `--cap-drop ALL`, and `--new-session`. There is no concurrency limit per workspace; any mutator can trigger an unbounded fork/OOM bomb crashing `sigd`.
  3. **`sig worker` (`worker.rs:266-319`):** Executes server-dispatched `command_str` directly via `sh -c` / `cmd /C` completely unsandboxed (ignoring `sig-exec` drivers despite depending on `sig-exec`), with no timeout, no output size limit (`child.output()`), full access to `~/.config/sig/credentials.json` and the worker's Ed25519 private key `worker-identity.json`, leaks `client.token` in world-readable `git -c http.extraHeader=Authorization: Basic ...` argv (`/proc/<pid>/cmdline`), passes unvalidated `rev_oid` to `git checkout --detach rev_oid` (option injection if starting with `-`), and **silently falls back to running in an empty temp dir if `git clone` or `git checkout` fails** while still signing an Ed25519 completion receipt attesting to `rev_oid`.
- **Fix:** Route all `campaign_api` / `programs_api` / `worker.rs` / `reflective_gate.rs` child executions through `SandboxRuntime` (`LinuxBwrapDriver` with cgroup + `--disable-userns` + `--cap-drop ALL`, `MacSeatbeltDriver`, or `WinJobConPtyDriver`) with sanitized env and Keygate loopback macaroons instead of ambient host keys. In `worker.rs`, fail closed on clone/checkout errors, validate `rev_oid` with `validate_oid_hex` + `--`, pass git credentials via `GIT_ASKPASS` / `http.extraHeader` over `GIT_CONFIG_PARAMETERS` or fd/credential helper (never argv), and enforce timeout + output bounds. Add per-workspace concurrency limits to `gate_api::calibrate` and `launch_campaign_handler`.

### C5. `MacSeatbeltDriver` Credential-Read / Socket Exfiltration Bypasses & `setsid()` Orphan Escape
- **Locations:** [sandbox.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs#L721-L739), [sandbox.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs#L881-L954), [sandbox.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs#L578-L648), [campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L2512)
- **Snippet:**
  ```scheme
  ; crates/sig-exec/src/sandbox.rs:894-912
  (allow process* signal sysctl-read mach* ipc* pseudo-tty file-ioctl system-socket)
  (allow file-read*)
  ...
  (deny network*)
  (allow network-outbound (remote unix-socket))
  ```
- **Mechanics & Impact:**
  1. **Default-allow filesystem reads:** `(allow file-read*)` exposes the entire host filesystem outside the short denylist (`~/.ssh`, `~/.aws`, `~/.gnupg`, `~/.sig/keys`). Untrusted code can read `~/.kube/config`, `~/.docker/config.json`, `~/.cargo/credentials.toml`, `~/.npmrc`, `~/.pypirc`, `~/Library/Keychains/*`, `~/.zsh_history`, and arbitrary `.env` files. Furthermore, `campaign_api.rs:2512` passes `state.sandbox_denied_reads()` instead of `program_sandbox_denied_reads()`, leaving `~/.zai-key`, `~/.claude`, `~/.codex`, `~/.netrc`, `~/.git-credentials`, and `~/.config/gh` readable to campaign `test_cmd`!
  2. **Host IPC & Unix socket exfiltration:** `(allow mach* ipc*)` and `(allow network-outbound (remote unix-socket))` let sandboxed processes talk to host Unix sockets (`ssh-agent`, Docker, 1Password, local DBs) and macOS Mach services (`SecurityServer` / Keychain, pasteboard).
  3. **Relative denied paths & SBPL-escaped env corruption:** If a `denied_read_path` is relative and does not exist yet, `canonicalize_allowing_missing_leaf` ([sandbox.rs:676-697](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs#L676-L697)) leaves it relative, so `(deny file-read* (subpath "..."))` never matches kernel paths. Also, [sandbox.rs:951-953](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs#L951-L953) passes `sbpl_escape_path(...)` outputs into `build_sanitized_env` as `HOME` and `TMPDIR`, corrupting paths containing `\` or `"`.
  4. **`setsid()` orphan & pipe deadlock:** On macOS and `LocalWrap`, `(allow process*)` allows descendants to call `setsid()`, escaping `kill_isolated_pgrp(self.pid)`. Such grandchildren keep stdout/stderr FDs open, stalling `capture_pipe` until timeout and persisting as unconfined background orphans after `SandboxHandle::cancel()` or `Drop`.
- **Fix:** Switch `MacSeatbeltDriver` to default-deny reads of `$HOME` (`(deny file-read* (subpath "<HOME>"))` with explicit allowlists for `worktree`, `tmp_dir`, and toolchain roots), remove blanket `mach*`/`ipc*`/`(remote unix-socket)` (allow only minimal required Mach lookup services like `com.apple.system.logger` / `cfprefsd`), reject relative `denied_read_paths` in `prepare_and_validate_dirs`, pass raw `dirs.worktree`/`dirs.tmp_dir` to `build_sanitized_env`, unify `sandbox_denied_reads()` across `campaign_api` and `programs_api`, and track/reap process trees beyond single PGID on macOS (or deny `process-fork` / track via `kqueue`/`proc_listchildpids`).

### C6. Macaroon `PathPrefixes` Traversal Bypass & `X-Sig-Workspace-Id` Cross-Workspace Spend Spoofing
- **Locations:** [macaroon.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/macaroon.rs#L881-L888), [gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L1306-L1325), [gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L1352-L1379), [gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L1473-L1505), [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L1396-L1445), [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L1561-L1591)
- **Snippet:**
  ```rust
  // crates/sig-exec/src/macaroon.rs:881-888
  Caveat::PathPrefixes(prefixes) => {
      if !prefixes.iter().any(|pfx| facts.path.starts_with(pfx)) { return deny(...); }
  }
  // crates/sig-exec/src/gateway.rs:1306-1309
  let bound_ws_id: Option<String> = req.header("x-sig-workspace-id").or(verified.workspace_id()).map(str::to_owned);
  ```
- **Mechanics & Impact:**
  1. `PathPrefixes` checks raw `starts_with` without path normalization or segment-boundary enforcement. A request to `/v1/messages/../admin`, `/v1/messages/%2e%2e/admin`, or `/v1/messages_other` passes `PathPrefixes(["/v1/messages"])` and is forwarded verbatim to the upstream URL.
  2. When a macaroon has no `WorkspaceId` caveat, both `gateway.rs` and `publish_keygate_api.rs` accept the untrusted `X-Sig-Workspace-Id` header as `bound_ws_id`/`effective_ws_id`, allowing a caller to charge spend against any arbitrary victim workspace's cap (contradicting `gateway.rs:1375`'s own error message).
  3. When a provider uses `AuthInjectionStyle::Header(custom_hdr)`, neither `gateway.rs:1485-1495` nor `publish_keygate_api.rs:1572-1582` strips incoming `custom_hdr` before injecting the real credential.
- **Fix:** Normalize `upstream_path` via `safe_relative_path` (rejecting `..`, `//`, `%2e`, `%2f`, `%5c`) before caveat evaluation and upstream forwarding, enforce segment-boundary matching (`path == pfx || path.starts_with(&format!("{pfx}/"))` or trailing `/` on `pfx`), require `verified.workspace_id()` directly when workspace spend hooks are active (never fall back to an untrusted header), and strip `upstream_cfg.auth_style`'s header name unconditionally before injection.

### C7. Cross-Workspace Live Preview Hijacking, Weak Live CSP & `Set-Cookie` Filter Bypass
- **Locations:** [preview.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs#L497), [preview.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs#L515-L544), [preview.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs#L656-L671), [preview.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs#L756-L760), [preview_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L437-L485), [preview_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L887-L892)
- **Mechanics & Impact:**
  1. **Cross-workspace route collision:** `PreviewRouter::routes` is keyed only by `(run_id, guest_port)` with no `ws_id`, and `verify_for_host` never checks `claims.ws_id` against the route's workspace. Two workspaces registering the same `run_id` collide/overwrite routes in `state.preview_router`, and re-registering a run on a new port never unregisters the old `(run_id, old_port)` route.
  2. **Weak live-preview CSP:** Path-based live previews ([preview_api.rs:889-891](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L889-L891)) emit only `sandbox allow-scripts allow-forms; worker-src 'none'; frame-ancestors 'self' http://localhost:* http://127.0.0.1:*` — omitting `default-src`, `connect-src`, `script-src`, and `form-action`. Untrusted preview JS can exfiltrate page data externally, load external scripts, and probe internal LAN/loopback services from the user's browser; `http://localhost:*` also lets any local webpage frame authenticated preview iframes.
  3. **`Set-Cookie` `Domain` filter bypass:** [preview.rs:756-760](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs#L756-L760) checks `val.to_ascii_lowercase().contains("domain=")`, which is bypassed by RFC 6265 whitespace around `=` (e.g., `Domain = .example.com`).
  4. **Unauthenticated run-existence oracle & non-revocable tickets:** [preview_api.rs:630-673](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L630-L673) looks up `state.live_previews` *before* verifying `?ticket=` MAC (returning `403 no live preview registered` vs `401 bad ticket MAC`), and minted tickets never verify whether the issuing principal was revoked or restricted.
- **Fix:** Key `PreviewRouter::routes` by `(ws_id, run_id, guest_port)` and verify `claims.ws_id` against the route; unregister prior ports on re-registration. Add `default-src 'self'; connect-src 'self' ws: wss:; form-action 'self'; base-uri 'none'` (or opaque-origin strict policy) and pin `frame-ancestors` to the exact configured Workspace origin. Parse `Set-Cookie` attributes properly (split `;`, trim attribute name before `=`, reject `domain`). Always verify ticket signature before looking up workspace/run state, and include `issuer_principal_id` to re-check revocation/frustum.

---

## HIGH

### H1. Parallel `spawnAgent` Spend-Cap Bypass & Unsettled-Promise Deadlock in `sig-programs`
- **Locations:** [runtime.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime.rs#L301-L335), [runtime.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime.rs#L944-L955), [program_teeth.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/tests/program_teeth.rs#L733)
- **Snippet:**
  ```rust
  // crates/sig-programs/src/runtime.rs:304,311,315
  let hold = request.unwrap_or(0);
  ...
  l.reserved += hold;
  Ok(Self { ledger: ledger.clone(), hold, cap: request.unwrap_or(remaining), reported: 0.into() })

  // crates/sig-programs/src/runtime.rs:944-955
  poll_fn(|cx| {
      let mut next = std::pin::pin!(rt.execute_pending_job());
      match next.as_mut().poll(cx) {
          Poll::Ready(Ok(false)) if settled.lock().expect("program result").is_none() => Poll::Pending,
  ```
- **Mechanics & Impact:**
  1. When `maxBudgetNd` is omitted (default `None`, used by `scout-fanout-arbiter.ts` and `competing-family-spike.ts`), `StepBudget::reserve` reserves `0` and gives every concurrent `Promise.all` worker `cap = remaining`. Up to 16 parallel agents can run simultaneously and overspend the run budget up to 16× before reporting (even `program_teeth.rs:733` asserts `spend = 12` against `limit = 10` for just 2 agents).
  2. When a JS program returns an unsettled promise (e.g. `new Promise(() => {})`) with no pending JS jobs or host futures, `rt.execute_pending_job()` returns `Poll::Ready(Ok(false))`, and `poll_fn` returns `Poll::Pending` **without registering `cx.waker()`**, parking the task until `wall_timeout` (600s for workflows, 30s for triggers) while holding an `ActiveRun` slot and `WorkspaceSpendHoldGuard`.
- **Fix:** Require a non-zero default reservation per concurrent `spawnAgent` (e.g., split `remaining` or require explicit `maxBudgetNd` when >1 agent is in flight). In `execute_async_program`, track active host worker count; if `execute_pending_job()` returns `Ready(Ok(false))` while `settled` is `None` and zero host futures are in flight, fail fast with `"program returned an unsettled promise"`.

### H2. Policy Governance Floor & `build_policy_input_for_merge_entry` Integrity Flaws
- **Locations:** [runtime.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime.rs#L242-L260), [programs_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L2610-L2663), [path-sensitive-gate.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/programs/path-sensitive-gate.ts#L49-L98)
- **Mechanics & Impact:**
  1. `build_policy_input_for_merge_entry` ([programs_api.rs:2629-2642](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L2629-L2642)) accepts `ObservedPayload::ConeVerify` **regardless of `origin_trust`** (`PeerAttested` unsandboxed reports count identically to `VerifiedSandbox`) AND ignores `test_def_modified: true` (`..` wildcard)! A candidate that mutated tests to pass still satisfies `path-sensitive-gate.ts`'s `passingVerify` check for `crates/sig-ledger/**` and `crates/sig-store/**`.
  2. In the "unforgeable kernel governance floor" ([runtime.rs:242-251](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime.rs#L242-L251)), `a.head_oid.as_ref().is_none_or(|oid| oid == &input.candidate_oid)` treats approvals with `head_oid: None` (unbound to any commit) as valid for any `candidate_oid`, and inserts untrimmed `a.approver_id.as_str()` into `HashSet<&str>` (`"alice"` and `" alice "` count as 2 distinct approvers).
  3. `path-sensitive-gate.ts` only guards `crates/sig-ledger/**` and `crates/sig-store/**`, leaving `crates/sig-exec/**`, `crates/sigd/**`, `crates/sig-programs/**`, and `crates/sig-vcs/**` at 1 approval without requiring `cone_verify`.
- **Fix:** Require `origin_trust == OriginTrust::VerifiedSandbox` (or surface `origin_trust` and `test_def_modified` in `PolicyObservedFact` and reject `test_def_modified == true` in the kernel floor). Require `a.head_oid.as_deref() == Some(input.candidate_oid.as_str())` when `candidate_oid` is non-empty, and normalize `approver_id.trim()`.

### H3. Read-Only Observer Persistence DoS on `/eval-policy` & Non-Admin Member Elevation via `run_program_handler`
- **Locations:** [programs_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L2968-L3026), [programs_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L3174-L3294)
- **Mechanics & Impact:**
  1. `eval_policy_handler` uses `state.authenticate(...)` (permitting read-only Viewers/Observers), yet `run_policy_eval_response` persists a brand-new `ProgramRunRecord` to SQLite and the unbounded in-memory `state.program_runs` `DashMap` on **every request** (`upsert_program_run` at line 3247). Any Observer can exhaust RAM and SQLite disk via repeated `POST /eval-policy` calls.
  2. `run_program_handler` gates `spawnAgent` on `program_admin(&actor)` (`allow_agent`), but allows any regular **Member** to run enabled workflows/triggers executing `runCheck` (with caller-controlled `input.checkArgv` in built-in workflows, minting `FactId<Observed>` under `LOCAL_RUNNER_ID`), `forkWorktree`, `enqueueMerge` as `LOCAL_RUNNER_ID`, `postMessage` as `PROGRAM_STEWARD_ID`, and `saveSession` overwriting steward state.
- **Fix:** Make `eval_policy_handler` side-effect-free (do not insert into `state.program_runs` or SQLite for ad-hoc read-only evaluations) and cap `state.program_runs` in RAM. Gate mutating program execution (`runCheck`, `forkWorktree`, `enqueueMerge`, `saveSession`) on principal role/frustum (or execute under the invoking actor rather than elevating to `LOCAL_RUNNER_ID` / `PROGRAM_STEWARD_ID`).

### H4. `sample_peak_rss` Spawns `/bin/ps -A` Every 2ms (Self-Inflicted Fork Storm DoS)
- **Locations:** [sandbox.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/sandbox.rs#L448-L498)
- **Snippet:**
  ```rust
  // crates/sigd/src/sandbox.rs:450-464
  loop {
      let stopping = stop.load(Ordering::Relaxed);
      let listing = tokio::process::Command::new("ps").args(["-A", "-o", "pid=,ppid=,rss="])...output().await;
      ...
      tokio::time::sleep(Duration::from_millis(2)).await;
  }
  ```
- **Mechanics & Impact:** Every Unix sandboxed execution spawns `/bin/ps -A` up to **500 times/second** for up to 600s. Under 16 concurrent program steps, `sigd` launches up to **8,000 `ps -A` forks/sec**, saturating CPU and PID tables. Additionally, `tree_rss_kib` ([sandbox.rs:485-496](file:///Users/ember/sig/sig-v2/crates/sigd/src/sandbox.rs#L485-L496)) has no `visited` set — a PID-reuse cycle loops 100,000 times, inflating RSS by 100,000×.
- **Fix:** On Linux, read `SupervisorMeasurements::memory_peak_bytes` from cgroup v2 (`memory.peak`) and skip `sample_peak_rss` completely. On macOS, use `libproc` (`proc_listchildpids` + `proc_pidinfo(PROC_PIDTASKINFO)`) or `wait4` `rusage.ru_maxrss` with a 100–250ms interval, and track visited PIDs in a `HashSet<u32>`.

### H5. `resolve_conflict_tree` Unconditionally Fails on Any Repo Containing `=======`, `<<<<<<<`, or `>>>>>>>`
- **Locations:** [conflict_algebra.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/conflict_algebra.rs#L415-L425)
- **Snippet:**
  ```rust
  // crates/sig-vcs/src/conflict_algebra.rs:416-425
  for (path, (mode, id)) in &files {
      if mode.value() != 0o160000
          && checked.insert(*id)
          && blob(&repo, *id)?.windows(7).any(|w| matches!(w, b"<<<<<<<" | b"=======" | b">>>>>>>"))
      {
          return Err(gix_error(format!("unresolved conflict marker in {path}")));
      }
  }
  ```
- **Mechanics & Impact:** Wired live into `sigd/src/repo_api.rs:444`. Scans **every file in the entire repository tree** (including untouched files and binary blobs) for any 7-byte substring `=======`, `<<<<<<<`, or `>>>>>>>`. Any repository containing a Markdown Setext heading, ASCII divider (`// ========`, present in nearly every file of `sig-v2` itself), or test fixture with conflict markers can never resolve a conflict tree.
- **Fix:** Scan only `resolved_files` (not unchanged `files`), skip binary blobs, and match actual line-start conflict marker triplets (`^<<<<<<< `, `^=======$`, `^>>>>>>> `) rather than arbitrary 7-byte substrings.

### H6. `SecretScrubber` Blocks Tokio Workers (~16.7M Keyed BLAKE3 Hashes/Response) + SSE `Content-Encoding` Scrub Bypass + Client Churn
- **Locations:** [macaroon.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/macaroon.rs#L459-L494), [gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L1550-L1570), [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L1550-L1559), [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L1643-L1836)
- **Mechanics & Impact:**
  1. `SecretScrubber::scrub_bytes` runs a full keyed BLAKE3 hash at **every single byte offset** (`input.windows(16)`). For a 16 MiB response, that is 16.7M BLAKE3 invocations executed synchronously on the Tokio async worker thread, stalling the entire proxy for seconds.
  2. Unlike `gateway.rs:1517-1523`, `handle_keygate_proxy` in `publish_keygate_api.rs` **never checks `Content-Encoding`** on either SSE or non-SSE responses; an upstream returning `gzip`/`br` bypasses both `SecretScrubber` and JSON usage extraction.
  3. `handle_keygate_proxy` builds a brand-new `reqwest::Client` (reloading TLS trust store and tearing down connection pools) on **every single proxied request** ([publish_keygate_api.rs:1550-1559](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L1550-L1559)).
  4. `secret_encoding_variants` ([macaroon.rs:530-548](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/macaroon.rs#L530-L548)) registers base64 only at phase 0 (`secret[0..]`); base64-encoded secrets inside larger strings with offset `mod 3 != 0` evade scrubbing.
- **Fix:** Store a shared `reqwest::Client` on `AppState`; reject non-`identity` `Content-Encoding` in `handle_keygate_proxy` just like `gateway.rs`; replace per-byte BLAKE3 with Aho-Corasick / rolling Rabin-Karp prefilter (or offload scrubbing to `spawn_blocking`), and register all 3 base64 alignment phases (`[0..]`, `[1..]`, `[2..]`) when indexing windows.

### H7. `programs_api` Trigger Listener Drops Events (`RecvError::Lagged`), Drops Multi-Effect Events, and Blocks Tokio Workers Under `std::sync::Mutex`
- **Locations:** [programs_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L583-L793), [programs_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L877-L1037), [programs_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L2741-L2765), [runtime.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime.rs#L601-L623)
- **Mechanics & Impact:**
  1. `ensure_trigger_listener` awaits `dispatch_event_to_triggers(...).await` **sequentially inside the broadcast receiver loop** ([programs_api.rs:895-899](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L895-L899)). A single trigger taking up to 30s (or `runCheck` up to 300s) stalls channel draining, causing `RecvError::Lagged(_)` to silently drop all subsequent workspace events.
  2. `TriggerWindow::admit` deduplicates by `(slug, ev.seq)` instead of `(slug, ev.seq, eff_idx)` ([programs_api.rs:968-997](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L968-L997)), dropping every effect after the first in any multi-effect `WorkspaceEvent`; its 64/min cap is workspace-global so one noisy trigger starves all others.
  3. `ensure_workspace_programs` acquires a **`std::sync::Mutex`** (`program_install_locks`) inside async Axum handlers on every `GET`/`PUT`/`POST` and runs blocking SQLite queries, `BareHost::open`, git tree reads, and `oxc` compilation on Tokio worker threads.
  4. `run_journaled_step` ([runtime.rs:601-623](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime.rs#L601-L623)) holds `std::sync::Mutex<BudgetLedger>` across `journal.record_completed(...)` (synchronous `fsync` + rename / SQLite upsert) AND `host.on_step_progress(...)`, blocking concurrent `StepBudget::report` calls across `Promise.all` workers.
  5. `mark_dispatched` adds `step_key` to `doc.pending` before `exec_fn`; if `exec_fn` returns a deterministic validation/host error (or `ledger.tripped` fires at line 602 after `exec_fn` succeeds), `doc.pending` is never cleared and permanently bricks future resumes (`parse_validated_journal_doc:99`).
- **Fix:** Dispatch triggers onto a bounded worker queue/semaphore (never `.await` program execution inside the broadcast recv loop); key `TriggerWindow` by `(slug, ev.seq, eff_idx)` with per-slug rate limits and a `HashSet`; cache workspace program hydration (invalidate on `PUT` or push hook) and move blocking SQLite/`gix`/QuickJS calls onto `spawn_blocking`; release `ledger` mutex immediately after reading `new_total` before calling `record_completed` / `on_step_progress`.

### H8. `pump_hmr_websocket` Blocking Thread-Pool Exhaustion & Cross-Origin WS Hijacking (`preview_api.rs`)
- **Locations:** [preview_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L674-L678), [preview_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L789-L802), [preview_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L904-L954)
- **Mechanics & Impact:**
  1. Each HMR WebSocket connection spawns a `tokio::task::spawn_blocking` OS thread running synchronous `tungstenite` in a **20ms `SO_RCVTIMEO` busy-poll loop** (50 wakeups/sec/connection). 512 idle WebSockets completely exhaust Tokio's default blocking pool, deadlocking all blocking tasks across `sigd`.
  2. `resolve_preview_artifact` ([preview_api.rs:105-121](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L105-L121)) calls `host.list_tree_files` (full repo walk) on every single asset request and reads the entire blob into RAM *before* checking `bytes.len() > MAX_PREVIEW_BLOB_BYTES` (OOM on large committed files).
- **Fix:** Replace `spawn_blocking` + sync `tungstenite` with async `tokio_tungstenite::connect_async` (already in `Cargo.toml`) with a bounded concurrent WebSocket cap. In `resolve_preview_artifact`, use `BareSession::lookup_path_blob` + `repo.find_header(id).size()` before reading blob bytes.

### H9. `LinuxBwrapDriver` `PR_SET_PDEATHSIG` Thread-Exit Kill Hazard, Submount Bypass, and Zombie/Blocking-Drop Leaks
- **Locations:** [attach.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/linux/attach.rs#L27-L39), [linux/mod.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/linux/mod.rs#L345-L347), [sandbox.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs#L601-L648), [programs_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L2314-L2339)
- **Mechanics & Impact:**
  1. Linux binds `PR_SET_PDEATHSIG` to the **spawning OS thread**, not process. Calling `LinuxBwrapDriver::spawn` from ephemeral or Tokio `spawn_blocking` threads causes the kernel to `SIGKILL` live sandboxes whenever that thread idles out.
  2. `is_on_cgroup2_mount` ([linux/mod.rs:345-347](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/linux/mod.rs#L345-L347)) uses `cgroup2_mounts().iter().any(|m| path.starts_with(m))`, returning `true` even if a non-`cgroup2` filesystem (e.g. `tmpfs`) is mounted beneath `/sys/fs/cgroup`.
  3. In `SandboxHandle::wait_with_stdout` ([sandbox.rs:619-638](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs#L619-L638)), when `observe` returns `Err` (e.g. budget cap tripped), `tokio::try_join!` cancels `wait` and returns early **without `child.kill().await` / `wait()`**, leaking a zombie child AND triggering `RunCgroup::drop` (`teardown_blocking` with `std::thread::sleep` up to 750ms directly on a Tokio async worker thread!).
  4. `AgentExecution::run_named` ([programs_api.rs:2314-2339](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L2314-L2339)) likewise leaks zombies on timeout/ingest error (never awaits `child.wait()`) and on Windows relies on PID-racy `taskkill /PID` via `ChildGroup` instead of `ChildJobGuard`.
- **Fix:** Spawn `LinuxBwrapDriver` children from a dedicated long-lived OS spawner thread (or remove `PR_SET_PDEATHSIG` and rely on `--die-with-parent` + `cgroup.kill` from the long-lived supervisor). Verify cgroup2 via `statfs` `f_type == CGROUP2_SUPER_MAGIC` or longest-prefix mount lookup. On `observe` error/timeout in both `wait_with_stdout` and `run_named`, always reap `child` (`kill().await` + `wait().await`) and run `finish_cgroup(None).await` asynchronously before returning.

### H10. Unbounded Memory DoS & Slowloris in `CapabilityGateway`, `PreviewProxyServer`, and `http_wire`
- **Locations:** [gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L415-L451), [gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L708-L709), [gateway.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L781-L789), [http_wire.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/http_wire.rs#L151-L364), [preview.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs#L845-L896)
- **Mechanics & Impact:**
  1. `GatewayLedger::reserve_worst_case` inserts `UnifiedShard` entries into `self.macaroon_scopes` **before** the admission check ([gateway.rs:415-420](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L415-L420)). Any holder of a single valid macaroon can perform offline attenuation (appending unique `RunId` + `CeilingNanoUsd` caveats) to insert unlimited shards into RAM even on `402`-rejected requests (unbounded OOM).
  2. `SharedGatewayState::audit_log` (`Vec<GatewayAuditRecord>`) and `SealedVault::retired_records` grow without bound forever.
  3. Neither `handle_gateway_conn` nor `handle_preview_conn` imposes a connection limit or read/write timeout on `read_http_request` / `write_http_response` (trivial Slowloris FD/task exhaustion).
- **Fix:** Bound concurrent connections with a `Semaphore`, wrap `read_http_request`/`write_http_response` in strict `tokio::time::timeout`, make `audit_log` a bounded ring buffer (`VecDeque` capped at e.g. 10k), refuse creating `macaroon_scopes` before dry-run admission passes, and enforce an LRU/expiry eviction cap on `macaroon_scopes` keyed by `ExpiresAtMs`.

### H11. Parent-Child Pipe Deadlock, Unbounded ODB Thrashing, and Missing `--no-deref` in `sig-vcs`
- **Locations:** [bare_host.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/bare_host.rs#L1056-L1074), [bare_host.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/bare_host.rs#L1233-L1259), [bare_host.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/bare_host.rs#L1499-L1514), [bare_host.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/bare_host.rs#L1588-L1600), [jail.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs#L551-L586)
- **Mechanics & Impact:**
  1. `update_temp_index_paths` ([bare_host.rs:1499-1514](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/bare_host.rs#L1499-L1514)) pipes `stdin`, `stdout`, and `stderr`, then blocks in `stdin.write_all(&buf)` before reading `stdout`/`stderr` -> classic pipe deadlock if `paths` > pipe buffer and `git update-index` fills stderr.
  2. `capture_shared_checkout_checkpoint_receipt` ([bare_host.rs:1233-1259](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/bare_host.rs#L1233-L1259)) reads and writes loose ODB blobs via `repo.write_blob` for **every single tracked file in the repository on every checkpoint** (even unchanged files!) and follows symlinks via `fs::read` (TOCTOU after `verify_no_symlink_escape`).
  3. `cas_update_ref` ([bare_host.rs:1595](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/bare_host.rs#L1595)) omits `--no-deref` (and `campaign_api.rs:2364` also omits both `--no-deref`, old-oid CAS, and `repo_lock`).
  4. `capture_isolated_worktree_receipt_with_modes` ([bare_host.rs:1056-1066](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/bare_host.rs#L1056-L1066)) does not validate `executable_paths` with `validate_repo_rel_path` / `verify_no_symlink_escape`.
  5. `verify_push_jail` ([jail.rs:551-586](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs#L551-L586)) fails closed with `RepositoryError("invalid raw diff record")` on **any push containing an empty commit** (`git commit --allow-empty` produces a bare `\n` record without `:`), and `is_test_definition_path` misses Rust inline `#[cfg(test)]`, `build.rs`, `pyproject.toml`, `vitest.config.*`, and `Makefile`.
- **Fix:** Spawn a writer thread (or drain stdout/stderr concurrently) in `update_temp_index_paths`. Hash blob SHA-1 in memory before calling `repo.write_blob` (skip writing if `new_oid == old_oid`) and open with `O_NOFOLLOW` + bounded read. Add `--no-deref` to `cas_update_ref` and `campaign_api.rs` (under `repo_lock`). Skip empty/newline-only segments in `jail.rs:559`.

### H12. `pricing.rs` Silent Overflow Fail-Open, Per-Turn `costUSD` Drop, and Model Spoofing
- **Locations:** [pricing.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/pricing.rs#L150), [pricing.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/pricing.rs#L355-L363), [pricing.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/pricing.rs#L399-L413), [pricing.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/pricing.rs#L480-L500)
- **Snippet:**
  ```rust
  // crates/sigd/src/pricing.rs:399-413
  if let Ok(step_pico) = price_turn_tokens(&lookup.tariff(), &delta) {
      self.total_pico = self.total_pico.checked_add(step_pico).unwrap_or(Pico(i128::MAX / 2));
  }
  if let Some(prov_p) = provider_total_pico {
      if prov_p > self.total_pico { self.total_pico = prov_p; }
  }
  ```
- **Mechanics & Impact:**
  1. If `price_turn_tokens` returns `Err(MoneyError::Overflow)`, `if let Ok(...)` **silently adds `$0`** instead of saturating to `i128::MAX / 2` and tripping budget caps.
  2. `apply_delta` compares `provider_total_pico` as a **cumulative** total (`if prov_p > self.total_pico`), yet `"assistant"` (`line 480`), `"turn.completed"` (`line 564`), and generic `_` (`line 599`) pass **per-turn** `costUSD` into it — silently discarding provider costs on turn 2+ whenever `turn_cost <= cumulative`.
  3. `parse_usd_json_to_pico` ([pricing.rs:150](file:///Users/ember/sig/sig-v2/crates/sigd/src/pricing.rs#L150)) rejects scientific notation (`e`/`E`), silently returning `None` on sub-millidollar JSON numbers like `5e-6`.
  4. `note_model` lets any custom/untrusted stream emit `{"model":"glm-5.3-flash"}` mid-stream to downgrade its own billing tariff.
- **Fix:** Saturate `total_pico` to `Pico(i128::MAX / 2)` on `Err(MoneyError::Overflow)`. Distinguish cumulative `total_cost_usd` (`max` against `total_pico`) from incremental per-turn `costUSD` (add per-turn excess). Support exponent notation in `parse_usd_json_to_pico`. For configured models, never allow stream-reported model strings to lower the tariff below `configured_model`.

---

## MEDIUM

### M1. `sig-cli` Bugs across `wrap.rs`, `mcp.rs`, `hooks.rs`, `gate.rs`, `api.rs`, `main.rs`
- **`wrap.rs` PTY stall, missing raw mode, thread leak, & cleanup bugs:**
  - [wrap.rs:463](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs#L463): `tx.blocking_send` into `mpsc::channel(256)` stalls local stdout passthrough and blocks the child PTY whenever `sigd` frame upload (`post_frames`, 120s timeout) slows down.
  - [wrap.rs:375-390](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs#L375-L390): Never switches host TTY stdin to raw mode (double echo, Ctrl+C kills `sig wrap` instead of forwarding to child, skipping checkpoint/cleanup) and spawns a detached stdin thread that leaks.
  - [wrap.rs:27-31,129-137,768-772](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs#L27-L31): `Scratch::drop` uses plain `remove_dir_all` (fails on read-only dirs), skips `remove_worktree_in` on error returns, and `Checkout::checkpoint` omits `--no-deref`.
- **`mcp.rs` blocking stdin on Tokio, unbounded line read, & infinite steer redelivery:**
  - [mcp.rs:333](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/mcp.rs#L333): Iterates blocking `stdin.lock().lines()` across `.await` points with no line-length cap; silently drops invalid JSON instead of returning JSON-RPC `-32700`.
  - [mcp.rs:313-316](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/mcp.rs#L313-L316) + [api.rs:395-398,425-428](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/api.rs#L395-L398): `sig_inbox_poll` passes `owner = None` (leaking all runs' answered questions when `run_id` is omitted) and `drain_steers(None)` omits `ack=1` (causing infinite steer re-delivery).
  - [mcp.rs:358-361](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/mcp.rs#L358-L361): Unescaped XML attribute interpolation of `display_name`/`workspace_slug` in `initialize` instructions.
- **`hooks.rs` 150ms deadline vs full snapshot & unbounded receipt files:**
  - [hooks.rs:9,33,68-78](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/hooks.rs#L9-L78): `poll_inbox` downloads the full workspace `/snapshot` inside a 150ms deadline, silently dropping steers/answers on any non-tiny workspace; leaves permanent files in `hook-deliveries/` forever with no GC; emits `additionalContext: ""` even when 0 items were delivered.
- **`gate.rs` broken on Windows + symlink TOCTOU:**
  - [gate.rs:31-35,53](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/gate.rs#L31-L53): On Windows, `strip_prefix(root)?.to_str()` yields `\` separators, which `validate_repo_rel_path` unconditionally rejects — breaking `sig calibrate-gate` for any nested fixture directory on Windows. Opens files without `O_NOFOLLOW`.
- **`api.rs` & `main.rs` URL injection & CLI secret exposure:**
  - [api.rs:182,274,298,347](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/api.rs#L182-L347) & [main.rs:852,1035,1140,1207,1443,1674,1747](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/main.rs#L852): User-supplied IDs/slugs interpolated raw into URL paths without percent-encoding or validation.
  - [main.rs:344,586](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/main.rs#L344): `--api-key` and `--token` accepted only via CLI argv (exposed in shell history and `/proc/<pid>/cmdline`).
  - [api.rs:36-41](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/api.rs#L36-L41): `StoredProfile::load` does not check `0600` permissions or `O_NOFOLLOW`.
- **Fix:** Use `tokio::io::BufReader::new(tokio::io::stdin())` with bounded line reads in `mcp.rs`; pass `Some(principal_id)` and a server-side `inbox` endpoint (avoiding full `/snapshot`) in `mcp.rs`/`hooks.rs`/`wrap.rs`; normalize `\` -> `/` in `gate.rs`; add raw-mode guard + non-blocking drop/spool on slow uploads in `wrap.rs`; validate/encode all URL path segments and support `--api-key-stdin`/env in `main.rs`.

### M2. `campaign_api.rs` Accounting, Concurrency, Verification, and Cleanup Bugs
- **Locations:** [campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L862-L874), [campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L1243-L1251), [campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L1570-L1625), [campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L2110-L2125), [campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L2573-L2579), [campaign_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L2783-L2796)
- **Issues:**
  1. **`2N + 1` SQLite queries in `list_campaigns_handler`:** Fetches all campaigns, then per campaign calls `merge_campaign_steers_from_store`, issuing both `steers_for_campaign` and a redundant `get_campaign_from_store` per row.
  2. **`test_cmd == None` passes gate:** Sets `test_passed = false`, `CompositionCleanUnverified`, yet `test_gate_ok` checks `!= VerificationFailed` (`true`), letting unverified commits enqueue for merge on reviewer `PASS`.
  3. **Truncated long lines drop billing & unbounded stderr:** `read_until(b'\n')` with `.take(4 MiB)` splits >4 MiB JSONL lines into invalid JSON fragments (dropping usage metering), and `stderr_task` writes unbounded bytes to `run_streams`.
  4. **Client disconnect on `wait: true` abandons campaign:** Cancelling the HTTP future drops `drive_campaign` mid-flight without settling `total_spent_nd`, without removing scratch/worktree, leaving `CampaignState::Running` stuck in SQLite until restart, and detaching `stderr_task`.
  5. Plain `fs::remove_dir_all(&scratch)` ([lines 2123, 2528, 2685](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L2123)) leaks scratch trees if any directory was `chmod 0500`ed (should use `WritableCleanupGuard`).
- **Fix:** Always run `drive_campaign` inside a detached `tokio::spawn` task (await its `JoinHandle` when `wait: true` so client disconnect does not abort cleanup/settlement), wrap scratch dirs in `WritableCleanupGuard`, fail closed or flag unverified merges when `test_cmd` is absent, bound total stdout/stderr stream bytes, and batch-load steers in `list_campaigns_handler`.

### M3. `programs_api.rs`, `publish_keygate_api.rs`, `merge_train.rs`, `windows/` Secondary Bugs
- **Locations:**
  - [programs_api.rs:3079](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L3079): Resuming a program without specifying `budget_limit_nd` clamps a larger prior budget (e.g. `$10`) down to `default_budget_nd()` (`$2`).
  - [programs_api.rs:2398](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L2398): Hardcodes `money_class` to `classify_harness_money_class("glm", &[])` regardless of actual harnesses spawned.
  - [programs_api.rs:2610-2614](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L2610-L2614): Full `O(F)` `verify_fact_id` re-hash over every fact in workspace history on every policy/merge check.
  - [programs_api.rs:492-518](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L492-L518): `hydrate_workspace_from_store` marks imported `Running` runs `Interrupted` only in RAM (not persisted to SQLite) and does not refresh `state.program_sessions`.
  - [publish_keygate_api.rs:2252-2266](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L2252-L2266): `import_bundle_handler` silently ignores `?ws_id=...` if `?slug=...` is omitted, and executes all synchronous bundle file I/O + `import_workspace` directly on Tokio worker threads.
  - [publish_keygate_api.rs:1762,1832](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L1762): Multi-value upstream response headers overwrite each other via `headers_mut().insert(...)` instead of `append(...)`.
  - [merge_train.rs:582-596,737,860,1068](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs#L582-L596): Synchronous `git` subprocesses block Tokio workers inside `run_batch_async`; `enforce_supply_chain_jail == false` leaves `test_def_modified` unset (`false`) on jail-errored candidates; duplicate candidates corrupt `results` via `list.iter().position(...)`.
  - [windows/driver.rs:762-773](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/windows/driver.rs#L762-L773): On bounded channel overflow (`OBSERVER_CHANNEL_CHUNKS = 512`), `Transcript::push` drops `g.observer` and allows the child to keep running unmonitored until exit before `take_observer_error()` finally kills it (disabling live spend metering mid-run on bursty ConPTY output).
  - [windows/teardown.rs:145-153](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/windows/teardown.rs#L145-L153) & [sandbox.rs:50-53](file:///Users/ember/sig/sig-v2/crates/sigd/src/sandbox.rs#L50-L53): Both mutate permissions/readonly bits on hardlinked files (`nlink > 1`), affecting files outside the scratch tree.
- **Fix:** Make `RunProgramReq::budget_limit_nd` `Option<i64>` so resume inherits `prev.budget_limit_nd`; move bundle import/export and `MergeTrain` git calls to `spawn_blocking`; use `headers_mut().append`; check `nlink == 1` before mutating file modes; terminate Windows jobs immediately on observer overflow.

---

## ARCHITECTURAL / UNWIRED / SEMANTIC FAKERY

### A1. `crates/sig-wasm-rt` Is a 100% Disconnected Orphan Crate (~3,334 LOC + `wasmtime 49`)
- **Evidence:** Workspace member in [Cargo.toml:15,44](file:///Users/ember/sig/sig-v2/Cargo.toml#L15-L44), but **zero** other crates (`sigd`, `sig-cli`, `sig-programs`, `sig-sim`) depend on or import `sig-wasm-rt`. It drags the entire `wasmtime = 49` + Cranelift dependency graph into the workspace solely for its own unit/integration test (`tests/determinism_and_multiverse.rs`), duplicating `sig-sim`'s multiverse sweep (`POST /multiverse/sweep`).
- **Internal defects inside the orphan crate itself:**
  1. **Unsound snapshot/restore ([snapshot.rs:887-1058](file:///Users/ember/sig/sig-v2/crates/sig-wasm-rt/src/snapshot.rs#L887-L1058)):** `DeterministicEngineConfig` enables `max_tables: 4`, `max_table_elements: 4096`, and `wasm_bulk_memory(true)`, yet `capture_snapshot`/`restore_and_branch` never snapshot or restore Wasm tables (`table.set`/`table.grow`) or dropped passive data/elem segments (`data.drop`/`elem.drop`), leaking state across warm-instance branches.
  2. **`.wat` bypasses mutable-global export synthesis ([wasm_rewrite.rs:30-33](file:///Users/ember/sig/sig-v2/crates/sig-wasm-rt/src/wasm_rewrite.rs#L30-L33)):** Returns non-binary `.wat` text unchanged, silently skipping synthetic exports for unexported mutable globals.
  3. **Unbounded host RAM ([host.rs:468-497,876-883,1270-1296](file:///Users/ember/sig/sig-v2/crates/sig-wasm-rt/src/host.rs#L1270-L1296)):** `AssertionTracker::records`, `kind_conflicts`, `EffectTrace::delta`, and `PeerWorldState::committed_ops` have zero size caps.
  4. **N× assertion inflation ([snapshot.rs:1291-1297](file:///Users/ember/sig/sig-v2/crates/sig-wasm-rt/src/snapshot.rs#L1291-L1297)):** `explore_branches` merges `state.assertions` (which starts from `snapshot.assertions` on each branch) into `aggregate_assertions` on every iteration, multiplying pre-snapshot hit/conflict counts by `num_branches`. `WasmReactor::init` ([snapshot.rs:702](file:///Users/ember/sig/sig-v2/crates/sig-wasm-rt/src/snapshot.rs#L702)) also does not forbid double-initialization.
- **Fix:** Either delete `crates/sig-wasm-rt` and drop `wasmtime` from `Cargo.toml`, or wire it as a real execution backend after fixing table/segment snapshotting, WAT rewriting, and host memory caps.

### A2. `GateCalibrator` / `calibrate_gate` Cryptographic Receipt Theater
- **Locations:** [reflective_gate.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/reflective_gate.rs#L272-L381), [gate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/gate_api.rs#L89-L118)
- **Mechanics & Impact:** `gate_api::calibrate` creates a disposable `/tmp/sig-fixtures-<uuid>` directory, calls `sig_exec::calibrate_gate(&gate, &gold, &mutants)`, and deletes the temp dir on return (`Fixtures::drop`). `calibrate_gate` initializes a process-local random `MasterKey` inside a private `static OnceLock<GateCalibrator>` and computes `receipt_blake3` over `(gate, gold_temp_path, mutant_temp_paths, wire)` — signing ephemeral deleted `/tmp` path strings (not fixture file digests) under an unpersisted throwaway key. `GateCalibrator::verify` is **never called anywhere in production code**.
- **Fix:** Derive `GateCalibrator` from `sigd`'s persistent custody key, hash canonical `(rel_path, content_blake3)` of `gold` and `mutants` instead of temp directory paths, and persist/verify receipts at the merge/gate enforcement boundary (or remove the fake `receipt_blake3` field).

### A3. Unwired `PreviewProxyServer` & Split-Brain In-Memory State Lost on `sigd` Restart
- **Locations:** [preview.rs:803-896](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs#L803-L896), [publish_keygate_api.rs:326,582-601](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L326), [gateway.rs:317-370](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L317-L370), [preview_api.rs:482-484](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L482-L484)
- **Mechanics & Impact:**
  1. `PreviewProxyServer` (the RFC 6761 `<run>--<port>.preview.localhost` subdomain isolation TCP server) is **never instantiated by `sigd`** (only tested in `tooth_exec.rs`). `sigd` serves live previews exclusively via same-origin Axum path routes `/v1/w/{ws}/preview-live/...`.
  2. **`CapabilityGateway.upstreams` is never persisted:** `save_vault` writes only `vault.bin` (ciphertexts); `upstreams: HashMap<String, ProviderUpstream>` (`base_url`, `auth_style`) is initialized empty on every `sigd` restart (`publish_keygate_api.rs:326`), breaking every registered provider except auto-detected `zai`!
  3. **`GatewayLedger.macaroon_scopes` & `unreconciled` are in-memory only:** Restarting `sigd` resets all offline-attenuated `CeilingNanoUsd` macaroon sub-scope spend to `$0` and breaks `reconcile_unknown_liability` for pre-restart liabilities (because `build_hydrated_shard` synthesizes `res_id = 2` without inserting into `self.unreconciled`).
  4. **`AppState.live_previews` & `preview_signer` are in-memory only:** Restarting `sigd` orphans all `run.preview_url` pointers stored in SQLite.
  5. **Ledger split-brain on SQLite write failure:** `KeygateSpend` (`publish_keygate_api.rs:1035-1098`) mutates in-memory `GatewayLedger` then logs-and-ignores `store_leg` SQLite errors, causing permanent divergence between RAM and DB.
- **Fix:** Persist `(ws_id, provider, base_url, auth_style)` metadata alongside `vault.bin` (or in SQLite) and reload on boot; persist `macaroon_scopes` and unreconciled hold IDs in SQLite; either wire `PreviewProxyServer` into `sigd` or remove it.

### A4. `PrioritySemaphore` & `CacheLeaseDir` Are Unused Theater in `sig worker`
- **Locations:** [worker.rs:249-253,466-524](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/worker.rs#L466-L524), [priority_semaphore.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/priority_semaphore.rs#L1-L372), [cache_lease.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/cache_lease.rs#L1-L567)
- **Mechanics & Impact:** `WorkerCmd::Daemon` accepts `--concurrency` and creates `PrioritySemaphore::new(concurrency.max(1))`, then awaits `execute_leased_job(...).await?` **sequentially inside a single `loop`** without spawning tasks — concurrency is permanently 1, `PrioritySemaphore` never queues or prioritizes anything, and any transient error crashes the daemon. Similarly, `CacheLeaseDir`'s `GcEvictGuard` / `run_gc_if_idle` / `acquire_bootstrapped_activity_lease` are never called anywhere in `sigd` or `sig-cli`; there is no CAS cache or GC daemon to coordinate with `leases.lock`.
- **Fix:** Either actually spawn bounded concurrent worker tasks in `WorkerCmd::Daemon` (with `JoinSet` + error isolation) and wire real cache GC to `CacheLeaseDir`, or remove the dead `PrioritySemaphore`/`CacheLeaseDir` ceremony from `worker.rs`.

---

## JARGON LEAKS & WORKSHOP-COLLAGE / SCI-FI SIDEQUESTS

| Category | Identifier / Artifact | Exact Location(s) | Action |
|---|---|---|---|
| **Leaked internal model names** | `gpt-6.2-astra` | [campaign_api.rs:93](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L93), [pricing.rs:761](file:///Users/ember/sig/sig-v2/crates/sigd/src/pricing.rs#L761), [main.rs:485](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/main.rs#L485), [scout-fanout-arbiter.ts:105,131](file:///Users/ember/sig/sig-v2/crates/sig-programs/programs/scout-fanout-arbiter.ts#L105), [competing-family-spike.ts:51](file:///Users/ember/sig/sig-v2/crates/sig-programs/programs/competing-family-spike.ts#L51), [jail.rs:14](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs#L14), [merge_train.rs:5](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs#L5) | Replace with public model IDs / neutral comments. |
| **Leaked internal model names** | `claude-fable-5-2` | [pricing.rs:733-734](file:///Users/ember/sig/sig-v2/crates/sigd/src/pricing.rs#L733-L734), [session.rs:255](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/session.rs#L255), [scout-fanout-arbiter.ts:201](file:///Users/ember/sig/sig-v2/crates/sig-programs/programs/scout-fanout-arbiter.ts#L201) | Replace with public model IDs. |
| **Leaked internal model / test filenames** | `astra_blindspot_teeth.rs`, `tooth_shikka_primitives.rs` | [crates/sig-exec/tests/astra_blindspot_teeth.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/tests/astra_blindspot_teeth.rs), [crates/sig-vcs/tests/astra_blindspot_teeth.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/tests/astra_blindspot_teeth.rs), [crates/sig-exec/tests/tooth_shikka_primitives.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/tests/tooth_shikka_primitives.rs) | Rename test files neutrally. |
| **Personal PII & internal tooling leak** | `bobb@ember.software`, `tokeman`, `TOKEMAN_SESSION_SPENDS`, `SIG_TOKEMAN_CLAUDE_ACCOUNT` | [campaign_api.rs:10,1407,1420-1433](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L1407-L1433), [pricing.rs:62,101](file:///Users/ember/sig/sig-v2/crates/sigd/src/pricing.rs#L62) | **Remove hardcoded personal email & `tokeman` binary assumption immediately**; configure CLI wrapper cleanly via user config. |
| **Workshop collage leaks** | `shikka`, `landd` / `landd-train` | [cache_lease.rs:1,409](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/cache_lease.rs#L1), [priority_semaphore.rs:1](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/priority_semaphore.rs#L1), [worker.rs:7,249](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/worker.rs#L7), [merge_train.rs:3,385](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs#L3) | Strip private repo provenance names from doc-comments and code comments. |
| **LARP / sci-fi identifiers & sidequests** | `CapabilityFrustum`, `eclosion`, `Multiverse` / `MultiverseReport` / `multiverse/sweep` | [programs_api.rs:833](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L833) (`CapabilityFrustum`), [main.rs:400,426](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/main.rs#L400) (`first-person eclosion packs`), [main.rs:138,1063,1084,1166-1167](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/main.rs#L138) (`Multiverse` CLI), entire [crates/sig-wasm-rt](file:///Users/ember/sig/sig-v2/crates/sig-wasm-rt/src/snapshot.rs#L1247-L1331) | Rename `CapabilityFrustum` -> `AccessScope`, `eclosion pack` -> `resume context pack`, `multiverse` -> `property-sim` / `fault-sim`, and remove the disconnected `sig-wasm-rt` duplicate. |
