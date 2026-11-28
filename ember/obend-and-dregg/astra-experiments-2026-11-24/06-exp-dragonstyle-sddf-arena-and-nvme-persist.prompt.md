# Astra Deep-Craft Obend Build O-A6: `DragonStyle` Phase 2 — `ArenaSound` Zero-Copy Parser, `LionsOS/sDDF` Ghost-Ring Ownership, & Confined NVMe `FLUSH`/`FUA` Durable Turn Appliance (`CakeML --pancake`)

You are working in isolated git worktree `/Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist` on branch `exp/dragonstyle-sddf-arena-and-nvme-persist` (based on `dev @ ea68e7af`, and feel free to inspect/cherry-pick `exp/dragonstyle-appliance`!).

## Hard Rules (`GEMINI.md`, `~/dev/obend/AGENTS.md`, `~/swarm/RULES.md`)
- **NEVER run `lake`, `lean`, `cargo`, `rustc`, or `gcc` on macOS!**
- Build, verify, compile through `CakeML` (`cake-x64-64 --pancake`), and run native ELF tests on `bb2` (`/home/build/obend-a6`, copying `.lake` without `-l` hardlinks!) under `SWARM_MEM_MAX=16G swarm-build`!
- **`seL4` / `DragonStyle` Bar**: `0 sorryAx`, `0` custom axioms, `obb lint --strict --strict-expose` clean, `-Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc` post-boot zero-allocation enforcement on native ELFs, and zero internal swarm/model codenames.

## Context & Architectural Blueprint (`~/ember/` Primary Dossiers)
Read these three files first:
1. `/Users/ember/ember/obend-and-dregg/astra-bottomup-2026-11-24/03-dragonsnet-drorb-datacake-dragonstyle-c10b.md` (lines 1–53: *"Build DragonStyle around one observable promise: when a client receives a durable receipt, a cold appliance can recover the same authorized turn, its payload, and its spent effect identifier"*, plus `drorb` `ArenaSound`, `IoSel4`, and NVMe `FLUSH` $\to$ `FUA`!)
2. `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/03-exp-dragonstyle-pancake-and-vault-durability.md` (Experiment 3's `FsDurability` + `DragonStyleShard` `CakeML --pancake` foundation — cherry-pick or build directly atop `exp/dragonstyle-appliance`!)
3. `/Users/ember/ember/literature-2026-11/r4-dbsp-lionsos-durable-os-egglog-proof-repair.md` (`seL4 LionsOS` & `sDDF 0.7` unbounded integer-sequence ghost rings + data frames unmapped from Driver PD + `CTRL` decoupled persist headers!)
Also inspect `/Users/ember/dev/drorb/ArenaSound.lean` and `/Users/ember/dev/drorb/IoSel4.lean` directly on disk!

## Mission: Build & Prove the End-to-End `DragonStyle` Durable Turn Appliance
1. **Zero-Copy Borrowed Arena Frame/HTTP Parser + `sDDF` Ghost-Ring Ownership (`Obend/Lower/Pancake/` & `Obend/OS/`)**:
   - Port/adapt the clean essence of `drorb`'s `ArenaSound` (`(owner, epoch, slot, generation, offset, length)` borrowed slice views with zero heap allocation) + `LionsOS/sDDF` unbounded ghost-sequence RX/TX + Storage queue rings (proving buffer conservation, no use-after-recycle across epoch/generation wrap, and **data-frame isolation where the NIC/NVMe driver PD maps ONLY descriptor rings while payload frames map read-only/verifier-private in the Turn Verifier PD**, connecting directly to `Obend/OS/Sel4MicrokitKernel.lean` & `SmmuDmaConfinement.lean`!).
2. **Confined NVMe Volatile-Cache `FLUSH` $\to$ `FUA` Superblock Protocol Refining `ValidVerifierLoop` (`Obend/OS/NvmeDurablePersist.lean` or `Obend/Vault/FsDurability.lean`)**:
   - Model a realistic block/NVMe device with volatile controller write cache, out-of-order pending DMA writes, atomic write unit (`AWUPF`), `FLUSH` barrier, `FUA` generation-numbered checksummed commit block, and arbitrary power-cut resets!
   - Prove the **DragonStyle Appliance Theorem**:
     1. Every turn whose receipt is transmitted on TX has already completed `WAL DMA -> FLUSH -> FUA superblock commit`,
     2. Across ANY permitted power cut + cold reboot recovery, the recovered state restores the exact committed turn prefix, **spent nullifiers, receipt heads, and capability budget counters** (so replaying a pre-crash request returns the idempotent cached receipt and NEVER double-spends or double-dispatches `IrreversibleOutbox`!), and
     3. Refused or torn unacknowledged writes never corrupt the prior generation or leak authority!
3. **Compile & Execute Through Real `CakeML --pancake` With Fault-Injection Power-Cut Harness on `bb2`**:
   - Emit the `DragonStyle` turn-intake + WAL-stage + receipt-reply kernel as Pancake (`.pnk`), compile through `cake-x64-64 --pancake` (and `--target=arm8` object check!) on `bb2`, link against a C simulated NVMe volatile-cache + ring harness with `-Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc` post-boot abort traps, and run an automated power-cut + retry replay suite (tearing writes before `FLUSH`, between `FLUSH` and `FUA`, after `FUA` before TX reply, and replaying duplicate client nonces after cold boot — `0` post-boot allocations, `0` double-spends, `100%` receipt recovery)!
4. **Verify & Report**:
   - Verify `lake build` + `obb lint --strict --strict-expose` + native CakeML ELF fault-injection tests on `bb2`, commit cleanly on `exp/dragonstyle-sddf-arena-and-nvme-persist`, and write the full report to `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/06-exp-dragonstyle-sddf-arena-and-nvme-persist.md`!
