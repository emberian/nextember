# 09 — GPT-6.2 Astra Wave-3 Shingle Ledger (Auth, Custody, Delta Proto, Bors & Wish Blinding)

**12 focused Rust tests, 79 TypeScript tests, and 14 Python tests passed.** The Python suite exercised a freshly built Linux `sigd`, including offline attenuation and a live authenticated request. The workspace all-targets check still fails. All edits remain in the shared tree. I posted the results and outstanding defects to `xbus` and made no commit.

## Executive Summary Table

| ID | Category | Exact file:line | Concrete Defect & In-Place Fix | Verification |
|---|---|---|---|---|
| 01 | HARDENING | [capability_token.rs:720](/Users/ember/sig/sig-v2/crates/sig-proto/src/capability_token.rs:720) | Deterministic Biscuit block keys were derivable from public inputs. Derivation now requires the issuer secret and binds the complete grant. Attenuation rejects unexpected rules, and daemon authorization checks every block’s revocation ID. | 2 Rust tests covering distinct grants, attenuation, rotation, expiry, and revocation |
| 02 | SEAM-CLOSED | [custody.rs:640](/Users/ember/sig/sig-v2/crates/sig-proto/src/custody.rs:640) · [governance.rs:95](/Users/ember/sig/sig-v2/crates/sig-proto/src/entities/governance.rs:95) | SSH and WebAuthn verification bind the signer, role, repository, commits, and tree. Workspace signatures now cover attached human evidence. Historical receipts retain their signing bytes. | Real SSH and WebAuthn checks in Rust. Rust, TypeScript, and Python verified the same two-signer OpenSSH receipt |
| 03 | TWIN-DELETED | [lib.rs:24](/Users/ember/sig/sig-v2/packages/sdk-python/src/lib.rs:24) | Replaced Python’s independent Biscuit implementation with bindings to the Rust protocol for issuance, attenuation, sealing, and verification. | 14 Python tests passed, including the live daemon test |
| 04 | BUG-FIX | [entities.rs:667](/Users/ember/sig/sig-v2/crates/sig-proto/src/entities.rs:667) · [portability.rs:418](/Users/ember/sig/sig-v2/crates/sig-store/src/portability.rs:418) | Frame 45 folding rejects identity mismatches, stale sequences, spend regressions, and terminal-state resurrection. Bundle verification requires the historical CAS bodies referenced by document events. | SQLite frame, document, and visibility test passed. MCP protocol spill test recovered the complete JSON |
| 05 | BUG-FIX | [failure_notice.rs:50](/Users/ember/sig/sig-v2/crates/sigd/src/merge_api/failure_notice.rs:50) · [probe_cache.rs:145](/Users/ember/sig/sig-v2/crates/sigd/src/verify_ladder/probe_cache.rs:145) | Merge failure reporting now propagates persistence errors. Build checkouts cannot promote their contents into the shared donor cache. | 4 real-Git tests passed, including a failing singleton, two culprits in five entries, an eight-entry batch, and concurrent main advancement |
| 06 | HARDENING | [wishes.rs:457](/Users/ember/sig/sig-v2/crates/sig-store/src/store/wishes.rs:457) · [wishes_api.rs:549](/Users/ember/sig/sig-v2/crates/sigd/src/wishes_api.rs:549) | Adding a private witness no longer changes the public Wish revision. Verification rechecks the captured witness set, landed commit, and observed verdict transactionally. Public outcomes omit witness text and per-witness counts. | Wish protocol and SQLite lifecycle tests passed |
| 07 | SEAM-CLOSED | [identity_api.rs:193](/Users/ember/sig/sig-v2/crates/sigd/src/identity_api.rs:193) · [account_security.rs:1311](/Users/ember/sig/sig-v2/crates/sigd/src/identity_api/account_security.rs:1311) | Typed the CLI login authorization and credential revocation responses through the handlers and generated clients. Removed the two merge-command `skip_deserializing` fields. | Both operation generators passed `--check` |

## Forensic Notes by Subsystem

- **Auth and custody.** `SigCapV1` survives as a Rust alias for `BiscuitCap`. I found no symmetric-token acceptance path in the audited code. Previously issued deterministic tokens retain their old key material. If any were deployed, retiring the affected issuer key remains outstanding. No live keys were rotated.
- **Protocol and visibility.** The inspected router has one `/runs/{run}/turns` registration. Searches found no `/land-approved`, `VerifiedPartial`, or `SymbolImpactCone` in the audited sources. **15 operations still contain untyped wire fields** across 14 account endpoints and `/views/eval`. The convenor assigned these to the protocol and auth owners. TypeScript money views still clamp values outside JavaScript’s safe-integer range. [Wire decoder](/Users/ember/sig/sig-v2/packages/sdk/src/event-decode.ts:36)
- **Wish and merge-train limits.** The tests establish builder blinding at the store boundary and absence of placeholder frames in the exercised stream. Global sequence gaps and aggregate verification duration remain observable. Zero timing leakage across REST, WebSocket, search, MCP, programs, and bundles remains unverified. Crash/restart recovery also lacks a fault-injection result from this run.

## Deadwood & Twin Deletions

Relative to starting revision `539df3c5`, the Python custody module shrank **372 net LOC**, the daemon WebAuthn module shrank **463 net LOC** as verification moved into `sig-proto`, and donor-cache code shrank **39 net LOC**. These are per-file deltas in the shared tree.

## Verification Commands & Results

| Command or gate | Result |
|---|---|
| Filtered `cargo test --locked` runs for `sig-proto`, `sig-store`, and `sig-vcs` | **12 passed** across Biscuit, custody, shared receipt bytes, Wish, frame 45, CAS spill, and merge train. [Biscuit log](/tmp/shingle3-astra-biscuit-final.log) · [Frame/CAS log](/tmp/shingle3-astra-compact-test.log) · [Merge-train log](/tmp/shingle3-astra-bors-final.log) |
| Prover typecheck and focused Vitest suites | Prover typecheck passed. **12 prover and 67 SDK tests passed.** The full SDK typecheck stopped at a stale generated `program-sources.json` before invoking TypeScript. [Prover](/tmp/shingle3-astra-prover2.log) · [SDK tests](/tmp/shingle3-astra-sdk-cases.log) · [Typecheck](/tmp/shingle3-astra-sdk-final.log) |
| `python -m pytest -q packages/sdk-python` | **14 passed** against the rebuilt daemon using the Linux development sandbox fallback. [Pytest log](/tmp/shingle3-astra-pytest.log) |
| `cargo check --locked --workspace --all-targets --keep-going` | **Failed** on five daemon-test compilation errors in `prompt_completion/nano.rs` involving forbidden `unsafe`, a stale method call, and mismatched money types. This also blocked the daemon-level passkey and MCP spill unit tests. [Workspace check](/tmp/shingle3-astra-check.log) |
| `cargo test --locked -p sigd --test e2e_distributed_auth_and_custody three_layer_distributed_auth_biscuit_and_allowed_signers_custody_e2e` | **Compiled, then failed before its first assertion.** The build host lacked a working OS sandbox and the private-host test daemon refused startup. End-to-end SSH login, rotation, and export remain unverified by this test. [E2E log](/tmp/shingle3-astra-auth-e2e.log) |
