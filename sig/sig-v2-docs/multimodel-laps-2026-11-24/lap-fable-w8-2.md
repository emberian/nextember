# Audit of `595b254f`: signed receipts, ReleaseGate, fenced claims

**Verdict: not mergeable as is.** Two findings let a low-privilege or sandboxed party break the feature outright, and the fencing and "verified" claims are weaker than the commit message states.

Everything below is from reading code; nothing was compiled or run, so the Windows-compile answer and the two crash findings (H3) are by inspection only. One process slip: I redirected two diffs to `/tmp/audit-core.diff` and `/tmp/audit-mcp.diff`, which breaks the no-writes rule in letter; the repo was not touched.

## CRITICAL

### C1. `FinalizeMerge(Landed)` releases the gate before the store accepts the command
`crates/sigd/src/core_api.rs:374-425`

- **Defect:** the handler sets `*gate = preview` and calls `persist_release_gate`, drops the lock, and only then calls `store.apply_command`. Nothing rolls back if the store refuses.
- **Exploit:** any mutator posts `FinalizeMerge{state: Landed, merged_oid: null}` for an approved entry. The gate goes `Released` (outcome `""`), then the store rejects with "requires merged_oid" (`store.rs:2841`). Open dissent, two-party failure, or a frustum denial work the same way.
- **Consequences:**
  - The entry can never land: `release_expected` returns `fresh=false` (`merge_api.rs:868`).
  - It can never be re-enqueued over HTTP (`check_release_gate_before_enqueue`).
  - The whole train fails with 409 on every run while that entry stays `ReadyToLand`, because one refusal inside the closure aborts the batch.
- **Frustum bypass:** the gate mutation uses unfiltered `store.get_merge` and runs before the store's visibility check (`store.rs:5678`). A repo-restricted principal can brick merges in hidden repos, and the differing error text (`unknown release key` / `NotApproved` / `CandidateMismatch`) is an oracle on their state.
- **Idempotent replay:** a retry with the same `op_id` returns 409 `fresh=false` instead of the replayed `CommandAck`.
- **Fix:**
  - Move the gate transition into the store transaction, as `authorize_and_finalize_merge_landings_with_records` already does, or drop HTTP `FinalizeMerge(Landed)` and route landings through the train.
  - Detect replay before consulting the gate.
  - In `run_train`'s first gate block (`merge_api.rs:609-637`), pre-reject entries whose record is not `Approved` for this candidate, instead of failing the batch at commit.

### C2. Signing seeds are readable from most sandboxes
`crates/sigd/src/programs_api.rs:1098`, `crates/sigd/src/state.rs:1047-1066`

- **Defect:** `keys` was added only to `program_sandbox_denied_reads`. The base `AppState::sandbox_denied_reads()` does not list it.
- **Affected callers:** `campaign_api.rs:2482`, `sprint_api.rs:495,527,748`, `multiverse_witness_api.rs:492,1395`.
- **Exploit:** these run model-driven builder code as the same uid, so `0600` does not help. A campaign builder can read `<data_dir>/keys/*.ed25519` for every workspace and forge receipts.
- **Fix:** add `d.join("keys")` to `sandbox_denied_reads()` itself and delete the special case.

## HIGH

### H1. The claims API has no authorization model
`crates/sigd/src/core_api.rs:1320-1356` (GET), `:1360-1629` (POST)

- **GET ignores `_actor`:** any authenticated principal sees every `resource`, `holder`, `scope_globs` and `fence_token`, including hidden repos and runs.
- **POST ignores `actor.frustum`:**
  - `Held` and `ScopeConflict` responses leak `conflicting_resource`, `holder`, `held_glob` and a computed `witness_path` for hidden claims.
  - `holder` is caller-supplied, so it can be spoofed.
  - `resource` is arbitrary, so anyone can squat `run:<victim>`. The victim's `sig_claim_scope` then fails `claim_held`, and its checkpoint/enqueue fails `stale_fencing_token`.
  - `ttl_ms` has no upper bound, so a squat can be permanent.
  - `release`, `renew` and `write` need only the token, which is a small counter published by GET and echoed as `last_fence_token`.
- **`check_write` is not a check:** it stores `payload` (unbounded) and persists.
- **Fix:**
  - Record the acquiring principal and require it (or an admin) for renew/release/write.
  - Derive `holder` from the actor.
  - Namespace `run:*` keys to the run's producer and check repo/run visibility.
  - Filter GET through the frustum and redact conflict details for hidden resources.
  - Clamp TTL and make `check_write` read-only.

### H2. Zombie fencing is opt-in and not bound to the run
`crates/sigd/src/mcp_http.rs` `enforce_mcp_claim_fence` (~575-668), call sites ~1718 and ~1998

- **Omitting the token passes:** with no `fence_token`, the server looks up the current token itself (`let tok = entry.fence_token`) whenever `holder == run_id`. A stale incarnation of the same run is exactly that case.
- **No entry passes:** if the run has no claim row, the check is skipped.
- **Throwaway keys pass:** with an explicit `claim_key`, nothing ties the key to `run_id`. A caller can acquire `foo` and present its token for a superseded run's checkpoint.
- **Not atomic:** the check and the store command are separate. A supersede can land between them.
- **Claim before authz:** in `sig_claim_scope` (~1272-1394) the claim is acquired and persisted before `RegisterRun`. A hidden `repo_id` is rejected by the store (`store.rs:5627`), but the claim stays.
- **Fix:**
  - Require the token once a run has claimed.
  - Require `resource == run:{run_id}`, or a key recorded on the run.
  - Validate inside the store transaction.
  - Acquire after `RegisterRun` succeeds.

### H3. Unbounded globs can crash the process
`crates/sig-ledger/src/claims.rs:512-534, 668-705`, newly reachable from `core_api.rs:1397` and MCP `paths`

- **Memory:** `seg_intersects` allocates `na × nb` bools. Two acquires with ~1 MB single-segment globs (the default 2 MB body limit allows it) request about 1 TB, which aborts the process.
- **Stack:** `expand_braces_bounded` recurses once per nesting level when the nested group comes first (`{{{x,a},a},a}`). The 64 cap only counts leaves, so a ~60 KB glob should overflow a worker stack.
- **Fix:** cap glob bytes (c4 already uses 8192), glob count, and nesting depth at the handler and in `ClaimTable::acquire`. Use a rolling two-row DP.

### H4. Single-row state blobs hit the 4 MiB record cap
`crates/sigd/src/custody_sign.rs:469-483, 618-632`, `crates/sig-store/src/store.rs:5013-5015`

- **Defect:** `ReleaseGate` and `ClaimTable` never prune and are each one JSON row. I estimate about 450 bytes per record, so roughly 9k merges or runs per workspace.
- **Once over the cap:**
  - Every enqueue/approve sync returns 409 after the store has committed.
  - Every MCP claim, checkpoint and enqueue fails.
  - `validate_workspace_record_payload` runs after `cas_update_ref`, so each train moves the git ref and then rolls SQLite back.
- **Reachable on purpose:** a mutator can do this with `write` payloads.
- **Related:** handlers mutate the in-memory table before persisting. A failed persist leaves memory ahead of disk, and `last_fence_token` regresses on restart.
- **Fix:** one row per key plus a counter row, written in the same transaction. Clone, persist, then swap. Validate extra records before the CAS.

### H5. Failures after the git CAS, and a post-commit failure that undoes `Released`
`crates/sig-store/src/store.rs:5008-5111`, `crates/sigd/src/merge_api.rs:895-901`

- **Before the CAS:** correct. `committed_gate_out` is unset, the transaction rolls back, and `gate_guard` is untouched.
- **After the CAS, before commit:** this commit adds two fallible steps, extra-record validation (5014-5015) and `sign_merge_receipt` (5042, which fails on an unreadable or loose-permission key file). The existing `events` insert sits in the same window. Any failure leaves the ref advanced with receipts still `ReadyToLand`.
- **After commit:** `index_merge(mr)?` at 5110 can return `Err`. Then `?` at `merge_api.rs:895` skips `*gate_guard = updated_gate`. SQLite says `Released`, memory says `Approved`, and the next `persist_release_gate` for any entry overwrites the durable `Released` with the stale copy. At-most-once is lost until restart.
- **Fix:**
  - Do all signing and fallible SQL before invoking the closure, leaving only `commit()` after the CAS.
  - Make indexing best-effort.
  - Swap the in-memory gate whenever the slot is `Some` and the commit succeeded, regardless of later errors.

### H6. "Ed25519 Verified" badge verifies nothing; imports break every signature
`apps/web/src/components/VerificationReceiptCard.tsx:36-40, 186-196`, `crates/sig-store/src/portability.rs:832-870`, `crates/sigd/src/publish_keygate_api.rs:2206-2215`

- **Badge:** it renders whenever both fields are non-empty. Garbage or foreign signatures show as verified.
- **Case A (`?slug=`):** `rewrite_ws_id_recursive` changes `ws_id` in receipts and events, and `ws_id` is the first signed field, so `signature_valid` is false.
- **Case B (same `ws_id`, new server):** seeds are not in the bundle, server B mints a fresh key, and `matches_workspace_key` is false.
- **Net:** every imported receipt returns 422 from `verify-receipt` while the UI says verified.
- **Import checks:** `import_workspace` neither verifies signatures nor compares `snap.merge_receipts` against `events`. Only docs, runs and facts are cross-checked; `verify_event` checks the tenant only.
- **Fix:**
  - Do not blindly re-sign; that launders unverified foreign receipts.
  - Verify the original signature against the original `ws_id` before the rewrite.
  - Keep it as `origin_*` provenance and add a local counter-signature under a separate domain binding `(orig_ws_id, origin_sig)`. Otherwise clear and mark `imported_unverified`.
  - Cross-check each receipt against its last `MergeUpserted` event.
  - Have the badge call `verify-receipt` and show "Signed (unverified)" or "Foreign key" otherwise.

### H7. Windows key custody has no protection
`crates/sigd/src/custody_sign.rs:103-107, 139-141, 160-183`

- **Compile:** I found no unused imports, missing traits, or Unix-only calls outside `#[cfg(unix)]`. `libc` is a `cfg(unix)` dependency and is only used there. The test's Unix block is self-contained.
- **No ACL:** the directory and seed inherit the parent ACL, which is world-readable under typical `ProgramData`.
- **No link checks:** nothing rejects symlinks, junctions or reparse points. `create_dir_all` and `File::open` follow them.
- **`rename` overwrites** an existing destination on both platforms.
- **Fix:** `symlink_metadata` plus a reparse-attribute check on both paths, an owner-only DACL, and exclusive creation at the final path.

## MEDIUM

### M1. Gate sync runs after commit and diverges
`crates/sigd/src/custody_sign.rs:504-570`, `crates/sigd/src/core_api.rs:436-462`

- **Requester change:** `sync_release_gate_on_enqueue` takes the `mutate_candidate` branch (519-524), which keeps the old requester. Human A enqueues, B re-enqueues, A approves. The store accepts; the gate returns `SelfApprovalForbidden`. The store is `ReadyToLand`, the gate is `Pending`, and landing is refused indefinitely.
- **Same requester, same candidate:** `submit` is a no-op, so a stale `Approved` survives the store's reset to `Queued`.
- **Unsynced paths:** `sprint_api.rs:858,874,1012,1027`, `campaign_api.rs:2897` and `programs_api.rs:2011` never sync. A reused `entry_id` with a new candidate hits `CandidateMismatch`, because hydration only runs when the record is absent (`merge_api.rs:621`).
- **MCP enqueue (~2043):** skips the pre-check, so the store resets a `Landed` receipt to `Queued` before the gate objects.
- **Replays:** enqueue and approve replays are benign because sync re-reads the store. The exception is an enqueue replay after landing, which gets 409.
- **Fix:** write the gate in the same store transaction as the command, and replace the record when the requester changes.

### M2. No backfill for legacy or imported workspaces
`crates/sigd/src/custody_sign.rs:455-463`

- **Defect:** with no `release_gate` row the gate starts empty. Existing `Landed` entries have no `Released` record, so re-enqueue passes and the train hydrates a fresh approval.
- **Bundles:** the gate does survive export/import when the row exists, since `workspace_records` are carried.
- **Fix:** seed from `merge_receipts` at hydration: `Landed` → `Released`, `ReadyToLand` → `Approved`.

### M3. Key creation races and durability
`crates/sigd/src/custody_sign.rs:76-78, 185-222`

- **Cross-process:** two processes can both see `!exists()`, both generate, and both `rename`. The loser signs with a key that is gone after restart.
- **Cache split:** `canonical_key_root` falls back to the raw path when the directory is absent. A first call and a concurrent second call can then hold different `WsCacheKey`s and different init locks, with the same result in-process. `serve()` creates and canonicalizes first (`main.rs:515-518`), so this needs a non-`serve` construction path.
- **Durability:** there is no parent-directory fsync, and a lost key is silently regenerated.
- **Fix:** `hard_link(tmp, final)` or `create_new` at the final path, then re-read. Canonicalize once into `AppState`. Fsync the directory. Fail closed when receipts exist but the key does not.

### M4. Signature coverage
`crates/sig-proto/src/lib.rs:1412-1435`, `crates/sigd/src/custody_sign.rs:311-325`, `crates/sig-pg/src/decider.rs:1280,1399,1456`

- **Encoding:** the JSON tuple is unambiguous. `None` is `null`, `Some("")` is `""`, and it matches `JSON.stringify` in A14.
- **Uncovered fields:** `run_id`, `task_id`, `conflict_files`, `diagnostic`, `created_at_ms`, `updated_seq`. A database tamperer can re-attribute a run or replay an older signed state.
- **Stale receipts:** `verify-receipt` returns `verified:true` for a supplied superseded receipt.
- **Storage:** SQLite and Postgres round-trip both columns as plain TEXT, so signed bytes are stable.
- **sig-pg:** the decider clears the signature fields and never signs.
- **Fix:** a V2 domain covering all fields; compare supplied receipts to the stored `updated_seq`.

### M5. Overlap semantics
`crates/sig-intentions/src/c4_law.rs` `scope_cone_regex`, `crates/sig-ledger/src/claims.rs:512-534`, `crates/sigd/src/mcp_http.rs` ~1345-1370 and ~1470

- **`?` mismatch:** it is `[^/]` under `(?-u)`, one byte, while `claims.rs` matches one char. `docs/?.md` vs `docs/λ.md` is "provably disjoint" in c4 and overlapping in claims. MCP collisions now trust c4, so this is a missed `FileOverlap`.
- **Brace cap fails open:** `expand_braces_bounded` drops alternatives past 64, so 64 decoys hide a real overlap. c4 errors instead.
- **`ScopeConflict` fallback:** MCP re-acquires with empty globs, so exclusivity is advisory only.
- **Renew:** the same-holder renew path never updates globs.
- **Cost:** two dense DFAs are built per glob pair, synchronously, and under the table mutex in the HTTP path.
- **Global table:** it is workspace-wide, so `src/lib.rs` in repo A conflicts with repo B.
- **No panics found** in c4 for malformed, nested, non-ASCII or empty input.
- **Fix:** emit `(?s-u:.)` per UTF-8 char for `?`, error on cap overflow in both, prefix globs with `repo_id`, and cache DFAs.

## LOW

- **Lock poisoning:** `expect("… poisoned")` on gate and table locks turns one panic into permanent 500s.
- **Blocking in async:** the std mutex is held across the git CAS and the SQLite transaction.
- **Filename collisions:** `is_safe_id` is case-sensitive, so `ws_A` and `ws_a` share a key file on NTFS/APFS. `CON` and `NUL` pass as ids.
- **Unix checks:** `O_NOFOLLOW` covers only the last component, and there is no owner-uid check.
- **Dead parameter:** `AuthorizedMergeLanding.ed25519_*` (`store.rs:5038`) stores a caller-supplied signature unverified; all callers pass `None`.
- **Golden ratchet:** `scripts/golden/baseline.json` has no A14 entry, so a signing regression would not fail CI.
- **Proof text:** `scripts/golden/prove.mjs` says the gate and fence are enforced; C1, H2, H5 and M5 contradict that.
