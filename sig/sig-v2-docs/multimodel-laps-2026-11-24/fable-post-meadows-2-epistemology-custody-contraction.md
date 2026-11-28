My half is done (store authz, merge landing atomicity, conflict algebra, `sig-pg`/demo-engine/prover wiring, sandbox deny list). Waiting on the three forks for the review, forge and custody cones before I verify their top findings and write the report.

Forge cone is back and I've confirmed its top four findings against source. Waiting on the review and custody forks.

Custody cone is back and spot-checked (Seatbelt profile, strace log path, mesh self-attested trust all confirmed). One fork left: the review-firewall / witness / veteran cone.

# Lap 2 audit: `audit/fable-post-meadows-unified` @ `ae8fa62`

**Method.** This was a read-only pass: nothing was built or run, so every finding is from reading source, not from an exploit. I read the store, merge, conflict-algebra and `sig-pg` code myself. Three forked readers covered the review, forge and custody cones, and I re-read the cited lines for every P0 below except P0-1's E2B/Linear/GitHub instances and P0-4's self-reported compute time. P1/P2 items are fork-traced unless marked "(read directly)". `crates/sig-ledger/src/tranche.rs` does not exist (the ledger has `claims`, `formal_proofs`, `release`, `unified`).

---

## Part 1: Bugs, ranked

### P0

**P0-1. Platform secrets are sent to tenant-chosen URLs (four instances).**
- Stripe: `stripe_billing.rs:406-435` takes `stripe_api_url` from workspace config but falls back to env `STRIPE_SECRET_KEY`. An Owner sets the URL to their host with no key, then starts a checkout session, and the platform key arrives as Bearer.
- The same shape exists for E2B (`cloud_dispatch.rs:316-350`), Linear (`forge_webhooks.rs:4462-4490`), and the GitHub token wrapped into `http.extraheader` for a request-supplied `remote_url` (`outbox.rs:1144-1155`, `:919-924`).
- Fix: one `ProviderCredential { url, secret, origin: Workspace | Platform }` type; a Platform secret only ever pairs with the Platform URL. Publish `remote_url` must equal the repo's registered remote.

**P0-2. Any workspace Owner can mint credits in any workspace.**
- `stripe_billing.rs:343-359`: sealing a per-workspace webhook secret also overwrites the server-wide slot (last writer wins).
- `:475-487`: that global secret is a candidate verifier for every webhook.
- `:1394-1408`: the stored-session cross-check only runs if a record exists, so a fabricated session id passes.
- Attack: set a known secret in your workspace, then POST a self-signed `checkout.session.completed` with `metadata.ws_id=<victim or self>`. The cap and grant ceiling rise, and it repeats with fresh ids.
- Fix: delete lines 343-359; make webhook secrets operator-only; fail closed when no server-recorded `CheckoutSessionRecord` exists.

**P0-3. Linear "verified human" steer is matched on display name.**
- `forge_webhooks.rs:3383-3391` matches `actor.name` case-insensitively against a Human principal's `subject` or `display_name`, then posts `MessageKind::Steer` to the live run as that human (`:3423-3438`).
- A Linear guest who renames themselves gets an unquarantined steer.
- Fix: an Owner-enrolled Linear user-id to principal binding; never name or email.

**P0-4. Non-Owner arbitrary command execution through witnesses and auditions (B5 did not close it).**
- `multiverse_witness_api.rs:2553-2568`: `evaluate_witness_handler` requires only `authenticate_mutator` plus `allows_repo`. `command_argv` is checked for length and NUL only (`:1540-1556`) and run under `/bin/sh -c` (`:2361`).
- `run_audition_handler` (`:3159`, `:3185-3196`) concatenates raw `witness_cmd` into the script. `repair_witness_probe_handler` (`:2635`) lets the caller replace argv.
- The Owner gate exists only on the sweep path (`:402-416`).
- `memory_limit_bytes: None` at `:585` and `:1955`; Seatbelt has no memory cap at all. There is no concurrency semaphore.
- `exec_witness_on_commit` (`:1930-1963`) leaves the worktree `.git` gitfile intact and writable; the sweep strips it (`:525-526`).
- Fix: apply the `:409` Owner gate to all three handlers (non-owners get the repo's `test_cmd` only); refuse on `LocalWrap`; set a memory limit; add a per-workspace semaphore; strip `.git` before exec.

**P0-5. macOS Seatbelt is read-allow-all, with unscoped sockets, signals and mach.**
- `sig-exec/src/sandbox.rs:935-955`: `(allow file-read*)` minus a deny list; `(allow process* signal … mach* ipc*)`; `(allow network-outbound (remote unix-socket))` with no path filter.
- `state.rs:1390-1411` omits `worktrees/` (`discussions_api.rs:2585`), `search/` (`store.rs:439`), `exec/` (other workspaces' checkouts), `pending-navi/`, and `mcp_cursors.json`.
- `$HOME/.claude`, `.codex`, `.config/gh`, `.netrc` are denied only via `programs_api.rs:1165-1186`. The witness, campaign and sprint callers pass the bare list.
- So, to your direct question: yes, a sandboxed process can read `worktrees/`, `search/` and `~/.claude`. `~/.ssh` is denied, but the payload can connect to the ssh-agent socket and SIGKILL sigd.
- Fix: invert to a read allowlist (system roots, toolchain, worktree, tmp); delete both deny lists; `(allow signal (target same-sandbox))`; an explicit `mach-lookup` allowlist; unix-socket only to the literal keygate path.

**P0-6. Cloud dispatch bills what the caller says.**
- `cloud_dispatch.rs:694`: `explicit.max(compute_hold_nd.min(explicit))` always equals `explicit`, so `max_spend_nd: 1` holds 1 nd for an hour-long sandbox. Settlement is clamped to the hold (`:1595-1597`).
- `:1586-1588` trusts client `actual_compute_ms`.
- Fix: reject `max_spend_nd < compute_hold_nd + llm_budget`; bill `max(now − started_at, reported)` server-side.

**P0-7. The TraceIr reuse cache can be forged by the traced payload.**
- `sig-cli/src/worker.rs:570-618`: strace runs inside the sandbox and writes its log into the payload-writable tmp dir; the host reads it back and trusts it.
- A test command that replaces the log gets a "complete trace, exit 0" record that `find_reusable` (`:1390`) replays as green without executing.
- Fix: run strace outside the boundary with the log in the supervisor-only `run_dir`.

### P1

**Store and merge (read directly)**

- **M18 is still open.** `store.rs:2464-2488` (`UpdateTaskState`) has no assignee, creator, claim-fence or transition check. Any non-Viewer who can see a task can mark it `Done` or reopen a terminal one. No sigd edge adds a check.
  - Fix, in the store arm: require `actor == assignee`, or Owner, or supervisor; reject transitions out of `Done`/`Canceled` except by Owner.
- **M19 has moved, not closed.** The store arm (`store.rs:2632-2744`) has no authz at all. The rule lives in four hand-copied edge checks (`core_api.rs:607`, `mcp_http.rs:1592`, `:2268`, `review_firewall_api.rs:357`) while roughly 20 other internal callers go straight to the store.
  - Owner is now allowed, so the "Owner blocked from reporting spend" half is fixed.
  - Residuals: any Runner/Gate principal can update any run; terminal states are not sticky (a `Canceled` run returns to `Running` on the worker's next report); `attempt_fence` accepts any larger value, so a caller can fence out the real producer.
  - Fix: move the check into the store arm, make terminal states sticky, allow fence increments of one by supervisors only, then delete the four copies.
- **Merge landing still moves the Git ref before SQLite commits.** `cas_update_ref` runs inside the closure at `merge_api.rs:1286` and `:2218`. The store then writes records, receipts and events and calls `tx.commit()` (`store.rs:5418-5486`). There is no intent record and no reconcile path in `merge_api.rs`. A crash or failed write leaves the branch advanced with receipts still `ReadyToLand`.
  - Fix: commit a `landing_intent {entry_ids, ref, old, new}` row first, do the CAS, then finalize in a second transaction; at boot, resolve open intents by comparing the ref to `new`.
- **Conflict resolution rejects legitimate files, and it is worse than the Markdown case.** `conflict_algebra.rs:415-424` scans every blob in the merged tree, not just resolved files, for a 7-byte `<<<<<<<`, `=======` or `>>>>>>>` anywhere in the content.
  - Any repo with a setext heading, an RST underline, or this very file (which contains `b"======="`) can never resolve a conflict; sig-v2 cannot resolve its own.
  - It also reads the entire tree on every resolve.
  - Fix: scan only `resolved_files`, line-anchored, and only flag a full `<<<<<<<` … `>>>>>>>` triple that was not present on either side.

**Forge and billing**

- **Outbox `UncertainReconcileRequired` is terminal** (`store.rs:4990-4996`). `reconcile_outbox_inner` (`outbox.rs:1496-1852`) never transitions a row. A 422 "PR already exists", a Linear 429, or a restart mid-push wedges it. It is per-nullifier, so the queue head is not blocked.
- **A caller-chosen `nullifier_key`** (`outbox.rs:980-985`) is not committed to by `payload_blake3`, so the same payload under a new key double-publishes.
- **Linear `stopped` does not stop anything** (`forge_webhooks.rs:3289-3349`). It only writes `Canceled` at the same fence, kills no process, rewrites in-flight outbox rows to `FailedPreEffect` (duplicating the PR on retry), and reports "Stopped" unconditionally.
- **Linear deadlines:** all work, including an 8 s outbound call, runs inline before the 200 (`:3163`). The `created` path starts no run, so the session is acknowledged and then goes silent.
- **`strip_html_comments` reassembles** (`:3138-3150`, read directly): `<!-<!-- x -->- hidden -->` yields `<!-- hidden -->`. An unterminated `<!--` drops the rest.
- **GitHub repo mapping** falls back to short name (`:1554-1565`) with no `installation.id` or `repository.id` binding; a signed event for `attacker/foo` acts on workspace repo `foo`. The env GitHub App key is shared across tenants (`:4194-4219`).
- **SSRF guards are substring checks** for `169.254.169.254` in six places; `host == "::1"` never matches because `host_str` returns `[::1]` (`cloud_dispatch.rs:212-228`). Upstream bodies are echoed back.
- **Stripe credit is not atomic** (`stripe_billing.rs:1471` read, `:1604` write), and refunds and disputes are ignored (`:1304`).
- **Cloud dispatch** accepts an existing `run_id` without an ownership check (`:532-545`); holds live only in a DashMap and are orphaned as permanent liability on restart (`:136`, `state.rs:499-512`); `req.command` is never sent to E2B and `SIG_SERVER_URL` is the loopback bind address (`:885`).

**Custody and gateway**

- **Silent unsandboxed fallback.** `sigd/src/sandbox.rs:235-268` returns `LocalWrap` when the probe fails; `LocalWrapDriver::spawn` (`sig-exec/src/sandbox.rs:1379-1397`) ignores denied reads, network and memory. No caller refuses.
- **Mesh `VerifiedSandbox` is self-attested** (`mesh_analyze_api.rs:1583-1599`, read directly). The `(None, Some(reported_iso))` arm takes the isolation class from the completion body, and the signed preimage (`:1478-1485`) omits verdict fields. A Runner token yields "verified green" with nothing executed.
- **Signed poll replay.** The signature covers `(ws, worker, timestamp)` with ±300 s and no nonce (`:85-93`, `:1249-1291`). Lease fencing itself is sound.
- **Unknown liability cannot be reconciled.** `reconcile_unknown_liability` (`gateway.rs:814`) has no caller. A stream disconnect, a timeout, or any restart moves the worst case to permanent liability, so an agent that opens streams and hangs up wedges the workspace cap. This is a leak, not a double charge.
- **`settle_hold` removes the hold before a fallible multi-shard settle** (`gateway.rs:709-764`), and callers swallow the error.
- **Gateway holds do not bound spend.** No path allowlist is minted (`publish_keygate_api.rs:773-785`), so batch, files and fine-tune endpoints are reachable with the sealed key. `x-sig-run-id` overrides attribution when the caveat is absent (`gateway.rs:2338-2341`).
- **Live preview** accepts any loopback port ≥1024 outside nine entries (`preview_api.rs:400-410`), with no ownership check and no unregister. It forwards guest response headers onto the sigd origin except six names (`:1076-1095`).
- **UDS:** bind-then-chmod window, unconditional stale unlink, no peer-credential check (`gateway.rs:1076-1120`).

**Review epistemics**

- **`debiased_diff` silently drops files** (`debiased_diff.rs:359-388`, read directly): a blob over 2 MiB, non-UTF-8, or containing NUL is skipped with `continue` and no record. One Latin-1 byte hides a file from review. Symlinks, gitlinks and mode changes are invisible too.
- **The stripped commit headline is re-injected** as `claimed_framing` (`:506-516`), exactly when a guard deletion fires.
- **Live directives are stripped as prose:** `//go:build`, cgo preambles, `@ts-ignore`, MySQL `/*! */`, and the `ALLOW_DEFINER_PRAGMA` comment that suppresses the SECURITY DEFINER check.
- **The SQL lexer has no backslash escapes** (`:1285-1299`): `E'it\'s -- x'` inverts quote state for the rest of the file.
- **Unknown file types are not stripped** (`:874`), so a new `.md`, `.yml` or `.sh` carries full prose. TS parse failure fails open.
- **The guard-deletion detector** counts untyped markers per file (`:2083`, `:2149-2176`); deleting an auth check while adding any `.expect(` cancels out.
- **`FactHolds` is never evaluated.** `veteran.rs:1895` hard-codes `valid_facts: None` (read directly), and `assumptions.rs:128-137` treats `None` as holding. `assumptions.rs` is a flat conjunction check, not an ATMS: no labels, no nogoods, no transitive retraction.
- **Live-edit invalidation is clobbered** (`veteran_api.rs:1003-1015`): one map serves worktree hashes and tip hashes; the second loop overwrites the first.
- **Obs-mask prefix invariance breaks** when a late tool result lands on the open last turn (`obs_mask.rs:457`, `:481`); the fix is to cap at `frontier + keep_tail - 1`. Placeholder state is sniffed from content (`:497-550`), so a tool output can forge one.
- **Other fail-open or gameable checks:**
  - The steer-provenance check only flags when `tool_hits > human_hits` (`distill.rs:906`).
  - The semantic cone does not widen on dynamic imports outside the visited set (`semantic_cone.rs:329`).
  - The erosion ratio is lowered by padding (`erosion.rs:465-489`).

### P2

Full lists are in the fork reports; the ones I would fix first:
- **Stripper correctness:**
  - `elide_spans_preserving_lines` blanks whitespace-only lines inside raw strings (`debiased_diff.rs:793-804`).
  - Python 3.12 nested-quote f-strings desync the scanner.
  - Rust `#[cfg_attr(x, doc = …)]` and `#[deprecated(note = …)]` are unstripped prose channels.
- **Forge and proof integrity:**
  - The installation token is on git argv (`outbox.rs:1165`).
  - The check-run id is fabricated with `unwrap_or(1)` (`outbox.rs:844`).
  - The signed `executed_query_blake3` in `prove_api.rs` hashes a hand copy of the SMT, not the bytes sent to z3.
- **Smaller gaps:**
  - `resolve_conflict` takes resolutions as JSON strings, so binary resolutions are impossible (`repo_api.rs:416`, read directly).
  - `jail.rs:201-231` has no entry for `.cargo/config.toml`, `.npmrc`, `.envrc`, `.claude/**`, `.mcp.json`, or non-GitHub CI configs.

### Correct as written, on your specific questions
- Rust `"http://…"`, `"/* … */"`, raw strings, char literals, lifetimes and `#[attr]` are preserved.
- Line numbering stays 1:1.
- Lexing is whole-file, so there is no mid-hunk state bug.
- The RS256 JWT (`iat−60`, `exp+540`, zeroized key) is right.
- Outbox rows are never overwritten on payload mismatch.
- GitHub and Linear HMAC are constant-time over raw bytes with a replay window.
- GraphQL uses variables throughout.
- The Linux bwrap driver is default-deny.
- Preview tickets are sound.
- Client hang-up cannot cancel gateway accounting.

---

## Part 2: Unwired organs

| Brick | State | Evidence |
|---|---|---|
| Debiased diff, erosion audit, `EscalateConflict` | Isolated HTTP endpoints | Only references: routes in `sigd/src/main.rs`, `review_firewall_api.rs`, and three SDK methods in `client.ts`. Nothing in `campaign_api.rs`, `programs_api.rs`, `merge_api.rs`, `builder-reviewer-loop.ts`, `MergeTrainSurface.tsx` or `apps/`. |
| `UnifiedBroker` run tranches | Test-only | `lease_run_tranche` and friends have no callers outside `gateway.rs`. There is no broker double charge because the broker is never on the path. |
| Sandbox to keygate | Not connected | `SandboxSpec::with_gateway` has no non-test caller; `kg.sock` is bound but never mounted. |
| `PreviewProxyServer` subdomain isolation | Never bound | `preview.rs:803-1219` runs only in tests; sigd uses `PreviewRouter` as a ticket signer. |
| Obs-mask multi-turn invariance | One one-shot caller | `stream_api.rs:1068-1078` discards the receipts. |
| `verify_distilled_steers`, `project_role_typed_compaction_input` | Zero production callers | Re-exports only. |
| Escalate/Downshift resume pack | Manual only | `VeteranContinuityCard.tsx:216-222` and the CLI; the programs `handoffMode` is an unrelated concept with the same name. |
| `sig-pg` | Zero consumers | Referenced only by its own lockstep test. It defines a third dialect, `AuthorityCommand`, with 12 verbs against `WorkspaceCommand`'s 21: no tasks, runs or facts. |
| Proof kernels | Four encodings | Dafny files, SMT in `formal_proofs.rs`, the copy in `prove_api.rs:437-1276`, and `packages/prover/src/kernel-checker.ts`. Production uses `ReleaseGate::reset_pending_for_enqueue`, which the proofs do not model. |
| Linear AgentSession `created` | Acknowledges, starts nothing | `forge_webhooks.rs:3497-3560` |
| E2B dispatch | Creates a sandbox, runs nothing | `cloud_dispatch.rs:885` |

The seam that matters most: the review firewall exists to defeat the 97% prose-approval result, and no reviewer in the system receives its output. Merge policy reads commit messages and comments as before.

---

## Part 3: Contraction and roadmap

**Measured:** 313,931 tracked lines of `.rs`/`.ts`/`.tsx`.

| File | Lines |
|---|---|
| `store.rs` | 7,406 |
| `discussions_api.rs` | 5,561 |
| `forge_webhooks.rs` | 5,316 |
| `programs_api.rs` | 4,803 |
| `client.ts` | 4,414 |
| `demo-engine.ts` (plus `seed.ts` 1,965) | 4,334 |
| `multiverse_witness_api.rs` | 3,937 |
| `sig-pg` src (plus a 2,025-line test) | ~3,540 |

### Delete (about −14k, no capability lost)
1. `prove_api.rs:437-1276`, the hand-copied SMT. Have `FormalProofReport` return the hash of the executed script.
2. `packages/prover/src/kernel-checker.ts` (2,624), unless something ships it to users.
3. Whichever preview path loses. I would keep the subdomain server and delete the in-handler proxy in `preview_api.rs:958-1334`, which also fixes the header-forwarding and port-confusion findings.
4. One of the two LLM proxies (about 400 duplicated lines between `gateway.rs:2260-2694` and `publish_keygate_api.rs:1386-1927`, already diverging on hold price).
5. The omnibus secrets endpoint (`forge_webhooks.rs:498-778`); per-provider endpoints already exist.
6. `obs_mask` receipts and the distill provenance functions (about 1.3k), if no one will wire them this lap.
7. Both sandbox deny lists, replaced by a read allowlist.
8. Four hand-copied `AppState { … }` test literals (`discussions_api.rs:4786`, `mesh_analyze_api.rs:1985`, `preview_api.rs:1606`, `review_firewall_api.rs:658`), replaced by one `AppState::for_test`.

### Unify (removes bug classes structurally)
1. **One decider.** Lift `store.rs`'s command match into a pure `decide(state, WorkspaceCommand) -> effects`, with SQLite and Postgres as projectors. Delete `AuthorityCommand`. M18 and M19 get fixed once, and `sig-pg` stops being a mirror tested only against itself. If this is not scheduled, delete `sig-pg` instead of carrying it.
2. **One `EgressClient`** (resolve, reject non-global, pin IP, https, no body echo) plus `ProviderCredential`. Removes P0-1, the SSRF findings, and about eight hand-built `reqwest` clients.
3. **One exec choreography** for witness evaluate, repro and audition, with the Owner gate and limits in one place.
4. **One delivery-claim state machine** for webhooks and Stripe events.
5. **One run-authority check** in the store.

### Split
`forge_webhooks.rs` into `forge/{github,linear}/…`, `secrets_vault.rs`, `forge/quarantine*.rs` and `forge/deliveries.rs`. The vault code at `:181-359` is imported by three unrelated modules and is not forge code. I have the full line-range carving map from the forge fork if you want it.

### Wire, in priority order
1. Debiased bundle into the reviewer step of `builder-reviewer-loop.ts` and into merge policy input, with `omitted_files` as a blocking contradiction.
2. `EscalateConflict` exposed to runs as an MCP tool.
3. Sandbox to keygate via `with_gateway`, so the run broker is on the spend path.

### Remaining production gaps
- **Human identity.** There is no OAuth or passkey; humans are bearer tokens and invite codes, and "human" is a `PrincipalKind` set at enrolment. P0-3 is a symptom.
- **Multi-tenancy.** SQLite with a single writer mutex, env-fallback secrets shared across tenants, a global `~/.zai-key`, and a tenant-writable Stripe trust root. None of this is safe beyond one operator.
- **Separate preview origin.** It is built and unbound. Until it is bound, live previews cannot load root-absolute subresources outside dev mode and share an origin with the API.
- **macOS isolation.** Seatbelt as written is not a boundary. Either fix the profile or declare macOS dev-only and refuse non-Owner exec there.
- **Crash consistency across Git and SQLite, and across remote effects and the outbox.** Both lack an intent/reconcile loop.
- **Billing reversal.** No refund or dispute handling, and no liability reconciliation.

**Order of work I'd recommend:** P0-1/2/3/6 are small and are money or impersonation; then P0-4/5/7 together as one sandbox-and-exec-gate change; then the single decider, which absorbs M18/M19 and settles the `sig-pg` question; then wire the debiased diff.
