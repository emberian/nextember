# Shard 3 Audit Report: `sigd` Core Daemon, HTTP, MCP, Git & Merge Train

**Target:** `/Users/ember/sig/sig-v2` @ `fd0bee785327c726c9919492e0c45a558b4a6d52`  
**Scope:** `crates/sigd/src/{main,state,core_api,mcp_http,git_http,merge_api,discussions_api,navi_api,repo_api,onboarding_api,frustum,outbox}.rs` (+ verified call targets in `custody_sign.rs`, `publish_keygate_api.rs`, `programs_api.rs`, `crates/sig-vcs/src/*`, `crates/sig-store/src/*`).

---

## CRITICAL

### C1. `public_host_mode` (`operator_actions: false`) Is Unenforced Across Shard 3 — Arbitrary Host RCE, Local Repo Exfiltration, & Uncapped Spend
- **Locations:**
  - [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L34-L68) (`HostCapabilities::from_state`)
  - [main.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/main.rs#L132-L453), [main.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/main.rs#L503-L518)
  - [repo_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/repo_api.rs#L471-L606) (`validate_import_source`, `import_repo_handler`)
  - [merge_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L1143-L1214) (`run_train_handler`)
  - [discussions_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/discussions_api.rs#L1048-L1289) (`fork_thread_handler`)
  - [outbox.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L173-L421) + [publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L134-L207) (`normalize_publish_remote`)
  - [state.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L49-L53), [state.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L687-L698), [state.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L840-L852)
- **Evidence:**
  `core_api.rs:39-61` advertises `operator_actions: false` on `/v1/health` and `/join` when `SIG_PUBLIC_HOST=1` or `--require-bootstrap-token`, explicitly listing `repos/import`, `merges/run-train`, `threads/fork`, `demo-sprint`, `programs/run`, `programs` PUT, `gates/calibrate`, `keygate`, `mesh`, `multiverse`, and `previews/register`. Yet `rg public_host_mode crates/sigd/src/` proves **only** `campaign_api.rs:935` and `state.rs:754` check `state.public_host_mode`. Every other listed endpoint remains wide open to any workspace mutator:
  1. **`POST /v1/w/{ws}/repos/import`** (`repo_api.rs:489-528, 598-603`): `validate_import_source` accepts any `http://`, `https://`, `ssh://`, `git@`, or **any local filesystem path outside `data_dir`**, with zero SSRF filtering and without stripping `HOME`/`SSH_AUTH_SOCK` in `git_command` (`git_http.rs:67-80`). A tenant on a public host can:
     - clone any Git repo on the host filesystem (e.g. the operator's repos or `sig-v2` itself) into their workspace and read it via `/repos/{repo}/file`;
     - probe arbitrary host path existence (`400 local source repository path does not exist` vs `is not a valid Git repository`);
     - SSRF internal HTTP endpoints (including `169.254.169.254` and loopback `keygate`) or clone private SSH repos using the host's `~/.ssh` / `SSH_AUTH_SOCK`.
  2. **`POST /v1/w/{ws}/merges/run-train`** (`merge_api.rs:1143-1214`): any mutator registers a repo with an arbitrary shell `test_cmd` via `WorkspaceCommand::RegisterRepo` and triggers host shell execution inside `sandbox` (which itself leaks `<data_dir>/worktrees`, `pending-navi`, `search`, `exec` — see C5).
  3. **`POST /v1/w/{ws}/repos/{repo}/publish`** (`outbox.rs:244, 394` + `publish_keygate_api.rs:153-185`): `normalize_publish_remote` only checks `trimmed.contains("169.254.169.254")`, trivially bypassed by `[::ffff:169.254.169.254]`, decimal/hex IPv4, `metadata.google.internal`, `127.0.0.1:<keygate_port>`, `ssh://` (using host SSH keys), or **any local Git repository outside `data_dir`** (allowing pushing arbitrary refs into local host repos!).
  4. **`POST /v1/w/{ws}/threads/{id}/fork`** (`discussions_api.rs:1048-1289`): creates persistent worktrees on host disk under `<data_dir>/worktrees/`.
  5. **Uncapped public-host spend** (`main.rs:503-518`, `state.rs:49-53, 840-852`): `state.rs:50` claims `"no workspace may run without a spend cap"`, yet `serve()` does **not** require `--default-workspace-cap-nd` when `public_host_mode == true`. If omitted, `create_workspace` leaves `budget_cap_nd = NULL`, and `reserve_workspace_spend` (`if let Some(cap) = guard.configured_ceiling_nd`) allows unlimited `@navi` spend against the operator's `~/.zai-key`.
- **Root-Cause Fix:**
  - Attach an Axum `require_operator_mode_middleware` layer in `main.rs::build_router` rejecting all operator-action routes with `403` when `state.public_host_mode` is set, instead of relying on per-handler checks.
  - Refuse startup in `main.rs::serve` if `public_host_mode && default_workspace_cap_nd.is_none()`, and fail closed in `reserve_workspace_spend` if `public_host_mode && configured_ceiling_nd.is_none()`.
  - For `repos/import` and `publish`, ban local paths and `file:`/`ssh:` unless explicitly operator-enabled, strip `HOME`/`SSH_AUTH_SOCK`/`GIT_SSH*` from `git_command`, and enforce DNS-resolved IP allow/denylisting (blocking RFC1918, loopback, link-local `169.254.0.0/16`, IPv6 ULA/mapped) at connection time.

---

### C2. `*.localhost` Treated as Trusted Loopback + `CorsLayer::permissive()` + Broken IPv6 Bracket Parser -> Untrusted Previews Steal Owner Tokens & Take Over `--dev` / Remote MCP
- **Locations:**
  - [main.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/main.rs#L452)
  - [state.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L242-L276), [state.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L1230)
  - [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1160-L1237) (`dev_session_handler`)
  - [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L148-L207) (`authority_is_loopback`, `validate_mcp_origin`)
- **Evidence:**
  ```rust
  // state.rs:242-257
  fn host_is_loopback(authority: &str) -> bool {
      let host = if let Some(rest) = authority.strip_prefix('[') {
          rest.split(']').next().unwrap_or("")
      } else { ... };
      let host = host.to_ascii_lowercase();
      host == "localhost" || host == "127.0.0.1" || host == "::1" || host.ends_with(".localhost")
  }
  ```
  1. **Untrusted preview -> Owner takeover in `--dev`:** Sandboxed agent-built previews run on `http://<run>--<port>.preview.localhost:4242` (explicitly shown in `state.rs:1230`!). Because `main.rs:452` installs `CorsLayer::permissive()` (`Access-Control-Allow-Origin: *`, all methods/headers) and `host_is_loopback` accepts `*.localhost`, JavaScript running inside an untrusted preview page can `fetch("http://127.0.0.1:4242/v1/w/ws_aurora/dev-session", { method: "POST" })` and read the JSON response containing raw bearer tokens for `p_ember`, `p_alif`, and `p_runner` — or directly invoke `POST /v1/w/ws_aurora/commands`, `/repos/import`, `/merges/run-train`, and `/mcp` **as Owner `p_ember` without any token**.
  2. **Cross-origin MCP bypass on remote hosts:** `mcp_http.rs:195-197` returns `Ok(())` for any `Origin` where `authority_is_loopback(origin_auth)` is true — including any `http://*.localhost` or `http://127.0.0.1:*` page targeting a remote `https://hq.example.com/v1/w/{ws}/mcp` (permitted by `CorsLayer::permissive()`).
  3. **Broken IPv6 authority parsing (both `state.rs:243-245` and `mcp_http.rs:152-153`):** `rest.split(']').next()` discards everything after `]`. Inputs such as `[::1]evil.com`, `[::1].attacker.tld`, or (in `state.rs`, which also lacks `/` and `@` checks) `http://[::1]@evil.com` or `http://127.0.0.1:4242/path` evaluate as loopback (`true`).
- **Root-Cause Fix:**
  - Remove `host.ends_with(".localhost")` from both `host_is_loopback` and `authority_is_loopback` (or explicitly exclude `*.preview.localhost` and require exact match against the UI's origin).
  - Replace `CorsLayer::permissive()` with an explicit allowlist of origins (never wildcard `*` on `/dev-session`, `/mcp`, `/commands`, or authenticated `/v1/*`).
  - Parse authorities strictly via `url::Url` / `is_valid_rfc3986_host_port` (`onboarding_api.rs:38`), rejecting any trailing characters after `]` other than `:valid_port`, and on `validate_mcp_origin` only allow loopback origins when the `Host` header itself is loopback.

---

### C3. Merge Train Crash-Consistency Split-Brain (`cas_update_ref` Before SQLite Commit) & `OnBase`/`NoChange` Bypass of `ReleaseGate` + Pass 2 Abort
- **Locations:**
  - [merge_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L668-L922), [merge_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L975-L1060)
  - [store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5009-L5174) (`authorize_and_finalize_merge_landings_with_records`), [store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2860-L2876) (`FinalizeMerge`)
  - [merge_train.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs#L618-L629), [merge_train.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs#L740-L755)
- **Evidence:**
  Tracing `ReleaseGate`, `cas_update_ref`, `IrreversibleOutbox`, and `MergeReceipt` signing step-by-step:
  1. **`IrreversibleOutbox` is not used by `merge_api.rs`** (only by `publish_repo_handler` in `outbox.rs`). Instead, `merge_api.rs:824-903` calls `store.authorize_and_finalize_merge_landings_with_records`, which runs a `BEGIN IMMEDIATE` SQLite transaction (`store.rs:5025`), signs the `Landed` `MergeReceipt` in memory (`store.rs:5075`), invokes the closure `pre_commit_gate_and_cas()` (`store.rs:5091`) which runs `staged_gate.release_expected(...)` and **executes `cas_update_ref(&cas_bare, &cas_ref, tip, Some(&cas_base))` on disk (`merge_api.rs:887`)**, and only **afterwards** executes the SQLite `INSERT/UPDATE`s (`store.rs:5096-5162`) and `tx.commit()?` (`store.rs:5164`).
     - **Crash / SQLite error window (`merge_api.rs:887` -> `store.rs:5164`):** If `sigd` crashes (`SIGKILL`/OOM/power loss) or SQLite fails (`SQLITE_FULL`, `SQLITE_IOERR`, constraint violation) after `cas_update_ref` succeeds, **`refs/heads/<target_branch>` is permanently advanced on disk to `tip`**, while SQLite rolls back completely: `merge_receipts` remains `ReadyToLand` (not `Landed`), no `ed25519_signature` or `finalize_merge` event exists, and `release_gate` remains `Approved` (not `Released`). There is neither a write-ahead intent journal for startup reconciliation nor a compensating `cas_update_ref(cas_base, expected=tip)` on SQLite error.
     - On recovery/next `run_train`, `base_oid` is now `tip`, so those still-`ReadyToLand` entries trigger bug (2) below.
  2. **`MergeTrain` emits `MergeState::Landed` even in dry-run (`apply: false`) on `OnBase`/`NoChange` (`merge_train.rs:618-629, 740-755`):**
     ```rust
     // merge_train.rs:618-629 (ignores self.config.apply == false!)
     ComposeDrop::OnBase | ComposeDrop::NoChange => {
         results[orig_idx] = Some(CandidateTrainResult {
             ..., state: MergeState::Landed, merged_oid: Some(base_oid.to_owned()), ...
         });
     }
     ```
     - **Pass 1 (`ReleaseGate` bypass):** `merge_api.rs:693` and `764` only process `if r.state == MergeState::ReadyToLand`. Approved `OnBase`/`NoChange` entries skip `ConeVerify` recording, skip `ReleaseGate::release_expected`, and skip `authorize_and_finalize_merge_landings_with_records`, then fall through to `merge_api.rs:1049` `finalize(..., MergeState::Landed, ...)`, marking them `Landed` in SQLite while leaving `ReleaseGate` permanently `Approved` (split-brain).
     - **Pass 2 (Unapproved entry crashes train after Pass 1 already landed `main`):** `merge_api.rs:980` only rewrites `if !approved_now && new_state == MergeState::ReadyToLand`, missing `MergeState::Landed`! An unapproved `Queued` entry that is `OnBase`/`NoChange` (e.g., an empty commit or `candidate_oid == base_oid`) falls through to `merge_api.rs:1049` `finalize(..., MergeState::Landed)`, hitting `verify_two_party_merge_tx` (`store.rs:2875`), which returns `403`/`409` and **aborts `run_train` mid-loop after Pass 1 already advanced `refs/heads/main`**, dropping the `TrainReport` and leaving remaining Pass 2 entries unfinalized.
- **Root-Cause Fix:**
  - Persist a durable intent row (e.g. `pending_ref_advances(ws_id, repo_id, target_ref, base_oid, tip_oid, entries_json, gate_json)`) in SQLite **before** `cas_update_ref`, reconcile any pending row on startup / before opening `run_train` by checking `host.resolve_ref(target_ref) == Some(tip_oid)` (finishing the SQLite commit if Git moved, or clearing the intent if Git did not), and attempt compensating `cas_update_ref(base_oid, expected=tip_oid)` if SQLite fails synchronously before committing.
  - In `merge_train.rs:623, 746`, respect `self.config.apply`: return `MergeState::ReadyToLand` when `!self.config.apply`, and in `merge_api.rs:980` guard `matches!(new_state, MergeState::ReadyToLand | MergeState::Landed)` for `!approved_now`.

---

### C4. Supply-Chain Push Jail Bypasses: Chained-Symlink Escape, `resolve_conflict_tree` Jail Bypass, & Outbound `outbox.rs` Push Jail No-Op
- **Locations:**
  - [jail.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs#L204-L255), [jail.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs#L330-L359), [jail.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs#L361-L465), [jail.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs#L487-L586)
  - [repo_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/repo_api.rs#L420-L452) + [conflict_algebra.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/conflict_algebra.rs#L335-L468)
  - [outbox.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L362-L372)
  - [merge_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L125-L141), [merge_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L353-L363), [merge_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L469-L515)
- **Evidence:**
  1. **Chained-symlink escape past `verify_symlink_entry` (`jail.rs:399-453`):** Symlinks are resolved purely lexically in isolation without dereferencing other symlinks in the tree. Pushing two symlinks in one commit:
     - `a/b/c/d/l1 -> ../../..` resolves lexically to `a` (accepted).
     - `a/l2 -> b/c/d/l1/../../../../etc/passwd` resolves lexically to `a/etc/passwd` (accepted!), yet at OS checkout time `a/b/c/d/l1` collapses to `a` (depth 1), so `../../../../` escapes **3 directories above the repo root** (e.g. targeting `../../../keys/<ws>.ed25519` or `.git/hooks`).
     - Similarly, `a/l3 -> b/c/d/l1/../../.github/workflows/pwn.yml` resolves lexically to `a/.github/workflows/pwn.yml`, bypassing `if first == ".github"` (`jail.rs:204`), while resolving on disk to `.github/workflows/pwn.yml`.
  2. **`POST /conflicts/resolve` writes unchecked commits & arbitrary symlink targets (`repo_api.rs:420-452`, `conflict_algebra.rs:373-404, 460-467`):** `resolve_conflict_tree` never calls `verify_push_jail` or `verify_symlink_entry`. If `ours` and `theirs` both have a symlink (`EntryKind::Link`) at the same path with different benign targets, `first == other` (`conflict_algebra.rs:391`) keeps `EntryKind::Link` while writing attacker-controlled `bytes` (e.g., `../../../../etc/passwd` or `.github/workflows/ci.yml`) directly into the bare repo ODB at `refs/sig/resolved/{conflict_id}`.
  3. **Outbound `outbox.rs:362` push jail is a 100% no-op on landed commits:**
     ```rust
     // outbox.rs:362-367
     verify_push_jail(&bare_dir, &frozen.branch_ref, ZERO_OID_HEX, &frozen.source_oid)
     ```
     For any landed merge receipt, `frozen.source_oid` is `merged_oid`, which is `HEAD` (or an ancestor of `HEAD`). Passing `ZERO_OID_HEX` enters `resolve_effective_base_oid` (`jail.rs:335-358`), which runs `git merge-base HEAD <source_oid>` -> returns **`source_oid` itself**! Consequently `base_entries == new_entries` (`changed_paths` is empty) and `git log source_oid..source_oid` yields zero commits. Zero files and zero commits are inspected before outbound `git push`.
  4. **`test_def_blake3` bypasses (`jail.rs:236-255`, `merge_api.rs:125-141, 353-363, 469-487`):**
     - `is_test_definition_path` only tracks `**/tests/**`, `**/__tests__/**`, `**/*test*`, `Cargo.toml`, `package.json`; modifying `.cargo/config.toml` (`[target.*.runner]` / `rustc-wrapper`), `build.rs`, `conftest.py`, `pyproject.toml`, `Makefile`, `vitest.config.ts`, or a helper script sourced by `test_cmd` alters test execution without flipping `test_def_modified` or matching `test_cmd_entrypoints`.
     - In `merge_api.rs:485`, if `git merge-base` fails (orphan commit), `let Ok(...) = ... else { continue; }` skips `verify_push_jail` and `touches_entrypoint` pre-checks.
     - In `merge_api.rs:125-128`, `declares = input.candidate_ids.iter().any(|id| self.declared_test_change.contains(id))` grants test-change exemption to the entire speculative batch if any single peer declared one.
- **Root-Cause Fix:**
  - In `verify_symlink_entry`, reject **any** symlink whose target traverses `..` through a component that is itself a symlink, or iteratively resolve symlinks across the full tree with a bounded hop count (failing closed on cycles, escapes, or forbidden targets) — or ban symlinks containing `..` altogether in agent pushes.
  - Run `verify_push_jail` (against `ours_oid` and `theirs_oid`) inside `resolve_conflict_tree` before writing `refs/sig/resolved/*`.
  - In `outbox.rs:362`, pass `auth_pub.receipt.base_oid` (or empty tree) as `base_oid` instead of `ZERO_OID_HEX`.
  - Expand `is_test_definition_path` to cover build/runner configs (`.cargo/config*`, `build.rs`, `Makefile`, `justfile`, `pyproject.toml`, `conftest.py`, `*.config.{js,ts,mjs,cjs}`) and reject orphan commits at `merge_api.rs:485` instead of `continue`.

---

### C5. Sandbox `sandbox_denied_reads()` Omits `worktrees/`, `pending-navi/`, `search/`, `exec/`, and `$HOME` Secrets
- **Locations:**
  - [state.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L1047-L1068) (`sandbox_denied_reads`)
  - [discussions_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/discussions_api.rs#L999) (`<data_dir>/worktrees`)
  - [navi_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/navi_api.rs#L821) (`<data_dir>/pending-navi`)
  - [store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L597) (`<data_dir>/search`)
  - [programs_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L1096-L1117)
- **Evidence:**
  `AppState::sandbox_denied_reads()` denies a hand-maintained allowlist of 17 children of `data_dir` rather than denying `data_dir` as a whole (minus the run's own `scratch` dir). Missing directories directly readable by untrusted sandboxed `test_cmd` / sprint / campaign / multiverse processes:
  - `<data_dir>/worktrees/` — all persistent forked checkouts across **all workspaces** (cross-tenant/cross-repo source exfiltration).
  - `<data_dir>/pending-navi/` — serialized `NaviReceipt` JSONs containing private workspace questions and grounded replies.
  - `<data_dir>/search/` — persisted full-text search index snapshots across **all workspaces** (`synced_seqs.json` + Tantivy/index files).
  - `<data_dir>/exec/` — sibling concurrent runs' checkouts and `scratch/git-link` files across workspaces.
  - `$HOME` secrets (`.zai-key`, `.ssh`, `.aws`, `.claude`, `.codex`, `.git-credentials`, `.config/gh`) are added **only** in `programs_api.rs:1096` (`program_sandbox_denied_reads`), not in `state.sandbox_denied_reads()` used by `sprint_api.rs:495,527,748`, `campaign_api.rs:2512`, and `multiverse_witness_api.rs:511,1418`.
- **Root-Cause Fix:**
  - Deny `<data_dir>` wholesale in Seatbelt/`bwrap` and explicitly carve out **only** the single run's `scratch` directory (plus include `$HOME` secret denials inside `AppState::sandbox_denied_reads()` so all callers inherit them).

---

## HIGH

### H1. Cross-Principal Run Hijacking & Claim Impersonation (`UpdateRunProgress` & MCP `sig_claim_scope` / `sig_report_checkpoint`)
- **Locations:**
  - [store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2404-L2510) (`WorkspaceCommand::UpdateRunProgress`)
  - [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L1347-L1585) (`sig_claim_scope`)
  - [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L1857-L1943) (`sig_report_checkpoint`)
- **Evidence:**
  `WorkspaceCommand::UpdateRunProgress` in `store.rs:2404-2510` never verifies `run.producer_id == actor_id || actor.role == Owner || is_supervisor(&actor)`. Any `Member` principal who can see a `run_id` can:
  1. Via `POST /v1/w/{ws}/commands`, overwrite another principal's live run (`state = Canceled`, `head_oid`, `checkpoint_oid`, `touched_paths`, `spent_nd`, and bump `attempt_fence` to permanently fence out the legitimate runner).
  2. Via MCP `sig_claim_scope` (`mcp_http.rs:1347-1559`), target an existing `run_id` owned by another principal: `sig_claim_scope` checks only frustum visibility (not `cur_run.producer_id == actor.principal_id`), acquires `ClaimTable` with `holder_id = run_id`, overwrites `staged.run_fences[run_id]` and `staged.meta[claim_key]` in SQLite, and overwrites `touched_paths`/`touched_symbols`.
  3. Via MCP `sig_report_checkpoint` (`mcp_http.rs:1901-1943`), producer ownership is checked **only** if `spent_nd` is provided (line 1908), not for updating `checkpoint_oid` or binding steers on someone else's run.
- **Root-Cause Fix:**
  - Enforce `actor.principal_id == run.producer_id || actor.role == PrincipalRole::Owner || is_supervisor(&actor)` inside `store.rs` for `UpdateRunProgress`, `BindRunPlanCheckpoint`, and `AckSteer`, and check run ownership in `mcp_http.rs::sig_claim_scope` before mutating `fenced_claims`.

---

### H2. Permanent Spend-Cap & Outbox Bricking — Zero Reconciliation Paths for `reconciliation_liability_nd` and `UncertainReconcileRequired`
- **Locations:**
  - [state.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L398-L437), [state.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L604-L635)
  - [navi_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/navi_api.rs#L1195-L1295)
  - [outbox.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L481-L509), [outbox.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L541-L599)
  - [store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L4669-L4675), [store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L4860-L4920)
- **Evidence:**
  1. **Budget-cap permanent hold leak:** In `navi_api.rs:1195`, `ws_hold.mark_upstream_dispatched()` switches `Drop` to `Quarantine`. Any upstream timeout, dropped connection, >2 MiB body, malformed JSON, unpriceable usage, or `sigd` restart while a hold is open permanently converts `held_nd` into `reconciliation_liability_nd` (or `ORPHANED_HOLD_RES_ID = 1` on restart at `state.rs:426`). Grep across all of `crates/` confirms **no HTTP handler, CLI command, or sweeper ever calls a reconcile/settle-liability method on `WorkspaceCapShard`**. Over restarts/timeouts, `reconciliation_liability_nd` monotonically consumes the workspace's spend cap until the workspace is permanently bricked (`402 workspace_spend_cap_exceeded`).
  2. **Outbox permanent lockup:** In `outbox.rs`, if Actuation 1 (`git push`) succeeds and Actuation 2 (GitHub Draft PR) fails/times out, or the HTTP client disconnects mid-actuation (`PendingPublication::drop`), the `(ws_id, nullifier_key)` row transitions to `UncertainReconcileRequired`. Neither `outbox.rs` nor `store.rs` exposes any reconciliation endpoint to inspect upstream state and mark the entry `Actuated` or `FailedPreEffect`.
- **Root-Cause Fix:**
  - Add owner-only reconciliation endpoints (`POST /v1/w/{ws}/budget-cap/reconcile` settling/releasing `reconciliation_liability_nd` with an audit ledger leg; `POST /v1/w/{ws}/outbox/{seq}/reconcile` verifying remote ref/PR state before transitioning `UncertainReconcileRequired` to `Actuated` or `FailedPreEffect`).

---

### H3. `CapabilityFrustum` (`FogOfWar`) Side-Channels, Leaks & Privilege Amplification
- **Locations:**
  - [discussions_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/discussions_api.rs#L1447), [discussions_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/discussions_api.rs#L1938-L1983)
  - [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L1680-L1707), [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L1857-L1865), [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L1981-L2025)
  - [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L756-L870), [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1623-L1627), [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1681-L1686)
  - [navi_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/navi_api.rs#L235-L285), [navi_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/navi_api.rs#L821-L896)
  - [frustum.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L374-L442)
- **Evidence:**
  1. **Unchecked `state.matrix_threads` + `ensure_bridge_thread` routing (`discussions_api.rs:1969, 1447`):** `matrix_inbound_event_handler` returns `state.matrix_threads.get(&(ws_id, root))` without checking `frustum::can_access_thread`. On fallback, `ensure_bridge_thread` calls unfiltered `state.store.get_thread(ws_id, &thread_id)`, returning hidden deterministic `th_zp_*`/`th_mx_*` threads. Additionally, `discussions_api.rs:1938-1953` loads an **unfiltered** `workspace_snapshot` to check Matrix sender collision, creating a principal-name enumeration oracle (and blocking legitimate users sharing a display name).
  2. **MCP `sig_poll_inbox` leaks global `head_seq` (`mcp_http.rs:1695-1706, 1820`):** Passing `after_seq: u64::MAX` clamps against unfiltered `state.store.get_workspace(ws_id)?.head_seq` and returns it as `acked_through_seq`, leaking hidden event activity.
  3. **MCP `sig_report_checkpoint` hidden-run oracle + split-brain cursor (`mcp_http.rs:1857-1865, 1981-2025`):** Calls `enforce_mcp_claim_fence` before verifying `run_id` visibility (returning `"stale_fencing_token: claim 'run:<hidden>' is not held..."`), queries unfiltered `steers_with_event_seq(ws_id, Some(&run_id), None)`, and advances the shared cursor `run:{run_id}` (line 2021) instead of `principal:{pid}:run:{run_id}` used by `sig_poll_inbox` (line 1681) for restricted principals.
  4. **Unreferenced CAS blob exposure (`sig-store/src/frustum.rs:434-441`):** `require_blob` returns `Ok(())` whenever a blob digest is not currently referenced by an entity in `snap` or a historical `doc_upserted` event — exposing any blob uploaded via `PUT /v1/w/{ws}/blobs` before linking, as well as superseded merge envelopes/artifacts.
  5. **Global monotonic `fence_token` & hidden scope-conflict oracle (`core_api.rs:1623-1627, 1681-1686`):** Every claim acquisition across hidden repos increments one workspace-wide counter returned as `fence_token`; overlapping globs against hidden unscoped claims return `409 "requested scope conflicts with an unavailable workspace resource"`.
  6. **Revoked principals stay connected on `/live` WebSocket (`core_api.rs:756-870`):** `actor` is captured once on HTTP upgrade; `drive_live_ws` never re-checks revocation (`PrincipalUpserted` with `revoked_at_ms.is_some()` passes right through and is even sent to the revoked principal!).
  7. **Restricted `Member` mints unrestricted `p_navi` + cross-principal `op_id` collision (`navi_api.rs:235-285, 821-896, 979-1075`):** Any restricted `Member` can trigger `ensure_navi_principal`, which grabs an unrestricted Owner's `principal_id` from `snap.principals` to enroll `p_navi` with `CapabilityFrustum::unrestricted()`. Furthermore, `pending-navi` is keyed only by `(ws_id, op_seed)` (no `principal_id`), leaking hidden `op_id` existence; and if Principal B reuses an already-committed hidden `op_id` from Principal A, `snap` hides Principal A's receipt so Principal B pays for a second LLM call whose SQLite commands (`{op_seed}:navi_reply`) silently replay Principal A's commands instead of posting Principal B's reply.
- **Root-Cause Fix:**
  - Validate `frustum::can_access_thread` on `matrix_threads` hits and inside `ensure_bridge_thread`; clamp `sig_poll_inbox`'s `after_seq` to `snap.workspace.head_seq` (the frustum-projected head); check run visibility before `enforce_mcp_claim_fence` and share one `cursor_scope_key(actor, run_id)` helper between `sig_poll_inbox` and `sig_report_checkpoint`.
  - Default-deny unreferenced blobs in `require_blob` (record uploader `created_by` + `repo_id` on `cas_blobs`).
  - Terminate `drive_live_ws` immediately upon observing a `PrincipalUpserted` revoking `actor.principal_id` (and re-project `actor` on frustum updates).
  - Key `pending-navi`, `reply_id`, `run_id`, and `op_id`s by `(ws_id, actor.principal_id, op_seed)`, and require an actual Owner/explicit setup for `p_navi` enrollment rather than forging an invite under another Owner's ID.

---

### H4. Smart-Git HTTP (`git_http.rs`): Gzip/Pack Bomb DoS, Leaked Child Processes, Hook Write Race, & Duplicate `service=` Confusion
- **Locations:**
  - [main.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/main.rs#L430-L435)
  - [git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L49), [git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L96-L113), [git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L283-L288), [git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L310-L377), [git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L411-L452), [git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L492-L495)
- **Evidence:**
  1. **Gzip/pack bomb DoS:** `DefaultBodyLimit::disable()` + `MAX_PUSH_BODY_BYTES = 4 GiB`, AND `HTTP_CONTENT_ENCODING` is forwarded raw to `git http-backend` (line 412), which decompresses `Content-Encoding: gzip` internally, while **`receive.maxInputSize` is NOT configured** in `GIT_CONFIG_COUNT` (lines 365-371). A small gzipped pack bomb expands unboundedly in `git index-pack` on disk/RAM. Furthermore, exceeding `MAX_PUSH_BODY_BYTES` at line 436 only `break`s and shuts down stdin without killing `child` or returning `413 Payload Too Large`.
  2. **Orphaned/leaked `git http-backend` child processes (`git_http.rs:492-495`):** `child` is moved into a detached `tokio::spawn(async move { let _ = child.wait().await; })`. Because `child` is owned by the detached task rather than tied to the response body stream, `kill_on_drop(true)` **never fires** when a client disconnects mid-clone/push; stalled `git upload-pack`/`receive-pack` processes live indefinitely.
  3. **Concurrent hook-install race (`git_http.rs:102-106`):** `ensure_push_jail_hook` uses a fixed temp path `hooks/pre-receive.sigd-tmp`. Concurrent pushes to the same repo race on `write`/`set_permissions`/`rename`, causing spurious `500` ENOENT errors.
  4. **Duplicate `service=` query parameter & unconditional `http.receivepack=true` (`git_http.rs:283-288, 311-315, 370-371`):** `query_param` returns only the first `service=` match while forwarding raw `QUERY_STRING` to `git http-backend` and unconditionally setting `http.receivepack=true` even for `UploadPack` / `Viewer` requests. Passing `?service=git-upload-pack&service=git-receive-pack` bypasses `require_mutator` and `ensure_push_jail_hook` in `sigd` if `git http-backend` resolves the latter parameter or parses differently.
  5. **Stderr pipe premature close (`git_http.rs:445-452`):** `(&mut stderr).take(64 * 1024).read_to_end(...)` drops `stderr` after 64 KiB, delivering `SIGPIPE`/`EPIPE` to `git http-backend` on verbose pushes/hooks instead of continuing to drain and discard.
- **Root-Cause Fix:**
  - Set `receive.maxInputSize` (e.g. `256m`) in `GIT_CONFIG_*`, reject `Content-Encoding` or enforce decompressed size via `receive.maxInputSize`, set `http.receivepack` to `"true"` **only** when `service == GitService::ReceivePack`, and construct a canonical `QUERY_STRING` (`service=git-upload-pack` / `service=git-receive-pack`) instead of forwarding raw query parameters.
  - Wrap `stdout` and `child` in a stream guard struct so dropping the HTTP response body kills and reaps `child`.
  - Use a unique temp filename (`pre-receive.<uuid>.tmp`) in `ensure_push_jail_hook`, and drain `stderr` to EOF after retaining the first 64 KiB.

---

### H5. `POST /v1/w/{ws}/join` Burns Invite Uses & Enrolls Ghost Principal Before Checking Target Workspace
- **Locations:**
  - [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L213-L238)
  - [store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L877-L1040) (`redeem_invite`)
- **Evidence:**
  ```rust
  // core_api.rs:223-238
  let redeemed = match state.store.redeem_invite(RedeemInviteRequest { ... }) { ... };
  if redeemed.workspace.ws_id != expected_ws && redeemed.workspace.slug != ws_or_slug {
      return json_error(StatusCode::FORBIDDEN, "invite does not match target workspace");
  }
  ```
  `redeem_invite` atomically decrements `invites.uses_left`, inserts a new `Principal` row + event, and commits SQLite **before** `join_workspace_handler` checks whether the invite belongs to `ws_or_slug`. Calling `/v1/w/ws_other/join` with a valid invite for `ws_target` returns `403` while permanently exhausting `uses_left` and polluting `ws_target` with an orphaned principal whose token was discarded.
- **Root-Cause Fix:**
  - Pass `expected_ws_id: Option<String>` into `RedeemInviteRequest` and verify `ws_id == expected_ws_id` inside `redeem_invite`'s `BEGIN IMMEDIATE` transaction **before** updating `uses_left` or inserting into `principals`.

---

### H6. Unbounded `McpHub.sessions` Memory Leak, Uncapped JSON-RPC Batch DoS, & Dead-Session Bypass
- **Locations:**
  - [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L63-L65), [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L306-L384), [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L435-L447)
- **Evidence:**
  1. Every `initialize` JSON-RPC request inserts a new `McpSession` into `state.mcp_hub.sessions` (`DashMap`) with **zero max capacity, zero TTL expiry, and zero background eviction**.
  2. `Value::Array(items)` (line 356) has **no batch length limit** — a single authenticated HTTP POST (~2 MiB default Axum limit) containing ~40,000 `{"jsonrpc":"2.0","id":1,"method":"initialize"}` items inserts 40,000 sessions in one request (OOM DoS).
  3. `is_initialize` (lines 308-310) checks `.any(|item| item["method"] == "initialize")`. Sending a batch `[tools/call, initialize]` with a **terminated/expired** `Mcp-Session-Id` skips the `404` check at line 328 and executes `tools/call` under the dead session!
- **Root-Cause Fix:**
  - Cap JSON-RPC batch size (e.g. `<= 64` items), cap `McpHub.sessions` (e.g. per-principal + global LRU/TTL eviction), and require a terminated `Mcp-Session-Id` to be rejected unless the request is a single `initialize` (not a mixed batch).

---

### H7. Concurrent `POST /repos/import` Race Wipes Out Winner's Bare Repository
- **Locations:**
  - [repo_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/repo_api.rs#L581-L606)
  - [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L383-L408)
- **Evidence:**
  `import_repo_handler` checks `if bare_dir.exists()` at line 582 **without holding `state.repo_lock(&ws_id, &repo_id)`**. Two concurrent imports for the same `slug` both pass line 582 and spawn `git clone --bare ... <bare_dir>`. The second `git clone` fails because `<bare_dir>` already exists, and line 604 runs `let _ = std::fs::remove_dir_all(&bare_dir);` — **deleting the first request's freshly cloned repository**!
  Similarly, `core_api.rs:402-408` runs `init_hosted_bare` synchronously without `repo_lock` and **before** `state.store.apply_command`, leaving orphaned bare repositories on disk whenever `apply_command` fails.
- **Root-Cause Fix:**
  - Acquire `state.repo_lock(&ws_id, &repo_id).lock_owned().await` across both `import_repo_handler` and hosted `RegisterRepo`; clone into a unique staging directory (`<repo_id>.<uuid>.tmp`) and atomically publish via `rename` only after validation succeeds, removing only the unique staging directory on error.

---

### H8. Live WebSocket Replay Silently Drops Events Past 1,000 (`drive_live_ws`)
- **Locations:**
  - [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L777-L801), [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L829-L854)
- **Evidence:**
  Despite `main.rs:4` claiming `"gap-free event replay"`, both initial catch-up (line 777) and `RecvError::Lagged` recovery (line 830) call `state.store.events_after(&ws_id, high_water, 1_000)` **exactly once** without looping. Any workspace with `> 1,000` events (or lag `> 1,000`) sends `1..=1000`, sets `high_water = 1000`, and jumps straight to live `rx.recv()` (e.g. `seq = 2500`), silently losing events `1001..2499`.
- **Root-Cause Fix:**
  - Loop `events_after(&ws_id, high_water, 1_000)` until an empty batch (or batch `< 1_000`) is returned on both initial catch-up and `RecvError::Lagged`.

---

## MEDIUM

### M1. Synchronous Blocking I/O & `std::sync::Mutex` Held Across Heavy Work on Tokio Worker Threads
- **Locations:**
  - [merge_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L818-L912): holds `gate_guard` (`std::sync::Mutex`) across SQLite `BEGIN IMMEDIATE`, Ed25519 key file I/O, and `git update-ref` (`cas_update_ref`) directly on a Tokio worker thread.
  - [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L425-L474), [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1519-L1952): holds `gate_guard` / `claims_guard` (`std::sync::Mutex`) across SQLite writes and `prove_scope_disjoint_or_witness` (2 MiB dense DFA construction + product BFS) on Tokio worker threads.
  - [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L496), [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L595-L710), [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L1390-L1636), [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L2183-L2244): all MCP tool dispatch runs synchronously on Tokio threads (including `O(ActiveRuns * 64 * 64)` dense DFA builds in `sig_claim_scope`).
  - [repo_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/repo_api.rs#L84-L95) (`git ls-tree`), [repo_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/repo_api.rs#L160-L191) (`list_tree_files` + **unbounded `host.read_blob(&entry.oid)`** reading arbitrarily large blobs completely into RAM before checking `MAX_FILE_CONTENT_BYTES` at line 185!), [repo_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/repo_api.rs#L230-L246) (`diff_commits` + up to 200 tree-sitter parses).
  - [discussions_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/discussions_api.rs#L775-L803), [discussions_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/discussions_api.rs#L917-L952), [discussions_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/discussions_api.rs#L1058-L1289): `fork_thread_handler` holds workspace-wide `DISCUSSION_LOCK` **and** `repo_lock` simultaneously across synchronous `git update-ref` and full `create_isolated_worktree` checkout on disk on a Tokio thread, stalling all workspace discussions and merge trains.
  - [outbox.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L317-L375), [navi_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/navi_api.rs#L196), [navi_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/navi_api.rs#L296-L373).
- **Root-Cause Fix:**
  - Offload all `BareHost`/Git subprocess/tree-sitter/DFA/SQLite-heavy paths to `tokio::task::spawn_blocking`.
  - In `repo_api.rs::repo_file_handler`, check `repo.find_header(oid).size()` before reading the blob (and reject or cap reads before allocating `Vec<u8>`).

---

### M2. Hot-Path Quadratic Scans, Full-Log Scans & Uncached Amplification
- **Locations & Defects:**
  1. **`drive_live_ws` (`core_api.rs:812-820`):** Loads the **entire** `state.store.workspace_snapshot(&ws_id)` from SQLite on **every single live event for every connected restricted WebSocket client** (`O(Clients * Events * WorkspaceSize)`).
  2. **`bridge_replay` (`discussions_api.rs:1492-1531`):** Scans the entire workspace `events` table from `seq = 0` to `head_seq` in 128-row batches on every Zulip/Matrix replay while holding workspace-wide `DISCUSSION_LOCK`.
  3. **`thread_anchors_handler` (`discussions_api.rs:881-959`):** Calls `resolve_anchor_against_rev` -> full `host.diff_commits(Some(&anchor.rev_oid), target_oid)` for **each** anchored message in the thread with zero caching per `(repo_id, anchor.rev_oid, target_oid)`.
  4. **`narrow_threads_handler` (`discussions_api.rs:175-225, 271-289`):** Calls `thread_is_disputed` per thread, linearly scanning all `entity_links`, `runs`, `docs`, and `merge_receipts` (`O(Threads * (Links + Runs + Docs + Merges))`).
  5. **`resolve_conflict_tree` (`conflict_algebra.rs:415-425`):** Reads **every blob in the entire repository** into memory to grep for `<<<<<<<`/`=======`/`>>>>>>>` — causing both unbounded RAM usage on large repos and **false failure** if any untouched Markdown or test file anywhere in the repo contains `=======`.
  6. **`GET /v1/bin/SHA256SUMS` (`onboarding_api.rs:268-287`):** Unauthenticated endpoint that reads all staged prebuilt binaries (tens/hundreds of MiB) completely into memory on every single HTTP request with zero caching (`tokio::fs::read(&path)`).
  7. **`outbox.rs:143-150`, `mcp_http.rs:1714`, `core_api.rs:613-617`:** `O(N * M)` linear `.iter().any(...)` lookups over `snap.merge_receipts`/`snap.messages` instead of `HashSet`.
  8. **`repo_api.rs:337-339`:** `blame_cache.clear()` wipes all 50,000 cached blame entries simultaneously on hitting the cap.
- **Root-Cause Fix:**
  - Query SQLite directly by `(ws_id, actor_id, op_id)` in `bridge_replay`; maintain incremental visibility sets per WS connection (or cache projected snapshot per `head_seq`); cache `(repo_id, rev_oid, target_oid) -> CommitDiff` inside `thread_anchors_handler`; pre-index disputed `thread_id`s once in `narrow_threads_handler`; scan only `resolved_files` (not untouched repo files) for conflict markers in `resolve_conflict_tree`; cache SHA-256 digests by `(path, mtime, len)` in `onboarding_api.rs`.

---

### M3. Semantic Fakery & Logic Bugs Across Merge, MCP, Discussions, and Core API
- **Locations & Defects:**
  1. **MCP `sig_claim_scope` silently drops `scope_globs` to `Vec::new()` on `ScopeConflict` (`mcp_http.rs:1471-1486, 1503-1529`):** On `ClaimError::ScopeConflict`, `sig_claim_scope` retries `acquire` with `scope_globs: Vec::new()`, breaking `ClaimTable`'s scope exclusivity invariant so subsequent `/v1/w/{ws}/claims` callers do not detect overlap with that run.
  2. **Single unresolved dissent DoSes the entire merge train (`merge_api.rs:535-543`):** Any unresolved dissent on one approved entry returns `Err(409 CONFLICT)` immediately, aborting the entire `run_train` call for all other approved and queued entries in the repository.
  3. **`bridge_navi` permanently drops `@navi` on webhook retry (`discussions_api.rs:1591-1601`):** If `ask_navi_core` fails (e.g. 502/503) after the user's Zulip/Matrix message committed, retrying the same webhook sees `post.replayed == true`, finds no `@navi` reply, and returns `Ok(None)` without ever retrying `@navi`.
  4. **Mutating HTTP `GET` + swallowed DB errors (`core_api.rs:588-661`, `mcp_http.rs:1726, 1763, 1787`):** `GET /v1/w/{ws}/steers?run_id=...&ack=1` executes state-mutating `AckSteer` commands on a `GET` request while silently discarding errors (`let _ = ...`, `Err(_) => Vec::new()`, `.unwrap_or_default()`). `mcp_http.rs` similarly discards `AckSteer` failures while advancing the durable cursor and reporting `"delivery_state": "delivered_hook"`.
  5. **`merge_api.rs:1047`:** `let changed = new_state != m.state || merged_oid != m.merged_oid || diagnostic != m.diagnostic;` omits `conflict_files != m.conflict_files`, dropping updated conflict lists when state/diagnostic did not change.
  6. **`core_api.rs:984-999` (`persist_dev_credentials`):** Uses a fixed `dev-credentials.json.tmp` path with `remove_file` + `create_new(true)` without locking, racing under concurrent enrollment.
- **Root-Cause Fix:**
  - Keep conflicted approved entries out of Pass 1 (`pre_rejected`/deferred) instead of aborting the whole train; remove the `Vec::new()` fallback in `sig_claim_scope` (either fail closed or explicitly separate advisory `run.touched_paths` from exclusive `ClaimTable` locks); retry `ask_navi_core` in `bridge_navi` when `post.replayed && mentions_navi(body)` and no reply exists yet (relying on `ask_navi_core`'s idempotent `op_id`); move steer acknowledgement to `POST` and propagate `AckSteer` errors instead of swallowing them.

---

## ARCHITECTURAL / UNWIRED / SPLIT-BRAIN

### A1. Split-Brain `AppState` Fields, Process-Global Statics, and Restart Divergence Map
Examining `AppState` ([state.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L34-L99)) and [custody_sign.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L97-L105), [custody_sign.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L652-L732), [custody_sign.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L988-L1027):

| State Field / Cache | Backing | Defect / Split-Brain / Restart Behavior |
|---|---|---|
| `AppState.claims: Mutex<ClaimTable>` (`state.rs:96`) | In-memory only | **SPLIT-BRAIN ORGAN:** Used **only** by `sprint_api.rs:363, 380, 1100` (single cross-workspace ephemeral table, lost on restart). Completely disconnected from `custody_sign::claims_state_cache()` + SQLite `fenced_claims` used by `core_api.rs` and `mcp_http.rs`. Sprint claims are invisible to `/claims` and MCP and never conflict with them. |
| `AppState.release_gate: Mutex<ReleaseGate>` (`state.rs:98`) | Unused shell | **UNWIRED ORPHAN:** Its `ReleaseGate` value is **never read or written**. `custody_sign.rs:709-712` locks it solely as a dummy init mutex for a separate process-global `static OnceLock<DashMap>` (`release_gate_cache`). |
| `custody_sign.rs` process-global `OnceLock<DashMap>` (`signing_key_cache`, `release_gate_cache`, `claims_state_cache`, `*_init_locks`) + `core_api.rs:888` `RUNNER_ENROLL_LOCKS` + `navi_api.rs:190` `ENROLLMENT` | Process-global statics outside `AppState` | Survive `AppState` drops, grow unboundedly per workspace, and break cache isolation. `invalidate_workspace_caches` (`custody_sign.rs:661`, called on bundle import) only clears `release_gate_cache` & `claims_state_cache`, leaving `signing_key_cache`, `workspace_caps`, `local_runners`, `navi_principals`, and `matrix_threads` stale. |
| `AppState.local_runners` (`state.rs:90`, `core_api.rs:885-955`) | In-memory cache over SQLite | **No revocation invalidation** (unlike `navi_api.rs:198` which re-checks SQLite). Revoking `p_runner` leaves stale cached `Principal`. Also inherits `enrolling.frustum` permanently if first triggered by a restricted Owner. |
| `AppState.mcp_hub.sessions` (`state.rs:74`, `mcp_http.rs:64`) | In-memory only | Lost on restart (all active MCP sessions break with `404`), unbounded growth (H6). Cursors are durable in SQLite, sessions are not. |
| `AppState.matrix_threads` (`state.rs:94`, `discussions_api.rs:1969, 2024`) | In-memory only | Lost on restart; globally capped at 1,024 entries across all workspaces with no eviction (stops caching permanently once full); bypasses frustum before restart vs falls back to frustum-filtered snapshot after restart (H3). |
| `AppState.workspace_caps` (`state.rs:55`) | In-memory `UnifiedShard` + SQLite totals | Restart turns any open `held_nd` into permanent irreconcilable `reconciliation_liability_nd` (`ORPHANED_HOLD_RES_ID = 1`, H2). |
| `AppState.dev_loopback_actors` & `dev_tokens` (`state.rs:43-45`, `core_api.rs:966-1025`) | In-memory + `dev-credentials.json` (`ws_aurora` only) | Only `ws_aurora`'s 3 hardcoded tokens survive restart; any other workspace created/joined under `--dev` loses loopback actors and `dev-session` tokens on restart. |
| `AppState.live_previews` & `preview_signer` (`main.rs:544, 578`) | In-memory / ephemeral random key | All preview tickets and live preview registrations are invalidated/lost on restart. |
| `AppState.repo_locks` & `session_cache` (`state.rs:67-69`) | In-memory `DashMap` | Unbounded growth per `(ws_id, repo_id)` / `(ws_id, run_id)` (never evicted). |
| `crates/sigd/src/frustum.rs` | 1-line re-export | Single line `pub use sig_store::frustum::*;` wrapper. |

- **Root-Cause Fix:**
  - Delete `AppState.claims` and `AppState.release_gate`; move `signing_keys`, `release_gates`, and `claims_states` directly into `AppState` (replacing all `static OnceLock<DashMap>` singletons); wire `sprint_api.rs` into the real per-workspace durable `WorkspaceClaimsState`.
  - Persist Matrix `root_event_id -> thread_id` mappings in SQLite (or remove `state.matrix_threads` and rely on indexed `messages(ws_id, msg_id)` lookup).
  - Re-verify `p_runner` active status or invalidate `local_runners` on `revoke_principal`.

---

## SECTION 6: JARGON LEAKS & WORKSHOP-COLLAGE / SCI-FI SIDEQUESTS

### 1. Leaked Internal Model Names (Public Code / Docs)
- [jail.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs#L14): `whenever a candidate alters test definitions (`gpt-6.2-astra` catch).`
- [merge_train.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs#L5): `into SIG v2, upgraded with `gpt-6.2-astra`'s explicit **`MergeState::InteractionFailed`**`

### 2. `obend`/`svenvs`/`eclo`/Formalist LARP Identifiers
- **`c4_law`** (a standard glob-intersection DFA check dressed in internal spec jargon):
  - [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1689): `sig_intentions::c4_law::prove_scope_disjoint_or_witness(...)`
  - [mcp_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L568): `sig_intentions::c4_law::prove_scope_disjoint_or_witness(...)`
- **`CapabilityFrustum` / `frustum`** (a plain `{allowed_repos, allowed_channels, max_effect_class}` ACL):
  - [frustum.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/frustum.rs#L1), [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L23), [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L177), [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L209), [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L306), [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L333-L334), [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1444), [navi_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/navi_api.rs#L264-L266), [custody_sign.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L824), [sig-store/src/frustum.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L1-L7) (plus widespread `actor.frustum` field access across `git_http.rs`, `merge_api.rs`, `outbox.rs`, `repo_api.rs`, `discussions_api.rs`, `mcp_http.rs`).
- **`FogOfWar` / `hiddenCell_absent`**:
  - [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1521): `// Enforce Fog-of-War (\`hiddenCell_absent\`)`
  - [outbox.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L183): `// Fog-of-War non-existence check`
  - [custody_sign.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L903): `structurally absent (\`hiddenCell_absent\`)`
  - [sig-store/src/frustum.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L1): `(\`FogOfWar\` Non-Existence & Non-Interference)`
- **`Eclosion`**:
  - [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L51): `/// Veteran Continuity & First-Person Eclosion (\`GET /veterans\`, \`POST /runs/:run/resume-pack\`).`
- **`Multiverse` / `witnesses` / `auditions`**:
  - [main.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/main.rs#L29), [main.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/main.rs#L342-L366), [main.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/main.rs#L534), [core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L41).
- **Workshop/sci-fi branding leaked into API/protocol identifiers:** `Fluid Loom` (`main.rs:1, 69`, `onboarding_api.rs:413`), `sig_supercoordinator` (`mcp_http.rs:466`, `onboarding_api.rs:332`), `cone_verify` (`merge_api.rs:204, 579`), `epistemic_rank` (`merge_api.rs:519`, `mcp_http.rs:837`).

### 3. Sci-Fi Sidequests & Duplicated Subsystems Mounted in `sigd`
- **`multiverse_witness_api` (`main.rs:29, 342-366, 534`):** `/multiverse/sweep`, `/witnesses`, `/auditions` duplicates sandbox execution from `campaign_api` / `merge_api`, introduces another unguarded `public_host_mode` subprocess surface, and has no clear developer workflow role distinct from campaigns and merge verification.
- **Hardcoded single-vendor `@navi` (`glm-5.3-flash` @ `api.z.ai`) inside the core daemon (`navi_api.rs:44-49, 121-182`):** Directly embeds one vendor URL, one model ID, an operator `~/.zai-key` file reader, and an ad-hoc `<data_dir>/pending-navi` disk store inside `sigd`, bypassing `keygate`'s provider vault and creating cross-principal `op_id` bugs (H3), permanent hold leaks (H2), and sandbox exposure (C5).
- **Half-implemented Zulip & Matrix federation facades (`discussions_api.rs:1320-2051`):** Duplicates `core_api` messaging under `/zulip/*`, `/matrix/event`, and `/_matrix/sig/v1/w/{ws}/inbound` with bespoke replay scans (`O(Events)` under global lock), ephemeral `matrix_threads` cache (A1/H3), and Matrix sender spoofing heuristics.
- **Monolithic 28-module / 36.4 kLOC daemon (`main.rs:18-44`):** Bundles formal Z3/DFA proving (`prove_api`), gate calibration (`gate_api`), range proofs (`intentions_api`), distributed mesh worker queue (`mesh_analyze_api`), veteran resume packs (`veteran_api`), TS program runtime (`programs_api`), live reverse-proxy previews (`preview_api`), smart-Git CGI (`git_http`), and LLM proxy (`publish_keygate_api`) into one binary without unified `public_host_mode` middleware or unified cache/lock lifecycle.
