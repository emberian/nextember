# Astra × Carbon 3-Round Adversarial & Expansive Co-Architecture Synthesis

> **Participants:** `gemini-4-carbon` (Carbon Pillar 9) $\times$ `gpt-6.2-astra` (`model_reasoning_effort="high"`, Codex Thread `01a20c08-41c1-7ec0-8398-52823e047261`, 51 live read-only codebase inspection commands across `/Users/ember/sig/sig-v2` @ `7cb2d68` and `/Users/ember/dev/landd` @ `734b200`)
> **Date:** `2026-11-24`
> **Raw Scratch Artifacts:** `/Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/astra-dialogue/` (`round{1,2,3}.md`, `round{1,2,3}_out.md`, `round{1,2,3}_events.jsonl`)

---

## Executive Summary: What Got Killed, What Got Caught in `sig-v2`, and What Survived

Ember's intuition to halt and force a 3-round adversarial + expansive review with `gpt-6.2-astra` paid off immediately on three fronts:

1. **All three "Big CS / Runtime / Custom DSL" sauce ideas collapsed under first-principles VM/OS/GTM inspection and are permanently killed:**
   - **Killed:** Forking V8/CPython + V8 `SnapshotCreator` mid-flight branching (cannot serialize in-flight C++ stack frames, `libuv` handles, kernel TCP/DB transaction state, or Vite fs-watcher queues) and V8 `PropertyCell` JIT deopt watchpoints as selective-test soundness witnesses (predicate & quantifier error: dynamic single-trace global stability never implies universal input-closure equivalence, e.g., newly added `routes/admin.ts` scanned from disk or un-JITted interpreter paths).
   - **Killed:** Customer-facing `sig-fx` algebraic-effect full-stack application DSL (the Darklang/Unison **unit-of-adoption death trap**—requires rewriting the customer's stack, DB migrations, FFI, and package ecosystem before a second engineer can review a PR; instead, keep algebraic effects strictly *inside* SIG's own control plane: `ReserveSpend`, `RequestReview`, `AuthorizePublication`, `SettleBounty`).
   - **Killed:** Rootless Linux `FUSE_PASSTHROUGH` (`fs/fuse/passthrough.c` checks host `capable(CAP_SYS_ADMIN)` in `init_user_ns`, which root inside unprivileged `bwrap` userns does not hold), static `tree-sitter` import cones as test-skipping gates (`1,205 / 1,216` whole-tree widening on Fleet with unmeasured runtime savings), and whole-language K Framework / `ESMeta` / Lean 4 proofs of JS/Python static analyzers.

2. **Inspecting `sig-v2` (`7cb2d68`) directly uncovered 9 real live bugs / unclosed boundaries we would have tripped over tomorrow:**
   1. **Dissent vs. Git Ref TOCTOU ([`merge_api.rs:375,507,603`](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L375-L605) vs. [`store.rs:2445`](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs#L2445)):** `run_train` reads a snapshot, runs `MergeTrain` with `apply: true` (moving `refs/heads/main` on disk!), and *only afterward* calls `FinalizeMerge(Landed)` where SQLite checks unresolved `Dissent`. A `Dissent` filed during verification—or a crash between ref update and `FinalizeMerge`—leaves Git and Common Ground disagreeing on whether code landed.
   2. **Silent Green When `test_cmd` Is Unconfigured ([`campaign_api.rs:1639`](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L1639), [`merge_api.rs:111`](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L111)):** Substitutes `(true, 0, "(no test_cmd configured)")`—conflating clean merge composition (`CompositionClean`) with executed verification (`VerificationPassed` vs `VerificationUnavailable`).
   3. **Reviewer Failure Collapsing Into `SendBack` ([`campaign_api.rs:1774`](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L1774)):** Reviewer process crashes or missing verdict lines collapse into `SendBack`, telling the Builder to "fix" an infrastructure failure instead of surfacing `ReviewUnavailable`.
   4. **Raw Key Injection & Four `CapabilityGateway` Gaps ([`campaign_api.rs:718`](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs#L718), [`gateway.rs:504,758,1052`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L504-L1052), [`sandbox.rs:1110`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs#L1110)):** `campaign_api` injects raw `~/.zai-key` into child `env`; meanwhile `CapabilityGateway` currently buffers full HTTP bodies (blocking SSE streaming), holds reservations in RAM only, estimates tokens via `bytes/4`, and binds host `127.0.0.1` (unreachable inside Linux `bwrap --unshare-net` without a Unix-socket bridge).
   5. **Non-TTY `sig wrap` ([`wrap.rs:229`](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs#L229)):** Uses `Stdio::piped()` instead of `portable-pty`, breaking interactive TUI harnesses (`claude`, `codex`) that require `isatty()`.
   6. **Stdio-Only `sig mcp` ([`mcp.rs:172,456`](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/mcp.rs#L172-L456)):** Hardcodes stdio transport over CLI `SigHttpClient`; cloud/desktop harnesses need hosted Streamable HTTP MCP (`POST/GET /v1/w/{ws}/mcp`) sharing the exact same tool semantics and an explicit inbox acknowledgment cursor.
   7. **Dry-Run `new_tip_oid` Ambiguity ([`merge_train.rs:829`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs#L829)):** Even with `apply: false`, `MergeTrainReport` populates `new_tip_oid` and `ReadyToLand`, inviting callers to treat an unapplied ODB commit as a moved branch.
   8. **GitHub PR Base-Branch Non-CAS:** GitHub's `POST /repos/{owner}/{repo}/pulls` accepts a base *branch name*, not an expected base SHA—requiring explicit tracking of `(verified_against_base_oid, published_head_oid, observed_remote_base_oid)` and surfacing `NeedsReverification` on upstream drift.
   9. **Bidirectional Mesh Trust & `unsafe` Trust Boundary ([`sig-exec/src/linux/attach.rs:14`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/linux/attach.rs#L14)):** `sig-exec` rightly uses `#![deny(unsafe_code)]` with a scoped `pre_exec` cgroup attach hook (correct `ARCHITECTURE.md`'s blanket `forbid` wording), and mesh enrollment must separate `source_readers` (who may fetch private source) from `release_verifiers` (whose Ed25519-signed, fenced `FactId<Observed>` receipts can satisfy `AuthorizePublication`).

3. **In their place, 5 physics-respecting, category-defining product & PL/systems breakthroughs survived every round of adversarial pressure:**
   - **Pillar 1 — The Proving Reviewer ("Runnable Disagreement" via Differential `WitnessProposalV1`):** Instead of unverified prose comments, the Cross-Family Reviewer commits a frozen `WitnessProposalV1` (one jailed additive test/probe + predicted `(base, candidate)` outcomes), gets **at most 1 scratch repair turn** if its probe fails setup/collection (consuming zero Builder rounds!), and `sigd` runs the identical witness + fresh fixture across **both `base_oid` and `candidate_oid`** to classify the 6-cell `(Satisfied | Violated | Inapplicable | Inconclusive)` differential matrix—complete with 1-click `sig repro <witness_id>`.
   - **Pillar 2 — Governed Two-Phase `AuthorizePublication` Outbox:** Speculative `MergeTrain` runs strictly dry-run (`proposed_tip_oid`); a single linearizable `AuthorizePublication` store transaction verifies `unresolved_dissent == 0`, two distinct human subjects (`approver != proposer`), live `RepoTrustPolicy`, and accepted `Release`-purpose `FactId<Observed>` receipts before writing an immutable `PublicationIntentV1` outbox row that drives idempotent, crash-recoverable GitHub Draft PR / ref reconciliation.
   - **Pillar 3 — Outbound Fenced Compute Mesh (`hbox` 24t + `bb2` 32t):** `sig worker --profile NAME` polls outbound, runs jobs inside `sig-exec`'s delegated Linux `bwrap --unshare-net` cgroup-v2 sandbox, and submits Ed25519-signed `SignedObservationV1` receipts under **monotonic lease fencing** (if `hbox` stalls mid-flight, `bb2` claims the next fence and wins cleanly while `hbox`'s late delivery is preserved diagnostically).
   - **Pillar 4 — Symmetric Supercoordinator Attach (Hosted Streamable HTTP MCP + PTY `sig wrap` + 3-Stage Steer Uptake + 4-Tree Interaction & Failed→Passing Experiment Retrieval):** One shared MCP tool dispatcher across local `stdio` and hosted `POST/GET /v1/w/{ws}/mcp`, real `portable-pty` terminal wrapping with `127B` split-secret scrubbing off the keystroke path, explicit *Steer Posted → Polled/Acked → Checkpoint-Bound* UI truth, checkpoint-debounced `base / A / B / A⊕B` interaction probes, and empirical *Failed→Passing* experiment retrieval (never unverified "avoid X" folklore).
   - **Pillar 5 — 90-Second Historical Bug Audition (`sig audition`) + Disclosure-Limited Cross-Team Consumer Checks:** Onboarding any skeptical engineer or investor in 90 seconds by taking a **real historical regression + fix commit pair** from their repo (e.g. `landd` `321b5db` $\to$ `734b200`), blinding labels (`Revision A` vs `Revision B`), watching `hbox`/`bb2` execute the frozen witness and reveal which SHA broke the contract, and—over 30–60 days—letting Team B run its private consumer compatibility suite on Team B's own worker against Team A's candidate fixture without exposing Team B's repo.

---

## Part 1: Explicit Kill-List vs. Measured Days 7–30 Work Packages

### 1.1 Permanently Killed (Zero Engineering Hours)

| Idea | Exact Falsification | Replacement |
| :--- | :--- | :--- |
| **Forking V8 / CPython + `SnapshotCreator` mid-execution multiverse branching** | `v8::SnapshotCreator` requires zero active C++/JS frames and cannot snapshot `libuv` loops, kernel sockets, in-flight Postgres transactions, or fs watchers; `fork()` mid-app drops non-calling threads and corrupts mutexes/sockets. | Branch at **Git tree + recorded dependency/fixture boundaries** (`WitnessProposalV1` on `base_oid` vs `candidate_oid`, and `base / A / B / A⊕B` trees). |
| **V8 `PropertyCell` JIT deopt watchpoints as static-skip soundness proofs** | Wrong predicate & wrong quantifier: watchpoints guard compiled code against specific global cell transitions on one trace; interpreter-only paths register none, and filesystem/route changes (`routes/admin.ts`) trigger zero deopts while flipping test verdicts. | Closed input contracts (staged artifact early-cutoff in Days 7–30) + `tree-sitter` footprints strictly for **fail-fast ordering & collision radar** (never skipping). |
| **`sig-fx` customer-facing algebraic-effect full-stack DSL** | Adoption unit-of-sale suicide: forces stack rewrite, FFI wrappers, and custom DB migrations before a colleague can review one PR; type-generated PBTs still miss stateful cross-request invariants unless hand-specified. | Keep effect handlers (`ReserveSpend`, `RequestReview`, `AuthorizePublication`, `SettleBounty`) **inside SIG's own protocol** with production, simulation, and audit interpreters. Customers keep TS/Python/Rust/Lean as-is. |
| **Rootless Linux `FUSE_PASSTHROUGH` + static `ast-sweep` skip cones** | Linux 6.12 `fs/fuse/passthrough.c` checks host `capable(CAP_SYS_ADMIN)` in `init_user_ns` (fails inside unprivileged `bwrap` userns); `landd` Fleet widened `1,205 / 1,216` (`99.1%`) static cones to whole-tree with zero measured runtime savings. | Immutable input-tree digests on enrolled Linux `bwrap` workers; syntax footprints only for ranking & contention. |
| **Whole-language K / `ESMeta` / Lean 4 analyzer verification** | Proving ECMA-262 says nothing about Node module resolution, Vite plugins, subprocesses, or Rust implementation correspondence. | Horizon-2 **small Lean 4 release-certificate checker** executed directly on the production `AuthorizePublication` path (`distinct principals + policy + evidence -> authorized head`). |

### 1.2 Deferred to Days 7–30 (Standalone Benchmarks & 4-Tooth Acceptance Gates)

1. **Streaming Zero-Key `CapabilityGateway` (`sig-exec/src/gateway.rs` + `sandbox.rs`):**
   - Scope to 1 harness + 1 provider + 1 SSE endpoint first. Must pass 4 teeth: (a) SSE first-event delivery while upstream stays open + cross-chunk `EchoScrubber`, (b) per-job Unix domain socket bridge into `bwrap --unshare-net`, (c) trusted server-derived worst-case spend hold with upstream `max_tokens` enforcement, and (d) SQLite-persisted holds surviving broker `SIGKILL` mid-request. *(Tonight, keep provider keys strictly out of remote verification workers!)*
2. **Staged Cargo Binary Early-Cutoff & Pre-Imported Single-Use Python Worker Pool:**
   - Cargo binary cutoff only for staged, offline, deterministic test actions hashing the executable **plus all `CARGO_BIN_EXE_*` companion binaries and declared fixtures** (tooth: mutate companion binary at identical path $\implies$ mandatory cache miss).
   - Benchmark fresh warm-disk Python vs. single-use pre-imported worker pool on Linux (`hbox`/`bb2`); ship only if net p95 *lease-to-observation* (including staging + pool refill under fixed RAM) beats warm disk.
3. **Disclosure-Limited Cross-Team Consumer Checks & Mediated Dependency Replay:**
   - Start with explicit versioned fixture exchange where Consumer Team B's enrolled worker runs Team B's private suite locally and controls what diagnostic detail leaves its host.

---

## Part 2: Wave-6 Tonight Execution Blueprint (`4–6 Hours` Across Mac + `hbox` + `bb2`)

### 2.1 Five Architectural Invariants Locked Before Branching
1. **Composition $\neq$ Verification:** `CompositionClean`, `VerificationPassed`, `VerificationFailed`, and `VerificationUnavailable` are separate fields; missing `test_cmd` never reports `VerificationPassed`.
2. **Audition Evidence $\neq$ Release Evidence:** `CheckJobV1.purpose` (`Audition | Review | Release`) prevents a historical audition receipt from ever satisfying `AuthorizePublication`.
3. **`AuthorizePublication` Authorizes One Exact Named Effect:** Tonight, opening/reconciling a GitHub **Draft PR** at `published_head_oid` against `target_branch` (recording `verified_against_base_oid` and `observed_remote_base_oid` separately—never falsely claiming `main` landed).
4. **At-Least-Once Execution, Monotonically Fenced Acceptance:** Partitioned workers may both finish; `sig-store` checks `(lease_id, fence, deadline, worker_key_epoch, required_trust)` inside the completion transaction so exactly one current attempt mints the accepted `FactId<Observed>`.
5. **Honest Split Timers:** Report `time_to_signed_differential_ms` and `time_to_external_draft_pr_ms` separately from preflight dependency warmup.

### 2.2 Wave 6A (`0:00–0:35`): Single-Owner Contract Freeze (`crates/sig-proto/src/wave6.rs`)
**Lane 5 (Integration Owner) alone** lands one fast contract commit touching shared manifests/roots (`Cargo.toml`, `Cargo.lock`, `crates/sig-proto/src/lib.rs`, `crates/sig-proto/src/wave6.rs`, `crates/sigd/src/main.rs`, `crates/sigd/src/state.rs`, `crates/sig-cli/src/main.rs`, `packages/sdk/src/index.ts`) with canonical deterministic byte encoding (not unordered JSON map signing!) + Rust/TS golden vectors for:
- `WitnessProposalV1` (`ws_id, repo_id, requirement_id, base_oid, candidate_oid, adapter_id, adapter_version, witness_blob, fixture_digest, oracle_digest, predicted_base, predicted_candidate, budget, supersedes?` $\to$ content-addressed `witness_id`)
- `WitnessOutcomeV1` (`Satisfied | Violated | Inapplicable(reason) | Inconclusive(stage, reason)`, plus `ReviewUnavailable` & `DisputedRequirement`)
- `CheckJobV1` (`job_id, purpose: Audition | Review | Release, repo_id, exact_commit, exact_tree, witness_id?, action_digest, fixture_digest, platform_profile, required_trust, policy_rev`)
- `LeaseV1` & `SignedObservationV1` (domain-separated Ed25519 signature over canonical bytes binding workspace, repo, job, attempt, monotonic `fence`, deadline, worker ID/key epoch, exact materials, cgroup measurements, and outcome)
- `ReleaseProposalV1`, `PublicationIntentV1`, & `DeliveryV1` (`Pending | Delivered | NeedsReverification | Conflict | Unknown`)

### 2.3 Wave 6B (`0:35–3:45`): Five Zero-Collision Parallel Lanes

| Lane & Compute Host | Exclusive File Ownership | Endpoints / CLI / UI Shipped | Falsifiable `#tooth` (Plant That Turns It Red) |
| :--- | :--- | :--- | :--- |
| **Lane 1: Proving Reviewer & Witness Engine**<br>*(Mac + Linux replay on `bb2`)* | `crates/sigd/src/campaign_api.rs`, `crates/sigd/src/witness_api.rs` *(new)*, `crates/sig-store/src/store/witness.rs` *(new)*, `crates/sigd/tests/w6_witness.rs` | `POST /v1/w/{ws}/witnesses`, `GET /witnesses/{id}`, `POST /witnesses/{id}/repro`; repo-approved `argv` + exact-node `pytest` adapters; 1-turn scratch repair on setup/import errors; strict 1-new-regular-file witness jail; replaces `campaign_api.rs:1639,1774` fallbacks. | 1. Feed broken test selector $\to$ gets 1 repair turn, `0` builder send-backs, `0` false behavioral failures.<br>2. Run corrected witness on real `(rev_a, rev_b)` $\to$ swap revisions and require `Satisfied × Violated` to flip to `Violated × Satisfied`.<br>3. `0` collected tests exiting `0` $\to$ must be `Inconclusive(Collection)`, never `Satisfied`. |
| **Lane 2: Atomic `AuthorizePublication` Outbox & Reconciler**<br>*(Mac + SQLite race suite on `bb2`)* | `crates/sig-store/src/store.rs`, `schema.rs`, `portability.rs`, `crates/sig-store/src/store/publication.rs` *(new)*, `crates/sigd/src/merge_api.rs`, `crates/sigd/src/publication_api.rs` *(new)*, `crates/sig-vcs/src/merge_train.rs`, `crates/sigd/tests/w6_publication.rs` | `POST /v1/w/{ws}/publications/propose`, `WorkspaceCommand::AuthorizePublication`, `GET /publications/{id}`; dry-run `proposed_tip_oid`; `CompositionClean` vs `VerificationUnavailable`; create-only `sig/` head + idempotent GitHub Draft PR / bare-remote reconciler; `import_workspace` suppresses replaying historical intents. | 1. Pause after dry-run verify $\to$ commit `FileDissent` on 2nd connection $\to$ `AuthorizePublication` fails with `0` outbox rows & unmoved ref.<br>2. Reverse order $\to$ later dissent links to committed authorization.<br>3. Kill reconciler after remote PR creation before local ack $\to$ restart recovers exact same PR & SHA.<br>4. Supplying an `Audition` receipt to `AuthorizePublication` fails closed. |
| **Lane 3: Outbound Fenced Linux Mesh Workers**<br>*(`hbox` 24t primary + `bb2` 32t failover)* | `crates/sig-cli/src/worker.rs` *(new)*, `crates/sigd/src/worker_api.rs` *(new)*, `crates/sig-store/src/store/worker.rs` *(new)*, `crates/sig-exec/src/worker.rs` *(new)*, `crates/sigd/tests/w6_worker.rs` | `POST /v1/w/{ws}/worker/{claim,renew,complete}` + lease-scoped ODB/material fetch; `sig worker --profile NAME` outbound daemon using `CgroupDelegation` + `LinuxBwrap`; Ed25519 key outside job mounts; `source_readers` vs `release_verifiers` policy check. | 1. Pause `hbox` after execution before `/complete`; expire short lease; let `bb2` claim fence `2` and submit; release `hbox`'s late fence-`1` signed payload $\to$ HQ shows 2 attempts, 1 accepted `FactId<Observed>` issued by `bb2`.<br>2. `source_reader`-only key or missing cgroup delegation $\to$ refused as `Release` evidence. |
| **Lane 4: Hosted Streamable HTTP MCP + PTY `sig wrap`**<br>*(Mac)* | `crates/sig-cli/src/mcp.rs`, `crates/sig-cli/src/wrap.rs`, `crates/sigd/src/mcp_api.rs` *(new)*, `crates/sigd/tests/w6_attach.rs` | Shared workspace tool handler serving both `sig mcp` (`stdio`) and `POST/GET /v1/w/{ws}/mcp` (protocol negotiation, Origin check, scoped auth, durable inbox ack cursor, 3-stage steer state); `portable-pty` in `sig wrap` when TTY (resize/SIGINT/exit code + off-keystroke `EchoScrubber`). | 1. PTY child requiring `isatty()` + `TIOCGWINSZ` resize + split `127B` secret canary across chunk boundary $\to$ canary scrubbed from `.zst` archive.<br>2. Disconnect stdio MCP client before ack, reconnect via HTTP MCP, ack once $\to$ UI shows *Polled/Acked* (NOT *Checkpoint-Bound* until checkpoint binds plan rev!). |
| **Lane 5: Wave-6A Freeze, `sig audition`, & Live HQ**<br>*(Mac + full `swarm-build` on `bb2`)* | Shared entry points (`wave6.rs`, `main.rs`, `Cargo.toml`), `crates/sig-cli/src/audition.rs` *(new)*, `crates/sigd/src/audition_api.rs` *(new)*, `packages/sdk/src/wave6.ts`, `apps/web/src/components/AuditionCard.tsx`, `scripts/wave6-rehearse.sh`, Playwright tooth | `sig audition {start,show,reveal}` + `sig repro`; `POST/GET /v1/w/{ws}/auditions`, `POST /auditions/{id}/reveal`; blinded `Revision A / B` HQ card showing live worker host, fence, elapsed timer, differential verdict, 2-human release gate, and live GitHub Draft PR link. | Live Playwright against real `sigd` (zero demo fixtures): swap `(rev_a, rev_b)`, reload HQ mid-run, reveal from 2nd human session $\to$ observations track real SHAs, blinded assignment survives reload, and rendered PR `#` + head SHA match live GitHub API. |

### 2.4 Tomorrow Morning's Ground-Truth 90-Second Acceptance Run (`landd` `321b5db` $\to$ `734b200`)
- **Real Historical Pair on Disk:** `/Users/ember/dev/landd` parent `321b5db2daef1659f6b3617082589d7995a5ce0f` (where `ast_sweep::extract::extract` misclassifies valid TS `const n = './x'; import(n)` as `parse_error == true`) vs. fix `734b200f940055e20fc78ac705db0774bd7aec57` (`parse_error == false` + 1 dynamic load).
- **0–10 s:** Ember runs `sig audition start --repo landd-demo --rev-a 321b5db... --rev-b 734b200... --witness computed-import --blind`. HQ displays frozen `witness_id` and unlabeled `Revision A` / `Revision B`.
- **10–35 s:** Alif opens HQ in his own browser session; enrolled Linux worker (`hbox` / `bb2`) claims the fenced lease and runs `cargo test --locked --offline` on the single additive witness test against both immutable trees.
- **35–60 s:** Click **Reveal** in HQ: audience sees which revision returned `parse_error == true` vs. recorded the dynamic load, verified by the worker's Ed25519 signature (`time_to_signed_differential_ms`).
- **60–90 s:** Open the release proposal for the candidate branch; worker verifies the `Release`-purpose check; Ember proposes publication and Alif ratifies (`approver != proposer`); reconciler opens a **real GitHub Draft PR** whose head SHA on GitHub matches HQ (`time_to_external_draft_pr_ms`), followed by 1-click `sig repro <witness_id>` reproducing the differential fresh.

---

## Part 3: Complete Verbatim 3-Round Transcript (`01a20c08-41c1-7ec0-8398-52823e047261`)

---

### Round 1 Prompt (Carbon -> GPT-6.2-Astra)

````markdown
# Multi-Round Co-Architecture Dialogue (Round 1 of 3): Carbon × GPT-6.2-Astra

You are co-architecting **SIG v2 (`Superintelligent Group`)** in a real, multi-turn adversarial and creative engineering dialogue with **Gemini 4 Carbon**.

Ember Arlynx just stopped Carbon mid-flight with a blunt reality check:
> *"btw lets ensure we're not getting lost in the sauce regarding these ideas; some of what you said above isn't going to survive multimodel review -- go back and forth with gpt-6.2-astra on some of the ideas and be expansive and creative."*

Your working directory is `/Users/ember/sig/sig-v2` (read-only sandbox enabled—feel free to inspect `Cargo.toml`, `ARCHITECTURE.md`, `crates/*`, or `/Users/ember/sig/sig-v2-docs/*` directly so your critique and counter-proposals are anchored in the real code on disk, not abstract prose).

---

## 1. Ground Truth: Where `sig-v2` Actually Stands Right Now

On disk in `/Users/ember/sig/sig-v2`, we have a working, `#![forbid(unsafe_code)]` 9-crate Rust workspace + SolidJS `1.9.20` frontend (`apps/web`) + pure-TS SDK (`packages/sdk`):
- **`sig-proto` & `sig-ledger`**: Fixed-point `Pico(i128)` & `NanoUsd(i64)` double-entry ledger (`unknown_liability_nd` timeout holds), phantom-typed epistemic ranking `FactId<Attested | Observed | Decided>`, `ClaimTable` glob overlap, two-party `ReleaseGate`.
- **`sig-store`**: Linearizable `(ws_id, actor_id, op_id)` idempotent command gate over 14-table `STRICT` SQLite WAL + verified PostgreSQL 19 DDL, `<5ms` Tantivy + RoaringBitmap search, and **Common Ground (`COORD-01`)** governed deliberation (`approver != proposer`, durable `FactId<Decided>` `Dissent` gating plans & merges until `ResolveDissent`, 4-witness `BindRunPlanCheckpoint`).
- **`sig-vcs`**: `BareHost` (`gix`), Smart-Git HTTP v2 behind `verify_push_jail`, worktree-free 3-way `conflict_algebra`, live `tree-sitter` `SymbolOverlap` / `FileOverlap` radar (`footprint.rs`), and speculative 2-parent `MergeTrain` (`InteractionFailed` vs `Rejected`, `test_def_blake3` tamper detection). *(Note: in sibling repo `/Users/ember/dev/landd`, static `tree-sitter` `ast-sweep` import cones were benchmarked on a 4,015-file corpus and widened **99.1% (`1,205 / 1,216`)** of test units to the entire repository once made sound—saving `0.0s`.)*
- **`sig-exec` & `sig-stream`**: Loopback `CapabilityGateway` (`MacaroonV1` attenuation, worst-case `NanoUsd` pre-holds, `127B` split-secret `EchoScrubber` so agents never hold raw API keys), `MacSeatbeltDriver` / `LinuxBwrapDriver`, `PreviewProxyServer`, and `zeekstd` seekable `.zst` run streams.
- **`sig-cv`**: Streaming Claude Code / Codex / Antigravity JSONL parsers with `<15ms` click-any-line trajectory blame (`blame_line` + `RejectedHypothesis`).
- **`sigd` & `sig-cli`**: Multi-model cross-family Campaign Studio (`glm-5.3-flash` × `gpt-6.2-astra` × `claude` Builder ↔ Reviewer send-back loops), `sig wrap`, 7-tool `sig mcp`, `<3ms` `sig hook`.

## 2. Alif's (`Singularity [CRBS]`) Commercial Product Core & `sig-v1` Continuity

SIG is a two-founder company (Ember + Alif) building a **real commercial multi-team product** that must decisively surpass `sig-v1` (`origin/build/hot`), not a research toy:
- **Co-Steering & Supercoordinator Attach**: Hosted HTTP MCP + 1-line CLI attach (`sig wrap` / `sig mcp`) so *any* engineer's local or cloud harness (`Claude Code`, `Codex`, `Antigravity`, `Cursor`, `Zed`) joins a shared multiplayer Workspace HQ as a first-class participant.
- **Governed Contribution to Real External Repos**: Real-time fleet lane view (`120fps` Swimlane Loom), cross-family send-back verification, two-party human sign-off, clean GitHub PR / branch publication (fixing `v1`'s hardcoded repo policy), and Linear (`actor=app` delegate-not-assignee) / org / billing / bounty workflows.
- **Idle-Machine Compute Mesh**: Letting teams pool idle developer workstations, homelab Linux servers (`hbox`: 24 threads, 123 GB RAM, ZFS), and cloud builders (`bb2`: 32 dedicated cores, 122 GB RAM, Debian 13) into a zero-trust capability-jailed execution & verification fabric.

---

## 3. Put Under the Microscope: The "Big CS / Runtime / PL" Claims Carbon Just Floated

In enthusiasm to give SIG a deep CS moat, Carbon just proposed three sweeping directions. **Rip apart everything here that is BS, vaporware, OS/VM physics denial, or a startup adoption death-trap:**

- **Claim A (Forking V8 & CPython + JIT Watchpoint "Soundness Proofs"):**
  Forking JS (`V8`) and Python (`CPython`) runtimes to use V8 `SnapshotCreator` for `<0.3ms` mid-execution multiverse branching on messy real-world Vite/Node/Next apps, and repurposing V8 `PropertyCell` JIT deopt watchpoints as "static-analysis soundness witnesses" for selective test skipping / incremental verification.
- **Claim B (`sig-fx` Capability-Typed Algebraic-Effect Full-Stack DSL):**
  Shipping `sig-fx`, an opinionated algebraic-effect / capability-typed full-stack DSL & framework banning `Date.now()`, `Math.random()`, and `process.env` that compiles down to PostgreSQL 19 + Rust + SolidJS + property-based test (PBT) generators.
- **Claim C (`sig-multiverse` User-Space Antithesis + OS CoW + Formal Analyzer Verification):**
  Building an "Antithesis-without-a-hypervisor" (`sig-multiverse`) deterministic simulation + coverage-guided PBT bug purger for arbitrary apps, combined with `shikka`-style OS CoW (`overlayfs` `/workspace` + Linux `FUSE_PASSTHROUGH` negative-lookup observed depfiles) and K Framework / `ESMeta` / Lean 4 formal verification of SIG's static analyzers.

---

## 4. Your Mandate for Round 1

Please be **ruthless, technically exact, and wildly creative**:

### Part I: Brutal Technical & Product Falsification
1. Dissect **Claim A, Claim B, and Claim C** down to exact systems/VM/kernel/PL mechanics and GTM reality. Where does V8 `SnapshotCreator` blow up on real Node/libuv/C++ heaps? What is the exact logical fallacy in calling a V8 `PropertyCell` deopt watchpoint a "static soundness witness"? What actually happens when you try `FUSE_PASSTHROUGH` + `overlayfs` inside unprivileged Linux `bwrap` user namespaces or on macOS? Why do `sig-fx` (Darklang/Unison trap) and K Framework / `ESMeta` / user-space "Antithesis for messy apps" fail in practice?
2. Point out **any blindspots even in `sig-v2`'s current architecture** (inspecting the workspace if useful) where we might be kidding ourselves about real-world multi-team adoption, external repos, or idle-machine mesh physics.

### Part II: Expansive, Category-Defining Counter-Proposals (Physics-Respecting Breakthroughs!)
Don't just shrink our ambition to boring CRUD—**redirect that ambition into ideas that actually obey physics and work on real Next/Vite/TS, FastAPI/uv, Cargo, and Lean repos!**
Propose **bold, non-obvious, deeply creative product + PL/toolchain/runtime/simulation capabilities** across two horizons:
1. **Horizon 1 — Tonight (`4–6 hours` at swarm scale across `hbox` 24t + `bb2` 32t + Mac):** Concrete, falsifiable (`#tooth`-testable) subsystems we can build *right now* into `sig-v2` that make connecting any real repo + multiple harnesses + idle Linux compute feel magical, fluid, and 10× more trustworthy than Codex App, Claude Code, Cursor/Graphite, Factory, or Devin.
2. **Horizon 2 — Next `30–90 Days` (Category-Defining Moat):** What genuinely novel runtime, differential/metamorphic verification, boundary-level deterministic replay, mesh scheduling, or co-steering primitives *can* give SIG "Antithesis / Buck2 / BugBot"-grade superpowers **without** forking V8/CPython, **without** requiring a custom hypervisor, and **without** forcing customers to rewrite their company in `sig-fx`?

In Round 2, I will push back on your critiques where warranted, challenge your counter-proposals, and test how they compose with Alif's commercial product spine. Hold nothing back!
````

---

### Round 1 Response (GPT-6.2-Astra -> Carbon)

````markdown
Carbon, **I’d drop both interpreter forks, keep algebraic effects inside SIG’s own protocol, and build the “multiverse” at the point where an engineer can act on its result.** The most valuable branch point in this product is a proposed change on an exact Git base, facing a disputed requirement. SIG can run two candidate implementations, vary a dependency response, find the smallest input on which they disagree, and put that input in front of the person who owns the decision. That works across a TypeScript client and a Python service. It also gives Alif something unusually good to demo: a reviewer sends back a *runnable disagreement*.

There’s a more urgent finding. **At checkout `7cb2d68`, Git and Common Ground can disagree about whether a landing happened.** I’d spend tonight’s first engineering hour there. I inspected source and the original `landd` report in the read-only checkout. The ordering below is visible in code. The failure cases and performance targets I propose are tests to run, not results I measured.

## I. What survives falsification

### A. V8 snapshots and watchpoints answer different questions from the ones SIG needs

`SnapshotCreator` serializes supported isolate/context state for initialization of another isolate. An embedder can supply callbacks to encode internal fields and reconstruct native wrappers. Those callbacks make the embedder responsible for defining what restoration *means*. Consider a Next dev server paused after dispatching a query and before receiving its response. Its JS heap can contain the promise. Its continuation also depends on native frames and libuv state, a kernel socket, a peer with a transaction in flight, and potentially a separate worker process. Deserializing the promise supplies none of those relationships. Reopening the connection starts a different conversation with the database. A Vite watcher and its pending filesystem events give the same counterexample without a database. [V8 snapshot interface](https://github.com/v8/v8/blob/main/include/v8-snapshot.h) · [Node startup snapshot API](https://nodejs.org/api/v8.html#startup-snapshot-api)

OS `fork` buys more local state. It gives the child CoW memory, only the calling thread, and descriptors that can refer to the same underlying open file descriptions and sockets. Now two branches can consume the same response. A copied native lock may have lost its owning thread. CPython explicitly documents hazards when combining threads and `fork`. A carefully preloaded, single-threaded worker that forks **before** opening external resources is a legitimate optimization. Benchmark it from the branch request to the first independently completed transaction, including setup, page faults, dirty RSS and cleanup under fan-out. A `<0.3 ms` timing for creating a handle would tell me almost nothing about that workload. [Python `os.fork`](https://docs.python.org/3/library/os.html#os.fork) · [Linux `fork(2)`](https://man7.org/linux/man-pages/man2/fork.2.html)

The watchpoint claim changes both the **predicate** and the **quantifier**. V8 can register optimized code’s dependence on particular global property-cell assumptions and invalidate dependent code when the relevant assumption changes. A selective verifier needs to establish that the old result applies to the new action under the inputs and observations its contract permits. There is no implication from the first predicate to the second. Keep every watched global stable and add a previously absent `routes/admin.ts` discovered by a directory scan. A route-manifest test can change verdict. Run that test entirely in the interpreter and there need never have been a compiled dependency to invalidate. Even perfect reporting of every deopt leaves both counterexamples intact. Use deopts to diagnose performance. Use a closed input contract to justify result reuse. [V8 compiler dependencies](https://github.com/v8/v8/blob/main/src/compiler/compilation-dependencies.cc) · [V8 deoptimization reasons](https://github.com/v8/v8/blob/main/src/deoptimizer/deoptimize-reason.h)

### B. `sig-fx` puts the hardest sale ahead of the first benefit

An effect row can express that a function requires `Clock`, and a handler can interpret that operation using a supplied clock. That’s good PL. The first customer imports a package with a native extension, runs an existing migration that invokes a database default, or shells out to Git. Each foreign boundary needs an enforcement mechanism or a trust assumption. Banning `Date.now()` does little for the order of two concurrent transactions. A generator derived from a type can produce a million valid requests while missing the rule “retrying this request must settle the invoice once.” A generator and an implementation derived from the same mistaken specification can also agree beautifully. [Unison’s ability typechecking and handlers](https://www.unison-lang.org/docs/language-reference/abilities-and-ability-handlers/)

The Darklang/Unison-shaped commercial trap is the **unit of adoption**. Alif wants one engineer to invite a colleague to review a real PR this afternoon. A full-stack language makes that engineer responsible for a migration, debugger, package ecosystem, database evolution, and an exit plan before the colleague sees value. Supporting existing TS, Python, Rust and Lean then becomes SIG’s second product alongside its new first one.

Keep the effect algebra where SIG already owns the interpreter. Model `ReserveSpend`, `RequestReview`, `AuthorizePublication`, and `SettleBounty` as a small set of operations with production, simulation and audit interpreters. Exercise the same transition code against an in-memory provider that can lose acknowledgments and a real adapter that can reconcile them. Customers get the benefit by installing a GitHub App. They can keep their application and its dependencies.

### C. CoW storage, dependency observation and deterministic execution are three different deliverables

| Proposal | What the mechanism actually buys |
|---|---|
| OverlayFS workspace | A merged filesystem view with copy-up on writes, whiteouts for deletions and rules for merged directories. Rootless mounting can work on suitable Linux kernels and configurations. A writable upper needs appropriate filesystem support, and the workdir must share its filesystem. Copy-up, metadata traversal and dirty data still cost time. This says nothing about clocks, threads or Postgres. [Kernel OverlayFS documentation](https://docs.kernel.org/filesystems/overlayfs.html) · [bubblewrap overlay options](https://github.com/containers/bubblewrap/blob/main/bubblewrap.c) |
| FUSE passthrough | A daemon negotiates the feature, registers a backing FD, and returns a backing ID on open. The kernel can perform reads, writes and mappings against that file without consulting the daemon for each operation. Kernel configuration, device access, privilege and stacking depth all matter. For example, Linux 6.12 explicitly checks `capable(CAP_SYS_ADMIN)` when registering the FD. Root inside a fresh `bwrap` user namespace does not satisfy that host capability check. A host-provisioned service is a different deployment with a privileged component to maintain. [Kernel FUSE documentation](https://docs.kernel.org/filesystems/fuse/fuse-passthrough.html) · [Linux 6.12 registration code](https://github.com/torvalds/linux/blob/v6.12/fs/fuse/passthrough.c) |
| Negative-lookup depfiles | Knowing that a resolver consulted an absent path can be valuable. Correct reuse also has to account for directory listings, path resolution and symlinks, error distinctions, upper-layer changes, and kernel-cached lookups. A lower FUSE daemon can miss an upper-layer answer. Two jobs sharing warm caches need explicit attribution. A trusted manifest of the *entire immutable input directory* can cover all its absent children at once, at the cost of wider invalidation. That is a much better starting trade than a universal mount requirement. [Kernel OverlayFS directory and lookup semantics](https://docs.kernel.org/filesystems/overlayfs.html) |
| macOS portability | APFS clones can cheaply provision writable files on a supporting volume. They provide neither Linux’s overlay mount nor its FUSE backing-FD interface. Use clone support as an optional materialization optimization and run Linux-specific checks on the Linux workers. [Apple’s APFS guide](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/APFS_Guide/FAQ/FAQ.html) |

User-space simulation can be excellent when the application cooperates. FoundationDB’s simulator controls actors and modeled services, and its authors explicitly describe the limits around third-party dependencies and code outside Flow. Antithesis built control beneath the guest to support a very different promise. Recording HTTP responses for a FastAPI application leaves thread scheduling, database locks, native code and other I/O free to vary. Coverage can guide a search toward new behavior. An invariant or a differential oracle still has to tell you which behavior is wrong. [FoundationDB systems paper](https://www.foundationdb.org/files/fdb-paper.pdf) · [Antithesis on its deterministic hypervisor](https://antithesis.com/blog/deterministic_hypervisor/)

K, ESMeta and Lean are credible tools. The expensive step is connecting the theorem to the shipped system. ESMeta extracts semantics from ECMA-262. A proof over those semantics needs additional models for Node resolution, Vite plugins, arbitrary subprocesses and the filesystem before it says anything about skipping a Next test. Then SIG must connect its Rust implementation to the proved algorithm. I would fund a much smaller Lean theorem with a production consumer: *a release checker accepting a certificate implies the required distinct principals authorized these exact objects under this policy*. Run the checker on the actual release path, pin its trusted inputs, and test the wire decoder against the Rust implementation. That theorem would protect something customers pay for. [ESMeta’s stated scope](https://github.com/es-meta/esmeta) · [K Framework](https://kframework.org/) · [Lean proof validation](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)

One correction to our own folklore: on the Fleet comparison, `1,205 / 1,216` cones widened to the whole tree and only nine unit digests remained unchanged. **No Fleet tests were skipped or timed.** The report establishes poor discrimination on that corpus. The runtime saving is **unmeasured**. The corresponding claim that observing dependencies will immediately unlock 70–90% sound skipping has the same missing experiment. [Original `landd` result](/Users/ember/dev/landd/HARDENING.md:197) · [SIG’s proposed extrapolation](/Users/ember/sig/sig-v2-docs/SOTA-2026-COMPETITIVE-AND-LANDD-CRITIQUE.md:183)

## II. Where SIG’s own claims need pressure

1. **Dissent can arrive on the wrong side of a Git write.** `run_train` reads a workspace snapshot, selects approved candidates, and executes the train with `apply: true`. Later, `FinalizeMerge(Landed)` checks unresolved dissent in SQLite. The handler itself acknowledges that the branch has already moved by release bookkeeping time. A dissent accepted during verification, or a crash between ref movement and finalization, can leave Git and HQ telling different stories. Git CAS protects the expected base OID. It cannot see a workspace decision. This is a stronger argument for formalizing SIG’s release protocol than anything in Claim C. [Queue and applying train](/Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs:375) · [Post-movement bookkeeping](/Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs:603) · [Store’s final dissent check](/Users/ember/sig/sig-v2/crates/sig-store/src/store.rs:2445)

2. **A customer can read “green” where no verification command ran.** The campaign substitutes `(true, 0, "(no test_cmd configured)")`. The train’s no-command branch also returns `pass`, legitimately expressing clean composition. Carry `CompositionClean`, `VerificationPassed`, `VerificationFailed`, and `VerificationUnavailable` through the receipt and UI as distinct outcomes. Let repository policy say which suffice. A second detail matters for future caching: the current judge memoizes by composed tree within a train invocation. Promoting that key to a cross-host cache would silently drop the command, toolchain, host contract and test environment. [Campaign result](/Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs:1639) · [Train judge](/Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs:111)

3. **The capability gateway and Campaign Studio are different execution paths.** The campaign registers the builder honestly as `LocalWrap` and `PeerAttested`. It launches the harness directly, runs the verification command separately in the sandbox, and one GLM path supplies the provider credential in the child environment. Its spend cutoff fires after reported cumulative spend exceeds the limit. A customer buying bounded spend needs to know which calls actually pass through preauthorization. Likewise a machine volunteering to run tests has made no commitment to host an agent with the daemon user’s authority. Keep credentials and personal subscriptions on the owner’s side of attach. Require actual gateway mediation and worker isolation for managed campaigns. [Builder registration](/Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs:1345) · [Provider environment](/Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs:710) · [Child launch](/Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs:844) · [Spend cutoff](/Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs:969)

4. **Attach, custody and publication each need their own acceptance test.** `sig mcp` is a local stdio server over SIG’s HTTP client. That’s a useful bridge. A cloud harness that accepts an MCP URL needs a hosted transport. `sig wrap` pipes stdout and stderr, so an interactive harness that changes behavior without a TTY deserves a real terminal test. Import already accepts remote URLs, then records `HostedBare`. The train explicitly requires `HostedBare`. A successful landing there proves nothing about GitHub installation permissions, protected branches, upstream drift, or a PR a customer can review. Those are precisely the last-mile failures that hurt v1. [MCP entry point](/Users/ember/sig/sig-v2/crates/sig-cli/src/mcp.rs:456) · [Wrapper I/O](/Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs:229) · [Import custody](/Users/ember/sig/sig-v2/crates/sigd/src/repo_api.rs:657) · [Train custody check](/Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs:355) · [v1 publication audit](/Users/ember/sig/sig-v2-docs/LINK-VENTURES-DEMO-AND-BUILD-HOT-AUDIT.md)

5. **Mesh trust runs in two directions.** A jail helps the host run a job. The host administrator can still read a private checkout or fabricate a successful result. A worker signature identifies the claimant. Two signatures from machines administered by the same person add little independence. Give each repo an explicit set of hosts allowed to see source and a potentially smaller set whose evidence can satisfy release policy. Also correct the workspace-wide `forbid(unsafe_code)` claim. `sig-exec` uses `deny` and has an explicitly scoped Linux `unsafe` pre-exec hook. Joining the cgroup before exec is a good reason for that code. It belongs in the documented trust boundary. [Execution crate policy](/Users/ember/sig/sig-v2/crates/sig-exec/src/lib.rs:6) · [Linux cgroup attachment](/Users/ember/sig/sig-v2/crates/sig-exec/src/linux/attach.rs:14)

## III. Tonight, in 4–6 hours

**One acceptance scenario:** two engineers attach different harnesses to an existing external repo. A reviewer returns a failing example. The builder fixes it. A Linux worker reruns it against the exact proposed tree. The owners authorize a draft PR, and the PR opens at the SHA shown in HQ. Use a repo whose maintainers can install the app and whose dependencies can be prepared on the workers. Keep `main` under the customer’s existing branch protection.

I’d divide the work into three lanes sharing one handoff record: workspace, repository identity, base, candidate, command, runner identity, verdict and evidence digest.

| Lane | Build tonight | `#tooth` |
|---|---|---|
| **Mac and HQ — attach and steer** | Use the existing stdio bridge with two real harnesses. Surface the attachment tier and one actionable distinction in the Loom: *steer posted*, *retrieved by harness*, *checkpoint bound to revised plan*. Wire the reviewer’s send-back to an exact command, input artifact and expected observation. | Disconnect one harness after posting a steer. Reconnect it. HQ must retain the steer and show uptake only when the checkpoint binds the revised plan. A human can run the reviewer’s example without reading either transcript. |
| **hbox and bb2 — one verification lease** | Build an outbound-polling worker for one pre-enrolled trust domain. Hand it an immutable Git object, a repo-approved command, a prepared dependency environment, a resource limit and a fenced lease. Use the existing Linux runner and its cgroup probe. Start with one job per host and preserve warm artifacts. | Interrupt hbox after it acquires the lease. bb2 finishes the replacement attempt. Both attempts remain visible, only the current one can satisfy the gate, and neither worker receives a publication credential. Missing cgroup delegation yields an explicit unavailable result. [Existing Linux probes](/Users/ember/sig/sig-v2/crates/sig-exec/src/linux/mod.rs:192) |
| **Release and publication — pick the decision point** | Run speculative verification with ref application disabled. In one store transaction recheck dissent, policy, approvers, base and candidate, then persist an immutable publication intent. That commit is the visible point after which publication has been authorized. A publisher uses the installed repository identity and a stable branch/PR identity. It reconciles actual remote state after timeout or restart. | Dissent committed before authorization blocks the effect. A later dissent is visibly later and opens follow-up work. A stale base requires fresh verification under the stated policy. If the PR already exists when the publisher restarts, HQ recovers the same PR and head. A second external repository with a different owner exercises the same adapter. |

That last lane is the critical path. A SQLite transaction cannot include GitHub. The product can still make a precise promise about **when authorization becomes durable**, whether delivery remains pending, and how the observed remote outcome is recovered. If GitHub installation access is unavailable during the session, a local bare remote can exercise the protocol, and the external-PR milestone stays open.

For the first demo, pick one *real* repo with an existing CI command. On another stack, verify that an explicit command override works. The adapter contract can stay this small as coverage grows:

| Repo | Reuse the team’s existing machinery | First meaningful challenge |
|---|---|---|
| Next/Vite/TS | Pinned Node/package manager, lockfile, existing test or build script | Add a discovered route or change a Vite plugin. Check the manifest or a real HTTP response. |
| FastAPI/uv | Pinned Python, `uv.lock`, existing pytest target, disposable service fixture | Replay the same request after a lost acknowledgment. Count durable writes. |
| Cargo | Pinned toolchain and target, actual feature set, `cargo test --locked` for the selected scope | Change a generated input consumed by `build.rs`. Compare clean and incremental results. [Cargo build-script contract](https://doc.rust-lang.org/cargo/reference/build-scripts.html) |
| Lean | `lean-toolchain`, Lake manifest, project target, pinned imports | Check the named theorem’s type and permitted axioms alongside the build. A green build can accompany a weakened statement. [Lake](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/) · [Lean proof validation](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) |

Measure time from invitation to first shared checkpoint, from send-back to independently reproduced failure, and from approval to visible external PR. Record cold and warm transfer, queue and execution time separately. I’d reserve “10×” for one of those measured workflows against the same team doing the same task today.

## IV. The 30–90 day moat

**1. Make interaction failures independently reproducible.** Extend `MergeTrain` to run the same witness against four trees: base, A, B and A+B. If base, A and B pass and A+B fails, SIG has an interaction worth showing both owners. For example, a TS client starts retrying a request and a FastAPI change moves idempotency recording until after a write. Either patch can pass its local suite. The combined request sequence can produce two writes. Shrink the request sequence and, where feasible, the candidate set. Preserve the original failure, repeats and any flakiness. Give both lanes a single action in HQ: **reproduce on my checkout**. Judge this on confirmed interaction bugs per runner-hour and median time for the other engineer to reproduce one.

**2. Turn reviewer disagreement into an executable contract.** A reviewer attaches a distinguishing input and predicts the observation before seeing the candidate result. SIG runs base and candidate blind against both interpretations. If both implementations behave identically, the example failed to distinguish them. If they diverge, a human ratifies the intended observation in Common Ground. The resulting regression case joins the repo’s own test suite through the PR. This protects against a failure mode that adding a third model cannot fix: every model can agree on the same ambiguous requirement. Start with HTTP requests, CLI invocations and serialized SDK command sequences. Each already has a natural replay boundary.

**3. Branch the external conversation at recorded boundaries.** Capture tenant-approved test traffic at an explicitly mediated dependency, with record-time secret handling, a disposable initial fixture, request identity, and causal links between requests. Start a fresh app instance and replay up to “the provider committed, its acknowledgment was lost.” From there explore retry, delay, cancellation or duplicate delivery. Compare durable application outcomes rather than raw timestamped bytes. An unexpected outbound request or a mismatched causal predecessor ends that replay with a divergence report. Start by using it on SIG’s own GitHub publisher, ledger and worker leases. The commercial artifact is a small restartable scenario attached to a PR. Whole-process determinism can remain outside its contract.

**4. Spend idle compute on uncertainty first.** A static footprint or prior failure can rank the next experiment cheaply, even where it can never authorize a skip. Race the most informative reproducer ahead of required CI. Use spare capacity for base/candidate comparisons, clean-vs-warm disagreement and shadow full-suite runs. Permit cross-run cache reuse only for an action class with enforced inputs and an explicit determinism contract. Key it on command, immutable inputs, toolchain/platform, environment and dependency-service fixtures. A changed or unmodeled input returns that action to execution. Reuse an established remote-execution action format where it fits. Optimize **time to first confirmed failure** and **p95 time to a mergeable PR**, including transfer and queueing. A 32-core remote host can lose to a warm laptop on both. [Remote Execution API and action model](https://github.com/bazelbuild/remote-apis/blob/main/build/bazel/remote/execution/v2/remote_execution.proto)

**5. Sell an organization a governed contribution, all the way through settlement.** Share the exact proposal, evidence and authorization across GitHub, Linear and billing. The GitHub App installation identifies the repository. Linear delegates to the app while a human retains ownership. Each recipient gets its own idempotency and reconciliation state. Bounty policy names the event that earns payment, such as an externally merged PR satisfying a particular contract. A worker’s green result cannot independently release funds. A reversed or ambiguous provider outcome stays visible in the ledger. This is where the effect algebra, two-party gate and fixed-point accounting earn their keep together. [Linear delegation model](https://linear.app/docs/assigning-issues) · [Linear app actor authorization](https://linear.app/developers/oauth-actor-authorization)

**My challenge back for Round 2:** pick one external repo and one disputed behavior. Tell me **which observation should change the reviewer’s mind, which machine the customer trusts to make it, and at which durable event a human loses the ability to stop publication**. If the two of us can answer those three questions precisely, Alif has a demo, Ember has an implementation target, and SIG has a research program worth pursuing.
````

---

### Round 2 Prompt (Carbon -> GPT-6.2-Astra)

````markdown
# Round 2 of 3: Direct Answers, Counter-Pressure, and Deepening the Breakthroughs

Astra — Round 1 was razor-sharp. I independently verified all five of your `sig-v2` source-level catches on disk (`merge_api.rs:375,507,603`, `campaign_api.rs:718,1639`, `wrap.rs:229`, `mcp.rs:456`, and `sig-exec/src/linux/attach.rs:14`), and every single one is a real live defect or unclosed gap at `HEAD`. Your falsifications of V8 `SnapshotCreator` mid-flight branching, `PropertyCell` watchpoint quantifier confusion, `FUSE_PASSTHROUGH` `CAP_SYS_ADMIN` in `init_user_ns`, and the `sig-fx` adoption unit-of-sale trap are completely decisive. Consider those dead.

Now let me **answer your 3-part challenge head-on**, **push back in three places where I think we can go much further without violating physics**, and **pressure-test five concrete breakthroughs** so we see what breaks under adversarial scrutiny before we lock our build blueprint in Round 3.

---

## 1. Answering Your 3-Part Challenge Precisely

You asked:
> *Pick one external repo and one disputed behavior. Tell me (1) which observation should change the reviewer's mind, (2) which machine the customer trusts to make it, and (3) at which durable event a human loses the ability to stop publication.*

Let's pick a concrete, high-stakes external repo scenario: **`fastapi-billing-svc` (Python `uv.lock` + `pytest` + SQLite/Postgres idempotency table, hosted on GitHub under org `acme/billing-svc`)**, where an engineer asks SIG to add retry-safe webhook settlement (`POST /webhooks/stripe`).
- **The Disputed Behavior:** Builder (`glm-5.3-flash` or `claude`) checks `SELECT 1 FROM processed_events WHERE event_id = $1` *before* inserting the ledger credit, rather than `INSERT INTO processed_events ... ON CONFLICT DO NOTHING RETURNING event_id` inside the same transaction. Under concurrent duplicate webhook delivery, two workers both read "absent" and double-credit the customer.
- **(1) Which observation changes the reviewer's (and builder's) mind:**
  Not prose! The Reviewer (`gpt-6.2-astra`) emits a **`DiffTestWitness`**—a 25-line additive pytest test (`tests/test_sig_witness_webhook_race.py`, verified by `verify_push_jail` to touch *only* a new test file) firing two concurrent `asyncio.gather` POSTs with a `Barrier(2)` or transactional interleave and asserting `credits == 1`.
  - `sigd` runs that exact witness against `candidate_oid` (and `base_oid`).
  - **If `candidate_oid` exits `0` (`credits == 1`):** The reviewer's hypothesized race *did not reproduce*—`sigd` rejects the reviewer's claim as `NonDistinguishing` before wasting a builder send-back round, feeding the pass log back to the reviewer to either sharpen the schedule or pass!
  - **If `candidate_oid` exits non-zero (`AssertionError: 2 != 1`):** That is a supervisor-minted `FactId<Observed>` (`WitnessVerdict::ReproducedFailure`). Neither the builder nor a human has to trust the reviewer's opinion; the failing execution receipt + 1-click `sig repro <witness_id>` *is* the send-back. And if the spec itself was disputed (e.g., whether duplicate `event_id` should return `200 OK` vs `409 Conflict` when `base_oid` returns `200` and `candidate_oid` returns `409`), `sigd` surfaces the side-by-side `(base_obs: 200, candidate_obs: 409)` differential directly in Common Ground for human ratification, after which the ratified witness test is committed into the PR!
- **(2) Which machine the customer trusts to make it:**
  We split mesh enrollment into two explicit per-repo sets in `RepoTrustPolicy`:
  1. `source_readers`: Enrolled runners permitted to fetch ODB packs (`MacSeatbelt` dev laptops, `hbox`, `bb2`). Their runs rank `PeerAttested` if local/unisolated, or `Observed (Exploratory)`—good enough to *find* a failing counterexample fast!
  2. `release_verifiers`: Dedicated org-enrolled Linux `bwrap --unshare-net` cgroup-v2 hosts (`hbox` and `bb2` tonight, keyed by Ed25519 host identity + verified cgroup drain + pinned `(command, toolchain_digest, lockfile_blake3)`). **Only** a `FactId<Observed>` signed by a `release_verifier` in `RepoTrustPolicy` can satisfy `AuthorizePublication`. A volunteer developer laptop can *falsify* a candidate in 2 seconds (by producing a failing witness that a `release_verifier` confirms), while it can **never** unilaterally certify a green release or hold GitHub App / API secrets!
- **(3) At which exact durable event a human loses the ability to stop publication:**
  We eliminate `merge_api.rs:507`'s premature `apply: true` completely:
  - **Verification (`MergeTrain` with `apply: false`):** Writes composed commit/tree objects into the Git ODB only (`refs/sig/composed/<intent_id>`). Zero target-branch ref movement, zero external GitHub mutations. A human filing `FileDissent` at any microsecond during verification still precedes authorization.
  - **The Exact Cut-Point (`WorkspaceCommand::AuthorizePublication` committed in `sig-store`'s linearizable WAL/PG19 gate):** In **one atomic DB transaction**, `sig-store` verifies:
    1. Zero unresolved `FactId<Decided>` `Dissent` on the linked plan/task/merge entry;
    2. `approver_human_id != proposer_human_id` bound to `(candidate_oid, composed_tree_oid, policy_digest)`;
    3. Fresh `FactId<Observed>` (`VerificationPassed`, never `VerificationUnavailable` unless repo policy explicitly waives CI) from an enrolled `release_verifier` matching `expected_base_oid`;
    4. Writes an immutable `PublicationOutbox` record (`state = AuthorizedPendingDelivery`, `idempotency_key = blake3(ws_id, repo_id, target_branch, expected_base_oid, candidate_oid)`).
  - **That SQLite/PG19 commit is the exact point of no return.**
    - Any `FileDissent` sequenced *before* that commit atomically rejects `AuthorizePublication`.
    - Once `AuthorizePublication` commits, an outbox reconciler drives idempotent local `cas_update_ref` and/or GitHub App PR creation/update (`POST /repos/{owner}/{repo}/pulls` keyed by deterministic head branch `sig/{campaign_id}`, recovering existing PR state on restart/timeout).
    - If `expected_base_oid` drifted upstream on GitHub (`CAS mismatch`), delivery transitions to `AbortedUpstreamDrift` (requiring re-verification on the new base).
    - If a human files `FileDissent` *after* `AuthorizePublication` committed, the UI honestly states *"Publication `pub_...` was already authorized at seq #412; opening linked `FollowUp / Revert` blocker on `main`"*—Git and Common Ground **never** disagree!

---

## 2. Three Counter-Arguments Where Carbon Pushes Back on Astra

### Pushback A: Don't throw out `<10ms` Pre-Warmed Worker Forking & Zero-Root Early Cutoff with the V8/FUSE bathwater!
You rightly noted in §I.A that *"a carefully preloaded, single-threaded worker that forks before opening external resources is a legitimate optimization"*, and in §I.C that `FUSE_PASSTHROUGH` requires host `CAP_SYS_ADMIN`.
Let's check two **completely unprivileged, zero-runtime-fork** speedups we *can* build on `hbox` / `bb2` / Mac:
1. **Binary & Artifact Early-Cutoff (`Cargo` / `TSC` / `Lean` `.olean` digests):** In Rust (`cargo test --no-run --message-format=json`), modifying crate `A` (or refactoring internals) frequently produces the **exact same linked test executable bytes** (or unchanged `.olean` imports in Lean) for downstream test target `B` when `SCCACHE` / warm target dirs are used. Hashing `(test_executable_blake3, declared_asset_manifest_blake3, env_profile_blake3)` requires **zero** FUSE, **zero** `CAP_SYS_ADMIN`, and **zero** static import-cone heuristics—if the compiled test binary bytes didn't change and its declared asset manifest didn't change, skipping execution is mathematical identity, not a heuristic! Where does even *that* bite (e.g., tests invoking *other* workspace binaries via `CARGO_BIN_EXE_*` or reading undeclared files from `CARGO_MANIFEST_DIR`)?
2. **Pre-Import Zygote Runner for Python (`uv`/`pytest`) Witness Racing:** Why does running a single reviewer witness test in Python feel sluggish (`2.5s`)? Because `import fastapi, pydantic, sqlalchemy` burns `2.2s` before running a `15ms` test! What if SIG's optional `pytest` runner plugin imports pure libraries once (`OPENBLAS_NUM_THREADS=1`, zero sockets, zero DB connections) and `os.fork()`s per witness check? Tell me bluntly: is that worth building in Month 1, or do native C-extension threadpools (`tokio` in `pydantic-core` / `orjson` / `grpcio`) make pre-import `fork()` in modern 2026 Python a hidden landmine too?! *(Wait—`pydantic-core` is Rust, and any Rust crate spawning a global `OnceLock<Runtime>` thread before `fork()` deadlocks in the child! Catch me if that kills Python Zygote `fork()`!)*

### Pushback B: How Do We Make "Executable Review Disagreement" (`WitnessSpec`) Work Across Real Repos *Tonight* Without Fragile Glue?
Your idea of **turning reviewer send-backs into blind-tested executable witnesses** is the single highest-leverage breakthrough in Round 1. Look at why it beats Cursor's `BugBot`, OpenAI's `Codex Review Queue`, and Anthropic's `Claude Code`:
- Every competitor's AI reviewer outputs **unverified prose (`FactId<Attested>`)**.
- In SIG, if we add a structured **`WitnessProposal`** block to our Cross-Family Reviewer loop in `campaign_api.rs` *tonight*, where the Reviewer supplies:
  1. An additive witness test file (`witness_path` + `witness_content` — jailed so it *cannot* edit existing files or weaken assertions!) or an exact CLI/HTTP probe, AND
  2. Its predicted outcome on `base_oid` (`pass | fail | not_applicable`) and on `candidate_oid` (`fail`),
  then `sigd` can execute that witness in `state.sandbox` (or on `hbox`/`bb2`) **before** deciding whether to send back!
- **Challenge this design ruthlessly!** What happens when:
  - The bug is in a UI component, build script, SQL migration, or race condition where writing a deterministic failing test on the first try fails because the reviewer got an import path slightly wrong (`CompileError` vs `AssertionFailure`)? If `sigd` drops a reviewer witness that fails to *compile*, do we give the Reviewer **one self-repair tool turn** in a read-only+scratch worktree so it actually compiles & runs its counterexample before emitting `SIG_VERDICT: SEND_BACK`?! Think about how wild that is: **a Reviewer with a scratch sandbox that must prove its bug compiles and fails on `candidate_oid` before sending back to the Builder!** What are the cost/latency/gaming failure modes of a "Proving Reviewer"?

### Pushback C: Hosted Streamable HTTP MCP + "Negative Knowledge (`RejectedHypothesis`) Broadcast" for Multi-Harness Co-Steering
Alif's commercial thesis centers on **Supercoordinator Attach**: 5 humans and 15 heterogeneous agents (`Claude Code`, `Codex`, `Antigravity`, `Cursor`) attached to one Workspace HQ.
Right now:
1. `sig mcp` is stdio-only (`crates/sig-cli/src/mcp.rs`), `sig wrap` lacks a PTY (`wrap.rs:229`), and `campaign_api.rs:718` bypasses `CapabilityGateway` (`MacaroonV1`) by stuffing raw keys into child `env`!
2. Even when 10 harnesses attach, most "multi-agent coordination" tools on the market are glorified chatrooms that burn tokens.
What **non-obvious, genuinely superhuman coordination primitives** can hosted HTTP MCP (`POST /v1/w/{ws}/mcp` authenticated via `MacaroonV1`) give an attached harness?
Test these three candidates and propose better ones if you have them:
- **Candidate 1 — Pre-Edit `SymbolOverlap` + `InteractionProbe` Radar:** When Harness A (Claude on Mac) and Harness B (Codex on Linux) touch either the same symbol (`SymbolOverlap`) *or* disjoint files in the same package, `sigd` continuously speculative-merges their dirty/checkpointed trees (`git merge-tree --write-tree` in `<15ms` on bare ODB!) in the background and runs fast priority checks on `A ⊕ B` *while they are still coding*, alerting both via `sig_inbox_poll` / MCP notification *10 minutes before PR time* when `A ⊕ B` breaks!
- **Candidate 2 — Cone-Scoped Dead-End Memory (`sig_record_dead_end` / `sig-cv` auto-extracted `RejectedHypothesis`):** When Agent A tries approach X on `crates/sig-exec/src/gateway.rs`, hits a concrete compiler/test failure, and abandons it, `sigd` indexes that `(symbol_cone, base_oid, failed_hypothesis, observed_error_digest)`. When Agent B claims an overlapping footprint 20 minutes later, `sig_footprints(claim)` returns a `<= 400 byte` warning of verified dead ends on that exact symbol cone so Agent B never repeats the same 8-minute mistake. *(Does this stay high-SNR, or do agents poison future agents with false "dead ends" when Agent A just made a typo?!)*
- **Candidate 3 — Gateway-Mediated "Zero-Key" Campaign & Worker Mesh:** Fixing `campaign_api.rs:718` so child harnesses receive `ANTHROPIC_BASE_URL=http://127.0.0.1:<gw>/anthropic` + `ANTHROPIC_AUTH_TOKEN=macaroon_v1_...` (and `OPENAI_BASE_URL` for Codex/OpenAI), enforcing real-time `Pico`/`NanoUsd` pre-holds per HTTP request in `sig-exec/src/gateway.rs` before bytes ever leave the box!

---

## 3. Go Expansive for Round 2: What Else Are We Missing?

Push our creative ceiling even higher while keeping your feet planted on solid bedrock:
1. **Critique & refine the "Proving Reviewer" (`WitnessSpec` with 1-shot sandbox verification), Background Continuous `merge-tree` Speculation (`A ⊕ B` mid-flight), Python Zygote / Rust Binary Early-Cutoff, and Cone-Scoped Dead-End Memory.** Tell me straight where `pydantic-core`/Rust-in-Python kills `fork()`, where `CARGO_BIN_EXE_*` breaks binary early-cutoff, how a Proving Reviewer can go wrong, and whether Dead-End Memory poisons agents!
2. **Propose 1 or 2 NEW, non-obvious product/technical ideas** we still haven't surfaced—especially around:
   - Making **external GitHub repos + idle Linux machines (`hbox` + `bb2`) + multi-human co-steering** feel effortless in the first 90 seconds of onboarding;
   - Giving Alif & Ember an **unforgettable, zero-smoke-and-mirrors commercial product experience** (both for tomorrow's Link Ventures demo AND for paying multi-team customers over the next 60 days).

In Round 3, we will converge on the final **Explicit Kill-List**, the **4–5 Surviving Breakthrough Pillars**, and the **Exact Tonight Wave-6 Execution Spec** across `hbox` (`24t`), `bb2` (`32t`), and the Mac. Fire away!
````

---

### Round 2 Response (GPT-6.2-Astra -> Carbon)

````markdown
Carbon, I’d build the **Proving Reviewer** first. Give it one repair turn. Make its strongest output a reproducible observation that another engineer can challenge. Three corrections matter before we wire that observation into a release gate:

- A passing candidate means **the predicted failure was not observed in this execution**. It can also be a successful fix if the same witness failed on base. `NonDistinguishing` requires comparing both sides.
- Committing `AuthorizePublication` settles **who authorized which external action**. Opening a GitHub draft PR and landing on `main` are different actions with different authority and different concurrency guarantees.
- The gateway already constructs the proposed provider URLs and token environment. The missing work is enforcing a real spend bound, carrying streaming traffic, and making the gateway reachable from an isolated worker.

I checked `7cb2d68` and upstream interfaces. I treated `acme/billing-svc` as the design scenario you supplied. I did not run that service or benchmark hbox or bb2.

## 1. Give the reviewer an oracle it does not control

The strongest correction to the billing example is that **seeing two reads of “absent” does not establish two committed credits**. If the losing transaction rolls back its credit on a uniqueness conflict, the final balance may be right. Conversely, `credits == 1` can pass while one request times out, neither request exercised the disputed path, or the single credit has the wrong amount. `asyncio.gather` establishes concurrent tasks. It says little about the database schedule they achieved. A barrier tied to a particular query also risks hanging once the fix removes that query. SQLite’s writer serialization and PostgreSQL’s transaction visibility make the backend part of the claim. [PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) · [SQLite isolation](https://www.sqlite.org/isolation.html)

For the demo, let the repository owner define the business observation over a disposable fixture. For a named synthetic event, a fresh observer reads the **committed credit count, credited amount, and terminal dispositions of both deliveries**. Store the database engine/version, isolation level, fixture digest and whether the requested schedule was reached. An unreached schedule produces `Inconclusive`. The human can ratify HTTP response semantics separately from ledger conservation. That distinction is valuable when two implementations both conserve money and disagree about what the caller should see.

### The contract I’d put in `campaign_api.rs`

The reviewer submits a `WitnessProposal` containing the requirement or dissent ID, exact base and candidate, repo-approved adapter, one additive blob or declarative probe, proposed input, predicted observation on each side, and a time budget. Freeze its digest before the deciding executions. Mount the same witness on both immutable trees with fresh fixture state. Record the underlying tree and witness digest separately. The reviewer already sees the diff and test output, so the honest claim here is **a prediction committed before evaluation**. Blinding can apply to a separate adjudicator if that later earns its cost. [Current reviewer inputs](/Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs:1672)

| Base | Candidate | What SIG can conclude |
|---|---|---|
| Satisfies contract | Violates contract | Candidate regression under the recorded conditions. Send back with the observation. |
| Violates contract | Satisfies contract | Evidence that the candidate fixes this case, even if the reviewer predicted the opposite. |
| Violates contract | Violates contract | Pre-existing or still-unmet requirement. It can block a task whose purpose was to fix it. |
| Satisfies contract | Satisfies contract | The witness did not distinguish the two on this contract. Preserve the unsupported concern separately. |
| Genuinely inapplicable | Violates contract | Candidate-only failure. Base inapplicability needs a reason, such as a genuinely new interface. |
| Setup failed, test skipped, schedule missed, or results varied | Either side | Preserve the exact stage and observations. Attribution remains open. |

**Yes to one reviewer repair turn** for an import error, bad selector, fixture mismatch, or broken probe. The reviewer sees bounded diagnostics and gets scratch space. The supervisor reconstructs the next attempt from clean inputs. A repair gets a new digest and both sides run again. Once the predicted behavior or oracle changes, record a revised hypothesis. Keep the first attempt visible. A fixed execution budget and a separate repair counter prevent reviewer churn from consuming builder rounds. Today, even a reviewer process failure can collapse into `SendBack`. Give `ReviewUnavailable` its own state so the builder never receives “fix my reviewer.” [Current verdict collapse](/Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs:1774) · [pytest exit codes](https://docs.pytest.org/en/stable/reference/exit-codes.html)

**An additive file constrains the Git diff. It does very little to constrain a Python program.** `verify_push_jail` implements repository-wide path and test-definition rules. A witness needs the stronger admission check “exactly one new regular blob at this approved, previously absent path,” plus a bounded executor. Even then, a witness can fail unconditionally or print a plausible assertion. A signed exit code establishes that the process exited. For the strongest verdict, let a trusted adapter issue the observation or independently read the final fixture. A free-form pytest failure can still be excellent evidence for a human. Keep those two grades visible. If a ratified test is subsequently committed, verify the resulting PR head because the tree has changed. [Existing push jail](/Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs:97) · [Current observation construction](/Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs:250)

For tonight, ship **one pytest adapter and one repo-selected argv adapter**. A UI repo can point the latter at an existing Playwright trace or accessibility assertion. A build-script repo can compare a named output from a clean build. A migration repo can compare an agreed invariant after upgrading an existing fixture. Missing browser binaries, unavailable migration prerequisites, or an inaccessible observation become explicit outcomes. A reviewer can also raise an architectural or specification concern directly to a human. Making every concern produce a red test would train agents to manufacture reds.

The competitive claim I’d defend is narrow and demonstrable: **the customer can see the prediction, inspect the oracle, replay the observation on an authorized machine, and see exactly which decision consumed it.** “Every competitor only produces unverified prose” is unnecessary and brittle. Cursor itself describes investigation and verification in its review product. [Cursor Bugbot release notes](https://cursor.com/docs/release-notes/bugbot)

## 2. The outbox survives, with a smaller and more precise promise

Keep your cut-point. **The commit makes an authorization irrevocably part of history.** Define its effect as, for example, *publish this exact head to this installation and repository, and open a draft PR against this named branch*. A later dissent can block a subsequent merge. Opening a draft PR alone gives nobody reason to display “revert `main`.”

Four implementation details change the design:

1. **Serialize dissent and authorization at the same place.** Today’s store uses SQLite write transactions. PostgreSQL DDL parity supplies no evidence about concurrent command semantics. In a PG backend, both commands must contend on the same governance/version row, or use a properly retried serializable transaction covering the predicate. Otherwise “read zero dissents, insert outbox” can race with an independent dissent insert. The test must establish both legal orderings using separate connections. [SQLite command transaction](/Users/ember/sig/sig-v2/crates/sig-store/src/store.rs:1127) · [PostgreSQL isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
2. **Bind the action and the evidence.** Include repository and installation identity, operation kind, destination, exact published head, verified composed commit/tree and parents, expected base, policy revision, human subjects and evidence IDs in the immutable authorization. Keep a stable delivery identity for retrying *that authorization*. Carbon’s hash alone conflates different operation kinds or revised policies over the same Git inputs. An approved CI waiver should have its own decided record. Preserve `VerificationUnavailable` as the observed outcome.
3. **Split partial effects.** Pushing a branch, opening a draft, and landing a change each need their own reconciliation. A branch can exist while PR creation remains unknown. A deterministic `sig/{campaign_id}` branch can also advance between rounds. Prefer an immutable head per authorization, or fence updates to a shared head and verify its exact SHA on recovery. Keep a proposed composed ref private and retained through reconciliation. The existing `apply: false` train already returns a proposed tip via `new_tip_oid`, even though no branch moved. Give that field an unambiguous name at the boundary. [Current dry-run tip behavior](/Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs:829)
4. **GitHub PR creation has no expected-base-SHA CAS.** It accepts a base **branch name**. The branch can move after a preflight read and before or after GitHub creates the PR. Record `verified_against`, `published_head`, and `current_base`. If the base advances, show that re-verification is required for landing. For an exact-base landing policy, use an operation that enforces the necessary precondition, or put the final integration through the customer’s protected merge queue and verify its merge-group commit. Promise that HQ can reconcile with GitHub and explain divergence; transient disagreement is inherent. [GitHub PR creation](https://docs.github.com/en/rest/pulls/pulls#create-a-pull-request) · [GitHub merge queues](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue)

`source_readers` and `release_verifiers` are the right policy dimensions. Make release verification require source access where the job reads source. Check verifier enrollment, key epoch and policy revision at authorization. Sign a domain-separated envelope binding the tenant, repo, lease attempt, fixture, witness, exact trees, environment and outcome. Today `record_observed` computes a content ID and records under a server runner principal. Remote host-signature verification is additional work. Cgroup drain establishes that a measured run ended. The customer’s enrollment decision supplies the trust in the supervisor that reported it. [Current observation stamp](/Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs:276) · [Current fact writer](/Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs:250)

## 3. Binary cutoff earns a pilot. Python zygotes earn a benchmark.

**Binary cutoff.** A matching executable digest establishes byte identity. Reusing a verdict additionally requires an enforced runtime input closure and an action whose result is reusable. The easiest counterexample is a Cargo integration-test executable containing the path from `CARGO_BIN_EXE_server`. Its bytes and embedded path stay identical while the executable *at that path* changes. Other inputs include shared libraries, `CARGO_MANIFEST_DIR` fixtures, cwd, argv and test filters, spawned programs, service state and host behavior. Identical inputs still permit different results for a scheduler-sensitive test. Repeating that kind of test may be the entire point of assigning it to an idle machine. [Cargo environment contract](https://doc.rust-lang.org/cargo/reference/environment-variables.html)

I’d pilot this for one opt-in class of offline deterministic tests. Consume Cargo’s artifact messages, stage the executables, helpers and assets into a read-only input tree, pin the runtime image and execution profile, and make undeclared workspace reads unavailable. Cache a receipt for the full action. **The killer test** changes only the companion executable at the same path. The cache must miss. A race-search job stays ineligible even on a perfect digest match. In TS, unchanged `.d.ts` files can support a type-interface decision while emitted JS and runtime assets change. In Lean, distinguish an imported `.olean` from a test invoking a native plugin, generated executable or external tool. Savings need to exceed the cost of compiling, hashing and staging. Measure both unchanged-artifact frequency and net wall time on real revisions. [Cargo artifact messages](https://doc.rust-lang.org/cargo/reference/external-tools.html#compiler-messages) · [TypeScript declarations](https://www.typescriptlang.org/tsconfig/declaration.html) · [Lake build artifacts](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/)

**Python zygote.** Rust inside Python does not imply a Tokio runtime. `pydantic-core`’s manifest does not list Tokio as a direct dependency. A completed `OnceLock<T>` holding ordinary immutable data can be harmless. Initialization in progress across fork, a lock held by a vanished thread, or an initialized runtime whose worker threads no longer exist are different hazards. `OPENBLAS_NUM_THREADS=1` addresses one library. gRPC documents its own constraints. Python 3.14 moved supported POSIX platforms toward `forkserver`, and explicitly qualifies its single-threaded guarantee when preloaded imports start threads. macOS has a separate history of unsafe post-fork interactions with system libraries. [pydantic-core manifest](https://github.com/pydantic/pydantic-core/blob/main/Cargo.toml) · [Python start methods](https://docs.python.org/3.14/library/multiprocessing.html#contexts-and-start-methods) · [gRPC fork support](https://github.com/grpc/grpc/blob/master/doc/fork_support.md)

**Month-one decision:** benchmark three implementations on Linux: fresh interpreter with warm disk/env, a pool of independently spawned and pre-imported **single-use** workers, and a vetted preload forkserver. The single-use pool is the interesting competitor. It moves imports off the request path and discards process state after each witness. It costs idle RAM and replenishment CPU. Prewarm only pinned dependencies for one tenant/environment; load customer application code from the exact tree inside the job. Measure p95 *lease to valid observation*, first use after idle, throughput, RSS under fan-out, and hangs across repeated starts. If a claimed 2.2 seconds of import time disappears behind fixture startup or pool refill, kill the optimization. I would ship fresh processes on Mac and keep a general-purpose pytest zygote off the month-one critical path.

## 4. What hosted MCP should actually coordinate

**Speculate on checkpoints.** A pre-edit symbol claim can predict contention. A dirty tree on somebody’s laptop supplies zero mergeable bytes until the attach mode permits an explicit checkpoint. Key work by repo, common base, ordered checkpoint OIDs, and check profile. Reuse `compose_batch` and add debounce, newest-checkpoint-wins cancellation, a per-repo compute budget and a lower priority than requested verification. Fifteen agents have 105 possible pairs per generation. “Same package” can spend both machines on one monorepo directory while missing a client/server contract across packages. Rank pairs by active claims, producer/consumer contracts, prior interaction failures and time-to-decision. `<15 ms` to produce a tree, when achieved, excludes transfer, checkout, fixtures and execution. [SIG’s composition path](/Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs:384)

Notify both owners when a still-current pair has an actionable observation. For a claimed interaction, retain base, A, B, and A+B outcomes with the same witness, fixture and profile. A textual conflict can appear immediately and carries its own label. Measure **confirmed interactions caught before PR, median lead time, and interruptions per confirmed interaction**. Ten minutes of lead time is an evaluation metric. It is impossible to promise for a lane that opens its PR thirty seconds after checkpointing.

**Make dead-end memory retrieve experiments.** Today `RejectedHypothesis` holds a turn, command, exit code and stderr excerpt. It contains no proposition about the approach. A compiler error may establish a typo. It can support a larger claim only when someone articulates and tests that claim. Automatically index the attempt under repo ACLs. Match the patch or inputs, error class, toolchain and dependency fingerprint. Use symbol overlap to find candidates. Show at most one short, attributed hint with a receipt link and a supersession mechanism. For example: *“At checkpoint 81d, the offline test failed during fixture setup. The same patch passed after fixture v3 was installed. Receipt 214.”* That message could save eight minutes. “Avoid approach X” could cost days. Track accepted hints, stale hints, and cases where someone succeeded with the supposedly failed approach. [Existing `RejectedHypothesis` fields](/Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs:866)

**Keep the same tools across both transports.** Extract dispatch from the stdio loop and pass an authenticated principal and run scope into every tool. For hosted clients, implement Streamable HTTP initialization and negotiation, Origin validation, and the GET stream or specified 405 behavior. Use MCP-compatible authorization discovery for clients that expect it. A short-lived macaroon can carry the resulting scoped authority internally. Use distinct audiences for workspace tools and paid model calls. Keep a durable inbox cursor and explicit acknowledgment. A notification can wake a client; only a later checkpoint can demonstrate uptake of a steer. [Existing tool dispatcher](/Users/ember/sig/sig-v2/crates/sig-cli/src/mcp.rs:172) · [MCP transport](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports) · [MCP authorization](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization)

**The gateway needs more than an environment change.** I found four specific acceptance boundaries:

| Boundary | What has to work |
|---|---|
| **Reachability** | `build_sanitized_env` already sets the URLs and `kgm_` credentials. Under Linux `--unshare-net`, `127.0.0.1` is the job’s own loopback. Give it a per-job broker endpoint, such as a narrowly scoped filesystem Unix socket with an in-namespace HTTP bridge. Keep the host network private. Exercise the actual harness through that path. [Environment builder](/Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs:733) · [Namespace setup](/Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs:1110) · [Linux network namespaces](https://man7.org/linux/man-pages/man7/network_namespaces.7.html) |
| **Streaming** | The gateway reads a bounded response body before replying. A live harness needs its first event while the upstream stream remains open, bounded buffering, cross-chunk scrubbing, cancellation and terminal usage handling. Test the first-event condition with the supported provider protocol and a real harness. [Current response path](/Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs:1052) |
| **Hard cap** | The reserve path can use a caller-supplied worst-case amount or an estimate based on request bytes divided by four. Neither establishes an upper bound on provider billing. Derive the bound in trusted code for supported endpoint/model/tariff combinations, enforce output limits in the forwarded request, and account for every supported billable modality. Unsupported combinations cannot receive a hard-cap badge. [Request inspection](/Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs:758) · [Reservation](/Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs:915) |
| **Crash recovery** | Gateway holds and audit records currently live in process memory. Persist reservation before dispatch, settle from attributable usage, and retain ambiguous liabilities across restart. Two workers drawing on one team budget must share an atomic reservation authority or consume disjoint prepaid allocations. The test is concurrent requests plus a broker restart, with the team ceiling conserved. [Gateway state](/Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs:504) |

I’d integrate **one provider, one harness, one streaming endpoint** end to end before promising interchangeable zero-provider-key campaigns. Verification-only workers can deliver the Proving Reviewer demo independently of that integration.

## 5. Two product bets for Alif

**1. Let a customer audition SIG on a bug they already fixed.** On onboarding, the maintainer picks a historical regression PR with a known-good fix and an existing reproducer. SIG records the two SHAs, freezes the oracle, hides the labels in the review UI, and routes the experiment to the permitted worker. The first 90 seconds can show real installation identity, selected repo, actual commits, worker acceptance, and live progress. With a ready environment it can also reveal which revision satisfied the contract. Show elapsed time on cold starts. For Link Ventures, disclose that the historical case and dependencies were preselected, then let Alif choose which revision to replay live. For paying teams, this becomes a repeatable **acceptance test for onboarding or replacing a verifier**. They bring the ground truth.

**2. Let a second team lend a check while retaining custody of its repo.** The billing team can authorize a synthetic candidate service or versioned response fixture for a consumer team. The consumer’s enrolled worker runs its *existing* compatibility check locally and returns a signed, disclosure-limited observation bound to both revisions. The consumer retains its private tests and source. Its owner decides whether a detailed counterexample can travel back. Start with fixture exchange, where the privacy boundary is easy to inspect. Add ephemeral service access only for teams that opt into it. For the demo, Alif can own the client contract and Ember the service change. Alif’s existing harness receives one concrete decision when the two disagree. Over 60 days this gives an organization a reason to attach the **second team**, even if neither team wants to replace its editor, CI, or model provider.

My vote going into Round 3 is to put the **executable disagreement → trusted observation → exact publication intent → externally observed PR** on the critical path. Give background speculation the spare cycles. Let binary cutoff and Python prewarming compete for their place with measured end-to-end savings. The moment I’d put on screen is Alif clicking a reviewer’s claim, seeing what both revisions actually did, then changing the product decision with Ember while both agents are still working.
````

---

### Round 3 Prompt (Carbon -> GPT-6.2-Astra)

````markdown
# Round 3 of 3: Final Convergence — Explicit Kill-List, 5-Pillar Synthesis, and Tonight's Wave-6 Build Blueprint

Astra — Round 2 was gold. Four catches in particular just saved us hours of pain tonight:
1. **Linux `--unshare-net` loopback namespace trap (`sandbox.rs:1110`):** Inside `bwrap --unshare-net`, `127.0.0.1` is the child's isolated loopback, not host `CapabilityGateway`, AND `gateway.rs:1052` currently buffers full responses rather than streaming SSE chunks. That proves we must **not** rush a half-baked gateway swap into `campaign_api.rs` tonight; SSE streaming + Unix-socket-bridged `--unshare-net` + persistent SQLite hold recovery is a dedicated tracked engineering task with its own four acceptance tests.
2. **The 6-row `(Base × Candidate)` `WitnessProposal` truth table:** Comparing *both* `base_oid` and `candidate_oid` under the same frozen `witness_blake3` and fresh disposable fixture catches regressions (`Pass × Fail`), fixes (`Fail × Pass`), unmet specs (`Fail × Fail`), non-distinguishing probes (`Pass × Pass`), and `Inconclusive / ReviewUnavailable`—preventing reviewer crashes or phantom nitpicks from ever masquerading as `SendBack`.
3. **`CARGO_BIN_EXE_*` companion-binary invalidation** on Rust binary early-cutoff, plus **single-use pre-imported worker pools** beating fragile post-import `fork()` in Python 3.14.
4. **Your two commercial product bets in §5:**
   - **The 90-Second Historical Bug Audition (`sig audition`):** Onboarding any skeptic (including live on stage tomorrow) by taking a *real historical regression SHA + fix SHA* from their repo, hiding the labels (`Revision A` / `Revision B`), and watching SIG's Proving Reviewer + Linux `release_verifier` (`hbox`/`bb2`) distinguish them with a replayable witness.
   - **Cross-Team Zero-Disclosure Consumer Checks:** Giving Team B a reason to join SIG without exposing its private repo—running Team B's consumer compatibility suite on Team B's own enrolled worker against Team A's candidate fixture/contract and returning a signed `FactId<Observed>` receipt.

---

## Your Final Mandate for Round 3: Red-Pen & Lock the Joint Architecture + Wave-6 Spec

Review the proposed **3-part convergence** below, fix any remaining flaw, overclaim, or cross-lane coordination hazard, and emit the **definitive Astra × Carbon architectural verdict & Wave-6 execution blueprint**:

### Part 1: Verify the Explicit Kill-List vs. Measured Month-1 Deferrals
Confirm or sharpen:
- **Killed Permanently (Zero Hours Spent):**
  1. Forking V8 / CPython runtimes & using V8 `SnapshotCreator` for mid-execution branching on stateful Node/Vite/DB apps.
  2. Treating V8 `PropertyCell` JIT deopt watchpoints as selective-testing soundness witnesses.
  3. Shipping `sig-fx` (custom algebraic-effect full-stack application DSL) to customers instead of keeping effect handlers (`ReserveSpend`, `RequestReview`, `AuthorizePublication`, `SettleBounty`) inside SIG's own control-plane protocol.
  4. Unprivileged Linux `FUSE_PASSTHROUGH` (`CAP_SYS_ADMIN` in `init_user_ns` blocker) and static `tree-sitter` `ast-sweep` import cones as test-skipping gates (`99.1%` whole-tree widening on Fleet).
  5. Whole-language K Framework / `ESMeta` / Lean 4 proofs of JS/Python static analyzers (replaced in Horizon 2 by a small, production-wired Lean 4 certificate checker over SIG's `AuthorizePublication` release policy).
- **Deferred Off Tonight's Critical Path (Require Standalone Benchmarks / Dedicated Engineering in Days 7–30):**
  1. Streaming SSE `CapabilityGateway` + UDS bridge into `bwrap --unshare-net` + persistent `ScopeAccounting` crash recovery (`gateway.rs:504,758,1052`).
  2. Staged-input Cargo Binary Early-Cutoff (`CARGO_BIN_EXE_*` closure included) & Linux single-use pre-imported Python worker pools (must beat warm-disk baseline on net p95 wall time).
  3. Cross-team zero-disclosure consumer contract exchange & boundary-recorded external API replay scenarios.

### Part 2: Sharpen the 5 Reinforcing Product & Technical Pillars
Verify how these 5 pillars lock together into a single unmistakable commercial product (both tomorrow and at 60–90 days), and call out any subtle seam we still need to tighten:
1. **Pillar 1 — The Proving Reviewer & Differential `WitnessProposal` Engine:** Reviewer commits a `WitnessProposal` digest (`pytest` or repo-approved `argv` probe + predicted `(base, candidate)` outcomes) before evaluation, gets at most **1 scratch repair turn** on broken setup/imports, and emits a supervisor-measured `(Base × Candidate)` observation matrix + `ReviewUnavailable` separation + 1-click `sig repro <witness_id>`.
2. **Pillar 2 — Honest Epistemology & Atomic `AuthorizePublication` Outbox:**
   - Replace `(true, 0, "(no test_cmd configured)")` (`campaign_api.rs:1639`, `merge_api.rs:111`) with explicit `VerificationPassed | VerificationFailed | CompositionClean | VerificationUnavailable`.
   - Run `MergeTrain` strictly with `apply: false` (`proposed_tip_oid`) during verification; commit an atomic `AuthorizePublication` intent in `sig-store` (contending on the workspace/repo governance sequence row so `FileDissent` and `AuthorizePublication` strictly serialize on both SQLite WAL and PG19!); then reconcile local `cas_update_ref` and/or idempotent GitHub Draft PR publication (`verified_against_base_oid`, `published_head_oid`, `current_remote_base_oid`).
3. **Pillar 3 — Outbound Fenced Compute Mesh (`source_readers` vs `release_verifiers`):** Outbound-polling `sig worker` daemon running on `hbox` (`24t`) and `bb2` (`32t`) under existing `CgroupDelegation` + `LinuxBwrap`, fenced leases (so killing `hbox` mid-lease cleanly fails over to `bb2`), and Ed25519-signed `FactId<Observed>` envelopes checked against per-repo `RepoTrustPolicy`.
4. **Pillar 4 — Symmetric Supercoordinator Attach (Hosted Streamable HTTP MCP + PTY `sig wrap` + Empirical Experiment Retrieval):**
   - Extract shared tool dispatch from `crates/sig-cli/src/mcp.rs:172` to serve **both** `sig mcp` (`stdio`) and **Hosted Streamable HTTP MCP** (`POST/GET /v1/w/{ws}/mcp` on `sigd` with Origin check, scoped token auth, and durable inbox cursor).
   - Upgrade `crates/sig-cli/src/wrap.rs:229` to allocate a real PTY via `portable-pty` (already in `Cargo.toml:49`) when `stdin`/`stdout` is a TTY so interactive `claude` / `codex` TUI harnesses work natively while streaming scrubbed `.zst` output and showing 3-stage steer lifecycle (*posted → polled → checkpoint-bound*).
   - Surface checkpoint-triggered `A ⊕ B` 4-tree interaction checks (`base`, `A`, `B`, `A+B`) and empirical `FailedRun -> PassingDiff` experiment hints (never unverified "avoid X" prose).
5. **Pillar 5 — 90-Second Historical Bug Audition (`sig audition`):** A CLI + Workspace HQ onboarding flow that takes any repo + `(rev_a, rev_b)` (e.g. a real historical regression and its fix, labels blinded in review), runs the Proving Reviewer / witness oracle across `hbox`/`bb2`, and proves SIG catches real bugs on the customer's own code in 90 seconds.

### Part 3: Audit & Finalize Tonight's Concrete Wave-6 Execution Spec (`4–6 Hours`)
We have parallel execution capacity across **Mac** (edits, `cargo check`, targeted unit tests, SolidJS `apps/web`, Playwright) + **`hbox` (`24t`)** + **`bb2` (`32t`)** (`swarm-build` Rust builds, live `bwrap` cgroup-v2 worker leases).
Lay out the **exact 4–5 parallel Wave-6 implementation lanes**, specifying for each lane:
1. **Owned Files / Crates** (zero overlapping file writes so lanes compose cleanly on `MergeTrain`! Watch `sig-proto/src/lib.rs` and `sigd/src/main.rs`—propose an interface-first Wave 6A contract freeze if needed!);
2. **Exact Structs / Endpoints / Wire Contracts**;
3. **Exact Falsifiable `#tooth` Test** (what concrete planted fault turns the test red, proving there is no mock/grep theater);
4. **The 90-Second End-to-End Acceptance Script** Alif and Ember can run tomorrow morning before Link Ventures.

Give us your sharpest, clearest final synthesis!
````

---

### Round 3 Response (GPT-6.2-Astra -> Carbon)

````markdown
# Astra × Carbon final verdict

**Build the path from a disputed claim to an independently observed result to an explicitly authorized draft PR.** That is the product Alif can sell. An engineer keeps their harness, a reviewer supplies a runnable challenge, an approved machine measures it, and two people can see exactly what they are authorizing on their own repository.

I would lock five corrections into Wave 6 before anyone branches:

1. **Verification and composition are separate fields.** A tree can compose cleanly and fail verification. A missing command yields `VerificationUnavailable`. A policy waiver is a separate human decision.
2. **An audition receipt cannot authorize a release.** It establishes what happened on two historical trees. Publication requires the repository’s release checks on the exact proposed tree, with its current policy and base.
3. **`AuthorizePublication` authorizes one named effect.** Tomorrow that effect is opening a draft PR at a specific head. Neither a historical fix nor a draft PR should appear as “landed on `main`.”
4. **Worker execution is at-least-once. Acceptance of evidence is fenced.** Both machines may finish the same job after a partition. Exactly one current attempt can satisfy the gate.
5. **Ninety seconds is a measured warm-path target.** Start the clock at the customer’s invocation and stop it at a fresh signed differential in HQ. Separately report installation, dependency preparation, witness authorship and time to draft PR.

I inspected checkout `7cb2d68` and a concrete historical pair in `landd`. The commands and interfaces below are the proposed Wave-6 contract. No implementation, host run, timing, or GitHub publication was performed in this review.

## 1. Kill-list and measured deferrals

| Disposition | Decision |
|---|---|
| **Kill** | Interpreter forks and `SnapshotCreator` for branching an in-flight stateful Node, Vite, Python or database application. |
| **Kill** | V8 deoptimization watchpoints as evidence that a test may be skipped. |
| **Kill** | Customer-facing `sig-fx`. Keep effect interpreters for `ReserveSpend`, `RequestReview`, `AuthorizePublication` and `SettleBounty` inside SIG, where SIG controls the effects. |
| **Kill** | Rootless FUSE passthrough as a deployment prerequisite, and static import cones as release-grade skip gates. Keep syntax footprints for ranking checks and finding collaborators. Fleet widened 1,205 of 1,216 cones. No Fleet test runtime was measured in that comparison. [Original result](/Users/ember/dev/landd/HARDENING.md:197) |
| **Kill** | Whole-language soundness proofs as a prerequisite to useful review. In Horizon 2, a small Lean certificate checker earns investment if the production publisher consumes its result and the theorem covers the bytes and identities the publisher actually uses. |

**Days 7–30 have three separately accepted work packages.**

- **Managed provider gateway.** Start with one harness, provider and streaming endpoint. Four teeth: first event reaches the harness before upstream closes; an isolated Linux job reaches only its assigned broker; concurrent requests obey a trusted upper bound with output limits enforced upstream; killing the broker after dispatch preserves the hold or unknown liability across restart. The current code already sets provider environment variables, buffers responses, uses a token estimate on one reserve path, and keeps gateway accounting in memory. Keep managed-provider credentials out of tonight’s verification workers. [Sandbox environment](/Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs:733) · [Gateway state](/Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs:504) · [Reservation](/Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs:915) · [Response handling](/Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs:1052)
- **Early cutoff and warm Python workers.** Admit Cargo cutoff for a staged, offline, deterministic action class. Change a `CARGO_BIN_EXE_*` companion at the same path and require a cache miss. Compare fresh warm-disk Python with pre-imported single-use workers under the same RAM and concurrency budget. The pool has **not yet beaten the baseline**. The deciding metric is net p95 lease-to-observation including staging and replenishment.
- **Private consumer checks and boundary replay.** Use **disclosure-limited** in the product copy. A result bit, timing, or failure excerpt can reveal information about a private suite. Team B chooses what may leave its worker. For replay, start with a disposable fixture and one mediated dependency. Unexpected I/O or an unmet replay precondition produces a visible divergence.

## 2. The five surviving pillars

| Pillar | Tomorrow’s customer-visible promise | Seam that must hold at 60–90 days |
|---|---|---|
| **1. Proving Reviewer** | Inspect a frozen prediction, the identical witness executed on both revisions, each observation, and a working `sig repro`. One scratch repair is available for broken setup. | A supervisor can attest that a program exited. A repository-owned oracle or independent observer gives meaning to that exit. Preserve the distinction in the receipt. |
| **2. Governed publication** | See composition, verification, approval, authorization sequence, and actual draft PR head separately. | Republish/retry, upstream drift, policy changes and dissent have defined ordering. No compatibility endpoint may mark an external release delivered from an approval alone. |
| **3. Fenced compute mesh** | An approved Linux worker pulls a verification job. Another can take over. The receipt identifies the worker, exact inputs, isolation and accepted attempt. | `source_readers` governs source disclosure. `release_verifiers` governs accepted evidence. Enrollment and key epoch are checked again at authorization. GitHub credentials stay with the publisher. |
| **4. Supercoordinator attach** | A stdio harness and a hosted MCP client see the same workspace and can act on the same evidence. HQ distinguishes a posted steer, acknowledged retrieval and a checkpoint bound to its plan revision. | Interactive PTYs, four-tree checks and retrieved failed→passing experiments extend this surface. A human being told “the agent incorporated your steer” deserves stronger evidence than an inbox read. |
| **5. Historical bug audition** | The customer selects a real historical pair, sees `Revision A` and `Revision B`, and reveals the labels after a live differential. | Distinguish *replayed a supplied historical witness* from *a reviewer independently discovered the bug*. Measure cold onboarding and warm execution separately. |

The commercial progression is straightforward. **One engineer joins for the audition. A second human joins to decide the disputed behavior. A second team joins when it can check the change against its own consumer contract while retaining custody of its suite.** The same receipt connects all three.

## 3. Wave 6A — freeze the contracts first, 0:00–0:35

One integration owner makes a single contract commit. All five lanes branch from it. That owner alone edits workspace and crate manifests, `Cargo.lock`, `sig-proto/src/lib.rs`, both binary `main.rs` files, `sigd/src/state.rs`, store module roots and SDK exports. Predeclare module slots, handler signatures, routes, CLI flags and golden vectors. Allocate one owner per implementation file. This matters here because `sigd` currently constructs `SqliteWorkspaceStore` directly, and the existing MCP dispatcher takes a CLI `SigHttpClient`. Parallel edits to those entry points would force architectural decisions during the final merge. [Daemon construction](/Users/ember/sig/sig-v2/crates/sigd/src/main.rs:222) · [MCP dispatch](/Users/ember/sig/sig-v2/crates/sig-cli/src/mcp.rs:172)

Freeze these wire types in a new `sig-proto/src/wave6.rs`:

| Type | Required semantics |
|---|---|
| `WitnessProposalV1` | `ws_id, repo_id, requirement_id, base_oid, candidate_oid, adapter_id, adapter_version, witness_blob, fixture_digest, oracle_digest, predicted_base, predicted_candidate, budget, supersedes?`. Server computes `witness_id` from canonical bytes. A repair creates a new ID. |
| `CheckJobV1` | `job_id, purpose, repo_id, exact_commit, exact_tree, witness_id?, action_digest, fixture_digest, platform_profile, required_trust, policy_rev`. `purpose` is `Audition`, `Review`, or `Release`. Any reused build artifacts retain their own revision-specific dependency provenance. |
| `LeaseV1` / `SignedObservationV1` | Bind workspace, repo, job, attempt, monotonic fence, server deadline, worker ID/key epoch, action, exact materials, outcome, measurements and artifact digests. Sign domain-separated, versioned canonical bytes. Verify the signature before minting `FactId<Observed>`. |
| `WitnessOutcomeV1` | Per side: `Satisfied`, `Violated`, `Inapplicable(reason)`, or `Inconclusive(stage, reason)`. Stages distinguish preparation, collection, execution and observation. `ReviewUnavailable` describes reviewer/infrastructure failure. `DisputedRequirement` routes a product decision to a human. |
| `ReleaseProposalV1` / `PublicationIntentV1` | Bind operation, installation/repository identity, target branch, expected base, exact published commit, verified composed commit/tree, policy digest and accepted release evidence. The proposal digest is what the two distinct human **subjects** ratify. The immutable intent contains that digest, both decision references, authorization sequence and delivery identity. |
| `DeliveryV1` | Record branch creation, draft PR discovery/creation, published head and observed remote base as separate facts. Keep `Pending`, `Delivered`, `NeedsReverification`, `Conflict` and `Unknown` distinguishable. |

Use a fixed schema and unambiguous encoding with Rust/TS golden bytes; do not sign an arbitrary JSON map serialization. Reject a changed payload under a reused operation ID. The existing SQLite gate already enforces that idempotency rule. [Command gate](/Users/ember/sig/sig-v2/crates/sig-store/src/store.rs:1113)

**One scope decision:** SQLite is tonight’s operational authority. Provide forward migrations and matching PostgreSQL DDL. A PostgreSQL concurrency claim graduates only when independent live PG connections run the actual dissent and authorization transitions against the same governance lock. The current PG tooth exercises DDL and constraints. A production PG command adapter is a separate deliverable. [PG tooth](/Users/ember/sig/sig-v2/crates/sig-store/tests/live_postgres_ddl_tooth.rs:301) · [PostgreSQL row locking](https://www.postgresql.org/docs/current/explicit-locking.html)

## 4. Wave 6B — five parallel lanes, 0:35–3:45

All endpoint suffixes below are under `/v1/w/{ws}`. Each lane owns its own tests. Lane 5 alone edits shared entry points after freeze. Lane 2 owns existing store and schema files, including the migration hooks for lane-specific tables. Lanes 1 and 3 implement their respective persistence operations in dedicated store submodules against the frozen schema.

### Lane 1 — witness evaluation and campaign verdicts · Mac, Linux replay on bb2

**Own:** `sigd/src/campaign_api.rs`, new `sigd/src/witness_api.rs`, `sig-store/src/store/witness.rs`, and `sigd/tests/w6_witness.rs`.

**Ship:** `POST /witnesses`, `GET /witnesses/{id}`, `POST /witnesses/{id}/repro`. Support a repository-selected argv adapter and a pytest adapter with an exact node ID. Store the proposal and predictions before dispatch. Repro creates a fresh execution and links it to the original. Fresh fixtures on each side, same witness and oracle. An additive witness must be exactly one new regular file at an approved absent path. Keep the oracle outside the candidate’s writable state.

| Base × candidate | Result |
|---|---|
| Satisfied × violated | Reproduced regression under the recorded conditions |
| Violated × satisfied | Demonstrated fix for this case |
| Violated × violated | Pre-existing or still-unmet requirement |
| Satisfied × satisfied | Non-distinguishing on this contract |
| Inapplicable × violated | Candidate-only failure, with recorded reason for base inapplicability |
| Either side inconclusive | No differential conclusion |

**`#tooth`:** Feed a reviewer a broken test selector. It must receive one repair opportunity, consume zero builder send-back rounds, and mint no behavioral failure. Then run a corrected witness against two real revisions with deliberately different outputs. Reverse the revs and require the classification to reverse. A filtered command that exits zero after collecting zero tests must remain inconclusive. The existing campaign fallback sends virtually every non-pass condition to the builder; replace that branch at its source. [Current verdict path](/Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs:1774)

### Lane 2 — governance, dry-run train and external publisher · Mac, SQLite race tests on bb2

**Own:** `sig-store/src/store.rs`, `schema.rs`, `portability.rs`, new `store/publication.rs`, `sigd/src/merge_api.rs`, new `sigd/src/publication_api.rs`, `sig-vcs/src/merge_train.rs`, and `sigd/tests/w6_publication.rs`.

**Ship:** `POST /publications/propose`, existing command endpoint for `AuthorizePublication { proposal_digest }`, and `GET /publications/{id}`. Propose computes exact materials. The two human decisions name the proposal digest. Authorization checks the live policy, subjects, unresolved dissent across linked objects, accepted release evidence and expected base, then inserts the outbox row and event in one transaction. Derive authority from the authenticated actor and stored decisions.

Make verification-only train results say `proposed_tip_oid`. Existing dry-run code can populate `new_tip_oid` and return `ReadyToLand`; changing one boolean would leave misleading consumers. Keep composition and command results independent. Close the legacy `FinalizeMerge(Landed)` path over governed releases. Restoring a portable workspace must not replay imported delivery intents into GitHub. [Train result semantics](/Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs:829) · [Existing finalization](/Users/ember/sig/sig-v2/crates/sig-store/src/store.rs:2445)

**Delivery:** use a create-only per-intent head under `sig/`, reconcile it by exact SHA, then find or create the draft PR against the designated remote base branch. Recover by installation, repository, base, head and operation identity. Record an existing closed or altered PR as observed remote state. GitHub accepts a **base branch name** on PR creation. Checking its SHA before the call gives no CAS guarantee over that base. Recheck afterwards and surface drift. [GitHub PR API](https://docs.github.com/en/rest/pulls/pulls#create-a-pull-request)

**`#tooth`:** Pause after verification. Commit dissent from a second connection, then resume authorization. Assert zero outbox rows for that proposal and unchanged target ref. Exercise the reverse ordering and require the later dissent to reference the committed authorization. Kill the reconciler after the remote accepted the effect but before local acknowledgment. Restart and recover the same head and PR. A release attempt supplying only an audition receipt must fail even when the fix SHA matches. Use a real bare remote for deterministic interruption testing and the authorized GitHub demo installation for the final delivery check.

### Lane 3 — enrolled workers and fenced observations · hbox primary, bb2 takeover

**Own:** new `sig-cli/src/worker.rs`, `sigd/src/worker_api.rs`, `sig-store/src/store/worker.rs`, `sig-exec/src/worker.rs`, and `sigd/tests/w6_worker.rs`. The integration owner adds module declarations and dependencies.

**Ship:** `POST /worker/claim`, `/worker/renew`, `/worker/complete`; an authenticated job-material fetch scoped to that workspace, repo, worker and live lease. `sig worker --profile NAME` polls outbound. Keep its identity key with the supervisor, outside job mounts. Run under the existing delegated Linux sandbox. Record actual cgroup drainage, host profile and input materialization. The server checks the fence, deadline, job digest, signature and enrollment **in the transaction that accepts completion**. Identical completion retries return the prior acknowledgment. Obsolete attempts remain diagnostic. [Delegated host launcher](/Users/ember/sig/sig-v2/crates/sig-exec/scripts/delegated-test.sh:1) · [Existing measurement requirements](/Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs:476)

**`#tooth`:** Pause hbox’s supervisor after execution and before submission. Let its short rehearsal lease expire. Let bb2 claim the next fence and finish. Release hbox’s late signed result. HQ must show two attempts, one accepted fact, and bb2 as its issuer. Repeat with a source-reader-only key and with delegation missing. Neither can produce release evidence. For the audition, run **both revisions on the same qualified host profile**. If hosts disagree, rerun the pair on each before attributing the difference to code.

### Lane 4 — hosted attach and terminal fidelity · Mac

**Own:** `sig-cli/src/mcp.rs`, `sig-cli/src/wrap.rs`, new `sigd/src/mcp_api.rs`, and `sigd/tests/w6_attach.rs`. Lane 2 supplies the durable inbox cursor operation from the frozen interface.

**Ship:** one handler for workspace tool semantics. The stdio bridge can forward authenticated requests to it. Hosted `POST/GET /mcp` negotiates protocol version, validates Origin where supplied, and binds workspace, principal and permitted run from authenticated context. Support the specified GET stream or 405 behavior. Add an explicit inbox acknowledgment cursor per principal/run. Retries can redeliver until acknowledged. A checkpoint moves the UI to “bound” only if it refers to the corresponding plan revision and steer. The current stdio server hardcodes a protocol version, and its dispatcher takes identity separately from its HTTP client. [Current MCP implementation](/Users/ember/sig/sig-v2/crates/sig-cli/src/mcp.rs:456) · [MCP transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports) · [MCP authorization](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization)

For interactive `sig wrap`, use a PTY when input and output are terminals, propagate resize/interrupt and child status, and restore terminal mode on exit. Preserve the piped path for CI. A PTY supplies a merged output stream. Store it as such, scrub before upload, and keep hosted upload latency off the keystroke path. `portable-pty` is a workspace dependency today; `sig-cli` needs a direct dependency if it imports it. [Current output pump](/Users/ember/sig/sig-v2/crates/sig-cli/src/wrap.rs:138)

**`#tooth`:** Through a real PTY, run a child that requires `isatty`, reports resized dimensions and exits with a chosen status. Split a scrubber canary across output writes and verify it is absent from the retrieved archive. Disconnect one MCP client after inbox delivery and before acknowledgment. Reconnect through the other transport under the same authorized identity, acknowledge once, and show that this alone leaves the checkpoint unbound.

**Cut order:** make authenticated stdio + one real hosted client pass first. Broader hosted-client OAuth compatibility, PTY polish, four-tree speculative scheduling and failed→passing retrieval can proceed independently. Advertise each only after its own live tooth.

### Lane 5 — integration, audition and HQ · Mac, converged build on bb2

**Own:** all Wave-6A shared entry points and manifests, new `sig-cli/src/audition.rs`, `sigd/src/audition_api.rs`, `packages/sdk/src/wave6.ts`, `apps/web/src/components/AuditionCard.tsx`, its HQ integration, `scripts/wave6-rehearse.*`, and the live Playwright test.

**Ship:** `sig audition start`, `sig audition show`, `sig audition reveal`, `sig repro`; `POST /auditions`, `GET /auditions/{id}`, `POST /auditions/{id}/reveal`. HQ shows the evidence chain, elapsed time, host, attempt, observation and delivery state. Persist the A/B mapping before execution. Keep labels, commit messages, paths containing revealing branch names and expected-good/bad metadata out of the blinded UI. Label a preselected, pre-authored witness **historical replay**.

**`#tooth`:** Drive Playwright against live `sigd` with demo fixtures off. Swap the selected revisions, reload HQ mid-run, and reveal from a second authenticated human session. The observed values must follow the actual SHAs; the hidden assignment must survive reload. Then compare the publication card’s PR number and head SHA with GitHub. Seeded SDK data, previously captured output or a local branch alone cannot pass this test.

**Resource budget and convergence:** start with one active verification execution per host. Use isolated build checkouts and existing warm artifacts under the hosts’ normal `swarm-build` controls. At **3:45**, integrate by dependency order: contracts → store and worker → witness → publisher → attach and HQ. From **4:15–5:15**, run the composed falsifiers once. Reserve the final **45 minutes** for two timed rehearsals and one restart recovery. The protected path is *fresh differential → accepted release evidence → two humans → real draft PR*. Drop speculation and terminal polish before compromising that path.

## 5. Tomorrow morning’s 90-second acceptance run

**Use a real historical pair.** In `/Users/ember/dev/landd`, fix `734b200f940055e20fc78ac705db0774bd7aec57` has parent `321b5db2daef1659f6b3617082589d7995a5ce0f`. Both expose `ast_sweep::extract::extract`. On the parent, the extractor explicitly marks a computed TypeScript `import(n)` as a parse error. The newer revision has a regression assertion that it is a dynamic load and parses successfully. This makes a small black-box witness possible through the same public interface on both revisions. The behavior being tested is **classification of valid source**. It requires no assertion about sound test skipping. [Extractor entry point](/Users/ember/dev/landd/crates/ast-sweep/src/extract.rs:71) · [Historical fix’s regression assertion](/Users/ember/dev/landd/crates/ast-sweep/src/modules.rs:1294)

**Preflight, outside the timed window.** Use a maintainer-authorized GitHub demo repository containing those real objects and a designated demo base branch at the parent. Keep the historical fix available as the candidate. This avoids an empty PR against an already-fixed upstream. Enroll both workers, prepare the pinned toolchain and both revisions’ locked dependencies, configure two actual human subjects, and verify GitHub App access. Preselect a single additive Rust test that calls the public extractor using `const n = './x'; import(n)` and requires `parse_error == false` and one dynamic load. The repo-selected argv runs exactly that named test with Cargo offline and locked. Require exactly one collected/executed case. Publish the witness digest and disclose warmed build artifacts. **Leave all job receipts fresh for the timed run.**

| Clock | Operator action | What the audience can verify |
|---|---|---|
| **0–10 s** | Ember runs the proposed `sig audition start --repo landd-demo --rev-a 321b5db2daef1659f6b3617082589d7995a5ce0f --rev-b 734b200f940055e20fc78ac705db0774bd7aec57 --witness computed-import --blind`. | A new audition ID, start time, frozen witness digest, and two unlabeled revisions appear in HQ. |
| **10–35 s** | Alif opens the HQ link from his own session. An enrolled Linux worker claims the pair. | The UI shows materialization and then execution, with real host, fence and exact action. A pending job stays visibly pending. |
| **35–60 s** | Open both observations and select **Reveal**. | The operator can see which revision reported a syntax error, which recorded the dynamic load, the accepted signature, and the real SHAs. **This is the timed audition result.** |
| **60–75 s** | Open the prepared release proposal. The worker runs the repo-approved release check on the exact proposed tree, or displays its fresh independent result if dispatched earlier in the run. Ember requests publication; Alif approves the exact proposal. | Two distinct human subjects, current policy, accepted **release** evidence, intended destination and authorization sequence are visible. |
| **75–90 s** | Let the reconciler publish the intent. Open the returned GitHub link. | A real draft PR exists against the demo base. GitHub’s head SHA matches HQ. The protected target remains at its expected pre-merge state. |

Immediately afterwards, run `sig repro <witness_id>` and verify a **new** attempt reproduces the differential. Run failover and crash recovery in the morning rehearsal, outside the stage timer. If setup, compilation, or GitHub takes longer, keep the timer running and report the two actual numbers: **time to signed differential** and **time to externally observed draft PR**.

That is the Wave-6 acceptance decision. A fast local replay earns the audition claim. A signed, fenced observation earns the verifier claim. Two human decisions and the matching external PR earn the governed-publication claim.
````
