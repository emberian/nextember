# Deep Source Audit #1 — Daemon Kernel, MergeTrain, VerifyLadder, Keygate & Git/MCP

**Commit Audited:** `fa0c2319` (`/Users/ember/sig/sig-v2`, strictly read-only)
**Primary Scope:** `crates/sigd/src/**`, `crates/sig-exec/src/**`, `crates/sig-vcs/src/**`, `crates/sig-git-export/src/**` (with seam cross-checks into `crates/sig-cli/src/**`, `crates/sig-store/src/**`, and `packages/sdk/src/**`).

---

## Executive Overview & Top-20 Impact Ranking

`sig-v2` has genuinely extraordinary bones: pure-Rust `gix` bare-ODB primitives (`BareHost`), product-DFA scope globs, cryptographic `FactId` / Ed25519 custody receipts, a seekable Zstandard live stream hub with split-secret holdback, Macaroon-style `SigCapV1` / one-shot `SigDischargeV1` tokens, AST-keyed merge (`keyed.rs`), `LeanPool`, `FloatingWorld` signature-drift obligations, and durable journaled TypeScript programs.

Yet across the daemon/exec/VCS stack, **several flagship subsystems silently defeat themselves in production**—either disabling their own fast/sound paths via 5-line bailouts, running O(repo) or O(history) work per request/tick, disagreeing across OS/module boundaries, or wrapping zero-copy ODB primitives in 100+ subprocess `git` loops.

| Rank | Category | Severity | Subsystem & Anchor | Summary |
| :--- | :--- | :--- | :--- | :--- |
| **1** | Footshooting (Security) | **Critical** | `sig-vcs/src/jail.rs:225-227, 353-384` vs `worktree_prep.rs:38-40` | **Supply-chain jail bypass:** Agent pushes can plant/modify `.agents/prepare`, `.sig/prepare`, `.agents/linked`, and `.sig/linked`; `.agents/**` isn't even hashed in `test_def_blake3`, and `sig wrap` executes `.agents/prepare` unsandboxed on developer hosts. |
| **2** | Miswiring / Footshooting | **Critical** | `sig-exec/src/sandbox/mod.rs:89-94` vs `sigd/src/merge_api/mod.rs:330, 1524, 3126, 3483` | **macOS & Windows permanently bricked on conflict resolution & green `MergeTrain`:** `OriginTrust::VerifiedSandbox` is emitted *only* on Linux `bwrap --unshare-net`; macOS Seatbelt and Windows Job sandboxes emit `PeerAttested`, causing `require_resolution_precheck` to 409 every stitched conflict resolution and `run_train` to stamp `NeedsReverification` forever. |
| **3** | Miswiring / Theater | **High** | `sigd/src/verify_ladder.rs:1959-2060` & `verify_ladder/lean_pool.rs:370` | **`LeanPool` (704 LOC) has a 0.0% hit rate in production:** Instantiated as a stack local inside `VerifyLadder::run_tree` where every command is a distinct `.lean` file, then dropped at the end of `run_tree` (`SIGKILL`ing every `lean --server` after 1 file). Incremental `didChange` and `IDLE_TTL = 300s` never execute outside unit tests. |
| **4** | Miswiring / Footshooting | **High** | `sigd/src/verify_ladder.rs:1009-1030, 1230-1268, 1925` + `sig-exec/src/sandbox/mod.rs:514` | **`VerifyLadder` breaks every Rust repo with external crates:** `ProbeCheckout` materializes a bare checkout with empty `HOME=/work`, no `$CARGO_HOME`, no donor `target/`, and no network, then runs `cargo metadata --offline` / `cargo check --offline`. |
| **5** | Footshooting (Concurrency) | **High** | `sigd/src/custody_sign.rs:747-753` + `core_api.rs:2236, 2422` | **Data race & stale-clobber on `WorkspaceClaimsState`:** `workspace_claims_state` locks the mutex, unconditionally overwrites `*claims = store.load_claims(ws_id)?`, and unlocks before returning the `Arc<Mutex<...>>`. A concurrent `GET /claims` clobbers in-flight `POST /claims` fence updates back to stale DB state. |
| **6** | Footshooting (Security) | **High** | `sigd/src/cap_auth/mod.rs:451, 538-555` | **One-shot human `SigDischargeV1` burned on failed MCP batch:** `mcp_response_committed` uses `items.iter().any(item_ok)`, so `[ping (ok), tools/call (error)]` permanently consumes the human's single-use step-up discharge token even though the guarded mutation failed. |
| **7** | Footshooting (Security) | **High** | `sigd/src/cap_auth/caveats.rs:351-381, 719` & `cap_auth/mod.rs:960-967, 1405` | **Attenuated `SigCapV1` caveat bypasses & unrevokable sub-tokens:** Multi-repo `AllowedRepos(["a","b"])` drops `rtok.repo_id` to `None`; omitting `repo_id` on default-repo MCP calls skips `(Some(bound), None)`; non-run-bound tokens skip `scope_globs` on `EnqueueMerge`/`UpsertDoc`; in-place attenuation reuses parent `nonce` without recording a revocable child row. |
| **8** | Footshooting (Perf Bomb) | **High** | `sigd/src/code_graph_api.rs:664-677, 1109-1219` | **Unbounded 15s `FloatingWorld` background merge storm:** `worlds::refresh` registers *every historical run ever executed* (missing `!r.state.is_terminal()`), never prunes `floating_worlds`, spawns `git for-each-ref` 3×/repo every 15s, and on every commit to `main` runs `merge_octopus_trees` + full-repo AST loads across all dead runs in workspace history. |
| **9** | Underengineering / Lack of Imagination | **High** | `sig-vcs/src/conflict_algebra/keyed.rs:39, 43, 138-195, 209` | **`keyed.rs` AST merge disables itself on ~90% of real Rust & TS files:** Any `use ...::*;`, `use foo::{self, Bar}`, second `impl T` block, TS `export const` (`lexical_declaration`), or TS value+type dual declaration returns `None` for the *entire file*, falling back to dumb line-diff merge. |
| **10** | Footshooting (Perf) | **High** | `sig-exec/src/gateway/egress.rs:67-115`, `prompt_completion.rs:853`, `preview_api.rs:1490` | **Brand-new `reqwest::Client::builder().build()` per request:** Every Keygate LLM call, every `completePrompt`/`nano_judge` call, and every proxied dev-preview HTTP request rebuilds TLS root stores from scratch with zero TCP/TLS/HTTP2 keep-alive pooling and uncached DNS lookups. |
| **11** | Footshooting (Perf) | **High** | `sigd/src/custody_sign.rs:367-395` + `cap_auth/mod.rs:501, 693` | **Hot-path auth syscalls + async executor blocking:** Every `sig_cap_` check and receipt signature runs `realpath(data_dir)` + `open(O_NOFOLLOW)` + `read` on the seed file *on every cache hit*, plus synchronous SQLite/Postgres queries and `O(ledger_entries)` linear scans directly on Tokio worker threads. |
| **12** | Footshooting (Security / UX) | **High** | `sig-exec/src/gateway/sse.rs:220-248` | **Keygate SSE split-secret leak + 120s keep-alive hang:** `scrubber.scrub_bytes(&line)` runs statelessly per JSON SSE frame so secrets split across 3–6 byte BPE token deltas leak unredacted; meanwhile `ending` buffers `[DONE]`/`message_stop` until upstream EOF or `120s` timeout. |
| **13** | Footshooting (Correctness) | **High** | `sigd/src/sandbox.rs:476-484, 595` & `sig-exec/src/seatbelt_driver.rs:126-129` | **macOS false-positive `SIGKILL` & loopback split:** Transient `/bin/ps` failure (`sample == None`) triggers `sample.is_none_or(...) == true` and immediately `SIGKILL`s the sandbox; `allow_local_bind` grants `network-bind` without `network-outbound` on `localhost`, so servers cannot connect to themselves. |
| **14** | Underengineering (Correctness) | **High** | `sig-vcs/src/jail.rs:172-211` | **False homoglyph rejection of legitimate non-ASCII filenames:** Any pure CJK/Cyrillic/Greek path segment of length 4, 6, 7, 9, 10, 11, 13, 14, or 15 chars is rejected as `"Unicode alias of protected name"` because `!actual.is_ascii()` matches every character. |
| **15** | Miswiring | **Medium-High** | `sigd/src/verify_ladder.rs:691-713, 767-841` + `stream_api.rs:1671` | **Ambient `VerifyLadder` defeats its own coalescer & serializes globally:** `ambient::checkpoint` hardcodes `stop = true` (bypassing `1,500ms` quiescence on every turn), and one single-threaded `loop` runs `run_topic_ladder` serially across every workspace in the daemon. |
| **16** | Miswiring / Security | **Medium-High** | `sigd/src/handoff_api.rs:1304-1371` & `sig-cli/src/worker/handoff_job.rs:237-256` | **Handoff child execution seams broken on both native & worker paths:** `start_native_child` skips `verify_push_jail`, skips `prepare_agent_worktree`, never updates a branch ref, and records `TurnCapsule` before capturing the worktree; `sig worker` posts child stream frames with the worker's token (403ing & dropping logs) instead of `lease.capability_token`. |
| **17** | Footshooting (Perf / ODB) | **Medium-High** | `sig-vcs/src/bare_host/*`, `jail.rs:411, 744`, `preview_api.rs:226`, `stream_api/fork.rs:807-885` | **Full-repo tree flattening & `gix::open` / `git` storms:** `BareHost` reopens `gix::open` per method (`300×` per commit in `compute_test_def_digest_from_entries`); `preview_api` flattens all repo files on *every asset GET*; `fork.rs` spawns up to 131 `git` subprocesses instead of calling `BareHost::patch_candidate`. |
| **18** | Miswiring | **Medium** | `sigd/src/keygate_pool_api.rs:102` vs `185` & `outbox.rs:241, 471, 1391` | **Pool contributor lockout & Outbox bugs:** `add_credential_slot_handler` requires `Owner` (making `SlotOwnedByOther` member contribution unreachable); `outbox` `reconciled_count` reports `0` on owner resolutions, truncates filtered lists at 1,000 rows, and skips `data_dir` path jail when `git-export` feature is off. |
| **19** | Footshooting (Memory / DB) | **Medium** | `sigd/src/step_runner/mod.rs:482-520, 757-777`, `metering.rs:282`, `spend_cap.rs:86` | **Per-step `BudgetGrant` table bloat, 21× full-list poll, & multi-daemon ledger split:** Every agent step inserts a permanent `bg_step_*` grant row and polls `list_budget_grants(ws_id)` up to 21 times; `UnifiedShard.terminal` leaks forever in RAM; `GatewayLedger` is unsynced across Postgres daemons. |
| **20** | Footshooting / Underengineering | **Medium** | `sigd/src/discussions/mod.rs:488-491, 699-713` & `cuts.rs:141-236` | **Discussions scrubber & `@seq` cut scaling:** `scrub_snippet` uses `EchoScrubber::default()` (missing configured provider keys); `resolve_anchor_with_origin` flattens the whole repo per moved anchor; `workspace_cut` decodes and folds every workspace entity even when `thread_id` scopes to 1 topic. |

---

## 1. Footshooting: Security/Custody Holes, Broken Invariants & Performance Traps

### 1.1 [CRITICAL] Supply-Chain Jail Bypass on `.agents/{prepare,linked,cow}` & `.sig/{prepare,linked,cow}`
- **Anchors:**
  - `crates/sig-vcs/src/worktree_prep.rs:38-40, 224-275, 421-515`
  - `crates/sig-vcs/src/jail.rs:153-293, 353-384`
  - `crates/sig-cli/src/wrap.rs:275` (`Checkout::prepare` -> `run_prepare_on_host`)
  - `crates/sigd/src/stream_api/fork.rs:583-591`
- **Mechanism:**
  1. `worktree_prep.rs:38-40` defines two directory prefixes for worktree bootstrap hooks and donor symlinks/CoW trees:
     - `PREPARE_CANDIDATES = [".sig/prepare", ".agents/prepare"]`
     - `LINKED_MANIFEST_CANDIDATES = [".sig/linked", ".agents/linked"]`
     - `COW_MANIFEST_CANDIDATES = [".sig/cow", ".agents/cow"]`
  2. When a developer runs `sig wrap --worktree` or `sig go` on a branch/commit, `Checkout::prepare` executes `.sig/prepare` or `.agents/prepare` **directly on the developer's host outside any OS sandbox** (`run_prepare_on_host`, `worktree_prep.rs:421`). Even on `sigd` (`prepare_agent_worktree`, `step_runner/mod.rs:2824`), once such a commit lands on `default_branch`, `trusted_commit_oid` executes it automatically for every future agent seat.
  3. Yet `match_forbidden_supply_chain_path` (`jail.rs:225-227`) only blocks `.sig/keys/**`! It **allows** agent pushes (`verify_push_jail`) and counterfactual `apply_files` (`fork.rs:1185`) to create or modify `.sig/prepare`, `.agents/prepare`, `.sig/linked`, `.agents/linked`, `.sig/cow`, and `.agents/cow`.
  4. Worse: `is_test_definition_path` (`jail.rs:353-384`) checks `first == ".sig"`, **completely omitting `first == ".agents"`**! Thus an agent push planting an executable `.agents/prepare` script passes `verify_push_jail` cleanly **and** reports `modified_test_files = []` (`test_def_modified = false`), bypassing human `test_def_blake3` ratification in `MergeTrain` and `land_reviewed`!
- **Fix:** Block `.sig/{prepare,linked,cow}` and `.agents/{prepare,linked,cow}` (plus `.cargo/config`, `.cargo/config.toml`, `.envrc`, `.bazelrc`) inside `match_forbidden_supply_chain_path` unless pushed by a human `Owner` with step-up discharge, and add `first == ".agents"` + build-script/toolchain manifests (`rust-toolchain.toml`, `Makefile`, `justfile`, `build.rs`) to `is_test_definition_path`.

---

### 1.2 [CRITICAL] `OriginTrust::VerifiedSandbox` Linux-Only Gate Bricks Conflict Resolution & Green `MergeTrain` on macOS and Windows
- **Anchors:**
  - `crates/sig-exec/src/sandbox/mod.rs:89-94`
  - `crates/sigd/src/merge_api/mod.rs:330, 1524, 3126, 3483, 3529`
  - `crates/sigd/src/verify_ladder.rs:1794`
- **Mechanism:**
  - `IsolationAttestation::origin_trust` (`sig-exec/src/sandbox/mod.rs:89-94`) returns `OriginTrust::VerifiedSandbox` **exclusively** for `IsolationAttestation::LinuxBwrap { unshare_net: true, .. }`. On macOS (`MacSeatbelt`, even with `(deny default)` and zero network!) and Windows (`WinJobConPty`), it returns `OriginTrust::PeerAttested`.
  - Meanwhile, `merge_api/mod.rs` hardcodes `OriginTrust::VerifiedSandbox` in three load-bearing gates:
    1. **`require_resolution_precheck` (`merge_api/mod.rs:1524`):** Requires an `ObservedPayload::ConeVerify` fact at `resolved_oid` with `*origin_trust == OriginTrust::VerifiedSandbox` whenever `repo.test_cmd` is configured. Even if the operator runs `VerifyLadder` (`verify_ladder.rs:1794`) or `ctx.runCheck` (`programs/host_impl.rs:1600`) on that exact `sigd` macOS host, the recorded fact carries `OriginTrust::PeerAttested`. **Result: `POST /merges/{id}/resolve` is 100% impossible (always `409 Conflict`) on macOS and Windows for any repo with `test_cmd`.**
    2. **`latest_cone_passes` (`merge_api/mod.rs:330`):** Rejects `PeerAttested` `ConeVerify` facts emitted by `sigd`'s own Seatbelt runner.
    3. **`run_train` (`merge_api/mod.rs:3126, 3483, 3529`):** Even when `MergeTrain` runs `test_cmd` inside `sigd`'s own macOS Seatbelt sandbox and passes with exit code 0, `sandbox_trust != OriginTrust::VerifiedSandbox` downgrades `tier` to `"composition_clean_unverified"` and stamps `MergeVerificationGate::NeedsReverification` forever.
  - Notice `stream_api/fork.rs:1094-1097` already had to work around this exact bug (`origin_trust == VerifiedSandbox || (nominal_sandbox_trust != VerifiedSandbox && origin_trust == nominal_sandbox_trust && issuer_id == runner.principal_id)`), proving the rest of `merge_api` was left behind!
- **Fix:** Distinguish **issuer custody** (`DaemonRunner` vs `AttestedMeshWorker` vs `UnverifiedPeer`) from **kernel isolation class** (`LinuxBwrapNetns`, `MacSeatbeltNoNet`, `WinJobRestricted`, `LocalWrap`), or promote `MacSeatbelt { network_denied: true }` executed by `sigd`/attested workers to `VerifiedSandbox` when `!public_host_mode` (or per workspace policy).

---

### 1.3 [HIGH] Data Race & Stale-Overwrite on `WorkspaceClaimsState`
- **Anchors:**
  - `crates/sigd/src/custody_sign.rs:747-753`
  - `crates/sigd/src/core_api.rs:2236-2238, 2422-2423`
  - `crates/sigd/src/scope_claims.rs:172-173, 307-318, 782-785`
  - `crates/sigd/src/mcp_http/mod.rs:593, 650, 743`
- **Mechanism:**
  ```rust
  // crates/sigd/src/custody_sign.rs:747-753
  pub(crate) fn workspace_claims_state(state: &AppState, ws_id: &str) -> StoreResult<Arc<Mutex<WorkspaceClaimsState>>> {
      let runtime = state.ws_runtime(ws_id);
      let cell = Arc::clone(&runtime.claims);
      let fresh = state.store.load_claims(ws_id)?;
      *cell.lock().unwrap_or_else(|e| e.into_inner()) = fresh;
      Ok(cell)
  }
  ```
  Look at the lock scope: `load_claims(ws_id)` happens **outside** `cell.lock()`, then `cell.lock()` unconditionally clobbers `*cell = fresh` and **drops the lock** before returning `cell` to the caller!
  - Suppose Thread A (`POST /claims` or `sig_claim_scope`, under `write_semaphore`) acquires `cell.lock()`, commits `version = V + 1` to SQLite, and sets `*guard = staged` (`V + 1`).
  - Concurrently, Thread B (`GET /claims`, under `read_semaphore` — completely disjoint from `write_semaphore`!) calls `workspace_claims_state`, reads `fresh` at `version = V` just before Thread A's SQLite commit, waits on `cell.lock()`, and—immediately after Thread A releases `cell.lock()`—**overwrites `*cell` back to stale `V`**!
  - Thread C (`POST /claims`) then calls `workspace_claims_state` or locks `cell`, observes stale `V` (or races with another reader between `workspace_claims_state` returning `cell` and `cell.lock()` at `scope_claims.rs:173`), causing spurious `Conflict` errors or stale fence visibility.
- **Fix:** Never reload outside the mutex or clobber newer versions! Hold `cell.lock()` across lazy initialization (or compare `fresh.version > guard.version` under the lock), and only reload under `cell.lock()` when `guard` is uninitialized or invalidated by a multi-daemon Postgres version bump.

---

### 1.4 [HIGH] One-Shot Human `SigDischargeV1` Burned on Failed MCP Batch Requests
- **Anchors:** `crates/sigd/src/cap_auth/mod.rs:438-454, 538-555`
- **Mechanism:**
  - `bind_request_action_middleware` stages one-shot `SigDischargeV1` tokens before calling `next.run(req).await`, then commits (permanently burns) them only if the response succeeded (`committed == true`), releasing them for retry on failure (`cap_auth/mod.rs:495-503`).
  - For `/mcp`, `mcp_response_committed` (`cap_auth/mod.rs:438-454`) inspects JSON-RPC batch responses via:
    ```rust
    Value::Array(items) => !items.is_empty() && items.iter().any(item_ok),
    ```
  - If a client sends a standard JSON-RPC batch `[ {"method": "ping", "id": 1}, {"method": "tools/call", "params": {"name": "sig_approve_merge", ...}, "id": 2} ]` and `sig_approve_merge` fails (`result.isError: true` or JSON-RPC `error`), `ping` succeeds (`item_ok == true`), so `any(item_ok)` returns `true` and **burns the human's one-shot discharge token even though the privileged mutation failed!**
- **Fix:** Change `.any(item_ok)` to `.all(item_ok)` (or correlate committed status specifically to the mutating batch items that required the discharge).

---

### 1.5 [HIGH] Attenuated `SigCapV1` Caveat Bypasses & Unrevokable Sub-Tokens
- **Anchors:**
  - `crates/sigd/src/cap_auth/mod.rs:960-967, 1405-1407`
  - `crates/sigd/src/cap_auth/caveats.rs:351-381, 708-743`
- **Mechanism:** Three interacting flaws in non-run-bound attenuated `SigCapV1` capabilities:
  1. **Multi-repo `AllowedRepos` erasure (`cap_auth/mod.rs:960-967`):** `RunTokenCaveats` stores `repo_id: Option<String>`, populated **only when `claims.allowed_repos.len() == 1`**. If an attenuated `SigCapV1` restricts access to 2 of 5 workspace repos (`AllowedRepos(["repo_a", "repo_b"])`), `rtok.repo_id` becomes `None`, silently erasing the repo restriction in `RunTokenCaveats`!
  2. **Omitted `repo_id` bypass on default-repo MCP tools (`caveats.rs:719`):** `check_attenuated_tool` checks `if let (Some(bound_repo), Some(arg_repo)) = (rtok.repo_id.as_deref(), call.arg("repo_id"))`. Many MCP tools (`sig_repo_map`, `sig_symbol_context`, `sig_analyze`, etc.) allow omitting `repo_id` and default to the workspace's first hosted repo (`code_graph_api.rs:68`). When `repo_id` is omitted, `(Some("repo_b"), None)` **skips the check** and reads `repo_a`!
  3. **Non-run-bound command caveat skip (`caveats.rs:351-381`):** In `enforce_run_token_command`, when `rtok.run_id.is_empty()` (a workspace-attenuated capability not bound to one run), `EnqueueMerge`, `UpsertDoc`, `CreateTask`, `PostMessage`, etc. fall straight into `_ => Ok(())` without checking `rtok.scope_globs` or `rtok.allowed_repos`.
  4. **Shared root nonce prevents independent revocation (`cap_auth/mod.rs:1405-1407`):** `mint_capability_token_handler` attenuates an existing `SigCapV1` in-place (appending caveats + chained HMAC tag) while keeping the parent's `nonce` and skipping `store.record_capability(...)`. Thus `GET /capabilities` cannot audit delegated sub-tokens and `POST /capabilities/{id}/revoke` cannot revoke a leaked child sub-token without revoking the parent root token.

---

### 1.6 [HIGH] Keygate SSE Proxy Leaks Split Secrets Across Token Deltas & Hangs 120s on Keep-Alive Upstreams
- **Anchors:** `crates/sig-exec/src/gateway/sse.rs:189-265`, `crates/sig-exec/src/gateway/proxy.rs:703-775`
- **Mechanism:**
  1. **Stateless per-SSE-frame scrubbing misses BPE-split secrets (`sse.rs:220`):**
     `let clean = scrubber.scrub_bytes(&line);` runs statelessly on each SSE JSON line (`data: {"type":"content_block_delta","delta":{"text":"sk-ant-"}}` followed on the next line by `data: {"type":"content_block_delta","delta":{"text":"api03-..."}}`). Because LLMs stream 3–8 byte BPE token deltas wrapped inside separate JSON envelopes, a ≥16-byte secret echoed by the model is split across multiple `delta.text` JSON strings and **never forms a contiguous byte slice on any single SSE line**, bypassing `EchoScrubber` completely!
  2. **120-second tail hang on HTTP keep-alive (`sse.rs:202, 232-248`):**
     When `is_terminal_sse_marker(&clean)` sees `data: [DONE]` or `event: message_stop`, it sets `ending = true` and **suppresses forwarding those final bytes** (`ending_buf.extend_from_slice(&clean)`) while continuing `tokio::time::timeout(KEYGATE_UPSTREAM_TIMEOUT, upstream.chunk()).await` until `Ok(None)` (EOF). If an OpenAI-compatible / vLLM / local proxy upstream doesn't close the chunked stream immediately after `[DONE]`, the client hangs for up to **`KEYGATE_UPSTREAM_TIMEOUT` (120 seconds)** waiting for `[DONE]` even though the response is finished!

---

### 1.7 [HIGH] macOS Sandbox False-Positive `SIGKILL`, Linux RSS Disagreement, & Seatbelt Loopback Split
- **Anchors:**
  - `crates/sigd/src/sandbox.rs:476-484, 501-568, 595`
  - `crates/sig-exec/src/seatbelt.sb:1-32`
  - `crates/sig-exec/src/sandbox/seatbelt_driver.rs:126-129`
- **Mechanism:**
  1. **macOS `sample.is_none_or` kills innocent processes (`sigd/src/sandbox.rs:595`):**
     ```rust
     let exceeded = limit.is_some_and(|bytes| {
         sample.is_none_or(|kib| kib.saturating_mul(1024) > bytes)
     });
     ```
     Every 50ms on macOS, `sample_tree_rss_kib` spawns `/bin/ps -axo pid=,pgid=,rss=` (`sandbox.rs:556` — 20 process spawns per second per active sandbox!). If `/bin/ps` transiently fails (`EAGAIN` under fork pressure, non-zero exit, or race during process exit), `sample` is `None`, **`sample.is_none_or(...)` evaluates `true`**, and `exceeded` **immediately `SIGKILL`s the entire sandbox process group**, falsely reporting an OOM kill! (`is_none_or` is a classic inverted-predicate footshoot—should be `is_some_and`!)
  2. **Linux `peak_rss_bytes` vs `observed_footprint` disagreement (`sandbox.rs:476-484`):**
     On Linux with cgroup v2 active, `ExecOutcome.observed_footprint.peak_memory_bytes` uses exact kernel `memory.peak`, while `ExecOutcome.peak_rss_bytes` uses the noisy 50ms `/proc` userspace poll (`peak_rss`), and the 50ms `/proc` polling thread still runs redundantly even when kernel `memory.max` + `memory.peak` are active.
  3. **macOS Seatbelt `allow_local_bind` half-loopback (`seatbelt_driver.rs:126-129`):**
     When `allow_local_bind = true`, `seatbelt_driver.rs` appends `(allow network-bind (local ip "localhost:*")) (allow network-inbound (local ip "localhost:*"))` **without `(allow network-outbound (remote ip "localhost:*"))`**. Any dev server, test harness, `sccache`, or Lean/Playwright runner that binds `127.0.0.1:0` and connects to its own loopback socket gets `EPERM` on `connect()`! Meanwhile `VerifyLadder` and `MergeTrain` leave `allow_local_bind = false`, breaking any unit test suite on macOS that binds an ephemeral `127.0.0.1:0` socket (whereas Linux `bwrap --unshare-net` brings up an isolated `lo` interface inside the netns!).

---

### 1.8 [HIGH] Self-Inflicted Performance Pathologies Across Daemon, Exec & VCS

1. **Per-Request `reqwest::Client::builder().build()` + Uncached DNS (`sig-exec/src/gateway/egress.rs:67-115`, `proxy.rs:549`, `sigd/src/prompt_completion.rs:853-868`, `sigd/src/preview_api.rs:1490-1496`):**
   - Every Keygate proxy call, every `completePrompt`/`nano_judge` call, and every live-preview HTTP proxy request (`local_http` — hit **hundreds of times per page load** on Vite ES modules!) builds a brand-new `reqwest::Client` (reloading system/webpki TLS root certificates, opening cold TCP+TLS handshakes with zero HTTP/2 multiplexing or keep-alive reuse, plus fresh `tokio::net::lookup_host` DNS queries) and drops it after one request.
2. **6+ Disk Syscalls on Every Custody Key "Cache Hit" (`sigd/src/custody_sign.rs:367-395`):**
   - `load_or_create_workspace_key` is called on every `sig_cap_` request, every Keygate proxy auth check, every `SigDischargeV1` verification, and every signed `MergeReceipt`. On **every cache hit**, it calls `dunce::canonicalize(data_dir)` (`realpath` walks every path component on disk) **and** `verify_cached` -> `read_seed_file` (`symlink_metadata` + `open(O_NOFOLLOW)` + `fstat` + `read_to_end` on `workspace-signing-keys/<ws_id>.seed`). The in-memory `CACHE` saves zero I/O; it only avoids Ed25519 scalar clamping!
3. **Synchronous SQLite/Postgres & Git I/O Directly on Tokio Async Workers:**
   - `async_db.rs` explicitly documents that blocking on a 2-worker Tokio runtime deadlocks/starves SSE & WebSocket streams, yet `bind_request_action_middleware` (`cap_auth/mod.rs:501, 552` + `CancelDischargeGuard::drop` at `473`!), `git_http_handler`, `verify_merge_receipt_handler`, `outbox.rs`, `publish_keygate_api`, `preview_api.rs:225`, `discussions/mod.rs`, and `stream_api.rs` execute synchronous DB transactions and `BareHost`/subprocess `git` calls directly on async worker threads.
   - Worse, every `sig_cap_` auth check (`cap_auth/mod.rs:693, 198`) calls `workspace_snapshot_shared` and performs an `O(N)` linear scan over **all historical `snap.ledger_entries`** (`settled_spend_for_grant` / `settled_spend_for_run`).
4. **Unbounded 15s `FloatingWorld` Merge Storm (`sigd/src/code_graph_api.rs:664-677, 1034-1282`):**
   - `observe_branches` wakes every **15s**, loops over **all workspaces and hosted repos**, spawns `git for-each-ref` **3× per repo**, clones `workspace_snapshot(ws)`, and registers `run:{run_id}` into `floating_worlds` for **every run in `snap.runs` with no `!r.state.is_terminal()` filter** (`1109-1123`), never garbage-collecting old worlds. Whenever `main` advances by 1 commit, `worlds::refresh` runs `merge_octopus_trees` + full-repo AST loads (`load_bare_repo_files`) across **every historical run ever created** in the repo, bloating the bare Git ODB with synthetic merge commits and pegging CPU.
5. **Full-Repo Tree Flattening & `gix::open` / Subprocess `git` Storms:**
   - **`BareHost` (`sig-vcs/src/bare_host/mod.rs:524`):** Stores only `PathBuf`, calling `gix::open` (re-statting `.git/objects/pack/*.idx` directory listings) on every method call. `compute_test_def_digest_from_entries` (`jail.rs:411`) calls `host.read_blob(&entry.oid)` inside a loop over every test file—calling `gix::open` **$300\times$ per commit** ($300 \times (K+2)$ times in `MergeTrain`, and $2\times$ in `policy.rs:42-46`)!
   - **`preview_api.rs:226` (`resolve_preview_artifact`):** Calls `host.list_tree_files(&commit_oid)` on **every single static preview asset GET** (`.html`, `.js`, `.css`, `.png`), flattening all 50,000 files in a monorepo into a `Vec` and binary-searching instead of `session.lookup_path_blob(&commit_oid, &repo_path)` (`O(tree_depth)`), which **already exists** (`bare_host/odb_trees.rs` / `discussions/mod.rs:414`)!
   - **`stream_api/fork.rs:807-885` (`apply_counterfactual_files_in_bare_odb`):** Flattens the entire base tree (`list_tree_files`), creates a temp index dir, and spawns **$3 + 2K$ `git` subprocesses** (`read-tree` + $K\times$ `hash-object` + $K\times$ `update-index` + `write-tree` + `commit-tree`, up to **131 subprocesses** for 64 files!) when `BareHost::patch_candidate` (`bare_host/patch.rs`, used in `code_graph_api.rs:587`) already performs the exact same bare-ODB tree patch in pure Rust with **0 subprocesses**!
   - **`capture_shared_checkout_checkpoint_receipt` (`bare_host/hooks.rs:287-314`):** Reads (`fs::read`) and hashes (`repo.write_blob`) **every tracked file in the entire checkout** on every shared checkpoint—ignoring `(mtime, size)` / unchanged subtrees and failing the entire checkpoint with `BlobTooLarge` if *any untouched tracked file* in the repo exceeds `16 MiB`!
   - **`diff_commits` (`odb_trees.rs:456`), `verify_push_jail` (`jail.rs:744`), `conflict_algebra::plan` (`conflict_algebra.rs:202`), & `VerifyLadder::run_tree` (`verify_ladder.rs:1911`):** Flatten 100% of repo leaves (or load 100% of repo source blobs into RAM on every ladder rung and `ddmin` probe!) instead of pruning identical Merkle subtree OIDs (`tree_a == tree_b`).
6. **Per-Step `BudgetGrant` Table Bloat, 21× Full-List Polling, & Memory Leaks (`step_runner/mod.rs:453-520, 757-769`, `metering.rs:282`, `spend_cap.rs:86`):**
   - Every single `AgentStepRunner` turn creates a permanent `bg_step_{run}_{uuid}` row in `budget_grants`, scans **all historical grants** in `list_budget_grants(ws_id)` before starting (`455`), and in `reconcile_step_grant` (`757-769`) calls `store.list_budget_grants(ws_id)` **up to 21 times in a 5ms loop** instead of `store.get_budget_grant(ws_id, grant_id)`!
   - Both `GatewayLedger` (`sig-exec/src/gateway/metering.rs:75`) and `WorkspaceCapShard` (`sigd/src/state/spend_cap.rs:86`) retain every settled/released `tranche_id` / `hold_id` in an in-memory `BTreeMap<String, TerminalEntry>` (`terminal`) with **zero eviction**, leaking RAM linearly with total historical LLM calls.
7. **Other Security / Perf Footshoots:**
   - **`outbox.rs:471-487`:** Under `#[cfg(not(feature = "git-export"))]`, `propose_publish_via_outbox` bypasses `normalize_publish_remote`'s `data_dir` path-containment check and canonicalizes arbitrary local filesystem paths.
   - **`discussions/mod.rs:488-491`:** `scrub_snippet` initializes a static `EchoScrubber::default()` with **zero** configured host/workspace secrets (`ZAI_API_KEY`, `GEMINI_API_KEY`, `SIG_BOOTSTRAP_TOKEN`, `AWS_*`), unlike `active_api_secrets_for_scrubber`.
   - **`stream_api/fork.rs:517`:** Non-Keygate counterfactual continuations pass `COUNTERFACTUAL_VERIFY_TIMEOUT` (`60s`) instead of `FORK_CONTINUATION_HARNESS_TIMEOUT` (`600s`, defined at line 22 for this exact purpose!), killing agent continuations at 60 seconds.
   - **`sig-cli/src/wrap.rs:305, 477, 681` & `merge_cmd.rs:75, 229`:** `sig wrap` synchronously reads and tree-sitter parses **every file in the local repository** before spawning even `sig wrap -- echo hi` (`collect_directory_files` + `build_compact_repo_map`), and fetches the entire workspace `/snapshot` twice per wrapped command!

---

## 2. Underengineering: Brittle Heuristics, Naive Algorithms & Thin Recovery

### 2.1 [HIGH] `jail.rs` Homoglyph Check Falsely Rejects Legitimate Non-ASCII Filenames
- **Anchor:** `crates/sig-vcs/src/jail.rs:155, 172-211`
- **Mechanism:**
  Line 155 promises *"Legitimate non-ASCII source paths are unaffected"*, yet lines 200–209 do:
  ```rust
  if !raw.is_ascii() {
      let protected_homoglyph = PROTECTED_NAMES.iter().any(|protected| {
          raw.chars().count() == protected.len()
              && raw.chars().zip(protected.bytes()).all(|(actual, ascii)| {
                  !actual.is_ascii() || actual.eq_ignore_ascii_case(&(ascii as char))
              })
      });
  ```
  `PROTECTED_NAMES` has 23 entries covering lengths **4, 6, 7, 9, 10, 11, 13, 14, and 15** (`".git"`, `".sig"`, `".env"`, `"bashrc"`, `"zshrc"`, `"profile"`, `".githooks"`, etc.).
  For **any** pure non-ASCII path segment (Japanese, Chinese, Korean, Cyrillic, Greek, Arabic, emoji—where `!actual.is_ascii()` is `true` for every character!), `.all(...)` evaluates to **`true` whenever its character count equals 4, 6, 7, 9, 10, 11, 13, 14, or 15**! For example, `docs/アーキテクチャ.md` (10 chars) or `тест.rs` (7 chars) is unconditionally rejected by `verify_push_jail` as `"Unicode alias of protected name"`!
- **Fix:** Normalize with UTS #39 confusable skeleton mapping (`unicode-security` crate `confusable_detection` / NFKC + confusable skeleton) and compare against `PROTECTED_NAMES`, or at minimum require that the segment shares ASCII prefix/punctuation structure (e.g., leading `.` or ≥50% confusable skeleton match) rather than matching *any* non-ASCII char against *any* ASCII byte!

---

### 2.2 [HIGH] `keyed.rs` AST Merge Disables Itself on Almost All Real-World Rust & TypeScript Files
- **Anchor:** `crates/sig-vcs/src/conflict_algebra/keyed.rs:28-54, 138-215`
- **Mechanism:** `keyed.rs` is a gem in concept—syntactic 3-way declaration/import merge via tree-sitter—but four brittle `return None` bailouts cause `module()` to abort the **entire file** back to line-based `imara-diff` on nearly every production Rust and TypeScript module:
  1. **Rust wildcard & `self` imports (`keyed.rs:39, 43, 161`):**
     `"use_wildcard" => return None` and `"self" => return None` bubble up through `let names = import_bindings(node, source)?;` at line 161! **Every Rust file containing `use super::*;` (i.e., almost every Rust file with `#[cfg(test)] mod tests`—including `keyed.rs` itself at line 354!) or `use std::io::{self, Read};` returns `None` from `module()`**, completely disabling AST merge for the whole file!
  2. **Rust multiple `impl` blocks & monolithic `impl` bodies (`keyed.rs:191-194`):**
     `impl_key` keys inherent impls as `"impl MyType"`. Having two `impl MyType` blocks (or `#[cfg(unix)] impl MyType` + `#[cfg(windows)] impl MyType`) collides in `units` (`units.iter().any(|u| u.key == key)`) and returns `None` for the whole file. Moreover, `impl` blocks are treated as atomic leaf blobs rather than keying methods inside `declaration_list`—so two agents adding distinct methods to `impl AppState` still conflict!
  3. **TypeScript `const` / `export const` falls into `opaque` (`keyed.rs:138-150, 209`):**
     `module()` handles `"function_declaration"`, `"class_declaration"`, `"interface_declaration"`, `"type_alias_declaration"`, `"enum_declaration"`, **omitting `"lexical_declaration"` (`const foo = ...`, `export const bar = () => ...`)**! Every `const` / `export const` becomes an `opaque` statement, and line 209 (`if b.opaque != o.opaque || b.opaque != t.opaque { return None; }`) aborts AST merge whenever *any* `const` in the file is touched!
  4. **TypeScript value + type dual declarations (`keyed.rs:171-174`):**
     Idiomatic TypeScript (`export const Schema = z.object(...); export type Schema = z.infer<typeof Schema>;`) binds `"Schema"` in both value and type namespaces, hitting `!names.insert(name)` -> `return None`!

---

### 2.3 [MEDIUM-HIGH] Multi-Daemon State Splits & Truncated Filtering
1. **Process-local `GatewayLedger` & `WorkspaceCapShard` (`sig-exec/src/gateway/metering.rs:282-308`, `sigd/src/state/spend_cap.rs:86`):**
   - While `programs/execution.rs` carefully coordinates multi-daemon Postgres ownership via `RunOwner` leases, `GatewayLedger` (`state.keygate`) and `WorkspaceCapShard` (`state.spend_caps`) keep active holds and `GrantBroker` tranches purely in process-local RAM. Two `sigd` replicas sharing one PostgreSQL store can each admit up to 100% of a workspace's `ceiling_nd` concurrently (2× spend cap overshoot).
2. **`outbox.rs:241-268` (`list_outbox_handler`) 1,000-row pre-filter truncation:**
   - Calls `store.list_git_branch_outbox(&ws_id, None, 1_000)` with `state = None` and *then* filters `row.state.as_str() == state_filter` in Rust, silently returning `[]` for `?state=uncertain` once 1,000 `actuated` rows exist—even though `store.list_git_branch_outbox` already accepts `Option<OutboxState>`!
3. **`programs/policy.rs:55-57` cache cliff:**
   - `if cache.len() >= 512 { cache.clear(); }` wipes all 512 memoized `(repo, base, candidate)` `test_def_blake3` entries at once.
4. **Plaintext secret retention in `events.effect_json` on `ExpungeMessage` (`sig-store/src/store/discussion_records.rs:100-103`):**
   - While `history.rs:496` (`redact_expunged_effect`) properly redacts `secret_expunged=1` messages across all projections and historical `@seq` cuts, `record_discussion_change(ExpungeMessage)` appends a new event without scrubbing the original `MessageAppended` row's `effect_json` column in the `events` table on disk.

---

## 3. Miswirings: Dead Primitives in Production, Lying Counts & Broken Seams

### 3.1 [HIGH] `LeanPool` (704 LOC) Has a 0.0% Cache Hit Rate in Production
- **Anchors:**
  - `crates/sigd/src/verify_ladder.rs:1828-1838, 1959-2060`
  - `crates/sigd/src/verify_ladder/lean_pool.rs:33, 210, 360-385, 456-468`
- **Mechanism:**
  `verify_ladder/lean_pool.rs` implements a full JSON-RPC 2.0 `lake env lean --server` LSP pool with content-addressed snapshots, incremental line/UTF-16 `textDocument/didChange` elaboration reuse, diagnostics barriers (`$/lean/waitForDiagnostics`), `MAX_SESSIONS = 4`, and `IDLE_TTL = 300s`.
  **Look at how `verify_ladder.rs` wires it (`1959-2060`):**
  ```rust
  // crates/sigd/src/verify_ladder.rs:1959
  let lean_pool = has_lean.then(|| {
      lean_pool::LeanPool::new(state.sandbox.clone(), temp.path().join("lean-pool"))
  });
  ```
  1. `lean_pool` is created **as a local variable inside `run_tree`** (`verify_ladder.rs:1959`)!
  2. Within a single `run_tree` invocation, `plan_rungs` (`verify_ladder.rs:1172`) creates **at most one `Command` per distinct `.lean` file** in the diff.
  3. Inside `LeanPool::acquire` (`lean_pool.rs:370`), session reuse checks `s.project_rel == cmd.cwd_rel && s.file == cmd.file`. Because every `cmd` in `run_tree` has a *different* `cmd.file`, **`acquire` NEVER hits (`0.0%` hit rate)**! Worse, after `MAX_SESSIONS` (4 `.lean` files in one diff), it actively evicts and kills `lean --server` #1 to check file #5!
  4. Twelve lines later at the end of `run_tree` (`verify_ladder.rs:2060`), `lean_pool` and `temp` are **dropped**, firing `Drop for Server` (`task.abort()` + `SIGKILL`) on every `lean --server` after checking 1 version of 1 file! Across consecutive checkpoints, rungs, and `ddmin` probes, **100% of Lean checks cold-boot `lake env lean --server` from scratch**.

---

### 3.2 [HIGH] `VerifyLadder` Fails Offline Cargo Checks & Defeats Its Own Ambient Coalescer
- **Anchors:**
  - `crates/sigd/src/verify_ladder.rs:691-713, 767-841, 1009-1030, 1230-1268, 1925`
  - `crates/sigd/src/stream_api.rs:1671`
  - `crates/sigd/src/discussions/mod.rs:1822`
- **Mechanism:**
  1. **Cold empty-`$HOME` `--offline` Cargo failure (`verify_ladder.rs:1015, 1239, 1925`):**
     `ProbeCheckout::new` clones bare git objects into a fresh temp directory without calling `plan_worktree_environment` or `CacheLeaseDir` (unlike `step_runner/mod.rs:1109-1118`!). Then `SandboxDriver` sets `HOME=/work` (empty temp dir), denies host `$HOME/.cargo`, blocks all network, and runs `cargo metadata --offline` and `cargo check --offline`. Any Rust crate with even 1 crates.io dependency has no `~/.cargo/registry` cache inside `/work` and fails `L0Check` immediately!
  2. **Ambient `checkpoint` hardcodes `stop = true`, defeating `DEFAULT_QUIESCENCE_MS = 1,500ms` (`verify_ladder.rs:691-713`):**
     `ambient::schedule` has two callers: `discussions/mod.rs:1822` (passes `stopping` properly) and `ambient::checkpoint` (`verify_ladder.rs:712`, called on every `TurnCapsule` commit at `stream_api.rs:1671`), which hardcodes `true` (`stop = true`)! Passing `stop = true` invokes `sched.on_turn_stop(now)` immediately on every single turn capsule, bypassing the 1,500ms quiescence coalescer.
  3. **Single global serial loop (`verify_ladder.rs:767-841`):**
     `ambient::start` runs **one single-threaded `loop`** `.await`ing `run_topic_ladder` across the entire `sigd` process. One 120-second `L2ConeTest` in Workspace A blocks `L0Check` syntax feedback for every other workspace and topic on the server.

---

### 3.3 [MEDIUM-HIGH] Handoff & Worker Cross-Module Seam Miswirings
- **Anchors:**
  - `crates/sigd/src/handoff_api.rs:1304-1371` vs `crates/sigd/src/programs/agent.rs:1160-1250`
  - `crates/sig-cli/src/worker/handoff_job.rs:237-256` vs `crates/sigd/src/stream_api.rs:218-227`
- **Mechanism:**
  1. **Native handoff child skips jail, prep, branch ref, & capsule commit binding (`handoff_api.rs:1304-1371`):**
     Unlike `programs/agent.rs:spawn_agent`, `handoff_api::start_native_child`:
     - Never runs `prepare_agent_worktree` (so `.sig/prepare` never runs and `SIG_WORKTREE_PORT` / `PORT` are unset);
     - Sets `record_capsule: true` inside `AgentStepRunner` *before* `capture_isolated_worktree_receipt` runs at line 1352, so the child's `TurnCapsule` records `tree_oid: None` and `head_oid: base_oid` instead of the commit the child produced;
     - Captures `refs/sig/runs/{run_id}/checkpoint` and sets `child.head_oid = Some(checkpoint.oid)` **without calling `verify_push_jail`** and **without creating/updating `refs/heads/sig/{run_id}`**.
  2. **Worker handoff child authenticates `post_frames` with the wrong token (`sig-cli/src/worker/handoff_job.rs:237-256`):**
     At line 255, `handoff_job.rs` notes `// The push is authorized by the run's capability, not the worker's token` and uses `lease.capability_token` for `git push`. Yet 18 lines earlier (`237-244`), `client.post_frames(lease.child_run_id, ...)` uses `client.token` (the worker's token)! Because `child_run_id` was registered by `p_local_runner` (`handoff_api.rs:888`), any worker enrolled under a non-Owner `Member`/`AgentOffice` token fails `authorize_run_progress` (`stream_api.rs:227`) with `403 Forbidden`, and `handoff_job.rs:245` silently `eprintln!`s and drops the child run's entire output stream!

---

### 3.4 [MEDIUM] Additional Concrete Miswirings
1. **Keygate Credential Pool locks out member contributors (`sigd/src/keygate_pool_api.rs:102` vs `185-196` & `sig-exec/src/gateway/pool.rs:4, 757`):**
   `pool.rs` and `remove_credential_slot_handler` implement multi-member credential pooling (`contributed_by`, `SlotOwnedByOther` so a `Member` can remove only their own contributed slot while an `Owner` can remove any). Yet `add_credential_slot_handler` (`keygate_pool_api.rs:102`) gates on `state.auth_owner(...)` instead of `state.auth_mutator(...)`, making member contribution 100% unreachable!
2. **`outbox.rs:1391` `reconciled_count` lies on explicit Owner resolutions:**
   `reconcile_outbox_scope` returns `"reconciled_count": observed_uncertain.len()` instead of `transitioned_uncertain.len()`. When an Owner explicitly resolves uncertain rows via `{"resolutions": [{"outbox_seq": 1, "outcome": "actuated"}]}`, `observed_uncertain` is empty while `transitioned_uncertain` has the resolved rows—so `reconciled_count` returns `0`!
3. **`step_runner/mod.rs:764-777` `reconcile_step_grant` polls the wrong store & zeroes `overshoot_liability_nd`:**
   Under `RunTranche`, Keygate proxy settles against the in-memory `GrantBroker` (`run_tranche_accounted_nd`), NOT `store.held_nd`. Thus `find_grant()` sees `g.held_nd == 0` on iteration 0 (breaking immediately without waiting for in-flight async SSE settlement!), and line 776 returns `Ok((accounted, NanoUsd::ZERO))` unconditionally—reporting `overshoot_liability_nd = 0` even when `accounted > kg.ceiling_nd`.
4. **`sig-cli/src/merge_cmd.rs:248-254` drops `expected_receipt_seq`:**
   `sig merge approve` fetches `snap["merge_receipts"]` (which already contains `updated_seq`) to verify `candidate_oid`, then sends `WorkspaceCommand::ApproveMerge { expected_receipt_seq: None }`, forfeiting receipt-sequence TOCTOU protection.

---

## 4. Lack of Imagination: 10× Cleaner & More Magical Flows Sitting Right Under Our Feet

### 4.1 Zero-Checkout Merkle Tree Algebra Everywhere (`BareHostSession` as Universal Substrate)
We already built `BareHostSession` + `BareHost::patch_candidate` (`sig-vcs/src/bare_host/{odb_trees,patch}.rs`), yet half the codebase still flattens 50,000-file trees into `BTreeMap`s, materializes throwaway `git worktree` checkouts, or spawns 131 `git` subprocesses!
- **10× Upgrade (<150 LOC net deletion):**
  1. Hold a cached `gix::ThreadSafeRepository` inside `BareHost` (converting via `.to_thread_local()` per call in `O(1)` with zero filesystem `stat`s).
  2. Add one 45-line **Merkle subtree-pruning diff walker** `session.diff_trees_pruned(old_tree, new_tree, emit)` that skips any subtree where `old_entry.oid == new_entry.oid`. Wire it into `diff_commits`, `verify_push_jail`, `conflict_algebra::plan`, `compute_tree_test_def_blake3` (incremental from parent commit!), and `worlds::footprint`. A 2-file commit in a 50,000-file repo drops from `50,000` tree entries + `300` `gix::open` calls to **`~6` ODB lookups in `<200µs`**.
  3. Replace `apply_counterfactual_files_in_bare_odb` (`stream_api/fork.rs:807-885`, 80 LOC + up to 131 `git` subprocesses) with a 3-line call to `host.patch_candidate`.
  4. Replace `preview_api.rs:226` (`host.list_tree_files(&commit_oid)` + binary search) with `session.lookup_path_blob(&commit_oid, &repo_path)`.

---

### 4.2 Workspace-Resident Warm `LeanPool` + `CacheLease`-Backed `VerifyLadder`
We wrote 704 lines of incremental `lake env lean --server` pooling (`lean_pool.rs`) and a CoW `target/` + `sccache` lease manager (`cache_lease.rs`), and wired **neither** into `VerifyLadder`'s lifecycle!
- **10× Upgrade:**
  1. Promote `LeanPool` onto `WorkspaceRuntime` (keyed by `(repo_id, lakefile_and_toolchain_blake3)`), feeding `.lean` file edits directly from `BareHost` blobs via `textDocument/didChange` **without materializing a `ProbeCheckout` at all** when only `.lean` bodies change! Proof turnaround on iterative tactics drops from `8–25s` cold server boot to **`80–250ms` incremental elaboration**.
  2. Mount `CacheLeaseDir`'s read-only `$CARGO_HOME/{registry,git}` + APFS `clonefile` / Linux `overlayfs` CoW `target/` donor into `VerifyLadder`'s `ProbeCheckout` (`verify_ladder.rs:1009`), and replace the single global `ambient::start` loop with a bounded `JoinSet` (`4` concurrent ladders, 1 per `(ws_id, repo_id)`), passing `stop = false` on streaming turn checkpoints and `stop = true` only on run yield/idle. Rust `L0Check` goes from `100% broken offline` to **`<500ms` warm `cargo check --offline`**.

---

### 4.3 Structural Method-Level `keyed.rs` + Event-Driven `FloatingWorld` Live Conflict Radar
`keyed.rs` + `FloatingWorld` (`code_graph_api.rs`) + `scope_claims` are 90% of the way to something no forge on Earth has: **zero-false-conflict AST composition + live cross-agent signature-drift radar before `git push`**.
- **10× Upgrade:**
  1. In `keyed.rs` (~60 LOC):
     - Treat `use` / `import` statements as a **commutative set-union** of normalized import clauses instead of bailing on `use_wildcard` / `self`.
     - Decompose Rust `impl` / `trait` and TS `class` / `interface` bodies recursively by `(container_key, member_kind, member_name)` so two agents adding methods to `impl AppState` or `export const` helpers to a TS module compose cleanly in `<2ms`!
     - Key TypeScript declarations by `(Namespace::{Value, Type}, name)` and include `"lexical_declaration"`.
  2. Replace `observe_branches`'s 15-second full-daemon polling storm with **event-driven updates** triggered only when an *active* (`!state.is_terminal()`) run checkpoints or `default_branch` advances, pruning `floating_worlds` as soon as a run/merge reaches a terminal state. Feed any detected `ImageCondition::SignatureDrift` or `conflict_at` directly back as an automatic non-blocking `Steer` or `#claims` advisory to the affected live run!

---

### 4.4 Ephemeral In-Memory Step Tranches + Sliding Cross-Event SSE Scrubbing
- **10× Upgrade:**
  1. Stop minting, updating, and polling a new SQLite `BudgetGrant` row (`bg_step_*`) on every single agent turn (`step_runner/mod.rs:482-520, 757-769`). Back `AgentStepRunner` directly with the workspace's `GrantBroker` (`lease_run_tranche` in O(1) RAM) and commit **one** `LedgerLeg::Settle` row to `sig-store` when the step finishes (plus bounded LRU eviction on `UnifiedShard.terminal`).
  2. In `gateway/sse.rs`, parse `delta.text` / `choices[].delta.content` through a stateful `EchoScrubber` stream (holding back only a trailing prefix when it matches a secret prefix, and flushing immediately upon `message_stop` / `[DONE]` without waiting for upstream TCP EOF). That closes the BPE split-secret leak **and** eliminates the 120s keep-alive tail hang in ~40 LOC.
