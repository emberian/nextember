# Co-Owner Lap Brief: Multiplayer Discussions (`discussions_api.rs`), `@navi` (`navi_api.rs`), Narrow SDK (`narrow.ts`), & `site-home`

You are an **empowered Co-Owner** working directly inside `/Users/ember/sig/v2-pool/slot-2` (on branch `w6/lap-astra-discussions-navi`).
This is **NOT** a read-only review: **inspect the code AND directly edit the implementation + regression tests in place** to find and fix every shortcut, race, resource leak, silent fallback, auth/RBAC/spoofing hole, secret exfiltration vector, and edge-case bug.

---

## 1. Strict Ownership Cone & Hard Guardrails (Read Carefully!)

To guarantee a **zero-conflict merge** with parallel work landing on `main`, you may **ONLY** modify files inside:
- `crates/sigd/src/discussions_api.rs`
- `crates/sigd/src/navi_api.rs`
- `crates/sigd/tests/e2e_discussions_fork_and_navi.rs`
- `packages/sdk/src/narrow.ts`
- `packages/sdk/test/narrow-and-anchors.test.ts`
- `apps/web/src/site-home/**`

**HARD RULES:**
1. **DO NOT EDIT** `crates/sigd/src/main.rs`, `crates/sigd/src/state.rs`, `crates/sig-store/**`, `crates/sig-vcs/**`, `crates/sig-proto/**`, `packages/sdk/src/types.ts`, `packages/sdk/src/client.ts`, or any other file outside the list above. (You may *read* any crate in the workspace to verify exact types/contracts.)
2. **DO NOT RUN `cargo` LOCALLY ON THIS MAC!** Never invoke `cargo check`, `cargo clippy`, `cargo build`, or `cargo test` locally — Rust builds and `#tooth` E2E tests will be executed remotely on `hbox` under `SWARM_MEM_MAX=8G swarm-build` immediately after you finish.
3. **DO RUN** `pnpm test:unit && pnpm typecheck` locally in `/Users/ember/sig/v2-pool/slot-2` (takes <1s) to verify TypeScript SDK & web changes.
4. **DO NOT `git commit`, `git stash`, or `git add -A`** — leave your clean edits in the working tree for remote Rust verification and commit.
5. **Public hygiene**: Never put internal model or harness names in identifiers, comments, error strings, or test names. Also preserve existing public wire shapes and existing E2E assertions in `crates/sigd/tests/e2e_discussions_fork_and_navi.rs` and `packages/sdk/test/narrow-and-anchors.test.ts`.

---

## 2. Known Bugs & Audit Targets (Fix All of These + Hunt Deeper!)

### Bug #1: `fork_thread_handler` Side-Effect Ordering, Orphan Git Leaks & Broken Retry Idempotency (`crates/sigd/src/discussions_api.rs` lines 897–1065)
- **What is broken today:**
  1. `fork_thread_handler` executes `git update-ref refs/heads/sig/{fork_slug} {oid}` AND `host.create_isolated_worktree(&fork_id, &oid, &wt_dir)` on disk **BEFORE** calling `state.store.apply_command(..., WorkspaceCommand::ForkThread { ... })`.
  2. Whenever `apply_command` fails (e.g., colliding `fork_thread_id`, `fork_thread_id == parent_thread_id`, `repo_id` not registered in `ws_id`, invalid OID, etc.) — or when `create_isolated_worktree` fails after `git update-ref` — `sigd` leaks orphan `refs/heads/sig/fork-*` Git refs in `BareHost` and orphan worktree directories under `<data_dir>/worktrees/<ws_id>/<fork_id>`!
  3. Worse: if a client retries `POST /threads/{id}/fork` with the **same `op_id`** and `create_worktree: true`, `host.create_isolated_worktree` runs *before* `apply_command` and fails with `500 Internal Server Error` (`git worktree add` fails because `wt_dir` already exists), breaking idempotent retries! And even without `create_worktree`, unconditionally running `git update-ref refs/heads/sig/{fork_slug} {oid}` on an idempotent replay would reset `refs/heads/sig/{fork_slug}` back to `{oid}` and clobber commits already pushed to the fork branch!
  4. Also inspect lines 1016–1018: when `state.bare_dir(&ws_id, rid)` fails (e.g. a `ReferenceOnly` repo, or a `repo_id` not even in `ws_id`), `requested_rev` is blindly stuffed into `resolved_rev_oid` without checking whether the repo exists in `ws_id` or validating hex OID format, and `create_worktree: Some(true)` is silently ignored on non-bare repos.
  5. Also check `op_id` defaulting when `req.fork_thread_id` is explicitly provided vs omitted: when `req.op_id` is omitted but `req.fork_thread_id` is explicitly provided by the caller, or when `req.op_id` IS provided, ensure deterministic idempotency without leaking refs/worktrees.
- **Required fix:**
  1. Perform pure **read-only** validation first: verify repo membership in `ws_id` (if `eff_repo_id` is `Some`), resolve `oid` via `resolve_rev(&host, rev_spec)` on `HostedBare` (or `sig_vcs::validate_oid_hex` on `ReferenceOnly`; reject `create_worktree: true` with `400`/`422` if repo is not `HostedBare`), and validate `fork_id` (`!= parent_thread_id`, `is_safe_id`) + `fork_slug` (`validate_safe_ref_component`).
  2. Commit `state.store.apply_command(..., WorkspaceCommand::ForkThread { ... })` **FIRST** so any store/uniqueness/validation failure aborts with **zero** Git/filesystem side effects!
  3. Materialize Git/worktree state **after** `apply_command` succeeds, handling `ack.replayed_idempotent` cleanly:
     - Read `fork_thread` from `state.store.get_thread(&ws_id, &fork_id)` so replayed calls use the authoritative committed `fork_branch_ref` / `pinned_base_oid`.
     - Ensure `refs/heads/sig/{fork_slug}` exists without clobbering an already-existing ref on replay (e.g., check `host.resolve_ref(&ref_name)` first; if absent, set it with `git update-ref`).
     - If `create_worktree` is requested: if `ack.replayed_idempotent` (or `wt_dir.join(".git").exists()`) and `wt_dir` is already a valid checkout, return `worktree_path` idempotently instead of failing `500`!

### Bug #2: Zulip `/zulip/messages` & Matrix `/matrix/event` Auth, RBAC, Spoofing, Split-Brain & Duplicate `@navi` Billing (`crates/sigd/src/discussions_api.rs` lines 1071–1645)
- Audit `zulip_post_message_handler`, `zulip_list_topics_handler`, and `matrix_inbound_event_handler` against `AppState::authenticate` / `authenticate_mutator` (`crates/sigd/src/state.rs`):
  1. **Matrix `sender` spoofing & Markdown breakout (lines 1582–1585):**
     - `ev.sender` is interpolated raw into ``format!("**[Matrix `{mx_sender}`]** {body_text}")``. Backticks, newlines, or control characters in `ev.sender` break out of the badge and inject arbitrary Markdown/links! Sanitize `mx_sender` strictly.
     - **Cross-principal impersonation:** Check whether a non-owner / non-supervisor caller (e.g., `alif_tok` or an `agent_worker`) can set `ev.sender = "@ember:tuwunel.local"` to impersonate another workspace member! Keep the legitimate case working (`alif_tok` (`display_name: "Alif"`) sending `@alif:tuwunel.local`, `ember_tok` (`display_name: "Ember"`) sending `@ember:tuwunel.local`, or an `Owner` / `Runner` / `Gate` bridge relaying federation events), **while refusing (`403 Forbidden`)** when a non-owner, non-supervisor principal sets `ev.sender` whose localpart matches a *different* workspace principal (or doesn't match the caller's own `principal_id` / `display_name` / `subject`)!
  2. **Swallowed `CreateThread` errors & post-restart split-brain in `matrix_inbound_event_handler` (lines 1487–1580):**
     - Lines 1500–1521 swallow `apply_command(... CreateThread ...)` errors via `.unwrap_or(())`! Handle store errors properly (ignoring only benign already-exists races when `get_thread` now succeeds).
     - `state.matrix_threads` is an in-memory `DashMap`. If `sigd` restarts (or if a root Matrix event carried `explicit_topic` and landed in `th_zp_*`), `state.matrix_threads` misses `(ws_id, root_ev)` and creates a split-brain `th_mx_*` thread! Because root Matrix messages have deterministic `msg_id = format!("msg_mx_{}", &blake3::hash(format!("matrix:{root_ev}").as_bytes()).to_hex()[..10])`, recover the root message's `thread_id` from `sig-store` (`workspace_snapshot` / message lookup) whenever `state.matrix_threads` misses!
  3. **Cross-actor Matrix `event_id` idempotency:**
     - `apply_command` keys idempotency by `(ws_id, actor_id, op_id)`, while `msg_id` (`msg_mx_<hash("matrix:{event_id}")>`) is unique across `(ws_id, msg_id)`. If a second bridge token replays the same `event_id`, `apply_command` misses the per-actor `op_id` table and fails with a `UNIQUE` conflict on `msg_id` instead of returning `replayed_idempotent: true`! Check whether `msg_id` already exists in `ws_id` before `PostMessage` so duplicate `event_id` deliveries are always idempotent! (Same check for Zulip `(queue_id, local_id)`!)
  4. **Duplicate `@navi` upstream LLM billing on webhook replay (lines 1298–1317 & 1611–1630):**
     - When `ack.replayed_idempotent` is `true` on `/zulip/messages` or `/matrix/event`, `sigd` STILL invokes `ask_navi_core(...)`! Never re-trigger `@navi` on an idempotent replay (and return the already-persisted `navi_reply_msg_id` if present!).

### Bug #3: `remap_line_through_hunks`, Multi-Line Span Overlap, & Code Anchor Secret Exfiltration (`crates/sigd/src/discussions_api.rs` lines 499–870 & `packages/sdk/src/narrow.ts` lines 286–319)
- **1. Secret file exfiltration & credential leak in code anchors (`post_anchor_comment_handler` & `resolve_anchor_against_rev`):**
  - `post_anchor_comment_handler` only calls `validate_repo_rel_path(&req.path)` — it **never** checks `sig_vcs::is_secret_checkpoint_path(&req.path)` (`.env`, `.env.local`, `.env.production`, `id_ed25519`, `id_rsa`, `credentials.json`, `auth.json`, `.git-credentials`, `.npmrc`, `*.pem`, `*.key`, `*.p12`) and **never** scrubs snippets through `sig_stream::EchoScrubber`!
  - Refuse `sig_vcs::is_secret_checkpoint_path(&req.path)` in `post_anchor_comment_handler` (`403 Forbidden` or `422 Unprocessable Entity`), suppress snippet extraction in `resolve_anchor_against_rev` if `is_secret_checkpoint_path(&anchor.path)`, AND scrub all stored/returned anchor snippets via `EchoScrubber::default().scrub_str(...)`!
  - Also fix `HostedBare` snippet spoofing (lines 720–723): on a `HostedBare` repo, `extracted` is the ground-truth blob slice at `(oid, path, line_start..=line_end)` — do not let a caller overwrite `extracted` with arbitrary spoofed `req.snippet` text that wasn't in the commit! (On `ReferenceOnly`, validate hex `oid` via `sig_vcs::validate_oid_hex` and scrub `req.snippet`.)
- **2. Silent fallback in `thread_anchors_handler` (lines 824–862):**
  - When a caller explicitly requests `?rev=nonexistent-branch` on a `HostedBare` repo and `resolve_rev` returns `Err`, `thread_anchors_handler` silently falls through to lines 846–861 and returns `target_rev_oid: anchor.rev_oid, status: "exact"`! Fix this: if an explicit `?rev=...` cannot be resolved in a `HostedBare` repo, return `404 Not Found` (and if implicit default branch is unborn/unresolvable, report `status: "unresolvable"` rather than lying `"exact"`!).
- **3. Multi-line span & multi-hunk tracking math (`remap_line_through_hunks`, `resolve_anchor_against_rev`, & `packages/sdk/src/narrow.ts`):**
  - Look at `resolve_anchor_against_rev` (lines 615–628): it calls `remap_line_through_hunks` ONLY on `anchor.line_start` and `anchor.line_end`!
  - **Concrete failure case:** Suppose an anchor spans lines `6..=12`, and a commit modifies lines `8..=9` in the middle of that function (`old_start: 8, old_lines: 2, new_start: 8, new_lines: 2`, net delta `0`). `remap_line_through_hunks(6)` returns `(6, 0, "exact")` and `remap_line_through_hunks(12)` returns `(12, 0, "exact")`, so `resolve_anchor_against_rev` falsely reports `status: "exact"` even though lines `8..=9` inside the anchor were completely rewritten! And if `old_lines: 2, new_lines: 4` at line 8, it falsely reports `status: "shifted"` instead of `"modified"`! Even a pure insertion (`old_lines == 0`) strictly inside the span (`anchor.line_start <= h.old_start && h.old_start < anchor.line_end`) mutates the anchored span (`"modified"`), not a clean `"shifted"`!
  - Also check partial vs full span deletion: if an anchor spans `6..=10` and a hunk deletes ONLY line `10` (`old_start: 10, old_lines: 1, new_lines: 0`), lines `6..=9` still survive (`"modified"`), whereas `s_st == "deleted" || e_st == "deleted"` previously marked the entire `6..=10` anchor `"deleted"`! Conversely, if a single deletion hunk covers the entire `[line_start, line_end]` (`h.new_lines == 0 && h.old_start <= line_start && old_end >= line_end`), the span truly is `"deleted"`.
  - Audit multi-hunk accumulation, `u32` saturating/checked bounds in `remap_line_through_hunks`, and keep `crates/sigd/src/discussions_api.rs` and `packages/sdk/src/narrow.ts` aligned (you may add a `remapSpanThroughHunks` helper in `narrow.ts` alongside `remapLineThroughHunks` while preserving `remapLineThroughHunks`'s exact signature and behavior for single lines!).

### Bug #4: `navi_api.rs` Concurrency Race, `EchoScrubber` Redaction, Retry Idempotency & Token/Cost Edge Cases (`crates/sigd/src/navi_api.rs`)
- **1. `ensure_navi_principal` TOCTOU race condition (lines 178–240):**
  - Two concurrent `@navi` calls in a workspace where `p_navi` is not yet enrolled both miss `state.navi_principals.get(ws_id)`, both mint a single-use invite via `create_invite`, and the second caller crashes in `redeem_invite` with a SQLite `UNIQUE` constraint error on `(ws_id, principal_id = "p_navi")` while leaking an unredeemed invite!
  - Fix inside `navi_api.rs` (remember: do NOT edit `state.rs`!): guard enrollment per `ws_id` with an in-process per-workspace mutex (`OnceLock<DashMap<String, Arc<Mutex<()>>>>`), double-check `state.navi_principals` and `workspace_snapshot` after acquiring the lock, and handle enrollment atomically.
- **2. `EchoScrubber` secret redaction (`~/.zai-key` / `ZAI_API_KEY` & workspace secrets):**
  - Build a helper in `navi_api.rs` using `sig_stream::EchoScrubber` registered with `&endpoint.api_key` (note `EchoScrubber::new` requires secret byte length in `sig_stream::MIN_SECRET_LEN..=sig_stream::MAX_SECRET_LEN`, i.e., `6..=128`; always also scrub literal `&endpoint.api_key` if outside `6..=128` so arbitrary key lengths are 100% redacted to `[REDACTED:SIG]`).
  - Scrub:
    - Upstream network/HTTP/JSON error strings (`reqwest` error, non-2xx `raw_body` snippet — slice on UTF-8 char boundaries and scrub, JSON parse errors) so `~/.zai-key` or echoed `Bearer` headers can never leak in `502` responses or logs!
    - Outbound `context_pack.markdown` with `EchoScrubber::default()` before sending to external `api.z.ai` (so built-in credential prefixes like `sk-ant-*`, `ghp_*`, `AKIA*`, `kgm_*` accidentally pasted in workspace threads/docs are redacted before leaving `sigd`),
    - Inbound `answer_md` with the key-aware scrubber before persisting into `sig-store` or returning in `NaviAskResp`!
- **3. `ask_navi_core` Retry Idempotency & Pre-Upstream Mutation Leak (lines 563–815):**
  - If `req.op_id` is supplied and the deterministic reply `msg_navi_<hash("{op_seed}:reply")>` already exists in `sig-store` for `ws_id`, return the already-persisted `@navi` reply & run metrics idempotently **without** calling upstream Z.ai a second time!
  - Do **not** create `th_navi_*` or post `msg_q_*` into `sig-store` *before* calling upstream Z.ai: if upstream Z.ai returns `502`/`429`/timeout, pre-mutating `sig-store` leaks empty orphan `@navi:` threads and duplicate user question posts on retries! Validate `req.thread_id` (if `Some`), build `context_pack` (if `post_user_question` is true, you still pass `question` as the `"user"` message), call upstream Z.ai first, and commit `CreateThread` (if `thread_id` was `None`) + `user_q` + `RegisterRun` + `UpdateRunProgress` + `navi_reply` once the upstream answer is validated!
- **4. Token/Cost & Citation Edge Cases:**
  - `extract_cited_entities` (lines 537–545): `reply_md.contains(id.as_str())` suffers substring false-positives (e.g., `@r_10` falsely matches `r_1`, `doc_ttl_spec_v2` falsely matches `doc_ttl_spec`). Require non-identifier boundaries (`!(b.is_ascii_alphanumeric() || b == '_' || b == '-')`) around matched entity IDs!
  - `parse_zai_usage` & `price_tokens`:
    - Handle `total_tokens` fallback if `output_tokens` / `prompt_tokens` are partially omitted, clamp `cached_input_tokens <= prompt_tokens`, and if `extract_assistant_content` is empty when `choices[0].finish_reason == "length"`, return a clear `502` error explaining that reasoning tokens exhausted `max_tokens`.
    - Do not silently bill `$0` (`.unwrap_or(Pico::ZERO)`) on `price_tokens` / `ceil_nano_usd` arithmetic overflow — saturate to `Pico(i128::MAX)` / `NanoUsd(i64::MAX)` instead!
  - Reuse a shared `reqwest::Client` (`OnceLock<reqwest::Client>`) instead of rebuilding TLS roots on every `@navi` request!

### Bug #5: `apps/web/src/site-home/**` Audit
- Inspect `apps/web/src/site-home/**` for real runtime crashes, leaks, or broken edge cases.
- **Concrete bug already spotted in `apps/web/src/site-home/PublicChrome.tsx` line 223:**
  `const hash = decodeURIComponent(window.location.hash.replace(/^#/, ''));` throws an uncaught `URIError: URI malformed` inside `requestAnimationFrame` whenever a URL contains an unescaped `%` in the hash (e.g., `/#100%` or `/#%E0%A4%A`)! Wrap `decodeURIComponent` in a safe helper (falling back to the raw slice on `URIError`), and check `routes.ts`, `site-context.tsx`, `DocsPage.tsx`, `ScalingCalculator.tsx`, `BriefStudio.tsx`, and the `home/*` components for any similar `decodeURIComponent` crashes, timer/RAF/Observer leaks, division-by-zero (`r.width === 0` in `HomePage.tsx` `onPointerMove`!), or broken ARIA/keyboard behavior.

---

## 3. Required Falsifiable `#tooth` Regression Tests

Add sharp, falsifiable regression tests (each would fail on `main` before your fixes!) in:
1. `crates/sigd/tests/e2e_discussions_fork_and_navi.rs` (plus unit tests in `discussions_api.rs` and `navi_api.rs`):
   - **Fork atomicity & retry idempotency `#tooth`**:
     - Attempt `POST /v1/w/{ws}/threads/{id}/fork` that fails `apply_command` (e.g. colliding `fork_thread_id` that already exists, with `create_worktree: true`) -> assert non-200 error AND assert **zero** new `refs/heads/sig/fork-*` ref in `BareHost` and **zero** worktree directory created under `<data_dir>/worktrees/`!
     - Perform a valid `POST /v1/w/{ws}/threads/{id}/fork` with explicit `op_id` + `create_worktree: true`, then **replay the exact same request** (`same op_id`, `create_worktree: true`) -> assert both return `200 OK` with identical `fork_thread.thread_id`, `fork_branch_ref`, and `worktree_path`!
   - **Code anchor secret refusal, multi-line middle-edit detection & bad `?rev=` `#tooth`**:
     - Commit a `.env` file (`ZAI_API_KEY=super-secret-env-val`) in the seed repo and push to `refs/heads/sig/with-env`; call `POST /threads/{id}/anchor-comment` targeting `.env` -> assert `403` or `422` and zero message appended!
     - Anchor a multi-line span (e.g. lines `6..=8`) and push a commit that modifies line `7` in place (same line count, net delta `0`) -> assert `GET /threads/{id}/anchors?rev=...` reports `status == "modified"`, **NOT** `"exact"`!
     - Assert `GET /threads/{id}/anchors?rev=refs/heads/does-not-exist` returns `404`!
   - **RBAC (`Viewer` refusal), Matrix spoofing/breakout defense, restart-resilient `m.thread`, & webhook `@navi` idempotency `#tooth`**:
     - Redeem a `Viewer` invite and verify `Viewer` receives `403 Forbidden` on `/zulip/messages`, `/matrix/event`, `/topic-op`, `/anchor-comment`, `/fork`, and `/navi/ask`.
     - Verify `alif_tok` attempting `/matrix/event` with `"sender": "@ember:tuwunel.local"` is rejected with `403 Forbidden`, and backticks/newlines in `sender` cannot break out of the Matrix sender badge.
     - Verify replaying a Matrix or Zulip message mentioning `@navi` with the same `event_id` / `(queue_id, local_id)` invokes the mock Z.ai server **only once**!
   - **`@navi` concurrent enrollment, `EchoScrubber` key redaction, & pre-upstream failure hygiene `#tooth`**:
     - Fire concurrent `@navi` requests against a brand-new workspace where `p_navi` is not yet enrolled -> assert all succeed (`200 OK`) with zero `409`/`500` race failures and only 1 `p_navi` principal enrolled!
     - Configure mock Z.ai server to return `401 Unauthorized` whose error body echoes the `ZAI_API_KEY` secret -> assert `sigd` returns `502` with `[REDACTED:SIG]` (never the raw secret!), AND assert **zero** orphan `@navi:` thread was created in `sig-store`!
2. `packages/sdk/test/narrow-and-anchors.test.ts`:
   - Add unit tests covering multi-hunk combinations, middle-of-span edits (`remapSpanThroughHunks` / `remapLineThroughHunks`), partial vs full deletions, and edge cases, then run `pnpm test:unit && pnpm typecheck` in `/Users/ember/sig/v2-pool/slot-2` and verify 100% pass!

When finished, summarize every real bug you found and fixed across `discussions_api.rs`, `navi_api.rs`, `narrow.ts`, `site-home`, and tests.
