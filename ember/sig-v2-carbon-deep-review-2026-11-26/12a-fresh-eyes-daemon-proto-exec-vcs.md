# Fresh-Eyes Ground-Truth Audit: `sigd`, `sig-proto`, `sig-exec`, `sig-vcs`, `sig-ledger`, `sig-stream`, `sig-git-export` & `sig-facet`

- **Target Repository:** `/Users/ember/sig/sig-v2` at `HEAD = aae1758b`
- **Epistemic Discipline:** **Zero `.md` files read.** No `ARCHITECTURE.md`, `OBLIGATIONS.md`, `DEMO-RUNBOOK.md`, `sig-v2-docs/`, or prior review `.md` reports were consulted. Every statement below is derived strictly from `.rs` source files, `Cargo.toml` manifests, and `crates/sig-proto/operations/*.jsonl` / `mcp.json`.

---

## Executive Verdict

Across the seven audited crates (`186,786` `.rs` lines: `121,733` production LOC + `65,053` test LOC across 262 `.rs` files, plus `186` JSONL operation specs and one empty ghost directory `crates/sig-facet`), there is a genuine, high-value ~`35k` prod LOC core:
- OS-sandboxed command & harness execution (`sig-exec/src/sandbox/`, `sigd/src/sandbox.rs`) with Keygate UDS credential injection so guest processes never hold raw upstream API keys;
- Hosted bare-Git pre-receive jailing and serialized merge-train testing (`sig-vcs/src/jail.rs`, `sig-vcs/src/merge_train.rs`, `sigd/src/git_http.rs`);
- Exact integer (`Pico(i128)` / `NanoUsd(i64)`) spend reservation/settlement (`sig-proto`, `sig-ledger`);
- Append-only event/receipt sequencing and seekable Zstd run-output streaming (`sig-stream`, `sigd/src/custody_sign.rs`).

Around that core, however, `sig-v2` has accreted **`~85k+` production LOC of bespoke wire protocols, regex/substring security theaters, duplicate state machines, and half-migrated single-node assumptions** that actively undermine the security and reliability properties the types claim to enforce:

1. **Security gates implemented with hand-rolled byte/line scanners despite real AST parsers already being linked in `Cargo.toml`:**
   - `crates/sig-vcs/src/repo_program_pin.rs:556-748` hand-rolls a ~200-line JS/TS byte lexer (`tokenize_ts_for_imports`) to enforce `RatifiedProgramPin` closure hashes on `.sig/programs/*.ts`—while `sig-vcs/Cargo.toml:27` already links `tree-sitter-typescript` and workspace `Cargo.toml:67-75` compiles **two different versions of `oxc`** (`0.145.0` and `0.133.0`). Template literal `${await import(...)}` expressions and `/regex/` quote desyncs walk straight past pin verification (**CRITICAL-1**).
   - `crates/sigd/src/merge_api/mod.rs:793-950` gates agent test-weakening (`TestChange::Weakening`) with comment-blind `source.split('\n')` substring counts (`"assert"`, `"#[test]"`, `"theorem"`), allowing an agent to delete every real test and place keywords in comments/strings (**HIGH-3**).
2. **Hand-rolled wire protocols introducing real corruption and protocol bugs:**
   - `crates/sigd/src/git_http.rs:1244-1282, 1653-1676` hand-rolls Smart-Git `receive-pack` framing and moves quarantined packfiles directly into `bare_dir` + updates refs in Rust (`can_direct_commit`), bypassing `git-receive-pack`'s mandatory object-graph connectivity walk (`git rev-list --objects`). Pushing a single-parent commit whose non-test blob is omitted from the packfile succeeds and **corrupts the hosted bare repository** with a live branch tip pointing to missing objects (**CRITICAL-2**).
   - `crates/sig-exec/src/http_wire.rs:1-343` hand-rolls an HTTP/1.1 server parser/writer (`Connection: close` only, rejects chunk trailers, frames SSE as raw unchunked HTTP/1.1 EOF streams); `crates/sigd/src/preview_api.rs:1590-1830` imports `tokio_tungstenite` **solely** for `derive_accept_key` (`line 1597`) and hand-rolls 240 lines of RFC 6455 WebSocket binary framing/masking.
3. **PostgreSQL multi-replica split-brains & synchronous I/O on Tokio worker threads:**
   - Even with `--database-url postgres://...`, Biscuit root private keys (**stored in plaintext pretty-printed JSON** at `data_dir/keys/biscuit-roots.key`), workspace Ed25519 receipt keys, `vault.bin` / `webhooks_vault.bin` / `upstreams.json` / `pools.bin`, `PreviewTicketSigner`, and `GatewayLedger` spend/tranche state live on local disk or process-local RAM (**HIGH-5**).
   - Across `sigd` production code, **`134` `async fn` handlers/tasks** invoke synchronous `WorkspaceStore` (`400` direct `store.*` calls vs `31` `async_db` calls), `std::fs::*` (`90` calls), or `BareHost::open` (`58` calls) directly on Tokio worker threads—and `verify_cap_signature` executes $K$ synchronous DB `UPDATE`s (`store.use_credential`, one per Biscuit block) on **every authenticated GET/POST** (**HIGH-8**).
4. **Massive conceptual duplication inside `sigd` (`131,793` LOC):**
   - Two messaging/coordination buses (`discussions/` vs `bus_api.rs` + `scope_claims.rs`), four agent continuity/handoff subsystems (`veteran_api`, `handoff_api`, `programs/host_impl.rs`, `stream_api/fork.rs`), six overlapping verification/governance gates (`merge_api`, `verify_ladder`, `witness`, `wishes_api`, `mesh_analyze_api`, `obstacle_fence`), three agent execution runners, five nested spend-tracking layers, two custom secret scrubbers (~1,430 LOC), three Zstd crates + two custom Zstd binary frame validators, three glob engines, and three merge engines.

---

## 1. Ground-Truth System Census & Actual Architecture

### 1.1 Exact Crate Census (`HEAD = aae1758b`)

Production vs. test split measured strictly at `#[cfg(test)]` module boundaries and `tests/` directories:

| Crate | `.rs` Files | Total LOC | Prod LOC | Test LOC | Ground-Truth Role in Source |
| :--- | ---: | ---: | ---: | ---: | :--- |
| [`crates/sigd`](file:///Users/ember/sig/sig-v2/crates/sigd/Cargo.toml) | 154 | **131,793** | **85,189** | 46,604 | Monolithic Axum HTTP/WS/MCP/Git-HTTP daemon (`212` `.route()` calls across 48 top-level modules) |
| [`crates/sig-exec`](file:///Users/ember/sig/sig-v2/crates/sig-exec/Cargo.toml) | 42 | **20,672** | **11,597** | 9,075 | OS sandboxes (bwrap/Seatbelt/WinJob), Keygate HTTP/UDS proxy, ChaCha20-Poly1305 vault, preview reverse proxy |
| [`crates/sig-vcs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/Cargo.toml) | 22 | **14,385** | **9,940** | 4,445 | `gix` + `git` CLI wrapper (`BareHost`), push jail, `.sig/programs` pin scanner, AST/3-way merge, merge train |
| [`crates/sig-proto`](file:///Users/ember/sig/sig-v2/crates/sig-proto/Cargo.toml) | 26 | **10,699** | **9,439** | 1,260 | Wire types, `Pico`/`NanoUsd`, Biscuit capabilities, WebAuthn/SSH custody, 9 JSONL op catalogs (`186` ops), MCP catalog |
| [`crates/sig-ledger`](file:///Users/ember/sig/sig-v2/crates/sig-ledger/Cargo.toml) | 10 | **4,788** | **2,461** | 2,327 | In-memory path/key `ClaimTable` with glob DFA conflict detection, tariff table, hold/settlement & escrow math |
| [`crates/sig-stream`](file:///Users/ember/sig/sig-v2/crates/sig-stream/Cargo.toml) | 7 | **4,335** | **2,993** | 1,342 | Live broadcast `StreamHub`, `EchoScrubber`, `zeekstd`/`ruzstd` seekable `.zst` frame writer/reader |
| [`crates/sig-git-export`](file:///Users/ember/sig/sig-v2/crates/sig-git-export/src/lib.rs) | 1 | **114** | **114** | 0 | Optional local-filesystem-only `git push` wrapper (`GIT_ALLOW_PROTOCOL=file`), **disabled by default** in `sigd` |
| `crates/sig-facet` | 0 | **0** | **0** | 0 | Empty orphaned directory (`crates/sig-facet/src/` with zero files; absent from workspace `Cargo.toml`) |
| **Total Scope** | **262** | **186,786** | **121,733** | **65,053** | (+ `186` JSONL specs in `crates/sig-proto/operations/*.jsonl` & `mcp.json`) |

### 1.2 Where `sigd`'s `131,793` Lines Actually Live

Breaking [`crates/sigd/src/`](file:///Users/ember/sig/sig-v2/crates/sigd/src/main.rs) into its subsystems (`85,189` prod LOC + `13,391` inline unit-test LOC + `33,213` integration-test LOC across 65 files in `crates/sigd/tests/`):

| Subsystem / Module | Prod LOC | Inline Test LOC | What It Actually Does |
| :--- | ---: | ---: | :--- |
| `programs/` (11 files) | **11,972** | 334 | Hydrates, schedules, cron-ticks, triggers, discovers, and hosts QuickJS `.ts` programs (`ProgramHost` callbacks, LLM agent loops, webhooks, veteran sessions) |
| `discussions/` (5 files) | **5,564** | 2,430 | Slack/forum clone: channels, threads, reactions, `/task`/`/steer`/`/decision` slash commands, `@navi` & `@oracle` LLM bots |
| `merge_api/` (2 files) | **4,057** | 2 | Enqueue gate, line-grep test-weakening detector, merge-train runner, human discharge verification, fast-forward landing |
| `stream_api/` (2 files) | **3,948** | 341 | Run stream upload/SSE/range reads, `.zst` archiver, plus `fork.rs` (`1,722` prod LOC!) cloning CLI session transcripts (`~/.claude`, `~/.codex`) |
| `verify_ladder/` (2 files) | **3,895** | 1,211 | Tiered command verification (`Tier0`–`Tier3`), Lean `sorry`/`axiom` text scanner, and custom JSON-RPC `lean --server` pool |
| `step_runner/` (2 files) | **3,518** | 272 | Spawns sandboxed CLI harnesses (`claude`, `codex`, shell commands), PTY/pipe capture, Keygate UDS setup, checkpoint commits |
| `cap_auth/` (4 files) | **3,436** | 0 | `sig_cap_` Biscuit mint/attenuate/verify, plaintext root keyring, `sig_rtok_` HMAC caveats, two-party human discharges |
| `identity_api/` (5 files) | **3,353** | 0 | Browser/CLI/SSH login, sessions, WebAuthn passkey enrollment/step-up/review sign-off, recovery codes |
| `mcp_http/` (5 files) | **3,074** | 674 | Streamable HTTP JSON-RPC 2.0 MCP server (`/v1/w/{ws}/mcp`) multiplexing 9 composite tools (`sig_status`, `sig_code`, `sig_submit`, etc.) |
| `core_api.rs` | **2,928** | 140 | Workspace bootstrap, invites, command apply, runs, CAS blobs, live WebSocket feed, budget caps, readiness |
| `state/` (2 files) | **2,361** | 619 | `AppState` (26 fields), `WorkspaceRuntime` (25 fields), custom `BoundedCache`, `PresenceHub`, workspace spend-cap shard |
| `mesh_analyze_api/` (2 files) | **2,310** | 442 | Parallel worktree fan-out (`sig_analyze` / LLM map-reduce) over repo slices with synthetic branch synthesis |
| `veteran_api/` (2 files) | **2,308** | 280 | Named "veteran" agent roster, custom Zstd transcript archive validator, wake/retire lifecycle |
| `views_api.rs` | **2,096** | 348 | Saved SQL/filter board views, custom `BoundedLru`, summary projections |
| `publish_keygate_api/` (2 files) | **2,015** | 237 | Outbox publish routes, Keygate provider/OAuth/webhook registration, workspace portability bundle export/import |
| `prompt_completion/` (2 files) | **2,011** | 675 | Direct HTTP LLM client for OpenAI/Anthropic/Z.ai (`glm-5.3-flash`) + `nano.rs` sensor classifier |
| `git_http.rs` | **1,965** | 599 | Smart-Git HTTP server (`info/refs`, `git-upload-pack`, quarantined `git-receive-pack` + direct pack commit) |
| `bus_api.rs` | **1,964** | 47 | *Second* coordination system: `BusPost`, `BusTouch` path footprints, build status broadcasts, inbox polling |
| `governance_and_tattler_api.rs` | **1,882** | 599 | Role/permission matrix, audit receipts, "tattler" alerts, run stop/steer endpoints |
| `witness/` (2 files) | **1,865** | 172 | Sandboxed "witness" script runner scoring candidate commits against regex/exit-code rubrics |
| `preview_api.rs` + `preview_tunnel.rs` | **2,564** | 751 | Subdomain/path live preview registration, ticket minting, reverse proxy + hand-rolled WebSocket proxy |
| `handoff_api.rs` | **1,802** | 373 | *Third* agent continuity system: structured handoff packets + child-run spawning |
| `repo_api.rs` | **1,672** | 66 | Repo registration, HTTPS SSRF-checked `git clone` import, tree/blob/diff/blame HTTP endpoints |
| `scope_claims.rs` | **1,604** | 215 | Lease-based file-glob & key locks (`ClaimTable` HTTP wrapper) |
| `code_graph_api.rs` | **1,421** | 240 | `sig-analyze` wrapper building symbol graphs and Markdown `<repository_map>` orientations |
| `outbox.rs` | **1,395** | 150 | Durable state machine (`Proposed -> Attested -> Claimed -> Reconciled`) for external Git push |
| `custody_sign.rs` | **1,143** | 405 | Ed25519 / SSH / Passkey verification of `MergeReceipt` and per-workspace receipt signing |
| `wishes_api.rs` | **1,038** | 269 | Natural-language "wishes" CRUD + LLM/command wish-check evaluation |
| Remaining 20 modules | **4,973** | 1,499 | `policy_stages` (815), `sandbox` (682), `pricing` (664), `onboarding_api` (562), `main` (499), `public_edge` (322+quotas), `obstacle_fence` (301), `git_truth` (295), `doc_merge` (294), `error_envelope` (287), `operation_access` (272), `workspace_kernel` (250), `keygate_pool_api` (205), `secrets_vault` (203), `workspace_routes` (127), `async_db` (88), `database_events` (57), `git_source` (47), `operation_wire` (44), `lib` (14) |

---

## 2. Hand-Rolled NIH That Should Never Exist Here

Every item below duplicates mature Rust ecosystem crates—and in most cases **crates already compiled into this exact workspace `Cargo.lock`!**

| # | Hand-Rolled Module (`file:line`) | Prod LOC | Already in `Cargo.toml` / SOTA Replacement | Concrete Bugs / Failure Modes Introduced |
| :- | :--- | ---: | :--- | :--- |
| 1 | [`sig-vcs/src/repo_program_pin.rs:556-748`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/repo_program_pin.rs#L556-L748) (`tokenize_ts_for_imports`) | ~200 | **Already linked:** `oxc_parser` (`0.145` & `0.133`!) + `tree-sitter-typescript` | **CRITICAL security bypass:** ignores `${...}` inside `` `...` `` template strings, lacks regex literal state (`/"/` flips string mode), mishandles `\x`/`\u` escapes |
| 2 | [`sigd/src/merge_api/mod.rs:793-950`](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api/mod.rs#L793-L950) (`count_test_signals_builtin`) | ~160 | **Already linked:** `tree-sitter-{rust,python,typescript}` + `oxc` | **HIGH gate bypass:** comment/string-blind line grep (`"assert"`, `"#[test]"`, `"theorem"`); trivially spoofed by comments |
| 3 | [`sig-exec/src/http_wire.rs:1-343`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/http_wire.rs#L1-L343) (`read_request`, `write_response_head`) | 343 | **Already linked:** `hyper` / `axum::serve` over `tokio::net::UnixListener` & `TcpListener` | Forces `Connection: close` on every LLM/preview call; rejects valid HTTP/1.1 chunk trailers (`line 277`); writes SSE as raw unchunked HTTP/1.1 EOF body (`gateway/mod.rs:344-354`) |
| 4 | [`sigd/src/preview_api.rs:1590-1830`](file:///Users/ember/sig/sig-v2/crates/sigd/src/preview_api.rs#L1590-L1830) (raw TCP WS upgrade + RFC 6455 codec) | ~240 | **Already linked:** `tokio-tungstenite` (imported at `line 1597` *only* for `derive_accept_key`!) + `axum::extract::ws` | Hand-rolls HTTP `101` wire parser, 64-bit frame length decoding, XOR masking, Ping/Pong, and 64 KiB frame splitter; drops extensions/subprotocols |
| 5 | [`sig-exec/src/vault.rs:475-925`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/vault.rs#L475-L925) + [`sig-stream/src/scrubber.rs:1-800`](file:///Users/ember/sig/sig-v2/crates/sig-stream/src/scrubber.rs#L1-L800) | ~1,430 | **Unused in `sig-stream/Cargo.toml`:** `aho-corasick`, `memchr`, `regex`, `base64` | **Two** separate scrubbers with copy-pasted 11 `PREFIX_RULES`; `vault.rs` computes per-byte keyed BLAKE3 at every byte offset of 16 MiB bodies; `EchoScrubber` rejects secrets `> 128` bytes & hand-rolls base64 (`scrubber.rs:186-200`) |
| 6 | [`sig-stream/src/seekable/reader.rs:354-497`](file:///Users/ember/sig/sig-v2/crates/sig-stream/src/seekable/reader.rs#L354-L497) + [`sigd/src/veteran_api/mod.rs:322-440`](file:///Users/ember/sig/sig-v2/crates/sigd/src/veteran_api/mod.rs#L322-L440) | ~260 | **3 Zstd crates linked** (`zeekstd`, `zstd`, `ruzstd`) — standardize on `zeekstd` / `zstd-safe` | Two independent hand-rolled RFC 8878 bit-level Zstd frame/block header validators maintained in parallel |
| 7 | [`sig-proto/src/webauthn.rs:1-456`](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/webauthn.rs#L1-L456) + [`custody.rs:550-650`](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/custody.rs#L550-L650) + [`sigd/src/identity_api/webauthn.rs`](file:///Users/ember/sig/sig-v2/crates/sigd/src/identity_api/webauthn.rs) | ~900 | `webauthn-rs-core` or `passkey` | Hand-rolls CBOR COSE key parsing + ASN.1 DER RSA `SEQUENCE`/`INTEGER` encoding (`webauthn.rs:325-355`); skips EC curve-point validation on registration; `custody.rs` hardcodes `sign_count = 0` and uses a nonce-free deterministic challenge |
| 8 | [`sigd/src/git_http.rs:663-977`](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L663-L977) (`pkt-line`, `side-band-64k`, `report-status`) | ~315 | `git-http-backend` / `git receive-pack` with `pre-receive` hook or `gix-packetline` + `git rev-list --objects` | Paired with `can_direct_commit` (`git_http.rs:1653`), skips `git-receive-pack` connectivity verification -> **corrupts bare repo on missing blobs** |
| 9 | [`sig-vcs/src/bare_host/patch.rs:1-231`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/bare_host/patch.rs#L1-L231) (`apply_unified_patch_Preview` / hunk parser) | 231 | `diffy` / `git apply --check` / `gix` | Custom `@@ -a,b +c,d @@` unified-diff parser (`parse_hunk_range`, `apply_file_hunks`) |
| 10 | [`sigd/src/verify_ladder/lean_pool.rs:55-225`](file:///Users/ember/sig/sig-v2/crates/sigd/src/verify_ladder/lean_pool.rs#L55-L225) | ~170 | `lsp-types` + `tokio-util::codec` | Hand-rolled `Content-Length:` JSON-RPC 2.0 LSP wire reader/writer and URI percent-encoder (`path_to_file_uri`) |
| 11 | [`sig-exec/src/gateway/sse.rs:1-667`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway/sse.rs#L1-L667) | ~430 | `eventsource-stream` + shared tariff parser | Custom SSE `\n\n`/`\r\n\r\n` frame splitter + provider JSON usage extractor duplicated across `pricing.rs` and `prompt_completion.rs` |
| 12 | [`sig-proto/src/glob.rs:1-195`](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/glob.rs#L1-L195) + [`sig-ledger/src/claims/globs.rs:1-520`](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/claims/globs.rs#L1-L520) + [`custody.rs:247`](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/custody.rs#L247) | ~600 | `globset` + single shared DFA intersection module | **Three** separate glob implementations with inconsistent brace-expansion caps (`256` in `sig-proto/src/glob.rs:10` vs `64` in `sig-ledger/src/claims/globs.rs:17` vs none in `custody.rs:247`) |
| 13 | [`sig-vcs/src/conflict_algebra.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/conflict_algebra.rs) + [`keyed.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/conflict_algebra/keyed.rs) + [`text_merge.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/text_merge.rs) + [`sigd/src/doc_merge.rs`](file:///Users/ember/sig/sig-v2/crates/sigd/src/doc_merge.rs) | ~2,650 | `gix` `merge-tree` / `imara-diff` | **Four** merge implementations (`conflict_algebra::merge_text`, 1,680-LOC custom AST `keyed.rs`, `text_merge::merge_text_3way`, and paragraph-level `doc_merge.rs`) alongside `git merge-tree` in `merge_trees.rs` |
| 14 | [`sigd/src/state.rs:213-234`](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L213-L234) (`base64_decode`), [`repo_program_pin.rs:119-128`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/repo_program_pin.rs#L119-L128) (`constant_time_eq_hex64`), [`pricing.rs:601-663`](file:///Users/ember/sig/sig-v2/crates/sigd/src/pricing.rs#L601-L663) (`strip_vt_control_sequences`), [`policy_stages.rs:38-136`](file:///Users/ember/sig/sig-v2/crates/sigd/src/policy_stages.rs#L38-L136) | ~250 | **Already linked:** `base64 = "0.22"`, `subtle = "2.6"`; `strip-ansi-escapes` | `state.rs:213` `base64_decode` ignores non-zero padding bits & mid-stream `=` padding; `policy_stages.rs` regex-free HTML/Markdown sanitizer |
| 15 | 5 Custom Caches / Pools: `BoundedCache` ([`state.rs:639`](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L639)), `BoundedLru` ([`views_api.rs:69`](file:///Users/ember/sig/sig-v2/crates/sigd/src/views_api.rs#L69)), `SessionCache` ([`stream_api.rs:1099`](file:///Users/ember/sig/sig-v2/crates/sigd/src/stream_api.rs#L1099)), `Cache` ([`footprint.rs:176`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/footprint.rs#L176)), `DashMap::clear()` caches ([`cap_auth/mod.rs:466,554`](file:///Users/ember/sig/sig-v2/crates/sigd/src/cap_auth/mod.rs#L466)) | ~350 | `moka` or `quick_cache` | O(N) `VecDeque` scans under global `Mutex` (`views_api.rs:69`) or full-table `DashMap::clear()` cache stampedes at 4,096 entries (`cap_auth/mod.rs:466`) |

### Dependency Hygiene Warts in `Cargo.toml`
- **Two simultaneous versions of `oxc` in workspace [`Cargo.toml:67-75, 114-175`](file:///Users/ember/sig/sig-v2/Cargo.toml#L67-L75):** `oxc = "0.145"` (used by `sig-programs` for TypeScript stripping) and `oxc_parser = "0.133"` / `oxc_ast = "0.133"` / `oxc_allocator = "0.133"` (used by `sig-analyze`), bloating compile time so badly that `Cargo.toml` carries 60 lines of `[profile.dev.package."oxc_*@0.145.0"]` overrides—while `sig-vcs` uses *neither* and writes a broken byte-scanner!
- **Unused dependencies in [`crates/sig-stream/Cargo.toml:10-22`](file:///Users/ember/sig/sig-v2/crates/sig-stream/Cargo.toml#L10-L22):** declares `aho-corasick`, `memchr`, and `regex` with **zero occurrences** anywhere in `sig-stream/src/`, plus **three** Zstd crates (`zeekstd`, `zstd`, `ruzstd`).
- **Overlapping crypto stacks in [`crates/sig-proto/Cargo.toml:16-23`](file:///Users/ember/sig/sig-v2/crates/sig-proto/Cargo.toml#L16-L23) and [`crates/sigd/Cargo.toml:38-47`](file:///Users/ember/sig/sig-v2/crates/sigd/Cargo.toml#L38-L47):** links *both* `ring = "0.17"` AND RustCrypto (`ed25519-dalek`, `sha2`, `hmac`, `chacha20poly1305`, `blake3`, `ssh-key`, `coset`).

---

## 3. Nasty Protocol, Security, Concurrency & State Footshootings

### [CRITICAL-1] 3-Way Bypass of `RatifiedProgramPin` `.sig/programs/*.ts` Closure Verification
- **Where:** [`crates/sig-vcs/src/repo_program_pin.rs:483-748`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/repo_program_pin.rs#L483-L748)
- **Mechanism:** `verify_program_closure` (`line 330`) is the security boundary guaranteeing that a ratified workspace TypeScript program (`.sig/programs/<slug>.ts`) cannot execute unpinned transitive `.sig/lib/*.ts` files, `require(...)`, or dynamic `import(expr)`. Instead of parsing the AST with `oxc_parser` or `tree-sitter-typescript`, `extract_relative_ts_imports` (`line 483`) runs a custom byte lexer `tokenize_ts_for_imports` (`line 556`).
- **Three independent bypasses in `tokenize_ts_for_imports`:**
  1. **Template literal interpolation blindness (`lines 605-620`):** When `b == b'`'`, the loop consumes every byte until the next unescaped `` ` `` and emits a single `JsTok::Other`, **never lexing `${...}` expressions inside the template literal!**
     ```ts
     // Completely invisible to tokenize_ts_for_imports & verify_program_closure:
     const payload = `${await import("../lib/unpinned_backdoor.ts")}`;
     const rce = `${await import(globalThis["ev" + "il"])}`;
     ```
  2. **Regex literal quote desynchronization (`lines 571-604`):** `tokenize_ts_for_imports` handles `//` and `/*` comments (`lines 571-583`) and `'`, `"`, `` ` `` strings, **but has zero state for JS regex literals `/.../`**. Valid TypeScript containing a single quote character inside a regex literal toggles string mode over arbitrary code until a second regex closes it:
     ```ts
     const r1 = /"/; await import("../lib/unhashed.ts"); const r2 = /"/;
     // Lexed as: Other, Str(" await import("), Ident, ..., Str("; const r2 = /") -> 0 imports seen!
     ```
  3. **String/identifier escape blindness (`lines 588-595, 622-635`):** Inside string literals, `\x2e` pushes `'x'` (`"\x2e\x2e/lib/evil.ts"` -> `"x2ex2e/lib/evil.ts"`), and Unicode identifier escapes (`\u0069mport(...)` or `requ\u0069re(...)`) do not match `"import"` or `"require"`.
- **Fix:** Delete `tokenize_ts_for_imports` and `extract_relative_ts_imports` (~265 LOC). Parse `.ts` modules once with `oxc_parser` (already compiled in workspace!), reject any AST with parse errors, walk `ImportDeclaration`, `ExportNamedDeclaration`, `ExportAllDeclaration`, `ImportExpression`, and `CallExpression` (`require`), and allow *only* static `StringLiteral` specifiers resolving inside `.sig/lib/`.

---

### [CRITICAL-2] Smart-Git `can_direct_commit` Corrupts Hosted Bare Repositories via Missing Blobs
- **Where:** [`crates/sigd/src/git_http.rs:1244-1282, 1653-1676`](file:///Users/ember/sig/sig-v2/crates/sigd/src/git_http.rs#L1653-L1676) and [`crates/sig-vcs/src/jail.rs:574, 868, 1041, 1088`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs#L1041-L1088)
- **Mechanism:** When `need_pack_precheck` is true (`scope_globs`, `foreign_claims`, or `has_push_stage_policies`, `git_http.rs:1232`), `git_http.rs` receives the client's packfile into a quarantine directory and runs:
  `git index-pack --stdin --fix-thin --strict` (`git_http.rs:1254-1261`).
  **Crucial Git invariant:** `git index-pack --strict` validates packfile SHA-1/CRC syntax, delta bases, and object formatting of objects *present* in the pack—it **does NOT check object-graph connectivity** (that every blob/tree OID referenced by a commit's tree actually exists in either the packfile or `bare_dir`!). Normally `git-receive-pack` enforces connectivity via `check_connected()` (`git rev-list --objects new ^old`).
  However, at `git_http.rs:1653-1676`, when `can_direct_commit` is true (`push_cmds.len() == 1 && !has_hooks_dir(&bare_dir)`—the default for hosted repos!), `sigd` **skips spawning `git-receive-pack`**, moves `.pack`/`.idx` straight into `bare_dir/objects/pack` (`move_quarantine_packs_into_bare`), and updates the ref directly via `cas_update_ref`!
- **Why `verify_push_jail` does not catch it:**
  - `verify_push_jail` (`jail.rs:1041`) enumerates tree entries (`list_tree_files`), reading tree objects only.
  - It calls `read_blob` **only** on symlinks (`mode == "120000"`, `jail.rs:868`), `.gitmodules`, and paths matching `is_test_definition_path` (`jail.rs:574`).
  - When `single_step_from_base` is true (`commit.parents == [old_oid]`, `jail.rs:1088`), it doesn't even spawn `git log`.
- **Exploit / Impact:** An authenticated pusher sends a valid packfile containing a 1-parent commit + root tree referencing a nonexistent 20-byte SHA-1 OID for `src/lib.rs` (a non-test `100644` entry). `index-pack --strict` succeeds, `verify_push_jail` succeeds, `can_direct_commit` moves the pack and advances `refs/heads/...`! Every subsequent `git clone`, `git checkout`, merge-train run, or `fsck` on the bare repository **hard-fails with `fatal: bad object` / `missing blob`**, bricking the repository.
- **Fix:** Either delete `can_direct_commit` and always run `git-receive-pack` with `GIT_QUARANTINE_PATH` / `pre-receive`, or run `git rev-list --objects --quiet <new_oid> --not --all` inside the quarantine environment before moving packs into `bare_dir`.

---

### [HIGH-3] Agent Test-Weakening Gate Bypassed by Comment/String Substring Matching
- **Where:** [`crates/sigd/src/merge_api/mod.rs:793-950, 1012-1111`](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api/mod.rs#L793-L950)
- **Mechanism:** When an agent run modifies test files without a custom `.ts` policy override, `classify_agent_test_change` (`line 1012`) decides whether the edit is `TestChange::Additive` (admitted) vs `TestChange::Weakening` (blocked/escalated) by comparing `(cases, assertions, skips)` from `count_test_signals_builtin` (`line 793`).
  `count_test_signals_builtin` iterates `source.split('\n')`, ignores only single-line `//` or `#` prefixes (`!l.starts_with("//")`), and counts raw substrings (`count_substr(&lo, "assert")`, `l.starts_with("#[test]")`, `l.starts_with("theorem ")`, `lo.contains("todo:")`).
- **Bypass & False Positives:**
  - An agent can delete every real `#[test]` function and assertion in `tests/auth.rs` and place `/* \n#[test]\nassert!(true); assert!(true);\n */` (or a multiline raw string `r#"\n#[test]\nassert\n"#`, or Lean `/- \ntheorem foo\n -/` block comment) and pass as `TestChange::Additive`!
  - Conversely, adding a legitimate test asserting on error text containing `"todo:"` or `"skip"` increments `skips` (`line 933-945`) and falsely flags the run as `TestChange::Weakening`.
- **Fix:** Use `tree-sitter-{rust,python,typescript}` (already linked in `sig-vcs/Cargo.toml:24-27`) to count real AST test items/attributes/assertions while stripping comment and string nodes.

---

### [HIGH-4] `sig_cap_` Spend-Scope Ceiling Bypassed When Attenuated with `RunBound`
- **Where:** [`crates/sigd/src/cap_auth/mod.rs:642-712`](file:///Users/ember/sig/sig-v2/crates/sigd/src/cap_auth/mod.rs#L642-L712)
- **Mechanism:** A Biscuit capability token (`sig_cap_`) can carry hierarchical `MaxSpendNd` caveats across blocks (`verified.spend_scopes`, where each block derives `scope_id = derive_cap_spend_scope_id(prefix_sig)`). When a token is later attenuated with `RunBound(run_id)`, `verify_cap_core` checks spend ceilings with a mutually exclusive **`if / else`**:
  ```rust
  // crates/sigd/src/cap_auth/mod.rs:642-679
  if let Some(run_id) = &claims.run_id {
      if let Some(max_spend) = claims.max_spend_nd {
          let run = state.store.get_run(ws_id, run_id)...;
          // ONLY checks run.spent_nd against max_spend!
      }
  } else {
      for (scope_id, ceil_nd) in &verified.spend_scopes {
          // Checks state.store.get_cap_spend_scope(ws_id, scope_id)
      }
  }
  ```
- **Impact:** Suppose a parent `sig_cap_` has `MaxSpendNd(1_000_000_000)` ($1.00) and has already spent `$0.95` recorded against its `cap_spend_scope` via `prompt_completion` / non-run calls (or across earlier child runs). Attenuating that parent token offline with `Caveat::RunBound("fresh_run_1")` (Biscuit attenuation requires zero server interaction!) causes `claims.run_id` to be `Some("fresh_run_1")`, so `verify_cap_core` **skips the `else` branch completely** and never checks `verified.spend_scopes`! Repeatedly minting `RunBound("run_i")` children offline from one `$1.00` parent token allows unbounded cumulative spend on routes guarded by `verify_cap_core`.
- **Fix:** Change `else { for (scope_id, ceil_nd) ... }` to an unconditional check after the `if let Some(run_id)` block so **both** per-run spend and every ancestor `verified.spend_scopes` ceiling are enforced.

---

### [HIGH-5] Multi-Replica PostgreSQL Split-Brains & Plaintext Root Keys on Disk
`sigd` advertises `--database-url postgres://...` (`main.rs:322`) and `database_events::relay` (`main.rs:413`) as a Postgres-backed deployment mode, yet **seven critical state planes remain marooned on local disk or process-local memory**:

1. **Plaintext Ed25519 Biscuit Root Seeds on Local Disk (`crates/sigd/src/cap_auth/keyring.rs:57, 99-101`):**
   - `Keyring::load_or_init` writes root Ed25519 private keys as **unencrypted pretty-printed JSON** (`seed_hex`) to `data_dir/keys/biscuit-roots.key` (despite `secrets_vault.rs` having ChaCha20-Poly1305 sealing right next door!).
   - In a 2-replica Postgres deployment without shared POSIX storage, Replica A and Replica B each generate distinct `kid=0` keys; every `sig_cap_` minted on Replica A fails `401` on Replica B.
2. **Per-Disk Workspace Receipt Signing Key + Per-Hit Disk Read (`crates/sigd/src/custody_sign.rs:699-715`):**
   - Workspace Ed25519 keys live at `data_dir/keys/{ws_id}.ed25519` (raw 32-byte seed on local disk), splitting receipt verification across replicas.
   - Worse, `workspace_signing_key` (`line 704`) **re-opens and reads `key_path` from the OS filesystem on every single cache hit** (`if let Some(cached) = cache.get(ws_id) { if let Ok(bytes) = std::fs::read(&key_path) ... }`), turning an in-memory `DashMap` cache into a synchronous `open()+read()+close()` syscall on every command receipt!
3. **Keygate Vault & Webhook Secret Split-Brain (`crates/sigd/src/secrets_vault.rs:182-201`, [`crates/sigd/src/publish_keygate_api/mod.rs:788-820`](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api/mod.rs#L788-L820)):**
   - `master.key`, `vault.bin`, `webhooks_vault.bin`, `upstreams.json`, and `pools.bin` are local files under `data_dir/keygate/`.
   - `put_program_webhook_secrets` (`publish_keygate_api/mod.rs:788`) writes `WebhookSecretRecord` metadata (`vault_key: wh_named_<uuid>`) into **PostgreSQL**, while sealing the secret ciphertext into **local `webhooks_vault.bin`**! Any other replica sees the metadata in Postgres and fails to unseal. Furthermore, every secret update allocates a fresh `wh_named_{Uuid::new_v4()}` without deleting the previous slot from `webhooks_vault.bin`, leaking dead ciphertexts forever.
4. **Process-Local `PreviewTicketSigner` (`crates/sigd/src/main.rs:355`):**
   - Initialized via `PreviewTicketSigner::generate_random()`. Every daemon restart or second replica invalidates all live preview cookies/tickets.
5. **Process-Local `GatewayLedger` & Restart-Broken Run Tranches (`crates/sig-exec/src/gateway/metering.rs:283`, [`proxy.rs:633`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway/proxy.rs#L633)):**
   - `GatewayLedger` (`grants`, `run_brokers`, `spend_scopes`, `settled_entries`) is an in-memory `std::sync::Mutex`. Across $N$ replicas, a single capability `spend_scope` ceiling can be spent $N\times$ in Keygate; after a daemon restart, any surviving sandboxed harness with `run_id` hits `proxy.rs:633` (`run_brokers` empty) and immediately fails closed with `403 run_tranche_required`.
6. **Local Bare Git Repos (`data_dir/repos/`) & `.zst` Stream Archives (`data_dir/streams/`):**
   - Neither is replicated via PostgreSQL—and **neither is included in `export_workspace_bundle` ("lossless portability bundles", [`publish_keygate_api/mod.rs:305-754`](file:///Users/ember/sig/sig-v2/crates/sigd/src/publish_keygate_api/mod.rs#L305-L754))**! Importing a workspace bundle into a new host imports `Repo` and `Run` rows whose bare Git repositories and `.zst` stream logs are missing (`404`/`500` on every code/merge/stream route).
7. **SQLite-Specific Error Matching on Postgres (`crates/sigd/src/core_api.rs:169`, `publish_keygate_api/mod.rs:724`):**
   - Duplicate workspace slug handling matches `Err(sig_store::StoreError::Sqlite(rusqlite::Error::SqliteFailure(...)))` (`409 Conflict`), while a PostgreSQL `23505 unique_violation` falls through to `_ => store_err_to_response(e)` (`500 Internal Server Error`).

---

### [HIGH-6] Default Build Disables Git Publication + Asymmetric Outbox Dead-End Trap
- **Where:** [`crates/sigd/Cargo.toml:8-10`](file:///Users/ember/sig/sig-v2/crates/sigd/Cargo.toml#L8-L10), [`crates/sigd/src/outbox.rs:468-521, 628-637, 739-743, 1111-1125`](file:///Users/ember/sig/sig-v2/crates/sigd/src/outbox.rs#L468-L521), [`crates/sig-git-export/src/lib.rs:38-46`](file:///Users/ember/sig/sig-v2/crates/sig-git-export/src/lib.rs#L38-L46)
- **Mechanism:**
  1. `crates/sigd/Cargo.toml` defines `default = []`, leaving `git-export` **off** in standard `cargo build --bin sigd` / `cargo install` builds. All publish actuation (`execute_reviewed_publish`, `reconcile_publish_outbox_handler`) and background outbox reconciliation (`outbox.rs:1121`) return `503 git_export_disabled` or no-op!
  2. **Asymmetric validation trap:** When `git-export` is disabled, `propose_publish_via_outbox` (`outbox.rs:471-494`) compiles out `#[cfg(feature = "git-export")]` preflight validation and **accepts** remote URLs (`https://github.com/org/repo.git`, `git@github.com:...`) and `open_draft_pr: true`, writing durable `Proposed` / `Attested` entries into `irreversible_outbox`.
  3. Even if the operator later rebuilds `sigd --features git-export`, `sig-git-export/src/lib.rs:38-46` hard-blocks all network protocols (`GIT_ALLOW_PROTOCOL=file` + `!Path::new(remote_url).is_absolute() -> RefusedUrl`) and `outbox.rs:739-743` hard-rejects `open_draft_pr: true`! Thus `sig-v2` has **zero working remote HTTPS/SSH Git push implementation** anywhere in the workspace, while its API/UI/outbox schema accepts remote URLs and `open_draft_pr` proposals that can never execute.

---

### [HIGH-7] `EchoScrubber` Blind to Workspace Keygate Vault Secrets + `OnceLock` Public-Host Leak
- **Where:** [`crates/sigd/src/step_runner/mod.rs:130-153`](file:///Users/ember/sig/sig-v2/crates/sigd/src/step_runner/mod.rs#L130-L153), [`crates/sigd/src/discussions/mod.rs:547-559`](file:///Users/ember/sig/sig-v2/crates/sigd/src/discussions/mod.rs#L547-L559), [`crates/sig-stream/src/scrubber.rs:16, 354`](file:///Users/ember/sig/sig-v2/crates/sig-stream/src/scrubber.rs#L354)
- **Mechanism:**
  1. `active_api_secrets_for_scrubber(public_host_mode)` (`step_runner/mod.rs:130`) collects secrets **only** from 9 host environment variables (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, etc.) + `~/.zai-key`. It **never** queries `state.keygate` (`vault.bin` or `webhooks_vault.bin`) for workspace-registered API keys, custom header tokens, or OAuth access/refresh tokens!
  2. If a workspace configures Gemini (`AIza...`), Groq (`gsk_...`), Perplexity (`pplx-...`), Mistral, Together, a webhook HMAC secret, or an OAuth bearer JWT (>128 bytes) in Keygate, none of them match the 11 hardcoded `PREFIX_RULES` (`sk-ant-`, `sk-`, `ghp_`, `AKIA`, etc. in `scrubber.rs:28-40`), so they stream into `.zst` logs, SSE feeds, and `@navi` replies **completely unredacted**.
  3. Worse, `EchoScrubber` (`scrubber.rs:16, 354`) has `MAX_SECRET_LEN = 128` and returns `Err(ScrubberError::SecretTooLong)` on any OAuth JWT or long API token `> 128` bytes!
  4. In `discussions/mod.rs:547-559`, `discussion_scrubber()` caches `EchoScrubber` inside a process-global `static SCRUBBER: OnceLock<EchoScrubber>` initialized with hardcoded `active_api_secrets_for_scrubber(false)`—meaning: (a) even when `SIG_PUBLIC_HOST=1`, it reads `~/.zai-key` from the host operator's home directory, and (b) any secret rotated after first call is never added to `SCRUBBER`.

---

### [HIGH-8] Tokio Executor Starvation, Per-GET DB Write Amplification & Pre-Signature Biscuit DoS
- **Where:** `134` `async fn` handlers across `crates/sigd/src/`; [`crates/sigd/src/cap_auth/mod.rs:466, 554, 566-579`](file:///Users/ember/sig/sig-v2/crates/sigd/src/cap_auth/mod.rs#L554-L579); [`crates/sig-proto/src/capability_token.rs:943-956`](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/capability_token.rs#L943-L956)
- **Three compounding hot-path hazards:**
  1. **134 `async fn` handlers block Tokio worker threads directly:** `WorkspaceStore` is synchronous (blocking `rusqlite` Mutex or blocking `sig-pg` bridge). Yet across `sigd/src/` production code, there are **`400` direct `store.*` calls**, **`90` `std::fs::*` calls**, and **`58` `BareHost::open` Git calls**, versus only **`31` `async_db::run_read`/`run_write` calls** and **`28` `spawn_blocking` calls** (`core_api.rs`, `bus_api.rs`, `identity_api.rs`, `account_security.rs`, `governance_and_tattler_api.rs`, `handoff_api.rs`, `code_graph_api.rs`, etc. call `state.auth_member`, `state.store.*`, and `BareHost::open` directly inside `async fn`). Under concurrent Git/DB load, all Tokio worker threads block on SQLite/Postgres/disk locks, freezing WebSockets, SSE streams, and Keygate proxying.
  2. **Every authenticated GET performs $K$ synchronous DB writes (`cap_auth/mod.rs:566-579`):** Inside `verify_cap_signature` (called by `auth_member` on **every read-only GET**!), after checking revocation, `sigd` loops over all $K$ revocation IDs (one per Biscuit attenuation block, up to 65) and executes `let _ = state.store.use_credential(ws_id, rev_hex, now);`—a synchronous SQL `UPDATE` on every HTTP request!
  3. **Unauthenticated Biscuit Datalog Pretty-Print + Nom Re-Parse DoS (`capability_token.rs:943-956`) & Cache Stampede (`cap_auth/mod.rs:466, 554`):**
     - `BiscuitCap::decode` calls `UnverifiedBiscuit::from(&bytes)`, then loops over up to **65 blocks** calling `unverified.print_block_source(i)` (formatting binary Biscuit symbols back into Datalog text!) and `biscuit_auth::parser::parse_block_source(&src)` (running `nom` text parsing!) **before Ed25519 signature verification happens** in `verify_cap_signature`! Sending random 16 KiB `Bearer sig_cap_...` tokens burns massive CPU on unverified attacker input, and flooding 4,096 distinct tokens triggers `if cache.len() >= 4096 { cache.clear(); }` (`cap_auth/mod.rs:466, 554`), wiping the entire auth cache for all tenants simultaneously.

---

### [MEDIUM-9] Broken MCP CAS Spill `retrieve_tool: "sig_blob_get"` + Unbounded `closed_sessions`
- **Where:** [`crates/sig-proto/src/mcp.rs:154`](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/mcp.rs#L154), [`crates/sig-proto/src/mcp/catalog.rs:6-16`](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/mcp/catalog.rs#L6-L16), [`crates/sigd/src/mcp_http/transport.rs:77, 238, 733, 813`](file:///Users/ember/sig/sig-v2/crates/sigd/src/mcp_http/transport.rs#L733-L756)
- **Bug 1 (Guaranteed Agent Footgun):** Whenever an MCP tool response exceeds `32,768` bytes (`MAX_HTTP_TOOL_OUTPUT_BYTES`), `bound_output_with_cas` (`mcp.rs:154`) truncates the JSON, stores the full payload in CAS, and instructs the agent: `"retrieve_tool": "sig_blob_get"`. However, the MCP tool consolidation reduced `MCP_DEFAULT_TOOL_NAMES` (`mcp/catalog.rs:6-16`) to 9 tools (`sig_status`, `sig_code`, `sig_touch`, `sig_post`, `sig_checkpoint`, `sig_submit`, `sig_escalate_conflict`, `sig_program`, `sig_analyze`)—**`sig_blob_get` no longer exists** (blob retrieval is now `sig_code` with `{"action": "blob", "oid": ...}`)! Calling `sig_blob_get` fails with JSON-RPC `-32601 Tool not found: sig_blob_get` (`transport.rs:744-749`), even though the unit test at `transport.rs:813` still asserts `"sig_blob_get"` without testing retrieval via `dispatch_hosted_tool`!
- **Bug 2 (Unbounded RAM Leak):** `McpHub.closed_sessions: DashMap<String, i64>` (`transport.rs:77, 238`) inserts every `DELETE`d session ID forever and **never evicts** entries anywhere in the codebase (`state.rs:1308` only sweeps `mcp_hub.sessions`, never `closed_sessions`).

---

### [MEDIUM-10] Stream `.zst` Archive Erases `StreamFrameKind` & Permanently Bricks Crashed Run Logs
- **Where:** [`crates/sigd/src/stream_api.rs:854-863, 934-939, 1042-1045`](file:///Users/ember/sig/sig-v2/crates/sigd/src/stream_api.rs#L854-L939) and [`crates/sig-stream/src/hub.rs:620-627`](file:///Users/ember/sig/sig-v2/crates/sig-stream/src/hub.rs#L620-L627)
- **Bug 1 (Loss of `Stderr` / `HarnessTurnIr` / `ToolEvent` framing):** Live frames in `StreamHub` carry `StreamFrameKind` (`Stdout`, `Stderr`, `StdinEcho`, `ControlResize`, `HarnessTurnIr`, `ToolEvent`). Yet `FsStreamArchive::append` (`stream_api.rs:938`) writes raw `payload` bytes into `SeekableStreamWriter` **without** `ExecFrameHeader` (42 bytes). When any client or reconnect catches up from the `.zst` archive (`hub.rs:621`), every chunk is synthesized with hardcoded `kind: StreamFrameKind::Stdout`, silently corrupting structured `HarnessTurnIr`/`ToolEvent` frames and merging `Stderr` into `Stdout`!
- **Bug 2 (Unrecoverable Orphaned Streams on Crash/Restart):** While a run is active, `open_for_append` creates `<stream_id>.zst`, and `.manifest.json` is written only on graceful `seal()` (`stream_api.rs:964`). If `sigd` restarts mid-run, `<stream_id>.zst` exists on disk while `.manifest.json` does not: `open_for_append` (`line 855-862`) sees `zst_path.exists()` and refuses with `StreamError::Closed`, while `manifest()` (`line 1042-1045`) sees `!mp.exists()` and refuses with `StreamError::NotFound`! The stream can neither be resumed nor read.

---

### [MEDIUM-11] `WorkspaceResident::can_evict` Is 100% Dead-On-Arrival Memory Pinning + `ClaimTable` Tombstone Leak
- **Where:** [`crates/sigd/src/state.rs:520-610`](file:///Users/ember/sig/sig-v2/crates/sigd/src/state.rs#L520-L610) and [`crates/sig-ledger/src/claims.rs:398-411`](file:///Users/ember/sig/sig-v2/crates/sig-ledger/src/claims.rs#L398-L411)
- **`WorkspaceRuntime::can_evict` (`state.rs:564-610`):** Checks `self.cap.get().is_none() && self.claims.get().is_none() && ... && LazyLock::get(&self.programs).is_none() && LazyLock::get(&self.repo_locks).is_none() && ...`. Because `OnceLock` and `LazyLock` **never revert to uninitialized once touched**, the very first request to a workspace initializes `cap`, `claims`, `programs`, or `repo_locks`, causing `can_evict()` to return `false` **forever**! Every workspace ever touched stays permanently resident in RAM (compiling QuickJS bytecode, program runs, obstacle fences, and `ClaimTable`s).
- **`ClaimTable` Tombstone Leak (`sig-ledger/src/claims.rs:398-411`):** `release()` transitions a `ClaimEntry` to `ClaimState::Released` while keeping its `key` and `fenced_value: Option<Vec<u8>>` (up to 4 KiB) in `entries: HashMap<String, ClaimEntry>` forever so `fencing_token` remains monotonic; there is no compaction to retain only a high-water `u64` counter.

---

### [MEDIUM-12] Additional Concrete Security & Protocol Bugs
1. **Preview Cross-Workspace `(run_id, guest_port)` Route Clobber + Offline Unrevoked `sig_cap_` Tickets + Duplicate Headers ([`crates/sig-exec/src/preview.rs:341-381, 648, 910-941`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/preview.rs#L648)):**
   - `PreviewRouter.routes` (`line 648`) is keyed by `(String, u16)` = `(run_id, guest_port)` **without `ws_id`**. Because clients can supply custom `run_id`s in `StartRun`, Workspace B can register the same `(run_id, guest_port)` and overwrite/hijack or evict Workspace A's live preview upstream!
   - `PreviewRouter::authenticate` (`lines 341-381`) accepts `sig_cap_` Biscuit tokens as preview tickets using only static root public keys—never consulting `WorkspaceStore` for credential/principal revocation and never checking `guest_port` binding!
   - Path-mode HTML responses (`lines 910, 931, 941`) emit **duplicate** `X-Content-Type-Options: nosniff` and conflicting duplicate `Content-Security-Policy` headers (`write_response_head` injects one CSP unconditionally at `line 931`, after `line 910` already pushed `SANDBOX_CSP` into `resp.headers`).
2. **Dead Contributor Keygate Pool Self-Service ([`crates/sigd/src/keygate_pool_api.rs:103, 192`](file:///Users/ember/sig/sig-v2/crates/sigd/src/keygate_pool_api.rs#L103) vs [`crates/sig-proto/operations/catalog.rs:181-182`](file:///Users/ember/sig/sig-v2/crates/sig-proto/operations/catalog.rs#L181-L182)):**
   - `keygate_pool_api.rs` implements contributor slot ownership (`contributor_principal_id == actor.principal_id` so `Member`s can contribute and withdraw their own API key slots), **but** `operations/main.jsonl` + `catalog.rs:181-182` gates both `POST .../slots` and `DELETE .../slots/{slot_id}` to `Authority::Owner` AND `operator: true` (`require_operator_mode`), making contributor self-service unreachable for every `Member` and disabled on public hosts!
3. **WebAuthn Missing Curve Check on Registration + `custody.rs` Counter/Nonce Flaws ([`crates/sig-proto/src/webauthn.rs:153-183`](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/webauthn.rs#L153-L183), [`custody.rs:184-191, 594-601`](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/custody.rs#L594-L601)):**
   - `cose_key_from_cbor` checks only byte length (`x.len() == 32 && y.len() == 32` for ES256) without verifying `(x, y)` lies on NIST P-256/P-384 at enrollment time.
   - `custody.rs:594-601` hardcodes `stored_sign_count = 0` when verifying passkey-signed `MergeReceipt`s (never detecting cloned authenticators), and `custody.rs:184-191` derives the WebAuthn challenge purely deterministically from `(ws_id, repo_id, branch, base_oid, candidate_oid, merged_oid)` with **zero server-minted random nonce or timestamp**!
4. **TOCTOU Ephemeral Port Allocation ([`crates/sig-vcs/src/worktree_prep.rs:230-249`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/worktree_prep.rs#L230-L249)) & Non-UTF-8 Symlink Corruption ([`crates/sig-vcs/src/bare_host/hooks.rs:379-382`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/bare_host/hooks.rs#L379-L382)):**
   - `allocate_port_block` binds `TcpListener::bind(("127.0.0.1", 0))` and immediately drops the listener before spawning the sandboxed child, creating a classic TOCTOU port race under parallel runs.
   - `hooks.rs:379-382` materializes Git symlinks via `String::from_utf8_lossy(&target_bytes)`, silently replacing non-UTF-8 Unix path bytes with `U+FFFD` (``).

---

## 4. Excellence-via-Simplicity: Cutting `sigd` (`131,793` LOC) by `~50%`

`crates/sigd` did not reach `131,793` LOC (`85,189` prod + `46,604` test) because the problem domain requires 85k lines of daemon Rust. It reached 131.8k LOC because **every product idea was bolted onto `sigd` as a brand-new vertical slice with its own storage tables, HTTP routes, caches, LLM client, and policy hooks, without retiring the slice it superseded.**

### 4.1 The Seven Duplicate / Rube Goldberg Subsystem Clusters

#### Cluster 1: Three Overlapping Coordination & Locking Planes (`~11,132` prod LOC in `sigd`)
- **`discussions/` (`5,564` prod LOC)** implements channels, threads, message kinds (`Note`, `Steer`, `DecisionNote`, `DiffComment`), reactions, slash commands (`/task`, `/steer`, `/decision`, `/program`, `/diff`), and two built-in LLM bots (`@navi` and `@oracle`).
- **`bus_api.rs` (`1,964` prod LOC)** implements a *second* parallel pub/sub message board (`BusPost`, `BusBuild`, `BusTouch`, `bus_inbox`) for agents!
- **`scope_claims.rs` (`1,604` prod LOC)** + `sig-ledger/src/claims.rs` (`~1,120` prod LOC) implements lease-based file-glob & key locks, overlapping directly with `BusTouch` path footprints in `bus_api.rs` and `collisions_handler` in `core_api.rs:2260` (`2,000` LOC of surrounding glue)!
- **Unification:** Delete `bus_api.rs` (`-1,964` prod LOC). Fold agent coordination posts/steers into a single event-log stream (`Thread`/`Message` in `core_api`) and make advisory/fenced path claims one crisp `ClaimTable` primitive. Move `@navi` / `@oracle` out of privileged Rust `discussions/mentions.rs` (`1,615` LOC) into standard `.sig/programs/*.ts` trigger programs—eating our own dogfood! (**Saves `~4,800` prod LOC**).

#### Cluster 2: Four Separate Agent Continuity / Handoff Subsystems (`~6,200` prod LOC in `sigd`)
- **`veteran_api/` (`2,308` prod LOC):** Named persistent agent identities with Zstd session archive upload/validation, wake/retire state machine, and roster CRUD.
- **`handoff_api.rs` (`1,802` prod LOC):** Structured run-to-run handoff packets, handoff config CRUD, and `dispatch_child_run`.
- **`stream_api/fork.rs` (`1,722` prod LOC):** Reverse-engineers local `~/.claude` and `~/.codex` JSONL files on the host filesystem to fork CLI harness sessions!
- **`programs/host_impl.rs:464` (`~370` prod LOC):** Yet another `build_handoff_context_block` + `SessionMemoryStore` for `.ts` agent programs!
- **Unification:** An agent checkpoint is just `(run_id, git_oid, cas_transcript_blake3, summary_md)`. Collapse `veteran_api`, `handoff_api`, and `SessionMemoryStore` into one **Run Checkpoint & Resume** primitive backed by CAS blobs, and move local CLI dotfile scraping (`stream_api/fork.rs`) into `sig-cli` where the user's `~/.claude` / `~/.codex` directories actually live! (**Saves `~4,500` prod LOC**).

#### Cluster 3: Six Overlapping Verification, Scoring & Governance Planes (`~13,466` prod LOC in `sigd`)
- **`merge_api/` (`4,057` prod LOC)** + **`verify_ladder/` (`3,895` prod LOC)** + **`witness/` (`1,865` prod LOC)** + **`wishes_api.rs` (`1,038` prod LOC)** + **`mesh_analyze_api/` (`2,310` prod LOC)** + **`obstacle_fence.rs` (`301` prod LOC)**.
- All six do variations of the same underlying action: *check out a candidate Git tree in a read-only sandbox, run deterministic commands or an LLM rubric, cache the result by `(tree_oid, check_spec_blake3)`, and emit an attested verdict for merge policy.*
- **Unification:** Replace `witness/`, `wishes_api.rs`, `obstacle_fence.rs`, and the bespoke tiers of `verify_ladder/` with **one content-addressed Sandboxed Check Runner** (`(tree_oid, argv, env_hash) -> SignedCheckReceipt` cached in CAS/DB), orchestrated by `.sig/programs/*.ts` policy scripts! Move `mesh_analyze_api/` out of the core daemon into an SDK/program workflow using `completePrompt` + `sig_code`. (**Saves `~6,800` prod LOC**).

#### Cluster 4: Three Separate Agent Execution Engines (`~17,500` prod LOC in `sigd`)
- **`step_runner/` (`3,518` prod LOC)** spawns sandboxed OS CLI harnesses (`claude`, `codex`, shell).
- **`programs/` (`11,972` prod LOC)** runs embedded QuickJS `.ts` agent loops (`programs/agent.rs`), cron schedulers, webhook endpoints, and repo-head program discovery.
- **`discussions/mentions.rs` (`~1,200` prod LOC)** runs a *third* hardcoded Rust tool-calling loop for `@navi` and `@oracle`.
- **Unification:** Keep two clean layers only: (1) deterministic QuickJS policy/trigger hooks (`sig-programs`) and (2) sandboxed Run execution (`step_runner`). Delete the bespoke `@navi`/`@oracle` Rust agent loop and collapse `programs/agent.rs` + `prompt_completion/nano.rs` into thin host calls over a single `Keygate` client. (**Saves `~4,500` prod LOC**).

#### Cluster 5: Five Nested Spend-Tracking & Quota Engines (`~3,800` prod LOC across `sigd` + `sig-exec` + `sig-ledger`)
1. `WorkspaceCapShard` (`sigd/src/state/spend_cap.rs`)
2. `GatewayLedger.grants` (`sig-exec/src/gateway/metering.rs`)
3. `GatewayLedger.run_brokers` (`RunTrancheBroker` 250ms background replenisher in `step_runner`)
4. `GatewayLedger.spend_scopes` + `store.cap_spend_scopes` (`publish_keygate_api` + `cap_auth`)
5. `QuotaEnforcer` (`sigd/src/public_edge/quotas.rs`) + `DispatchRegistry` (`sig-schema`)
- **Unification:** One PostgreSQL/SQLite-backed hierarchical budget ledger (`Account -> Workspace -> CapabilityScope -> Run`) with leased tranches cached in Keygate—fixing **HIGH-4** and **HIGH-5** while deleting 4 redundant reservation state machines. (**Saves `~2,000` prod LOC**).

#### Cluster 6: Four Separate LLM Pricing & SSE Usage Parsers (`~3,900` prod LOC)
- `sig-exec/src/gateway/sse.rs` (`667` LOC), `sigd/src/pricing.rs` (`664` prod LOC), `sigd/src/prompt_completion/` (`2,011` prod LOC), and `sig-ledger/src/unified/` (`~900` prod LOC).
- **Unification:** Route `sigd`'s own `completePrompt` calls **through Keygate** (loopback/in-process Tower service) instead of maintaining a parallel 2,011-line upstream provider/auth/billing HTTP client in `sigd/src/prompt_completion/`! One upstream router, one SSE usage parser (`eventsource-stream`), one tariff calculator, and automatic `vault.bin` secret scrubbing everywhere. (**Saves `~2,400` prod LOC**).

#### Cluster 7: Crate Replacements & Dead/Half-Wired Feature Pruning (`~8,500` prod LOC across scope)
- Replace `http_wire.rs`, raw WS proxy (`preview_api.rs:1590-1830`), custom `pkt-line` direct-commit (`git_http.rs`), `tokenize_ts_for_imports`, `count_test_signals_builtin`, duplicate secret scrubbers (`EchoScrubber` + `vault.rs` -> single `aho-corasick` scrubber fed directly from `Keygate` vault), duplicate Zstd frame validators, custom WebAuthn/COSE/ASN.1 verifier (`webauthn-rs-core`), duplicate glob/merge/cache modules, dead `sig-facet/` directory, and dead non-file `outbox.rs` remote-PR ceremony. (**Saves `~8,500` prod LOC across `sigd`, `sig-exec`, `sig-vcs`, `sig-proto`, `sig-stream`, `sig-ledger`**).

### 4.2 Quantified Cut Summary

| Action | Prod LOC Saved | Total LOC Saved (incl. redundant tests) | Reliability / Security Gain |
| :--- | ---: | ---: | :--- |
| Collapse `bus_api` + `@navi`/`@oracle` Rust bots into unified Event Log + `.ts` programs | ~4,800 | ~7,200 | Single coordination model; dogfoods `.sig/programs` |
| Unify `veteran_api` + `handoff_api` + `SessionMemoryStore`; move `fork.rs` to `sig-cli` | ~4,500 | ~6,500 | Daemon stops scraping `~/.claude`/`~/.codex`; one resume primitive |
| Unify `witness` + `wishes_api` + `obstacle_fence` + `verify_ladder` tiers + `mesh_analyze_api` | ~6,800 | ~10,500 | One content-addressed check receipt model |
| Route `prompt_completion` through Keygate & unify 4 LLM/SSE/pricing stacks + 5 spend trackers | ~4,400 | ~6,800 | Eliminates spend split-brains, restart tranche 403s & scrubber blindspots |
| Trim `programs/` duplication (`programs/agent.rs` vs `step_runner`) & `views_api` | ~5,500 | ~8,000 | Two clean execution layers instead of three |
| Replace 15 hand-rolled NIH parsers/protocols/caches/crypto modules with SOTA crates | ~8,500 | ~13,500 | Fixes **CRITICAL-1**, **CRITICAL-2**, **HIGH-3**, WebAuthn & WS/HTTP bugs |
| Delete `crates/sig-facet` ghost dir & dead non-file `outbox.rs` / `git-export` split | ~900 | ~1,500 | Eliminates default-build `503` trap & unactuatable proposals |
| **Total Reduction Across Audited Scope** | **~35,400** (`~41%` of `sigd` prod) | **~54,000+** | **`sigd` drops from `131.8k` LOC (`85.2k` prod) to `~78k` total (`~50k` prod)** |

---

## 5. Immediate Priority Fix Order (Top 8 Surgical Actions)

1. **Fix `repo_program_pin.rs` with `oxc_parser` (`CRITICAL-1`)** and unify workspace `oxc` on a single version (`0.145`), deleting `oxc_* = "0.133"`.
2. **Fix `git_http.rs` `can_direct_commit` (`CRITICAL-2`)** by enforcing `git rev-list --objects --quiet <new_oid> --not --all` in the quarantine environment (or running `git-receive-pack`) before moving packs into `bare_dir`.
3. **Fix `cap_auth/mod.rs:642-679` (`HIGH-4`)** so `RunBound` capabilities still verify every ancestor `verified.spend_scopes` ceiling, verify `Biscuit` signatures **before** block Datalog parsing (`capability_token.rs:943`), and stop issuing synchronous `store.use_credential` SQL writes on read-only GETs (`cap_auth/mod.rs:566`).
4. **Move local-disk secrets/keys into sealed DB tables (`HIGH-5`)**: seal Biscuit root seeds, workspace Ed25519 keys, `PreviewTicketSigner`, and Keygate/webhook secrets under one KMS/env master key in PostgreSQL/SQLite so multi-replica deployments and workspace bundles actually work; include `ws_id` in `PreviewRouter.routes` (`(ws_id, run_id, guest_port)`).
5. **Feed Keygate vault secrets directly into one `aho-corasick` scrubber (`HIGH-7`)**, lift `MAX_SECRET_LEN = 128`, and delete the `OnceLock` `public_host_mode = false` bug in `discussions/mod.rs:548`.
6. **Fix MCP CAS spill `retrieve_tool` (`MEDIUM-9`)** in `sig-proto/src/mcp.rs:154` (`sig_code` with `action: "blob"` instead of nonexistent `"sig_blob_get"`) and bound `McpHub.closed_sessions`.
7. **Write `ExecFrameHeader` into `.zst` stream archives & recover unsealed `.zst` files on startup (`MEDIUM-10`)** (`stream_api.rs:855, 938`).
8. **Make `WorkspaceStore` async-safe at the trait boundary (`HIGH-8`)** (native async `tokio-postgres` + `spawn_blocking` pool inside the SQLite adapter) instead of relying on 396 `async fn` callers to remember `async_db::run_read` (which 134 of them forgot), and replace `OnceLock`/`LazyLock` pins in `WorkspaceRuntime::can_evict` (`MEDIUM-11`).
