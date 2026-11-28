I read the draft's core (splice path, certifier, weave/promote, the claim check and handlers). I did not read the signature extractors, the MCP dispatch, the weave handler or the test body. Nothing was built or run; this is a read-only review.

**Verdict:** it is git-in-RAM with a tree-sitter lint attached. Worse, the one semantic signal it computes is thrown away before routing, and the claim mutex it kept is bypassable through promote.

## 1. Where it is LARP

Defects confirmed in the code, most severe first:

- **The semantic check never gates anything.** `certify_tree_transition` returns `symbol_coherent`, and every trunk-mutating call site discards it (`let (cert, _)` at `live_image.rs:1939`, `1998`, `2022`, `2422`, `2474`, `2543`). Only weave surfaces it, and weave never touches trunk. Deleting a function with 12 callers splices live as long as the file parses.
- **The 409 mutex is both a headwind and a hole.** Splice enforces claims (`live_image_api.rs:493`), but the promote handler (`:650-683`) has no claim check and no world-ownership check. `speculate: true` skips claims (`:92`), then `POST /image/promote` lands on trunk. Only the honest path is blocked.
- **Speculative worlds cannot be iterated.** `speculate: true` on an existing `target_world` hits `MustNotExist` (`:807`) and silently allocates a fresh `w_<label>_<hash>`. The only way to append to your own world is `speculate: false`, which runs the trunk claim check against a non-trunk world.
- **Weave can clobber any world.** With an explicit target it writes with `PreviousValue::Any` (`:2340`) at the vcs layer.
- **The dependent scan is O(repo) per splice and unsound.** It reads every blob, substring-filters, and builds a fresh parser per hit (`:1768-1828`), matching by bare identifier. Changing any `new` or `default` invalidates half the repo. The arity check only sees `identifier` and `scoped_identifier` callees, so `x.foo(a)` is never checked.
- **Nothing is warm or incremental.** Every parse is `parser.parse(src, None)`, and `BareHost::open` runs per request. Each splice does a full leaf snapshot, a full tree rewrite and a commit object before the outcome is known. The CAS loop repeats this up to 8 times against one global ref, then errors.
- **The LCA is homemade and capped.** It is a BFS min-distance-sum cut off at 4,096 commits (`:54`, `:865`). Every edit is a trunk commit, so a world 4,097 splices behind "shares no common ancestor". Weave also creates two-parent commits, where min-sum is not a merge base.
- **Unsupported languages are certified vacuously.** `SourceLanguage` covers Rust, TS and Python only. Lean, `Cargo.toml`, SQL and lakefiles hit `continue` (`:1685`) and come back `syntax_clean: true`.
- **The merge is plain line merge.** `conflict_algebra.rs:1` says so; the "hunk/symbol merge" comment at `:1986` oversells it. Two agents appending functions at EOF, or adding `use` lines at the same spot, clash and fork.
- **Worlds never move.** There is no GC, rebase or percolation anywhere in `sig-vcs/src`. Syntax-invalid edits are persisted as worlds instead of being returned to the caller.
- **A better graph already exists and is unused.** `sig-analyze/src/semantic_cone.rs` has an oxc-resolved `SymbolModuleGraph`, but the dependency runs `sig-analyze → sig-vcs`, so the draft reimplemented it as an identifier grep.

The file has one test function for 2,889 LOC.

## 2. Load-bearing primitives

**Definitions as keyed structure, with files as a projection.**
- **Key:** `DefKey = (package, module path, namespace, name, impl-header hash)`.
- **Module:** an import set, a map `DefKey → {sig_hash, body_hash, text}`, and order anchors. Struct fields, enum variants and impl methods are nested maps.
- **Merge:** a keyed 3-way map merge, with line diff only inside a single body. Import adds are a set union, and sibling adds commute.
- **Real conflicts:** only same-key `SetBody × SetBody` and same-key `AddDef × AddDef`.
- **Limit:** Lean declarations, Python and TS module-level statements, and `macro_rules!` are order-sensitive. Those are sequences with dependency edges and commute only when no path connects them. A design claiming everything commutes is the same LARP.

**Conditions and restarts instead of 409 or fork.**
- Edges are `uses(def → def, Sig | Body)`. A body change invalidates only test cones. A signature change mints an obligation per dependent site: cause, site, status and restarts.
- Agent A's signature change is accepted immediately into A's world, and A is never frozen.
- Agent B's new call to the old `foo` lands on trunk fine. The continuous join then shows A a 13th obligation within milliseconds.
- The restart that keeps trunk buildable is Unison's move translated to files: land the new `foo`, keep the old one as `foo_v1`, and mechanically rewrite callers to `foo_v1`. Migration becomes non-blocking debt.
- That rewrite needs resolved references. oxc gives this for TS today; Rust needs rust-analyzer.

**Worlds as floating overlays.**
- A world is `(trunk epoch, ops)`, and its tree is `apply(ops, trunk_now)`.
- On each trunk advance, only worlds whose `DefKey` footprint or read-set intersects the delta are re-merged, and their status is pushed as an event.
- The commit condition is Warth's: none of the signatures my bodies read have changed. That replaces both line clash and path-glob claims; claims become advisory intent.
- `W_A ⋈ W_B` is computed only for worlds sharing keys, via a `DefKey → worlds` index.
- Git commits become periodic checkpoints for toolchains, not the write path.

**Tiered certification with watermarks.**

| Tier | Latency | What runs | Blocks the agent? |
|---|---|---|---|
| T0 | sub-ms to ms | cached parse by blob oid, keyed merge, sig/body classification, read-set check | yes |
| T1 | 10–500 ms | name resolution over the cone (oxc for TS, module-tree resolution for Rust, reporting `Unknown` for globs, macros and trait methods) | yes |
| T2 | seconds | warm type checker on an overlay | no |
| T3 | async | tests selected by reverse cone, cached by `(test DefId, transitive body-closure hash)` | no |

Trunk carries three watermarks: `optimistic`, `typed` and `tested`. A late red raises a condition on the edit, with invert-op or fix-forward as restarts. The `ReleaseGate` to `main` reads `tested`, so governance becomes a pointer advance.

No architecture makes a rustc typecheck take milliseconds; the gain is that nobody waits on it. The 70% figure is unmeasured, so instrument time-to-land versus time-waiting before and after.

## 3. Delta for slot-8

**(a) Delete or fix now**
1. Remove the path-glob rejection from the splice path and keep the fence-token check. Add ownership or capability checks to promote and weave.
2. Delete the bare-identifier scan and the arity heuristic, and gate trunk on the resolved index from (b). Do not wire the current signal into routing; it is too noisy.
3. Fix the `speculate` / `target_world` semantics so owned worlds append.
4. Return syntax-invalid edits as a 422 condition, persist nothing, and drop `ForkReason::SyntaxInvalid`.
5. Give the certificate a per-path `tier`. Unknown languages report uncertified, not clean.
6. Delete the homemade LCA. I believe gix ships a merge-base and a path-local tree editor; check the pinned version before relying on either.
7. Make the "incremental millisecond", "hunk/symbol merge" and "<5ms" doc claims true or delete them. Split the single test into one toothed test per property.

**(b) Buildable now, about 1,500 LOC**

| Order | Piece | Size | What it does |
|---|---|---|---|
| 1 | `sig-vcs/src/defgraph.rs` | ~400 | Extracts modules into keyed defs with sig/body hashes and import sets, plus `render`. |
| 2 | `sig-vcs/src/def_merge.rs` | ~300 | Keyed 3-way merge, replacing the file-level merge inside `merge_commits_in_memory` in place for supported languages. |
| 3 | `sig-vcs/src/image_index.rs` | ~300 | Blob-oid-keyed cache of defs and references with a reverse map, behind a `DependentResolver` trait. |
| 4 | Obligations | ~200 | Derived from sig-changed defs × reverse index, persisted through the existing `apply_command_with_records`. |
| 5 | Overlay worlds and percolation | ~300 | Footprint-indexed re-merge on trunk advance, with status events. |

- **`defgraph.rs` tooth:** every `.rs`, `.ts` and `.py` file in sig-v2 round-trips byte-identically, or the module is marked opaque and falls back to line merge.
- **`def_merge.rs` teeth:** EOF appends merge, same-line `use` adds merge, a same-name add conflicts, and body × sig merges with an obligation.
- **`image_index.rs` wiring:** sigd wires the trait to the `SymbolModuleGraph` in `sig-analyze`, which respects the crate direction.
- **Storage:** worlds can stay encoded as CAS-rebased refs for now.

Items 1 and 2 are self-contained and remove most false clashes on their own. None of (b) may claim type-correctness.

**(c) Needs warm daemons on worker boxes**
- **Rust:** rust-analyzer driven over LSP with in-memory `didChange` overlays, so there is still no checkout. Use one trunk daemon with transient world overlays, because per-world instances cost gigabytes each.
- **TypeScript:** `tsserver` or `tsc --watch`.
- **Lean:** the Lean server, which is already a per-declaration incremental elaborator and the best fit of the four.
- **Python:** pyright.
- **T3:** execution with closure-hash caching.

Placement has to follow `~/swarm` and the `swarm-build` memory caps.
