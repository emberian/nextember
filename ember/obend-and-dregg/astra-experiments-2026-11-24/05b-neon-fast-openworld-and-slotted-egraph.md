# Demand-Driven `obend open`, Slotted E-Graph Slot Shrinking & Symmetry, and Certified COLT Grounding

Date: 2026-11-24  
Worktree: `/Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault`  
Branch: `feat/slotted-symmetry-and-fast-openworld` (base `2e16993b`, landed commit `ac3bf976`)  
Build & benchmark host: `bb2:/home/build/obend-a5` (pinned to CPU 0 via `taskset -c 0`)

---

## Executive Summary

Closed all three documented gaps from `05-exp-colt-slotted-egraph-and-demand-vault.md` (lines 46–95):

1. **Demand-driven `obend open` over `OBWM0001` stat-cache & 1-hop citation cone** ([Demand.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/Obend/Vault/WorldTree/Demand.lean), [IndexedManifest.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/Obend/Vault/WorldTree/IndexedManifest.lean), [Cli.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/Obend/Vault/Cli.lean)):
   - At **20,000 accounts (20,200 pages)**, repeat unchanged `obend open` dropped from **1,834 ms in-process / 1,971.8 ms wall** (`14.83 MB` read, all 128 shards) down to **75.0 ms in-process / 193.6 ms wall** (**24.5× in-process / 10.2× wall speedup**, `682 KB` read, **0 / 128 shards loaded**).
   - At **20,000 accounts**, 1-page edit `obend open` (including immediate same-size edits) dropped from **2,783 ms in-process / 2,912.1 ms wall** (`14.83 MB` read, `judge 980 ms`, `other 801 ms`) down to **121.0 ms in-process / 240.7 ms wall** (**23.0× in-process / 12.1× wall speedup**, `1.39 MB` read, **6 / 128 shards loaded**, `judge 5 ms`, `land 1 ms`, `other 3 ms`).
   - **Startup floor note**: fresh-process wall time includes a **~121–125 ms** Lean 4.35 static runtime initialization floor measured on `obend --help` (`0 ms` in-process, `121–125 ms` wall) and `obend member list` (`1 ms` in-process, `121.9–126.1 ms` wall) due to `Obend.Core.Term`'s `public import Lean` (`initialize_Lean`). Actual in-process `obend open` work is **75 ms** unchanged (20k) and **8 ms** unchanged (2k).
   - Proved batch demand-update manifest agreement (`applyEditsDemand_manifest_eq_full`), non-citing page frame invariance (`remarkPage_frame_of_not_cites`, `citeReport_frame_of_not_cites`), local cleanliness settlement/problems elimination (`pageLocallyClean_settled_and_clean`), and unchanged reopen equivalence (`reopen_unchanged_eq_full`).
   - Verified end-to-end replay agreement (`obend log` prints `one world` after mixed unchanged, admitted, same-size, refused, and corrupt-root recovery turns), byte-identical incremental index maintenance (`identical_physical_bytes=8661`, `data_shards_read=1`), and zero cost/behavior regressions across `walkthrough.py` (44/44 steps), `kinds.py` (8/8 checks), and `log_lock.py`.

2. **Redundant-slot shrinking & symmetry-permutation `shape` renormalization over `Obend.Core.Term`** ([SlottedEGraph.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/Obend/SemanticKG/SlottedEGraph.lean), [HypergraphChase.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/Obend/SemanticKG/HypergraphChase.lean)):
   - Upgraded `Slotted.Closure` to maintain slotted parent maps (`Applied Nat`), subset/intersection redundant-slot shrinking (`pushShrunk` drops unused slots so `0 * x = 0` shrinks `(0 * x) + y` from arity 2 to arity 1 and `f(x, y) = g(y, z)` shrinks to arity 1), and bounded per-class symmetry permutation subgroups (`addPerm`, `canonApplied`) combined with lexicographic `rebuildEdge` + `shape` slot renormalization (`x + y = y + x` implies `g(x, x + y) ≡ g(x, y + x)` and `λx. λy. g(x, x + y) ≡ λx. λy. g(x, y + x)`).
   - Proved `shape_meaning`, `rebuildNode_meaning`, `slottedRebuild_sound`, `Graph.close_sound`, and full `Obend.Core.Term` semantics (`insertCore_eval`, `insertCore_decode_sound` via de Bruijn level `shapeAlg`, `coreClose_sound`), and updated `HypergraphChase.coreCongruenceRelation` to support subset and permuted equations.

3. **Proved `matchBodyColt_eq_matchBody` & deleted duplicate brute-force checker in `SemanticCert.lean`** ([ColtJoin.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/Obend/SemanticKG/ColtJoin.lean), [SemanticCert.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/Obend/SemanticKG/SemanticCert.lean)):
   - Proved `matchBodyColt_eq_matchBody`, `matchBodyColt_sound`, and `matchBodyColt_complete` bridging the COLT trie join matcher directly to `SkolemChaseCore.matchPatAtoms`.
   - Proved `groundWhyNotProgram_sound` connecting `groundWhyNotProgram` directly to `extractSpanBoundAtoms` and `matchBody`, enforcing duplicate-free atom dictionaries (`nodupAtomsList`), and discharging `semantic_whynot_cert_sound` (Mode B) directly from `Ranked.checkClosure` inside `checkVgrsFixpointLinear`.
   - Removed the redundant runtime checks (`allRulesSatisfiedExec`, `containsExtractedFacts`, `tgdRules.all WfRule`, `!model.contains targetAtom`) from `SemanticCert.verifyWhyNotReceipt`.

---

## 1. Benchmark Results (`compare_open.py` & `obend-demand-bench` on `bb2`, CPU 0)

Every `compare_open.py` run used `taskset -c 0` with `--samples 5` (alternating `before` vs `after` order on private copies of the seed-7 `large.py` snapshots). `before` is the pre-index baseline binary (`bench/obend-original`); `after` is the newly built `lean/.lake/build/bin/obend`.

### 1.1 20,000 Accounts (20,200 Pages — 20,000 Accounts + 200 Index Pages)

| Operation | Binary | Samples | Wall median | In-process median | Read | Wrote | Checkpoint shards | Phases `(r / j / l / w / o)` ms | Speedup (wall / in-proc) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- | ---: |
| `initialize` (cold index build) | `before` | 1 | `2,025.9 ms` | `1,898.0 ms` | `14.825 MB` | `18.1 KB` | `12.855 MB` | `958 / 60 / 59 / 1 / 820` | — |
| `initialize` (cold index build) | `after` | 1 | `4,219.5 ms` | `4,095.0 ms` | `16.741 MB` | `3,854.6 KB` | `12.864 MB` | `911 / 57 / 60 / 2,273 / 794` | 0.48× (one-time) |
| `unchanged` | `before` | 5 | `1,971.8 ms` | `1,834.0 ms` | `14.827 MB` | `18.1 KB` | `12.856 MB` | `920 / 50 / 56 / 1 / 802` | — |
| **`unchanged`** | **`after`** | **5** | **`193.6 ms`** | **`75.0 ms`** | **`0.682 MB`** | **`18.1 KB`** | **`0.009 MB`** | **`73 / 0 / 0 / 0 / 1`** | **10.2× / 24.5×** |
| `edit` (1 page, incl. same-size) | `before` | 5 | `2,912.1 ms` | `2,783.0 ms` | `14.827 MB` | `130.0 KB` | `12.856 MB` | `925 / 980 / 69 / 1 / 801` | — |
| **`edit` (1 page, incl. same-size)** | **`after`** | **5** | **`240.7 ms`** | **`121.0 ms`** | **`1.387 MB`** | **`757.5 KB`** | **`0.668 MB`** | **`102 / 5 / 1 / 12 / 3`** | **12.1× / 23.0×** |

### 1.2 2,000 Accounts (2,020 Pages — 2,000 Accounts + 20 Index Pages)

| Operation | Binary | Samples | Wall median | In-process median | Read | Wrote | Checkpoint shards | Phases `(r / j / l / w / o)` ms | Speedup (wall / in-proc) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- | ---: |
| `initialize` (cold index build) | `before` | 1 | `294.5 ms` | `172.0 ms` | `1.501 MB` | `18.1 KB` | `1.275 MB` | `91 / 3 / 5 / 1 / 72` | — |
| `initialize` (cold index build) | `after` | 1 | `521.1 ms` | `401.0 ms` | `1.696 MB` | `407.1 KB` | `1.283 MB` | `90 / 3 / 5 / 227 / 76` | 0.57× (one-time) |
| `unchanged` | `before` | 5 | `293.9 ms` | `172.0 ms` | `1.503 MB` | `18.1 KB` | `1.275 MB` | `91 / 3 / 6 / 1 / 74` | — |
| **`unchanged`** | **`after`** | **5** | **`127.1 ms`** | **`8.0 ms`** | **`0.125 MB`** | **`18.1 KB`** | **`0.009 MB`** | **`8 / 0 / 0 / 0 / 0`** | **2.3× / 21.5×** |
| `edit` (1 page, incl. same-size) | `before` | 5 | `388.2 ms` | `267.0 ms` | `1.503 MB` | `27.1 KB` | `1.275 MB` | `93 / 94 / 5 / 1 / 74` | — |
| **`edit` (1 page, incl. same-size)** | **`after`** | **5** | **`139.7 ms`** | **`20.0 ms`** | **`0.205 MB`** | **`102.8 KB`** | **`0.084 MB`** | **`12 / 6 / 0 / 2 / 0`** | **2.8× / 13.4×** |

### 1.3 Standalone Microbenchmarks (`obend-demand-bench` on `bb2`, CPU 0)

| Benchmark | Result |
| :--- | :--- |
| `check-index` (20k vault, `acct/P0017`) | `title=acct/P0017 ordinal=217 incoming=3 checked_bytes=73` |
| `index-edit` (20k vault, `acct/P0017`) | `indexed-replace 25.22 ms` vs `rebuild-all-indexes 2,113.70 ms` (**83.8× speedup**), `identical_physical_bytes=8661`, `data_shards_read=1` |
| `join 200000 colt` | `85.25 ms` (`groups=1200`, `matches=1200`) |
| `triangle 50000 colt` | `74.03 ms` (`triangles=50000`) |

### 1.4 Architecture Notes on the `openVaultDemand` Fastpath

- **Compact `ScanSummary` block (`obend.vault.index.scan.1`)**: Packs `(title, pageId, seconds, nanoseconds, size, flags)` for all pages in ordinal order plus any `nonPresentEdges` into a single cSHAKE256-authenticated binary block (~650 KB at 20,200 pages), encoded/decoded via a flat direct `ByteArray` loop with zero intermediate `Prod`/`List` allocations and incremental dirty-bucket maintenance that stays byte-identical to full rebuild (`identical_physical_bytes=8661`).
- **Single-`stat` linear walker with racy-tick protection (`scanWorkingTree`)**: Uses an explicit iterative stack and refcount-1 in-place `visited : Array Bool` array (`O(N)`). Any file whose `(mtime_sec, mtime_nsec, byteSize)` matches its recorded `FileStamp` AND differs from the checkpoint file's own `mtime` tick (`st.modified != ckMod`) is skipped with zero file read; same-tick files fall through to cSHAKE256 `FileStamp.matchesBytes` verification so immediate same-size edits inside a coarse kernel timer tick are never missed.
- **1-hop cone judging & fallback**: For `1 ≤ k ≤ 32` modified existing non-kind pages, `openVaultDemand` loads only the buckets containing `{dirty pages} ∪ {kind pages} ∪ {old + new outgoing cite targets} ∪ {1-hop incoming citers from idx.backlinks}` (6 / 128 buckets for `acct/P0017`), runs `admitOne`/`admitWrites` + `fixDangling` + `remarkInWorld` + `citeReport` on the cone (supporting both admissions and law refusals with exit status 1), updates only dirty shards + incremental index (passing the already-verified `ScanSummary` in memory to avoid double-reading it), and falls back cleanly to full `openWorld` recovery whenever the optional index is missing, corrupt, stale, on `< 32`-page vaults, or outside fastpath guards.

---

## 2. Formal Proofs, Tests & Mechanical Gates

### 2.1 New Theorems & `#tooth` Mutation Guards

- **Demand vault** ([Demand.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/Obend/Vault/WorldTree/Demand.lean)):
  - `applyEditsDemand_manifest_eq_full` (`#tooth`-guarded in [IndexedSemanticKg.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/tests/metasystem/IndexedSemanticKg.lean))
  - `pageLocallyClean_settled_and_clean` (`#tooth`-guarded)
  - `remarkInWorld_frame_of_not_cites`, `remarkPage_frame_of_not_cites`, `citeReport_frame_of_not_cites`
  - `reopen_unchanged_eq_full`
- **Slotted e-graph** ([SlottedEGraph.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/Obend/SemanticKG/SlottedEGraph.lean)):
  - `shape_meaning` (`#tooth`-guarded), `rebuildNode_meaning`, `slottedRebuild_sound` (`#tooth`-guarded)
  - `Graph.close_sound` (with subset/intersection redundant-slot shrinking and symmetry permutations)
  - `insertCore_eval`, `insertCore_decode_sound` (`#tooth`-guarded), `coreClose_sound`
  - Regression guards: `binderFixture`, `shrinkFixture` (`0 * x = 0` ⇒ `(0 * x) + y ≡ 0 + y` with arity shrunk `2 → 1`; `f(x, y) = g(y, z)` shrunk to arity 1), `symmetryFixture` (`x + y = y + x` ⇒ `g(x, x + y) ≡ g(x, y + x)` and `λx. λy. g(x, x + y) ≡ λx. λy. g(x, y + x)`), and `coreCongruenceRelation` guards.
- **COLT & Why-Not grounding** ([ColtJoin.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/Obend/SemanticKG/ColtJoin.lean), [SemanticCert.lean](file:///Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault/lean/Obend/SemanticKG/SemanticCert.lean)):
  - `matchBodyColt_eq_matchBody` (`#tooth`-guarded), `matchBodyColt_sound`, `matchBodyColt_complete`
  - `groundWhyNotProgram_sound` (`#tooth`-guarded)
  - `semantic_whynot_cert_sound` (Mode B proved directly without duplicate `allRulesSatisfiedExec` / `containsExtractedFacts` runtime passes), plus duplicate-atom rejection witness in `worldWire`.

### 2.2 Verification Gate Summary

| Gate | Result |
| :--- | :--- |
| `lake build obend obend-demand-bench metasystem.IndexedSemanticKg metasystem.VerifiableSemanticKgTest` (`bb2`) | **PASS** (0 errors, `0 sorryAx`, `0` custom axioms, `#assert_axioms_tree` clean) |
| `obb lint --repo . --strict --strict-expose --strict-harnesses` | **PASS** (0 errors; 0 findings in `Obend/SemanticKG`, `Obend/Vault`, `tests`; 4 pre-existing unrelated monolithic-module warnings) |
| `obb cone --repo .` | **PASS** (`public_meta_leaks=0`) |
| `obb pipeline check --repo . --strict` | **PASS** (`STAGE_B_SEALED`, `apex_valid=314/314`, `smuggled_sorry=0`, `smuggled_axiom=0`) |
| `obb apex check --repo .` | **PASS** (`apex_valid=314/314`, `unwired_leaf_islands=0`) |
| `obb harness check --repo .` | **PASS** (`issues=0`) |
| `tests/vault/walkthrough.py` (`bb2`) | **PASS** (`44 steps ok`, all 44 cost checks vs `COST.baseline.tsv` passed) |
| `tests/vault/kinds.py` (`bb2`) | **PASS** (`8/8 checks hold`) |
| `tests/vault/log_lock.py` (`bb2`) | **PASS** (`one world` after lock wait) |
| End-to-end 2k & 20k fault & replay tests (`bb2`) | **PASS** (unchanged, admitted, same-size, refused `rc=1`, fix-after-refusal, corrupt-root fallback, `obend log` → `one world`) |

---

## 3. Reproduction Commands (`bb2:/home/build/obend-a5`)

```bash
# Build binaries & test suites on bb2
cd /home/build/obend-a5/lean
SWARM_MEM_MAX=16G swarm-build timeout --kill-after=10s 600s \
  lake build obend obend-demand-bench metasystem.IndexedSemanticKg metasystem.VerifiableSemanticKgTest

# Paired 2,000- and 20,000-account open benchmarks (CPU 0)
cd /home/build/obend-a5
taskset -c 0 python3 lean/tools/bench/compare_open.py \
  bench/cli-before-2000/vault bench/obend-original lean/.lake/build/bin/obend --samples 5
taskset -c 0 python3 lean/tools/bench/compare_open.py \
  bench/cli-before-20000/vault bench/obend-original lean/.lake/build/bin/obend --samples 5

# Vault regression suites
cd /home/build/obend-a5/lean
python3 tests/vault/walkthrough.py
python3 tests/vault/kinds.py
python3 tests/vault/log_lock.py .lake/build/bin/obend /tmp/obend-lock-check
```
