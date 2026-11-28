# Astra Deep-Craft Obend Build O-A5: Beyond-SOTA `SemanticKG` (`COLT` Lazy Tries + Binder-Native Slotted E-Graphs + `SemanticCert` Weld) & Demand-Loaded `OBWM0001` Vault (`<15ms` Open/Edit)

You are working in isolated git worktree `/Users/ember/dev/obend-wt/a5-colt-slotted-egraph-and-demand-vault` on branch `exp/colt-slotted-egraph-and-demand-vault` (based on `dev @ ea68e7af`).

## Hard Rules (`GEMINI.md`, `~/dev/obend/AGENTS.md`, `~/swarm/RULES.md`)
- **NEVER run `lake`, `lean`, `cargo`, or `rustc` on macOS!**
- Build & benchmark on `bb2` (`/home/build/obend-a5`, copying `.lake` without `-l` hardlinks!) under `SWARM_MEM_MAX=16G swarm-build`, enforce `obb lint --strict --strict-expose` (`0` errors, `0 sorryAx`, `0` custom axioms, no `List UInt8` cons-list byte slop!), and commit cleanly with zero internal model/swarm codenames.

## Context & Architectural Gap (`~/ember/` Primary Dossiers)
Read these three files first:
1. `/Users/ember/ember/obend-and-dregg/astra-bottomup-2026-11-24/02-vault-semantickg-polis-epiphany-sel4-chain.md` (lines 1–25: `SemanticCert.lean:1016` empty wire decoder + unbound `WFS` `targetAtomId` + `ShardedWorld` 128-bucket scan & `WorldTree` 256-chunk materialization!)
2. `/Users/ember/ember/literature-2026-11/r4-dbsp-lionsos-durable-os-egglog-proof-repair.md` (Free Join + COLT Lazy Tries SIGMOD '23, Slotted E-Graphs PLDI '25, and Noria-on-CAS `OBWM0001` Merkleized demand index!)
3. `/Users/ember/dev/obend/review/VAULT-PERF-RESULTS.md` (lines 1–75: why 20k-page open takes `2,700ms` and 1-page `ShardedWorld` edit spends `1,101ms` reading all 128 shards to rebuild `NameIndex`/`BacklinkIndex`!)

## Mission: Cure the `SemanticCert` / `Vault` Seams AND Land Beyond-SOTA `COLT` + Slotted E-Graphs + `<15ms` Demand Vault
1. **Close the Real `SemanticKG` Semantic Seams (`Obend/SemanticKG/SemanticCert.lean`, `Databank.lean`, `HypergraphChase.lean`)**:
   - Fix `SemanticCert.lean:1016` where the public wire object decoder hardcoded empty chunks, dictionary, and grammar rules — implement real round-trip decoding (`decode_encode_semanticKgObj`) and prove a non-empty end-to-end verified query!
   - Fix `SemanticCert.lean:412-425`: bind the WFS negative-receipt `targetAtomId` to the extracted facts, rules, and requested `targetAtom` (and bind `databankFromWorld` chunks to real `World` page openings!).
2. **Beyond-SOTA `COLT` Lazy Tries + Slotted E-Graphs (`Obend/SemanticKG/` — e.g. `ColtJoin.lean` & `SlottedEGraph.lean` wired into `HypergraphChase.lean` / `Core4`)**:
   - Implement **Free Join + COLT (Column-Oriented Lazy Tries, Wang et al. SIGMOD '23)** over flat `Array` columns where trie levels materialize lazily only when probed (`0` upfront trie construction on unprobed branches!), proving exact join-set equivalence (`coltJoin_eq_relationalJoin`) and benchmarking the speedup on `bb2`!
   - Implement **Binder-Native Slotted E-Graphs (`PLDI '25`)** with explicit named parameter slots on e-classes + partial slot bijections on e-node children so $\alpha$-equivalence over `Core4` open-recursive/lambda terms (`lam`, `fix`, `prototype`) is built into canonicalization without de Bruijn shift explosion, proving congruence/soundness (`slottedRebuild_sound`)!
3. **Demand-Loaded `OBWM0001` Merkleized Index + Working-Tree Stat Cache (`Obend/Vault/WorldTree/ShardedWorld.lean` & `Obend/Vault/Store.lean`)**:
   - Embed a compact Merkleized `(Title -> BucketId × PageDigest)` + reverse-backlink directory + `(mtime_ns, size, contentDigest)` stat-cache shard inside the `OBWM0001` world manifest so:
     1. Opening an unchanged 20,000-page vault or editing 1 page loads **only the 1–3 touched bucket shards** (`O(|Δ|)` I/O instead of deserializing all 128 shards!),
     2. Prove exact observational agreement (`openDemandWorld_getPage_eq_openFullWorld` & `applyEditDemand_root_eq_full`), and
     3. Benchmark real wall-clock `ms` before vs. after on `bb2` (`2,000`-page / `20,000`-page fixture)!
4. **Verify & Report**:
   - Compile & test on `bb2` (`0 sorryAx`, `0` custom axioms, `obb lint --strict --strict-expose` clean), commit cleanly on `exp/colt-slotted-egraph-and-demand-vault`, and write a full benchmarked report to `/Users/ember/ember/obend-and-dregg/astra-experiments-2026-11-24/05-exp-colt-slotted-egraph-and-demand-vault.md`!
