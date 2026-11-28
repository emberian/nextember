# Audit: D1 (`slot-17` @ `a51fe07`) and D2 (`slot-18` @ `9c31081`)

Read-only; nothing was built or run. Paths are relative to each slot root. The two branches fork from the same base (`c65e2fa`), so D2 does not contain D1.

**Verdict:** D1 is mostly an honest deletion with one dead trio and one unwired matcher. D2 added a sixth credential format instead of collapsing five, and its verifier has holes that must be fixed before any producer is switched to it.

---

## D1 — `slot-17`

### 1. Unwired gaps

The original suspicion is half right. `ReleaseGate` is live for candidate binding and two-party approval, but its dissent half is dead.

- **Live:** `submit`/`approve`/`release_expected` run inside the landing transaction (`crates/sigd/src/merge_api.rs:1174-1176`, `1536-1551`, `2399-2408`, `2528-2537`; `crates/sigd/src/custody_sign.rs:764-833`).
- **Dead:** `file_dissent`, `resolve_dissent`, `authorize`, `ReleaseCmd::{FileDissent,ResolveDissent}`, `open_dissents`, and `DissentBlocked` (`crates/sig-ledger/src/release.rs:95-98,131-132,168-177,411-467,527-537,570-579`). The only callers are `crates/sig-ledger/tests/real_ledger_properties.rs:261-286`. In production `open_dissents` is always empty.
- **`authorize` is a one-line alias** of `release_expected` (`release.rs:529-537`).
- **Real dissent enforcement lives in three other places:**
  - `check_merge_dissent` + `verify_two_party_merge_tx`, in-transaction and authoritative (`crates/sig-store/src/store.rs:3861,3868,5025-5083`).
  - `verify_commit_time_dissent_and_two_party`, an out-of-transaction pre-check (`merge_api.rs:553-687`, called at `1344` and `2303`).
  - The policy-input check at `merge_api.rs:1359`.
- **The gate's dissent model cannot express real dissents.** It is keyed by `entry_id`, while real dissents target eleven lineage ids (run, task, thread, doc, oids: `merge_api.rs:584-613`). A dissent filed before `submit` returns `Unknown` and is lost (`release.rs:427-430`).
- **`path_matches_glob` has zero production callers** (`crates/sig-ledger/src/claims.rs:872`; tests only).
- **The DFA prover does not decide HTTP claims.** `ClaimTable` still uses the heuristic `scope_globs_overlap` (`claims.rs:303,495`). The DFA only decorates the 409 with a witness (`crates/sigd/src/core_api.rs:2486-2491`, `.ok().flatten()`).

**Wiring plan (recommended):** keep the fact log as the single source of dissent truth.
1. Delete the stored dissent set and the trio from the gate.
2. Have `release_expected` take the unresolved-dissent ids as an argument, computed in-transaction by `check_merge_targets`.
3. Delete `verify_commit_time_dissent_and_two_party` and the `1359` check; the in-transaction check supersedes them.
4. Make `ClaimTable::acquire` call the DFA (heuristic only on `Err`), so the witness and the decision cannot disagree.

### 2. Bloat and twins

- **Seven glob matchers besides the new one:**
  - `crates/sigd/src/run_token.rs:411` (the actual push jail)
  - `crates/sigd/src/views_api.rs:266`
  - `crates/sig-cli/src/guard_cmd.rs:102`
  - `crates/sig-cli/src/go.rs:743`
  - `crates/sig-analyze/src/erosion.rs:1437`
  - `crates/sigd/src/sprint_api.rs:610` (overlap function used as a matcher)
  - `claims.rs:738` (`seg_intersects`)
- **Unresolved-dissent scan re-implemented about nine times:**
  - `crates/sig-store/src/decider.rs:97`
  - `crates/sig-store/src/readiness.rs:362-421`
  - `merge_api.rs:559-634`
  - `crates/sigd/src/discussions_api.rs:908,5212`
  - `crates/sigd/src/veteran_api.rs:821`
  - `crates/sigd/src/programs_api.rs:3487`
  - `crates/sigd/src/navi_api.rs:383`
  - `crates/sig-cli/src/guard_cmd.rs:349`
  - `crates/sig-cv/src/veteran.rs:1864`
- **Leftover proof tooling:**
  - `scripts/ci-local.mjs:8-11,61,100,416-422,765,1008` still carries the Dafny/Z3 stage flags and report for the deleted `scripts/golden/prove.mjs`. I did not confirm whether the spawn itself remains.
  - `scripts/golden/lib/steps.mjs:920` still has `findZ3`.
  - `/prover` redirects remain at `apps/web/src/runtime/router.ts:131` and `apps/web/src/site-home/lazy.tsx:71`.
  - Three docs under `docs/` still mention it.
- **Clean:** no `sig prove` CLI, intentions route, or type survives. `packages/prover` (874 LOC) is now just the Ed25519 custody verifier, which is legitimate.

### 3. Bugs

| # | Where | Issue |
|---|---|---|
| 1 | `merge_api.rs:221`, `257-265` | Landing-intent recovery swallows a gate refusal (`if let Ok`) and falls back to no gate at all if the gate fails to load. The store marks the merge `Landed` while the gate record stays un-released. |
| 2 | `merge_api.rs:1555,2539`; `store.rs:319` | The whole gate is one JSON record with a 4 MiB cap and is never compacted. Every landing reserialises it; at the cap, every landing in the workspace is refused. |
| 3 | `mcp_http.rs:831-836` vs `claims.rs:303` | MCP uses the DFA as decider; HTTP uses the heuristic. The same glob pair can get different answers. |
| 4 | `real_ledger_properties.rs:344` | The proptest asserts nothing when the DFA says disjoint and the heuristic says overlap, which is the one case that matters. |
| 5 | `release.rs:420-425,448-454,434` | If the trio is kept: dissenter and resolver ids are discarded (anyone can resolve), and a dissent after `Approved` does not invalidate the approval. |
| 6 | `core_api.rs:2486` | Two dense DFA builds (2 MiB limit each, 8 KB globs) per conflict response, apparently while holding the claims guard. |

---

## D2 — `slot-18`

### 1. Unwired gaps

Confirmed: nothing in a live flow mints or consumes `sig_cap_`.

- **`sig token` is hidden** (`crates/sig-cli/src/main.rs:554`).
- **`sig wrap`** mints `runs/{run}/scoped-token` and hard-requires the `sig_rtok_` prefix (`crates/sig-cli/src/wrap.rs:400,754-768`).
- **`sig go`** has no minting of its own; it only forwards `SIG_KEYGATE_TOKEN` (`crates/sig-cli/src/go.rs:287-296`).
- **Daemon producers** all still mint legacy tokens:
  - `crates/sigd/src/step_runner.rs:466` (`kgm_`)
  - `crates/sigd/src/cloud_dispatch.rs:1212` (`kgm_`), `1300` (`sig_rtok_`)
  - `crates/sigd/src/publish_keygate_api.rs:788` (`kgm_`)
  - `crates/sigd/src/run_token.rs:1210` (`sig_rtok_`)
- **`ProgramHost`:** no token minting found in `crates/sig-programs/src/host.rs`.
- **`AttachHarnessDrawer`** hands out the raw session token (`apps/web/src/components/AttachHarnessDrawer.tsx:32-55`).
- **Worker** still trusts a JSON `lease_fence` (`crates/sig-cli/src/worker.rs:1594`); nothing verifies a `sig_wlease_`.
- **Keygate does not understand `sig_cap_`.** Sigd translates it into a freshly minted `kgm_` on every new tag (`crates/sigd/src/cap_auth.rs:1088-1125`).

**Wiring plan, in order:**
1. Fix bugs 1–4 below first.
2. Swap the token inside `mint_run_scoped_token_handler` to a `RunBound` SigCap and relax `wrap.rs:767`. That is one server change and every `sig wrap` flow moves.
3. Make the keygate verify SigCap natively, then mint SigCap at `step_runner.rs:466`, `cloud_dispatch.rs:1212`, and `publish_keygate_api.rs:788`. Delete the bridge.
4. Have the drawer call `mintCapabilityToken` with a TTL and effect cap.
5. Have the job-lease endpoint emit `sig_wlease_` for real jobs, and verify it in `execute_leased_job_isolated` against a pinned workspace pubkey.

### 2. Bloat and twins

- **Three macaroon implementations now exist.** `crates/sig-exec/src/macaroon.rs` (1246 LOC) already has `RootId{issuer,key_epoch,nonce}`, chained BLAKE3 caveats, and `spend_scopes` via `derive_key` (`:609-613,693,765-787`). `SigCapV1` is a near-copy; `run_token.rs` is the third. Pick one codec.
- **Bridge:** `cap_auth.rs:868-1211` (about 340 LOC) disappears once the keygate verifies SigCap.
- **Duplicates inside `cap_auth.rs`:**
  - The MAC is verified twice (`86-103`, then `165-167`); `blake3::Hash` equality is already constant-time.
  - The TTL clamp block is pasted three times (`536-550`, `704-718`, `810-824`).
- **`packages/sdk/src/capability-token.ts` (837 LOC):**
  - Hand-rolled base64 (`116-181`).
  - Another glob matcher (`790-837`).
  - Root-key `mintCapabilityTokenOffline` exported from the public SDK (`676`).
  - Client-side `evaluateCapCaveats` (`521`) duplicating what `/tokens/mint` already returns as `effective`.
- **Smaller items:**
  - `EffectClass::ReadOnly` alias (`crates/sig-proto/src/lib.rs:563-565`).
  - Serde derives on every token struct add a second (JSON) encoding.
  - `capability_token.rs` reaches "434 LOC" by packing statements onto single lines.

### 3. Bugs

The binary framing itself is sound: length-prefixed, canonical re-encode check (`capability_token.rs:152`), trailing-byte rejection, and domain separation. The problems are in the semantics.

| # | Sev | Where | Issue |
|---|---|---|---|
| 1 | High | `crates/sigd/src/state.rs:1368`; `cap_auth.rs:394-398,417-448` | `authenticate_mutator` used to refuse any caveated token; it now refuses only `RunBound` ones. A cap with `ScopeGlobs`, `AllowedRefPrefix`, or `MaxSpendNd` passes about 60 workspace-wide endpoints with those caveats dropped. A cap with only `MaxSpendNd`/`MaxEffect` yields `caveats = None`, so guards like the invite check (`core_api.rs:356`) never fire. Kind stays `Human`, so an agent holding a human's attenuated cap can approve merges, resolve dissent, and mint discharges. |
| 2 | High | `cap_auth.rs:270-274,665-761` | `action_blake3` is never bound to a request. The verifier compares the caveat's bytes to the discharge's bytes. A discharge unlocks every use of the token until expiry (1 h default, 30 d max). The mint blind-signs caller-supplied hex with the workspace key, not a human key. The self-discharge check is by `principal_id`, not subject (`284`). |
| 3 | High | `cap_auth.rs:516-523,552-567,893-897`; `capability_token.rs:166` | `MaxSpendNd` is not conserved. `/tokens/mint` re-roots with a fresh nonce while copying caveats, so every spend-scope id changes and an exhausted token re-mints into a fresh budget. The shards are an in-process static, so a restart also resets them, and they are never evicted. |
| 4 | High | `cap_auth.rs:995-1007,1091-1113`; `publish_keygate_api.rs:712` | Legacy keygate credentials require `Owner`. The bridge requires only a non-viewer. `GrantId` is checked for existence, not entitlement. With no `GrantId` and no `MaxSpendNd`, the bridged macaroon has no ceiling and no grant; I read `crates/sig-exec/src/gateway.rs` only to line 662 and saw no rejection of a grant-less macaroon. |
| 5 | Med | `cap_auth.rs:1132-1134,1181-1193,1123` | Streaming requests are charged the full worst case up front. Non-streaming requests use a before/after delta of a shared scope, which is wrong under concurrency. Each offline re-attenuation mints a new `kgm_` with a fresh keygate-side ceiling and an unbounded cache entry. |
| 6 | Med | `cap_auth.rs:322-331`; `run_token.rs:564-576` | HTTP and keygate meters are disjoint. HTTP checks `run.spent_nd` only when `RunBound`; otherwise it trusts self-reported `spent_nd`. |
| 7 | Med | `cap_auth.rs:303-321,530` | `RunBound` checks that the run exists and is live, not that the principal owns it. The mint-time visibility check is bypassable by offline attenuation. |
| 8 | Med | `cap_auth.rs:560,163,37` | `key_epoch` is decorative: hardcoded to 1 at mint, and the verifier derives a key for whatever epoch the token claims. There is no per-token revocation, and TTL can be 30 days. |
| 9 | Med | `cap_auth.rs:796-807`; `capability_token.rs:273-277` | The worker-lease mint signs any caller-supplied `(job_id, fence, commit_oid)` without checking that a job exists. The lease carries no worker identity. |
| 10 | Low | `core_api.rs:912-921`; `capability_token.rs:126` vs `303`; `run_token.rs:507-519` | Non-`RunBound` caps get an empty `run_id`, which breaks steer polling. `encode` can emit tokens that `decode` rejects as too long. The `@conj_layer:` layer encoding is in-band inside `scope_globs` strings. |

**Not verified:** the e2e suite `crates/sigd/tests/e2e_unified_sigcap_attenuation.rs` (686 LOC) was not read, so I cannot say which of these it would catch.
