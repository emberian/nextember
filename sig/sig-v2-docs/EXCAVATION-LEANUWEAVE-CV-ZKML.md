# Source-Code Scout 2 Report: `leanuweave`, `obend`, `degg-research` / `breadstuffs` / `zkml-research`, & `cv` / `pug`

Every finding below is verified directly from `.rs`, `.lean`, `.c`, and `.py` source files (never `.md` lore).

---

## 1. `/Users/ember/dev/leanuweave` (`uwueave` v0.1.0, Unlicense)

### A. How the Compiled Lean Decision Kernel (`RuntimeInit`) Links Into Rust
- **Surgical 6-Module Link Closure (`Uwueave/RuntimeInit.lean`, `rust/build.rs`, `rust/shim.c`, `rust/src/ffi.rs`)**:
  - `Uwueave/RuntimeInit.lean` (20 lines, intentionally zero data/declarations) imports **only 6 runtime decision kernels**:
    1. `Uwueave.Exec` (move-tree replay + scoped `Grant`/revocation gate)
    2. `Uwueave.SeqKernel` (RGA text CRDT linearization with `blake3` sibling tie-break)
    3. `Uwueave.EraKernel` (Dougal PaPoC'26 Epoch-Resolved Arbitration for duelling admins)
    4. `Uwueave.Preo.ArtifactJournalKernel` (Preo artifact-v2 journal admission)
    5. `Uwueave.RuntimeAuthV4Kernel` (canonical UWV4 auth frame decode + kind-3 → kind-4 admission projection)
    6. `Uwueave.RuntimeAuthV4AdmissionTraceKernel` (semantic admission-trace v2 checker)
  - `rust/build.rs` runs `lake build`, queries `lake setup-file Uwueave/RuntimeInit.lean` (`importArts` JSON) to obtain the **exact transitive object closure** (excluding specification/synthesis proof modules), builds `+Mod:c.o`, snapshots every `.o` with `O_NOFOLLOW` `(dev, ino)` TOCTOU verification before and after `cc::Build`, packs `rust/shim.c` + those exact objects into `libuwueave_kernel.a` (verified via `llvm-ar t`), and links `leanshared` with `-Wl,-rpath`.
  - **Rust Crate Hygiene (`rust/Cargo.toml`, `rust/src/lib.rs`)**: `#![deny(unsafe_code)]` crate-wide except `#[allow(unsafe_code)] mod ffi;`. Its **only external Rust dependency is `blake3 = "1"`**!
  - **Exact C-ABI (`shim.c` ↔ `ffi.rs`)**: `std::sync::Once` guards `shim_uweave_init()` (`lean_initialize_runtime_module()` + `initialize_Uwueave_RuntimeInit(1, lean_io_mk_world())` + `lean_io_mark_end_initialization()`, making subsequent pure Lean kernel calls thread-safe across OS threads). Exposes 9 functions:
    - `shim_uweave_encode_request` → `uwueave_encode_request` (Lean itself encodes canonical FORMAT-v3 bytes from `#[repr(C)] ReplayOpInput` [40B] and `ReplayGrantInput` [24B]; Rust never hand-rolls header bytes)
    - `shim_uweave_replay` → `uwueave_replay_kernel`
    - `shim_uweave_request_canonical` → `uwueave_request_canonical`
    - `shim_uweave_seq` → `uwueave_seq_kernel`
    - `shim_uweave_era` → `uwueave_era_resolve`
    - `shim_uweave_preo_artifact_v2_validate_one`
    - `shim_uweave_runtime_auth_v4_decode_canonical`
    - `shim_uweave_runtime_auth_v4_project_admission`
    - `shim_uweave_runtime_auth_v4_check_admission_trace`

### B. Exact APIs Exposed Today (Rust Runtime vs Lean Synthesis/Metatheory)
1. **Pure-Rust Causal Join-Semilattice DAG (`rust/src/causal.rs` — ZERO Lean FFI calls!)**:
   - `CausalWeave<T>`: content-addressed causal DAG where `NodeId = [u8; 32] = blake3("uwueave.causal.v1" || len(parents) || sorted_parents || contents)` and `rank = 1 + max(parent.rank)`.
   - `insert(parents, contents) -> Result<NodeId, InsertError::MissingParent(NodeId)>`: enforces `Grounded` by construction (`Uwueave/Acyclicity.lean`: `grounded_iconfluent`, `grounded_acyclic` — acyclicity is *not* `IConfluent` in general, `acyclicity_not_iconfluent`, so grounding makes ungrounded edges unrepresentable).
   - `merge(&mut self, other: &Self) -> Result<(), MergeError>`: set union by `NodeId`, refusing wholesale on `MergeError::NotCausallyClosed { node, missing_parent }` or `MergeError::IdCollision(NodeId)` without mutating `self`.
2. **Full Live-Object Document Weave (`rust/src/weave.rs`, `movelog.rs`, `era.rs`, `seq.rs`, `examples/two_phones.rs`)**:
   - `Weave<T>` combines **6 coordination-free (`IConfluent`) lanes** + **1 explicit `Seam`**:
     - `dag: CausalWeave<T>` (`add_node`)
     - `text: BTreeMap<NodeId, SeqCrdt>` (`insert_text`, `delete_text`, `read_text` via `uwueave_seq_kernel`)
     - `tree: MoveLog` (`move_node`, `grant`, `revoke`, `replay_traced` → `TracedReplay { parents, decisions }`, `replay_certified` → `CertifiedReplay`, `IncrementalCheckpointPreflight` — cycle-skipping Lamport-ordered tree reparenting + in-kernel `Grant` scope check: `OpDecision::{Applied, SkippedCycle, SkippedInvalid, SkippedUnauthorised}`)
     - `group: EraGroup` (`record_membership`, `record_cut(epoch, eid)`, `resolution` → `EraResolution { roles, trace }`, `gate` → `GateOutcome::{Admitted, QueuedForEpoch, RefusedRole}` implementing `EraRole::{Outsider < Reader < Writer < Admin}` with deterministic arbiter epoch cuts resolving concurrent admin mutual-demotion)
     - `flags: BTreeMap<UserId, ActivationFlag>` (LWW `(ts, active)`) & `bookmarks: BTreeMap<UserId, BTreeSet<NodeId>>` (`pointsAtExisting_iconfluent`)
     - `spend: BTreeMap<UserId, u64>` + `seam: Seam { pin: Option<NodeId>, allocation: BTreeMap<UserId, u64> }`: **escrowed local spending** (`spend(user, delta)` checks `spent + delta <= seam.allocated(user)` locally with zero network wait — `Segmented.budget_segmented` — while `Weave::merge` **refuses** with `WeaveMergeError::SeamDisagreement { mine, theirs }` unless both replicas agree on `Seam`, and `apply_seam_change(&SeamChange::{SetPin, Reallocate})` advances the seam under `SeamError::{UnknownNode, BudgetChanged, AllocationBelowSpend}`).
   - **Authenticated Fail-Closed Runtime & Persistence (`rust/src/auth_runtime.rs`, `persistence/*`, `auth_verifier.rs`)**:
     - `PinnedAdmissionContext`, `AdmissionContextProvider`, `StableIdResolver`, `MoveAuthority`, `GrantHolderBindings`, `AuthenticatedReplaySession`, canonical artifact-v2 journal & UWV4 admission trace verification.
3. **`IConfluent` vs `Clashes`, Minimum-Seam Synthesis, & 5-Currency Pareto Schedule Selection (`Uwueave/*.lean` — Lean compile-time / Preoscript DSL, NOT FFI-exported to Rust yet)**:
   - **Classifier (`Confluence.lean`, `Spec.lean`)**: `IConfluent I := ∀ x y, I x → I y → I (x ⊔ y)`, `escalation_witness` (`¬ IConfluent I ↔ ∃ x y, I x ∧ I y ∧ ¬ I (x ⊔ y)`), `Verdict.free` vs `Verdict.clash x y hx hy hbad`, product combinators (`prodFree`, `prodClashLeft`, `keyedFree`, `keyedClash`, `Verdict.cross`), and `SegVerdict` (`SegmentedIConfluent σ I`).
   - **Minimum-Seam Synthesis (`SeamColoring.lean`, `ClashGraph.lean`, `MinimalSummary.lean`, `Cost.lean`)**:
     - `Clashes I x y := I x ∧ I y ∧ ¬ I (x ⊔ y)` (`clashesB` decidable Bool edge test; `iconfluent_iff_no_clash_edge`).
     - **Exact Graph-Coloring Reduction (`segmented_iff_properColoring`)**: `SegmentedIConfluent σ I ↔ (ProperColoring V σ I ∧ SeamStableOn I σ)`!
     - `greedySeamFor` (`greedySeamFor_properColoring`) + §7 exact minimum-width finite-palette seam synthesis; `ClashGraph.singleton_clashes_iff` embeds any `FiniteSimpleGraph` as an independent-set clash graph (with machine-checked $C_5$ chromatic gap + leave-one-out clique lower bound).
     - `MinimalSummary.lean`: `CtxEquiv f x y ↔ ∀ z, f (x ⊔ z) = f (y ⊔ z)` (Myhill-Nerode quotient on join-semilattices, `FiniteSummaryCodec`, `ShippingContextCompiler`, `Preo.ContextQueryCompiler`).
     - `Cost.lean`: `coordination_lower_bound : SegmentedIConfluent σ I → ClashBlocks I step s bs → bs.length ≤ crossings σ step s bs.flatten` (universal seam-independent coordination lower bound).
   - **5-Currency Pareto Schedule Selection (`Scheduling.lean`, `ScheduleSynthesis.lean`, `Preo/Planning.lean`)**:
     - `Currency`: `.peerBarrier | .arbiterCut | .networkRound | .userPrompt | .rollback`.
     - `Demand` (7 load-bearing axes: `currency`, `participants`, `scope`, `epoch`, `evidence`, `round`, `barrier`), `Compatible`, `Obligation`, `Schedule`, `Plan`.
     - `Fits plan limits` (5-coordinate dominance), `searchCatalog` → `SearchResult.{found, refused}`, and `selectLeast (policy : OrderPolicy) limits catalog` → `LeastResult.{found bound member least, refused exhaustive}` (plus `Preo.Planning.generatedPlans` bounded $2^n$ action-universe synthesizer).

### C. Can `uwueave` Drop Directly Into `sig-v2` Today?
- **YES — cleanly, in two tiers**:
  1. **Immediate Zero-Toolchain Pure Rust (macOS / Linux / Windows / WASM)**: `CausalWeave<T>` + `Seam` (`SetPin` / `Reallocate` escrow) has **zero FFI calls** and depends solely on `blake3`. It drops into any `sig-v2` crate or browser WASM client today.
  2. **Full `Weave<T>` + `MoveLog` + `SeqCrdt` + `EraGroup` + `auth_runtime` on Server/Desktop (`aarch64-apple-darwin`, `x86_64-unknown-linux-gnu`)**: Drops directly into `sig-v2` daemon/pod hosts today (linking `libuwueave_kernel.a` + `libleanshared`).
  - **Exact Wiring Tasks for `sig-v2`**:
    - `rust/build.rs:guard_native_build()` explicitly restricts `SUPPORTED_TARGETS` to `aarch64-apple-darwin` and `x86_64-unknown-linux-gnu` (panics on Windows/WASM). For Windows/WASM clients, either cross-compile Lean's emitted C for the 6 tiny kernels or port the ~150 lines of `Exec`/`SeqKernel`/`EraKernel` to a pure-Rust mirror tested differentially against `uwueave_replay_kernel`.
    - `Weave<T>` uses unauthenticated `UserId = u64` in memory (`weave.rs` doc); bind `RequestVerifier` in `auth_verifier.rs` (currently keyed-BLAKE3 MAC seam) to Ed25519 (`obend-primitives` or `ed25519-dalek`) + `auth_runtime.rs`.

---

## 2. `/Users/ember/dev/obend`: Native Production Rust vs Pure Lean Spec/Proof (and Why `obend` As a Whole Isn't Turnkey)

### A. What Runs Natively at Production Speed in `obend` Today (`#![forbid(unsafe_code)]`, ZERO Lean Dependency!)
Seven standalone pure-Rust crates in `obend/crates/` compile in seconds with **zero Lean toolchain, zero `unsafe`, and zero external bloat** — ready to vendor directly into `sig-v2`:
1. **`crates/obend-primitives` (`no_std`, 0 external deps)**: FIPS 180-4 SHA-256/384/512, HMAC, HKDF, strict RFC 8032 Ed25519 verification (rejects non-canonical `S >= L` & non-canonical `R`), Montgomery bigint, Goldilocks field ($p = 2^{64} - 2^{32} + 1$), constant-time `ct_eq`.
2. **`crates/obend-keccak`**: `keccak_f1600`, NIST SP 800-185 `cSHAKE256` (`cshake256_32`).
3. **`crates/obend-crypto-exec` (`no_std + alloc`)**:
   - Goldilocks radix-2 `ntt_in_place` / `intt_in_place`, quadratic extension `GoldilocksExt2` ($u^2 = 7$), $O(2^v)$ multilinear `prove_sumcheck_ext2` / `verify_sumcheck_ext2`.
   - Typestate `FenziTranscript<Phase>` (`Unbound -> RelationBound -> InstanceBound`, compile-time defense against Frozen-Heart / weak Fiat-Shamir).
   - `Canopy` Reed-Solomon Tensor + Merkle PCS (`ifold` + `iacc` subtree pruning $\ge 30\%$ hash reduction).
   - `PikkuFold` + `Akita` Ring-SIS commitment over $\mathbb{Z}_{q_{\text{lat}}}[X]/(X^{64}+1)$ ($q_{\text{lat}} = 2^{60}-107$) + constructive `extract_dual_forgery_with` (`DualBreakWitness`).
   - Salted ZK `DarkBazaarMarket` KKT `SameOpening` clearing (`prove_same_opening` / `verify_same_opening`).
   - RFC 8949 §4.2 `DetCbor` + `check_redaction_span_confinement` (`Lsafe` quote/escape/CRLF injection confinement).
4. **`crates/obend-surfaces` (0 GUI toolkit deps — *Rainbows End* View & AR Safety Engine!)**:
   - 25-variant deterministic `ViewNode` IR (`VStack`..`Host`..`Halo`..`CoordGrid`..`Adept`), canonical `DVN1` binary codec (`MAX_VIEW_DEPTH = 16`, `MAX_VIEW_NODES = 4096`), `diff` / `apply_patch` (`ViewPatch`).
   - `Frustum` fog-of-war observer scrubber (`project_view_node` enforcing `Disposition::{Sever, Attenuate, Interpose, Tether}` before bytes leave the host).
   - Constructive capability-refusal UI (`synthesize_repair_badge` → `AffordanceStatus::{Lit, Dark(RefusalBadge)}`).
   - **`epiphany.rs` ("Epiphany Lens" AR scanout safety compositor)**: `validate_epiphany_frame` enforcing non-occludable `TrustedConsentBand` Porter-Duff alpha floors, BT.601 luminance contrast checks over `PhysicalHazardBox` regions (`RefusalReason::HazardOccluded`), and monotone CSI-2 `SensorFrameSealer` ROI black-fill sealing (`OBEND.SHE.SENSOR_SEAL/v1`).
5. **`crates/obend-oracles-e2ee` (0 external crates)**:
   - Pure-Rust ChaCha20-Poly1305, X25519, **FIPS 203 ML-KEM-768** (`ml_kem_keygen`, `ml_kem_encaps`, `ml_kem_decaps`), P-256/P-384/secp256k1 ECDSA, RSA PKCS#1/PSS, X.509 chain walker.
   - Multi-vendor TEE + Confidential GPU attestation verifiers: `verify_amd_sev_snp` (Milan/Genoa/Turin VCEK + TCB), `verify_intel_tdx` (DCAP v4 QE + FMSPC), `verify_aws_nitro` (COSE_Sign1 + PCRs), `verify_nvidia_gpu` (Hopper/Blackwell SPDM + CoRIM/SWID golden measurements).
   - `verify_tlsn_transcript` (pinned-notary TLSNotary), `verify_calltree_recording` (chained tool-call transcript verifier), `verify_e2ee_channel` (Chutes E2EE prompt/completion binding), `FHQPB001`/`FHSDD001` exact integer KKT QP/SDD solver certificate verifiers, and `she_ceremony` physical actuation state machine.
6. **`crates/obend-prove-worker`**: Off-lock bounded-memory LRU `ProveService` worker pool with epoch cancellation (`cancel_stale_epoch`), deterministic `1T == NT` parallel PoW grinder (`windowed_find_map_first_with_threads`), and `zkml_gate.rs` (`ZkmlSuiteProfile::check_proven_floor` UD-100 gate + base-field Goldilocks 3-operand `MXFP4` `EinSumcheck` + BCS-Merkle Chunk PIOP).
7. **`crates/obend-sandbox`**:
   - OS confinement (`BubblewrapRunner` on Linux + default-deny macOS `sandbox-exec` Seatbelt profile + Seccomp-BPF + `PR_SET_PDEATHSIG(SIGKILL)` + `EnvAllowlistPolicy`).
   - Pure-Rust Sandstorm `.spk` Ed25519 unpacker & Cap'n Proto `BridgeConfig` parser.
   - 5,125-line `#![forbid(unsafe_code)]` fuel- & memory-metered WebAssembly 1.0+ interpreter (`run_wasm_metered`), `GrainExecutor` deterministic R0–R4 VM, `SlotBoundSecretStore` (slot-path HKDF + ChaCha20-Poly1305), and `cloud_custody` (`GrainCustodyHost`, `AriadneIngressLog`, `PrepaidLease`, `ConfinedForkSpec`).
   - *(Plus `obend-pq-mpc`, `obend-lightclients` BLS12-381, and `obend-sel4-verifier` Microkit + SMMU DMA confinement checker.)*

### B. Honest Source Diagnosis: Why Full `obend` Is Hard to Put Into Production Today
Reading `crates/obend-ffi/*` and `lean/Obend/**` reveals **6 concrete structural gaps**:
1. **Monolithic 30 MB `libobend_Obend` Shared Library (`lean/lakefile.toml`, `crates/obend-ffi/build.rs`)**:
   - Unlike `leanuweave`'s 6-file `RuntimeInit`, `obend` compiles ~700+ Lean modules (BSSN numerical relativity, PDE solvers, Fabulous FPGA bitstreams, RDNA2 ISA, Sky130 diodes, `Core4`, `Vault`, `SymbolicZk`) into a single 30,086,288-byte `libobend_Obend.{dylib,so}` (`Stdlib` alone takes ~4 min on `bb2`).
   - On Linux, `libleanshared.so` statically bundles its own `_Unwind_RaiseException` with private dwarf state tables, causing **Rust `catch_unwind` panics to `SIGABRT` the process** unless `gcc_s` link ordering is surgically forced (`obend-ffi/build.rs:110-116`). Without `libobend_Obend`, `OBEND_ALLOW_STUB_FFI=1` fails closed (`ObendError::StubBackend`) on every eval/verify/weave/workbook call.
2. **Thread-Pinned `!Send + !Sync` In-Memory Toy `SessionState` (`crates/obend-ffi/src/session.rs`, `lean/Obend/FFI/Bridge.lean`)**:
   - `ObendSession` is `!Send + !Sync` (`PhantomData<*mut ()>`) because Lean heap objects use non-atomic `m_rc` reference counts unless guarded by dedicated OS threads (`LeanWorkerPool` + `obend_ensure_lean_thread`).
   - Worse, inside `Bridge.lean:87-121`, `SessionState` is just **ephemeral in-memory Lean `List`s** (`pendingProposals : List PendingTurnProposal`, `committedTurns : List VaultTurn`, `replaySession.log : List Record`) with **no disk/WAL backend behind the FFI**, JSON string serialization across C-ABI (`workbookStepJsonCore`), `evalCellCore` re-parsing/typechecking `.obend` text from scratch on a 100k-tick interpreted demand machine, and `obend_cell_pop_lean` literally hardcoded to return `-4` on any non-empty byte slice (`cellPopLeanCore_nonempty_refused`)!
3. **`WorldTree` Is a Fixed 4,096-Slot (32 KiB) Lean Proof Miniature (`lean/Obend/Vault/WorldTree.lean`)**:
   - `VerkleSnapshotBridge` hardcodes `numChunks := 256`, `chunkSlots := 16`, `totalSlots := 4096` `UInt64`s (`0..127` shard buckets, `128` manifest, `129..255` CoW, lifting levels `3..15` against `zeroTreeTag`). It proves `readSlot_commitWrite` over `Array ChunkData` in Lean, NOT an unbounded disk-backed Verkle storage engine in Rust.
4. **`Vault/Rehydration.lean` & `Run/Fork.lean` Are Pure Lean Metatheory (0 Rust Lines, 0 FFI Exports)**:
   - `Rehydration.lean` models hash digests as `Nat` (`genesisSentinel : Nat := 0`, `AttestedRoot.root : Nat`) to prove `replayedDeterministic_iff_confined` and `extractChainCollisionOrEq`.
   - `Run/Fork.lean` (`Fork`, `forkStep`, `stitch`, `settle`) is a polymorphic `List`-backed Lean spec (`grown : List M`, `escalated : List E`). Neither is extracted to Rust.
5. **`obend merge` (`Vault/Merge.lean` + `Doc/Merge.lean`) Is Local-Filesystem CLI Only Over `List`s**:
   - Pushout document/vault merge (`merge_isPushout`, `mergeVault_agrees`) runs only via `lake exe obend merge OTHER_DIR` (`supportInterpreter = true`) over local directory copies, representing document graphs as unindexed `List (AtomId × Content)` (`A.atoms ++ B.atoms`), with no network sync protocol and an explicit header note in `Vault/Merge.lean:10`: *"The store keeps no vault-wide receipt chain yet"*.
6. **`Core4` & Sandbox Execution Gaps (`Slot/Core4.lean`, `Run/Core4.lean`, `Main.lean`, `wasm_budget.rs`)**:
   - `Core4` open-recursive prototypes (`fix`, `mix`, C4 `[primary, around]`, `Activities`, `OpenObjectAlgebra.lean`) run on Lean's interpreted `MachineFast.runBoundedFast`; `BytecodeRegisterJit` (`Main.lean:77-111`) only compiles closed `Nat`-scalar expressions by writing C99 to `/tmp` and shelling out to `cc -O2`! Meanwhile in `obend-sandbox/src/wasm_budget.rs:48-59`, `WasmCapTier` only serves interpreted `Sandboxed` (`JitSandboxed`, `Caged`, `MicroVm`, `Gpu` return `TierNotServed`).

---

## 3. `/Users/ember/dev/degg-research`, `/Users/ember/dev/breadstuffs`, & `/Users/ember/dev/zkml-research` (*Rainbows End* Verified Partial Views & Verifiable Agent Inference)

### A. Authenticated Partial-View & MMR Non-Omission Proofs
1. **Standalone Zero-Dep Rust Crate (`degg-research/experiments/inclusion-availability/src/{mmr.rs,log.rs,equivocation.rs,lifecycle.rs}`)**:
   - `Mmr`: append-only Merkle Mountain Range (`SHA-256` domain-separated `LEAF_TAG`, `NODE_TAG`, `BAG_TAG`, `ROOT_TAG` binding `domain || leaf_count || bag(peaks)`), `append`, `leaf_proof`, `consistency_proof`.
   - **Position-Deriving Verifiers (`verify_node_proof`, `verify_node_proof_at`, `verify_consistency`)**: derives `NodePosition` directly from `left_peaks` spans + `Side` branch bits so a dishonest host cannot spoof leaf coordinates.
   - `AdmissionLog`: frozen 10-step refusal priority `admit`, constant-shape `seal_padded` (closes batch-occupancy side channels), `InclusionReceipt` + `verify_receipt`.
   - `equivocation.rs`: positive, third-party-checkable `EquivocationProof` → `EquivocationVerdict` across `Conflict::{Roots, Sequence, Position, Prefix}` (caller supplies Ed25519 signature check on `RootStatement`).
   - `lifecycle.rs`: `BatchMachine` + `ReserveLedger` enforcing non-omission (`compute_with_subset` unconditionally refuses `SubsetSelectionForbidden`) and exact escrow fee/refund conservation (`conserves()`).
2. **Machine-Checked Non-Omission Spine (`breadstuffs/metatheory/Dregg2/Lightclient/MMR.lean`, `#assert_axioms` clean)**:
   - Proves positional range completeness **without sorted-map gap openings**: `range_complete`, `rverifies_iff_exact` (`RVerifies L lo hi vals ↔ vals = mrange L lo hi`), `server_cannot_omit_position`, and `mroot_binds_or_collides` (constructive collision witness `mrootFind` with zero false floors).
   - **Critical Source Security Warning (`MMR.lean:54-62`)**: 1-felt BabyBear roots only give $2^{15.5}$ birthday resistance! Always instantiate SIG partial-view MMRs over 256-bit `SHA-256`/`BLAKE3`/`cSHAKE256` (`[u8; 32]` as in `degg-research/mmr.rs` or 8-felt `Digest8`), NEVER 1-felt BabyBear.

### B. `Selvage` Commit-Then-Audit, Model Identity Receipts, & Live MoE Router Binding
1. **`Selvage` Proof Kernel + `fpaudit` Rust Driver (`zkml-research/selvage/Selvage/*.lean`, `breadstuffs/audit-flashprove/src/lib.rs`)**:
   - `Selvage/LightClient.lean` + `LightClientSound.lean` + `LightClientFS.lean` + `LightClientGrinding.lean` + `AccRbrBcs.lean`: WARP/WHIR whole-history accumulated claim chain (`Link`, `SeamOk` `a.post = b.pre`, `aggregate`, `lightClient_attests`) + full Berlekamp-Welch UD proximity gap (`ProximityGapUDTight.lean`).
   - `Selvage/AuditDecideCore.lean` & `AuditFlashProveDecide.lean` & `AuditFlashProve.lean`: C-exported Lean decision kernel (`minidregg_audit_fires`, `minidregg_audit_alarm`, `minidregg_fp_audit_verdict`) + theorem `flashprove_p001` ($\mathbb{E}[C] \le 1/p + n \cdot (\varepsilon_{\text{fp}} + \delta_{\text{bind}})$) + `FailOpen.collapse` (proving fail-open timeouts let a proof-withholding host cheat forever).
   - `breadstuffs/audit-flashprove` (`fpaudit` crate): working Rust commit-then-audit pipeline (`RequestRecord` → MMR append + requester countersig → `drand` quicknet `seen + 2` beacon → Lean `fires`/`verdictOf`/`alarm` → offline `Receipt`).
2. **Model Identity Receipts (`zkml-research/research/model_identity_receipt_2026_11_06/{lean/Mir/Receipt.lean,stream/src/main.rs}`)**:
   - `Mir/Receipt.lean` (`verify` checking 9 unique root roles: `gguf-files`, `integers`, `flashprove-commitment`, `deployment`, `runtime`, `tokenizer`, `adapter`, `system-prompt`, `tools` + evaluator/recomputer signatures) + `mir-stream` Rust binary (resumable HTTP-Range GGUF → integer `cSHAKE256` v2 rootset + `wsums.txt` verifier).
3. **Live Verifiable Agent Inference, MoE/QSA Router Binding, & ZK Unlearning (`zkml-research/native/qwen35audit/src/*`, `notes/moe-router-binding-cost.py`)**:
   - `agent_runner.rs`: zero-float, zero-Python deterministic multithreaded (`1T == 12T` bit-identical!) `Qwen3.5-0.8B` (24L `18 GDN + 6 GQA`) & `Qwen3.8-27B` `MXFP4` (`-0.0` nibble `8 -> 0` canonicalized) inference + `U1` commit-then-audit prover + standalone `124`-bit `BabyBear Ext4` (`X^4 - 11`, `cSHAKE256`) verifier emitting `VAGENT01` / `VASTMT01` / `VBUNDL01` agent turn receipts!
   - `spec_prefill.rs`: *"Speculate-in-Float, Prove-in-Batched-Prefill"* (`18x–58x` prover speedup) + `D1b` LogUp-GKR positive-gap greedy argmax dominance proof + `3x` depth-looped MoE weight-opening collapse.
   - **MoE & Sparse-Attention Router Binding (`qwen38fn_slice.rs:prove_qsa_top_kb_ext4` + `moe-router-binding-cost.py`)**: Implements **Variant (b) Threshold Witness $\tau$** + `C3` injective tie-breaking $\tilde{g}_i = (g_i \ll 16) + i$ + `C5` `RangeCheck(\tau < 2^{30})` (`2 × 15`-bit limbs defeating BabyBear wraparound `Trap B1a`) + `D1b` LogUp-GKR slack proof — eliminating $O(E \log E)$ sorting networks! Costs **~2–5%** of sparse expert proof on DeepSeek-V3 (256E Top-8) / Qwen3.8 (512E Top-10+1), while lightweight router re-derivation audit costs **<1.2%** of a forward pass.
   - `continual_memory.rs`: Division-free `C = 64` chunkwise Gated DeltaNet WY fast-weight adaptation (`CMWYUP03`) + ZK Gram-Schmidt rank-$r$ subspace machine unlearning (`CMUNLN03`, `ProverVaultKey`-salted `SuccinctExt4Pcs` + `cSHAKE256` MMR).
   - *(Plus `native/darkproof` coSNARK MPC Ligero and `native/darkvfhe` 8-prime 61-bit RNS-NTT `HoistedB61` + LogUp-GKR verifiable FHE.)*

---

## 4. `/Users/ember/dev/cv` (`v0.20.0`, MIT/Apache-2.0) & `/Users/ember/pug` (`sessionfold.py` & `eclo`) — *Bobiverse* Replicant Forking, Moot Convergence, & Zero-Compaction Continuity

### A. `cv` (`crates/cv-core/src/*`, `crates/cv/src/cmd/*`) — Production Multi-Harness Rust Engine
1. **`cv distill` (`cv-core/src/distill.rs`)**:
   - Deterministic, **zero-LLM** transcript compiler (`prepare_distill` → `PreparedDistillation::into_resumable_session` / `Distilled`). Preserves verbatim human brief, ordered timeline (human prompts, peer `SendMessage`s, subagent returns, prose notes), mined facts index (commits, branches, SSH hosts, hot paths, build verdicts, errors), 1-line-per-tool ledger, `Unsettled` open calls, and verbatim `keep_last` (default 12) real-turn tail; stashes elided tool outputs in `<stem>.flat.jsonl` retrievable via `cv cat <ref> <id>`, enforces fail-closed `Measured::check` token/byte budgets, and supports **`append_findings` Moot-style cross-lane synthesis**!
2. **`cv lanes --stranded` (`cv-core/src/lanes.rs`)**:
   - Streamed subagent forest inspector (`Lane`, `StatusSource::{Journal, TaskNotification, SubagentStop, HookLedger, ProcessExit, Transcript}`, multi-generation `SessionLineage` DAG in `state.db` `lineage_edges`).
   - Computes `stranded: bool` **strictly from structural obligations (zero prose regexes!)** via `OpenObligations { unreturned_subagents, open_tool_calls, open_claimed_tasks, unanswered_decisions }` joined against `TaskReadModel` + OS `(pid, proc_start_time, boot_id)` mid-turn crash detection (`compute_stranded`, `Lane::is_done`).
3. **`cv adopt` (`cv-core/src/harness/claude/adopt.rs`, `cv/src/cmd/adopt.rs`)**:
   - Rescues stranded subagents from dead parent sessions into a live session (`plan`, `execute`, `--join` via `carry_agents`, `--model` in-place sidecar retargeting). Uses `crate::restamp` surgical JSONL byte rewriting (mutating **only** top-level `sessionId` so every UUID/message/tool output stays byte-identical), stages via `0o600` tempfiles, and records `parent_subagent` + `adopted_into` edges in `state.db` `lineage_edges`.
4. **`cv rewind` (`cv-core/src/rewind.rs`) & `cv blame` (`cv-core/src/blame.rs`)**:
   - `cv rewind`: forks a replicant **as of any historical turn or commit SHA** (`CommitEvidenceSink` matching `EvidenceKind::{Created, Pushed}`), synthesizing synthetic interruption results for open parallel tool calls at the cut, promoting subagent sidechains (`isSidechain: false`), carrying `preservedSegment` across partial compactions, and emitting `.rewind.json` SHA-256 provenance.
   - `cv blame`: git-to-session provenance (`-L lo,hi` or file) across 5 ranked tiers (`Strength::{CommitShaAndContentHunk, CommitSha, ContentHunk, Timed, SessionSpan}`), using normalized 64-bit diff-hunk/line fingerprints (`collect_commit_diff_hashes`) that survive `rebase`, `cherry-pick`, `--amend`, and squash merges. Together, **`cv blame -L` → `cv rewind <sha>`** wakes the exact veteran replicant who authored a subtle invariant!

### B. `sessionfold.py` & `fleet seat eclo` (`/Users/ember/pug/xray/src/fleetd/*`) — Zero-Compaction Molting & Keeper Drain
1. **`sessionfold.py` (`fold_session`, `make`, `verify`, `calibrate`, `place`)**:
   - Walks backward *across* all `compact_boundary` records (`logicalParentUuid`) AND rescues human/mid-turn prompts stranded on dead branches (`history`), keeping **100% of human prompts, mid-turn prompts, assistant text replies, and `FOR THE NEXT STEP` report openings byte-for-byte**, while folding cold tool outputs/inputs into `cv cat <src> <id>` 1-liners.
   - Fits an OLS model (`calibrate`) on the session's own API token records (`sent_chars` + `signature_chars`) to stamp exact synthetic `usage` (`iterations[-1]` + top-level) so the harness does NOT auto-compact on resume (`832k -> 333k` tokens in production!), runs fail-closed `verify()` (refusing `.refused` on any message text diff, orphaned `tool_use`, broken UUID chain, or insufficient token drop), and publishes via `cv rewind --full --thinking native`.
2. **`fleet seat eclo` (`recut.py`, `seats/recut.py`, `hooks/rungs/keeper.py`)**:
   - `recut.running_background(path, alive=...)` performs fail-closed live background census (`None` = UNKNOWN → refuses to kill/move).
   - If 0 background tasks are running: instant `in-place` relaunch onto the folded session.
   - If subagents/background shells ARE running: **the Recut**! Spawns the folded session immediately as **the Lead** (inheriting the seat's name, inbox, waiter, and `/goal`), while demoting the bloated old process in place to **the Keeper** (`<seat>.keeper`, fenced by `flock` on `.state/recuts/<seat>.lock`).
   - `hooks/rungs/keeper.py` intercepts `<task-notification>` / `<agent-message>` on `UserPromptSubmit` (`prompt_block`), relays every background return **purely in deterministic code (zero LLM turns spent on the bloated old context!)** into `<seat>.keeper.md` + an `[ACT]` message to the Lead, drains/releases stragglers, supports `fleet seat eclo undo <seat>`, and closes the Keeper once empty.

---

## 5. Source-Verified Engineering Ledger

| Repo & File Path | Exact Structs / Functions / Theorems | Ready-to-Use Ingredient vs Needs Heavy Build | Exact Bridge Into SIG |
| :--- | :--- | :--- | :--- |
| **`leanuweave`**<br>`/Users/ember/dev/leanuweave/rust/src/causal.rs`<br>`Uwueave/Acyclicity.lean` | `CausalWeave<T>`, `NodeId`, `insert`, `merge`, `InsertError::MissingParent`, `MergeError::{IdCollision, NotCausallyClosed}`, `grounded_iconfluent`, `grounded_acyclic` | **READY NOW (Pure `#![deny(unsafe_code)]` Rust, `blake3` only, 0 FFI)** — runs on macOS, Linux, Windows, WASM today. | Drop directly into `sig-v2` workspace/pod sync for content-addressed causal event DAGs, shopping/task sets, & Moot note graphs. |
| **`leanuweave`**<br>`/Users/ember/dev/leanuweave/rust/src/{weave.rs,movelog.rs,era.rs,seq.rs,ffi.rs,auth_runtime.rs}`<br>`Uwueave/{RuntimeInit,Exec,SeqKernel,EraKernel}.lean` | `Weave<T>`, `Seam`, `SeamChange::{SetPin, Reallocate}`, `MoveLog` (`TracedReplay`, `CertifiedReplay`), `SeqCrdt`, `EraGroup` (`EraRole`, `record_cut`, `GateOutcome`), `PinnedAdmissionContext`, `shim_uweave_*` (9 C-ABI fns) | **READY NOW on macOS arm64 & Linux x86_64** (links 6-module `libuwueave_kernel.a` + `libleanshared`). **Needs light build** for Windows/WASM (`guard_native_build` block) + Ed25519 `RequestVerifier` impl. | Core `sig-v2` **Live Objects** engine: coordination-free tree moves + collaborative text + escrowed per-agent token/dollar budgets (`spend` vs `seam.allocated`) + `EraGroup` arbiter cuts for duelling admins. |
| **`leanuweave`**<br>`/Users/ember/dev/leanuweave/Uwueave/{Confluence,Spec,SeamColoring,ClashGraph,MinimalSummary,Cost,Scheduling,ScheduleSynthesis}.lean` | `IConfluent`, `Clashes`, `segmented_iff_properColoring`, `greedySeamFor`, `CtxEquiv`, `coordination_lower_bound`, `Currency` (5-tuple), `Demand`, `selectLeast` | **LEAN COMPILE-TIME / CLI ONLY** (proved in Lean + `Preo` DSL, not FFI-exported to Rust yet). | Use as offline/CI schema compiler for `sig-v2` Live Object types (synthesizing minimal seam summaries & Pareto-least coordination plans) or export `selectLeast` via `RuntimeInit`. |
| **`obend`**<br>`/Users/ember/dev/obend/crates/{obend-primitives,obend-keccak,obend-crypto-exec}/src/lib.rs` | `sha256`, `ed25519_verify`, `cshake256_32`, `FenziTranscript<Phase>`, `Canopy`, `PikkuFold`/`Akita` (`extract_dual_forgery_with`), `DarkBazaarMarket`, `DetCbor`, `check_redaction_span_confinement` | **READY NOW (Pure `#![forbid(unsafe_code)]` `no_std` Rust, 0 Lean deps)**. | Vendor directly into `sig-v2` for canonical `DetCbor` wire framing, `Lsafe` redaction-span confinement, typestate Fiat-Shamir transcripts, and salted ZK clearing. |
| **`obend`**<br>`/Users/ember/dev/obend/crates/obend-surfaces/src/{lib.rs,epiphany.rs}` | `ViewNode` (25 variants), `DVN1` codec, `diff`/`apply_patch`, `Frustum` (`project_view_node`, `Disposition`), `synthesize_repair_badge`, `epiphany::validate_epiphany_frame`, `SensorFrameSealer` | **READY NOW (Pure `#![forbid(unsafe_code)]` Rust, 0 GUI/Lean deps)**. | Power *Rainbows End* multi-observer UI in `sig-v2`: host-side `Frustum` fog-of-war scrubbing (`Sever`/`Attenuate`/`Interpose`/`Tether`), constructive `Dark(RefusalBadge)` capability UI, & AR hazard/consent scanout gates. |
| **`obend`**<br>`/Users/ember/dev/obend/crates/obend-oracles-e2ee/src/lib.rs` | `ml_kem_encaps`/`decaps` (ML-KEM-768), `verify_amd_sev_snp`, `verify_intel_tdx`, `verify_aws_nitro`, `verify_nvidia_gpu`, `verify_tlsn_transcript`, `verify_calltree_recording`, `verify_e2ee_channel`, `she_ceremony` | **READY NOW (Pure `#![forbid(unsafe_code)]` Rust, 0 external crates)**. | Drop directly into `sig-v2` remote pod / GPU inference attestation (SEV-SNP + TDX + Hopper/Blackwell SPDM + Chutes E2EE + TLSNotary web provenance + post-quantum ML-KEM-768). |
| **`obend`**<br>`/Users/ember/dev/obend/crates/{obend-sandbox,obend-prove-worker}/src/*` | `BubblewrapRunner` + macOS Seatbelt + Seccomp, `run_wasm_metered` (5.1k LoC), `GrainExecutor`, `SlotBoundSecretStore`, `GrainCustodyHost`, `ProveService`, `zkml_gate::ZkmlSuiteProfile` | **READY NOW (Pure `#![forbid(unsafe_code)]` Rust)** for interpreted WASM (<10M fuel) & OS sandboxes (`bwrap`/Seatbelt). (`WasmCapTier::{JitSandboxed,MicroVm,Gpu}` return `TierNotServed`.) | Confine untrusted `sig-v2` tool calls, Sandstorm `.spk` grains, slot-bound API secrets, and background proof workers with epoch cancellation. |
| **`obend`**<br>`/Users/ember/dev/obend/crates/obend-ffi/*`<br>`lean/Obend/{FFI/Bridge,Run/Core4,Run/Fork,Vault/WorldTree,Vault/Rehydration,Vault/Merge,Doc/Merge}.lean` | `ObendSession` (`!Send+!Sync`), `SessionState` (in-mem `List`s), `Core4` (`fix`/`mix`), `VerkleSnapshotBridge` (fixed 4,096 `UInt64` slots), `Rehydration` (`Nat` digests), `Fork` (`stitch`/`settle`), `merge_isPushout` | **NEEDS HEAVY BUILD — DO NOT LINK `libobend_Obend.dylib` INTO PROD** (30 MB 700-module monolith, Linux `_Unwind` SIGABRT hazard, toy in-memory `Bridge.lean` lists, 32 KiB `WorldTree`, local-CLI-only `obend merge`). | Treat `Core4` (`OpenObjectAlgebra`), `WorldTree`, `Rehydration`, and `Run/Fork` strictly as **verified specifications**; reimplement persistent Verkle/KV & fork-stitch state natively in Rust + `uwueave`. |
| **`degg-research` + `breadstuffs`**<br>`/Users/ember/dev/degg-research/experiments/inclusion-availability/src/{mmr.rs,log.rs,equivocation.rs,lifecycle.rs}`<br>`/Users/ember/dev/breadstuffs/metatheory/Dregg2/Lightclient/MMR.lean` | `Mmr` (`append`, `verify_node_proof_at`, `verify_consistency`), `AdmissionLog` (`seal_padded`), `EquivocationProof` (`Conflict`), `BatchMachine`, `rverifies_iff_exact`, `server_cannot_omit_position` | **READY NOW (Zero-dep Rust crate + `#assert_axioms`-clean Lean spine)**. *(Must keep 256-bit `SHA-256`/`BLAKE3`/`cSHAKE256` roots; never 1-felt BabyBear!)* | Wire with `obend-primitives::ed25519` + `obend-surfaces::Frustum` for *Rainbows End* **non-omission partial world views** and slashable host equivocation receipts in `sig-v2`. |
| **`zkml-research` + `breadstuffs`**<br>`/Users/ember/dev/zkml-research/selvage/Selvage/{LightClient,AuditDecideCore,AuditFlashProve}.lean`<br>`/Users/ember/dev/breadstuffs/audit-flashprove/src/lib.rs`<br>`research/model_identity_receipt_2026_11_06/*` | `Selvage.LightClient.aggregate`, `minidregg_fp_audit_verdict`, `flashprove_p001`, `FailOpen.collapse`, `fpaudit::AuditEngine` (`drand` `seen+2`), `Mir.Receipt.verify`, `mir-stream` | **READY FOR PILOT (`fpaudit` + `mir-stream` Rust crates + tiny C-exported Lean audit kernel)**. | Give `sig-v2` cryptographic **Model Identity Receipts** (9-role GGUF/tokenizer/prompt/tool binding) + `drand`-sampled fail-closed commit-then-audit receipts over remote LLM providers. |
| **`zkml-research`**<br>`/Users/ember/dev/zkml-research/native/qwen35audit/src/{agent_runner.rs,spec_prefill.rs,qwen38fn_slice.rs,continual_memory.rs}`<br>`notes/moe-router-binding-cost.py` | `VAGENT01`/`VASTMT01`/`VBUNDL01` turn receipts (`1T==12T` zero-float `MXFP4`), `spec_prefill` (`D1b` LogUp-GKR argmax), `prove_qsa_top_kb_ext4` (Variant-b threshold $\tau$ + `C3` tie-break + `C5` $2\times 15$b range check), `CMWYUP03`/`CMUNLN03` ZK unlearning | **WORKING RESEARCH-PROTOTYPE RUST ENGINE** (runs end-to-end on `Qwen3.5-0.8B` & `Qwen3.8-27B` slices; needs GPU/cluster scaling + serving integration for frontier 256E/512E throughput). | Immediate path for **<1.2% overhead MoE router commitment + `fpaudit` random-token audit** on open-weight SIG pods today, scaling to full `spec_prefill` `Ext4` proofs & ZK subspace unlearning for private vaults. |
| **`cv`**<br>`/Users/ember/dev/cv/crates/cv-core/src/{distill.rs,lanes.rs,rewind.rs,blame.rs,harness/claude/adopt.rs}` | `prepare_distill` (`append_findings`), `OpenObligations` (`compute_stranded`), `SessionLineage` (`lineage_edges`), `adopt::execute` (`restamp`), `rewind`, `blame` (`Strength`, 64-bit hunk hashes) | **PRODUCTION-READY RUST (`cv v0.20.0`, MIT/Apache-2.0, multi-harness)**. | Embed `cv-core` directly as a Rust library in `sig-v2` for *Bobiverse* replicant lineage DAGs, structural stranded-worker rescue (`OpenObligations` + `adopt`), Moot convergence (`distill` + `append_findings`), and `blame` → `rewind` historical veteran wakeup. |
| **`pug/xray`**<br>`/Users/ember/pug/xray/src/fleetd/{sessionfold.py,recut.py,seats/recut.py,hooks/rungs/keeper.py}` | `fold_session`, `calibrate` (OLS token stamp), `verify`, `running_background` (fail-closed), `Lead` / `Keeper` split, `keeper.py` zero-LLM-turn background drain | **PRODUCTION PYTHON ON CLAUDE HARNESS** — **needs ~1–2k LoC Rust port into `cv-core` / `sig-v2`** to generalize beyond Claude Code JSONL & tmux panes. | Port `sessionfold` (lossless human/assistant preservation + cold tool `cv cat` pointers + calibrated usage stamp) and `eclo` Lead/Keeper zero-LLM-turn background drain natively into `sig-v2` pod lifecycle so veteran replicants **never suffer amnesia compaction**. |

---

## Architectural Bottom Line for `sig-v2`
1. **Don't rebuild what already runs in `#![forbid(unsafe_code)]` Rust**: `uwueave` (`CausalWeave` + `Weave` + `Seam` + `EraGroup`), `obend-{primitives,keccak,crypto-exec,surfaces,oracles-e2ee,sandbox,prove-worker}`, `degg-research/inclusion-availability` (`Mmr` + `AdmissionLog` + `EquivocationProof`), `fpaudit` + `mir-stream`, and `cv-core` (`distill`, `lanes`/`OpenObligations`, `adopt`, `rewind`, `blame`) are **concrete, battle-tested Rust ingredients available right now**.
2. **Quarantine `libobend_Obend.dylib`**: Harvest `obend`'s 7 pure-Rust crates and treat `lean/Obend/{Core4,WorldTree,Rehydration,Fork,Merge}` strictly as proved blueprints — never couple `sig-v2` builds or panics to the 30 MB `!Send + !Sync` Lean shared library.
3. **Highest-ROI Engineering Bridges**:
   - **Live Objects (*Rainbows End* shared spaces)**: `uwueave::Weave<T>` + Ed25519 `RequestVerifier` + WASM/Windows target mirror for the 6 tiny kernels + `degg-research::Mmr` (256-bit roots) + `obend-surfaces::Frustum` & `epiphany`.
   - **Verifiable Pods & Inference**: `obend-oracles-e2ee` (SEV-SNP/TDX/NVIDIA SPDM + ML-KEM-768) + `mir-stream` Model Identity Receipts + `fpaudit` (`drand` fail-closed commit-then-audit) + `qwen35audit` Variant-(b) threshold $\tau$ MoE router binding.
   - **Immortal Replicants (*Bobiverse* continuity & Moots)**: Embed `cv-core` directly into `sig-v2` and port `pug`'s `sessionfold.py` + `eclo` Lead/Keeper zero-LLM-turn drain into native multi-harness Rust.
