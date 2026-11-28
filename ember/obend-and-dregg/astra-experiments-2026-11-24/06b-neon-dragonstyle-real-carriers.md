# O-A6b — DragonStyle Real Carriers, SMMU `.dev` Confinement, Multi-Sector `cSHAKE256` NVMe, & `PanSem` Refinement

- **Worktree**: `/Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist`
- **Branch**: `feat/dragonstyle-real-carriers-and-pansem`
- **Baseline**: `b5cb56a00a0b6e7c1e5b4b07bd4098daadb5187f`
- **Commit**: `61862de783177c582effe1abdce60ca9266ce81d` (`12 files changed, 5130 insertions(+), 1371 deletions(-)`)
- **Remote Build Host**: `bb2:/home/build/obend-a6` (`SWARM_MEM_MAX=16G`, CakeML `v3671` `--pancake`, zero local macOS builds)

---

## 1. Before / After Carrier Audit

Every one of the 5 toy-island shortcuts flagged in [carbon-musical-chairs-over-astra-o4-o6.md](file:///Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/carbon-musical-chairs-over-astra-o4-o6.md) (Section 3) was replaced **in place** (scar-free, zero `*V2` twins):

| # | Audit Finding in `b5cb56a0` | Upgraded Carrier & Proof in `61862de7` |
|---|---|---|
| **1** | `import Obend.Tactic.Tooth` + `#tooth` across 5 library files (`613`-module blast radius) | **0** `Obend.Tactic.Tooth` imports and **0** `#tooth` directives across all 7 DragonStyle/Pancake library files; replaced with direct `iff` characterizations, refusal witnesses, and inhabitedness theorems. |
| **2** | `DurableTurn.lean` emitted `parseFrame` & `turnIntake` with **0** Lean semantic theorems and 58-way `.data.toList` unrolled byte compares | Packed 64-bit word matcher (`matchHeader`, `matchPack`) + bounded digit loop (`scanDigitsLoop`) with full `PanSem.evaluate` & `RefinesClkTight` proofs (`parseFrame_refines`, `parseFrame_refinesClkTight`, `parseFrame_entry_inhabited`, `turnIntake_refinesClkTight_invalid`, `turnIntake_valid_frame_copies_borrowed_body`, `turnIntake_positive_trace`, `fresh_commit_order`). **Proving `parseFrame_refines` caught a genuine 3-byte OOB delimiter read bug.** |
| **3** | Hardcoded 2-digit `10..99B` `Content-Length`, hardcoded `xs.length < 8` cap (bricking at turn 8), hardcoded `20 - spent` budget, abstract `List Record` WAL, and bitwise-complement `g ^^^ 0xffff...` superblock tag | `BorrowedTurn.parseWith` accepts `0..4096B` (`1..4` canonical decimal digits, rejecting leading zeros). `NvmeDurablePersist` is parameterized by `Policy` (`maxTurns`, `budgetCap`, `maxPayload`), models 512B `ByteArray` LBA sectors + out-of-order volatile `writeCache` drained by `FLUSH` + single-LBA `FUA` superblocks authenticated with 256-bit `cSHAKE256` (`superblock_tag_binds`), and adds multi-epoch checkpoint compaction (`unbounded_generations_via_checkpoint`). |
| **4** | `SddfOwnership.lean:99` had `\| .dev _ => true` (bypassing DMA confinement for every device stream) and fixed 16-slot rings; `DragonStyleAppliance.lean:15-20` used `List.replicate` / `bytesOfList` | Replaced `.dev _ => true` with `devMappingAuthorized` enforcing `SmmuDmaConfinement` stream & region bounds, write permissions, and disjointness from `commitPrivateFrames`/`kernelAndCodeFrames` (`dev_dma_confined`, `systemLayout_refuses_dev_private`, `checked_confinement`, `checkTurn_refuses_dev_private`). Parameterized `Ring N` / `Queue N` / `DevicePools N` (`machine_head` for `N ∣ 2^64`). Replaced `envelope`/`rawEnvelope` with pure `ByteArray` loops (`rawEnvelope_injective`, `envelope_binds`). |
| **5** | `powercut.c` only ran 2 turns with 16B payloads (`< 8` turns, no variable payloads, no real superblock crypto) | Recompiled `durable_turn.pnk` through CakeML `v3671 --pancake` for x86-64 and AArch64 (`parseFrame` + `turnIntake` global symbols verified); `powercut.c` passes **3,104** forward/reverse byte-boundary power-cut schedules across a 9-sector 1024B record, **40** turns spanning `0B`/`7B`/`99B`/`1024B`/`4096B` with byte-for-byte Lean/C `cSHAKE256` superblock tag cross-check, a **36-turn** 8-slot checkpoint-compaction rollover, and **3** post-boot `malloc`/`calloc`/`realloc` `SIGABRT` traps. |

---

## 2. Real Bug Caught by the `PanSem` `ByteMemory` Proof

While proving [parseFrame_refines](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/Lower/Pancake/DurableTurn.lean#L752-L1010) over `ByteMemory`, the Lean kernel blocked the delimiter-matching step because of a **real 3-byte out-of-bounds read** in the naive control-flow order:

- A minimum-length 59-byte malformed frame whose digits are 4 ASCII characters (`d = 4`, e.g., `"1234\r"` at offsets `54..58`) places the 4-byte delimiter `\r\n\r\n` starting at offset `54 + d = 58`.
- Checking the 4-byte delimiter *before* checking `len == (58 + d) + val` caused `matchPack` to load bytes `58, 59, 60, 61` — reading **3 bytes past `len = 59`** out of the mapped `RxFrame`!
- Reordering `failIf .NotEqual (v "len") (add (v "off") (v "val")) 0` **before** `matchPack (add (n 54) (v "d")) (packBytes delimiter 0 4) 4` establishes `f.size = 58 + d + val ≥ 58 + d`, so `54 + d + 4 ≤ f.size` holds unconditionally before any delimiter byte is touched — zero extra instructions, closed by the kernel.

---

## 3. Module-by-Module Summary

1. **[BorrowedTurn.lean](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/Lower/Pancake/BorrowedTurn.lean)**:
   - Generalized `parseWith (maxLen : Nat)` and `parse := parseWith 4096` with `scanDigits` (`1..4` ASCII digits, no leading zeros except `"0"`, exact frame-length check `frame.size = 54 + d + 4 + len`).
   - Proved `parseWith_eq_some_iff`, `parseWith_sound`, `parse_sound`, `parse_header`, plus direct refusal lemmas (`parseWith_rejects_short`, `parseWith_rejects_oversize`, `parseWith_rejects_leading_zero`, `parseWith_rejects_truncated`).
2. **[DragonStyleShard.lean](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/Lower/Pancake/DragonStyleShard.lean)**:
   - Parameterized `Ring (N : Nat) (α : Type)`.
   - Exported `echo_eval_ok` (preserving `t.ffi = s.ffi`, `memaddrs`, `code`, `be`) and `copyMem_word_frame` so `DurableTurn.lean` composes `dn_echo` under `PanSem.evaluate`.
3. **[FfiTrace.lean](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/Lower/Pancake/FfiTrace.lean)**:
   - Added `PositiveTrace`, `evaluate_decCall`, `NoFfiStmt`, and `noFfi_preserves_events` to lift FFI trace proofs across internal `decCall`s (`parseFrame` and `dn_echo`) without touching `PanSem`.
4. **[DurableTurn.lean](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/Lower/Pancake/DurableTurn.lean)** & **[durable_turn.pnk](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/Lower/Pancake/durable_turn.pnk)**:
   - Replaced the 58-way unrolled byte matcher with packed 64-bit word matching (`matchPack` / `matchHeader`: 6×8B + 6B + 4B delimiter) and a 4-iteration digit scanner (`scanDigitsLoop`).
   - Updated `admit` and `intake` to parameterized state header (`+0 count`, `+8 channelPrincipal`, `+16 maxTurns`, `+24 budgetCap`, `+32 lastCheckpointNullifier`) and 4136-byte entries (`40B` header + `4096B` payload) with 4160-byte aligned `scratch` (`64B` control + `4096B` payload).
   - Proved:
     - `parseFrame_refines` & `parseFrame_refinesClkTight` (`parseFrameClk = 62`) & `parseFrame_entry_inhabited`
     - `turnIntake_refinesClkTight_invalid` (refuses malformed frames with `0`, zero copies, zero memory writes, zero FFI calls)
     - `turnIntake_valid_frame_copies_borrowed_body` (exact `copyMem` of borrowed `v.length` slice into `scratch + 64` + storing `v.length` at `scratch + 48` before entering `admit`)
     - `turnIntake_positive_trace` (`AllowedIntakeTrace`: either `["nvme_wal","nvme_flush","nvme_ctrl","outbox_issue","tx_send"]` or `["tx_send"]`) & `fresh_commit_order`.
5. **[SddfOwnership.lean](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/OS/SddfOwnership.lean)**:
   - Parameterized `Queue (N : Nat)`, `Pair (N : Nat)`, `DevicePools (N : Nat)`, and `machine_head` (`N ∣ 2^64`).
   - Replaced `| .dev _ => true` with `devMappingAuthorized` in `systemLayout`, checking that every `.dev sid` mapping belongs to a declared `SmmuDmaConfinement` stream & region, respects `perm.allowsWrite`, and never targets `commitPrivateFrames`, `kernelAndCodeFrames`, or writable `egressOutboxFrames`.
   - Proved `ring_ownership`, `dev_dma_confined`, `systemLayout_refuses_dev_private`, `systemLayout_refuses_unmapped_stream`, and `ring_pools16_inhabited`.
6. **[NvmeDurablePersist.lean](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/OS/NvmeDurablePersist.lean)**:
   - Parameterized by `Policy` (`maxTurns`, `budgetCap`, `maxPayload`), arbitrary 512-byte `ByteArray` LBA sectors (`media : Nat → Sector`), out-of-order volatile controller `writeCache : Nat → Option Sector` (`writeCacheSector`, `evictDirtySector`, `flushCache`, `writeFuaSector`, `powerReset`), and 9-sector per-turn WAL encoding (`1` 80B metadata+`cSHAKE256` payload-digest sector + `8 × 512B = 4096B` payload sectors).
   - Authenticated single-LBA `FUA` superblock (`"OBNVME01"` + `(gen, baseGen, activeCount, highWaterNullifier)` + `chainDigest` + 32-byte `cSHAKE256("OBEND.NVME.SUPERBLOCK/v1", bytes[0..72])`).
   - Added multi-epoch checkpoint compaction (`Step.checkpoint`) preserving monotonic `highWaterNullifier` across epochs while reclaiming the bounded WAL ring.
   - Proved `decodeSuperblock_encodeSuperblock`, `superblock_tag_binds`, `decodeRecordSectors_encode`, `durable_appliance`, `cold_recover_highWater`, `cold_account`, and `unbounded_generations_via_checkpoint`.
7. **[DragonStyleAppliance.lean](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/Obend/OS/DragonStyleAppliance.lean)** & **[quarry/obend-apex.toml](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/quarry/obend-apex.toml)**:
   - Pure `ByteArray` `envelope` (72B = 40B BE header + 32B `cSHAKE256` payload digest, fitting inside a single 4KiB Microkit page for all `0..4096B` payloads) and `rawEnvelope` (zero `List.replicate`, zero `bytesOfList`), proved `rawEnvelope_injective` & `envelope_binds`.
   - Wired `SddfOwnership.systemLayout` directly into `checkTurn` and `checked_confinement`, plus `checkTurn_refuses_dev_private`, `dragonstyle_appliance`, and `cold_outbox_refuses`.
   - Registered `lower-pancake-turn-intake-trace` alongside updated `os-dragonstyle-durable-turn` and `os-sddf-ring-ownership` in [quarry/obend-apex.toml](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/quarry/obend-apex.toml).

---

## 4. Verification Results

### 4.1 Lean 4.35 Build & `#print axioms` Audit (on `bb2`)

- `lake build Obend.Lower.Pancake.BorrowedTurn Obend.Lower.Pancake.DragonStyleShard Obend.Lower.Pancake.FfiTrace Obend.Lower.Pancake.DurableTurn Obend.OS.SddfOwnership Obend.OS.NvmeDurablePersist Obend.OS.DragonStyleAppliance`: **349/349 jobs, 0 errors, 0 warnings** in our 7 modules.
- **Zero `sorryAx`**, **zero custom axioms**, **zero `native_decide`**, **zero `Obend.Tactic.Tooth`**.
- **Exact `Classical.choice` accounting**:
  - **0 `Classical.choice`** across all newly written `Type`-valued computational extractors/encoders/decoders: `BorrowedTurn.parse`, `BorrowedTurn.parseWith`, `DurableTurn.parseFrame`, `DurableTurn.intake`, `SddfOwnership.systemLayout`, `NvmeDurablePersist.encodeSuperblock`, `NvmeDurablePersist.decodeSuperblock`, `NvmeDurablePersist.decodeRecordSectors`, `NvmeDurablePersist.recover`, `DragonStyleAppliance.envelope`, `DragonStyleAppliance.rawEnvelope`.
  - **0 `Classical.choice`** on `parseWith_eq_some_iff`, `parse_sound`, `turnIntake_positive_trace`, `fresh_commit_order`, `ring_ownership`, `machine_head`, `dev_dma_confined`, `systemLayout_refuses_dev_private`, `ring_pools16_inhabited`, `decodeSuperblock_encodeSuperblock`, `decodeRecordSectors_encode`, `rawEnvelope_injective`, `copyMem_word_frame`.
  - Theorems that transitively cite upstream `Obend.Digest.Cshake256.Fast.cshake256ByteArrayFast_eq` (`superblock_tag_binds`, `envelope_binds`), upstream `Obend.Polis.GrainPowerbox.stepPowerboxHost` (`checkTurn`, `checked_confinement`, `dragonstyle_appliance`), upstream `EmitPancake` (`DurableTurn.source`), or Lean's `omega` tactic (`parseFrame_refines`, `echo_eval_ok`, `durable_appliance`, `unbounded_generations_via_checkpoint`) report standard `[propext, Classical.choice, Quot.sound]` — still zero `sorryAx` and zero custom axioms.

### 4.2 CakeML `v3671 --pancake` & Native `powercut.c` Harness (on `bb2`)

Executed via [tests/dragonstyle/run.sh](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/tests/dragonstyle/run.sh) with [Tickets.lean](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/tests/dragonstyle/Tickets.lean) and [powercut.c](file:///Users/ember/dev/obend-wt/a6-dragonstyle-sddf-arena-and-nvme-persist/lean/tests/dragonstyle/powercut.c):

- `Emit.lean` output matches committed `durable_turn.pnk` byte-for-byte (`411` lines, `5,375` bytes).
- CakeML `--pancake` compiled cleanly to both x86-64 (`turn.S`) and AArch64 (`turn.arm8.S` → `clang --target=aarch64-linux-gnu -c` → `turn.arm8.o`):
  - `Machine: AArch64`
  - `59: 0000000000011150     0 FUNC    GLOBAL DEFAULT    2 parseFrame`
  - `60: 0000000000011160     0 FUNC    GLOBAL DEFAULT    2 turnIntake`
- `cc -std=c11 -O2 -Wall -Wextra -Werror -Wl,-z,noexecstack -Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc` built cleanly and passed:
  ```text
  3104 fault schedules passed; 40-turn variable-payload (0B/7B/99B/1024B/4096B) + 36-turn checkpoint rollover verified with cSHAKE256 superblock and zero post-boot wrapped allocations
  ```
- Every single one of the **41** `cSHAKE256` superblock tags (`gen = 0..40`) computed by C11 SP 800-185 `cSHAKE256` matched Lean's `Obend.Digest.Cshake256.Fast` tags in `tickets.bin` byte-for-byte.
- Direct `parseFrame` ABI tests verified exact offsets (`59` for `0B`/`7B`, `60` for `99B`, `62` for `1024B`/`4096B`) and refusal (`0`) on leading zeros (`"00"`, `"07"`), overflow (`"4097"`), truncation (`n - 1`), and trailing bytes (`n + 1`).
- Artifact SHA-256 hashes on `bb2:/home/build/obend-a6/lean/`:
  - `Obend/Lower/Pancake/durable_turn.pnk`: `64bfdcab0370c59e2fe4e557813915fa6ac070f7438dc8ca123b7b05547bcfb3`
  - `.lake/build/durable-turn/tickets.bin`: `70407f6ca522394cf1651abdbdeb57d682823cf073097badd803d728d395a6fc`
  - `.lake/build/durable-turn/turn.S`: `abf9db730a2040064a04022c454022ed4d5faeb7450a26b62f9ae6ed419e4d5f`
  - `.lake/build/durable-turn/turn.arm8.S`: `f0c662dbd65756df4942a80f3ed3b9ccfba7dc8b3f12d13b00b88d79310e2ec4`
  - `.lake/build/durable-turn/turn.arm8.o`: `9f65d5dc7603a7f3a4f900a0490bd350b2d7d2c4406d8b93bb8693cf808089f4`
  - `.lake/build/durable-turn/powercut`: `2d262d00b65bffe4c9fa444296fc363ca86f9a78c8dc2d94eeb41f25df60d6f6`

### 4.3 Pre-Landing `obb` Gates

All 5 mechanical gates passed with **0 errors**:
- `obb lint --repo . --strict --strict-expose --strict-harnesses`: `0 errors`, `0` findings in `Obend/Lower` and `Obend/OS` (`4` pre-existing `>4000L` monolithic-module warnings elsewhere).
- `obb cone --repo .`: PASS.
- `obb pipeline check --repo . --strict`: PASS.
- `obb apex check --repo .`: PASS — all 3 DragonStyle/Pancake apexes verified (`sorry=0, axiom=0`):
  - `os-dragonstyle-durable-turn` (`Obend.OS.DragonStyleAppliance::dragonstyle_appliance`)
  - `os-sddf-ring-ownership` (`Obend.OS.SddfOwnership::ring_ownership`)
  - `lower-pancake-turn-intake-trace` (`Obend.Lower.Pancake.DurableTurn::turnIntake_positive_trace`)
- `obb harness check --repo .`: PASS (`11/11` files, `0` issues).
