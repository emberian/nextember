# Neon Musical-Chairs Builder N4 (`Neon -> Astra` on `obend`): Rip Out `DragonStyle` Toy-Island Shortcuts & Prove Over Real `PanSem`, SMMU `.dev` DMA, & Multi-Sector LBA Carriers

You are a write-enabled `gemini-4-neon-xhigh` proof & systems engineer working in isolated git worktree `/Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist` (currently at commit `b5cb56a0`).

## Hard Rules (`GEMINI.md`, `~/dev/obend/AGENTS.md`, `~/swarm/RULES.md`)
- First run `git checkout -B feat/dragonstyle-real-carriers-and-pansem b5cb56a0` so no internal model codename appears on the branch!
- **NEVER run `lake`, `lean`, `cargo`, `rustc`, or `gcc` on macOS!** Sync edits to `bb2:/home/build/obend-a6` (which ALREADY has a warm `.lake/build` cache from `b5cb56a0`!) and run `SWARM_MEM_MAX=16G swarm-build lake build ...` + CakeML `cake-x64-64 --pancake` + `/Users/ember/.cargo/bin/obb lint --strict --strict-expose` (`0` errors, `0 sorryAx`, `0` custom axioms, `0` `Classical.choice`!).
- **ZERO `#tooth` IN LIBRARY MODULES**: `Obend.Tactic.Tooth` has a 613-module blast radius and is a banned cognitive hazard in library modules — strip every `import Obend.Tactic.Tooth` and `#tooth` out of `lean/Obend/Lower/Pancake/*` and `lean/Obend/OS/*`!

## Mission: Upgrade `b5cb56a0` From Toy-Island Shortcuts to True `seL4` / `DragonStyle` Reality Contact
Read `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/carbon-musical-chairs-over-astra-o4-o6.md` (Section 3) and `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/06-exp-dragonstyle-sddf-arena-and-nvme-persist.md` first!

Fix ALL 5 carrier sins that our Carbon Musical-Chairs audit caught in `b5cb56a0`:
1. **Purge `Obend.Tactic.Tooth` Across All 5 Library Files**:
   - Remove `import Obend.Tactic.Tooth` and `#tooth` from `Lower/Pancake/BorrowedTurn.lean`, `Lower/Pancake/DragonStyleShard.lean`, `OS/DragonStyleAppliance.lean`, `OS/NvmeDurablePersist.lean`, and `OS/SddfOwnership.lean`! State genuine `iff` / characterization / rejection theorems directly instead of mutant liturgy.
2. **Prove Real `PanSem.evaluate` / `RefinesClkTight` Theorems on `DurableTurn.lean` (`parseFrame` & `turnIntake`)**:
   - Currently `lean/Obend/Lower/Pancake/DurableTurn.lean` emits `parseFrame` and `turnIntake` to `durable_turn.pnk` with **ZERO Lean theorems** (and unrolls 58 byte compares via `.data.toList` while copying via `dn_echo`)!
   - Prove in Lean 4.35 that executing `parseFrame` / `turnIntake` under `Obend.Lower.Pancake.PanSem` (`evaluate` / `RefinesClkTight` over `ByteMemory`) refines `BorrowedTurn.parse` (returning exact borrowed `(offset, length)` slice bounds on valid frames and refusing malformed/truncated frames with `0` heap allocation)!
3. **Lift the Toy `10..99`-Byte & `8`-Turn Hardcoded Caps (`BorrowedTurn.lean` + `NvmeDurablePersist.lean`)**:
   - In `BorrowedTurn.lean`: support general bounded `Content-Length` (`0 <= len <= maxPayload`, e.g. `1..4` ASCII digits up to `4096` bytes, not hardcoded 2 digits `10..99`!).
   - In `NvmeDurablePersist.lean`:
     1. Lift the hardcoded `xs.length < 8` cap (`maxTurns : Nat` parameter with ring/checkpoint wrap or arbitrary `N`, never bricking at turn 8!) and parameterize capability budget (`budgetCap : Nat` instead of hardcoded `20 - spent`),
     2. Model actual `ByteArray` LBA sectors + cryptographic/checksummed commit superblock tag (e.g. `cSHAKE256` / real tag over `(gen, count, logDigest)` rather than bitwise complement `g ^^^ 0xffff...`!) AND out-of-order volatile sector write cache where `FLUSH` drains pending sector writes before `FUA` superblock commit!
4. **Close the `.dev` SMMU DMA Gap in `SddfOwnership.lean:99` & `List UInt8` in `DragonStyleAppliance.lean:15-20`**:
   - In `SddfOwnership.lean:99`: replace `| .dev _ => true` with a real SMMU stream/device DMA confinement predicate (ensuring NIC/NVMe `.dev` streams can ONLY DMA descriptor/bounce frames authorized in `SmmuDmaConfinement`, NEVER verifier-private frames!), parameterize queue ring capacity `N`, and replace `List.replicate` / `bytesOfList` in `DragonStyleAppliance.lean:15-20` with pure `ByteArray` operations!
5. **Re-compile `durable_turn.pnk` Through `CakeML v3671 --pancake` on `bb2` & Run `powercut.c` (`>8` Turns + Variable Payload Sizes `0..4096B`!)**:
   - Update `tests/dragonstyle/powercut.c` to exercise `> 32` turns across `0B`, `7B`, `99B`, and `1024B` payloads with `-Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc` post-boot abort traps! Commit cleanly on `feat/dragonstyle-real-carriers-and-pansem` and write `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/06b-neon-dragonstyle-real-carriers.md`!
