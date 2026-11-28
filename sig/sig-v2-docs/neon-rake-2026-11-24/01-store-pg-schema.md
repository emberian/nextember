# Deep-Rake Systems, Security, Performance & Architecture Audit — Shard 1 (`sig-proto`, `sig-schema`, `sig-store`, `sig-pg`, + `sigd` Outbox/Store Wiring)

**Target:** `/Users/ember/sig/sig-v2` @ `fd0bee78`  
**Scope Audited Line-by-Line (20,539 LOC + `sigd` boundary):**
- [sig-proto/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs), [sig-proto/src/mcp.rs](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/mcp.rs)
- [sig-schema/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-schema/src/lib.rs)
- [sig-store/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/lib.rs), [error.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/error.rs), [cas.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/cas.rs), [links.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/links.rs), [schema.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/schema.rs), [frustum.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs), [search.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs), [portability.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs), [store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs)
- [sig-pg/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/lib.rs), [decider.rs](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/decider.rs), [in_mem.rs](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/in_mem.rs), [sqlite.rs](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/sqlite.rs), [postgres.rs](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/postgres.rs)
- Cross-boundary wiring: [sigd/Cargo.toml](file:///Users/ember/sig/sig-v2/crates/sigd/Cargo.toml), [sigd/src/outbox.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs), [sigd/src/core_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs), [sigd/src/custody_sign.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs), [sigd/src/publish_keygate_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs)

---

## CRITICAL

### C1. `import_workspace` Launders Forged/Unsigned `MergeReceipt`s Under the Target Host's Live Ed25519 Custody Key
- **Files:** [portability.rs:478-516](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs#L478-L516), [portability.rs:875-882](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs#L875-L882), [publish_keygate_api.rs:2205-2220](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L2205-L2220)
- **Root Cause:**
  1. `import_workspace` never cryptographically verifies Ed25519 signatures on imported `MergeReceipt`s, and its `events.jsonl`-vs-`snapshot.json` consistency check ([portability.rs:483-509](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs#L483-L509)) omits `verification_status`, `test_def_blake3`, `run_id`, `task_id`, `conflict_files`, `diagnostic`, `ed25519_pubkey`, and `ed25519_signature`.
  2. Even `sigd`'s HTTP import validator ([publish_keygate_api.rs:2205-2220](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L2205-L2220)) unconditionally accepts `(None, None)` unsigned receipts and only verifies signed receipts against whatever attacker-chosen `pk_hex` sits inside the untrusted bundle.
  3. Then `portability.rs:875-882` blindly wipes the signature fields and signs every imported `MergeReceipt` with the **live host's authoritative workspace Ed25519 custody key**:
     ```rust
     let re_sign_for_host = store.has_receipt_signer();
     for raw_mr in &snap.merge_receipts {
         let mut mr = raw_mr.clone();
         if re_sign_for_host {
             mr.ed25519_pubkey = None;
             mr.ed25519_signature = None;
             store.sign_merge_receipt(&mut mr)?;
         }
     ```
  4. Additionally, `events.effect_json` was already written at [portability.rs:809-826](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs#L809-L826) with the old (null/foreign) signature, causing `events` and `merge_receipts` to immediately diverge on disk.
- **Impact:** Any forged `.sigbundle` claiming `state: Landed`, `epistemic_rank: Decided`, `verification_status: VerificationPassed`, and an arbitrary `merged_oid` is minted a valid Ed25519 custody signature by the receiving host.
- **Fix:** Never re-sign imported receipts under the local host's custody key. Preserve imported `(ed25519_pubkey, ed25519_signature)` verbatim as foreign attestations (or require an explicit trusted-key allowlist / provenance flag marking imported receipts as unverified foreign state), and include `verification_status`, `test_def_blake3`, `run_id`, `task_id`, `ed25519_pubkey`, and `ed25519_signature` in the `events.jsonl` parity check.

---

### C2. `IrreversibleOutbox` Duplicate-Actuation Gate Is Trivially Bypassable via Caller-Supplied `req.nullifier_key`
- **Files:** [outbox.rs:266-289](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L266-L289), [store.rs:4588-4636](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L4588-L4636), [sig-proto/src/lib.rs:888-947](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L888-L947)
- **Root Cause:** `FrozenPublishPayload::freeze` computes the deterministic nullifier over `(ws_id, repo_id, entry_id, source_oid, target_branch, remote_url, open_draft_pr)`, but `outbox.rs:280-285` overwrites `frozen.nullifier_key` with any caller-supplied `[A-Za-z0-9._-]{1,120}` string:
  ```rust
  if let Some(key) = req.nullifier_key {
      if !sig_proto::valid_publish_nullifier(&key) {
          return json_error(StatusCode::BAD_REQUEST, "invalid publication nullifier");
      }
      frozen.nullifier_key = key;
  }
  ```
  In `store.rs:4588-4598`, `claim_or_replay_publish_outbox` checks `compute_publish_payload_blake3(frozen)` (which does **not** cover `nullifier_key`) and syntax-only `valid_publish_nullifier` — it **never** enforces `frozen.nullifier_key == compute_publish_nullifier_key(...)` nor enforces uniqueness on `(ws_id, payload_blake3)` or `(ws_id, repo_id, entry_id, source_oid, target_branch, remote_url, open_draft_pr)`.
- **Impact:**
  1. Sending `nullifier_key: "k1"`, then `nullifier_key: "k2"` for the identical publish request completely bypasses the outbox gate, causing duplicate `git push`es and duplicate GitHub Draft PR creations.
  2. **Cross-frustum existence oracle & DoS:** Because `UNIQUE (ws_id, nullifier_key)` is workspace-global ([schema.rs:404](file:///Users/ember/sig/sig-v2/crates/sig-store/src/schema.rs#L404)), if a hidden repo published with custom key `"rel-1"`, a scoped caller trying `"rel-1"` on a visible repo hits [store.rs:4639-4650](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L4639-L4650) (`404 NotFound("outbox_entry", "rel-1")`) vs `200 OK` if unused — leaking hidden outbox keys AND allowing a scoped principal to pre-squat nullifier keys to block hidden repos.
  3. Furthermore, `export_workspace`/`import_workspace` ([portability.rs:37-51](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs#L37-L51)) completely omits `irreversible_outbox`, wiping all nullifiers on migration.
- **Fix:** Derive `nullifier_key` exclusively on the server via `compute_publish_nullifier_key` (if client idempotency keys are desired, namespace them by `repo_id` or keep a separate `client_op_id` column while retaining `UNIQUE (ws_id, payload_blake3)` / deterministic nullifier uniqueness). Export and import `irreversible_outbox` in `portability.rs`.

---

### C3. `FinalizeMerge` Allows Any Member/Agent to Mutate/Un-Land Already-`Landed` Merges, Re-Sign Receipts, and Land Rejected/Conflicted Merges
- **Files:** [store.rs:2860-2926](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2860-L2926), [store.rs:2570-2579](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2570-L2579), [store.rs:6261-6283](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6261-L6283)
- **Root Cause:** `WorkspaceCommand::FinalizeMerge` in [store.rs:2860-2926](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2860-L2926) performs **zero** actor role/kind check (any `Member` or `AgentOffice` can call it) and **zero** state-machine transition checks:
  ```rust
  let mut receipt = load_merge_tx(&tx, ws_id, &entry_id)?;
  if state == MergeState::Landed {
      check_merge_dissent(&tx, &receipt)?;
      if merged_oid.is_none() { ... }
      verify_two_party_merge_tx(&tx, ws_id, &receipt)?;
  }
  ...
  receipt.state = state;
  receipt.merged_oid = merged_oid;
  ...
  self.sign_merge_receipt(&mut receipt)?;
  ```
- **Impact:**
  1. **Rewrite Landed history:** Once a merge is `Landed`, any member/agent can send `FinalizeMerge { entry_id, state: MergeState::Queued, merged_oid: None, ... }`, wiping `merged_oid`, re-signing the downgraded receipt with the workspace custody key, and then calling `EnqueueMerge` (which only guards `previous.state == MergeState::Landed` at line 2571) to completely overwrite the entry.
  2. **Land a `Rejected`/`Conflict`/`InteractionFailed` merge with arbitrary `merged_oid`:** Moving an approved (`ReadyToLand`, `epistemic_rank = Decided`, `approver_human_id = Some(...)`) merge to `Rejected` or `Conflict` never clears `approver_human_id` or `epistemic_rank`. Later, any member/agent can call `FinalizeMerge { state: MergeState::Landed, merged_oid: Some("attacker_oid") }` — it never checks `receipt.state == MergeState::ReadyToLand` and never calls `validate_oid` on `merged_oid`, stamping a fresh Ed25519 custody signature over `Landed`!
  3. **Dissent bypass on `ApproveMerge` / `FinalizeMerge` / `authorize_and_finalize_merge_landings`:** `check_merge_dissent` ([store.rs:6261-6283](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6261-L6283)) only checks `entry_id`, `run_id`, `task_id`, and `runs.plan_doc_id` — it **never checks dissents filed on `receipt.repo_id` or `receipt.candidate_oid`** (only `authorize_publication` and `claim_or_replay_publish_outbox` check those!).
- **Fix:** Enforce a strict state-transition table in `FinalizeMerge`: forbid leaving `Landed`; require `receipt.state == MergeState::ReadyToLand` before transitioning to `Landed`; restrict `FinalizeMerge` to enrolled `Runner`/`Gate`/`Owner` principals; call `validate_oid` on `merged_oid`; clear `approver_human_id`/`epistemic_rank` on `Rejected`; and include `receipt.repo_id` and `receipt.candidate_oid` in `check_merge_dissent`.

---

### C4. `MergeReceipt::canonical_signing_bytes()` Omits `updated_seq` (and `run_id`/`task_id`/`diagnostic`/`conflict_files`), Defeating Stale-Receipt Replay Defense
- **Files:** [sig-proto/src/lib.rs:1412-1435](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L1412-L1435), [custody_sign.rs:541-608](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L541-L608)
- **Root Cause:** `MergeReceipt::canonical_signing_bytes()` signs 15 fields but **omits** `run_id`, `task_id`, `conflict_files`, `diagnostic`, `created_at_ms`, and **`updated_seq`**. Meanwhile, `POST /v1/w/{ws}/merges/{entry_id}/verify-receipt` ([custody_sign.rs:550-555, 607](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L550-L555)) relies on `supplied.updated_seq < stored.updated_seq` to reject replayed superseded receipts:
  ```rust
  if let Ok(stored) = state.store.get_merge(&ws_id, &entry_id) {
      if supplied.updated_seq < stored.updated_seq {
          stale_supplied = true;
      }
  }
  ```
- **Impact:** An attacker holding a previously signed `ReadyToLand` receipt (for a merge later `Rejected` or superseded at a higher `updated_seq`) simply edits `updated_seq` to `999999999` (and can also forge `run_id`, `task_id`, `diagnostic`, `conflict_files`, `created_at_ms`), leaves `ed25519_signature` untouched, and passes `verify-receipt` with `verified: true, ok: true`.
- **Fix:** Bind `updated_seq`, `run_id`, `task_id`, `conflict_files`, `diagnostic`, and `created_at_ms` into a versioned `SIG-V2-MERGE-RECEIPT-V2\0` canonical signing preimage (length-prefixed binary or full tuple), and verify supplied receipts against the full stored receipt fields rather than trusting an unsigned sequence field.

---

### C5. `derive_merge_verification_status` Ignores `test_def_modified`, `passed == 0`, `origin_trust`, `test_def_blake3`, and `base_oid` (Epistemic Verification Theater)
- **Files:** [store.rs:6333-6386](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6333-L6386)
- **Root Cause:** Despite `sig-proto` advertising strict epistemic binding to `head_oid + test_def_blake3` and `OriginTrust` ([sig-proto/src/lib.rs:15-18, 280-299](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L15-L18)), `derive_merge_verification_status` only extracts `exit_code` and `failed`:
  ```sql
  SELECT json_extract(fact_json, '$.payload.exit_code'),
         json_extract(fact_json, '$.payload.failed')
  FROM facts
  WHERE ws_id = ?1 AND rank = 'observed'
    AND (subject_id = ?2 OR (?3 IS NOT NULL AND subject_id = ?3))
    AND json_extract(fact_json, '$.payload.kind') = 'cone_verify'
    AND json_extract(fact_json, '$.stamp.head_oid') = ?4
  ORDER BY seq DESC LIMIT 1
  ```
  ```rust
  if let Some((exit_code, failed)) = observed_cone {
      return Ok(Some(if exit_code == 0 && failed == 0 {
          VerificationStatus::VerificationPassed
      } else {
          VerificationStatus::VerificationFailed
      }));
  }
  ```
- **Impact:**
  1. A `ConeVerify` fact explicitly flagging **`test_def_modified: true`** (tests tampered with!) is stamped **`VerificationPassed`**.
  2. A `ConeVerify` with **`passed: 0, failed: 0, exit_code: 0`** (0 tests executed) is stamped **`VerificationPassed`**.
  3. **`receipt.test_def_blake3`** is never compared against `stamp.test_def_blake3_hex`, **`receipt.base_oid`** is never compared against `stamp.base_oid`, and **`origin_trust == PeerAttested`** is accepted identically to `VerifiedSandbox`.
  4. `ApproveMerge` ([store.rs:2799-2829](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2799-L2829)) never refreshes `verification_status` at all, keeping whatever stale `None`/`CompositionCleanUnverified` existed at `EnqueueMerge` time.
- **Fix:** Parse the full `WireFact::Observed` struct instead of two `json_extract` fields; require `!test_def_modified`, `exit_code == 0 && failed == 0 && passed > 0`, matching `stamp.base_oid == Some(receipt.base_oid)` and `stamp.test_def_blake3_hex == receipt.test_def_blake3` when pinned, and enforce policy on `origin_trust`.

---

### C6. `CapabilityFrustum` (`FogOfWar`) Bypasses, Fail-Open CAS Reads, Budget/Principal Leaks & Multiple Existence Oracles
- **Files:** [frustum.rs:204-210](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L204-L210), [frustum.rs:250-292](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L250-L292), [frustum.rs:374-442](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L374-L442), [frustum.rs:631-688](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L631-L688), [store.rs:1042-1143](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1042-L1143), [store.rs:3664-3773](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3664-L3773), [store.rs:3949-4112](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3949-L4112), [store.rs:5565-5784](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5565-L5784), [links.rs:181-273](file:///Users/ember/sig/sig-v2/crates/sig-store/src/links.rs#L181-L273), [search.rs:180, 586-646](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L586-L646)
- **Concrete Bypasses & Leaks:**
  1. **Fail-open CAS blob read (`VisibilityGraph::require_blob`, [frustum.rs:434-441](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L434-L441)):**
     ```rust
     if referenced {
         Err(crate::StoreError::NotFound { kind: "blob", id: digest.into() })
     } else {
         Ok(())
     }
     ```
     Any blob in `ws_id`'s CAS not currently referenced by `docs.body_blake3`, `artifacts.blake3_hex`, `merge_receipts.envelope_blake3`, `runs.stream_manifest_sha`, or a historical `doc_upserted` event returns **`Ok(())`**! This exposes: (a) newly uploaded unattached blobs (`PUT /v1/w/{ws}/blobs`), (b) overwritten historical `runs.stream_manifest_sha` blobs, (c) `crdt_snapshot_blake3` / `outcome_blake3` / `test_def_blake3` blobs, and (d) blobs referenced only by `workspace_records`. It also triggers an unindexed full `events` table + `json_each` scan ([frustum.rs:418-420](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L418-L420)) on unreferenced digests, creating a strong timing oracle.
  2. **Zero frustum enforcement on `apply_ledger_leg` ([store.rs:3664-3773](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3664-L3773)), `workspace_records` ([store.rs:3949-4112](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3949-L4112)), and attenuated `Owner` admin ops ([store.rs:1042-1143](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1042-L1143)):**
     - Any non-viewer restricted to `repo_public` can call `apply_ledger_leg` with `run_id: Some("hidden_run")`, confirming existence and mutating `budget_grants`.
     - Because `PrincipalRole::Owner.can_attenuate_to(PrincipalRole::Owner)` is `true` ([sig-proto/src/lib.rs:532](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L532)), a repo-scoped `Owner` can call `revoke_principal` on the root Owner, `revoke_invite` on hidden-repo invites (existence oracle + DoS), and `upsert_budget_grant`.
     - `workspace_records` has **zero** frustum filtering/attribution in `sig-store`; callers must guess how to filter opaque JSON blobs (`campaigns`, `witnesses`, `auditions`, `publications`, `mesh`, `mcp_cursors`, `programs`).
  3. **`budget_grants` & `principals` & forked thread metadata leak hidden activity ([frustum.rs:631-686](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L631-L686)):**
     - `snap.budget_grants` is never filtered and its `updated_seq` feeds directly into `visible_head_seq` ([frustum.rs:680](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L680)); any hidden run spending budget immediately mutates `held_nd`/`settled_nd`/`updated_seq`/`workspace.head_seq` seen by scoped observers.
     - `snap.principals` returns ALL workspace principals; contractors scoped exclusively to hidden repos appear with `allowed_repos: Some({})`, leaking their `principal_id`, `display_name`, `subject`, `role`, and `created_at_ms`.
     - Forked threads whose `parent_thread_id` is hidden scrub `parent_thread_id = None` ([frustum.rs:643-648, 722-728](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L643-L648)) but **forget to scrub `forked_from_msg_seq` and `fork_branch_ref`**, leaking hidden parent length and branch names.
  4. **Global sequence number & `msg_seq` & `outbox_seq` gap oracles ([frustum.rs:672-685, 877](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L672-L685), [outbox.rs:161](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L161)):**
     - Raw global `seq` (`WorkspaceEvent.seq`, `updated_seq`, `created_seq`), per-thread `msg_seq` on mixed threads, and workspace-global `outbox_seq` are exposed un-remapped. Any hidden mutation between visible events creates an observable numeric gap (`10 -> 15`, `msg_seq: 1, 2, 4`, `outbox_seq: 1, 4`).
  5. **Existence oracles via `UNIQUE` constraints, `Create*` returning `404`, `ForkThread`, `links.rs`, and shared OIDs:**
     - `enforce_command_frustum_tx` ([store.rs:5600-5675](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5600-L5675)) never checks uniqueness of `docs.slug`, `tasks.task_key`, `repos.slug`, or synthesized `{thread_id}:m1` `msg_id` -> colliding with a hidden entity's slug/key triggers raw SQLite `UNIQUE constraint failed` (500/409 vs 200 OK).
     - `CreateThread`/`CreateTask`/`RegisterRun`/`PostMessage`/`RecordFact` return `404 NotFound` if a supplied ID collides with a hidden entity vs `200 OK` if absent ([store.rs:5588-5597, 5698-5707](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5588-L5597)).
     - `ForkThread` ([store.rs:5769-5780](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5769-L5780)) returns `200 OK` for `up_to_msg_seq < hidden_msg_seq` and `404 NotFound("thread")` for `up_to_msg_seq >= hidden_msg_seq`, allowing binary search of hidden message positions.
     - `replace_entity_links` ([links.rs:181-273](file:///Users/ember/sig/sig-v2/crates/sig-store/src/links.rs#L181-L273)) resolves `@thread:`, `@doc:`, `@task:`, `@run:`, and 7-hex commit prefixes across the **entire unfiltered workspace**, inserting cross-frustum rows into `entity_links`.
     - `VisibilityGraph::compute` ([frustum.rs:250-292](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L250-L292)) inserts all visible OIDs into `targets`; any `WireFact::Observed` (e.g. `DiffFootprint { files_changed, symbols_touched }`) from a hidden repo sharing a common ancestor/base OID passes `fact_visible`.
  6. **Tantivy Search Global IDF Side-Channel, Internal `ord` Field Injection & Post-Filter Starvation ([search.rs:180, 586-661](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L586-L661), [core_api.rs:690-701](file:///Users/ember/sig/sig-v2/crates/sigd/src/core_api.rs#L690-L701)):**
     - One global in-RAM Tantivy `Index` serves ALL tenants and ALL repos/channels. `score_millis` ([search.rs:637](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L637)) uses cross-tenant, cross-frustum global BM25 IDF — leaking term frequencies from hidden repos AND other workspaces.
     - `QueryParser::for_index` ([search.rs:588](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L588)) accepts user queries targeting the indexed `ord` field (e.g. `ord:[100 TO 200]`), probing the global monotonic `next_ord` counter ([search.rs:326](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L326)) across other workspaces and hidden repos.
     - `core_api.rs:690` fetches `(limit * 8).max(200)` hits BEFORE `filter_search_hits_for_principal`; if >200 hidden entities rank higher, visible results are starved to 0.
- **Fix:**
  - Make `require_blob` **fail closed** (require an explicit visible reference OR a `blob_owners(ws_id, blake3_hex, repo_id, channel, created_by)` table written on `put_blob`).
  - Enforce frustum checks in `apply_ledger_leg`, `revoke_principal`, `revoke_invite`, `upsert_budget_grant`, `replace_entity_links`, and add repo/channel scope columns to `workspace_records`.
  - Scrub `forked_from_msg_seq` & `fork_branch_ref` when `parent_thread_id` is hidden; filter disjoint `principals` and hide/scope `budget_grants` totals.
  - Partition Tantivy indexes per workspace (or strip IDF/BM25 scores from cross-scope hits and add indexed `repo_id`/`channel` filter terms in Tantivy **before** `TopDocs`), and disable field-prefix query syntax (`ord:`, `ws_id:`) or escape user queries.

---

## HIGH

### H1. Global Write Lock Frozen by Double Full-Workspace Snapshot + N+1 Disk CAS Hydration on Every Scoped Command
- **Files:** [store.rs:1477-1486](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1477-L1486), [store.rs:3419-3421](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3419-L3421), [store.rs:5509-5576](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5509-L5576), [store.rs:6720-6732](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6720-L6732)
- **Root Cause:** For any principal with `has_observer_restrictions()`, `apply_command_with_records` acquires `self.writer` (`std::sync::Mutex`) + `BEGIN IMMEDIATE` and then calls `workspace_snapshot_tx` **TWICE** inside the write lock:
  1. `enforce_command_frustum_tx` ([store.rs:1485 -> 5575](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5575)): runs 14 full-table SQLite queries + `query_docs_in_ws` (which does **N+1 SQL queries** + `fs::read` + full BLAKE3 hash of EVERY doc in the workspace from disk CAS!) + allocates 12 `HashSet`s + runs 2 fixed-point loops in `VisibilityGraph::compute`.
  2. `project_command_event` ([store.rs:3419 -> 5518](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5518)): repeats the **entire** 14-table + N+1 disk-CAS snapshot and `VisibilityGraph::compute` a second time before `tx.commit()`.
  3. Same pattern in `register_artifact` ([store.rs:1310](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1310)), `claim_or_replay_publish_outbox` ([store.rs:4600](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L4600)), `get_blob` ([store.rs:1238](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1238)), `project_event_for_principal` ([frustum.rs:701](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L701) — recomputed per event!), and `project_inbox_for_principal` ([frustum.rs:917-918](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L917-L918) — clones the entire `WorkspaceSnapshot` and runs `VisibilityGraph::compute` twice!).
- **Impact:** One scoped user on a workspace with hundreds of docs/messages stalls ALL writes across ALL workspaces in `sigd` for hundreds of milliseconds per request.
- **Fix:** Replace `workspace_snapshot_tx`-based checks with targeted indexed SQL ancestor lookups for the referenced `repo_id`/`thread_id`/`doc_id`/`task_id`/`run_id` (zero CAS doc reads needed for visibility!). Precompute `VisibilityGraph` once per event batch and reuse it inside `project_inbox_for_principal`.

---

### H2. Algorithmic Write-Lock DoS in `replace_entity_links`: `O(HexTokens * (Runs + Merges))` Unindexed Full-Table `LIKE` Scans Inside `BEGIN IMMEDIATE`
- **Files:** [links.rs:26-31, 83-90, 241-272](file:///Users/ember/sig/sig-v2/crates/sig-store/src/links.rs#L241-L272)
- **Root Cause:** For every 7..=40 hex token containing at least one `[a-fA-F]` in any message, doc, or task body, `replace_entity_links` executes two unindexed full-table scans (`LOWER(col) LIKE 'prefix%'`) inside the active SQLite write transaction:
  ```rust
  for oid in citations.oids {
      let prefix_like = format!("{oid}%");
      let mut run_stmt = tx.prepare(
          "SELECT run_id FROM runs WHERE ws_id = ?1
             AND (LOWER(head_oid) LIKE ?2 OR LOWER(checkpoint_oid) LIKE ?2 OR LOWER(base_oid) LIKE ?2)",
      )?;
      ...
      let mut merge_stmt = tx.prepare(
          "SELECT entry_id FROM merge_receipts WHERE ws_id = ?1
             AND (LOWER(candidate_oid) LIKE ?2 OR LOWER(merged_oid) LIKE ?2)",
      )?;
  ```
- **Impact:** A single message or doc containing 5,000 distinct 7-char hex tokens (`a000001`..`a005000`) forces 10,000 full-table scans of `runs` and `merge_receipts` while holding the process-wide `self.writer` Mutex and SQLite `BEGIN IMMEDIATE` write lock.
- **Fix:** Cap extracted OID citations per document/message (e.g., max 64), normalize OIDs to lowercase at write time, add indexed prefix-lookup columns/tables `(ws_id, oid_prefix7, entity_kind, entity_id)`, and scope resolution to caller's frustum.

---

### H3. `authorize_and_finalize_merge_landings_with_records` Mutates Bare Git Refs on Disk BEFORE `tx.commit()`, Risking Irreversible Git/SQLite Split-Brain + Disk Key I/O Inside Write Lock
- **Files:** [store.rs:5062-5165](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5062-L5165), [custody_sign.rs:463-467](file:///Users/ember/sig/sig-v2/crates/sigd/src/custody_sign.rs#L463-L467)
- **Root Cause:**
  1. At [store.rs:5065-5086](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5065-L5086), `self.sign_merge_receipt` calls `load_or_create_workspace_key` (filesystem read/write) inside the SQLite `BEGIN IMMEDIATE` lock.
  2. At [store.rs:5091](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5091), `pre_commit_gate_and_cas()` advances the bare Git repo ref on disk while still inside the uncommitted transaction.
  3. Only **after** the Git ref is permanently advanced on disk do lines 5096-5164 validate `extra_records` (`validate_workspace_record_key` / `validate_workspace_record_payload`), insert `workspace_records`, update `merge_receipts`, insert `events`, and call `tx.commit()`. If ANY of those fail (oversized record, bad key, `SQLITE_FULL`, crash), SQLite rolls back while the Git branch ref remains advanced!
- **Impact:** Bare Git repository HEAD diverges permanently from SQLite `merge_receipts` (`ReadyToLand` in DB, already landed in Git).
- **Fix:** Validate `extra_records` and run all SQL statements (`UPDATE merge_receipts`, `INSERT events`, `INSERT workspace_records`) BEFORE calling `cas_advance_git_ref` (or better: use a two-phase intent/outbox row committed to SQLite before advancing the Git ref, with crash-recovery reconciliation comparing `bare_ref` vs `merge_receipts`). Cache workspace Ed25519 keys in memory instead of reading key files inside `writer_lock`.

---

### H4. Out-of-Order Live Event Broadcasts & Stale Search Index Overwrites After Dropping `writer` Mutex
- **Files:** [store.rs:3420-3447](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3420-L3447), [store.rs:5164-5172](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5164-L5172), [store.rs:587-592](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L587-L592)
- **Root Cause:** `apply_command_with_records` drops `writer` at line 3421 BEFORE updating `HybridSearchIndex` (lines 3423-3445) and emitting to `self.broadcasters` (line 3447):
  ```rust
  tx.commit()?;
  drop(writer);
  for effect in &event.effects { ... let _ = self.index_doc(v); ... }
  self.emit_live_event(&event);
  ```
- **Impact:**
  1. **Search corruption race:** Thread A commits `UpsertDoc(doc_1, rev=2, seq=10)` and drops `writer`; Thread B commits `UpsertDoc(doc_1, rev=3, seq=11)` and indexes `rev=3`; Thread A resumes and runs `index_doc(rev=2)`, **permanently overwriting `rev=3` with stale `rev=2` in search** (and `flush()` writes `synced_seqs = 11`, so restarts will NEVER detect or rebuild it!).
  2. **Out-of-order SSE/WS stream:** Subscribers receive `seq=11` before `seq=10`.
  3. **Swallowed search errors:** `let _ = self.index_*` discards failures while `flush()` still advances `synced_seqs.json`, permanently dropping entities from search across restarts.
- **Fix:** Emit to `broadcasters` (non-blocking channel send) and enqueue search updates with monotonic `(ws_id, seq)` ordering BEFORE releasing `writer` (or tag `HybridSearchIndex` docs with `updated_seq` and reject stale `seq` upserts). Do not advance `synced_seqs` past failed search updates.

---

### H5. `UpdateRunProgress` & `UpdateTaskState` & `ClaimTask` Lack Producer/Assignee Authorization Checks
- **Files:** [store.rs:2173-2260](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2173-L2260), [store.rs:2404-2510](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2404-L2510)
- **Root Cause:**
  - Unlike `BindRunPlanCheckpoint` ([store.rs:3021](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3021)), `UpdateRunProgress` ([store.rs:2404-2510](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2404-L2510)) never verifies `run.producer_id == actor_id || run.runner_node_id == Some(actor_id) || actor.role == Owner`. Any `Member`/`AgentOffice` can hijack any run, bump `attempt_fence` to `i64::MAX` (permanently DoSing the legitimate runner with `StaleAttemptFence`), spoof `head_oid`/`checkpoint_oid`/`state`, or reset `spent_nd` to `0`.
  - `ClaimTask` ([store.rs:2173-2234](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2173-L2234)) allows any member to claim on behalf of any `assignee_id` with `ttl_ms = i64::MAX` (`now_ms.saturating_add(ttl_ms)` permanently locks the task).
  - `UpdateTaskState` ([store.rs:2236-2260](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2236-L2260)) checks neither `claim_fence` nor `assignee_id` — any member can mark another principal's actively leased task `Done`/`Canceled`, stripping its lease.
- **Fix:** Enforce producer/runner/owner authorization on `UpdateRunProgress` and monotonic non-decreasing `spent_nd`; enforce `assignee_id == actor_id || actor.role == Owner` and a sane `MAX_CLAIM_TTL_MS` in `ClaimTask`; require active claim holder or owner in `UpdateTaskState`.

---

### H6. `outbox.rs` Blocking SQLite Write Inside `Drop` on Tokio Worker, Permanent `UncertainReconcileRequired` Wedging, Multi-Handle Corruption & Weak SSRF Filter
- **Files:** [outbox.rs:317-375](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L317-L375), [outbox.rs:326-333](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L326-L333), [outbox.rs:590-599](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L590-L599), [publish_keygate_api.rs:153-184](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L153-L184), [store.rs:418-420](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L418-L420), [store.rs:4733-4748](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L4733-L4748)
- **Root Cause:**
  1. **Blocking `Mutex` + SQLite `BEGIN IMMEDIATE` in `Drop` ([outbox.rs:590-599](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L590-L599)):** If an HTTP client disconnects mid-publish, Tokio drops `PendingPublication` on an async worker thread, synchronously blocking on `store.writer` + SQLite write. `preflight()` ([outbox.rs:317-375](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L317-L375)) also executes synchronous Git subprocess (`verify_local_publish_remote`) and `BareHost` I/O directly on the async worker thread without `spawn_blocking`.
  2. **Unrecoverable wedged outbox state:** Neither `sig-store` nor `sigd` exposes any reconciliation command to transition `uncertain_reconcile_required` -> `actuated` or `failed_pre_effect`. Any restart, client disconnect, or GitHub PR API 5xx after `git push` permanently bricks that `(ws_id, nullifier_key)`.
  3. **Multi-handle DB corruption ([store.rs:418-420](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L418-L420)):** `SqliteWorkspaceStore::open` unconditionally runs `UPDATE irreversible_outbox SET state='uncertain_reconcile_required' WHERE state='committed_pending_actuation'`. Opening a second handle (CLI inspection, backup, test) while `sigd` has an active push immediately kills `sigd`'s live outbox claim, causing `complete_outbox_actuation` to fail after `git push` already succeeded.
  4. **Trivial SSRF & local-path bypass ([outbox.rs:326-333](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L326-L333), [publish_keygate_api.rs:153-184](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L153-L184)):** `trimmed.contains("169.254.169.254")` is bypassed by IPv6 (`[::ffff:169.254.169.254]`, `[::1]`), hex/decimal IPs (`0xa9fea9fe`), `127.0.0.1`, RFC1918 networks, `metadata.google.internal`, DNS rebinding, and arbitrary local filesystem git paths (`GIT_ALLOW_PROTOCOL=file:http:https:ssh` at [outbox.rs:394](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L394)). Moreover, `canon.starts_with(data_dir)` ([publish_keygate_api.rs:178](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api.rs#L178)) compares a canonicalized path against a potentially non-canonical `data_dir` (e.g. macOS `/var` vs `/private/var`), bypassing the private-data-dir guard.
  5. **Stuck `FailedPreEffect` retry ([store.rs:4652-4677](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L4652-L4677)):** `pr_title`, `pr_body`, and `github_repo` are in `payload_blake3` but not `nullifier_key`; after `FailedPreEffect`, a user cannot fix a bad `github_repo`/`pr_title` because the stale `payload_blake3` permanently returns `409 OutboxPayloadMismatch`.
- **Fix:** Run `preflight` and `Drop` fallback on `spawn_blocking` (or detach an owned task with a subprocess timeout); scope crash recovery to a per-process `lease_owner_id`/`pid` rather than blindly clobbering all in-flight rows on `open()`; add an owner-only `reconcile_outbox_entry` API; replace substring SSRF checks with resolved-IP CIDR/loopback/link-local/metadata blocking + canonicalized `data_dir` comparison and disable `file:` protocol unless explicitly enabled for tests.

---

### H7. `u64 as i64` / `usize as i64` Integer Truncation/Sign-Wrap Bugs (`LIMIT -1` DoS, Empty `ForkThread`, `after_seq + 1` Overflow)
- **Files:** [store.rs:3253, 3310](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3253), [store.rs:3876, 3894](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3876), [store.rs:2489, 3079](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2489), [sig-proto/src/lib.rs:122](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L122)
- **Root Cause:**
  1. `event_records_after` ([store.rs:3876](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3876)): `params![ws_id, after_seq as i64, limit as i64]`. Passing `limit > i64::MAX as usize` wraps negative; in SQLite **`LIMIT -1` disables the limit and returns the entire `events` table**. Passing `after_seq = u64::MAX` wraps `seq > -1` (returning all events) and then panics/wraps on `after_seq + 1` at [store.rs:3894](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3894).
  2. `ForkThread` ([store.rs:3253, 3310](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3253)): `up_to_msg_seq = u64::MAX` casts to `-1`, matching 0 messages (`msg_seq <= -1`) and failing SQLite `CHECK (forked_from_msg_seq > 0)` with HTTP 500.
  3. `UpdateRunProgress` ([store.rs:2489](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2489)) & `BindRunPlanCheckpoint` ([store.rs:3079](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3079)): `attempt_fence as i64` / `plan_rev as i64` wrap negative for values `> i64::MAX`, hitting `CHECK (... > 0)` 500 errors.
  4. `Pico::ceil_nano_usd` ([sig-proto/src/lib.rs:122](file:///Users/ember/sig/sig-proto/src/lib.rs#L122)): `(self.0 + 999) / 1_000` uses unchecked `+` and panics on `Pico(i128::MAX)` in debug builds instead of returning `Err(MoneyError::Overflow)`.
- **Fix:** Use `i64::try_from(...)` returning `StoreError::Validation` (HTTP 400) for all user-supplied `u64`/`usize` SQLite parameters, `checked_add(1)` on sequence cursors, and `self.0.checked_add(999).ok_or(MoneyError::Overflow)?` in `Pico::ceil_nano_usd`.

---

### H8. Missing SQLite Indexes Cause Full-Table Scans & `O(N*M)` Correlated Subqueries on Hot Paths
- **Files:** [sig-store/src/schema.rs:410-420](file:///Users/ember/sig/sig-v2/crates/sig-store/src/schema.rs#L410-L420), [store.rs:4255-4313](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L4255-L4313), [store.rs:6250-6254, 6348-6359, 6389-6392](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6250-L6254), [frustum.rs:418-420, 595-599](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L595-L599), [store.rs:3786-3826](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3786-L3826)
- **Root Cause:**
  1. `events` lacks `(ws_id, entity_kind, entity_id, seq)`: `steers_with_event_seq` ([store.rs:4256, 4302](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L4256)) runs a correlated subquery over the entire `events` table per steer message (`O(Steers * Events)`), and `frustum.rs:595-599` scans all `events` per mixed thread.
  2. `facts` lacks `(ws_id, rank, subject_id)` and `(ws_id, seq)`: `unresolved_dissents` (called up to 7× inside `BEGIN IMMEDIATE` in `claim_or_replay_publish_outbox`!), `derive_merge_verification_status`, `merge_support`, and `query_facts_in_ws` (`ORDER BY seq ASC`) scan every fact row and run `json_extract(fact_json, ...)` on each.
  3. `runs` lacks `(ws_id, state)` and `(ws_id, producer_id)` and `(ws_id, task_id)`: `active_scope_collisions` (which also runs an `O(Active^2 * Patterns^2)` nested loop at [store.rs:3813-3826](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3813-L3826)) and `inbox_for_principal` scan all historical runs.
  4. `sig-store/src/schema.rs` is missing all 5 partial `WHERE` indexes defined in `sig-schema` (`idx_principals_active_token`, `idx_messages_pending_steers`, `idx_docs_blocked_dissent`, `idx_tasks_active_claims`, `idx_merges_open_queue`).
- **Fix:** Unify `sig-store` onto `sig-schema`, add indexes `(ws_id, entity_kind, entity_id, seq)` on `events`, `(ws_id, rank, subject_id, seq)` and `(ws_id, seq)` on `facts`, `(ws_id, state)` & `(ws_id, producer_id)` on `runs`, and materialize `dissent_target_id` / `resolved_dissent_id` columns on `facts` instead of runtime `json_extract`.

---

### H9. `token_cache` Never Evicts Rotated Tokens or Refreshes External Revocations
- **Files:** [store.rs:1147-1183](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1147-L1183), [store.rs:5178-5203](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5178-L5203)
- **Root Cause:**
  1. `issue_imported_workspace_owner_token` ([store.rs:5195-5202](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5195-L5202)) overwrites `principals.token_blake3` in SQLite and inserts the new digest into `self.token_cache`, **without removing the previous digest**. Both old and new owner bearer tokens remain accepted until server restart.
  2. `authenticate_token` ([store.rs:1149-1157](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1149-L1157)) trusts `self.token_cache` with zero TTL or DB change-counter (`PRAGMA data_version`) check; any revocation written by another handle/process is ignored forever, while cold-loaded tokens ([store.rs:1160-1182](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1160-L1182)) are never inserted into `token_cache`.
- **Fix:** Read and evict the old `token_blake3` before updating in `issue_imported_workspace_owner_token`; invalidate or revalidate `token_cache` when SQLite `PRAGMA data_version` changes (or give cache entries a short TTL).

---

### H10. `HybridSearchIndex::search()` Takes an Exclusive Write Lock + Tantivy Commit on Read Path; Unbounded RAM Duplication
- **Files:** [search.rs:84-92](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L84-L92), [search.rs:498](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L498), [search.rs:752-767](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L752-L767)
- **Root Cause:**
  1. Every single `upsert` or `remove` sets `tantivy_dirty = true` ([search.rs:393, 431](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L393)). Every subsequent `search()` ([search.rs:498](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L498)) calls `commit_in_ram()`, which takes `self.inner.write()` and runs `writer.commit() + reader.reload()`, blocking all concurrent searches on every write.
  2. Every indexed document is stored **four times in RAM**: `StoredDocRecord.{title, body}`, `combined_raw`, `canon_bytes`, and Tantivy's `Index::create_in_ram`, plus all unigram/bigram/trigram `RoaringBitmap`s — with zero size cap on indexed bodies and full `body.to_lowercase()` heap allocation per candidate in `find_body_offset` ([search.rs:760-764](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L760-L764)).
  3. `clear_workspace` ([search.rs:398-416](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L398-L416)) releases the read lock and then acquires the write lock once per document (TOCTOU + lock thrashing), and `retire()` ([search.rs:96, 100](file:///Users/ember/sig/sig-v2/crates/sig-store/src/search.rs#L96)) uses `.expect()` which poisons `RwLock` permanently on any invariant mismatch.
- **Fix:** Use a disk-backed Tantivy directory + background debounced committer; drop duplicate `combined_raw`/`body` copies (reconstruct snippets from CAS/SQLite only for the final `limit` hits); acquire the write lock once in `clear_workspace`; cap max indexed body length and query token count.

---

## MEDIUM

### M1. Missing Idempotency Handling on `register_artifact`, `upsert_budget_grant`, `apply_ledger_leg` + Non-Evented Mutations Break `events.jsonl` Parity
- **Files:** [store.rs:1257-1294](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1257-L1294), [store.rs:1297-1441](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1297-L1441), [store.rs:3463-3503](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3463-L3503), [store.rs:3594-3773](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3594-L3773), [store.rs:1109](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1109)
- **Root Cause:**
  - `register_artifact`, `upsert_budget_grant`, and `apply_ledger_leg` accept `op_id: &str` and insert into `events (ws_id, actor_id, op_id)` (`UNIQUE`), but never check for an existing `op_id` first — retries fail with 500 SQLite `UNIQUE` constraint errors instead of replaying idempotently.
  - `upsert_budget_grant` ([store.rs:3657](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3657)) and `apply_ledger_leg` ([store.rs:3717](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3717)) persist `effect_json = '[]'` and never broadcast live events.
  - `put_stream_manifest` ([store.rs:1286-1292](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1286-L1292)) mutates `runs.stream_manifest_sha` in a separate non-evented SQLite write (breaking `portability` event parity and leaving an orphaned CAS blob if `register_artifact` fails).
  - `expire_task_claims` ([store.rs:3463-3503](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3463-L3503)) mutates `tasks` with N+1 queries without updating `head_seq`, `updated_seq`, `events`, or broadcasting live events.
  - `revoke_principal` ([store.rs:1109](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L1109)) builds `op_id = format!("revoke_principal:{target_principal_id}:{now_ms}")`, colliding with 500 `UNIQUE` error if invoked twice in the same millisecond.
- **Fix:** Route `register_artifact`, `upsert_budget_grant`, `apply_ledger_leg`, `put_stream_manifest`, and `expire_task_claims` through the idempotent event log with concrete `WorkspaceEffect` variants and UUID-salted internal `op_id`s.

---

### M2. `verify_fact_id` & `insert_fact_tx` Allow Preimage Collision/Overwrite Across Actors and Omit `support` / `ws_id`
- **Files:** [store.rs:2841-2850](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2841-L2850), [store.rs:6232-6247](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6232-L6247), [store.rs:6406-6443](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6406-L6443), [store.rs:6636-6655](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6636-L6655)
- **Root Cause:**
  - `verify_fact_id` accepts bare `FactId::compute(payload)` without `subject_id`/`stamp`/`approver_id`/`support`/`ws_id`. Two distinct `Observed` `ConeVerify` runs with identical counts collide on the same `fact_id`, and `WireFact::Decided.support` can be tampered with without invalidating `id`.
  - `decision_effect` ([store.rs:6239](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6239)) computes `FactId::compute(&payload)` without `approver_id`, diverging from `ApproveMerge` ([store.rs:2841](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2841)) and `sig-pg` ([decider.rs:1840](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/decider.rs#L1840)).
  - `insert_fact_tx` ([store.rs:6639](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6639)) uses `ON CONFLICT(ws_id, fact_id) DO UPDATE SET issuer_id=..., fact_json=..., seq=...`, silently overwriting prior facts on collision (breaking immutability and causing `portability.rs` import failure if `events` records two facts with the same `fact_id`).
- **Fix:** Bind `(ws_id, subject_id, issuer_or_approver_id, stamp_or_support, payload)` into a single canonical `FactId` preimage and remove `ON CONFLICT DO UPDATE` from `insert_fact_tx`.

---

### M3. `RatifyPlan` Missing Same-Human Subject Check & Two-Party Bypass via Unnormalized `subject` / Shared `AgentOffice` Subject
- **Files:** [store.rs:2937-2942](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2937-L2942), [store.rs:973](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L973), [store.rs:2774, 6324](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2774)
- **Root Cause:**
  - `RatifyPlan` ([store.rs:2937](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2937)) only checks `doc.updated_by == actor_id`, never checking `author.subject == actor.subject`.
  - `redeem_invite` ([store.rs:973](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L973)) stores raw `req.subject` without trimming or case-folding, so `"ember"` and `"Ember"` or `"ember "` bypass `UNIQUE (ws_id, kind, subject)` and the exact-string `subject == actor.subject` check in `ApproveMerge` / `verify_two_party_merge_tx`.
  - `ApproveMerge` ([store.rs:2774](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2774)) checks `issuer_principal.kind == PrincipalKind::Human && issuer_principal.subject == actor.subject`; an `AgentOffice` principal sharing the same `subject` as a human (`UNIQUE (ws_id, kind, subject)` allows both!) lets that human self-approve their own agent's merges/plans.
- **Fix:** Canonicalize `subject` (`trim().to_ascii_lowercase()`) on creation/redemption, enforce subject distinctness in `RatifyPlan`, and track `owner_human_id` on `AgentOffice` principals so an agent's owning human cannot be the sole second-party approver.

---

### M4. Shell Command Injection in `sig-proto::mcp::render_mcp_config`
- **Files:** [sig-proto/src/mcp.rs:372-388](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/mcp.rs#L372-L388)
- **Root Cause:**
  ```rust
  McpConfigHarness::Claude => format!(
      "claude mcp add --transport http sig \"{endpoint}\" --header \"Authorization: {auth_val}\""
  ),
  McpConfigHarness::Codex => format!(
      "SIG_TOKEN=\"{}\" codex mcp add sig --url \"{endpoint}\" --bearer-token-env-var SIG_TOKEN",
      token.trim()
  ),
  ```
  `server_url`, `ws_slug_or_id`, and `token` are interpolated inside double-quoted shell strings without escaping `"`, `$`, `` ` ``, `\`, or newlines.
- **Fix:** Use POSIX single-quote escaping (`'...'` replacing `'` with `'\''`) and reject control characters / whitespace in `server_url`, `ws_slug_or_id`, and `token`.

---

### M5. `portability.rs` Concurrency Race, Pre-Commit CAS Orphan Pollution, & Unbounded Bundle Reads
- **Files:** [portability.rs:219-263](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs#L219-L263), [portability.rs:309-393, 941-949](file:///Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs#L941-L949), [store.rs:2010](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2010), [cas.rs:127-135, 193-196](file:///Users/ember/sig/sig-v2/crates/sig-store/src/cas.rs#L127-L135)
- **Root Cause:**
  1. `export_workspace` releases `store.writer_lock()` at line 230 BEFORE calling `store.cas().list_workspace_blobs(ws_id)` at line 252, racing concurrent writes.
  2. `import_workspace` reads every blob twice from disk (once at line 379, again at line 943 **inside `BEGIN IMMEDIATE`**), writes CAS files + `.ws_acl` markers BEFORE `tx.commit()` (leaving orphaned workspace ACL grants on rollback), and performs unbounded `fs::read` on `snapshot.json` / `events.jsonl` / blobs.
  3. `UpsertDoc` ([store.rs:2010](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2010)) likewise writes CAS blobs + `.ws_acl` before `INSERT INTO docs` / `tx.commit()`.
  4. `CasBlobStore::write_physical_and_acl` ([cas.rs:127](file:///Users/ember/sig/sig-v2/crates/sig-store/src/cas.rs#L127)) reads the entire existing blob into RAM on every duplicate `put`, and `verified_len_in_workspace` ([cas.rs:193-196](file:///Users/ember/sig/sig-v2/crates/sig-store/src/cas.rs#L193-L196)) buffers the entire blob in RAM just to verify length.
- **Fix:** Hold read consistency (or filter exported blobs strictly to digests referenced by `snapshot`) during export; stream-hash blobs in `CasBlobStore` using a fixed 64 KiB buffer; stage imports with cleanup on rollback and enforce max file/bundle byte budgets.

---

### M6. `store.rs` Minor Edge Cases & Validation Gaps
- **Files:** [store.rs:2013-2026](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2013-L2026), [store.rs:2558-2739](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2558-L2739), [store.rs:3220-3338](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3220-L3338), [store.rs:617-620](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L617-L620), [store.rs:3781-3828](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3781-L3828)
- **Details:**
  - `UpsertDoc` never checks `unresolved_dissents(doc_id)` on initial creation (if dissent predated doc creation, `plan_status` stays `NULL` instead of `blocked_by_dissent`), and none of `RegisterRepo`, `CreateThread`, `PostMessage`, `UpsertDoc`, `CreateTask`, `RegisterRun`, `EnqueueMerge` validate non-empty IDs/slugs or hex OIDs (`base_oid`/`candidate_oid` in `EnqueueMerge` accept arbitrary strings).
  - `ForkThread` copies messages with `msg_id = format!("{fork_thread_id}:m{seq_no}")` without checking collisions against `UNIQUE(ws_id, msg_id)` and without rebuilding `entity_links` on copied messages.
  - `flush()` ([store.rs:617-620](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L617-L620)) writes `synced_seqs.json` non-atomically (`fs::write` instead of write-tmp + fsync + rename).
  - `active_scope_collisions` ([store.rs:3786-3828](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3786-L3828)) ignores `touched_symbols_json` (despite `sig_claim_scope` MCP tool advertising *"FileOverlap & SymbolOverlap collisions"* at [mcp.rs:244](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/mcp.rs#L244)) and hardcodes SQLite wall-clock `unixepoch('subsec')*1000` instead of taking `now_ms`.
  - `AuthorizedMergeLanding` ([store.rs:144-147](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L144-L147)) carries dead `ed25519_pubkey`/`ed25519_signature` fields unconditionally overwritten at [store.rs:5072-5073](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5072-L5073).

---

## ARCHITECTURAL / UNWIRED

### A1. `sig-pg` (4,604 LOC) Is 100% Unwired Orphan Code + Implements an Incompatible Second SQLite Store
- **Files:** [Cargo.toml:9-10, 38-39](file:///Users/ember/sig/sig-v2/Cargo.toml#L9-L10), [sigd/Cargo.toml:1-46](file:///Users/ember/sig/sig-v2/crates/sigd/Cargo.toml#L1-L46), [sig-pg/src/decider.rs](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/decider.rs), [sig-pg/src/sqlite.rs](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/sqlite.rs), [sig-pg/src/postgres.rs](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/postgres.rs)
- **Findings:**
  - `sig-pg` has **ZERO** dependents anywhere in the workspace (`sigd` hardcodes `sig_store::SqliteWorkspaceStore` everywhere).
  - There are literally **TWO completely separate SQLite store implementations** in the repo: `sig_store::SqliteWorkspaceStore` ([store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs), 7,021 LOC) and `sig_pg::SqliteAuthority` ([sqlite.rs](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/sqlite.rs), 1,162 LOC).
  - **Wire & storage incompatibility between `sig-store` and `sig-pg`:**
    | Dimension | `sig-store` (`SqliteWorkspaceStore`, live in `sigd`) | `sig-pg` (`CommandDecider` + `SqliteAuthority` + `PostgresEventAuthority`, unwired) |
    |---|---|---|
    | Command surface | 21 `WorkspaceCommand` variants + artifacts, tasks, runs, budgets, ledger, invites, outbox, `workspace_records`, CAS, Tantivy search | 12 `AuthorityCommand` variants only — missing Tasks, Runs, Artifacts, Budgets, Ledger, Invites, Outbox, `workspace_records`, CAS, Search |
    | `events.effect_json` | `sig_proto::WorkspaceEffect` (`PrincipalUpserted(Principal)`) | Separate `ProjectionEffect` (`PrincipalUpserted { principal, token_blake3 }`) — incompatible JSON |
    | `messages.msg_seq` | Dense per-thread `1, 2, 3...` ([store.rs:5838](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5838)) | Global workspace `head_seq` ([decider.rs:874, 927](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/decider.rs#L874)) |
    | `docs.body_md` | Disk CAS `blobs/` ([store.rs:2010](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2010)) | Full `events` table scan + JSON parse on **every** command/snapshot ([postgres.rs:830-846](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/postgres.rs#L830-L846), [sqlite.rs:701-716](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/sqlite.rs#L701-L716)) |
    | `principals.token_blake3` | Random 256-bit secret token ([store.rs:5307](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L5307)) | **Zero-entropy predictable hash** `blake3("sig_tok_v2:{ws_id}:{principal_id}")` ([decider.rs:1579-1583](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/decider.rs#L1579-L1583)) |
    | `FactId` preimage | `FactId::compute(&payload)` on `RatifyPlan`/`ResolveDissent` ([store.rs:6239](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L6239)) | `FactId::compute(&(approver_id, &payload))` ([decider.rs:1840](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/decider.rs#L1840)) |
  - **Serious bugs inside `sig-pg` itself if anyone tried to wire it up:**
    1. **O(Events + FullWorkspace) per command + global `Mutex<Client>` ([postgres.rs:44, 173, 830-846](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/postgres.rs#L44)):** Holds a single `tokio::sync::Mutex<Client>` AND a `FOR UPDATE` row lock across 9 full-table queries + a full `events` table scan on EVERY single command; uses `NoTls` ([postgres.rs:52](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/postgres.rs#L52)) and silently discards connection errors (`let _ = connection.await;`).
    2. **Partial `ON CONFLICT DO UPDATE` drift ([postgres.rs:494-500, 563-572, 723-741](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/postgres.rs#L723-L741), [sqlite.rs:303-309, 364-373, 503-521](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/sqlite.rs#L503-L521)):** Omits `run_id`, `task_id`, `test_def_blake3` on `merge_receipts`; `repo_id`, `kind` on `threads`; `kind`, `subject`, `pubkey_ed25519`, `token_blake3` on `principals` — diverging from `InMemAuthority`.
    3. **`EnrollScopedPrincipal` skips role effect-class clamping ([decider.rs:686-752](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/decider.rs#L686-L752)):** Unlike `EnrollPrincipal` ([decider.rs:660-663](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/decider.rs#L660-L663)), allows enrolling a `Viewer` with `EffectClass::IrreversibleActuation`.
    4. **`Projector::apply_event` sequence reset bug ([decider.rs:1509](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/decider.rs#L1509)):** `if seq != 1 && seq != state.workspace.head_seq + 1` allows re-applying `seq == 1` when `head_seq > 1`, resetting `head_seq` back to `1`.
    5. **Cross-tenant slug oracle under PG19 RLS ([postgres.rs:103-117](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/postgres.rs#L103-L117)):** Global `UNIQUE (slug)` on `workspaces` leaks existence of other tenants' slugs via SQLSTATE `23505`.
- **Fix:** Either delete `sig-pg` until a real backend trait (`WorkspaceStore`) is extracted from `sig-store` covering all 21 commands + CAS + outbox + budgets + connection pooling (`deadpool-postgres` + TLS), or replace `sig-store`'s SQL layer with a unified backend trait so there is strictly one command decider and one SQLite implementation.

---

### A2. `sig-schema` (1,742 LOC) Is Also Completely Unwired from `sig-store` & `sigd` — Already Suffering Live Schema Drift
- **Files:** [sig-schema/src/lib.rs:1-4, 291-315, 1109, 1261-1295, 1740](file:///Users/ember/sig/sig-v2/crates/sig-schema/src/lib.rs#L1-L4), [sig-store/Cargo.toml](file:///Users/ember/sig/sig-v2/crates/sig-store/Cargo.toml), [sig-store/src/schema.rs:23-432](file:///Users/ember/sig/sig-v2/crates/sig-store/src/schema.rs#L23-L432)
- **Findings:**
  - `sig-schema` claims to be the *"Single-source typed `TableDef` relational AST & deterministic wire/DDL codegen for all 17 SIG Workspace tables ... zero `.replace()` string hacks"* (doc comments still say 17 tables in 6 places despite having 18 tables).
  - **Only `sig-pg` depends on `sig-schema`.** Neither `sig-store`, `sigd`, nor any TypeScript build script calls `sig-schema` (`emit_typescript_row_interfaces()` has 0 callers outside unit tests).
  - `sig-store/src/schema.rs` hardcodes its own 400-line `SCHEMA_DDL` string AND still runs the exact `.replace(" INTEGER", " BIGINT").replace(") STRICT;", ");")` hack ([schema.rs:425-432](file:///Users/ember/sig/sig-v2/crates/sig-store/src/schema.rs#L425-L432)).
  - **Live divergence:**
    1. `workspaces` in `sig-store/src/schema.rs:32-35` has 4 budget columns (`budget_cap_nd`, `budget_settled_nd`, `budget_held_nd`, `budget_cap_configured`) **completely missing** from `sig-schema/src/lib.rs:291-315`.
    2. 5 partial `WHERE` indexes (`idx_principals_active_token`, `idx_messages_pending_steers`, `idx_docs_blocked_dissent`, `idx_tasks_active_claims`, `idx_merges_open_queue`) exist in `sig-schema` and are **missing** from `sig-store/src/schema.rs`.
    3. `CHECK (length(trim(ws_id)) > 0)` is on all 18 tables in `sig-schema`, but only on 2 tables (`workspace_records`, `irreversible_outbox`) in `sig-store/src/schema.rs`.
- **Fix:** Add `sig-schema` as a dependency of `sig-store`, move the 4 `workspaces` budget columns into `sig-schema::SIG_TABLES`, delete the hardcoded `SCHEMA_DDL` and `.replace()` `postgres_ddl()` in `sig-store/src/schema.rs`, and generate both SQLite and PG19 DDL from `sig-schema` alone.

---

## JARGON LEAKS & WORKSHOP-COLLAGE / SCI-FI SIDEQUESTS (SHARD 1)

*(Scanned for all listed terms across `sig-proto`, `sig-schema`, `sig-store`, `sig-pg`; `c4_law`, `C4ScopeAttenuation`, `SupportSheaf`, `eclosion`, `shikka`, `Multiverse`, `obend`, `svenvs`, `fable`, `neon`, `hydrogen`, `tokeman` had 0 hits inside these 4 crates. Exact hits found below:)*

| Category | Location | Exact Snippet / Identifier | Action |
|---|---|---|---|
| **Leaked internal model & doc name** | [sig-proto/src/lib.rs:435](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L435) | ``/// Four distinct attachment boundaries (`02-codex-astra-reality-and-store-critique.md` §1.1).`` | Strip internal doc filename & `astra` codename from public rustdoc. |
| **Leaked internal model name** | [sig-store/tests/astra_common_ground_and_blindspots.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/tests/astra_common_ground_and_blindspots.rs) | Filename `astra_common_ground_and_blindspots.rs` | Rename test file (e.g. `common_ground_and_blindspots.rs`). |
| **Leaked internal model names & swarm jargon** | [sig-store/tests/tooth_store.rs:84, 92, 659, 1062](file:///Users/ember/sig/sig-v2/crates/sig-store/tests/tooth_store.rs#L84) | ``#1 (`gpt-6.2-astra` Durable Retry & Conflict)``, `"astra-retry"`, `"compiled crate shard {i}"`, `model_id: Some("gemini-4-carbon")` | Replace with generic fixture strings (`"retry-ws"`, `"crate-a"`, `"test-model"`). |
| **Internal ledger shard jargon** | [sig-store/src/store.rs:3573](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L3573) | ``/// Persists live `UnifiedShard` `settled_spent` and `open_reserved` totals on `workspaces`.`` | Rename to plain budget ledger terminology. |
| **Game/sci-fi jargon for ABAC** | [sig-proto/src/lib.rs:596](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L596), [sig-store/src/frustum.rs:1](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L1), [sigd/src/outbox.rs:183](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L183), [sig-pg/src/decider.rs:12](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/decider.rs#L12) | `CapabilityFrustum`, `frustum`, `FogOfWar` / `Fog-of-War` (40+ refs across all 4 crates) | Rename to `AccessScope` / `scope_filter` — plain ABAC terminology matching actual repo/channel allowlists. |
| **Crypto/ZK jargon for outbox idempotency** | [sig-proto/src/lib.rs:802, 922-947](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L922-L947), [sig-schema/src/lib.rs:1110-1119](file:///Users/ember/sig/sig-v2/crates/sig-schema/src/lib.rs#L1110-L1119), [sigd/src/outbox.rs:1-14](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L1-L14) | `IrreversibleOutbox`, `nullifier_key`, `nul_...` | Plain `publish_outbox` + server-derived `idempotency_key` (and close C2 bypass). |
| **Sci-fi / branding jargon** | [sig-proto/src/lib.rs:10, 498](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs#L10), [sig-store/tests/tooth_store.rs:749-754](file:///Users/ember/sig/sig-v2/crates/sig-store/tests/tooth_store.rs#L749-L754) | `"Everything-Store" + Fluid Loom`, `rfcs/fluid-loom` | Replace with plain workspace event-store docs. |
| **Layering leak (`sigd` persona in `sig-store`)** | [sig-store/src/frustum.rs:204-210](file:///Users/ember/sig/sig-v2/crates/sig-store/src/frustum.rs#L204-L210) | `.strip_prefix("receipt_msg_navi_")` | Remove hardcoded `navi` artifact prefix from `sig-store`; link receipt artifacts properly via FK (`message_id` column). |
| **Sidequest bleed into core schema** | [sig-schema/src/lib.rs:1091](file:///Users/ember/sig/sig-v2/crates/sig-schema/src/lib.rs#L1091), [sig-store/src/schema.rs:372](file:///Users/ember/sig/sig-v2/crates/sig-store/src/schema.rs#L372) | `witnesses, auditions` in `workspace_records` doc (backing `multiverse_witness_api.rs`) | Scope extension records explicitly or strip unused multiverse sidequest collections. |
