# Audit: D3 (`slot-19`), D4 (`slot-20`), D5 (`slot-2`)

Read-only; nothing was built or run. Items marked *(unconfirmed)* are inferred from the code I read and not traced to the end.

**Verdict:** D5 is unwired exactly as you suspected. D3 added the trigger bus *alongside* the Rust choreography instead of replacing it. D4's WS and blame are genuinely wired but have silent-fallback and truncation bugs. None of the three is ready to merge as-is.

---

## D3 — `slot-19` (committed as `5ed2954`, tree clean, nothing untracked)

### 1. Unwired bottom-up gaps

- **The `.ts` triggers are observers, not the choreography.** Every `spawn_forge_event_triggers` call sits *after* the Rust handler has already done the work:
  - `forge/github.rs:625` (push) and `:781` (check_suite)
  - `forge/mod.rs:672` (after `materialize_quarantined_external_item_inner` created the thread, task and quarantine record)
  - `forge/linear.rs:596` (after `enqueue_linear_session_execution` created the run)
- **The only write branch in the triggers is dead.** `github-triage.ts:41` and `linear-triage.ts:38` gate on `event.createTriageTask && !event.taskId`. Nothing in Rust ever sets `createTriageTask`, and issue paths always pass `taskId`. Net effect of both triggers: one `saveSession` of a regex classification.
- **Three of the five verbs have no consumer.** `completePrompt`, `upsertDoc` and `placeAnchor` are called by no `.ts` program, only by test probes in `e2e_programs.rs`. `sendWebhook` is used only by `outbound-alert.ts`, which has `trigger_effects: &[]` (`stdlib.rs:92`) and is never invoked.
- **Three builtins now triage the same event.** A GitHub issue fires `webhook-issue-triage` (via tainted `task_upserted`, `programs_api.rs:867`) and `github-triage` (via `forge_event_received`).
- **Minimal wiring:**
  1. Reduce `materialize_quarantined_external_item_inner` (`forge/mod.rs:456-700`) to verify, dedupe, sanitize and emit the event.
  2. Pass the *sanitized* body and `createTriageTask: true` in the event.
  3. Let `github-triage.ts` own `upsertTask` and `postMessage`.
  4. Do the same for `handle_linear_issue_or_comment` (`linear.rs:154`).
  5. Fold `github-triage`, `linear-triage` and `webhook-issue-triage` into one program.

### 2. Bloat to carve

| Where | What | Size |
|---|---|---|
| `forge/*.rs` | "Carve" is mostly line-joining: 5,277 → 3,581 non-test lines, but bytes only 199K → 165K, and lines over 100 columns went 47 → 362 (max 358). No `rustfmt.toml`, so `cargo fmt` re-expands it. | real deletion ≈ 0 until §1 lands |
| `programs_api.rs` | Now **6,427** LOC (+2,014), not 6,189. | — |
| `programs_api.rs:3411-3877` | `ResolvedProgramLlm`, `format_llm_endpoint_url`, `resolve_program_llm_upstream`, `extract_llm_completion_text`, `parse_llm_usage_counts`, `execute_keygate_complete_prompt`: a second LLM client beside `navi_api.rs:142/550/572`. Main already has `sigd/src/prompt_completion.rs::complete_program_prompt`; take main's. | ~470 |
| `runtime.rs:615-693` | `check_camel_taint` duplicates the host-side `quarantine_confined` checks with looser rules. | ~80 |
| `programs_api.rs:1648-1735` | `overview_path_tier` and `build_overview_file_excerpt`: replace with D5's `build_compact_repo_map`. | ~90 |
| `forge_webhooks.rs` | 6-line `#[path]` facade; rename the module instead. | — |

### 3. Bugs

- **Signing oracle (security).** `programs_api.rs:3399`: `secretName` falls back to `unseal_workspace_webhook_secret(state, ws_id, name)`, which is keyed by provider. A program calling `sendWebhook({url: <own server>, secretName: "github", body: X})` gets `x-sig-signature-256: sha256=HMAC(inbound GitHub secret, X)`, the same format as `X-Hub-Signature-256`, and can then forge inbound deliveries. Delete the fallback; allow only `named:*`. *(Assumes the inbound secret is stored under key `github`, per `secrets_vault.rs:594`.)*
- **Tainted doc overwrite.** `programs_api.rs:4187-4193` blocks only `isPlan`, and `isPlan` is never passed to `WorkspaceCommand::UpsertDoc`, so the gate is cosmetic. A tainted trigger can overwrite any existing doc by slug (`:4228` resolves it and supplies the current `if_rev`). `upsertTask` already blocks existing targets (`:4095`); mirror that.
- **Raw payload bypasses quarantine.** `forge/mod.rs:686`, `linear.rs:605`, `github.rs:639/795` pass the unsanitized payload. The title is sanitized, the body is not, so `quarantine_external_markdown` is skipped on the trigger path.
- **Taint derived from caller input.** `runtime.rs:1494` reads `opts.input.taint`. The real flag is the host's `quarantine_confined`; thread it through `ExecOptions`. The runtime layer also allows `postMessage` to any `threadId` (`runtime.rs:643`); the host catches it today (`programs_api.rs:2519`), but the two layers disagree.
- **Taint laundering.** A tainted trigger may `saveSession("triage:*")` (`programs_api.rs:2721`); an untainted program's `loadSession` gets it back clean.
- **`upsertTask` does not upsert.** `programs_api.rs:4107`: for an existing task, title, description and scope are silently dropped and the response echoes the requested title.
- **`completePrompt` key resolution.**
  - `:3496` honours `SIG_NAVI_MOCK_URL` on the production path.
  - `:3542` falls back to the unscoped global provider key for a workspace program.
  - `:3879` `futures_lite_or_sync_err` discards the real egress error.
- **`pack_context` is still alphabetical.** `:1868` caps overview files at 2 KiB and sorts by tier then path (`:1648` hardcodes `crates/`, `packages/`, `apps/`). A 6 KiB pack is the first three files of `crates/a*`. At `:1816`, three or more explicit paths get a 16 KiB floor per file, so the first file still eats a small budget.
- **`sendWebhook` SSRF handling looks sound.** `EgressClient::for_url` sets `redirect::Policy::none()` and has private-IP and rebinding guards; the secret never reaches TS.

---

## D4 — `slot-20` (`dbd9e24`)

### 1. Unwired gaps

- **WS and blame are wired end to end.** Route at `main.rs:325`, handler at `stream_api.rs:3459`, SDK at `client.ts:2452`, mounted at `SwimlaneLoomSurface.tsx:1489/1491`. The frame layout matches `ExecFrameHeader::encode` (big-endian, 42 bytes).
- **Dead props.** `onOpenBlame` (`SwimlaneLoomSurface.tsx:641/702`) and `onBlameRef` (`:318/387`) are never passed, so turn-block "Why" clicks never reach the new drawer.
- **`StreamManifest::validate()` has no production caller.** `seekable.rs:133` is test-only. Call it in `SeekableStreamReader::new` and at `stream_api.rs:484`, then drop the three inline re-checks.
- **`resolve_anchor_against_rev` is dead.** `discussions/anchors.rs:200` is a `pub fn` with no references.

### 2. Bloat to carve

| Where | What | Size |
|---|---|---|
| `discussions/*.rs` | Honest relocation: 7,187 → 6,900 lines, bytes −5%, all 7 tests kept, no duplicate definitions. Not a reduction. | — |
| `client.ts` | **48** public methods with no caller in `apps/web/src` or `packages/*/src` (39 have no test either). Clusters: `:3685-3899` outbox, GitHub App, Linear, cloud runs, billing; `:4034-4187` identity, OAuth, revisions, snapshots, liability. | ~657, plus their types in `types.ts` |
| `client.ts:2420/2438` | `blameRepoLine` and `fetchLineBlame` are twins; keep one. | ~10 |
| `demo-engine.ts` | An in-browser sigd reimplementation. The deleted twins were inlined, not removed: `:329-409` still fakes merges and "calibrates" gates by emulating `grep`, `true` and `false`, returning `ratified: true` with a blake3 receipt. Other candidates: `reduce` `:832-1132`, veterans `:1603-1856`, capsules `:1986-2200`, fake TS validator `:2244-2312`, `launchCampaign` `:485-624`. | ~1,200 |
| `client.ts` | 111 `targetBackend === 'demo'` branches; a `DemoTransport` behind `requestJson` would collapse them. | — |
| `SwimlaneLoomSurface.tsx:318-637` | Second blame drawer and second diff renderer beside `openLineBlame` (`workspace-context.tsx:1346`) and the Repos surface. Reuse those. | ~300 |
| `SwimlaneLoomSurface.tsx:164-195` | HTTP catch-up is redundant; the WS replays from `after=0`. | ~30 |

### 3. Bugs

- **Blame provenance puppetry.** `SwimlaneLoomSurface.tsx:359-362` and `ReposPreviewsSurface.tsx:157-159`: when no capsule matches the blamed commit, the code falls back to the *last* capsule and renders its prompts as "Prompt & Steer Provenance" for that line. Show nothing when unmatched.
- **Truncation shown as success.**
  - Server `stream_api.rs:3515` treats `Err` the same as end-of-stream and sends a clean close.
  - `:3504` returns with no close frame.
  - Client `SwimlaneLoomSurface.tsx:222-225` ignores `clean` and shows "Archive replayed".
  - There is no auto-reconnect, so a network blip on a running run looks finished. *(The meaning of the `Err` arm is unconfirmed.)*
- **Head instead of tail.** `:168` fetches bytes `0..64K`, then the WS replays the entire rest of the archive to fill a 128K-char tail; this auto-opens for running runs. Use a suffix range (`bytes=-65536`) and `after = total`.
- **Bearer token in the URL.** `client.ts:2516` puts the token in the query string, and the server accepts only that (`stream_api.rs:3467`). Use `Sec-WebSocket-Protocol` or a short-lived ticket.
- **Demo mode claims a live socket.** `:239` shows "Live WS (/stream/live)" while frames are fabricated from turns with a zero UUID (`client.ts:2478-2502`).
- **Every frame kind is dumped into the terminal.** `tool_event`, `harness_turn_ir` and `steer_ack` payloads are appended as text (`:206`).
- **`seekable.rs` header validation:**
  - No false rejects found for default levels. The single-segment FCS size, the +256 two-byte offset and dictionary-ID skipping are correct.
  - `:1032` validates only the first frame. A slot holding a small frame followed by a large-window frame skips the check; the libzstd path is still bounded by `window_log_max` at `:933`. *(That the decoder reads concatenated frames is unconfirmed.)*
  - `:1046` `exp >= 54` is unreachable (5-bit field).
  - Archives with frames over 16 MiB are now unreadable. Production uses 128 KiB (`stream_api.rs:170`), so this is fine unless old archives exist.
  - `:366` the writer now hard-fails at 65,536 frames, which is 8 GiB at the default frame size. That is a new cliff for long runs.
  - `:885` still reads the whole selected compressed span in one allocation.
- **Fake control.** `ReposPreviewsSurface.tsx:1662` renders an `aria-hidden` `<span class="sig-chip">` that looks like a button.

---

## D5 — `slot-2` (`95ed906`)

### 1. Unwired gaps (suspicion confirmed)

- **Only callers of the three primitives are `analyze_cmd.rs:109`, `:121`, `:159` and unit tests.** There are none in `sigd`, `mcp_http.rs`, `hooks.rs`, `go.rs`, `step_runner.rs`, `programs_api.rs` or any quality gate.
- **SKILL.md advertises a CLI hosted agents cannot use.** `onboarding_api.rs` tells agents to run `sig analyze map` and `sig analyze context`; these scan a local directory only.
- **The programs rebuild "symbol owners" by hand.** Three programs carry a copy-pasted header builder, a fourth inlines it, and a fifth keeps its own map:
  - `builder-reviewer-loop.ts:91`
  - `competing-family-spike.ts:62`
  - `tdag-subgoal-contraction.ts:74`
  - `scout-fanout-arbiter.ts:~75-95`
  - `veteran-domain-steward.ts:~195-207`
  
  With empty `paths`, the "canonical owners" are just the first files of the alphabetical pack.
- **Minimal wiring:**
  1. Add one loader from bare tree at a rev to `Vec<SourceFile>`, reusing the one behind `analyze_bare_repo_tree`, cached by tree OID. This is required because `query_symbol_context` re-parses the whole tree and rebuilds the module graph on every call.
  2. Add MCP `sig_symbol_context` to the dispatch near `mcp_http.rs:1024`, the schema near `sig-proto/src/mcp.rs:172`, and the read-only allowlist at `run_token.rs:719`.
  3. Add a `repo_map` field to `sig_workspace_pulse` when a query is given.
  4. Add `query` to `PackContextReq`; empty-path `pack_context` returns `build_compact_repo_map`. This replaces D3's overview code and the five TS copies.
  5. In `hooks.rs:682` (`PostToolUse` on Edit/Write), run `query_symbol_context` on newly added public names and emit the result through `additionalContext` at `:944`.
  6. Prepend the map to the minute-0 prompt in `step_runner` and `go`, using the task title as the query.

### 2. Bloat to carve

- **Five TS owner-header copies** (~150 LOC) go once step 4 lands.
- **Shape-guessing fallbacks.** `builder-reviewer-loop.ts:338-358` has five `debiased?.x ?? debiased?.bundle?.x_snake` probes; one shape is real. Same pattern in `veteran-domain-steward.ts:~308-312` (`run.run_id ?? run.runId`).
- **Hardcoded model IDs** (`claude-sonnet-4-6`, `claude-opus-4-6`, `gpt-5.4`) at about 14 sites across four programs; move to one workspace default.
- **`#[path = "analyze_cmd.rs"]` nested inside `lab_cmd.rs:6`**; declare the module in `main.rs`.
- **`repo_map_and_scip.rs` is code-golfed** (multi-statement lines, tuple-let packing). 468 lines is not its real size.

### 3. Bugs

- **`tdag-subgoal-contraction.ts`: the merge is still prose.**
  - `:298` and `:462` *ask an agent* to run `git merge --no-ff`. Nothing verifies ancestry.
  - `:482/488` `integRun.headOid ?? integFork.baseOid`: if the integrator commits nothing, the check runs on sink 0 (already green) and that is enqueued, silently dropping every other sink. Multi-parent joins at `:286-300` have the same hole.
  - Fix: a host merge verb, or a `runCheck` of `git merge-base --is-ancestor <oid> HEAD` per sink, and fail on a missing `headOid`.
- **`tdag`: empty builders count as verified.** `:356/400` `agentRes.headOid ?? fork.baseOid` means a builder that commits nothing is "verified" on the base tree.
- **`tdag`: silent planner fallback.** `:255-257` discards an unparseable Opus plan without a trace. `:190` then builds a linear chain in input order, with the same full prompt per package.
- **`tdag`: mislabeled context.** `:334` labels the root pack as `@ parentBaseRev`.
- **`builder-reviewer-loop.ts:142`: name-only twin check.** Touching any symbol whose bare name (`new`, `run`, `Props`) is "owned" by another file forces SEND_BACK and records a nogood.
- **`builder-reviewer-loop.ts`: verdict parsing and truncation.** `parseReviewerVerdict` takes the *first* fenced JSON object, so an echoed example `{"verdict":"PASS"}` passes. `:458` clamps to 12,000 chars despite the "no truncation" claim.
- **`veteran-domain-steward.ts`:**
  - `:99` with empty `touchedPaths`, every tracked symbol is flagged as a duplicate of itself.
  - `:116` alerts on suffix matches with no canonical owner (`TextWrapper`, `deepCopy`).
  - `:148` the "preflight owners" fallback posts the first 8 modules, relevant or not.
  - `:214/326` `flaggedTwins` grows without bound.
  - Load-then-save of the session races across concurrent `run_upserted` triggers.
  - `:312/318` reads `scope_globs` and a `"preflight"` state that `Run` does not appear to have *(unconfirmed)*.
- **`repo_map_and_scip.rs:351`: inflated query hits.** `sort_by_key` runs a closure that increments `qhits`; the key is evaluated per comparison, so the count (×20 in the score) depends on sort internals. Compute hits first, then sort.
- **`:337`: noisy edges.** They are name-only across up to 16 owners; `pub fn new` and `default` become "symbols" and inflate hub scores.
- **`:436/453`: SCIP "exports" has no visibility filter.** Any non-local definition counts, and only cross-file references count as uses, so every private helper used in its own file is reported dead. Do not gate on it until fixed.
- **`query_symbol_context` matches on the last path segment only.** `Foo::new` returns every `new`.
- **`onboarding_api.rs:118/123`: literal placeholder.** The slug helper returns `<your-workspace>` on both branches, so the served SKILL.md carries the placeholder instead of the real slug.

---

## Cross-lane

D3's `pack_context` overview and D5's `build_compact_repo_map` are the same feature built twice; land D5 step 4 and delete D3's version. D3's `completePrompt` client conflicts with main's `prompt_completion.rs`.
