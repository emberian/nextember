# Fable Deep Architectural & Adversarial Audit — Lap 2: Review Epistemology, External Forges, Custody/Sandbox Security & Whole-Repo Contraction

You are auditing the unified `sig-v2` post-Meadows codebase in `/Users/ember/sig/v2-pool/slot-3` (branch `audit/fable-post-meadows-unified`, which combines `main @ 7cab6a9` + `B1–B6` + `M1–M3`).

Read the **actual primary source files** directly using `Read`, `Grep`, and `Glob` — never guess from filenames or module comments. Cite exact `path:line` numbers for every finding.

## Context & Engineering Philosophy
- We are building `sig-v2` with an `seL4` reality-contact bar: zero security theater, zero silent fallbacks, zero Goodhart reductionism, and deliberate contraction against multi-wave swarm bloat (`SlopCodeBench` `5.0×` cyclomatic erosion law).
- Core context:
  - Recent primary literature proved that plausible PR prose + commit messages + comments trick LLM security reviewers (`Claude Code` 17/17, `CodeRabbit` 15/16) into approving `97%` of real CVE reintroductions unless metadata & new comments are stripped (`Debiased-2` -> `100%` detection), while `86.3%` of real code review is non-defect architectural/maintainability judgment (`Bacchelli & Bird`) and adding an explicit `EscalateConflict` escape hatch cuts production-code spec gaming `54% -> 9%` (`ImpossibleBench`).
  - Meanwhile we just built external forge bridges (`GithubMirror` RS256 App JWT outbox, Linear `AgentSessionEvent` + GraphQL writeback, cloud sandbox dispatch, Stripe HMAC billing), live HTTP/WS HMR previews, `UnifiedBroker` + UDS `keygate`, directional `Escalate`/`Downshift` handoffs + ATMS assumption invalidation, and multi-modal review/audition records.

## Primary Modules in Your Cone (Inspect Directly in `/Users/ember/sig/v2-pool/slot-3`)
1. **Review Firewall, Multi-Modal Disagreement, Proof Kernels & Empirical Stigmergy (`M1` + `B3` + `B5` + `W6`)**:
   - `crates/sig-analyze/src/{debiased_diff,erosion,semantic_cone,sql_privilege_pass}.rs`
   - `crates/sigd/src/{review_firewall_api,multiverse_witness_api,veteran_api,prove_api}.rs`
   - `crates/sig-ledger/src/{formal_proofs,release,tranche}.rs`
   - `crates/sig-cv/src/{veteran,assumptions,obs_mask,distill,time_travel}.rs`
2. **External Forges, Outbox, Cloud Dispatch, Billing, Keygate, Previews & Mesh Custody (`B4` + `B6`)**:
   - `crates/sigd/src/{outbox,forge_webhooks,merge_api,cloud_dispatch,stripe_billing,preview_api,publish_keygate_api,mesh_analyze_api,state}.rs`
   - `crates/sig-exec/src/{gateway,preview,sandbox,trace_ir}.rs`
   - `crates/sig-vcs/src/{jail,merge_train,conflict_algebra}.rs`
3. **Store, Schema, Authz & Whole-Repo Footprint (`sig-store`, `sig-pg`, `packages/sdk`)**:
   - `crates/sig-store/src/{store,frustum,portability,schema,readiness}.rs`
   - `crates/sig-pg/src/{lib,decider,postgres}.rs`
   - `packages/sdk/src/demo-engine.ts`

## Specific Questions to Answer With `file:line` Precision

1. **Epistemic Soundness & Wiring of `M1`, `B3`, `B5` (`debiased_diff`, `erosion`, `multiverse_witness`, `veteran`)**:
   - Does `debiased_diff.rs` accurately strip newly added/modified comments across Rust/TS/Py/Go/SQL *without* corrupting string literals (`"http://..."`, `"/* not a comment */"`), Rust attributes (`#[...]`), or line numbering? And is `debiased_diff` / `review_firewall_api.rs` actually wired into `campaign_api.rs`, `programs_api.rs` (`builder-reviewer-loop.ts`), or `MergeTrainSurface.tsx`, or sitting as an isolated HTTP endpoint?
   - Check `multiverse_witness_api.rs`: did `B5` still leave non-Owner arbitrary `command_argv` / raw shell `witness_cmd` execution (`evaluate_witness_handler`, `run_audition_handler`), missing memory limits, or intact `.git` gitfiles open?
   - Check `veteran.rs`, `assumptions.rs`, and `obs_mask.rs`: are there subtle bugs in `Escalate` (`Traj-drop`) vs `Downshift` handoffs, prefix-cache invariance, or ATMS assumption invalidation?

2. **Remaining Live Security, Custody & Protocol Bugs Across `B4`, `B6`, `sig-store` & `sigd`**:
   - Check the newly written `outbox.rs` (RS256 JWT, `nullifier_key` overwrite, `UncertainReconcileRequired` wedging), `forge_webhooks.rs` (`5,316` LOC! Linear `<5s`/`<10s` `AgentSessionEvent`, `stop` kill propagation, HTML-comment steer stripping, rate-limit `Retry-After`), `cloud_dispatch.rs` (`WorkspaceSpendHoldGuard` lifetime, SSRF checks), and `stripe_billing.rs` (HMAC, idempotency, cap interaction).
   - Check `preview_api.rs` + `preview.rs` (WS HMR frame bounds, SSRF/port confusion, cookie/token isolation without separate `*.sigpreview.run` domain), `gateway.rs` + `publish_keygate_api.rs` (`UnifiedBroker` double-charging or leak on stream drop, UDS permissions), and `mesh_analyze_api.rs` (replay attacks on signed poll, race conditions on lease expiry).
   - Check `store.rs` authz gaps flagged by both our earlier rake and Vesper's failure matrix:
     - **`M18`**: `UpdateTaskState` allowing any `Member`/`AgentOffice` to mark another principal's task `Done` (`store.rs` task assignee/supervisor check).
     - **`M19`**: `UpdateRunProgress` allowing cross-principal spoofing while blocking `Owner` from reporting spend (`store.rs` `producer_id || supervisor || Owner`).
     - **`AppState::sandbox_denied_reads()` (`state.rs`) & `MacSeatbeltDriver` (`sig-exec/src/sandbox.rs`)**: Can sandboxed local processes still read `<data_dir>/worktrees/`, `search/`, or `$HOME/.ssh`/`.claude`?
     - **`merge_api.rs`**: Does `cas_update_ref` still mutate Git refs before SQLite `tx.commit()` without a write-ahead recovery record, and does `conflict_algebra.rs` still choke on files legitimately containing `=======` (e.g. Markdown headers)?

3. **Whole-Repo Anti-Slop, Monolith Carving & `v1 -> v2` Production Durability**:
   - Measure and critique the biggest monoliths and split-brain twins (`store.rs` 7.3k LOC vs unwired `sig-pg` 4.3k LOC, `forge_webhooks.rs` 5.3k LOC, `demo-engine.ts` 4.3k LOC client-side mock vs real `sigd`, `prove_api.rs` vs `formal_proofs.rs`).
   - Give a ruthless, concrete **Contraction & Structural Unification Plan** (what to delete, merge, or split so net LOC drops while capability rises) plus the **true remaining production gaps** (OAuth/Passkey human identity, Postgres multi-tenancy, separate preview origin).

Structure your report with:
- **Part 1: Concrete Security, Custody, Protocol & Logic Bugs Found in Primary Code (Ranked P0 -> P2, `file:line` + exact fix)**
- **Part 2: Unwired Organs & Epistemic Seams (Where new `M1`/`B3`/`B4`/`B5`/`B6` bricks aren't yet connected end-to-end)**
- **Part 3: Ruthless Anti-Slop Contraction & Long-Horizon Architecture Roadmap**
