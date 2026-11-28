# Deep Source Critique #3: CLI, Structural Analyzer, QuickJS Programs/Views & Typed SDK

**Target Commit:** `sig-v2` @ `fa0c2319` (`/Users/ember/sig/sig-v2`)  
**Scope Audited (Primary Source, Read-Only):**
- **Area 1 — CLI & Local Loop:** `crates/sig-cli/src/**` (`main.rs`, `cli_dispatch.rs`, `init_cmd.rs`, `go.rs`, `go/*`, `wrap.rs`, `wrap/*`, `checkout_cmd.rs`, `pair_cmd.rs`, `export_cmd.rs`, `mcp.rs`, `worker/*`, `pkce_auth.rs`, `hooks/*`, `session/capsule.rs`, `doctor_cmd.rs`, `api.rs`, `programs_cmd.rs`, `loom_cmd.rs`, `analyze_cmd.rs`)
- **Area 2 — Analyzer, Live Probe & Policy:** `crates/sig-analyze/src/**` (`lib.rs`, `facts/*`, `semantic_cone/*`, `live_probe/*`, `sql_privilege_pass/*`, `repo_map_and_scip.rs`, `policy_runner.rs`, `rust_lex.rs`, `lang_adapters/lean_vacuity.rs`) + `.sig/programs/code-policy.ts`
- **Area 3 — QuickJS Runtime, Stdlib & Views:** `crates/sig-programs/{src,stdlib,programs,views}/**` (compiler, QuickJS bridge, journal, host dispatch, mirrors, all 15 built-in workflows/triggers, all 7 built-in views) + `crates/sigd/src/programs/*` seam
- **Area 4 — TypeScript SDK, TypeSwarm & Prover:** `packages/sdk/src/**` (`client/**`, `effect/**`, `store*.ts`, `typeswarm*.ts`, `demo-*.ts`, `bundle-*.ts`, `archive-*.ts`, `live-image-eval.ts`, `capability-token.ts`, `scripts/*.mjs`) + `packages/prover/src/**`

---

## Executive Summary & Severity Matrix

Across these four subsystems, `sig-v2` contains genuinely strong bones — notably the incremental $O(C \log W)$ `NormalizedWorkspaceStore` ([store.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/store.ts)), offline-attenuable BLAKE3 capability tokens ([capability-token.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/capability-token.ts)), and S-Commit step journaling ([journal.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/journal.rs)).

At the seams, however, **layers repeatedly distrust or duplicate one another instead of composing cleanly**. The result is five `P0` custody/correctness defects, a cluster of `P1` cross-layer miswirings where `sig-cli`, `sigd`, `sig-analyze`, `sig-programs`, and `@superintelligent/sdk` silently drop invariants on the floor, and thousands of lines of self-inflicted ceremony (`Swarm.script` double-entry manifests, 7 separate AST/regex source parsers, 4 overlapping SDK client surfaces, and 3,940 LOC of duplicated CLI checkout/pair plumbing).

| ID | Sev | Category | Subsystem | Summary |
| :--- | :---: | :--- | :--- | :--- |
| **F-01** | **P0** | Miswiring / Custody | `sig-cli` ↔ `sigd` | Worker drops `StoredProfile.ed25519_pubkey` & executes unsigned jobs when `lease_token` is omitted; custom `--config` leaks into worker sandbox |
| **F-02** | **P0** | Underengineering / Miswiring | `sig-analyze` ↔ `code-policy.ts` | `SIG-NOTWIN-001` silently exempts 100% of Rust `fn`s and TS `function`/`const` decls — while `live_probe` & SDK `planRestart` actively mint `_v1`/`_legacy` shims |
| **F-03** | **P0** | Footshooting | `sig-programs` / QuickJS | Host halts (cancel, replay interrupt, `ParkForHuman`, CAS conflict) cross into QuickJS as catchable JS `Error`s; `navi-steward` swallows them and runs on empty state |
| **F-04** | **P0** | Miswiring | `sig-cli` ↔ `sigd` | Remote `sig init` / `sig go` leaves `default_branch` on empty bootstrap commit for non-Owner members and lies `"synced"` on every subsequent `sig init` |
| **F-05** | **P0** | Footshooting / Miswiring | `sig-programs` ↔ `sigd` | `WorkspaceOp::InvokeRestart` omits `mark_step_write_started()` (breaking S-Commit journal poisoning); `busBoard` demands write privilege; `verifyLadder` drops `maxLevel` |
| **F-06** | **P1** | Footshooting | `typeswarm` / `sig-programs` | **0/15** built-in workflows use TypeSwarm combinators; `RunBudget` leaks unspent holds & charges skipped steps; 5x redundant manifest extraction; `TriggerCtx` mutation bug |
| **F-07** | **P1** | Footshooting | `sig-programs` / QuickJS | `PROGRAM_BYTECODE_CACHE` permanently `Box::leak`s every compiled module and disables bytecode caching forever after 512 distinct hashes |
| **F-08** | **P1** | Underengineering | `sig-analyze` / `policy_runner` | `/* swallow */` bypasses empty-catch check (`"swallow".contains("allow")`); whole-file assertion subtraction flags refactors; `let _ =` false positives; `.ok()` swallows TS policy crashes |
| **F-09** | **P1** | Miswiring | `sig-programs/views` & `stdlib` | Broken `{a,b}` brace globs in `globMatch`; broken `silentMs` formula hides stalled runs; `"—"` em-dash wired as `steer_run` target ID; 7x copy-pasted stdlib helpers diverge on `has_sealed_key` |
| **F-10** | **P1** | Miswiring | `sig-cli` | 3 conflicting Git HTTP auth schemes (`Basic` vs `Bearer`); unauthenticated `remote.sig` + broken `git fetch sig` advice; `sig submit -a` drops new files; `sig wrap --pty` drops piped stdin |
| **F-11** | **P1** | Miswiring / Security | `packages/sdk` | `/live` WebSocket leaks bearer token in URL query string (`?token=...`); `archive-views.ts` silently truncates `codeMirror` to 48 files across all repos (vs 4,096 in `sigd`) |
| **F-12** | **P2** | Footshooting | `packages/sdk` & `prover` | 2x Ed25519 scalar multiplication in `ed25519.ts`; ~100 per-instance `Object.defineProperty` closures + per-call `new OperationMethods`; double idempotency caches; `@babel/parser` in prod deps |
| **F-13** | **P2** | Footshooting | `packages/sdk` / Codegen | 19 stale `tsc` `.d.ts` twins tracked in `packages/sdk/src/`; `program-runtime.mjs` slices an IIFE in half across two files by tab-comment substring; `program-env.mjs` regex-scrapes `.rs` files |
| **F-14** | **P2** | Underengineering | `sig-analyze` & `sdk` | **7 separate AST/lexer/regex passes** across `sig-analyze` + `sdk`; `live_probe::Image::new` parses every TS file 3x; hardcoded `sql_functions_evaluated: 0`; dead `uncalled_client_methods` |
| **F-15** | **P2** | Underengineering | `sig-cli` | `sig go` scans the entire repo twice synchronously before launch & never renews its 30m claim lease; 3,942 LOC checkout/pair duplication; unvalidated `target_ws` URL path interpolation |
| **F-16** | **P3** | Lack of Imagination | All 4 Areas | Rigid CLI JSON/flag ergonomics, double-entry `Swarm.script` ceremony, copy-pasted `.sig/` workflows, and fragmented SDK layers instead of a fluid, tactile developer & harness experience |

---

## `P0` — Custody Bypasses, Broken Policy Invariants & Runtime Landmines

### F-01 (`P0` · Miswiring / Custody): Worker Drops `StoredProfile` Signing Key, Executes Unsigned Polled Jobs, and Exposes `--config` Inside Sandbox
- **Anchors:**
  - [exec_job.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/worker/exec_job.rs#L547-L613) (`verify_polled_worker_lease`)
  - [api.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/api.rs#L45-L53) & [api.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/api.rs#L210-L217) (`StoredProfile` vs `SigHttpClient::from_profile`)
  - [poll_loop.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/worker/poll_loop.rs#L30-L43) (`worker_denied_read_paths`)
  - [mesh_analyze_api/mod.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mesh_analyze_api/mod.rs#L1292-L1319) (`poll_mesh_job`)
- **What happens:**
  1. `sig init` ([init_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/init_cmd.rs#L572)), `sig ws login` ([pkce_auth.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/pkce_auth.rs#L316)), and `sig export` ([export_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/export_cmd.rs#L300)) carefully persist `ed25519_pubkey: Option<String>` in `~/.config/sig/credentials.json` (`StoredProfile`).
  2. `SigHttpClient::from_profile` ([api.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/api.rs#L210-L217)) **drops `profile.ed25519_pubkey` on the floor**.
  3. In `verify_polled_worker_lease` ([exec_job.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/worker/exec_job.rs#L553-L581)), the worker only checks `SIG_WORKSPACE_ED25519_PUBKEY` or `<state_dir>/ws-pubkey-<ws>.hex` — never `StoredProfile.ed25519_pubkey`. And at lines 576–581:
     ```rust
     let Some(token) = job.get("lease_token").and_then(Value::as_str).map(str::trim).filter(|s| !s.is_empty()) else {
         if pinned.is_some() {
             anyhow::bail!("refusing unsigned worker job `{job_id}`: ...");
         }
         return Ok(());
     };
     ```
     If a compromised/MITM server (or a `sigd` where `sign_worker_lease_for_job` errored and was swallowed by `if let Ok(...)` at [mesh_analyze_api/mod.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/mesh_analyze_api/mod.rs#L1294)) omits `lease_token`, `pinned` stays `None` forever (TOFU never triggers) and the worker happily runs arbitrary `command` / `handoff` payloads (`sh -c ...`) with zero Ed25519 verification — even though the user already pinned the workspace Ed25519 key in `credentials.json`!
  4. Compounding this, `worker_denied_read_paths` ([poll_loop.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/worker/poll_loop.rs#L30-L43)) hardcodes `StoredProfile::default_path()`. Starting `sig --config /custom/creds.json worker run` leaves `/custom/creds.json` (containing the worker's bearer token!) readable to untrusted sandboxed jobs.
- **Fix:** Thread `ed25519_pubkey` through `SigHttpClient` and require a valid `SignedWorkerLeaseV1` unconditionally in `verify_polled_worker_lease` (fetching and pinning `/signing-key` on worker startup if not yet pinned, and propagating `sign_worker_lease_for_job` errors as `500` in `sigd`). Pass the resolved `cfg_path` into `worker_denied_read_paths`.

---

### F-02 (`P0` · Underengineering / Miswiring): `SIG-NOTWIN-001` Silently Ignores 100% of Rust `fn`s and TS Functions/Consts — While `live_probe` Mints Versioned Shims
- **Anchors:**
  - [rust_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/rust_extract.rs#L364-L396)
  - [ts_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/ts_extract.rs#L505-L510) & [ts_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/ts_extract.rs#L900-L933)
  - [code-policy.ts](file:///Users/ember/sig/sig-v2/.sig/programs/code-policy.ts#L392-L410) (`evaluateNoTwin`)
  - [hooks/tests.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/hooks/tests.rs#L155-L165)
  - [actuate.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/live_probe/actuate.rs#L174-L289), [workspace-sprint.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/stdlib/workspace-sprint.ts#L503), & [live-image-eval.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/live-image-eval.ts#L216-L232)
- **What happens:**
  1. `.sig/programs/code-policy.ts` (`SIG-NOTWIN-001`) iterates `file.decls` (`DeclFact`s) looking for suffixed symbols (`_v2`, `_new`, `_legacy`, `V2`, `Compat`, etc.) when the base name exists in `decl_names`.
  2. In `rust_extract.rs:379`, `DeclFact` emission is explicitly gated with `if lex.text(tok) != "fn"` (while still inserting `fn` names into `decl_names` at line 378!).
  3. In `ts_extract.rs:506` and `922-931`, TS `function` declarations and top-level `const`/`let` bindings are inserted into `decl_names`, **but `visit_declaration` (`lines 900-933`) only emits `DeclFact`s for `class`, `interface`, `type`, `enum`, and `namespace`**!
  4. Consequence: `pub fn verify_session_v2()`, `fn parse_legacy()`, `export function createClientV2()`, and `export const handlerNew = () => ...` are **100% invisible to `SIG-NOTWIN-001`**! Notice the split-brain with [hooks/tests.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/hooks/tests.rs#L155-L165), which tests that `sig hook` nudges on `pub fn verify_session_v2` — yet if an agent ignores the 2-line stderr nudge (or runs without Claude hooks), `sig analyze` and the merge policy gate pass `verify_session_v2` with zero findings.
  5. Simultaneously, `live_probe`'s `CoexistWithForwardingAdapter` ([actuate.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/live_probe/actuate.rs#L174-L289), invoked **unattended** by [workspace-sprint.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/stdlib/workspace-sprint.ts#L503)) and the SDK's offline `planRestart` ([live-image-eval.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/live-image-eval.ts#L219)) **mechanically synthesize `foo_v1` / `foo_legacy` / `fooLegacy` forwarding wrappers** and rewrite callers across the repo to call the versioned shim — automating the exact parallel-twin anti-pattern `SIG-NOTWIN-001` exists to forbid!
- **Fix:** Emit `DeclFact`s for Rust `fn`s and TS `function`/exported `const` bindings (filtering local closures inside fn bodies via AST scope rather than dropping all `fn`s), and delete `CoexistWithForwardingAdapter` in favor of direct callsite migration (`UpdateCallersChecklist` / `MechanicalRenameCascade`).

---

### F-03 (`P0` · Footshooting): QuickJS Host Halts Masquerade as Catchable JS `Error`s — Causing Guest `try/catch` Blocks to Swallow Cancellations & Replay Interrupts
- **Anchors:**
  - [quickjs_bridge.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime/quickjs_bridge.rs#L740-L745) (`if (!res.ok) throw new Error(res.error);`)
  - [host_dispatch.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime/host_dispatch.rs#L32-L38), [host_dispatch.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime/host_dispatch.rs#L397-L416), & [host_dispatch.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime/host_dispatch.rs#L571-L590)
  - [typeswarm.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/typeswarm.ts#L88-L92) (`isHostHaltError`)
  - [navi-steward.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/programs/navi-steward.ts#L34-L36), [navi-steward.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/programs/navi-steward.ts#L87-L94), & [navi-steward.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/programs/navi-steward.ts#L225-L235)
- **What happens:**
  1. Every non-recoverable runtime halt in Rust — `cancel_flag` cancellation, `interrupt_after_steps` deterministic replay cutoffs, `ParkForHuman` yields (`awaitHumanDecision`), budget exhaustion, `replay mismatch for stepKey`, `S-Commit CAS conflict`, `step journal poisoned`, `duplicate stepKey`, and `CaMeL taint violation` — is serialized across `__sig_host_call` as `{ ok: false, error: "<english string>" }` and rethrown in QuickJS as an ordinary `new Error(res.error)`.
  2. Any guest `try { ... } catch` block catches that `Error`! In [navi-steward.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/programs/navi-steward.ts#L34-L36):
     ```ts
     const safe = <T>(p: Promise<T>, fallback: T): Promise<T> => p.catch(() => fallback);
     ```
     `hydrateSnapshot` wraps 5 concurrent `workspaceState` / `readMessages` / `traceMirror` calls in `safe(...)`, and `onEvent` wraps `evalView` and `search` in bare `try { ... } catch { /* optional */ }` ([lines 225, 233](file:///Users/ember/sig/sig-v2/crates/sig-programs/programs/navi-steward.ts#L225-L235)). When a run is canceled or interrupted at step 2, `safe()` swallows `"run canceled"` / `"interrupted after 2 step(s)"`, returns empty `null`/`[]` fallbacks, and **continues executing `ctx.completePrompt("answer", ...)` and `ctx.postMessage("reply", ...)` on an empty hallucinated workspace state**!
  3. Even workflows that conscientiously call `if (isHostHaltError(err)) throw err;` are exposed because `isHostHaltError` ([typeswarm.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/typeswarm.ts#L88-L92)) checks 7 English substrings and **misses** `"replay mismatch"`, `"S-Commit CAS"`, `"step journal"`, `"duplicate stepKey"`, and `"CaMeL taint violation"`.
- **Fix:** Separate control-flow aborts from recoverable verb errors in `HostCallEnvelope` (`{ halt: true, kind: "parked" | "canceled" | "interrupted" | "journal_poisoned" | ... }`). In QuickJS, terminate execution via QuickJS uncatchable interrupt/pending-halt latch on `ExecState` so guest `try/catch` **cannot** intercept host halts or continue making further `__sig_host_call`s once halted.

---

### F-04 (`P0` · Miswiring): Remote `sig init` & `sig go` Strand `default_branch` for Non-Owner Members and Lie `"synced"` on Re-Init
- **Anchors:**
  - [init_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/init_cmd.rs#L172-L218) & [init_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/init_cmd.rs#L346-L381)
  - [go/repo.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/go/repo.rs#L148-L168)
  - [git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L236-L238), [git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L339-L412), & [git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L943-L954)
- **What happens:**
  1. When `sig init` or `sig go` registers a repo against a remote `sigd`, `init_hosted_bare` ([git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L116-L149)) seeds `refs/heads/<default_branch>` with a synthetic empty-tree root commit (`sig: initialize ...`), and the CLI pushes `+HEAD:refs/heads/sig/init-<branch>` ([init_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/init_cmd.rs#L186)).
  2. `sigd` promotes `sig/init-*` onto `refs/heads/<default_branch>` **only** when `actor.role == PrincipalRole::Owner && caveats.is_none() && is_empty_bootstrap_default_branch(bare_dir)` ([git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L378-L398), [L943-L950](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L943-L950)).
  3. **Failure 1 (Cofounder / `Member` bootstrap):** When a non-Owner workspace `Member` (e.g., a cofounder!) runs `sig init` or `sig go` to onboard a repository, `POST /repos` succeeds, `git push +HEAD:refs/heads/sig/init-main` succeeds (`0` exit code!), and `run_post_receive_init` hits `if !is_owner { return 0; }` ([git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L396-L398)) — leaving `refs/heads/main` stranded on the empty-tree commit forever while `sig init` reports success!
  4. **Failure 2 (Every subsequent `sig init`):** Once `main` has real commits, `promote_empty_default_branch_if_bootstrap` ([git_http.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L369-L370)) is a no-op. Yet re-running `sig init` ([init_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/init_cmd.rs#L347-L381)) compares local `HEAD` to `GET /repos/{id}/diff?head=main`, sees `remote_head_oid != Some(&head_oid)`, force-pushes `+HEAD:refs/heads/sig/init-main`, prints `repo <slug>: pushed HEAD -> sig/init-main` + `"repo_status": "synced"`, and **never advances `main`**, repeating the wasted push on every future `sig init`.
- **Fix:** Authorize initial bootstrap promotion for the principal who created the empty `Repo` record (not solely workspace `Owner`), and on re-running `sig init` over an already-bootstrapped repo, stop force-pushing `sig/init-*` and instead report `"ahead_of_trunk"` with a hint to `sig submit` (or fast-forward via governed merge).

---

### F-05 (`P0` · Miswiring): `SigdProgramHost` Journal & Privilege Bugs (`invokeRestart`, `busBoard`, `verifyLadder`)
- **Anchors:**
  - [workspace_ops.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs/workspace_ops.rs#L105-L110), [L243-L256](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs/workspace_ops.rs#L243-L256), [L361-L364](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs/workspace_ops.rs#L361-L364), & [L971-L991](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs/workspace_ops.rs#L971-L991)
  - [host_ops.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/host_ops.rs#L238-L246) & [typeswarm-ast.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/typeswarm-ast.ts#L102)
- **What happens:**
  1. **Broken S-Commit journal poisoning on `invokeRestart` ([workspace_ops.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs/workspace_ops.rs#L243-L256)):** Mutating `WorkspaceOp` arms call `host.write_step(...)` or `mark_step_write_started()` so `PendingMark` poisons the `StepJournal` if the host crashes/errors after mutating state. `WorkspaceOp::InvokeRestart` calls `host.ops_writer("invokeRestart")?` directly and **forgets `mark_step_write_started()`**! If `invoke_restart` creates a commit / updates `tracking_branch` and subsequently errors or times out, `PendingMark::write_started()` is `false`, so `host_dispatch.rs` rolls back `Pending` instead of poisoning the journal — allowing non-idempotent double-application on resume.
  2. **Privilege mismatch on `busBoard` ([workspace_ops.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs/workspace_ops.rs#L361-L364)):** Both `sig-programs` (`HOST_OPS`: `EffectClass::IdempotentRead`) and `TypeSwarm` (`CTX_VERB_EFFECTS.busBoard: 'read'`) classify `ctx.busBoard` as a pure read. Yet `SigdProgramHost` calls `host.ops_writer("busBoard")?` instead of `host.ops_reader()?`, causing read-only programs to fail at runtime with `require_operator_effect("busBoard")` despite passing static `ceiling: "read"` verification!
  3. **Dropped `maxLevel` parameter on `verifyLadder` ([workspace_ops.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs/workspace_ops.rs#L981)):** `VerifyLadderReq` ([host_ext.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/host_ext.rs)) and `WorkflowCtx.verifyLadder` ([typeswarm-host.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/typeswarm-host.ts#L540)) expose `maxLevel?: 2`, which `merge-check-selector.ts:328` passes (`maxLevel: 2`) to cap verification cost/latency. `workspace_ops.rs:981` constructs `LadderRequest::new(Some(req.rev_oid), req.base_oid)` and silently ignores `req.max_level`.
- **Fix:** Replace `host.ops_writer("invokeRestart")` with `host.write_step("invokeRestart")`, switch `WorkspaceOp::BusBoard` to `host.ops_reader()`, and wire `req.max_level` onto `LadderRequest`.

---

## `P1` — High-Impact Miswirings, Self-Inflicted Complexity & Silent Divergences

### F-06 (`P1` · Footshooting): TypeSwarm Combinators Have 0/15 Adoption, `RunBudget` Leaks Unspent Holds & Charges Skipped Steps, and `Trigger` Runs Mutate Shared Enforcers
- **Anchors:**
  - [typeswarm.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/typeswarm.ts#L65-L72), [L98-L99](file:///Users/ember/sig/sig-v2/packages/sdk/src/typeswarm.ts#L98-L99), [L251-L370](file:///Users/ember/sig/sig-v2/packages/sdk/src/typeswarm.ts#L251-L370), & [L483-L501](file:///Users/ember/sig/sig-v2/packages/sdk/src/typeswarm.ts#L483-L501)
  - [swarm_manifest.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/swarm_manifest.rs#L213-L364) (`ManifestExtractorVm`)
  - [host_dispatch.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime/host_dispatch.rs#L92-L110) (`__bindSwarmManifest`)
  - [proving-reviewer.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/stdlib/proving-reviewer.ts#L490-L520) & [tdag-subgoal-contraction.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/programs/tdag-subgoal-contraction.ts#L1-L60)
- **What happens:**
  1. **0% combinator adoption:** Across all 15 built-in `.ts` programs (`programs/*.ts` + `stdlib/*.ts`), **not a single one** uses `Swarm.pipe`, `Swarm.all`, `Swarm.map`, `Swarm.branch`, `Swarm.loop`, `Swarm.turn`, `Swarm.race`, `Swarm.sendback`, `WorktreeHandle`, or `SessionHandle`. Every workflow using `Swarm` escapes into `Swarm.script` (and `tdag-subgoal-contraction.ts` abandons `Swarm` altogether because `i*`/`r*` wildcards cannot express `tdag-fork-${node.id}`). Authors must hand-maintain every imperative step string twice — once in `steps: [{ pattern, verb, budget, slotBounds }]` and again in `ctx.<verb>(...)` — where any typo explodes only when that branch executes at runtime.
  2. **`RunBudget` never settles actual spend ([typeswarm.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/typeswarm.ts#L65-L72), [L348-L359](file:///Users/ember/sig/sig-v2/packages/sdk/src/typeswarm.ts#L348-L359)):** Unlike Rust's `StepBudget` ([budget.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime/budget.rs#L215-L225)), JS `RunBudget.take(requested)` permanently subtracts the *requested max reservation* and never refunds `requested - resp.spentNd`! Even worse, in `dispatchStepNode` ([line 98-99](file:///Users/ember/sig/sig-v2/packages/sdk/src/typeswarm.ts#L98-L99)), `budget.take(node.budget)` runs **before** `if (node.when && !node.when(input))` — deducting full budget for skipped steps! Consequently, every `Swarm.script` author is forced to inflate `swarm.budget` to the static worst-case sum of all retries/rounds rather than expressing a true dynamic spend cap.
  3. **5x redundant manifest computation + dual JS/Rust enforcers:** Defining and running a `Swarm.script` runs `worstCase` in `Swarm.define`, runs `worstCase` + pure-JS SHA-256 `skeletonHash` again if `swarmMeta` is exported, boots a second throwaway QuickJS VM (`ManifestExtractorVm`) in Rust to evaluate the module and extract the manifest, then inside `Swarm.run` deep-clones & freezes the entire AST, runs `analyzeSwarm` + `extractManifest` + SHA-256 *again*, IPCs `__bindSwarmManifest` back to Rust (`SwarmManifestEnforcer`), and wraps all 79 verbs in JS closures that re-run linear `manifestSteps.findIndex` checks already enforced by Rust's `SwarmManifestEnforcer::authorize_step`!
  4. **`TriggerCtx` permanent mutation leak ([proving-reviewer.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/stdlib/proving-reviewer.ts#L490-L520)):** `proving-reviewer`'s `onEvent` calls `swarm.run(ctx, ...)` mid-trigger. `__bindSwarmManifest` ([host_dispatch.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime/host_dispatch.rs#L92-L110)) permanently installs `swarm_enforcer` on the outer `ctx` and clamps `ledger.limit` for the rest of `onEvent` — forcing line 519 *outside* `swarm.run` to call `ctx.saveSession("proving-reviewer/save-done", ...)` with the swarm's prefix and declare a dummy `save-done` pattern inside `swarm` just so post-swarm cleanup doesn't crash!

---

### F-07 (`P1` · Footshooting): `PROGRAM_BYTECODE_CACHE` Permanently Leaks Heap Memory and Stops Caching After 512 Compiles
- **Anchor:** [quickjs_bridge.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/runtime/quickjs_bridge.rs#L14-L66)
- **What happens:**
  ```rust
  const PROGRAM_BYTECODE_CACHE_CAP: usize = 512;
  // ...
  if map.len() >= PROGRAM_BYTECODE_CACHE_CAP {
      return None;
  }
  let leaked: &'static [u8] = Box::leak(bytes.into_boxed_slice());
  ```
  To satisfy `rquickjs::loader::bundle::Bundle`'s `&'static [(&'static str, &'static [u8])]` type parameter, every compiled program/view/policy bytecode buffer (each bundling ~90 KB of `@sig/typeswarm` crypto + runtime + runner!) is permanently leaked via `Box::leak`. Once 512 distinct `source_blake3` hashes have been compiled over `sigd`'s uptime (easily reached via live view editing or custom program development), **the cache never evicts** — `cached_module_bytecode` returns `None` forever, forcing every subsequent 50ms `code-policy.ts` / moldable view evaluation to re-parse ~2,500 lines of JS from source inside QuickJS!
- **Fix:** Implement a custom `rquickjs::loader::Loader` backed by an `Arc<[u8]>` LRU cache instead of `rquickjs::loader::bundle::Bundle` + `Box::leak`.

---

### F-08 (`P1` · Underengineering): Brittle `diff_extract` Gaming Signals & Silent `.ok()` Swallowing in `policy_runner.rs`
- **Anchors:**
  - [diff_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/diff_extract.rs#L219-L224), [L255-L275](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/diff_extract.rs#L255-L275), [L298-L317](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/diff_extract.rs#L298-L317), & [L418-L425](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/diff_extract.rs#L418-L425)
  - [policy_runner.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/policy_runner.rs#L264-L357)
  - [merge-check-selector.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/stdlib/merge-check-selector.ts#L144-L165)
- **What happens:**
  1. **`/* swallow */` bypasses empty-catch detection ([diff_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/diff_extract.rs#L422)):** Empty TS `catch {}` detection checks `!self.0[s..e].contains("allow")` on raw source bytes instead of matching `sig-allow-empty-catch`. Any comment containing `"allow"` as a substring — including `catch { /* swallow */ }` or `catch { /* disallowed */ }` — silently suppresses `SIG-DIFF-EMPTY-CATCH`!
  2. **Whole-file assertion count subtraction ([diff_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/diff_extract.rs#L219)):** `removed_assertions = base_signals.assertions.saturating_sub(head_signals.assertions)` compares whole-file totals per file:
     - Refactoring 5 repetitive `assert_eq!` lines into a parameterized loop triggers `GAMING_SIGNAL` and blocks `builder-reviewer-loop`, `scout-fanout-arbiter`, `cofounder-pilot`, and `workspace-sprint`.
     - Moving a test module to `tests.rs` counts every assertion in the original file as "removed" (`head` count = 0) without crediting the new file!
     - Deleting a real assertion while adding `assert!(true)` elsewhere in the same file yields `removed_assertions == 0`.
  3. **Rust `let _ =` false positives ([diff_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/diff_extract.rs#L298-L317)):** Any `let _ = foo(...)` in non-test Rust (e.g. `let _ = writeln!(buf, ...)`, `let _ = tx.send(...)`, `let _ = span.enter()`) increments `discarded_results` (`SIG-DIFF-DISCARDED-RESULT`) with no type awareness.
  4. **Python/Go blind spot + second conflicting grep in `merge-check-selector.ts`:** `diff_extract.rs:255-275` returns default zero signals for `.py`, `.go`, `.sql`, etc. Meanwhile [merge-check-selector.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/stdlib/merge-check-selector.ts#L144-L165) implements its own naive regex `countTestSignals` over raw diff lines where any `// TODO:` comment increments `skips` (escalating merge verification to full suite!) and `describe(` increments `cases`.
  5. **Duplicate evaluation + silent `.ok()` in `policy_runner.rs` ([lines 264-357](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/policy_runner.rs#L264-L357)):** `structural_diff_report` computes the entire `DiffPolicyReport` natively in Rust, then *also* compiles and executes `.sig/programs/code-policy.ts`'s `evaluateDiffPolicy` in QuickJS on the same JSON, ignores custom `by_file` overrides via `.or_insert(v)` (`line 352`), and **swallows TypeScript compile or runtime errors via `.ok()`** (`lines 336-343`) so a broken custom `.sig/programs/code-policy.ts` silently falls back to hardcoded Rust defaults instead of failing closed!

---

### F-09 (`P1` · Miswiring): Built-In View & Stdlib Defects (`globMatch`, `silentMs`, `"—"` Action Target, `has_sealed_key` Split-Brain)
- **Anchors:**
  - [hotspot-and-claim-radar.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/views/hotspot-and-claim-radar.ts#L18-L36) & [L139-L170](file:///Users/ember/sig/sig-v2/crates/sig-programs/views/hotspot-and-claim-radar.ts#L139-L170)
  - [scope-drift-audit.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/views/scope-drift-audit.ts#L22-L29)
  - [open-dead-ends-and-blockers.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/views/open-dead-ends-and-blockers.ts#L76-L80) & [spend-and-velocity-pulse.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/views/spend-and-velocity-pulse.ts#L64-L68)
  - [decision-and-spend-ledger.ts](file:///Users/ember/sig/sig-v2/crates/sig-programs/views/decision-and-spend-ledger.ts#L72) & [L183](file:///Users/ember/sig/sig-v2/crates/sig-programs/views/decision-and-spend-ledger.ts#L183)
  - `discoverConfiguredProviders` across 7 workflows & `resolveRepoCheckArgv` across 4 workflows
- **What happens:**
  1. **Brace globs broken in views:** `globMatch` in both `hotspot-and-claim-radar.ts:18` and `scope-drift-audit.ts:22` escapes `{` and `}` (`replace(/([.+^${}()|[\]\\])/g, "\\$1")`), turning valid Rust/CLI scope globs like `crates/{sig-cli,sig-analyze}/**` into literal `{` matches — falsely flagging every brace-scoped run as `OUT_OF_CONE`!
  2. **Broken `silentMs` math hides stalled runs:** `open-dead-ends-and-blockers.ts:78` and `spend-and-velocity-pulse.ts:66` compute `silentMs = r.startedAtMs + r.durationMs - r.heartbeatAtMs`. On live `sigd` ([mirrors/snapshots.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/mirrors/snapshots.rs#L172)), active runs with `finished_at_ms == None` have `durationMs: 0` (unlike SDK `archive-views.ts:114` which uses `(r.finished_at_ms ?? atMs) - r.started_at_ms` — another live-vs-archive divergence!). Thus `r.startedAtMs + 0 - r.heartbeatAtMs <= 0`, so **stalled active runs never appear in `open-dead-ends-and-blockers` or `spend-and-velocity-pulse` on live `sigd`**!
  3. **Wildcard action wired to `"—"`:** `decision-and-spend-ledger.ts:72,183` and `hotspot-and-claim-radar.ts:140,168` populate `targetRunId: ... ?? "—"` / `leadRunId: lead ?? "—"` and bind row actions `{ kind: "steer_run", runIdField: "targetRunId" }`, dispatching steers to literal run ID `"—"` (`404`).
  4. **7x copy-pasted stdlib utilities with semantic drift:** Because `.sig/` workflows cannot import a shared `@sig/stdlib` helper module, `discoverConfiguredProviders` is copy-pasted 7 times: 5 workflows (`builder-reviewer-loop`, `scout-fanout-arbiter`, `blinded-audition`, `proving-reviewer`, `workspace-sprint`) treat missing `has_sealed_key` as **`true`**, while 2 (`cofounder-pilot:203`, `oracle-plan-critique:72`) treat missing `has_sealed_key` as **`false`**. Similarly, `resolveRepoCheckArgv` (copy-pasted 4 times) falls back to `["sh", "scripts/test.sh"]` whenever `repo.test_cmd` is unset — failing with exit `127` on every repo that doesn't have a `scripts/test.sh` file!

---

### F-10 (`P1` · Miswiring): `sig-cli` Git Auth Split-Brain, Untracked-File Loss in `sig submit -a`, and Broken `sig wrap --pty` Stdin
- **Anchors:**
  - [wrap.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs#L93-L105) (`git_with_bearer`), [git_sync.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/worker/git_sync.rs#L52), [init_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/init_cmd.rs#L180), [checkout_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/checkout_cmd.rs#L497), [export_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/export_cmd.rs#L268-L275)
  - [checkout_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/checkout_cmd.rs#L932), [L1430](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/checkout_cmd.rs#L1430), & [L1515-L1531](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/checkout_cmd.rs#L1515-L1531)
  - [wrap/pty.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap/pty.rs#L352-L355) vs [wrap.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs#L168)
- **What happens:**
  1. **Three inconsistent Git HTTP auth wrappers:** `wrap::git_with_bearer` ([wrap.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs#L93-L105)) is misnamed — it actually sends `Authorization: Basic base64("git:<token>")`. `worker/git_sync.rs:52` writes `Basic` into repo gitconfig, while `init_cmd.rs:180`, `checkout_cmd.rs:497`, and `export_cmd.rs:350` send `Authorization: Bearer <token>` (and `export_cmd.rs:268` doesn't even strip inherited `GIT_DIR`/`GIT_WORK_TREE` env vars!).
  2. **Broken `git fetch sig` remediation ([checkout_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/checkout_cmd.rs#L932), [L1430](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/checkout_cmd.rs#L1430)):** `sig checkout` configures `remote.sig` with **no credential helper**. Then when `sig submit` hits a non-fast-forward conflict, line 1430 instructs the user: `fetch and rebase onto 'git fetch sig <ref>'` — which immediately fails with `401 Unauthorized`!
  3. **`sig submit -a -m "..."` silently drops newly created files ([checkout_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/checkout_cmd.rs#L1515-L1531)):** Runs `git commit -a -m <msg>`, which stages tracked modifications only and silently leaves untracked new source files out of the submitted merge candidate without even a warning.
  4. **`sig wrap --pty` drops piped stdin on Unix ([wrap/pty.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap/pty.rs#L352-L355)):** `--pty` explicitly documents: *"Allocate a pseudo-terminal even when stdin/stdout is piped."* Yet `run_pty` checks `if !stdin_is_tty { drop(pty_writer); None }` — immediately closing the PTY writer and discarding all piped stdin!

---

### F-11 (`P1` · Miswiring / Security): SDK `/live` WebSocket Leaks Bearer Token in Query String & Archive `codeMirror` Truncates at 48 Files
- **Anchors:**
  - [live-layer.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/effect/live-layer.ts#L152) vs [live-layer.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/effect/live-layer.ts#L210)
  - [archive-views.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/archive-views.ts#L69) vs [snapshots.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/mirrors/snapshots.rs#L22)
- **What happens:**
  1. **Bearer token in WebSocket URL query string ([live-layer.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/effect/live-layer.ts#L152)):** `subscribeRunOutput` (`line 210`) properly passes credentials via `Sec-WebSocket-Protocol: ['sig.v1', 'sig.bearer.<token>']` so tokens stay out of URLs. Fifty-eight lines above it (`line 152`), the main workspace `/live` WebSocket appends `?after=${after}&token=${encodeURIComponent(token)}` directly into the request URL, leaking live workspace/capability tokens into reverse-proxy access logs, browser history/DevTools HARs, and error telemetry (`err.url`).
  2. **48-file cliff in offline/demo `codeMirror` ([archive-views.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/archive-views.ts#L69)):** Live `sigd` exposes up to `4,096` files in `mirrors.code.files`. `archivedCodeMirror` slices `paths.slice(0, 48 - files.length)` **across all repositories combined** — silently dropping 95%+ of repository files when evaluating `codeMirror:read` views in `.sigbundle` archives or the Demo Sandbox.

---

## `P2` — Duplicate Stacks, Performance Traps & Codegen Brittleness

### F-12 (`P2` · Footshooting): Redundant Crypto, Per-Instance Client Allocation Churn, Double Idempotency Caches & Prod `@babel/parser`
- **Anchors:**
  - [ed25519.ts](file:///Users/ember/sig/sig-v2/packages/prover/src/ed25519.ts#L91-L101)
  - [client.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/client.ts#L203-L227), [queries.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/client/queries.ts#L53-L54), [repos-and-discussions.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/client/repos-and-discussions.ts#L69-L114), [administration.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/client/administration.ts#L23-L62)
  - [client/core.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/client/core.ts#L97) & [L279-L300](file:///Users/ember/sig/sig-v2/packages/sdk/src/client/core.ts#L279-L300) vs [live-layer.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/effect/live-layer.ts#L80) & [L116-L131](file:///Users/ember/sig/sig-v2/packages/sdk/src/effect/live-layer.ts#L116-L131)
  - [package.json](file:///Users/ember/sig/sig-v2/packages/sdk/package.json#L52-L58) & [demo-program-source.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/demo-program-source.ts#L5-L38)
- **What happens:**
  1. **Double Ed25519 verification ([ed25519.ts](file:///Users/ember/sig/sig-v2/packages/prover/src/ed25519.ts#L91-L101)):** Calls `ed25519.verify(sigBytes, message, pubkeyBytes, { zip215: false })` (RFC 8032 strict verification in `@noble/curves`), **and then manually recomputes SHA-512 + `BASE.multiplyUnsafe(S)` + `R.add(A.multiplyUnsafe(k))` a second time**, doubling verification cost on every receipt during bundle replay. Also exports a dead `'webcrypto-ed25519'` union tag that no code path ever returns.
  2. **Heavy `SigWorkspaceClient` instantiation & method-call allocations:** Constructing `SigWorkspaceClient` allocates 6 helper group instances in a `WeakMap`, synthesizes `this.eff` closures, and calls `Object.defineProperty(this, name, { value: method.bind(this) })` ~100+ times per client instance (`client.ts:203-227`). Worse, methods inside `QueryMethods`, `RepoAndDiscussionMethods`, and `AdministrationMethods` allocate fresh `new OperationMethods(this.kernel)` / `new OperationReads(this.kernel)` / `new QueryMethods(this.kernel)` **on every single call**!
  3. **Double idempotency hashing & caching:** Both `ClientKernel.dispatch` (`client/core.ts:279-300`) and `makeLiveBackendService.dispatchCommand` (`live-layer.ts:116-131`) independently compute BLAKE3 `commandRequestDigest(request)` and maintain separate 2,048-entry FIFO Maps (`localIdempotencyCache` and `idempotencyCache`), plus both run `applyEvent` / `replica.accept` on `ack.event`.
  4. **`@babel/parser` (~500 KB) in production `dependencies`:** Shipped to all SDK consumers solely for 38 lines in `demo-program-source.ts` (`declaredProgramKinds` when saving a program in Demo Sandbox).

---

### F-13 (`P2` · Footshooting): 19 Stale `.d.ts` Twins Tracked in `packages/sdk/src/` & Tab-Comment IIFE Slicing in Codegen
- **Anchors:**
  - `packages/sdk/src/**/*.d.ts` (19 git-tracked `.d.ts` files alongside `.ts` sources: `typeswarm.d.ts`, `typeswarm-ast.d.ts`, `typeswarm-host.d.ts`, `blake3.d.ts`, `types/*.d.ts`, etc.)
  - [program-runtime.mjs](file:///Users/ember/sig/sig-v2/packages/sdk/scripts/program-runtime.mjs#L127-L136)
  - [program-env.mjs](file:///Users/ember/sig/sig-v2/packages/sdk/scripts/program-env.mjs#L75-L123)
- **What happens:**
  1. **19 tracked `.d.ts` build outputs inside `packages/sdk/src/`:** Left over from an un-isolated `tsc` invocation and committed to git. Because TypeScript's `"include": ["src/**/*.ts"]` and bundler `.js` resolution inspect `.d.ts` siblings, stale `.d.ts` files in `src/` risk shadowing live `.ts` edits in editors and sub-builds.
  2. **Slicing a generated IIFE in half to dodge a LOC lint ([program-runtime.mjs](file:///Users/ember/sig/sig-v2/packages/sdk/scripts/program-runtime.mjs#L127-L136)):** `program-runtime.mjs` bundles `src/typeswarm.ts` with Rolldown, searches for the literal tab-indented Rollup banner `'\t// src/typeswarm.ts\n'`, slices the single IIFE string into two syntactically incomplete halves (`typeswarm_runtime.js` + `typeswarm_runner.js`), and then [typeswarm_module.rs](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/compiler/typeswarm_module.rs#L14-L16) `format!`s them right back together at runtime! Any Rolldown upgrade that alters banner formatting breaks the build.
  3. **Regex-scraping Rust source in `program-env.mjs` ([lines 75-123](file:///Users/ember/sig/sig-v2/packages/sdk/scripts/program-env.mjs#L75-L123)):** Scrapes `scrubber.rs`, `stdlib.rs`, and `view_spec/builtin.rs` with brittle multiline regexes (`const PREFIX_RULES: [PrefixRule; (\d+)]`, `.split('pub const BUILTIN_VIEWS:')[1]?.split('];')[0]`) that break on innocuous `rustfmt` reflows.

---

### F-14 (`P2` · Underengineering): Seven Competing Source Parsers & Half-Wired Analyzer Facts
- **Anchors:**
  - `crates/sig-analyze/src/`: `rust_lex.rs`, `facts/rust_extract.rs`, `facts/ts_extract.rs` (`oxc`), `semantic_cone/visitor.rs` (`syn` + `tree-sitter`), `live_probe/resolution.rs` (`syn` + `tree-sitter` + `oxc`), `repo_map_and_scip.rs` (`tree-sitter`) + `packages/sdk/src/live-image-eval.ts` (regex/char-scanner)
  - [live_probe.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/live_probe.rs#L179-L205) & [resolution.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/live_probe/resolution.rs#L716)
  - [facts.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts.rs#L567), [routes_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/routes_extract.rs#L728-L780), [rust_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/rust_extract.rs#L183-L187), & [text_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/text_extract.rs#L9)
- **What happens:**
  1. **7 separate language parsers + 3x per-file TS re-parse:** `sig-analyze` alone maintains 6 distinct lexing/AST stacks, and `live_probe::Image::new` parses every `.ts`/`.tsx` file in the repository **three times** (`oxc_parser` for exported bindings → `tree-sitter-typescript` for definitions/calls → `oxc_parser` *again* inside `import_sites`). Meanwhile `packages/sdk/src/live-image-eval.ts` maintains a 7th hand-rolled regex parser for Rust/TS/Python.
  2. **Half-wired / hardcoded analyzer fields:**
     - `SemanticGraphSummary.sql_functions_evaluated` is hardcoded to `0` ([facts.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts.rs#L567)).
     - `RouteSurfaceFacts.uncalled_client_methods` ([routes_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/routes_extract.rs#L728-L780)) is computed on every full-workspace pass and never read by `.sig/programs/code-policy.ts` or any caller.
     - `unconsumed_exports` ([rust_extract.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/facts/rust_extract.rs#L183-L187)) checks whether a symbol's bare identifier appears *anywhere* in a flat token set of `sigd` + `sig-cli` — so any exported function named `run`, `parse`, `new`, `verify`, or `default` is permanently blind to dead-export detection.
     - `text_extract.rs:9` (`SIG-HYG-002` local-path leak check) only scans macOS `/Users/` and completely misses Linux `/home/<user>/` and Windows `C:\Users\<user>\`!

---

### F-15 (`P2` · Underengineering): `sig go` Double Full-Repo Walk, Expiring 30m Unrenewed Leases, 3,942-LOC Checkout/Pair Duplication & URL Interpolation
- **Anchors:**
  - [go.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/go.rs#L37), [L258](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/go.rs#L258), & [L341](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/go.rs#L341); [wrap.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs#L477-L560)
  - [checkout_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/checkout_cmd.rs) (2,604 LOC) & [pair_cmd.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/pair_cmd.rs) (1,338 LOC)
  - [pkce_auth.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/pkce_auth.rs#L339) & [main.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/main.rs#L150)
- **What happens:**
  1. **Double full-repo scan on every `sig go`:** `sig go` runs `infer_scope_globs_for_prompt` (full repo walk + symbol extraction via `sig_analyze::build_repo_map`) at line 258, and then runs `build_go_repo_map_excerpt` (a *second* full repo walk + `build_repo_map`) at line 341 synchronously before spawning the harness!
  2. **30-minute scope lease with zero renewal:** `DEFAULT_GO_CLAIM_TTL_MS = 30 * 60_000` (`go.rs:37`). `sig wrap`'s background heartbeat loop (`wrap.rs:477-560`) posts run progress heartbeats every 10s **but never renews the scope claim lease** — so 31 minutes into an interactive `sig go` session, the user's edit-cone claim silently expires while they are actively coding.
  3. **3,942 LOC of parallel checkout/worktree machinery:** `checkout_cmd.rs` (2,604 LOC) and `pair_cmd.rs` (1,338 LOC) duplicate local git plumbing, marker files, and worktree lifecycle.
  4. **Unvalidated `target_ws` URL interpolation ([pkce_auth.rs](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/pkce_auth.rs#L339)):** `format!("{base}/v1/w/{target_ws}/signing-key")` interpolates `--workspace` without `encode_segment` (unlike `api.rs:64`). Also `sig mcp mcp-config` (`main.rs:150`) stutters its own subcommand name, and `sig init` / `sig checkout` / `sig submit` unconditionally dump raw JSON blobs to stdout after printing human summaries to stderr even on interactive TTYs without `--json`.

---

## `P3` & Lack of Imagination — DX / AX Taste Critique & Simplification Blueprint

Stepping back from individual bugs, where are we making humans and agent harnesses work for the tool instead of making the tool feel weightless?

### 1. Replace `Swarm.script` Double-Entry Bookkeeping with Zero-Ceremony Replay & Rust TCB Ceilings
Right now, writing a `.sig/` workflow feels like filling out tax forms in duplicate:
- Authors write ordinary TypeScript `async function(ctx, input)` logic, then have to manually maintain a shadow `steps: [{ pattern: "round/r*/review", verb: "spawnAgent", budget: ..., slotBounds: [maxRounds] }]` array using a crippled `i*`/`r*` mini-glob that breaks as soon as step keys carry semantic IDs (`tdag-fork-${node.id}`).
- Meanwhile, ~600 LOC of declarative combinators (`Swarm.pipe`, `Swarm.sendback`, `Swarm.race`, `WorktreeHandle`, `SessionHandle`) sit at **0/15** adoption in our own codebase while being bundled (~90 KB) into every QuickJS program.
- **High-taste move:**
  - Move budget ceiling (`export const budget = usd(8)`), side-effect ceiling (`export const ceiling = "external_reversible"`), and concurrency cap (`export const maxParallel = 4`) to simple top-level module exports enforced **once** in Rust's TCB (`StepBudget` + `EffectClass`), which already tracks actual vs reserved nanodollars accurately!
  - Let `StepJournal` record the dynamic step DAG naturally from `ctx.*` calls (auto-generating deterministic hierarchical keys via an optional `ctx.scope("round-1", async (ctx) => ...)` helper so authors don't even have to pass manual `stepKey` strings on every single `ctx.repoFile` / `ctx.postMessage` read!).
  - Delete `ManifestExtractorVm`, delete the 3-chunk Rolldown IIFE splitter (`program-runtime.mjs`), and either dogfood 2–3 genuinely ergonomic helpers (`runBuilderReviewerRound`, `discoverProviders`, `inferRepoCheckCmd`) in a real importable `@sig/stdlib` module (replacing 7x copy-pasted boilerplate across workflows) or delete the dead combinator tree.

### 2. Make the Local `sig` Loop Disappear Into Natural `git` + Terminal Muscle Memory
Today a developer faces a confusing split between `sig init`, `sig go`, `sig wrap`, `sig checkout`, `sig pair`, `sig submit`, and a half-configured `remote.sig` where `git fetch sig` 401s and `sig submit -a` drops new files:
- **High-taste move:**
  - Install a zero-config **`git credential-sig`** helper (`git config --local credential.<url>.helper "!sig git-credential"`) during `sig init` / `sig checkout` so native `git fetch sig`, `git pull`, and `git push sig HEAD:refs/heads/sig/<lane>` just work with standard Git muscle memory (and unify all 3 Rust git HTTP helpers onto one sanitized `SigGitTransport`).
  - Collapse `checkout_cmd.rs` + `pair_cmd.rs` + `go/repo.rs` onto one ~800-LOC worktree/checkout engine; auto-renew active scope claims inside `sig wrap`'s 10s heartbeat loop; warn or stage in-scope untracked files during `sig submit`; and output crisp human tables/status on TTY stdout while reserving JSON strictly for `--json` or non-TTY pipes.
  - Add **`sig dev`** for `.sig/` programs and views: watch `.sig/programs/*.ts` and `.sig/views/*.ts` locally, typecheck + evaluate against a live workspace or local `.sigbundle` snapshot in <30ms, and render Moldable View tables/charts live in the terminal or browser without round-tripping `PUT /views/{slug}`.

### 3. One Content-Addressed Symbol & Diff Graph Instead of 7 Competing Parsers
- Key per-file AST/symbol/test-signal extraction by **Git blob OID** (`40`/`64`-hex) in a shared cache inside `sig-analyze` using **one** Rust parser (`syn`) and **one** TS/JS parser (`oxc_parser`), plus `tree-sitter-python`/`go` for polyglot repos.
- Make `diff_extract` hunk-aware (matching removed assertions against added assertions/test helpers across renamed/split files in the *diff*, not subtracting per-file counts), fix `SIG-NOTWIN-001` to cover `fn`/`function`/`const`, and retire `CoexistWithForwardingAdapter` so our own tools never generate `_v1`/`_legacy` shims.

### 4. Collapse the SDK's Four Client Surfaces & Codegen Rube Goldberg
- Replace `SigWorkspaceClient`'s ~100 per-instance `Object.defineProperty` closures and per-call `new OperationMethods(this.kernel)` allocations with prototype methods backed directly by `operationRoutes` + a single idempotency cache in `SigBackendService`.
- Move `/live` WebSocket auth to `Sec-WebSocket-Protocol` (matching `subscribeRunOutput`), delete the 19 stale `.d.ts` files in `packages/sdk/src/` (and add `src/**/*.d.ts` to `.gitignore` / hygiene gate), drop `@babel/parser` from runtime `dependencies`, and replace regex-scraping of `.rs` files in `program-env.mjs` with a single `cargo run -p sig-programs --bin emit-sdk-metadata` JSON dump.
