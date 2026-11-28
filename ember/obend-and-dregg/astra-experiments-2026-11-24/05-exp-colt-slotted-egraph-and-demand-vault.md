# Semantic queries and demand-loaded vault checkpoints

The branch closes the semantic wire and negative-receipt seams and proves exact results for the join and demand-checkpoint operations. The 20,000-page point lookup and admitted replacement both ran within 15 ms inside the process. Standalone `obend open` still exceeds the 15 ms budget for both unchanged opens and external edits.

Commit `2e16993bc1da373dae37dafd72c3773c827a9c4b` on `exp/colt-slotted-egraph-and-demand-vault`, based on `ea68e7af`.

## bb2 measurements

Each cell gives the median of five warm-filesystem, fresh-process samples on CPU 0. The inner timer uses Lean’s monotonic nanosecond clock. The process timer includes startup and shutdown. Both implementations used the same native binary and fixtures. A replacement writes the changed shard and atomically publishes the new manifest. This table measures an already-admitted page replacement and a named lookup. The public CLI also discovers edits, judges them and records a turn.

| Pages | Operation | Implementation | Operation ms | Process ms |
|---:|---|---|---:|---:|
| 2,000 | Lookup | full | 19.271 | 117.130 |
| 2,000 | Lookup | demand | 0.753 | 97.893 |
| 2,000 | Replace | full | 20.707 | 119.327 |
| 2,000 | Replace | demand | 1.401 | 100.235 |
| 20,000 | Lookup | full | 179.724 | 282.809 |
| 20,000 | Lookup | demand | 1.922 | 101.213 |
| 20,000 | Replace | full | 193.682 | 292.351 |
| 20,000 | Replace | demand | 5.066 | 160.083 |

All ten demand samples at each size fetched one page shard. Full and demand output hashes matched for every operation and sample. At 20,000 pages the initial layout hashed to `ccc73efe6df0004ccb41a2df2681e9a1d052e9d4898e1c01cb5c0002d956dc3e` and the edited layout to `231f21e0318a6cab68dafc495c77eb28f09db4ea7af65aaba77da97c9c58043a`.

### Column probes

The left input contains 1,200 two-attribute probes with repeated prefixes. The right input has two flat columns. At 20,000 rows, all 1,200 probes match. At 2,000 rows, 240 match. Both implementations retain the input group order and duplicate multiplicities. The timed action uses `Cost.compute` to keep Lean from moving the pure join ahead of the clock.

| Right rows | Method | Join ms | Process ms | Result checksum |
|---:|---|---:|---:|---:|
| 2,000 | scan | 51.559 | 205.653 | 7464292192535178059 |
| 2,000 | colt | 0.840 | 105.855 | 7464292192535178059 |
| 20,000 | scan | 306.341 | 440.548 | 11382732306347115300 |
| 20,000 | colt | 7.362 | 121.934 | 11382732306347115300 |

### Cyclic Free Join

The plan evaluates `R(x,y), S(y,z), T(x,z)` in variable order. One variable can probe more than one relation. Each relation has the indicated row count. The scan and lazy implementations produced the same ordered triples and checksums. Values below are median operation times over three fresh processes on CPU 0.

| Rows per relation | Result triples | Scan ms | Free Join with COLT ms | Speedup |
|---:|---:|---:|---:|---:|
| 2,000 | 2,000 | 374.732 | 2.723 | 137.6× |
| 20,000 | 20,000 | 37,225.761 | 27.551 | 1,351× |

The comparison measures the repository’s scan reference on this fixture. It establishes no performance ranking against other database engines. Opening a trie creates a delayed root and an array of row IDs. Its first nonempty probe groups those rows by the first key. A child partition materializes on its first deeper probe. A memoized cursor serves later probes. The chase matcher uses the same index for predicate and arity dispatch, then checks pattern unification and substitutions.

### Public command

Each executable started from its own copy of the same real seed-7 vault. One initialization open preceded three alternating unchanged opens and edits to the same account. Every edit changed Markdown outside the executable. The command judged and recorded the resulting turn. Accounts link to two other accounts and a capped index page links to every group of 100. The fixtures had 2,020 and 20,200 total pages.

| Accounts | Operation | Original wall ms | Indexed wall ms | Indexed bytes read |
|---:|---|---:|---:|---:|
| 2,000 | unchanged | 405.00 | 423.17 | 1,536,516 |
| 2,000 | edit | 535.92 | 453.09 | 1,521,364 |
| 20,000 | unchanged | 1,987.30 | 2,021.04 | 14,860,569 |
| 20,000 | edit | 2,871.59 | 3,016.69 | 14,862,030 |

The standalone command missed the 15 ms target at both sizes. Index validation on the edited account compared its title, position, page digest, three incoming references in store order, and the 91-byte file with its nanosecond timestamp against a full checkpoint load. Both fixture sizes passed.

### Published secondary index and fault recovery

An extended `OBWM0001` checkpoint contains the original logical manifest followed by a 32-byte directory address and a format marker. The directory binds the logical manifest and references its title/stat and reverse-link blocks. Records carry page ordinal, digest of the binary page, distinct outgoing page IDs and an optional file observation (mtime to the nanosecond, byte count and content digest). Reverse lookup preserves full-store source order. The retained log commitment authenticates the logical world. The separate content addresses validate the auxiliary blocks against the directory named by the physical checkpoint. In particular, replica-local file timestamps are outside the log commitment. Old content-addressed index blocks are retained.

The point-update test changed a recorded page field, read one data shard, and compared the entire physical manifest with a fresh secondary rebuild of the same edited world. The two implementations agreed byte for byte at both sizes. The index timings are single measurements. They include writing the necessary derived blocks. The timer excludes publishing the returned replacement data shard and checkpoint, which is included in the earlier logical replacement benchmark.

| Accounts | Incremental indexed replacement ms | Full secondary rebuild ms | Identical physical manifest bytes |
|---:|---:|---:|---:|
| 2,000 | 4.045 | 75.815 | 8,659 |
| 20,000 | 13.779 | 729.976 | 8,661 |

On a private 2,000-account fixture, a same-length Markdown edit with its exact original mtime restored produced version 5, and the index validated against the full world. Replacing the derived directory block with corrupt bytes made the index checker reject it. The next unchanged open recovered the exact directory bytes, replayed zero records and passed the same full-world check.

`obend page TITLE` exposes a read-only lookup of the recorded page as JSON. It checks the head against the last log record, reads the title’s authenticated shard, and can fall back to full recovery. Missing titles return status 2. Both cases wrote zero bytes in the fixture. At 20,000 accounts, a successful standalone invocation read 185,195 bytes, spent 10 ms inside the command and took 162 ms end to end in one sample. This command reads the recorded snapshot even when the working file has unpublished edits.

### Working-tree discovery

On the same host, a warm directory enumeration plus one stat per regular file measured 5.955–6.139 ms at 2,000 files and 60.286–61.010 ms at 20,000 files. This probe excludes content reads, hashes, log recovery, judgment and output. A stat cache still needs a way to learn which paths changed. Touching a parent directory timestamp does not capture writes to the contents of existing files.

## Semantic scope

The public object wire encodes finite capability-environment bindings, all chunks and digests, grammar, dictionary, rules and the requested target. The kernel round-trip quantifies over every object. The singleton wire theorem carries a real JSON document, a predicate parameter, a dictionary result and an environment-dependent caveat through the registered decoder and judge.

Negative WFS receipts refer to an atom dictionary. The verifier computes the ground program from the actual extracted facts and TGDs, obtains the requested target’s position by looking it up, checks the ranked certificate and validates the returned model against the source facts and rules. The source TGD language has positive bodies. A regression test uses an extracted EDB fact, a rule that derives a second atom, and an absent third atom. One fixed ranked receipt certifies the third atom’s absence. Reusing it against the extracted or derived atom, or permuting its atom dictionary, fails.

The slotted graph hash-conses Core4 traversal nodes bottom-up. It represents a class application with a class identifier and an ordered parameter array. An edge distinguishes the enclosing binder from a parent formal. The rebuild theorem interprets a child in its edge-specific environment and proves equality of every emitted pair assuming valid starting representatives and consistent input nodes.

The root-store lookup theorem quantifies over every title, including absence, given availability of the canonical content-addressed shards. The edit theorem covers the canonical world resulting from `Store.setPage`. Neither theorem discharges the separate obligations for judging an arbitrary working-tree edit, repairing backlinks in Markdown, or admitting a log turn. At present the universal proof applies to the logical root. Physical secondary-index equality is checked on the two fixtures. Auxiliary rows are hints and can become stale after metadata-only file changes.

`slottedRebuild_sound` handles one congruence pass. `Graph.close_sound` extends it to the transitive union and rebuild loop. The executable query relation works on Core4 terms with equally ordered free-slot interfaces. It handles capture, renaming and permuted child applications, and preserves `fix` and `prototype` through the Core traversal. The implementation does not compute general e-class symmetry groups, shrink slot interfaces, or serve as a completeness proof for every equation admitted by a full slotted e-graph implementation.

## Remaining public-open work

`openWorld` still recovers the full store, reads working files, loads the environment and admits a reopen turn. It reports refusals and document problems, and can write other pages affected by the edit. Fast discovery needs a reliable list of changes since the verified head, including additions, deletions, renames and environment changes. Fast execution also needs a refinement from the affected-page judgment and diagnostics to the existing whole-world turn. Neither an mtime/size cache alone nor the admitted storage replacement supplies that contract. A resident journal with gap/overflow recovery and a lightweight client is one architecture to evaluate if the standalone command must retain these semantics.

## Verification

The native executable, benchmark executable and both metasystem test targets built on `bb2` under `SWARM_MEM_MAX=16G swarm-build` and a 600-second timeout. Lake reported 947 jobs. The registered query, nonempty WFS receipt, capture and slot-permutation cases, cyclic and ragged joins, and mutation guards passed. Both metasystem modules ran their axiom-tree checks. No `sorryAx` or custom axiom was found in the checked proofs.

All five mandatory `obb` gates exited successfully. Strict lint with strict expose and harness checks reported zero errors and four existing module-size warnings in GeometryCAM, Rdna2/Insts/Vector, CathedralApex and StageBInstances. The strict pipeline reported zero smuggled sorries and axioms. The apex check passed 314 of 314, with 668 of 668 modules wired through an apex or executable and zero unwired leaf islands. The harness check passed all 11 files. The cone scan reported a maximum public depth of 55 and zero public meta-import leaks.

## Reproduction

Run native builds in `/home/build/obend-a5/lean` on `bb2` under the 16 GiB cap and 600-second timeout. The native benchmark target is `obend-demand-bench`. Its `seed DIR N`, `vault DIR N full|demand open|edit` and `join N scan|colt` subcommands reproduce the storage and column workloads. Public command fixtures use `tests/vault/large.py` with seed 7, three records and empty rejoin bursts.

The host ran Linux 6.12.107 on an AMD EPYC-Milan x86-64 CPU. The public comparison used the original vault CLI saved before index integration and the final native executable, with identical private snapshot copies. Their SHA-256 binary digests were `3724450024c81b05dd3132e34beb2aff687bd73f98b0b00ea5357185ef224043` and `0c51f1dc7059ea753a1ca265a1f634cd138ffe7742dfc6b550fea350838fa656`, respectively.

From the remote worktree, use the following commands with the fixture path and binary paths supplied by the caller. Repeat with 2,000 and 20,000 accounts. Run both scan and COLT modes for the cyclic workload.

```sh
cd /home/build/obend-a5/lean
SWARM_MEM_MAX=16G swarm-build timeout --kill-after=10s 600s lake build obend obend-demand-bench metasystem.IndexedSemanticKg metasystem.VerifiableSemanticKgTest
SWARM_MEM_MAX=16G swarm-build timeout --kill-after=10s 600s taskset -c 0 python3 tools/bench/compare_open.py "$fixture" "$baseline" .lake/build/bin/obend
SWARM_MEM_MAX=16G swarm-build timeout --kill-after=10s 600s taskset -c 0 .lake/build/bin/obend-demand-bench triangle 20000 colt
SWARM_MEM_MAX=16G swarm-build timeout --kill-after=10s 600s taskset -c 0 .lake/build/bin/obend-demand-bench check-index "$indexed_fixture" acct/P0017
SWARM_MEM_MAX=16G swarm-build timeout --kill-after=10s 600s taskset -c 0 .lake/build/bin/obend-demand-bench index-edit "$indexed_fixture" acct/P0017
```

### Individual standalone wall times

Values are milliseconds in trial order. The harness alternates which binary runs first between trials.

| Accounts | Operation | Original | Indexed |
|---:|---|---|---|
| 2,000 | unchanged | 445.58, 331.89, 405.00 | 444.06, 317.76, 423.17 |
| 2,000 | edit | 617.47, 535.92, 466.01 | 479.67, 439.87, 453.09 |
| 20,000 | unchanged | 1,987.30, 2,701.88, 1,901.48 | 2,021.04, 2,027.44, 1,872.60 |
| 20,000 | edit | 4,014.17, 2,871.59, 2,819.00 | 3,016.69, 3,449.44, 2,974.16 |
