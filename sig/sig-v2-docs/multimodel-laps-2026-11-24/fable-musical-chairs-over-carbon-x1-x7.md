Seven read-only audit forks are running, one per worktree (slots 1, 2, 4, 6, 7, 8, 9); I'm waiting on their findings and will spot-check the top ones against the code before giving you the ranked report. ( •_•)>⌐■-■

Baseline on disk so far:

| Slot | Lane | On disk | Already odd |
|---|---|---|---|
| slot-4 | X1 | +962 / -1165 tracked, plus untracked `bundle-replay.ts` (1072 lines) | `demo-engine.ts` (4334 lines) and `client.ts` are untouched |
| slot-6 | X2 | +1078 / -622, committed as `428a5ae`, tree clean | — |
| slot-7 | X3 | +1700 / -348 | `wrap.rs` has no diff; `hooks.rs` alone is +904 |
| slot-8 | X4 | +2248 / -136 | `conflict_algebra.rs` is +303 for a "`resolved_files`-only" fix |
| slot-9 | X5 | +596 / -41 tracked, plus untracked `identity_api.rs` (3741 lines) | `preview_api.rs` has no diff |
| slot-1 | X6 | +1247 / -185 uncommitted, on top of a merged `step_runner.rs` (+2921) | `programs_api.rs` and `mcp_http.rs` have no diff |
| slot-2 | X7 | +810 / -115 | none of `stripe_billing`, `cloud_dispatch`, `forge_webhooks`, `outbox` has a diff |

Slot-6's top three findings check out against the source (steer result discarded, tile click returns before the file jump, approve fires after an unchecked steer). Six forks still running; I'll report once they land.

Slot-4 (X1) is in too: the lane is currently net +182 LOC, and replay never reads a real `.sigbundle`. Five forks still running.

Slot-8 (X4) is in as well; four forks (slots 1, 2, 7, 9) still running.

Slot-7 (X3) is in, and one correction from my spot-check: the fork's top finding (six undefined authz helpers) is already stale — the builder has since written them at `store.rs:6723-6816`, so they now need reading rather than writing. The use-after-move in `hooks.rs:826-829` and the run-token fail-open in `wrap.rs` are still there. Three forks (slots 1, 2, 9) still running.

Slot-9 (X5) is in: `identity_api.rs` is 3741 lines that `main.rs` never mounts, with no login or passkey UI anywhere in `apps/web`. Two forks (slots 1 and 2) still running.

# Audit of X1–X7: seven lanes, about 17k lines added, most of the headline deliverables unwired

Four of the seven lanes built their headline feature without connecting it to anything, and X7's Stripe and cloud P0s are still open. All trees are live and moved during the audit, so line numbers drift. Nothing was built or run; this is from reading code. I re-read the items marked ✔ myself; the rest are from per-slot audit passes that read the code paths.

## 1. On disk and sins per lane

| Slot | Lane | On disk now | State |
|---|---|---|---|
| slot-4 | X1 | +3406 / -3224 (net **+182**) | "contraction" lane is net positive |
| slot-6 | X2 | +1078 / -622, committed `428a5ae` | mounted and live, but confirmations are fake |
| slot-7 | X3 | +1816 / -352 | one compile error, token fails open |
| slot-8 | X4 | +2248 / -136 | works by curl only |
| slot-9 | X5 | about +5407 / -68 | 3741 lines never compiled |
| slot-1 | X6 | +1789 / -290 uncommitted, on +3118 / -1039 committed | nothing wired; `programs_api.rs` untouched |
| slot-2 | X7 | +1132 / -191 | started the briefed files only mid-audit |

### slot-4 (X1): replay never reads a real bundle
- **Self-roundtrip only.** `test/bundle-replay.test.ts:84-95` exports from the demo engine and replays that; the seed is still hand-written (`seed.ts:171`).
- **Live import is faked.** `client.ts:3115` replays into the local store; the real `POST /v1/w/{ws}/bundle/import` is never called.
- **Verification is weaker than Rust.** `bundle-replay.ts:608` lets unsigned receipts pass, and `:609` passes no expected workspace key, so any self-signed key verifies. There is no seq-contiguity or `head_seq` check, and `:651` is an unchecked cast.
- **Exported bundles would not import into sigd.** `:547-566` omits `entity_links`, `budget_grants` and `ledger_entries`; `:580` hard-codes `workspace_records: []`.
- **Timer puppetry survives.** `demo-engine.ts:1866 schedule()` has seven call sites; `:1874` invents oids; `:2016` hard-codes `basePassed + 2`.
- **Views are faked harder than before.** `bundle-replay.ts:926-1000` dispatches on `sourceTs.includes('"dag"')`, with canned `compile_micros: 195` (`:889`) and `read_only_safe: true` (`:914`).
- **Bloat.** `:76-223` is 150 lines of duplicate Ed25519 (`prover/src/ed25519.ts` already has it); about 200 of the file's 1072 lines are actual replay.

### slot-6 (X2): the UI says "sent" when it wasn't
- ✔ **Fake steer confirmation.** `MoldableViewRenderer.tsx:560-564` discards the result of `sendSteerToRun` (which returns `false`, never throws) and prints "Sent steer".
- ✔ **Approve after unchecked steer.** `SpeedBugStrip.tsx:295-297` approves with the note "Modified & Co-Steered" whether or not anything was steered.
- ✔ **Tile click never opens the file on Loom.** `TerritoryCodeMap.tsx:155-161` returns after selecting the run.
- **"Set priority" writes no priority.** `MoldableViewRenderer.tsx:605-619`.
- **Note goes to an arbitrary thread.** `:572` falls back to `hq.threads()[0]`.
- **Dead memoization.** `TerritoryCodeMap.tsx:93-112` plus `SpeedBugModels.ts:145-200` (58 lines) gate nothing.
- **Swallowed error.** Empty `catch` at `MoldableViewRenderer.tsx:404-406`.
- **Jargon left.** `MultiverseWitnessCard.tsx:247,695,699,606`, `ProgramsStudioCard.tsx:663`, `SwimlaneLoomSurface.tsx:821`.
- Holds up: both components are mounted with live store data, and the strip is truly 0px when healthy (`SpeedBugStrip.tsx:305`).

### slot-7 (X3): trust decided by string prefix
- ✔ **Use-after-move.** `hooks.rs:826-845`: `let mut unemitted = prev_state;` then `prev_state.debouncer`. It will not compile, and the block computes nothing.
- **Run token fails open to the Owner token.** `wrap.rs:752` (`.ok()` on the mint), `:772`, `:804`, under a comment saying children "NEVER inherit".
- **Steer forgery.** `session.rs:504` treats any text starting `[SIG STEER ` as a steer; the only defence (`hooks.rs:190-198`) strips the ASCII literal, so NBSP or full-width brackets pass.
- **Default-allow blob ACL.** `frustum.rs:530`, matched by digest substring (`:501`).
- **Unbounded clone.** `repo_api.rs` has no timeout or size cap on `git clone --bare`.
- **Bloat.** `emit_hook_live_touch_if_due` is 215 lines (`hooks.rs:633-847`) with a second copy of run registration (`:597`, `:789`); `wrap.rs:777-810` copy-pastes the scrubber.
- ✔ The six authz helpers one pass reported missing now exist (`store.rs:6723-6816`); nobody has audited their bodies yet.

### slot-8 (X4): executable fork runs unsandboxed on local hosts
- **No isolation gate on `/fork`.** `stream_api.rs:2614-2643` checks Owner and public-host only, so on a `local_wrap` host the skip-permissions agent (`:1949`) runs unsandboxed on replayed transcript text.
- **Default harness path probably cannot run** (suspected): sandbox denies `~/.claude`, 60s timeout (`:900`), synchronous in the request, zero test coverage.
- **1GiB cap is a no-op on macOS.** `sigd/src/sandbox.rs:379`.
- **`.sig` jail bolted into conflict resolution.** `conflict_algebra.rs:439-470` rejects legitimate merges that touch `.sig/programs`; `:500` probes with a made-up ref name.
- **Marker fix has a hole.** `:415-431` passes a real conflict when a side already had as many marker triples.
- **Bloat.** About 170 lines re-validating stored records (`multiverse_witness_api.rs:3007-3105`, `:4150-4175`); the same `abort_forked_run(...)` call 15 times; silent raw-shell fallback at `:660`.

### slot-9 (X5): the biggest pile of dead code
- ✔ **`identity_api.rs` is not mounted.** `main.rs` has no `mod`, no route; neither `preview_api::router()` nor the isolation middleware is mounted either.
- **Passkey registration is faked.** `identity_api.rs:1899-1999` takes the public key and `rp_id` from the JSON body, with no attestation or challenge, so any bearer holder (an agent included) can mint a "hardware presence" proof.
- **The old door stays open.** Nothing outside the file reads the proofs, so bearer-only approval still works.
- **Isolated previews cannot load assets.** CSP at `preview_api.rs:54-57` has no `'self'`.
- **Preview edges widened.** Agents can register live ports (`preview_api.rs:768`), `frame-ancestors 'self' https:` (`:57`), tickets in query strings (`preview.rs:870`).
- **UI silently falls back** to the unticketed URL on mint failure (`ReposPreviewsSurface.tsx`).
- Holds up: no hand-rolled crypto, PKCE state is sound, host suffix match is correct.

### slot-1 (X6): three wiring tasks, none wired
- ✔ **The review firewall is a canned stub.** `with_debiased_diff_handler` (`runtime.rs:571`) has zero callers, so `runtime.rs:683-710` returns an empty bundle marked `"metadataStripped": true` and the reviewer gets the raw diff (`stdlib.rs:285`).
- ✔ **`open_backed_cas_or_reconcile` has zero callers.** `programs_api.rs:3177` still uses `open_backed`.
- ✔ **`programs_api.rs` is untouched** (4827 lines, no `step_runner::` reference) and keeps its own executor at about `:2840-3100`.
- **305-line twin.** `mcp_http.rs:3163-3467` duplicates `review_firewall_api.rs:317-600`.
- **Run-token bypass.** `mcp_http.rs:430-479` returns `Ok(())` for `sig_escalate_conflict` before the token check.
- **400-line TypeScript program inlined as a Rust string.** `stdlib.rs:55-457`; the `.ts` file is now a dead twin.

### slot-2 (X7): P0s open while the lane worked elsewhere
- ✔ **Tenant webhook secret becomes the server-wide Stripe secret.** `stripe_billing.rs:343-358`. Anyone who can save a workspace Stripe config can forge checkout events for any workspace.
- **Operator keys sent to tenant-chosen URLs.** `STRIPE_SECRET_KEY` (`stripe_billing.rs:406-435`), `E2B_API_KEY` (`cloud_dispatch.rs:316-350`), `GITHUB_TOKEN` (`outbox.rs:1144-1155`).
- **SSRF guards are deny-lists.** `stripe_billing.rs:180-196`, `cloud_dispatch.rs:212-228`, `outbox.rs:404,1045,1989`.
- **Cloud dispatch has no role gate.** `cloud_dispatch.rs:504`.
- ✔ **Reconcile falls back to an unauthorised finalize.** `merge_api.rs:261-281` bypasses the release gate and dissent.
- **Move provenance is typed text.** `discussions_api.rs:1556-1564`; moving a blocking anchor makes the mover its author (`:1565-1575`).
- **Off-lane.** `anchor.rs` (+176) and about 190 lines in `get_workspace_cut_handler`.
- ✔ The Linear display-name steer forgery and `LINEAR_API_KEY` pairing are being fixed in `forge_webhooks.rs` right now (the name match is gone, a `linear_user_id` binding is in).

## 2. Severed journeys

| Journey | Where it breaks |
|---|---|
| Log in with GitHub or a passkey | No button, callback page or `navigator.credentials` call anywhere in `apps/web`; backend unmounted |
| Approve a merge with a passkey | No surface asks for or shows a proof |
| Isolated preview | UI calls a path only the test router serves |
| Reviewer sees debiased diff | No path from `ctx.debiasedDiff` to the real projection |
| Spec conflict shown on merge train | Zero references to `debiased` or `spec_conflict` in `apps/web/src` |
| Loom file tile → diff | Click selects the lane; no diff view exists at all |
| Executable fork | No caller in web, SDK or CLI; `TurnTimeTravelPanel.tsx:761` still says "zero worktree checkout" |
| Import a bundle | `importWorkspaceBundle` has zero web callers; demo export cannot import into sigd |
| Steer trust tier | Exists only in `steers.jsonl`; UI never sees it |
| Crash-reconciled landing | `landing_intent` has no route and no surface |

## 3. Mid-flight cuts and fixes, ranked

**X7 (do first)**
1. Delete `stripe_billing.rs:343-359`.
2. Never pair an env secret with a workspace-configured URL (Stripe, E2B, outbox); one shared https + host-allowlist helper replaces the five deny-lists.
3. Delete the fallback finalize at `merge_api.rs:258-282`; add an Owner/Member gate to cloud dispatch.
4. Split `anchor.rs` and the cut-handler work out of this lane (about -440).

**X5**
1. Stop. Ship GitHub bind only (about 700 lines of Rust, 80 of TSX, one settings button), and mount it.
2. Delete the passkey half (about -1900) until registration is a real ceremony via `webauthn-rs` and approval handlers require the proof.
3. One isolated-host implementation, with `'self'` in the CSP (about -150).

**X6**
1. Delete the stub at `runtime.rs:683-710`; put `debiased_diff` on the `ProgramHost` trait and fail the step when unavailable.
2. Swap `programs_api.rs:3177` to the CAS journal.
3. Delete `mcp_http.rs:3163-3467` and `:430-526`; one shared escalation function, one arm in `run_token.rs` (about -370).
4. Revert `stdlib.rs` to `include_str!` (about -460); replace the `programs_api` executor with `step_runner` (about -250).

**X1**
1. Check in one real sigd-exported fixture and boot the demo from it; delete `buildAuroraSeedEvents` and helpers (about -1250).
2. Delete the timer puppetry, `demo-engine.ts:1866-2150` (about -450).
3. Delete the fake view compiler and store, `bundle-replay.ts:667-1072` (-405), and the duplicate Ed25519 (-125).
4. Match the Rust import checks; POST live imports to the real route. Achievable: about -2700 net.

**X3**
1. Delete `hooks.rs:826-845`.
2. Abort the wrap when the token mint or save fails.
3. Frame steers server-side with a per-run nonce; delete the prefix sniff and both sanitizers (about -150).
4. `frustum.rs:530` default arm to `false`; add a clone timeout and size cap.

**X4**
1. Refuse `/fork` continuation on `local_wrap`; make the default harness path real or delete it.
2. Remove the `.sig` loops and fake-ref probe from `conflict_algebra.rs` (about -105).
3. Delete stored-record re-validation (-200); collapse the 15 abort sites (-90).
4. Wire `execute_continuation` into the SDK and a `TurnTimeTravelPanel` button.

**X2**
1. Throw when `sendSteerToRun` returns false; bail before approve.
2. Delete the early return at `TerritoryCodeMap.tsx:157-161`.
3. Delete the fingerprint memo and `envelopeKey` (about -100).
4. Make priority real or remove the verb; finish the jargon list.

One thing to decide rather than fix: X6's `views_api.rs` removed the blanket public-host block on view writes, and X5 let run producers register live preview ports. Both read as deliberate, and both widen access. ( •_•)
