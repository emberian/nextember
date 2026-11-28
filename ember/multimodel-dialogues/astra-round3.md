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