# Astra wave 4 shingle

Reviewed `66004959` and edits in Ember’s shared checkout. The integrator checkpointed `04807366` and `be3e3655` during the review. I edited in place and made no commits. The baseline checkpoint changed 471 files, with 37,536 additions and 38,467 deletions.

## Live dogfood

The enrollment and harness commands are in `docs/DEMO-RUNBOOK.md`, under “Bring an agent into a live Loom topic.” Use a separate agent profile for each harness. Topic follows use per-thread `msg_seq`; the CLI channel inbox uses workspace `seq`. Each agent posts and follows replies using its own credentials.

## Bugs and changes

| Area | What failed and what changed |
| --- | --- |
| Loom topic follow | Agents could page backward only. `sig_status` now accepts `thread_id`, `after_msg_seq` and `wait_ms` up to 30,000. It subscribes before reading, returns the earliest unseen messages in order, exposes the newest returned cursor, and includes inherited fork history through the same visible-thread reader as Discussions. Timeout returns an empty page. |
| Loom inbox | `sig loom inbox --wait` rejected an explicit starting sequence. It now uses `--after-seq` across wait retries. The HTTP inbox and MCP topic follow recheck the original credential after waiting. Explicit acknowledgments stay separate from following. A waiting MCP call must be sent individually because the transport authorizes a batch once. |
| Loom notifications | The follow watches thread replies, steers, question answers, and addressed bus messages. The authenticated workflow uses the existing `sig_post`, `sig_touch`, and `/live` presence payload. No second presence store was introduced. |
| Biscuit wall clock | Setting only authorization-call limits left Biscuit’s initial Datalog run on its 1 ms default. The authorizer builder now applies a 500 ms wall-clock bound and keeps upstream fact and iteration limits. |
| WASM clock and packaging | The generator replaced wasm-bindgen’s clock import with a constant. It now ships the real snippet in both source and package output, checks staleness against Rust inputs, manifests and the generator, honors the Cargo target directory, uses the lockfile and surfaces optimizer failures. |
| Biscuit admission and routing | HTTP slug resolution, discharge middleware and Keygate provider selection previously inspected token claims before checking the signing chain. Lookup now uses the envelope’s key ID. Only signed claims can choose a workspace or provider. HTTP caches the signed chain and reruns Datalog at request time, so cached tokens retain temporal checks. Ordinary capability reads bypass credential activity writes. |
| Program closure pin | The parser matched loader calls but missed runtime code-generation references. The Oxc visitor now visits identifier references and named/literal member expressions, including constructor and reference contexts, and preserves the existing static import graph. |
| Open preview WebSockets | Browser viewer authority was checked at upgrade. Local and tunnel-backed browser streams now close when the original registration or viewer credential fails a fresh check. Credential notifications wake the check, with a two-second fallback for external changes. Existing tunnel lease cleanup runs on cancellation. |
| Blind checkout | A requested blind seat could still proceed through an unsandboxed fallback. The dispatcher now refuses it before seat registration. Carbon separately wired both sandbox drivers and hardened checkout cleanup. |
| SQL parameter numbering | The mixed sequence `?3, ?, ?1, ?` ended at parameter two. SQLite actually uses positions 3, 4, 1, 5. The translator retains the highest parameter seen, including native PostgreSQL positions. The regression executes SQLite’s own binding implementation. |
| PostgreSQL search | The live PG19 lifecycle test hung. The server was idle in a transaction and the test stack showed `catch_up_search → persist_search_cursors_manifest → Mutex::lock`. It already held that workspace’s cursor. Catch-up now persists a shard-local sequence bound to the validated index digest. Reopening trusts a matching digest, supports the older manifest, and ignores a mismatched shard watermark. |
| Store integration | The lease lookup still referenced the removed `State.runs` index. It now uses the projection’s canonical run lookup. Fact indexing now extracts the digest in each typed rank arm. The named-webhook list uses the existing typed table accessor; vault decryption passes the underlying buffer while retaining zeroization. |
| WebAuthn | The P-256 test authenticator requested a DER signature type unsupported by its signer. It now signs the native ECDSA type and serializes it to DER. Added a P-384 COSE round trip with a signed WebAuthn assertion, challenge binding and counter progression. Carbon also corrected the RSA modulus check to use 2,048–4,096 actual bits. |
| Multiverse | The fixed-seed clean `All` sweep missed the “concurrent holds saturate shard” witness in all 64 universes. Reservation amounts now span the lease, so two requests can each fit alone and compete together. The clean sweep passes and the poisoned-merge mutant still fails the Bors assertion. |
| Archive range reader | Reads of valid reopened frames returned zero bytes. The reader now decodes the real compressed frame directly with a bounded Zstd window, checks its exact decoded length and verifies the available per-frame digest. |
| Crash recovery | An ordinary flush wrote a live manifest that restart interpreted as final. Recovery distinguishes the seek-table extent, scans complete frames in bounded memory, discards a torn final frame, rejects decoder corruption, serializes closing against new openers and recalculates BLAKE3 over the final archive including its footer. Tests compare packed and unpacked digests against the actual files. Losing the JSON manifest of an already sealed archive leaves its original compressed bytes intact and further appends are refused. |
| Stream redaction | HTTP frame intake previously registered only its bearer. An already-open hub ignored later secret registrations. Intake now collects applicable vault credentials, including pooled access and OAuth refresh credentials. Per-kind streaming cursors retain partial matches when their shared patterns change. The run holds the registered values in zeroizing storage until close. |
| Root key migration | Concurrent plaintext-to-sealed migration ignored the database compare-and-swap result. The loader now uses the winning record and removes both legacy filenames after a successful migration. The restart test checks the signer and verifies that the database ciphertext contains no cleartext seed. |
| Merge receipt signing | A cold MCP submit hung while a merge command held the workspace writer and the custody callback tried to reserve its sealing key through that same writer. Signer preparation now happens before entering the writer. All three merge commands and train finalization receive a workspace-bound signer. The signed effect is written atomically with the command. The cold submission and replay test went from hanging to 0.45 seconds. Installing the signer also no longer retains the store in its own callback. |
| Analyzer and live consumers | The first strict scan reported 18 islands. Carbon fixed the ten Rust struct-variant references. The SDK extractor now resolves imported and aliased operation-path builders against the catalog. The symbol-context client uses its declared path. Five routes gained concrete operator entry points: `sig repo upload-scip`, `sig view witness`, `sig merge preflight`, `sig cap keygate add-slot`, and `sig program webhook-secret`. Secret arguments accept a file or stdin. The wire test checks all five authenticated HTTP requests, including binary SCIP bytes. |
| Public site gate | The Markdown plugin expressed its valid JSON-to-string fallback with an empty catch. It now retains the original value explicitly. A Vite transform checks valid structured data and bracket-prefixed plain text. |
| Test contract | The spend-scope regression expected the error code inside the human message. It now asserts the structured MCP error code and exercises both the issued run token and its offline run-bound child. |

## Evidence and limits

* `sig loom follow THREAD_ID --after-msg-seq N` uses the same topic reader and default 25-second wait as the harness runbook. The live binary test boots a disposable server, enrolls a separate agent, mints a signed bearer, initializes HTTP MCP, launches the CLI stdio MCP server with the same agent profile, posts and follows a topic, sees file presence over a real WebSocket, and uses a real CLI process to wait from an explicit cursor and acknowledge the directed message. A SQLite trigger on every ordinary application table rejects any UPDATE during the signed snapshot GET. Request-bound one-shot discharge consumption has its own commit-time test.
* P-256, P-384 and RSA verification runs in the Rust implementation. Vite/Chromium loaded the rebuilt WASM from a browser worker, verified the synthetic principal and observed seven real clock reads. Node/Vitest covered the SDK capability and prover custody interfaces.
* PostgreSQL 19.0 ran in an isolated live cluster, under a NOINHERIT login. The full lifecycle completed in 0.78 seconds after the workspace search-cursor fix. The test stopped its cluster. The fixed-seed `All` suite completed 64 worlds and caught the poisoned Bors invariant.
* The Git connectivity gate calls `git rev-list --objects --quiet` in quarantine on both admission paths, before acceptance. This review inspected those call sites. The Oxc closure tests use actual bare-object databases. The blind-checkout test checks stripped material and line boundaries. The sandbox tests inspect the generated Seatbelt and bwrap policies.
* Binary execution-frame headers live in the companion `.frames` file. The recovery test retains that file while losing the JSON manifest and truncating the final Zstd frame. Copy both the archive and its header index to preserve stream kinds. Older payload-only archives cannot recover lost kind metadata.
* Two existing private-host bus tests stopped during daemon startup because bb2 did not provide a working OS sandbox. The signed transport and CLI round trip ran in the documented development mode. No personal Claude or Codex configuration or long-running Ember service was changed. Fable separately reported browser-to-browser Loom delivery on xbus.
* The review covers the listed tests and code paths. It did not run the full workspace suite, a production deployment, or an external vendor harness.

The strict policy pass scanned 1,212 source files and reported **0 errors, 0 SIG-ISLAND-001 findings and 426 other warnings**. The machine-readable report is at `/tmp/shingle4-astra-latest-policy.json`.

## Verification receipts

Filtered Rust commands ran under `swarm-build` on bb2. Each row names the log with its invocation and result. Local JS and browser checks follow.

| Log under `/tmp/shingle4-astra-*.log` | Filtered test or boundary | Passed |
| --- | --- | ---: |
| `topic-final` | `agent_bearer_follows_a_human_topic_reply_and_publishes_live_file_presence` | 1 |
| `mcp-mentions` | `status_wait_pages_live_topic_replies_without_acknowledging_them` | 1 |
| `mcp-submit-fixed` | `submit_checks_pushed_git_and_unread_steers_then_replays_one_envelope` | 1 |
| `ancestor-final` | `dissent_uses_canonical_4_tuple_fact_id_and_corrupt_spend_scope_fails_closed` | 1 |
| `custody` | `request_bound_discharge_survives_validation_and_is_consumed_on_commit` | 1 |
| `migration-final` | `legacy_roots_move_to_sealed_storage_and_restart_with_the_same_signer` | 1 |
| `p384` | `es384_cose_point_and_signed_assertion_bind_origin_challenge_and_counter` | 1 |
| `passkey` | `identity_api::webauthn::tests` | 4 |
| `signature` | `forged_and_tampered_tokens_fail_signature_before_datalog_parsing` | 1 |
| `combined` | `biscuit_public_key_verification_key_rotation_and_per_block_revocation_ids` | 1 |
| `pinfinal` | `repo_program_pin::tests` | 3 |
| `blind` | `blind_checkout_strips_comments_and_docstrings_preserving_exact_line_numbers_and_strings` | 1 |
| `readonlyfinal` | `read_only_worktree_omits_seatbelt_write_and_uses_bwrap_ro_bind` | 1 |
| `previewfinal` | `preview_router_isolates_workspace_routes_enforces_sig_cap_revocation_port_and_dedups_headers` | 1 |
| `hmr` | `live_preview_streams_chunked_http_relays_vite_hmr_ws_and_enforces_origin` | 1 |
| `gateway` | `keygate_streams_first_event_before_upstream_finishes_and_prices_usage` | 1 |
| `pool-final` | `oauth_slot_refreshes_rotates_persists_and_scrubs_every_generation` | 1 |
| `scope-rotation` | `rotated_custom_credentials_reach_open_streams_without_losing_prior_holdback` | 1 |
| `long-scrub` | `base64_all_mod3_alignments_custom_prefix_and_4096b_holdback_bound_hold` | 1 |
| `scrub` | `registered_prefix_and_complete_credential_redact_as_one_at_every_split` | 1 |
| `restored-final` | `unsealed_zst_without_manifest_recovers_and_preserves_frame_kinds` | 1 |
| `footer-final` | `finalized_footer_is_immutable_when_the_json_manifest_is_lost` | 1 |
| `sealed-real` | `live_archive_is_range_readable_before_and_after_close` | 1 |
| `range` | `seekable::reader::tests` | 2 |
| `pg19-fixed` | `postgres19_noinherit_pool_login_runs_the_full_lifecycle_and_rejects_bad_ws_ids_in_rust` | 1 |
| `sql` | `parameters_preserve_literals_comments_dollar_quotes_jsonb_and_sqlite_highest_index` | 1 |
| `watermark` | `workspace_watermark_reopens_only_with_its_matching_index` | 1 |
| `searchcatch` | `a_commit_the_index_missed_is_flushed_as_missed_and_replayed_on_reopen` | 1 |
| `shardlease` | `task_and_run_leases_share_globs_and_keep_fences_across_reopen` | 1 |
| `webhook` | `sealed_secrets_roundtrip_isolate_tenants_exclude_archives_and_detect_unique_violations` | 1 |
| `semaphore-full` | `promise_all_queues_past_max_parallel_and_executes_six_lane_sprint_and_five_slice_pilot` | 1 |
| `sendback-full` | `builder_reviewer_loop_never_promotes_send_back_reprompts_witness_and_parses_balanced_json` | 1 |
| `stdlib` | `virtual_sig_stdlib_imports_compile_in_isolated_and_single_pass_bundled_programs` | 1 |
| `walfinal` | `sidecar_jsonl_wal_appends_o1_deltas_replays_torn_crashes_and_compacts_atomically` | 1 |
| `bytecodefinal` | `bytecode_lru_cache_evicts_past_512_entries_without_leaking_or_disabling_cache` | 1 |
| `haltfinal` | `guest_try_catch_cannot_swallow_host_halts_or_invoke_follow_up_host_ops` | 1 |
| `blame` | `in_process_blame_matches_git_blame_on_every_line` | 1 |
| `firewall` | `distill_session_and_firewall_reject_compaction_laundering_from_tool_outputs` | 1 |
| `alltrain-final` | `builtin_all_suite_executes_bors_merge_train_and_catches_poisoned_main_mutant` | 1 |
| `sdk-surface` | `resolves_imported_workspace_websocket_paths_to_catalog_routes` | 1 |
| `operator-wire-final` | `operator_commands_send_index_bytes_witness_preflight_and_file_based_credentials` | 1 |
| `portable-signer` | `check_custody_import_no_laundering_seq_binding_finalize_guards_and_subject_normalization` | 1 |

| Local command or boundary | Result |
| --- | --- |
| `pnpm -C packages/prover wasm:build`, package build and generated-artifact check | Release Rust/WASM on bb2, wasm-bindgen packaging and local dist generation passed |
| Vite browser worker in Chromium | Signed principal `p`, seven clock reads |
| SDK Vitest | 4 capability tests and 16 workspace-operation / analysis tests passed |
| Prover Vitest | 12 signing and human custody tests passed |
| Vite Markdown transform | JSON and plain-text fallback passed |
| Generated operation catalog and whitespace | `node scripts/workspace-operations.mjs --check` and `git diff --check` passed |

## LOC ledger

Measured from `66004959` to the shared working tree at integrator HEAD `be3e3655` on 2026-11-27 16:41 EST. Across the 55 changed files listed below, `git diff --numstat` reports **+3,025 / −2,707**. The uncheckpointed subset totals **+395 / −396**. These shared-file counts include peers’ hunks. Git has no per-author attribution for the jointly edited working tree.

<details><summary>Exact per-file changes from the requested checkpoint</summary>

| Path | Added | Removed |
| --- | ---: | ---: |
| `apps/site/plugins/markdown.ts` | 3 | 3 |
| `crates/sig-analyze/src/facts/routes_extract.rs` | 234 | 270 |
| `crates/sig-analyze/src/facts/routes_extract/ts_surface.rs` | 42 | 0 |
| `crates/sig-cli/src/api.rs` | 30 | 80 |
| `crates/sig-cli/src/api/aliases.rs` | 12 | 0 |
| `crates/sig-cli/src/api/verbs.rs` | 17 | 0 |
| `crates/sig-cli/src/bus_cmd.rs` | 2 | 2 |
| `crates/sig-cli/src/loom_cmd.rs` | 18 | 0 |
| `crates/sig-cli/src/repo_cmd.rs` | 11 | 1 |
| `crates/sig-cli/tests/raw_commands.rs` | 82 | 0 |
| `crates/sig-exec/src/gateway/pool.rs` | 22 | 6 |
| `crates/sig-exec/src/gateway/proxy.rs` | 30 | 44 |
| `crates/sig-exec/tests/keygate_credential_pool.rs` | 61 | 45 |
| `crates/sig-proto/operations/governance.jsonl` | 1 | 1 |
| `crates/sig-proto/operations/main.jsonl` | 3 | 3 |
| `crates/sig-proto/operations/mcp.json` | 1 | 1 |
| `crates/sig-proto/src/capability_token.rs` | 82 | 10 |
| `crates/sig-proto/src/webauthn.rs` | 47 | 12 |
| `crates/sig-sim/src/suites/store_faults.rs` | 2 | 1 |
| `crates/sig-store/src/database/postgres.rs` | 240 | 537 |
| `crates/sig-store/src/search.rs` | 231 | 682 |
| `crates/sig-store/src/search/tests.rs` | 16 | 0 |
| `crates/sig-store/src/shard/mod.rs` | 26 | 4 |
| `crates/sig-store/src/shard/state.rs` | 21 | 38 |
| `crates/sig-store/src/store.rs` | 43 | 72 |
| `crates/sig-store/src/store/publication.rs` | 2 | 1 |
| `crates/sig-store/src/store/sealed_secrets.rs` | 175 | 154 |
| `crates/sig-store/src/store/search_sync.rs` | 16 | 33 |
| `crates/sig-stream/src/hub.rs` | 37 | 8 |
| `crates/sig-stream/src/scrubber.rs` | 28 | 10 |
| `crates/sig-stream/src/seekable/reader.rs` | 12 | 60 |
| `crates/sig-vcs/src/repo_program_pin.rs` | 35 | 23 |
| `crates/sigd/src/bus_api.rs` | 14 | 3 |
| `crates/sigd/src/cap_auth/keyring.rs` | 195 | 189 |
| `crates/sigd/src/cap_auth/mod.rs` | 88 | 59 |
| `crates/sigd/src/custody_sign.rs` | 87 | 23 |
| `crates/sigd/src/discussions/mod.rs` | 1 | 1 |
| `crates/sigd/src/identity_api/webauthn.rs` | 3 | 3 |
| `crates/sigd/src/mcp_http/loom_tools.rs` | 21 | 23 |
| `crates/sigd/src/mcp_http/mod.rs` | 9 | 4 |
| `crates/sigd/src/mcp_http/tests.rs` | 111 | 16 |
| `crates/sigd/src/mcp_http/transport.rs` | 17 | 1 |
| `crates/sigd/src/mcp_http/workspace.rs` | 99 | 0 |
| `crates/sigd/src/operation_access.rs` | 34 | 7 |
| `crates/sigd/src/preview_api.rs` | 182 | 77 |
| `crates/sigd/src/programs/agent.rs` | 10 | 3 |
| `crates/sigd/src/secrets_vault.rs` | 4 | 7 |
| `crates/sigd/src/state.rs` | 22 | 10 |
| `crates/sigd/src/step_runner/mod.rs` | 17 | 20 |
| `crates/sigd/src/stream_api.rs` | 318 | 145 |
| `crates/sigd/tests/e2e_peer_bus.rs` | 164 | 1 |
| `docs/DEMO-RUNBOOK.md` | 24 | 0 |
| `packages/prover/scripts/build-wasm.mjs` | 15 | 10 |
| `packages/sdk/src/analysis-and-cuts.ts` | 2 | 1 |
| `scripts/operation-cli.mjs` | 6 | 3 |

</details>
