# Experiment 3: Hands-On Prototype — Hosted Vault Power-Loss Durability (`FsModel`) & `DragonStyle` Bounded-Turn Pancake Shard (`dn_echo` + `IoSel4`)

You are running as a **write-enabled `gpt-6.2-astra` experimental engineering lane** in your own isolated git worktree:
- **Local worktree (macOS, edit & git here):** `/tmp/obend-astra-wt-3` (branch `exp/dragonstyle-appliance`)
- **Remote warm build tree (`bb2`, run ALL Lean/Rust checks here):** `bb2:~/obend-astra-wt-3` (pre-populated with a warm `[1333/1333]` `lean/.lake/build` cache!)
- **Read-only donor repositories on macOS:**
  - `/Users/ember/dev/dragons-net` (`lean/DN/News/FsModel.lean`, `lean/DN/News/JournalCrash.lean`, `native/jobs.c`, `tests/golden/echo.pnk`, `lean/DN/Compiler/*`, `lean/DN/Dataplane/Ring/*`)
  - `/Users/ember/dev/drorb` (`IoSel4.lean`, `ArenaSound.lean`, `Control/Durable.lean`)
- **Prior read-only scout to read first:** `/Users/ember/ember/obend-and-dregg/astra-bottomup-2026-11-24/03-dragonsnet-drorb-datacake-dragonstyle-c10b.md`
- **Your final report output path:** `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/03-exp-dragonstyle-pancake-and-vault-durability.md`

## Hard Operational Rules (CRITICAL)
1. **NEVER run `lake`, `lean`, or `cargo` on macOS!** All compilation and typechecking MUST run on `bb2` inside `~/obend-astra-wt-3` wrapped in `swarm-build`:
   - Sync your edits from macOS to `bb2:~/obend-astra-wt-3`:
     ```bash
     rsync -az --exclude='.git' --exclude='lean/.lake' /tmp/obend-astra-wt-3/ bb2:~/obend-astra-wt-3/
     ```
   - Typecheck a Lean file on `bb2`:
     ```bash
     ssh bb2 'cd ~/obend-astra-wt-3/lean && SWARM_TIMEOUT_SEC=180 SWARM_MEM_MAX=12G swarm-build lake env lean Obend/Vault/FsDurabilityExp.lean'
     ```
   - Or build specific modules via `lake build`:
     ```bash
     ssh bb2 'cd ~/obend-astra-wt-3/lean && SWARM_TIMEOUT_SEC=240 SWARM_MEM_MAX=12G swarm-build lake build Obend.Vault.Log'
     ```
2. **Stay strictly inside `/tmp/obend-astra-wt-3` and `bb2:~/obend-astra-wt-3`** (plus reading `/Users/ember/dev/dragons-net` and `/Users/ember/dev/drorb` strictly read-only, and writing your report to `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/03-exp-dragonstyle-pancake-and-vault-durability.md`). Never modify `/Users/ember/dev/obend`, `/Users/ember/dev/dragons-net`, `/Users/ember/dev/drorb`, or `bb2:~/obend-unified-verify`. Never run `pkill`, `killall`, `git stash`, or unfiltered `cargo test`.
3. Leave your real prototype files/edits (and optional clean local commits on `exp/dragonstyle-appliance` via `git -c commit.gpgsign=false commit -m ...`; never push) in `/tmp/obend-astra-wt-3`.

## Your 2 Hands-On Prototypes & Experiments

Read `/Users/ember/ember/obend-and-dregg/astra-bottomup-2026-11-24/03-dragonsnet-drorb-datacake-dragonstyle-c10b.md`, then implement and compile on `bb2:~/obend-astra-wt-3` (Lean 4.35!) both parts below:

### Part A: Closing `Obend/Vault/Log.lean:1411-1490` Hosted Power-Loss Durability (`FsModel` Counterexample + Repaired Sync Ordering + C FFI `fsync`)
- **Current defect:** Inspect `/tmp/obend-astra-wt-3/lean/Obend/Vault/Log.lean:1410-1495`, `lean/Obend/Vault/Cli.lean:115-140`, `lean/Obend/Vault/WorldTree/ShardedWorld.lean:2680-2720`, and compare with `/Users/ember/dev/dragons-net/lean/DN/News/FsModel.lean` and `/Users/ember/dev/dragons-net/native/jobs.c:348` (plus `/Users/ember/dev/drorb/Control/Durable.lean`):
  1. `appendAt` calls `h.flush` (userspace stdio `fflush`, NOT `fsync` on the open descriptor!).
  2. `prepareBoundary` truncates/creates block `bi`, calls `h.flush`, and calls `publish` *before* syncing block `bi` or its parent directory, and `publish` writes `log.index-new` and renames it to `log.index` without `fsync`ing `log.index-new` or `fsync`ing `.obend/`!
  3. `replace` writes the new generation `g`, renames `log.index-new -> log.index` without syncing `g`'s blocks, `g`'s directory, `log.index-new`, or `.obend/`, and immediately calls `IO.FS.removeDirAll` on `previous.generation`! Under Pillai/Bornholt crash reordering, a power cut can leave `log.index` pointing to an empty/missing generation `g` OR revert `log.index` to `previous.generation` after `previous.generation`'s files were unlinked/truncated!
- **Experiment:**
  1. Port/adapt `DN.News.FsModel` (Pillai/Bornholt crash model over hierarchical or two-level paths `.obend/log.index` + `.obend/log/<gen>/<bi>`) to **Lean 4.35 `module` syntax** inside `/tmp/obend-astra-wt-3/lean/Obend/Vault/` (e.g., `Obend/Vault/FsDurability.lean`). Note every Lean `4.30 → 4.35` change needed when porting `FsModel`!
  2. **Prove the formal power-cut counterexample (`unrepaired_replace_can_lose_committed` / `unrepaired_publish_dangles`)** in Lean 4.35 showing that modeling current `Log.publish` / `Log.replace` without file+dir `sync` barriers permits a valid `Crash` post-state where `readAll` fails or loses acknowledged bytes!
  3. **Model & prove the repaired hosted protocol (`repaired_append_crash_prefix`, `repaired_replace_crash_safe`)** in Lean 4.35:
     - Same-fd `sync` on written segment blocks before advancing selector;
     - Directory `sync` on newly created generation directory & `.obend/log`;
     - `write(log.index-new)` → `sync(log.index-new)` → `rename(log.index-new, log.index)` → `sync(.obend)` → **only after selector parent dir is settled**, unlink `previous.generation`!
     - Also check `ambiguous/untrusted sync` (`Data.untrust` after `EIO` on `fsync`): prove or show how the writer refuses to advance receipts once a barrier fails!
  4. **Prototype the actual Lean 4.35 + C FFI `fsyncFile` / `fsyncDir` wiring** in `Obend/Vault/Log.lean` (inspect `lean/c/` to see how Obend links C helpers, or prototype the exact `@[extern]` + C `fsync`/`open(O_RDONLY|O_DIRECTORY)` implementation) and compile on `bb2:~/obend-astra-wt-3`!

### Part B: `DragonStyle` Bounded-Turn Shard (`dn_echo` + `drorb` `IoSel4` RX/TX Ring) on `Obend/Lower/Pancake` in Lean 4.35
- **Context:** Inspect:
  - `/Users/ember/dev/dragons-net/tests/golden/echo.pnk` & `/Users/ember/dev/dragons-net/lean/DN/Compiler/{Checked,Emit,Syntax}.lean` & `/Users/ember/dev/dragons-net/lean/DN/Dataplane/Ring/{Lts,Conservation}.lean`
  - `/Users/ember/dev/drorb/IoSel4.lean:165-260` (`drainRx`, `sddf_full_refinement`, TX-full drop vs backpressure, `partial def`, `ByteArray` copy, `ObsState.init` per-wake bug)
  - `/tmp/obend-astra-wt-3/lean/Obend/Lower/Pancake/{PanSem,ByteMemory,CondSClk,RefinesClkPan,EmitPnk,BeltLatch}.lean`
- **Experiment:**
  1. Build a real Lean 4.35 prototype module `/tmp/obend-astra-wt-3/lean/Obend/Lower/Pancake/DragonStyleShard.lean` and compile it cleanly on `bb2:~/obend-astra-wt-3`!
  2. Inside `DragonStyleShard.lean`:
     - Represent `dn_echo` (`src`, `dst`, `len`, `cap` with bounds checks `0 ≤ len ≤ cap ≤ 4096` and byte-copy `while i < len { st8 dst + i, ld8 (src + i); i = i + 1 }`) directly in `Obend.Lower.Pancake`'s `PStmt` AST and emit Pancake source text via `EmitPnk`! Compare `Obend.Lower.Pancake`'s AST, signed/unsigned word comparisons, `ld8`/`st8` `ByteMemory` vs word-aligned `PanState.mem`, clock semantics, and emitted `.pnk` text directly against `dragons-net/tests/golden/echo.pnk`!
     - Prototype a **bounded-turn shard step** (`stepBoundedBatch` with fixed batch bound `B`, persistent shard state across wakes fixing `IoSel4.notified`'s `ObsState.init` reset, zero post-boot allocation, explicit TX backpressure without silent committed-stream drops, and RX/TX descriptor ring conservation), and prove a `RefinesClkTight` / `RefinesClkPan` + ring-conservation theorem (plus a non-vacuous `∃ s0, EntryWF P s0 ∧ s0.clock ≥ clk` inhabitation witness!) in Lean 4.35 on `bb2:~/obend-astra-wt-3`!

## Deliverable Report (`03-exp-dragonstyle-pancake-and-vault-durability.md`)
Write a thorough, concrete engineering & proof report to `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/03-exp-dragonstyle-pancake-and-vault-durability.md` covering:
1. **Executive Summary Table:** Exact files created/modified in `/tmp/obend-astra-wt-3`, exact `bb2` `lake` commands run & exit codes, `sorry`/axiom count (`0`), and theorems proved.
2. **Part A Findings (`FsModel` + Hosted `Vault/Log.lean` Power-Loss Durability):**
   - Exact Lean 4.35 counterexample trace where current `Log.publish` / `Log.prepareBoundary` / `Log.replace` loses committed state or corrupts recovery under `FsModel.Crash`, AND check whether `ShardedWorld` shard publication/pruning (`WorldTree/ShardedWorld.lean:2685`) has the exact same parent-dir / prior-root hazard!
   - Exact repaired hosted sync barrier sequence + Lean 4.35 theorem proved (`0 sorry`).
   - Exact C FFI / Lean `IO.FS.Handle` seam (note: `h.flush` only flushes `FILE*` userspace buffers; extracting `fileno(fp)` or fd-based writes so `fsync` hits the *same* open descriptor as required by Linux writeback error semantics).
3. **Part B Findings (`dn_echo` + `IoSel4` Bounded-Turn Shard on `Obend/Lower/Pancake`):**
   - Exact Lean `4.30 → 4.35` porting deltas encountered (`module` / `public section` / `@[expose]` rules, `BitVec` / `List` / `Array` / `omega` / `simp` lemma renames).
   - Exact semantic & ABI seams discovered between `dragons-net`'s Pancake dialect/emitter, `drorb`'s `IoSel4` sDDF rings, and `Obend/Lower/Pancake` (`PanSem` word memory vs `ByteMemory` `ld8`/`st8`, signed `< 0` vs unsigned `<+` word ops, function call/export conventions, AArch64 Microkit PD trampoline vs x86-64 host batch ABI).
4. **Concrete Integration Sequence for `obend` `dev`:** Step-by-step landing plan.
