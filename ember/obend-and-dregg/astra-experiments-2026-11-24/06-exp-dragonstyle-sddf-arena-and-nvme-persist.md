# DragonStyle Phase 2 — durable turn recovery

**Result, November 24, 2026.** A client that receives a generation receipt can cold-recover that generation's authorized turn, including its exact payload and spent irreversible-effect identifier. Replaying the request as the same principal returns the original receipt and consumes no further budget. Lean proves this property over every finite trace of the modeled device. A CakeML-compiled x86-64 executable recovered every transmitted receipt in 2,068 fault schedules on `bb2`.

Commit `b5cb56a00a0b6e7c1e5b4b07bd4098daadb5187f` is on `exp/dragonstyle-sddf-arena-and-nvme-persist`, based on `ea68e7af`. The source tree contains the proof, Pancake emission and executable test driver. The Linux build products and logs are under `bb2:/home/build/obend-a6`.

## Cold recovery and dispatch

| Cut during a fresh turn | What a cold client sees on retry | External effect |
|---|---|---|
| Either WAL transfer, including a partially persistent sector | Previous committed prefix. Retry can admit the turn afresh. | No issue before commit |
| After FLUSH, before the FUA control block installs | Previous prefix, even if both WAL sectors are complete | No issue before commit |
| During the atomic FUA | Either the old generation or the complete new generation. Retry follows the generation on disk. | At most one issue |
| After FUA installation, before dispatch | New generation and the original cached receipt | The effect can remain unissued |
| After dispatch, before or after TX | New generation and the original cached receipt | Retry does not issue again |

The generation change consumes the right to dispatch. This choice makes retries safe for an irreversible external action. A durable receipt certifies admission and a spent identifier. Applications that need evidence of physical actuation require a separate acknowledgement from the actuator.

## Intake and ownership

The endpoint accepts one bounded HTTP/1.1 request per descriptor, a canonical `POST /turn` with host `appliance`, a two-digit content length and an exact binary body of 10–99 bytes. The first four body bytes carry principal, nonce, effect identifier and charge. A separate channel principal controls access to cached receipts. The parser returns a view with owner, epoch, slot, generation, offset and length. It reads the header in place. The verifier takes a single private body copy before authorization, so subsequent ingress DMA cannot change the bytes it checks.

`parseFrame_refines` evaluates the actual Pancake parser on an arbitrary mapped frame and equates its return value to the borrowed-view specification. Acceptance returns offset 60. Refusal returns zero. Both paths preserve memory. The underlying `dn_echo` copy and fixed four-cell FIFO reuse the relevant parts of the Experiment 3 implementation. [Borrowed view and grammar](</Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/Lower/Pancake/BorrowedTurn.lean>) · [Compiled parser specification and refinement](</Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/Lower/Pancake/DurableTurn.lean:170>)

RX, TX and storage each have available and used queues. Unbounded producer and consumer counts relate the physical ring position to the ghost FIFO even when the machine counter wraps. `ring_ownership` preserves the multiplicity of each buffer ID across every submission and completion. `released_view_stays_stale` covers every later interleaving, including reissue of the same physical slot. Generation rollover advances the epoch. Exhausting both counters permanently retires the slot. Old views therefore cannot become valid through wraparound. [Queue and lease proofs](</Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/OS/SddfOwnership.lean>)

The admission gate checks actual CPU mappings in the Microkit kernel model. Both driver PDs may translate only descriptor frames. The verifier maps ingress read-only and owns the CPU mappings of the private copy. `checked_confinement` also proves that arbitrary stage-2 DMA bursts preserve commit-private frames. Disk-address confinement has a separate enforcement point in the trusted storage virtualiser, which owns submission to the namespace. [Kernel and SMMU composition](</Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/OS/DragonStyleAppliance.lean:86>)

## Persistence and authorization

The hosted device uses namespace 1, 512-byte LBAs, one control LBA and eight two-LBA WAL entries. It refuses a ninth fresh turn and keeps existing receipts readable. The control block carries a 64-bit generation, its bitwise complement and CRC-32C. Its aligned one-LBA write fits the supported power-fail atomic write unit. The two WAL completions may arrive in either order. Before FLUSH, the model permits *any* torn record at the frontier. FLUSH fixes its contents. The FUA install and observation of its completion are distinct events. A cut is legal in every phase, including after an unobserved successful FUA.

The command classifier checks opcode, namespace, LBA, zero-based block count, FUA flag and current phase against the permitted command. Invalid descriptors leave the device unchanged. The frontier LBAs remain inside the namespace and disjoint from the control block. FLUSH and FUA rely on the device honoring its advertised cache and power-fail semantics. [Device transitions and decoder](</Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/OS/NvmeDurablePersist.lean>) · [NVM Express NVM Command Set Specification, revision 1.2](https://nvmexpress.org/wp-content/uploads/NVM-Express-NVM-Command-Set-Specification-Revision-1.2-2025.08.01-Ratified.pdf)

`dragonstyle_appliance` connects the recovered prefix to the existing multi-turn `ValidVerifierLoop`. Its premises are a valid verifier boot and a device trace whose admissions satisfy the concrete checker and consensus reachability. Each admitted record binds the private payload and effect identifier to the checked turn, including the Powerbox and irreversible-outbox steps. A TX event is possible only for a recoverable record. The proof preserves that record, its receipt and its checked bytes through all later events. `cold_account` reconstructs the spent identifiers, per-principal receipt head and remaining budget. The hosted budget is 20 units per principal. `cold_outbox_refuses` applies the existing outbox gate to restored bookkeeping and proves rejection of any previously spent irreversible identifier. [Appliance theorem](</Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/OS/DragonStyleAppliance.lean:178>) · [Cold accounting](</Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/OS/NvmeDurablePersist.lean:363>)

## What ran on bb2

The test regenerates the three exported Pancake functions, compares them byte-for-byte with the checked-in emission and builds both x86-64 and ARM64 through `cake --pancake`. In Pancake's own semantics, `fresh_commit_order` proves that a positive return from the fresh commit path has exactly the FFI sequence `authorize → wal → flush → fua → dispatch → reply`. The hosted calls implement those commands against a volatile cache and shared simulated media. Each cold invocation starts a new child with freshly initialized appliance state. Only media, immutable boot configuration and an external test observer survive. The reply observer independently decodes the cold WAL and compares the entire body at the transmitted generation. [Reproduction script](</Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/tests/dragonstyle/run.sh>) · [Power-cut harness](</Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/tests/dragonstyle/powercut.c>)

| Verification | Result |
|---|---|
| Default `lake build` | Passed, 1,347 jobs. The native runner also explicitly builds the new proof modules. |
| Native fault suite | 1,025 write-tear positions across two 512-byte sectors, plus nine boundary or error cases, each in both DMA completion orders. All 2,068 schedules passed. |
| Adversarial inputs and reuse | Passed malformed-header, truncation, conflicting nonce/body, forged authorization, wrong principal, exhausted budget, repeated nullifier, full WAL and invalid descriptor cases. Warm replays, ambiguous-completion parking and corrupt-control refusal passed. |
| Post-boot allocation | Zero wrapped allocation calls on the serving paths exercised. Independent control children confirmed that each of `malloc`, `calloc` and `realloc` aborts after boot. |
| ARM64 | Cross-assembled ELF64 AArch64 relocatable object with global `turnIntake`. Execution tests ran on x86-64. |
| Repository checks | Strict lint exited zero with four pre-existing oversized-module warnings. Cone, strict pipeline, apex and harness all exited zero. Apex reported 316/316 valid, zero unwired islands. Harness reported zero issues. |
| Lean trust | The import-tree audit found zero package constants depending on custom axioms or `sorryAx`. The appliance theorem uses the standard `propext`, `Classical.choice` and `Quot.sound`. The broader imported tree replayed 68 distinct compiler oracles from existing Hardware and Trailblaze modules. Mutation checks include replacing the parser with constant refusal, omitting the fresh commit calls, accepting arbitrary commit commands and overwriting the prior WAL. |

The hosted authorization table is produced before device boot by running four Simplex participants through eight successive views and checking each body with the actual kernel, Powerbox and outbox logic. The fixture includes intervening DMA writes and checks the bytes recorded for dispatch. The native executable checks a candidate against the ticket for its current generation. Arbitrary online certificate processing, restoration of the entire consensus and Powerbox host state, physical seL4 scheduling and real NVMe power cycling are outside this experiment. The proof connects the parser and fresh ordering to Pancake semantics and the device protocol to the verifier loop. The C FFI, its media decoder and its integration with the executable are tested boundaries. A whole-ELF refinement theorem covering those boundaries remains open. [Boot ticket producer](</Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/tests/dragonstyle/Tickets.lean>)

## Reproduction and artifacts

Run from the existing Linux build tree. The native runner includes both target compilations, the allocation enforcement and the entire fault matrix.

```sh
cd /home/build/obend-a6/lean
SWARM_MEM_MAX=16G timeout --kill-after=10s 600s swarm-build lake build
SWARM_MEM_MAX=16G timeout --kill-after=10s 600s swarm-build \
  env CAKE="$PWD/.lake/build/dragon-cake/cake-x64-64/cake" \
  bash tests/dragonstyle/run.sh
```

The final logs are `tier1-final.log`, `native-final.log`, `axioms-final.log` and `gate-{lint,cone,pipeline,apex,harness}.log` under `/home/build/obend-a6`. The repository checks used the checker built on bb2 from obebuilder revision `45bc888` at `lean/.lake/build/appliance-checker/target/debug/obb`.

| Artifact on bb2 | SHA-256 |
|---|---|
| Checked-in and regenerated `durable_turn.pnk` | `4578ff0911795485b38a4bccc89e56b179469b3da23f9d47b9943575c31600ef` |
| `tickets.bin` | `8caaf625668ceb8a14e0a8a0ea226b8721da5ccc6fdef6aebe3ca59aa9fd7f1f` |
| x86-64 `powercut` | `9d9ae2b36926f501706ba5f39f87c032b01d684d37b6b290c6723e456ec1c5cc` |
| AArch64 `turn.arm8.o` | `a9851099e3047f9554952f60ddf7b0b00d95b4ef8edb59ab4c8f7aaf55ee22e0` |
| `cake-x64-64/cake` | `7db70b2daf40e16fa3f5c93e0453982595362acc107fde959c4683202af500ec` |
