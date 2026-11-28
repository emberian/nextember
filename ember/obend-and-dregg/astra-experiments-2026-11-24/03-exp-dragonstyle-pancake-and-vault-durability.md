# Experiment 3 — Vault power-loss durability and a bounded DragonStyle shard

24 November 2026 · `exp/dragonstyle-appliance` · base `c6707b26` · Lean 4.35.0 on `bb2`

## Executive summary

| Result | Implementation and evidence |
|---|---|
| A replace could acknowledge a generation and subsequently recover zero bytes | Two kernel-checked crash images select different inodes and both recover the empty stream. The actual reader accepts a missing active block zero as an empty log. A third witness resurrects an orphan at rollover. |
| The repaired model recovers a complete generation | At rename, either old or new is readable. After the selector-parent barrier, every crash selects the new physical block image, even during partial deletion of the old tree. The theorem uses Vault’s own 65,536-byte splitter. Before append acknowledgement, previously synced bytes survive and the pending tail can contain junk. After acknowledgement, the written bytes are exact. |
| The hosted path issues real barriers and refuses ambiguous retries | Native segmented I/O passed. Injecting Linux EIO at the payload file, temp selector, and selector parent produced zero acknowledgements. In all three cases, an independent process refused another write. The temp fault included a hard link from the stale temp name to the live selector. |
| The shard executes the emitted byte loop | The real `PStmt` refines a forward copy for every admitted length. It consumes exactly one loop tick per byte. The four-cell circular ring refines FIFO transfers. A bounded wake refines repeated evaluations of that same AST and conserves each RX and TX ID. Conservation extends across driver receive/drain events and arbitrarily many wakes. |
| The hosted ABI runs | Both the donor golden and the Obend emission passed the same x86-64 executable fixture with 40 packets, four RX slots, two TX leases, a two-packet budget, and post-boot allocation traps. The Obend emission also produced an AArch64 ELF object exporting `dn_echo`. The tested host has one serialized owner. Microkit scheduling and DMA visibility remain integration work. |
| Build, trust and repository status | Final targeted build **433 jobs, exit 0**. Audited **26 exported theorems**, **0 proof holes**, **0 custom axioms**, **5 mutation checks**. Standard Lean dependencies reported across the proofs were `propext`, `Quot.sound` and `Classical.choice`. Lint, cone, apex and harness passed. Strict pipeline returned **2, UNDECLARED**, with zero obligation classes in its scan. |

### Files in the experimental worktree

All paths below are relative to `/tmp/obend-astra-wt-3`. Edits are uncommitted. The pre-existing edit to `lean/Obend/Judge/Lrat.lean` belongs to the starting tree. No changes were pushed.

| Exact path | Change |
|---|---|
| `lean/Obend/Vault/FsDurability.lean` | Created the file/name crash model, traces, proofs and mutation witnesses. |
| `lean/Obend/Vault/Log.lean` | Repaired segment, selector, generation and retained-tail writes. Added the ambiguous-writer interlock and four private C externs. Preserved the existing writer entry points. |
| `lean/Obend/Vault/Cli.lean` | Corrected the hosted durability description. Existing receipt and compaction paths already call `SegmentLog.append` and `replace`. |
| `lean/c/vault_sync.c` | Created the borrowed-file sync and opened-directory descriptor functions. |
| `lean/c/lakefile.lean` | Created a local Lake target for the position-independent C object. |
| `lean/lakefile.toml`, `lean/lake-manifest.json` | Registered the local package and library link object, plus native executable targets for the segment fixture and emitter. Lake generated the dependency manifest. |
| `lean/tests/vault/Segments.lean`, `lean/tests/vault/PowerCutBarriers.py` | Extended the existing fixture with subprocess read/append/replace commands. Created repeatable Linux failure injection and warm-reopen checks. |
| `lean/Obend/Lower/Pancake/DragonStyleShard.lean` | Created the scalar export, clock and memory proofs, fixed-ring implementation, scheduler and trace theorems. |
| `lean/Obend/Lower/Pancake/dn_echo.pnk`, `lean/Obend/Lower/Pancake/dragonstyle_shard.c` | Created the exact emitter output and the fixed-storage native shard fixture. |
| `lean/tests/metasystem/DragonStyleShardTest.lean` | Created the emitter entry point and the descriptor-loss mutation test. |

## A. What can survive a cut

**The live selector is `.obend/log`.** The temporary selector is `.obend/log.index-new`. Blocks live at `.obend/log-segments/<generation>/<index>`. The pre-experiment `appendAt` wrote through a Lean handle and called `h.flush`. On the pinned Linux runtime, disassembly of `lean_io_prim_handle_flush` shows a call to `fflush`. The temporary index used a path writer followed by rename. Neither operation established that the renamed directory entry had reached storage. [Original-path definitions and reader](/tmp/obend-astra-wt-3/lean/Obend/Vault/Log.lean:1336) · [Linux fsync contract](https://man7.org/linux/man-pages/man2/fsync.2.html)

### Three witnesses

1. **Old selector, retired target.** Begin with block zero of generation A durably containing `[7]`. Build B containing `[9]`, write the temp selector, rename it onto `log`, then remove A. Under the original ordering, allow the old selector binding to survive while the removal of A survives independently. The concrete Lean image `lost` has the old selector inode, an absent A, and a present B with its bytes intact. `Crash unbarriered lost` holds. `lost.readAll = some []`. Even saving every byte of B does not help the reader find it.
2. **New selector, missing target.** Execute the same operations. Let the new selector inode and its contents survive, let the new generation and block names revert to absent, and keep A intact. The image `dangling` again reads `some []`. Both witnesses use active index zero. In the real `sizeOf`, a missing later active block requires a complete predecessor or raises an error. A checksum on the selector cannot supply a missing directory entry.
3. **Rollover resurrects an orphan.** Start at a full predecessor with an unselected next block containing `[99]`. Truncate the orphan, flush stdio, publish its index, and cut before writing the next payload. An unsynced truncate lowers the visible length and can leave the pre-truncate bytes on disk. The crash reader gets `full ++ [99]`. The native segment fixture also exercises an orphan containing an entire otherwise valid log record. [Crash witnesses](/tmp/obend-astra-wt-3/lean/Obend/Vault/FsDurability.lean:242) · [Rollover witness](/tmp/obend-astra-wt-3/lean/Obend/Vault/FsDurability.lean:89)

### What the model and the repair establish

The specialization adapts the donor’s independent choices of post-crash name binding and file contents. A name can retain its last settled binding or one held since. A file can retain its settled prefix followed by arbitrary bytes up to its high-water mark. The model separates the selector name, temporary inode contents, generation name, block names and block data. Directory sync settles only the entries in the corresponding directory. A stable old selector, a locked single writer, distinct generation inodes and trusted successful barriers are entry conditions. The live Linux interlock provides the writer failure boundary. [Donor model and crash relation](/Users/ember/dev/dragons-net/lean/DN/News/FsModel.lean:833)

| Hosted operation | Barrier sequence in the prototype |
|---|---|
| Append inside an established block | Write the slice, flush the same `FILE *`, then `fsync(fileno(fp))`. Proceed to another block or return only on success. |
| Advance across a block boundary | Open the generation directory before altering its entries. Open/create/truncate the next block, sync its empty contents, sync the generation directory, then publish the new active index. Keep the block handle open for the payload write and sync that handle again. The predecessor’s bytes were synced before proceeding. |
| Build a generation | Under the writer lock, allocate an unused generation name. Hold directory descriptors around creation and filling. Write and sync each new block. On unwinding, sync the generation directory, `log-segments`, `.obend`, and the vault directory. Empty replacements follow this path too. |
| Publish and retire | Open the selector parent before mutation. Create the temp exclusively, write the checksummed selector, sync its writing handle, rename to `.obend/log`, then sync the already-open `.obend` descriptor. Only then enter `removeDirAll(previous)`. A crash can retain unreferenced garbage. Eventual reclamation has a different durability requirement. |
| Truncate a rejected tail | Publish the retained active index. For a partial block, sync a new temp inode before renaming it over the retained block, then sync its parent. Sync the containing directory after removing later blocks. |

**Temp-inode identity matters on retry.** The crash model permits both names of an interrupted rename to hold the same inode. Opening the old temp with truncating `.write` could then truncate the currently selected file before publication began. `writeTempSynced` first tries `.writeNew`. On `EEXIST`, it unlinks the temp name and exclusively creates its replacement. The native hard-link fixture forces this alias and observes the old selector after an injected temp sync failure. [Hosted operations](/tmp/obend-astra-wt-3/lean/Obend/Vault/Log.lean:1427) · [Failure fixture](/tmp/obend-astra-wt-3/lean/tests/vault/PowerCutBarriers.py)

The replace proofs cover arbitrary construction before rename, the interval between rename and parent sync, and cuts after the parent sync. `pruning_crash_safe` allows the entire old subtree to be arbitrary during recursive deletion. `segmented_replace_selected_image` identifies the selected directory and every block’s name and bytes with a complete old or new image produced using `SegmentLog.split SegmentLog.capacity`. `physicalImage_readAll` uses the existing `split_join` theorem to recover the original byte stream. `repaired_replace_inhabited` constructs a permitted crash for every phase and both arbitrary inputs. [Physical image theorem](/tmp/obend-astra-wt-3/lean/Obend/Vault/FsDurability.lean:310)

The append proof deliberately allows arbitrary pending tail bytes of bounded length. Claiming that every post-cut byte is a prefix of the intended write would be false in the donor model. A successful file barrier fixes the exact bytes, including length. The existing record parser and checksums still decide whether a pending tail can be replayed. The formalization projects the checksummed index to an inode choice and a tag. It omits unrelated directory names, inode reclamation and the donor’s complete operation/failure enumerator. Its logical reader does not implement every malformed-segment diagnostic. The physical-image theorem avoids relying on those diagnostics for the repaired success states. There is no machine-checked refinement from Lean IO, libc or device firmware into the crash relation.

### Same descriptor, EIO and the acknowledgement boundary

The C file helper borrows `IO.FS.Handle`, obtains its external `FILE *`, calls `fflush`, extracts `fileno`, and retries `fsync` only on `EINTR`. It leaves handle ownership with Lean. Directory helpers open with `O_RDONLY | O_DIRECTORY | O_CLOEXEC`, sync that open descriptor after the mutation, and close once in `finally`. Syscall errors become Lean IO errors. The generated 4.35 C declares one-argument helpers such as `lean_object* obend_vault_fsync_file(lean_object*)` and `lean_object* obend_vault_fsync_dir(uint32_t)`. Lake includes the C object via the Obend library’s `moreLinkObjs`. The existing Rust-facing `obend_bridge.c` has a separate build route. The handle payload representation is a pinned-runtime ABI dependency. [C seam](/tmp/obend-astra-wt-3/lean/c/vault_sync.c) · [Lake target](/tmp/obend-astra-wt-3/lean/c/lakefile.lean)

The dn donor stores the actual fd in its job state and uses that fd for writes and barriers. drorb’s hosted `commitAtomic` and append reopen a pathname for their file sync. On Linux an error may be recorded before a reopened descriptor starts observing writeback errors. The prototype keeps the writing descriptor through its barrier. [dn jobs](/Users/ember/dev/dragons-net/native/jobs.c:348) · [drorb durable store](/Users/ember/dev/drorb/Control/Durable.lean:84) · [Linux writeback error reporting](https://man7.org/linux/man-pages/man2/fsync.2.html)

| Injected failure | Read in another process on the same boot | Previous generation | Receipt and fresh retry |
|---|---|---|---|
| Append, active block zero | `oldnew` | Present | No acknowledgement. Retry refused. |
| Replacement, temp selector with a pre-existing alias | `old` | Present | No acknowledgement. Retry refused. |
| Replacement, selector parent after rename | `new` | Present | No acknowledgement. Retry refused. |

`failed_sync_refuses_retry` models sticky `Data.untrust`. The hosted implementation arms an exclusive pending directory before mutation and removes it after successful completion. Failure, including process death inside the write window, leaves it armed in the live namespace. Linux keys it to the kernel boot ID. Reads remain available. A later boot permits recovery and writing against the recovered filesystem. Other hosts use a fixed marker and require explicit recovery of an interrupted writer. This is a conservative availability tradeoff. It can fence a healthy vault after an ordinary process kill during mutation. An immediate reread can return dirty cache contents, as the first and third fault cases demonstrate. The scheme assumes one hosted filesystem and writers sharing the same boot identity and vault lock. [Writer interlock](/tmp/obend-astra-wt-3/lean/Obend/Vault/Log.lean:1442)

### ShardedWorld has the same ordering hazard

`writeFileAtomicArray` writes a sibling temp and renames it. `writeShardedWorld` creates missing content-addressed shard files, then publishes `world/root.json`. `Cli.saveCheckpoint` next publishes `.obend/checkpoint` and conditionally calls `pruneObsoleteShards`. Those publication points still lack file and parent-directory barriers. A new root or checkpoint can survive with a referenced shard missing. An old root or checkpoint can survive after the unlink of an old shard. The cache reader checks the manifest, digest keys and shard files. When a checkpoint fails its hold check, `recoverLogRead` can replay the authoritative log. The immediate failure here can therefore be a lost cache or a more expensive recovery. This experiment repaired the authoritative segment log and audited the checkpoint path. [Shard writer and pruning](/tmp/obend-astra-wt-3/lean/Obend/Vault/WorldTree/ShardedWorld.lean:2675) · [Checkpoint ordering](/tmp/obend-astra-wt-3/lean/Obend/Vault/Cli.lean:356) · [Recovery](/tmp/obend-astra-wt-3/lean/Obend/Vault/Cli.lean:494)

## B. From an exported byte copy to a bounded wake

| Seam | What ran or was proved |
|---|---|
| Concrete syntax | Both sources export `dn_echo(1 src, 1 dst, 1 len, 1 cap)` and return `4294967295` on rejection. The donor prints signed `<` throughout, with `return len` after its outer conditional. Obend retains both signed negative checks, then uses unsigned `<+` for capacity, length and loop bounds. On the accepted domain both orderings agree. Obend puts the successful return inside the accepted branch, prints `var 1 i` with explicit scope, and parenthesizes additions and loads. CakeML compiled both texts. |
| AST and memory | dn uses binary expressions, lists of statements and `storeb/loadb`. Obend uses `.seq`, a scoped `.dec`, `.while_`, `.storeByte` and `.loadByte`. `PanState.memory` maps word addresses to 64-bit words. Byte access checks `memaddrs (byte_align addr)`, selects a lane, and updates only that lane. The little-endian `ByteMemory` operations give the copy theorem a byte-level observable. Adjacent bytes can share one word. |
| Return, time and bounds | `echo_refinesClkTight` proves return length, exact memory transformer and **exactly len loop ticks** for all mapped little-endian input/output spans with `len ≤ cap ≤ 4096`. `echo_entry_inhabited` constructs a joint witness at fuel `len` for every such pair, including 4096. `echo_rejects` covers sign-bit-set arguments, cap over 4096 and len over cap, and preserves memory. The external body invocation has no modeled internal-call overhead. A `PStmt.call` additionally charges a tick. |
| Copy meaning | `copyMem_frame` preserves every byte outside the destination. `copyMem_payload` proves equality to the original source bytes for nonoverlapping spans. The body theorem also specifies the forward-copy result on overlaps. Boot allocates distinct RX and TX pools in the fixture. |
| Rings | `stepBoundedBatch` reserves a free TX slot before consuming the RX head. On success it copies the bytes, enqueues the TX descriptor with the actual length, returns the RX slot and increments the persistent observation counter. Its distinct stops are budget, idle, backpressure and invalid descriptor length. TX exhaustion preserves the RX head and the entire state. Observation counts use modulo-64-bit arithmetic. |
| Fixed storage and wakes | `FixedShard` has four-cell vectors and bounded head/count fields. `ring_take_fifo` and `ring_put_fifo` cover circular wrap. `fixedBatch_refines` proves the full fixed-ring batch projects to the FIFO specification. `runBatch` invokes `PanSem.evaluate echo.body` per reserved packet. Its result agrees with the same specification with at most `B × 4096` copy ticks. `wake_trace_ownership` covers driver RX fills, TX drains and arbitrary waves of bounded service. The trace theorem tracks ownership. Its driver memory parameter admits arbitrary updates and supplies no DMA isolation guarantee. |

The donor `drainRx` is a partial recursive drain-to-empty loop. It converts received bytes to a list, constructs a TX byte array, drops the reply on an empty TX-free ring, then recycles RX and advances observation. Each `notified` reinitializes its context and observation seed. drorb’s `sddf_full_refinement` and TX counterpart establish simulation for their ring transition systems. The donor’s C/IO shell has its own correctness boundary. Here the hosted C adapter carries one `struct shard` across wakes, uses static pools and cyclic queues, and calls the actual compiled Pancake export. It halts on a malformed head with the descriptor still owned. A driver policy for diagnosing or releasing that head is a deployment decision. [drorb IO shell](/Users/ember/dev/drorb/IoSel4.lean:198) · [drorb RX refinement](/Users/ember/dev/drorb/IoSel4.lean:412) · [dn per-ID conservation](/Users/ember/dev/dragons-net/lean/DN/Dataplane/Ring/Conservation.lean) · [Prototype scheduler](/tmp/obend-astra-wt-3/lean/Obend/Lower/Pancake/DragonStyleShard.lean:270)

The x86-64 fixture uses the donor’s four pointer/word-sized SysV arguments and 32-bit C return. It boots the Cake heap and stack once, serializes entry, and exercises slot recycling, TX backpressure, two-packet budget exhaustion, invalid lengths and actual payload bytes at lengths 0, 9, 17 and 4096. Its linked `malloc`, `calloc` and `realloc` traps abort after boot. The fixture and scalar AST operate on fixed storage. Lean’s specification lists, function-valued memory and evaluator allocate on the verification host. The C implementation of queue operations and its correspondence to the verified four-cell representation have native test evidence. No C-to-Lean translation validation or whole-image allocator proof was performed. [Native fixture](/tmp/obend-astra-wt-3/lean/Obend/Lower/Pancake/dragonstyle_shard.c)

For AArch64, CakeML emitted assembly and Clang assembled it to ELF with a global `dn_echo` function. A Microkit PD also needs the `notified(microkit_channel)` trampoline, boot-once arena mapping, channel routing, RX/TX ring indices, driver notification, and the ordering required for DMA. A host pointer must be derived from a validated shared-region offset on that path. drorb describes a Lean IO world-token trampoline for its pinned interface. The 4.35 generated C signatures are the authority for any new adapter. No seL4 image was linked or booted. The echo shard acknowledges a buffer transfer. A durable Vault receipt would additionally have to wait for storage completion. [Emitted Pancake](/tmp/obend-astra-wt-3/lean/Obend/Lower/Pancake/dn_echo.pnk) · [Source golden](/Users/ember/dev/dragons-net/tests/golden/echo.pnk)

### Porting notes

Both donor toolchains identify Lean 4.30.0. The new modules start with `module`, use `public section` for the API, and selectively use `import all` for proof bodies. Neither new module uses file-wide or per-declaration `@[expose]`. Types or definitions named in exported theorem statements need public signatures under 4.35. An early version that named private `stage` or `runBatch` in such a statement failed elaboration. The ring mutation that uses a generated match splitter works from a test module with `import all`.

The donor’s `Byte` is `BitVec 8`. The Vault model uses `UInt8` to match Vault log bytes. Pancake keeps `BitVec 64` and byte-lane `BitVec 8`, using `UInt8.ofBitVec` at the `ByteMemory.put` seam. The adapted prefix proof uses `List.IsPrefix.eq_of_length`. The fixed-ring proof uses `List.ofFn_succ_last` and `Vector.getElem_set_ne/self`. The Clock proof uses `BitVec.slt_zero_eq_msb`, `BitVec.msb_eq_decide`, `Nat.mod_eq_of_lt` and the published PanSem evaluator equations. The current simp spelling is `ite_true`. Small arithmetic proofs used `omega`; abstracting a product bound before calling it avoided recursion-depth expansion at 4096. There was no required donor `Array` lemma rename in this specialization. No global heartbeat or recursion-limit increase was required.

The donor’s checked scalar profile enforces its export namespace, at most four word parameters, allowed statements and an explicit exit. Obend’s emitter verifies printable constructs, scope, names and balanced delimiters. Actual parsing and differential execution on this export are stronger checks than delimiter balance alone. The donor checkout has no `DN/Compiler/Emit.lean` path. Its printer lives in `Syntax.lean` and its gated `emit` entry lives in `Checked.lean`. [Donor syntax and printer](/Users/ember/dev/dragons-net/lean/DN/Compiler/Syntax.lean) · [Donor checked export](/Users/ember/dev/dragons-net/lean/DN/Compiler/Checked.lean:212)

## Verification ledger

All Lean and native builds ran inside `bb2:~/obend-astra-wt-3`. Local operations edited, inspected and synced the lane files. Lake commands ran from the remote `lean/` directory. The command prefix was `SWARM_MEM_MAX=12G SWARM_TIMEOUT_SEC=S timeout --kill-after=10s 600s swarm-build` with S equal to 180 or 240. For native toolchain work, `TMPDIR` was set inside the remote build tree because the shared `/tmp` was full. No shared files or caches were removed.

| Lake arguments actually run under that prefix | Exit and observation |
|---|---|
| `lake update vaultsync` | 0. Generated the local-path manifest. |
| `lake build vaultsync/vaultSyncO Obend.Vault.Log` | 1 on the initial target. Log elaborated. Raw bundled Clang lacked its system-header configuration. The C target now uses the system C compiler and the pinned Lean include path. |
| `lake build vault-segments` | Initially 1 because putting the object at package scope duplicated symbols. At library scope, 0. The final native executable resolves all four C symbols. |
| `lake exe vault-segments .lake/build/dragonstyle-segments-1` and `lake exe vault-segments .lake/build/dragonstyle-segments-2` | 0 for both. Separate fresh directories for successive implementations. The final linked binary was also run directly against fresh fixtures. |
| `lake env lean Obend/Vault/FsDurability.lean` and `lake env lean Obend/Lower/Pancake/DragonStyleShard.lean` | During development, 1 on elaboration and proof failures. Both final direct checks returned 0, with no new-module warnings. Successful mutation diagnostics describe deliberately rejected proofs. |
| `lake build Obend.Vault.FsDurability Obend.Lower.Pancake.DragonStyleShard` | 0. |
| `lake env lean --run tests/metasystem/DragonStyleShardTest.lean .lake/build/dragon-cake/dn_echo.pnk` | 1 in the first version with a private `main`, then 1 in the interpreter on the imported emitter’s missing native symbol. The supported fixture entry uses a public `main` and Lake’s native executable. |
| `lake exe dragonstyle-emit .lake/build/dragon-cake/dn_echo.pnk` | 0. The final executable reproduced the checked-in source byte for byte. |
| `lake build Obend.Vault.FsDurability Obend.Lower.Pancake.DragonStyleShard Obend.Vault.Cli vault-segments dragonstyle-emit` | **0, 433 jobs** on the final sources. Includes the real CLI import cone and both native fixture executables. |
| `lake env lean --stdin` | 0. Imported both modules and ran `#print axioms` on every exported theorem. Final output is in `lean/.lake/build/dragon-axioms-final.log` on bb2. |

The final build log is `lean/.lake/build/dragon-final.log`. The final storage fault command was `python3 tests/vault/PowerCutBarriers.py .lake/build/dragon-eio-alias`. The final segment command was `.lake/build/bin/vault-segments .lake/build/dragonstyle-segments-alias`. Both returned 0. The fixture used fresh process opens and a fault-interposing libc shim. No hardware power interruption was performed.

CakeML v3671’s x64-64 bootstrap archive had SHA-256 `e3edd113497bf7fce443e69c70f09c3df1942849251c86ce8e44e6327ade0d3d`. It was built only in `lean/.lake/build/dragon-cake`. An initial bootstrap compile failed with ENOSPC in shared `/tmp`; using the worktree for compiler temporaries succeeded. The generated assembly references `cml_install` in this release. The test host supplies a fail-stop handler for that unused dynamic-code path. Both fixtures linked and ran after resolving that ABI difference. The tested compiler version is recorded independently of the donors’ compiler pins. [CakeML download instructions](https://cakeml.org/download.html) · [Tested bootstrap release](https://github.com/CakeML/cakeml/releases/tag/v3671)

In the remote `lean/.lake/build/dragon-cake` directory, the final native commands below each returned 0 under the same limits. The source hashes were `68fc96cfbd0a3aa15a9c5387a9fd99484285f90be01a837f720166ac29530438` for the Obend emission and `76b09af2c0dd1d3af94e662ac7540a8b2e2db1a5af1924f397ce78c484e80525` for the donor.

```sh
./cake-x64-64/cake --pancake --main_return=true <dn_echo.pnk >dn_echo.S
cc -O2 -Wall -Wextra -Werror -Wl,-z,noexecstack -Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc ../../../Obend/Lower/Pancake/dragonstyle_shard.c dn_echo.S -o dragonstyle_shard
./dragonstyle_shard
./cake-x64-64/cake --pancake --main_return=true <donor.pnk >donor.S
cc -O2 -Wall -Wextra -Werror -Wl,-z,noexecstack -Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc ../../../Obend/Lower/Pancake/dragonstyle_shard.c donor.S -o donor_shard
./donor_shard
./cake-x64-64/cake --pancake --target=arm8 --main_return=true <dn_echo.pnk >dn_echo.arm8.S
clang --target=aarch64-linux-gnu -c dn_echo.arm8.S -o dn_echo.arm8.o
```

The final mechanical gates ran on bb2 with `--repo .` from the worktree root. Strict lint reported four monolithic-module warnings and zero errors. Cone returned 0. Apex returned 0 with 314/314 registered theorems and two experimental leaf islands. Harness returned 0 with zero issues. `obb pipeline check --repo . --strict` returned 2 with zero declared, sealed or open obligation classes. An experiment-specific obligation class would add no proof here. This is an outstanding landing-gate decision.

### Exported theorem inventory

| Domain | Kernel-checked names |
|---|---|
| Append, rollover, EIO | `repaired_append_crash_prefix`, `failed_sync_refuses_retry`, `unrepaired_rollover_resurrects_orphan`, `repaired_rollover_crash_prefix`, `boundary_write_crash` |
| Replace and recovery | `unrepaired_replace_can_lose_committed`, `unrepaired_publish_dangles`, `before_rename_safe`, `repaired_replace_crash_safe`, `pruning_crash_safe`, `segmented_replace_selected_image`, `physicalImage_readAll`, `repaired_replace_inhabited` |
| Echo | `copyMem_frame`, `copyMem_payload`, `echo_refinesClkTight`, `echo_entry_inhabited`, `echo_rejects` |
| Ring, batch and trace | `ring_take_fifo`, `ring_put_fifo`, `fixedBatch_refines`, `bounded_ring_conservation`, `tx_full_preserves_rx`, `batch_exec_refines`, `batch_execution_conserves`, `wake_trace_ownership` |

The five planted mutations erased the truncate, file sync, selector-parent sync, byte store, or ownership transfer. All five rejected the stored proof. Source scanning and kernel dependency inspection found zero `sorry`, `sorryAx`, custom axioms or compiler-trust primitives in the new proof surface.

## Landing sequence for dev

1. **Land the hosted helper with the native segment and EIO fixtures.** Keep the runtime ABI check tied to the Lean toolchain. Add a clean-checkout native CLI link/run to CI and measure the cost of barriers and the per-mutation interlock. Preserve both stale-temp alias and fresh-process retry regressions.
2. **Set the durability upgrade boundary.** Establish an already-durable vault parent and one locked writer. For existing generations created by the old writer, replay and install a fresh synced generation before issuing a power-loss-backed receipt. Choose an operational recovery procedure for ambiguous interruptions on a live boot. Exercise cuts at every barrier in a disposable VM or device with controlled writeback. A cold filesystem, functioning media and truthful barriers are environmental premises.
3. **Repair the checkpoint publication chain.** Write and sync fresh shard temp inodes, publish their names and sync the shards directory. Sync and rename the root and settle `.obend/world`. Sync and rename the checkpoint and settle `.obend`. Only then prune the prior referenced set. Include a prior-root/pruned-shard cut and a replay fallback in the test.
4. **Integrate the scalar kernel and bounded scheduler as one ABI test.** Keep emitted source regeneration, donor differential vectors, signed refusal cases, byte-lane framing, fuel inhabitation, wraparound and post-boot allocation traps. Tie the four ring views to the actual driver’s validated descriptor arrays and offsets. Add completion rearming when budget exhausts with RX pending and when a TX-free notification releases backpressure.
5. **Wire the appliance turn.** Put persistent shard state in PD-global boot storage. Validate AArch64 entry, acquire/release and DMA rules under the actual sDDF ABI. Reserve an outbound reply and log capacity before admitting a committed turn. Publish its receipt only after the storage barrier reports success. Run two wakes, exhaust TX, inject a storage failure, cut power, then retry the same effect ID. Check for one recovered authorization, matching payload, and one spent effect. Resolve the strict-pipeline and apex-consumer wiring before claiming a deployed appliance guarantee.
