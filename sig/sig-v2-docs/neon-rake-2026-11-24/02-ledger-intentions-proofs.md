# Shard 2 Audit Report: Ledger, Intentions, Dafny & Formal Verifiers

Target: `/Users/ember/sig/sig-v2` (`HEAD = fd0bee78`, read-only audit).

---

## CRITICAL

### C1. `.sigbundle` Import Launders Forged/Unsigned `MergeReceipt`s Under Host Ed25519 Key & Injects Unvalidated `ReleaseGate` / `ClaimTable` State
- **Locations**: [publish_keygate_api.rs:2193-2221](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L2193-L2221), [portability.rs:875-882](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs#L875-L882), [store.rs:308-348](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L308-L348), [custody_sign.rs:721](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L721), [custody_sign.rs:1018](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L1018), [release.rs:166-169](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/release.rs#L166-L169), [claims.rs:214-218](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/claims.rs#L214-L218)
- **Evidence**:
```rust
// crates/sigd/src/publish_keygate_api.rs:2205-2219
match (&mr.ed25519_pubkey, &mr.ed25519_signature) {
    (None, None) => Ok(()),
    (Some(_), None) | (None, Some(_)) => Err(...),
    (Some(pk_hex), Some(sig_hex)) => {
        crate::custody_sign::verify_detached_receipt_signature(&mr, pk_hex, sig_hex)...
    }
}
// crates/sig-store/src/portability.rs:875-882
let re_sign_for_host = store.has_receipt_signer();
for raw_mr in &snap.merge_receipts {
    let mut mr = raw_mr.clone();
    if re_sign_for_host {
        mr.ed25519_pubkey = None;
        mr.ed25519_signature = None;
        store.sign_merge_receipt(&mut mr)?;
    }
```
- **Root Cause**:
  1. `import_bundle_handler` claims tampered/forged receipts are rejected rather than laundered, yet `(None, None) => Ok(())` accepts completely unsigned receipts, and `(Some(pk), Some(sig))` only verifies self-consistency against an attacker-chosen `pk_hex`. `import_workspace` then blindly re-signs every imported `MergeReceipt` with the host's workspace Ed25519 key, making forged `Landed` receipts pass `POST /verify-receipt` with `matches_workspace_key: true`.
  2. `validate_imported_workspace_records` only checks key syntax and byte size. Because `ReleaseGate` and `ClaimTable` derive `Deserialize` with zero invariant validation, a crafted `.sigbundle` can inject `release_gate/state` containing `state: "approved"` with `require_second_human: false` or `approver_human_id: Some(requester)` (or `None`), or inject `fenced_claims/table` with `last_fence_token: u64::MAX` (permanently bricking all future `acquire` calls with `ClaimError::Overflow`) or `fence_token: 0`.
- **Fix**: Never re-sign untrusted imported `MergeReceipt`s with the host's custody key (preserve origin signatures as foreign/imported provenance or require explicit trusted-origin pubkey pinning). Strip/recompute `release_gate` from verified merge receipts on import, and enforce `#[serde(try_from = ...)]` invariant validation on `ReleaseGate` (`RecInv`), `ClaimTable` (`check_invariants` + `last_fence_token < u64::MAX`), and `UnifiedShard` (`check()`).

### C2. `MergeReceipt::canonical_signing_bytes()` Omits `updated_seq`, Allowing Trivial Stale/Rejected Receipt Replay on `/verify-receipt`
- **Locations**: [lib.rs:1412-1435](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L1412-L1435), [custody_sign.rs:541-556](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L541-L556), [custody_sign.rs:603-621](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L603-L621)
- **Evidence**:
```rust
// crates/sig-proto/src/lib.rs:1412-1430 — omits updated_seq, run_id, task_id, conflict_files, diagnostic, created_at_ms
let json = serde_json::to_vec(&(
    &self.ws_id, &self.entry_id, &self.repo_id, &self.target_branch,
    &self.base_oid, &self.candidate_oid, &self.merged_oid, &self.test_def_blake3,
    &self.epistemic_rank, &self.issuer_id, &self.requester_human_id,
    &self.approver_human_id, &self.envelope_blake3, &self.state, &self.verification_status,
))
// crates/sigd/src/custody_sign.rs:550-554
if let Ok(stored) = state.store.get_merge(&ws_id, &entry_id) {
    if supplied.updated_seq < stored.updated_seq {
        stale_supplied = true;
    }
}
```
- **Root Cause**: `verify_merge_receipt_handler` relies on `supplied.updated_seq < stored.updated_seq` to reject superseded receipts (e.g., an earlier `ReadyToLand` receipt after the merge was `Rejected`), but `updated_seq` is **not covered by the Ed25519 signature**. An attacker simply edits `"updated_seq": 999999` (and can also arbitrarily tamper with `run_id`, `task_id`, `diagnostic`, `conflict_files`, `created_at_ms`) on a superseded signed receipt; `verify_detached_receipt_signature` still succeeds and `/verify-receipt` returns `200 OK { "verified": true }`. Additionally, if `get_merge` returns `Err(NotFound)`, the staleness/existence check is silently skipped.
- **Fix**: Include `updated_seq`, `run_id`, `task_id`, `conflict_files`, `diagnostic`, and `created_at_ms` in `canonical_signing_bytes()` (bumping domain tag to `SIG-V2-MERGE-RECEIPT-V2\0`), and compare the full signed digest or require `supplied.updated_seq == stored.updated_seq` against the store row (failing closed if missing).

### C3. Two-Party Separation Bypass via Unmodeled `ReleaseGate::reset_pending_for_enqueue` + `EnqueueMerge` Requester Overwrite
- **Locations**: [release.rs:305-341](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/release.rs#L305-L341), [custody_sign.rs:764-796](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L764-L796), [store.rs:2570-2607](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2570-L2607), [store.rs:6306-6325](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6306-L6325), [TwoPartyRelease.dfy:54-75](file:///Users/ember/sig/sig-v2/proofs/dafny/TwoPartyRelease.dfy#L54-L75), [formal_proofs.rs:1747-1765](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/formal_proofs.rs#L1747-L1765)
- **Evidence**:
```rust
// crates/sig-ledger/src/release.rs:326-338 (absent from TwoPartyRelease.dfy and formal_proofs.rs!)
if let Some(rec) = self.records.get_mut(&key) {
    if rec.state == ReleaseState::Released { return Err(ReleaseError::ConflictAfterRelease); }
    rec.head_oid = head_oid;
    rec.payload_blake3 = payload_blake3;
    rec.requester_human_id = requester_human_id; // <-- OVERWRITES IMMUTABLE REQUESTER!
    rec.require_second_human = true;
```
- **Root Cause**: Both `TwoPartyRelease.dfy` (`DoSubmit`) and `formal_proofs.rs` assume `requester_human_id` is immutable on an existing key (`RequesterMismatch`). At runtime, however, `custody_sign::apply_merge_receipt_to_release_gate` calls `ReleaseGate::reset_pending_for_enqueue`, which unconditionally overwrites `requester_human_id`. Because `sig-store` (`store.rs:2570-2607`) allows re-enqueuing any non-`Landed` `entry_id` and recomputes `requester_human_id` from scratch without preserving the prior requester, a runner/agent re-enqueuing Alice's `entry_id` with `run_id: None, task_id: None` clears `requester_human_id` to `None` (fallback `issuer_id = runner`), overwriting `ReleaseGate.requester_human_id` to `"runner"`. Alice can then call `ApproveMerge` and pass both `verify_two_party_merge_tx` and `ReleaseGate::approve`, landing her own commit with single-human custody.
- **Fix**: Delete `reset_pending_for_enqueue` (route all updates through verified `submit`/`mutate_candidate`), preserve `previous.requester_human_id` (and reject requester reassignment) on `EnqueueMerge` in `store.rs`, and require a non-empty human requester (or commit author binding) rather than allowing bot `issuer_id` fallback to defeat separation.

### C4. Split-Brain `ReleaseGate` Bypass on `campaign_api`, `programs_api`, and `sprint_api` Merge Paths
- **Locations**: [campaign_api.rs:2922-2940](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L2922-L2940), [programs_api.rs:2003-2024](file:///Users/ember/sig/sig-v2/crates/sigd/src/programs_api.rs#L2003-L2024), [sprint_api.rs:855-880](file:///Users/ember/sig/sig-v2/crates/sigd/src/sprint_api.rs#L855-L880), [sprint_api.rs:1009-1032](file:///Users/ember/sig/sig-v2/crates/sigd/src/sprint_api.rs#L1009-L1032), [merge_api.rs:621-636](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L621-L636), [merge_api.rs:857-875](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L857-L875)
- **Root Cause**: `core_api.rs:420-475` and `mcp_http.rs:2181-2244` update `ReleaseGate` atomically via `apply_command_with_records`, but `campaign_api`, `programs_api`, and `sprint_api` call `state.store.apply_command` directly, completely bypassing `apply_merge_receipt_to_release_gate`. Meanwhile `merge_api.rs:621` only hydrates into `ReleaseGate` `if gate.record(&key).is_none()`. Consequently:
  1. Re-enqueuing an existing `entry_id` from a campaign/program/sprint fails to reset a standing `Approved` state in `ReleaseGate` back to `Pending`.
  2. Approving an already-registered `Pending` entry from `sprint_api` leaves `ReleaseGate` in `Pending`, causing `release_expected` at `merge_api.rs:860` to reject a valid `ReadyToLand` entry with `409 Conflict (NotApproved)`.
- **Fix**: Move `ReleaseGate` synchronization inside `SqliteWorkspaceStore` itself (inside the `BEGIN IMMEDIATE` transaction for `EnqueueMerge`, `ApproveMerge`, `FinalizeMerge`, and `authorize_and_finalize_merge_landings`) instead of expecting every `sigd` caller to remember to wrap `apply_command_with_records`.

### C5. Broken Glob-Overlap Enforcement & Root-Scope Bypass in `ClaimTable::acquire`
- **Locations**: [claims.rs:264-276](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/claims.rs#L264-L276), [claims.rs:549-587](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/claims.rs#L549-L587), [claims.rs:631-683](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/claims.rs#L631-L683), [c4_law.rs:806-832](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/c4_law.rs#L806-L832), [c4_law.rs:925-1065](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/c4_law.rs#L925-L1065)
- **Evidence**:
```rust
// crates/sig-ledger/src/claims.rs:636-652 & 561
s = s.trim_start_matches('/'); // "/" -> ""
let trailing_dir = s.ends_with('/') && !s.is_empty(); // false for "/"
// normalize_segments("/") / normalize_segments(".") / normalize_segments("./") => vec![]!
// Filtered out at line 561 -> Some(vec![]) -> scope_globs_overlap("/", "**") == false!

// crates/sig-ledger/src/claims.rs:664-672
if sa.len() < sb.len()
    && sa.iter().all(|s| is_pure_literal_segment(s))
    && sa.iter().zip(sb.iter()).all(|(a, b)| seg_intersects(a, b))
```
- **Root Cause**: Three soundness bugs in `claims.rs` cause `ClaimTable::acquire` to grant overlapping live claims (and directly contradict `c4_law::prove_scope_disjoint_or_witness`):
  1. **Root/dot globs silently bypass all overlap checks**: `"/"`, `"."`, `"./"`, `"{/,}"` pass `acquire`'s validation (`claims.rs:266-275`), normalize to `vec![]`, get dropped by `.filter(|segs| !segs.is_empty())`, and make `scope_globs_overlap` return **`false`** against `"**"` and every other glob.
  2. **POSIX literal-directory ancestry check fails whenever the peer contains `**`**: Because `normalized_patterns_overlap` requires `sa.len() < sb.len()` and aligns segments with positional `.zip(...)`, `scope_globs_overlap("crates/sig-ledger/src", "crates/**/lib.rs")` (len 3 vs 3) and `scope_globs_overlap("a/b", "**/c/d")` (len 2 vs 3, zip compares `"b"` vs `"c"`) both return **`false`**, even though `crates/sig-ledger/src/lib.rs` and `a/b/c/d` match both (which `c4_law::prove_scope_disjoint_or_witness` confirms).
  3. **Brace expansion aborts on any single-element `{x}` group**: Both `expand_braces_bounded` (`claims.rs:570-584`) and `expand_scope_braces` (`c4_law.rs:817-829`) find only the *first* `{...}` group and push the raw string if `alternatives.len() == 1`, leaving subsequent groups unexpanded (e.g., `"{foo}/{a,b}.rs"` fails to expand `{a,b}`). Moreover, `depth` counts sequential brace expansions instead of nesting depth (rejecting 6 sequential `{a,b}` groups of nesting depth 1 against `MAX_BRACE_NESTING_DEPTH = 6`), and the cap differs between `claims.rs:18` (`6`) and `c4_law.rs:761` (`8`).
- **Fix**: Reject globs that normalize to empty (or map `"/"`/`"."`/`"./"` explicitly to `["**"]`). Replace the broken `zip` ancestry hack with `glob_segments_intersect(&[sa, &["**"]].concat(), sb)` (or unify overlap detection onto a single shared algorithm). Scan past single-alternative `{x}` groups in brace expansion.

---

## HIGH

### H1. MCP `sig_claim_scope` Silently Downgrades `ScopeConflict` to Empty-Glob Claim & `enforce_mcp_claim_fence` Fails Open
- **Locations**: [mcp_http.rs:575-713](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L575-L713), [mcp_http.rs:1471-1529](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L1471-L1529)
- **Evidence**:
```rust
// crates/sigd/src/mcp_http.rs:1503-1512
Err(ClaimError::ScopeConflict { .. }) => {
    match staged.table.acquire(res_key, HolderId::new(holder_id), Vec::new(), ttl_ms, now) { ... }
}
```
- **Root Cause**:
  1. When an agent calls `sig_claim_scope` with paths colliding with an active claim, `mcp_http.rs` catches `ClaimError::ScopeConflict` and **re-acquires the claim with `scope_globs = Vec::new()`**, handing out a valid live `fence_token`, writing the overlapping `touched_paths` to the run (`mcp_http.rs:1575`), and making the second run invisible to all subsequent `ClaimTable` conflict checks.
  2. In `enforce_mcp_claim_fence` (`mcp_http.rs:672-712`), if a run never called `sig_claim_scope` (or submits a fresh `run_id` without `fence_token`), `claims_guard.table.entry(&res)` is `None` and the function returns `Ok(())`, allowing `sig_report_checkpoint` and `sig_enqueue_merge` to bypass claim fencing completely.
- **Fix**: Fail closed on `ScopeConflict` in `sig_claim_scope` (do not fall back to `Vec::new()`), and require an active live claim + matching `fence_token` for all fenced MCP writes (`sig_report_checkpoint`, `sig_enqueue_merge`).

### H2. Split-Brain In-Memory `AppState::claims` (`sprint_api.rs`) vs Durable `fenced_claims` (`custody_sign.rs`) + Dead `AppState::release_gate`
- **Locations**: [state.rs:95-98](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L95-L98), [sprint_api.rs:360-387](file:///Users/ember/sig/sig-v2/crates/sigd/src/sprint_api.rs#L360-L387), [sprint_api.rs:1098-1115](file:///Users/ember/sig/sig-v2/crates/sigd/src/sprint_api.rs#L1098-L1115), [custody_sign.rs:709-712](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L709-L712), [custody_sign.rs:988-1043](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L988-L1043)
- **Root Cause**:
  1. `sprint_api.rs` acquires and releases scope leases on the ephemeral, process-global `state.claims: Mutex<ClaimTable>` (`state.rs:96`), completely disconnected from the SQLite-backed `custody_sign::workspace_claims_state` used by `/v1/w/{ws}/claims` (`core_api.rs:1515`) and MCP (`mcp_http.rs:593, 1388`). Sprint runs neither conflict with nor are visible to HTTP/MCP claims, and lose `last_fence_token` monotonicity across restarts.
  2. `AppState::release_gate: Mutex<ReleaseGate>` (`state.rs:98`) never stores any `ReleaseRecord` — it is an empty struct misappropriated solely as a global initialization lock inside `workspace_release_gate()` (`custody_sign.rs:709-712`).
- **Fix**: Remove `AppState::claims` and `AppState::release_gate`; route `sprint_api.rs` through `custody_sign::workspace_claims_state` (with repo-scoped globs and SQLite persistence) and replace the init lock with a per-workspace `DashMap<WsCacheKey, Arc<Mutex<()>>>`.

### H3. Permanent Workspace Bricking at 4 MiB `MAX_WORKSPACE_RECORD_PAYLOAD_BYTES` for Both `fenced_claims` and `release_gate`
- **Locations**: [custody_sign.rs:44-45](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L44-L45), [custody_sign.rs:734-748](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L734-L748), [custody_sign.rs:847](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L847), [custody_sign.rs:867-899](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L867-L899), [merge_api.rs:878-883](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L878-L883), [store.rs:259](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L259)
- **Root Cause**:
  1. `WorkspaceClaimsState::compact_dead_entries` claims to "Clear dead payloads and bound dead tombstone growth so `fenced_claims` never hits `MAX_WORKSPACE_RECORD_PAYLOAD_BYTES`", but returns early whenever `dead_keys.len() <= 2048` without clearing `fenced_value`. Because `ClaimEntry.fenced_value: Option<Vec<u8>>` serializes via `serde_json` as an array of decimal integers (`[97,98,...]`, ~3.8× expansion), 4,096 bytes (`MAX_FENCED_WRITE_PAYLOAD_BYTES`) becomes ~15.5 KiB per entry. Only **~270** claims with full write payloads exceed 4 MiB, permanently failing every `/claims`, `sig_claim_scope`, `sig_report_checkpoint`, and `sig_enqueue_merge` call before the 2,048 tombstone threshold is ever reached. Additionally, `run_fences` (`custody_sign.rs:847`) is never pruned, and `compact_dead_entries` is never invoked on `write`/`release`.
  2. `ReleaseGate::records` (`release_gate/state`) is serialized as one monolithic JSON blob with zero compaction; ~10,000 merges permanently exceed 4 MiB and brick all future merge landings (`merge_api.rs:878`).
- **Fix**: Store per-entry rows in normalized SQLite tables (`release_gate_records`, `fenced_claim_entries`, `fenced_claim_meta`, `fenced_claim_counter`) instead of stuffing unbounded maps into single `workspace_records` JSON blobs. Immediately strip `fenced_value` on dead claims (or store it as base64/BLOB).

### H4. Formal Verification Decoupling & Receipt Integrity Gap (`prove_api.rs` Signs `.dfy` Digests While Running Separate Hand-Written `formal_proofs.rs` SMT-LIB2 Strings)
- **Locations**: [prove_api.rs:57-60](file:///Users/ember/sig/sig-v2/crates/sigd/src/prove_api.rs#L57-L60), [prove_api.rs:223-247](file:///Users/ember/sig/sig-v2/crates/sigd/src/prove_api.rs#L223-L247), [prove_api.rs:1195-1230](file:///Users/ember/sig/sig-v2/crates/sigd/src/prove_api.rs#L1195-L1230), [formal_proofs.rs:846-2430](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/formal_proofs.rs#L846-L2430), [state.rs:415-512](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L415-L512), [TwoPartyRelease.dfy:6-11](file:///Users/ember/sig/sig-v2/proofs/dafny/TwoPartyRelease.dfy#L6-L11), [FencedClaims.dfy:4-7](file:///Users/ember/sig/sig-v2/proofs/dafny/FencedClaims.dfy#L4-L7)
- **Root Cause**:
  1. **Receipt digest mismatch (false attestation)**: `POST /v1/w/{ws}/prove` embeds and signs `spec_sha256` and `spec_blake3` of `proofs/dafny/{BudgetShard,TwoPartyRelease,FencedClaims}.dfy` (`prove_api.rs:223-239`), yet **never executes Dafny or parses `.dfy`**. Instead it executes hand-written SMT-LIB2 templates in `crates/sig-ledger/src/formal_proofs.rs` — whose source/script bytes are **not** hashed in `ProofReceiptWire`. Editing `formal_proofs.rs` changes what Z3 checks without changing the signed receipt's `spec_sha256`; editing `.dfy` changes the receipt digest without affecting Z3.
  2. **Model vs. runtime gaps**:
     - `formal_proofs.rs` models `BudgetShard` as 2 concrete slots + scalar remainder (not unbounded map), omits `sweep_lapsed_dispatched`, `reconcile_reserved`, `UnifiedBroker`, `TrancheRoot`, `DoubleEntryLedger`, `i64` overflow/saturation, `ReleaseGate::reset_pending_for_enqueue`, and all `ClaimTable` scope globs.
     - At runtime, `WorkspaceCapShard::settle_exact` (`state.rs:506-508`) directly raises `shard.granted = needed_reserved`, allowing provider overruns to bypass the workspace ceiling; `from_persisted` resets `lower_bound_spent` to `0` across restarts (`state.rs:433`).
  3. **Fabricated weakened traces**: `build_*_counterexample` (`formal_proofs.rs:1280-2430`) discards/clamps Z3 valuation outputs (e.g., line 2310/2327 parses `stale_tok` then does `let _ = (g1, g2, stale_tok);` and hardcodes `1`), and simulates weakened transitions by mutating serialized JSON (`put_weakened_release_record`, `put_weakened_claim_entry`) or mutating the output field directly (`weak_second.fresh = true` at line 1989).
  4. **Stale spec comments**: `TwoPartyRelease.dfy:6-11` ("`release_expected` is called only AFTER the merge has landed; its result is logged, not consulted") and `FencedClaims.dfy:4-7` directly contradict `proofs/README.md:49-50` and live `sigd` code.
- **Fix**: Hash the exact SMT-LIB2 script actually fed to Z3 (and `formal_proofs.rs` bytes) into `ProofReceiptWire` (or invoke pinned Dafny directly as specified in `proofs/UI-SPEC.md` and `scripts/golden/prove.mjs`), clearly distinguishing Dafny proofs from hand-written `QF_LIA` checks. Reconcile stale `.dfy` headers and model `reset_pending_for_enqueue` (or delete it per C3).

### H5. `prove_api.rs` Ed25519 Key-Lifecycle TOCTOU Symlink `chmod`, Missing Windows Reparse-Point Guard, & Unverified Receipts
- **Locations**: [prove_api.rs:264-358](file:///Users/ember/sig/sig-v2/crates/sigd/src/prove_api.rs#L264-L358), [prove_api.rs:380-442](file:///Users/ember/sig/sig-v2/crates/sigd/src/prove_api.rs#L380-L442), [main.rs:187-188](file:///Users/ember/sig/sig-v2/crates/sigd/src/main.rs#L187-L188), [ProveItStudioCard.tsx:538-539](file:///Users/ember/sig/sig-v2/apps/web/src/components/ProveItStudioCard.tsx#L538-L539)
- **Evidence**:
```rust
// crates/sigd/src/prove_api.rs:276-284
if meta.permissions().mode() & 0o077 != 0 {
    fs::set_permissions(seed_path, fs::Permissions::from_mode(0o600))?; // follows symlink (TOCTOU)!
}
let file = fs::OpenOptions::new().read(true).custom_flags(libc::O_NOFOLLOW).open(seed_path)?;
// crates/sigd/src/prove_api.rs:380, 431
if seed_path.exists() { ... } // returns false on dangling symlink!
```
- **Root Cause**:
  1. `prove_api.rs` duplicates `custody_sign.rs`'s key-loading logic with weaker security: on Unix it calls path-based `fs::set_permissions` before `O_NOFOLLOW` open (symlink TOCTOU) and silently repairs loose `0644` permissions instead of failing closed via fd `file.metadata()` (cf. `custody_sign.rs:245-261`); it uses `.exists()` (`prove_api.rs:380, 431`), which returns `false` on a dangling symlink (allowing `fs::rename` overwrite on non-hardlink filesystems); and on Windows (`#[cfg(not(unix))]`, lines 300-318, 344-356) it completely omits `FILE_FLAG_OPEN_REPARSE_POINT` / `FILE_ATTRIBUTE_REPARSE_POINT` checks.
  2. Neither `prove_api.rs` nor `ProveItStudioCard.tsx` exposes or runs any Ed25519 verification of `ProofReceiptWire` (the UI only displays truncated hex strings).
- **Fix**: Extract a single hardened key loader shared by `custody_sign.rs` and `prove_api.rs` (using `symlink_metadata`, `O_NOFOLLOW` + fd `fstat` fail-closed mode checks on Unix, `FILE_FLAG_OPEN_REPARSE_POINT` on Windows). Add a `POST /v1/w/{ws}/prove/verify` endpoint (or WebCrypto Ed25519 verification in `ProveItStudioCard.tsx`).

### H6. Async Tokio Reactor Starvation & Unbounded Full-Log MMR DoS in `intentions_api.rs` + Blocking `std::sync::Mutex` Across I/O/DFA
- **Locations**: [intentions_api.rs:122-139](file:///Users/ember/sig/sig-v2/crates/sigd/src/intentions_api.rs#L122-L139), [intentions_api.rs:198-269](file:///Users/ember/sig/sig-v2/crates/sigd/src/intentions_api.rs#L198-L269), [intentions_api.rs:962-1163](file:///Users/ember/sig/sig-v2/crates/sigd/src/intentions_api.rs#L962-L1163), [core_api.rs:425-470](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L425-L470), [core_api.rs:1519-1946](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1519-L1946), [merge_api.rs:818-912](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L818-L912), [mcp_http.rs:595-710](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http.rs#L595-L710), [state.rs:603-633](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L603-L633), [state.rs:761-875](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L761-L875)
- **Root Cause**:
  1. `POST /v1/w/{ws}/intentions/range-proof` (`intentions_api.rs:1028-1077`) reads the **entire workspace event log `1..=head_seq`** into a `Vec<EventLogRecord>` in RAM, JSON-serializes and hashes every event into a fresh `Blake3Mmr`, constructs up to 1,000 full `LeafProof`s, and self-verifies them — all **synchronously on a Tokio async worker thread** without `spawn_blocking` or any concurrency semaphore. Any read-only Viewer with unrestricted observer access can trigger repeated O(N) memory/CPU spikes to stall the server.
  2. `GET /v1/w/{ws}/intentions` synchronously opens every bare git repo, walks git trees to compute `compute_tree_test_def_blake3`, rebuilds `SupportSheaf::new()` from scratch, and evaluates `ReasonsProgram::evaluate()` (`O(M^4)` on competing merges, see M5) directly on the Tokio worker thread.
  3. `std::sync::Mutex` guards (`ReleaseGate`, `WorkspaceClaimsState`, `WorkspaceCapShard`) are held across synchronous SQLite write transactions, git `cas_update_ref` I/O (`merge_api.rs:818-912`), and up to 4 MiB dense product-DFA compilation + 65,536-state BFS (`core_api.rs:1689`) on async handler threads.
- **Fix**: Offload `intentions_api` handlers and SQLite/git/DFA work to `tokio::task::spawn_blocking` behind bounded semaphores; drop `claims_guard` before running `prove_scope_disjoint_or_witness` in `core_api.rs:1689`; persist/incrementally update the MMR frontier & nodes in `sig-store` (or cap `head_seq` for on-demand builds).

### H7. `CapabilityFrustum` (`FogOfWar`) Side-Channel Oracles on `/v1/w/{ws}/claims`
- **Locations**: [core_api.rs:1523-1532](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1523-L1532), [core_api.rs:1623-1638](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1623-L1638), [core_api.rs:1666-1686](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1666-L1686)
- **Root Cause**:
  1. **Cross-frustum activity counter leak**: `GET /claims` and `POST /claims` intentionally mask `last_fence_token` for restricted observers (`core_api.rs:1401-1405, 1623-1627`), yet `POST /claims` (`acquire`) still returns the raw global monotonic `fence_token` (`core_api.rs:1635`). Acquiring two claims at $t_1, t_2$ leaks the exact count of hidden claims acquired in forbidden repos/runs ($\Delta - 1$).
  2. **Hidden resource-key existence oracle**: `core_api.rs:1523-1532` returns `404 claim resource not found` if a restricted caller attempts `acquire` on an existing hidden key (e.g., `run:<hidden_run_id>` or `<secret_repo>:...`), whereas an unused key succeeds (`200 OK`).
  3. **Hidden scope-overlap oracle**: For a run-restricted principal sharing a repo (`allowed_repos: None` or shared repo), attempting `acquire` on a glob held by a hidden run returns `409 Conflict` (`core_api.rs:1682-1685`), probing which paths hidden runs are editing.
- **Fix**: Use per-repo or per-frustum monotonic fence counters (or opaque/random-offset tokens for non-admin observers if cross-repo isolation is required), namespace claim keys by `repo_id` so restricted callers cannot collide with hidden keys, and document clearly whether same-repo scope exclusion is intentionally observable across runs.

---

## MEDIUM

### M1. Product-DFA CPU Amplification, Unvalidated Ancestor Globs, & Glob-Semantics Divergence in `c4_law.rs` / `prove_api.rs`
- **Locations**: [c4_law.rs:415-456](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/c4_law.rs#L415-L456), [c4_law.rs:592-642](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/c4_law.rs#L592-L642), [c4_law.rs:647-758](file:///Users/ember/sig/sig-intentions/src/c4_law.rs#L647-L758), [c4_law.rs:925-1065](file:///Users/ember/sig/sig-intentions/src/c4_law.rs#L925-L1065), [prove_api.rs:616-660](file:///Users/ember/sig/sig-v2/crates/sigd/src/prove_api.rs#L616-L660)
- **Root Cause**:
  1. `prove_scope_disjoint_or_witness` builds two 2 MiB dense DFAs and runs BFS over up to `65_536` product states × up to `256` alphabet byte-classes (`~16.7M` `BTreeSet` probes per call).
  2. `check_explicit_attenuation_against` (`c4_law.rs:415-424`) rejects invalid globs in `self.allowed_globs` via `valid_path`, but never validates `ancestor.allowed_globs`. Any ancestor glob with a trailing `/` (e.g., `"crates/sig-ledger/"`), `./`, or `{a,b}` is silently dropped by `glob_union`'s `.filter(|g| valid_path(g))` (`c4_law.rs:650`), collapsing the ancestor language to empty `[a&&b]`.
  3. `c4_law::glob_matches` does not support `{a,b}`, trailing `/`, leading `./`, or literal directory ancestry, diverging from `c4_law::prove_scope_disjoint_or_witness` and `claims::scope_globs_overlap`.
  4. `prove_api.rs:616-620` extracts the DFA witness by parsing `format!("... permits {witness:?} outside ancestor scope")` back through a hand-rolled `unescape_rust_debug_str` instead of returning a structured witness from `c4_law`.
- **Fix**: Validate `ancestor.allowed_globs` symmetrically, unify glob normalization/matching across `claims.rs` and `c4_law.rs`, return a typed witness `Result<(), GlobInclusionWitness>` from `check_glob_inclusion`, and use a flat `Vec`/hash-set + tighter transition budget in product BFS.

### M2. Naive `O((hi - lo) * log N)` `RangeProof` Encoding in `mmr.rs`
- **Locations**: [mmr.rs:165-173](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/mmr.rs#L165-L173), [mmr.rs:514-535](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/mmr.rs#L514-L535), [mmr.rs:812-879](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/mmr.rs#L812-L879)
- **Root Cause**: Position derivation (`reconstruct_node`) and prefix consistency (`verify_consistency`) are cryptographically sound, but `prove_range(lo, hi)` emits `hi - lo` independent `LeafProof`s, each duplicating `left_peaks`, `right_peaks`, and all `O(log N)` sibling hashes — producing `O(K log N)` proof size (~15-30× amplification for 1,000-event ranges) instead of an `O(log N)` boundary-only MMR range proof sharing internal hashes.
- **Fix**: Implement standard boundary-sibling MMR range proofs (emitting only the left-of-`lo` and right-of-`hi` boundary authentication hashes plus peak frontier) while deriving coordinates bottom-up from `(lo, hi, leaf_count)`.

### M3. `UnifiedShard` Missing Expiry Checks on `dispatch`/`reserve`, Unbounded `terminal` Memory Leak, & Non-Atomic `ExpireLease`
- **Locations**: [unified.rs:464](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L464), [unified.rs:627-664](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L627-L664), [unified.rs:698-731](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L698-L731), [unified.rs:1049-1061](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L1049-L1061), [unified.rs:1407-1421](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L1407-L1421)
- **Root Cause**:
  1. `UnifiedShard::dispatch` (`unified.rs:698-731`) matches `HoldPhase::Unmaterialized { .. }` without checking `now_ms < expires_at_ms` or `now_ms < self.lease_expiry_ms`, allowing already-expired holds to be dispatched (also mirrored in `BudgetShard.dfy:149-154` and `formal_proofs.rs:1157`). `reserve` similarly accepts `expires_at_ms <= now_ms`.
  2. `UnifiedShard::terminal: BTreeMap<ResId, UnifiedHold>` grows unboundedly for the lifetime of `sigd` — every LLM call settles into `terminal` and is never evicted.
  3. `UnifiedShard::reconcile_reserved` (`unified.rs:1049-1061`) updates `self.reserved` without checking `recomputed <= self.granted`.
  4. `UnifiedBroker::apply_cmd(&UnifiedCmd::ExpireLease { .. })` (`unified.rs:1407-1421`) mutates earlier shards before potentially returning `Err(Overflow)` on a later shard.
- **Fix**: Reject expired holds in `dispatch` (`expires_at_ms <= now_ms` -> `LeaseExpired`) and require `expires_at_ms > now_ms` in `reserve`; bound/prune `terminal` (or replace it with a monotonic `next_res_id` water-mark + open-only map in `WorkspaceCapShard`); validate `recomputed <= self.granted` in `reconcile_reserved`.

### M4. Unbounded Global Caches, Sticky Negative Z3 Discovery Cache, & Hardcoded Build-Box Path
- **Locations**: [formal_proofs.rs:457](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/formal_proofs.rs#L457), [formal_proofs.rs:615](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/formal_proofs.rs#L615), [prove_api.rs:77-106](file:///Users/ember/sig/sig-v2/crates/sigd/src/prove_api.rs#L77-L106), [custody_sign.rs:97-105](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L97-L105), [custody_sign.rs:652-666](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L652-L666), [custody_sign.rs:988-996](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L988-L996)
- **Root Cause**:
  1. `locate_z3_cached` (`prove_api.rs:88-92`) caches `None` permanently for a given `(Z3_BIN, SIG_PROVE_CACHE, PATH)` (re-probing only when `Some(info)` disappears on disk), so installing `z3` while `sigd` is running stays stuck at `503 z3_solver_unavailable` until restart.
  2. `formal_proofs.rs:615` hardcodes `/home/build/.local/bin/z3`, and `run_process_bounded` polls `try_wait()` with `thread::sleep(5ms)`.
  3. Process-global `OnceLock<DashMap>` tables in `custody_sign.rs` and `prove_api.rs` (`signing_key_cache`, `signing_key_init_locks`, `release_gate_cache`, `claims_state_cache`, `claim_table_init_locks`, `prove_key_cache`) leak entries forever (and `invalidate_workspace_caches` does not evict `signing_key_cache` or init locks).
- **Fix**: Put TTL (e.g., 30s) on negative Z3 cache entries; move caches onto `AppState` (not process-global statics); drop hardcoded `/home/build` path.

### M5. `intentions_api.rs` Projection Logic Bugs (`O(M^4)` Competing-Merge Blowup, Cross-Grant Contamination, & Snapshot/Git Race)
- **Locations**: [intentions_api.rs:198-269](file:///Users/ember/sig/sig-v2/crates/sigd/src/intentions_api.rs#L198-L269), [intentions_api.rs:560-567](file:///Users/ember/sig/sig-v2/crates/sigd/src/intentions_api.rs#L560-L567), [intentions_api.rs:738-789](file:///Users/ember/sig/sig-v2/crates/sigd/src/intentions_api.rs#L738-L789), [reasons.rs:332-377](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/reasons.rs#L332-L377)
- **Root Cause**:
  1. **Cross-grant contamination** (`intentions_api.rs:560-567`): Every `Run` slot pins *all* `snap.budget_grants` in the workspace (`for bg in &snap.budget_grants`), so one exhausted unrelated budget grant marks every run in the workspace `Blocked`.
  2. **Polynomial blowup on competing merges** (`intentions_api.rs:738-789`): For $M$ unapproved open merges on the same `(repo_id, target_branch)`, `intentions_api.rs` emits $O(M^2)$ rules (`merge_outranked` + $M-1$ negative defeaters per merge), fed into `ReasonsProgram::evaluate()` which runs $O(|atoms|^2 \cdot |rules|)$ alternating fixpoint (`reasons.rs:287-344`). Also `From<StoredReasons>` (`reasons.rs:373-377`) unconditionally re-evaluates on deserialize with no rule/atom bound.
  3. **SQLite/Git TOCTOU** (`intentions_api.rs:132, 198-269`): Live git `refs/heads/*` OIDs are read from disk *after* `workspace_snapshot_for_principal`, producing spurious `Blocked` statuses when a merge lands concurrently.
- **Fix**: Pin only the budget grant actually bound to a run; compute branch-level merge competition in $O(M)$ without $O(M^2)$ pairwise logic rules; bound `ReasonsProgram` size on deserialize.

---

## ARCHITECTURAL / UNWIRED

### A1. `sig-intentions` Is a Read-Side Projection / Studio Demo — Zero Write or Merge-Path Enforcement
- **Locations**: [sheaf.rs:1-597](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/sheaf.rs#L1-L597), [reasons.rs:1-572](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/reasons.rs#L1-L572), [stitch.rs:1-277](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/stitch.rs#L1-L277), [c4_law.rs:1-600](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/c4_law.rs#L1-L600), [intentions_api.rs:141-870](file:///Users/ember/sig/sig-v2/crates/sigd/src/intentions_api.rs#L141-L870), [prove_api.rs:783-870](file:///Users/ember/sig/sig-v2/crates/sigd/src/prove_api.rs#L783-L870)
- **Findings**:
  - `SupportSheaf` advertises retained-mode incremental `O(|changed_loci|)` transport and `renew_slot` repair, yet `intentions_api.rs:147` creates a fresh `SupportSheaf::new()` per `GET /intentions`, dumps the entire workspace into one `apply_world_delta`, and discards it on return. `renew_slot` has **zero callers** outside tests.
  - `ReasonsModel::admit_standing_action` (`reasons.rs:486`) is called solely to populate read-only JSON in `GET /intentions` (`intentions_api.rs:811`). Neither `merge_api.rs`, `core_api.rs`, `mcp_http.rs`, nor `sig-store` consults `SupportSheaf` or `ReasonsModel` to gate runs, approvals, or landings.
  - `sig_intentions::stitch` (`stitch_projections`, `settle_at_tip`, `PushoutStitch`, 277 lines) is **100% orphan** — zero non-test callers anywhere in the repository.
  - `sig_intentions::c4_law::{c4_linearize, effective_policy, validate_child_attenuation}` enforces **zero** workspace/task/merge policies in `sigd`; it is called exclusively by `prove_api.rs:789-867` on a synthetic 2-node demo DAG (`ancestor_root -> child_cone`). The only live `sig-intentions` call outside `intentions_api`/`prove_api` is `prove_scope_disjoint_or_witness` for diagnostic conflict witness strings (`core_api.rs:1689`, `mcp_http.rs:568`).
  - `Blake3Mmr` is unwired from `sig-store`'s event append path and rebuilt via full-table scan on every `POST /intentions/range-proof`.

### A2. Orphan Subsystems in `sig-ledger` & Obsolete `proofs/UI-SPEC.md`
- **Locations**: [double_entry.rs:1-1155](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/double_entry.rs#L1-L1155), [unified.rs:24-51](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L24-L51), [unified.rs:1263-1496](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L1263-L1496), [UI-SPEC.md:1-42](file:///Users/ember/sig/sig-v2/proofs/UI-SPEC.md#L1-L42)
- **Findings**:
  - `DoubleEntryLedger` (1,155 lines) is **100% orphan** — zero callers outside `double_entry.rs` unit tests.
  - `TrancheRoot`, `UnifiedBroker`, and `UnifiedShard::{credit, give_back, expire_lease, sweep_lapsed_dispatched, reconcile_reserved, reserve_pico, reserve_worst_case}` have **zero callers** in `sigd` (`WorkspaceCapShard` only uses a single `UnifiedShard` and mutates `granted` directly).
  - `proofs/UI-SPEC.md` is stale/contradicted: it declares the panel "Not built" and specifies running `node scripts/golden/prove.mjs`, whereas `prove_api.rs` + `ProveItStudioCard.tsx` shipped an unrelated in-process `formal_proofs.rs` Z3 + `C4ScopeAttenuation` implementation.

---

## Jargon Leaks & Workshop-Collage / Sci-Fi Sidequests

### 1. Leaked Internal Model Names & Build-Host / Swarm Jargon
- [unified.rs:285-286](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L285-L286): `"gpt-6.2-astra"`, `"gpt-6.2-astra-"`
- [unified.rs:293](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L293), [unified.rs:1504](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L1504): `"claude-fable-5-2"`, `"claude-fable-"`
- [unified.rs:304](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L304): `"claude-opus-5-5"`, `"claude-opus-"`
- [unified.rs:309](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L309): `"gemini-4-carbon"`, `"gemini-4-carbon-"`
- [unified.rs:314](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L314): `"gemini-4-neon"`, `"gemini-4-neon-"`
- [unified.rs:338](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/unified.rs#L338): `"codex-mini"`
- [formal_proofs.rs:615](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/formal_proofs.rs#L615): hardcoded build-box path `"/home/build/.local/bin/z3"`
- [UI-SPEC.md:1-4](file:///Users/ember/sig/sig-v2/proofs/UI-SPEC.md#L1-L4) & [README.md:251, 272](file:///Users/ember/sig/sig-v2/proofs/README.md#L251): internal swarm/harness terms (`"Ember's fleet"`, `"slice (S7)"`, `"E14 journey"`, `"GOLDEN-00"`, `"S4 harness"`).

### 2. `obend` / `svenvs` / Lean LARP Identifiers & Wire Leakage
- **`Obend` Lean references & `c4_law` / `C4ScopeAttenuation`**:
  - [c4_law.rs:150, 193, 503](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/c4_law.rs#L150): literal `Obend.Spec.C4.tailOf`, `Obend.Spec.C4.merge`, `Obend.Law.Inherit.effective`; module/fn names `c4_law`, `c4_linearize`; theorem name `inherited_never_widens` ([c4_law.rs:1, 9](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/c4_law.rs#L1-L9)).
  - [prove_api.rs:8, 240, 534-535, 968, 996, 1002, 1038, 1064, 1136](file:///Users/ember/sig/sig-v2/crates/sigd/src/prove_api.rs#L534-L535) & [ProveItStudioCard.tsx:91, 166, 224, 282, 390, 428, 435](file:///Users/ember/sig/sig-v2/apps/web/src/components/ProveItStudioCard.tsx#L91): `"C4ScopeAttenuation"` and `"c4_law"` exposed directly on the public API and frontend picker.
- **`SupportSheaf` / delta-lens jargon**:
  - [sheaf.rs:1-11, 240](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/sheaf.rs#L1-L11), [lib.rs:1, 7, 18](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/lib.rs#L1-L18), [intentions_api.rs:1, 21, 42, 147, 678, 700, 725](file:///Users/ember/sig/sig-v2/crates/sigd/src/intentions_api.rs#L678): `SupportSheaf`, `"contextual footprint sheaves and delta-lens pushforwards"`, and wire-level atoms `"sheaf_usable:<slot_id>"` emitted in HTTP JSON responses.
- **`CapabilityFrustum` / `FogOfWar` / Lean theorem names**:
  - [custody_sign.rs:824, 903](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L824): `CapabilityFrustum`, `hiddenCell_absent`.
  - [core_api.rs:1444, 1521](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L1444): `CapabilityFrustum`, `Fog-of-War (hiddenCell_absent)`.
  - [mmr.rs:2, 807](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/mmr.rs#L2): `rverifies_iff_exact`.
  - [reasons.rs:6, 484](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/reasons.rs#L6): `no_conclusion_from_cycles`, `action_needs_support`.
  - [stitch.rs:1-3](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/stitch.rs#L1-L3): `"3-Way Pushout Projection Stitch & Tip-Evaluated Linear Authority Settlement"`, `"BranchStitch and universal-memory membrane settlement"`.

### 3. Unnecessary / Duplicative Sci-Fi Sidequests
- **`crates/sig-intentions` (`sheaf.rs`, `reasons.rs`, `stitch.rs`, C4 MRO in `c4_law.rs`, on-demand `mmr.rs`)**: ~3,080 lines of sheaf/Van-Gelder-WFS/C4-MRO/pushout-stitch/MMR machinery that either has zero callers (`stitch.rs`, `c4_linearize`, `renew_slot`) or merely re-projects checks (`dissent == 0`, `ratified_by.is_some()`, `approver.is_some()`) already evaluated authoritatively in `sig-store`. Replace with plain workspace readiness queries + one clean, unified glob-overlap checker shared with `ClaimTable`, and delete dead `stitch.rs` and `double_entry.rs` unless actually wired into live accounting/merging.
