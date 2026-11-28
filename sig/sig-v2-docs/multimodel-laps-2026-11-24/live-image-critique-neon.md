## 1. Cold-Eyed Critique: Why `slot-8` Is "Faster Git-in-RAM LARP," Not a Live LISP-Machine Image

The `slot-8` draft ([live_image.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs), [live_image_api.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs)) successfully removes `git` subprocess spawns and working-tree checkouts. **That is all it does.** Architecturally, it is still a stateless, batch-oriented, line-diffing Git RPC wrapper wearing Smalltalk/LISP vocabulary.

### 1.1 Zero Resident Image — Stateless Disk Re-Serialization on Every Call
Look at [state.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/state.rs#L34-L97) and [live_image_api.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L519-L523): **`AppState` holds zero resident image state.**
- Every `splice`, `weave`, `promote`, and `GET /image` opens a cold `BareHost::open(&bare_dir)`, flattens the entire repo tree into a `BTreeMap<String, (EntryMode, ObjectId)>`, and throws it away when the request finishes.
- On a single rebased splice ([live_image.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1892-L2056)), the code snapshots the entire repo tree **5 separate times** (`base_files` at L1892, `base`/`ours`/`theirs` inside `merge_commits_in_memory` at [conflict_algebra.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/conflict_algebra.rs#L178-L180), and `live_tip_files` at L2021) and rewrites **every directory tree object in the repo** twice via recursive `write_gix_directory_tree` ([bare_host.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/bare_host.rs#L1351-L1394)).
- Worse: `dispatch_mcp_splice_edit` ([live_image_api.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L955-L984)) calls `splice_inbound_edits` **synchronously on the Tokio async executor thread** without `spawn_blocking`, stalling the HTTP/WS reactor during ODB reads and `tree-sitter` parses.

### 1.2 `O(repo)` and `O(W × repo)` Scaling Bombs Sold as a "Millisecond Certifier"
- Inside `certify_tree_transition` ([live_image.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1763-L1829)), *any* signature change or removal loops over **every blob in `after_files`**, decompresses it from the Git ODB, substring-scans for the bare identifier (`src.contains(ident)`), instantiates a fresh `tree_sitter::Parser`, and reparses the file from scratch. Touching a common name (`new`, `run`, `parse`, `get`) reparses half the repository synchronously inside a CAS retry loop (`MAX_CAS_RETRIES = 8`).
- Even worse: `GET /image` calls `inspect_live_image` -> `summarize_world` ([live_image.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2085-L2183)) on `trunk` and **every** `refs/sig/worlds/*` ref, and **each** call invokes `certify_tree_transition` (L2113) + `compute_divergence_and_lca` (up to 4,096 commit walks × 2). With 20 speculative worlds on a 2,000-file repo, a single `GET /image` reads and parses **40,000+ blobs**.

### 1.3 Naming-Is-Faking in the Certifier: `symbol_coherent` Is Computed and Thrown in the Trash
- Look at [live_image.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1939), [L2022](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2022), [L2422](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2422), [L2474](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2474), and [L2543](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2543):
  ```rust
  let (cert, _) = certify_tree_transition(...)?;
  ```
  **Every single trunk splice and `promote_world` path discards `symbol_coherent` with `_`!** If Agent A deletes `pub fn compute_alpha` or changes its arity while 12 callers still invoke the old signature, `splice_inbound_edits` happily returns `SplicedLive`, advances `refs/sig/image/trunk`, and **silently breaks the build for every other agent.**
- Even if it weren't discarded, the static check itself is broken theater and ignores organs already built in this workspace:
  - **Ignores `sig-analyze`:** [crates/sig-analyze/src/semantic_cone.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-analyze/src/semantic_cone.rs#L78-L88) *already* implements `oxc_parser` + `oxc_semantic::Scoping` + ECMA-262 barrel re-export peeling (`SymbolModuleGraph`), plus SQL privilege/tenant and Axum↔SDK↔CLI route checks. `slot-8` ignored it completely and wrote a bare-identifier `tree-sitter` grep ([live_image.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1559-L1583), [L1718](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1718)) with zero import/module scoping.
  - **False positives & false negatives in Rust extraction:**
    - `collect_rust_sigs` ([L1355-L1394](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1355-L1394)) flattens `mod_item` into the parent map (`mod a { fn f() }` overwrites `mod b { fn f() }`) and ignores `trait` on `impl_item` (`impl From<A> for X::from` overwrites `impl From<B> for X::from`).
    - For `struct_item`, `enum_item`, and `trait_item` ([L1323](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1323)), the "signature" is the entire normalized AST text — so editing a doc comment or default trait method body triggers a false breaking-signature alert and an `O(repo)` rescan.
    - `has_rust_call_arity_mismatch` ([L1587-L1635](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1587-L1635)) only inspects `call_expression` (misses all `method_call_expression`s), only checks `SymbolKind::Function` (misses all `SymbolKind::Method`s at [L1744](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1744)), and matches by unscoped bare name across unrelated modules.
    - `ReplaceSymbol` ([L1060-L1111](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1060-L1111)) replaces only the `function_item` line span from `parse_top_level_symbols` — in `tree-sitter-rust`, `///` doc comments and `#[derive(...)]`/`#[inline]` attributes are **sibling nodes**, so `ReplaceSymbol` leaves orphaned or duplicated attributes above the function!
  - **Silent green on unparsed languages:** [footprint.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/footprint.rs#L21-L42) only knows `.rs`, `.ts/.tsx/.js`, `.py`. For `.lean`, `.sql`, `.toml`, `.json`, `check_source_syntax` ([L1178-L1187](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1178-L1187)) returns `vec![]`, which certifies arbitrary garbage as `syntax_clean = true`.
  - **Paren-balancing is not semantic certification:** `let x: u32 = "nope"; nonexistent(1, 2);` passes `tree-sitter` with `syntax_clean = true` and splices straight to `trunk`.

### 1.4 Line-Based 3-Way Diff Still Fails on Every Real Multi-Agent Hotspot
Look at [conflict_algebra.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/conflict_algebra.rs#L112-L120):
> *"Insertions at the same boundary conflict."*

The `slot-8` tooth test ([live_image.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2629-L2685)) only passes because `compute_alpha` and `compute_beta` **already existed** separated by untouched lines and the two agents only mutated bodies inside existing lines. The moment two concurrent agents do normal parallel feature work:
- add two `use` / `import` lines at the top of a file,
- append two new sibling functions at the bottom of a file,
- add two fields to a `struct` / two variants to an `enum` / two `.route(...)` registrations / two `[dependencies]` in `Cargo.toml`,

line-based `imara-diff` hits same-boundary insertion conflict -> `ConcurrentClash` -> forks a stale world.

### 1.5 "Multiverse" = Orphan Feature Branches That Rot Silently
- **Zero forward percolation:** Forked `refs/sig/worlds/*` refs stay pinned to `base_oid` while `trunk` moves on. Nothing re-evaluates them as `trunk` advances.
- **Zero continuous shadow-joins ($W_A \bowtie W_B$):** You never discover that $W_A$ and $W_B$ clash — or that $W_B$ *fixes the caller broken by $W_A$* — unless someone manually invokes `POST /image/weave` with an explicit pair.
- **Orphan ref leak on iterative editing:** When an agent edits an existing `target_world` and hits a syntax error ([L1947](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1947), [L2031](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2031)) or clash ([L2005](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2005)), `allocate_fork_world_ref(..., None, ...)` ignores `target_world` and mints a **brand-new random `w_<run>_<salt>` ref every time**. Five draft iterations leak five disconnected refs.
- **Broken DAG LCA:** `compute_divergence_and_lca` ([L850-L923](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L850-L923)) picks `argmin(da + db)` over BFS distances. On a DAG with merge commits (which `weave_worlds_as` and `promote_world` themselves create!), `min(da + db)` is **not** guaranteed to be a maximal common ancestor (true merge-base) — it can select a stale ancestor and resurrect deleted code during 3-way merge.
- **Zero GC / TTL / lineage tracking.**

### 1.6 The `409 scope_conflict` Mutex Trap + Telemetry Lies in `live_image_api.rs`
- `enforce_active_scope_claims_for_edits` ([live_image_api.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L59-L183)) hard-rejects `!speculate` splices with **`HTTP 409 scope_conflict`** whenever *any* other run holds an overlapping path glob in `ClaimTable` — completely re-imposing a coarse file-level write lock in front of the live image!
- Ironically, neither `post_weave_image_handler` ([L570](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L570)) nor `post_promote_image_handler` ([L650](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L650)) calls `enforce_active_scope_claims_for_edits` or `enforce_mcp_claim_fence`, so `splice(speculate=true)` -> `promote("trunk")` trivially bypasses the lock anyway. It provides zero security and 100% governance friction.
- `record_live_image_event` ([L262](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L262), [L288-L308](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L288-L308)) stamps fake `CheckpointKind::IsolatedWorktreeExact` (no worktree exists), stuffs `added_symbols.len()` / `removed_symbols.len()` into `insertions` / `deletions` (line-delta fields!), and hashes wall-clock `now` into `cone_blake3_hex`.
- **Zero query / mental-simulation surface:** There is no way for an agent to trace `WHO-CALLS`, read a resolved `DefKey` + its callers, or dry-run `"what breaks if I splice this?"` against the resident image. It only built write verbs, completely missing the read/trace half of a LISP machine.

---

## 2. Counter-Design: Load-Bearing Primitives of a Real Live Repo Image & Multiverse Juggler

Polyglot repos (Rust, TypeScript, Lean 4, Python) still compile from files/modules via external toolchains (`rustc`, `tsgo`/`tsc`, `lake`, `pyright`). A genuine Live Image for `sig-v2` does **not** pretend Rust is Smalltalk bytecode; it maintains a **persistent, definition-indexed, incrementally certified program graph in RAM** whose **canonical serialization** is a bare Git tree (`refs/sig/image/trunk`) and whose **speculative deltas** are Warth-style Worlds with asynchronous warm-compiler backing.

```mermaid
flowchart LR
    Edit["Inbound Edit / Probe<br/>(DefEdit, ImportDelta, Snippet)"] --> T0["Tier 0 (<1ms)<br/>Jail + Incremental AST<br/>BlobOid->ParsedModule"]
    T0 --> Alg["Algebraic Merge<br/>Import Lattice + DefKey Map<br/>+ Container Slots"]
    Alg --> T1["Tier 1 (<5ms)<br/>Resident SymbolIndex<br/>(oxc + Rust/Py/Lean)<br/>+ sig-analyze Cone"]
    T1 -->|Clean & Coherent| Trunk["Live Trunk Image<br/>(RAM Graph + O(depth) Git Commit)"]
    T1 -->|Condition Signaled| Restart{"Restart Protocol"}
    Restart -->|CoexistWithAdapter / MechanicalCascade| Trunk
    Restart -->|OpenObligation / Clash / Draft| World["Warth World Node<br/>(Structured Delta + Roaring DefMask)"]
    Trunk -->|Forward Percolation<br/>Reverse Locus Index| World
    World <-->|Continuous Shadow-Join<br/>W_A ⋈ W_B| Lattice["Synergy & Clash Matrix"]
    Trunk -.->|VFS didChange Stream| T2["Tier 2 (50ms-1.5s)<br/>Warm LSP Daemons<br/>(ra / tsgo / lean --server / pyright)"]
    World -.->|VFS didChange Stream| T2
    Trunk -.->|Cone-Filtered Tests| T3["Tier 3 (2s-60s)<br/>sig-exec Sandbox -> ReleaseGate -> main"]
```

### 2.1 Definitions, Module Structure & Commutative Algebra (Fixing Line-Diff Collisions)

Hold a resident `LiveRepoImage` per `(ws_id, repo_id)` in `AppState`, backed by a global immutable **`BlobOid -> Arc<ParsedModule>`** cache. Every file is parsed **once per unique blob hash** into typed structural slots:

1. **Disambiguated `DefKey` (Canonical Definition Identity):**
   - Rust: `(path, mod_scope, DefKind, trait_opt, type_opt, name)` — e.g. `src/foo.rs :: mod inner :: impl<Display> for Bar :: fmt`. Two `mod`s or two trait `impl`s never collide.
   - TypeScript/TSX: extracted via **`oxc_parser` + `oxc_semantic`** (already in `Cargo.toml`!) with `SymbolId` binding resolution.
   - Python: `(path, class_scope, def_name)`.
   - Lean 4: `(path, namespace_scope, DeclKind, name)` (`def`/`theorem`/`lemma`/`structure`/`inductive`/`class`/`instance`).
   - **Attached Trivia Rule:** Each `DeclItem`'s byte span *owns* its immediately preceding doc comments (`///`, `/** */`, `/-- -/`) and attributes/decorators (`#[...]`, `@...`). `ReplaceSymbol` never orphans or duplicates attributes.

2. **Early-Cutoff Signature/Body Firewall (`HeaderHash` vs. `BodyHash`):**
   - Every `DeclItem` computes two BLAKE3 hashes over **comment-stripped, whitespace-normalized AST slices**:
     - `header_hash`: visibility + generics + parameter types/names + return type + `where` clauses (for `struct`/`enum`: field names/types/visibility and variant shapes, *not* doc comments; for `trait`: method signatures, *not* default method bodies).
     - `body_hash`: implementation block only.
   - **Load-bearing invariant (Salsa early-cutoff):** If an edit only changes `body_hash` (and doesn't change the set of exported `DefKey`s), **downstream reverse-dependency checks are `O(0)`** — zero callers can be signature-invalidated.

3. **Three-Tier Commutative Merge Algebra:**
   - **Tier 1 — Path-only Merkle tree patch (`O(depth × |Δpaths|)`):** Untouched subdirectories keep their existing Git tree `ObjectId`s directly instead of re-flattening and re-writing the whole repo tree.
   - **Tier 2 — Structured AST/Container Merge (inside a file touched by both sides):**
     - **Import Join-Semilattice:** Parse `use` / `import` / `from ... import` headers into a normalized set of `(source_module, symbol, alias, kind)`. 3-way merge is standard set 3-way algebra: `(base ∪ adds_A ∪ adds_B) \ (dels_A ∪ dels_B)`, emitted canonically sorted. Concurrent imports **always commute**.
     - **`DefKey` Map Merge:** Top-level (and `impl`-block) declarations merge as a map keyed by `DefKey`. Agent A appending `fn foo()` at EOF and Agent B appending `fn bar()` at EOF **commute cleanly** (deterministic ordering: preserve base order, interleave new keys sorted by `DefKey` at their insertion anchor).
     - **Commutative Container Slots:** Named `struct` fields, `enum` variants, TS `interface` properties, `Cargo.toml` / `package.json` dependency tables, and keyed router tables merge by key (adding `field_a` and `field_b` to `struct Config` commutes cleanly and instead emits a *semantic* `StructFieldAdded` condition for literal constructors!).
     - Only if both sides mutate the **same `DefKey`** do we run `imara-diff` scoped *only* to that declaration's byte span; a clash emits a structured `DefConflict { path, def_key, ours, theirs }`.
   - **Tier 3 — Unstructured text fallback:** `imara-diff` Histogram 3-way merge for prose/markdown/arbitrary blobs.

4. **Incremental Reverse-Dependency Index (`O(|Δfiles|)` update, `O(deg(def))` lookup):**
   - Resident `SymbolIndex` maps `DefKey -> BTreeSet<CallSite { caller_path, caller_def, kind, arg_count_opt, span }>`.
   - On any edit modifying $\Delta F$: retract edges previously emitted by $\Delta F$, re-extract imports/exports/resolved-calls **only** for $\Delta F$, insert new edges.
   - For TS/JS: reuse `sig-analyze::semantic_cone` per-module extraction (`oxc_semantic::Scoping` + barrel `export *` peeling).
   - For Rust: maintain per-crate `mod` tree + per-file `use` alias table so `a::parse` and `b::parse` resolve to distinct `DefKey`s, and track both `call_expression` and `method_call_expression` arities.
   - **Result:** Caller impact lookup drops from `O(repo)` blob decompression to an **in-memory `BTreeMap` lookup (~20µs)**.

---

### 2.2 LISP-Machine Conditions, Restarts & Unison-Style Coexistence / Open Obligations

**Hard Trunk Invariant:** `refs/sig/image/trunk` MUST stay syntactically valid *and* Tier-1 symbol-coherent at all times. You never poison `trunk` with broken signatures (fixing `slot-8`'s `_ = symbol_coherent` bug), AND you never freeze Agent A or Agent B behind a lock.

When Agent A changes `fn compute_alpha(x: i64)` to `fn compute_alpha(x: i64, ctx: &Ctx)` while 12 callers (and Agent B!) still invoke the 1-arg signature, Tier-1 certification signals a **typed `Condition`**:

```rust
pub enum ImageCondition {
    SignatureDrift {
        def: DefKey,
        old_sig: String,
        new_sig: String,
        arity_delta: Option<(usize, usize)>,
        broken_callers: Vec<CallSite>,
    },
    SymbolRemoved { def: DefKey, dangling_callers: Vec<CallSite> },
    StructShapeChanged { ty: DefKey, added_fields: Vec<String>, literal_sites: Vec<CallSite> },
    CrossLayerSurfaceBreak { rule_id: String, detail: String, file: String, line: u32 },
    ConcurrentDefClash { def: DefKey, peer_actor: String, peer_world: String },
    SyntaxIncomplete { path: String, spans: Vec<SyntaxErrorSpan> },
}
```

Instead of aborting with HTTP 409 or silently breaking `trunk`, the caller (or workspace policy) selects a **Restart**:

1. **`Restart::CoexistWithAdapter { adapter_body }` (Unison-Style Dual-Version Coexistence on Live Trunk):**
   - When a backwards-compatible bridge exists (default argument, `Option::None` for a new struct field, wrapper calling new signature): the image splices **both** the new definition (e.g. `compute_alpha_v2` or new arity) and a `#[deprecated(note = "sig-obligation:ob_42")]` forwarding shim under the old name onto `trunk` atomically — **trunk stays 100% buildable and runnable immediately.**
   - Simultaneously registers an **`OpenObligation { id: "ob_42", target_def, remaining_callers: [12 sites], cleanup_shim }`** on the live image.
   - If Agent B adds a 13th call to the deprecated v1 signature, `sig_splice_edit` succeeds on `trunk` *and* returns an immediate live notice: *"Call site attached to active migration `ob_42` -> migrate to `compute_alpha(x, ctx)`."* When `remaining_callers` drains to `∅`, the image automatically deletes the shim!

2. **`Restart::OpenObligationWorld` (When No Default Adapter Exists — Mandatory Breaking Refactor):**
   - Refuses to break `trunk`; instead creates/updates a **Migration World** $W_{\text{ob}}$ carrying `OpenObligation { id, remaining_callers: 12 }` and returns `SpliceOutcome::MigrationWorld { world_id, obligation_id, remaining_callers }`.
   - **Multi-agent convergence:** Any agent (Agent A, a parallel helper fan-out, or Agent B updating its own module!) can stream edits into `obligation_id` / $W_{\text{ob}}$. Each splice shrinks `remaining_callers` monotonically (`12 -> 7 -> 2 -> 0`).
   - **Automatic retroactive convergence:** The instant `remaining_callers.is_empty()` and Tier-1 (plus optional Tier-2) is green, the juggler **auto-promotes $W_{\text{ob}}$ onto `trunk`** via structured merge!

3. **`Restart::MechanicalCascade` (Zero-Agent-Tokens Refactor):**
   - For mechanically decidable changes (symbol rename across module graph, append constant default arg, reorder params), the image applies exact byte-range AST rewrites to all `broken_callers` in memory (<5ms), verifies Tier-1 coherence, and splices the entire atomic refactor onto `trunk` in one transaction.

4. **`Restart::SpeculateWorld`:**
   - Keep working in an isolated Warth child world without touching `trunk` yet.

---

### 2.3 Multiverse Juggling: Warth's *Worlds*, Forward Percolation & Continuous Shadow-Joins

Replace `slot-8`'s passive Git branches with an active **World Graph** modeled on Warth's *Worlds* (parent delegation + delta composition):

1. **Worlds Store Compacted Structural Deltas + Cached Projections:**
   ```rust
   pub struct WorldNode {
       pub world_id: WorldId,
       pub parent: WorldId,                        // usually Trunk, or parent speculative world
       pub owner_run_id: String,
       pub delta: StructuredDelta,                 // DefKey edits, import deltas, file upserts/deletes
       pub touched_defs: RoaringBitmap,            // interned DefKey IDs for O(1) overlap checks
       pub dep_defs: RoaringBitmap,                // DefKeys referenced/depended on by this world
       pub projected_trunk_oid: ObjectId,          // trunk OID this projection is current against
       pub projected_head_oid: ObjectId,           // materialized Git commit of parent ⊕ delta
       pub status: WorldHealth,                    // Clean | ObligationsOpen(n) | Clashed(defs) | SyntaxInvalid | TypeErrors(n)
       pub auto_promote: AutoPromotePolicy,        // Manual | WhenCoherent | WhenTier2Green
       pub tier_certs: TierCertRecord,             // { tier1_oid, tier2_oid, tier3_oid }
       pub expires_at_ms: i64,                     // GC TTL for abandoned drafts
   }
   ```
   - **In-place refinement:** Streaming another edit with `target_world: Some(W)` **updates `W` in place** (compacting into `W.delta` and advancing `refs/sig/worlds/W` via CAS) — zero orphan ref leaks!

2. **Continuous Forward Percolation (Using `SupportSheaf`-Style Reverse Indexing):**
   - Every time `trunk` advances $T_k \to T_{k+1}$ with changed `RoaringBitmap` $\Delta D_{\text{trunk}}$:
     - For each active world $W$:
       - If `(W.touched_defs | W.dep_defs) & ΔD_trunk == ∅`: **`W` is provably unaffected!** Fast-forward `W.projected_trunk_oid` lazily (zero re-merge, zero re-parse!).
       - If intersection is non-empty: **immediately re-apply `W.delta` over $T_{k+1}$** via Tier-2 structured merge (<2ms).
         - If it stays clean: `W` silently percolates forward to $T_{k+1}$ — **zero stale drift!**
         - If it transitions `Clean -> Clashed` or gains a new `SignatureDrift`: push a live WebSocket + MCP inbox condition directly to `W.owner_run_id` within **<5ms** with the exact colliding `DefKey` and peer actor.

3. **Continuous Pairwise Shadow-Join Lattice ($W_A \bowtie W_B$) & Synergy Detection:**
   - Whenever world $W_A$ updates, intersect its `RoaringBitmap`s against all active sibling worlds $W_B$ (nanoseconds for $N \le 64$ worlds):
     - **Clash pair:** `W_A.touched_defs & W_B.touched_defs != ∅` -> compute structured merge witness; alert both owners *before* either wastes more tokens.
     - **Synergy pair (discharge detection!):** `W_A` has open obligation on `DefKey d` AND `W_B` touches a `caller_path` listed in `W_A.obligations` -> **automatically run shadow-join $W_A \bowtie W_B$ in memory!** If `obligations(W_A ⋈ W_B) == 0` (exactly the `world_a + world_b` scenario in `slot-8`'s test, except **autonomous**!), surface a `ReadyShadowWeave` event (or auto-weave + promote if both worlds opted into `AutoPromotePolicy::WhenCoherent`).

---

### 2.4 Tiered Incremental Certification + Mental-Simulation Query Surface

Kill the 70% governance/re-execution walltime tax with **asynchronous monotonic certification** + **millisecond code-tracing tools**:

| Tier | Latency | Engine | Sync / Async | Gates What? |
|---|---|---|---|---|
| **Tier 0** | `<1 ms` | Jail + `BlobOid -> ParsedModule` cache (`oxc` / `tree-sitter` / Lean decl scanner) | Sync on splice | Refuses secrets/supply-chain; routes syntax-broken drafts to `W` |
| **Tier 1** | `<5 ms` | Incremental `SymbolIndex` (early-cutoff `header_hash`), Obligation checker, incremental `sig-analyze` (`SIG-UI-001`, `SIG-SEC-001`, `SIG-TENANT-001`, `SIG-DET-001`, `SIG-API-001`) on impacted cone only | Sync on splice | Gates `SplicedLive` onto `trunk` (no broken signatures on trunk!) |
| **Tier 2** | `50 ms – 1.5 s` | Warm external LSP / incremental compiler workers (`rust-analyzer`/`cargo check`, `tsgo`/`tsserver`, `lean --server`, `basedpyright`) fed in-memory `didChange` deltas | **Async** (never blocks edits!) | Upgrades world badge to `TypeChecked`; fires live `Tier2Diagnostic` condition back to agent if typecheck fails |
| **Tier 3** | `2 s – 60 s` | Cone-filtered test execution (`SymbolIndex` selects *only* tests intersecting touched `DefKey`s) + `sig-sim` / `multiverse_witness_api` + `ReleaseGate` | **Async** | Gates governed promotion **`trunk -> main`** (`ReleaseGate`) |

**Mental-Simulation & Tracing MCP Surface (So Agents Trace Instead of Blindly Re-Executing):**
Add three `<3ms` read-only tools backed directly by the resident `LiveRepoImage`:
1. **`sig_image_probe`** *(dry-run simulation)*: Accepts a `SpliceRequest`, executes Tier 0 + Algebraic Merge + Tier 1 + Shadow-Join check **without mutating any ref**, and returns exact `header_hash_changed`, `conditions`, `broken_callers`, `peer_world_clashes`, and `available_restarts`.
2. **`sig_image_trace`** *(LISP `WHO-CALLS` / `DESCRIBE`)*: Given `(world_id, def_key | path)`, returns the declaration's current source, resolved signature, direct + transitive callers (`impact_cone`), cross-layer Axum/SDK/SQL links (`sig-analyze`), and active obligations.
3. **`sig_image_read`**: Reads a file or single `DefKey` directly from any percolated world (`trunk` or `W`) without checking anything out.

**Claims & Fencing Demotion:**
- `ClaimTable` path globs MUST NOT block `sig_splice_edit` with `409 scope_conflict`. Demote overlapping path claims to **non-blocking advisory intent notices** in the splice certificate (keep hard exclusivity *only* for explicitly marked non-code/external resources like deploy locks or schema-drop migrations).
- Retain `fence_token` solely to prevent a stale/zombie attempt of the *same* `run_id` from overwriting a newer attempt.

---

## 3. Actionable Upgrade Plan for `sig-v2` Today (`slot-8` Delta)

### (a) Delete / Fix Immediately in `slot-8` (Before Landing Anything)

1. **Delete the `409 scope_conflict` write lock** in [live_image_api.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L91-L182):
   - Keep `enforce_mcp_claim_fence` ([L78-L89](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L78-L89)) for zombie-run fencing (and wire it consistently into `weave` and `promote` too!), but turn `ClaimTable` glob overlap into an advisory `overlapping_claims` field on the response rather than returning `HTTP 409`.
2. **Stop discarding `symbol_coherent`** in [live_image.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1939), [L2022](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2022), [L2422](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2422), [L2474](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2474), and [L2543](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2543):
   - When `!symbol_coherent`, route to an Obligation/Draft world (or reject `promote_world`) instead of silently landing a broken signature onto `trunk`.
3. **Stop leaking orphan worlds** in [live_image.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1947-L1953), [L2005-L2011](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2005-L2011), and [L2031-L2037](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2031-L2037):
   - When `target_world != "trunk"`, CAS-update that existing `target_world` in place instead of minting a fresh `w_<run>_<salt>` ref on every syntax error or clash.
4. **Move `dispatch_mcp_splice_edit` off the Tokio executor** ([live_image_api.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L951-L984)): wrap `BareHost` / image work in `tokio::task::spawn_blocking` (or async `RwLock` over resident RAM state).
5. **Fix lying telemetry** in [live_image_api.rs](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L262) & [L288-L308](file:///Users/ember/sig/v2-pool/slot-8/crates/sigd/src/live_image_api.rs#L288-L308):
   - Add an honest `CheckpointKind::LiveImageCommit` variant instead of faking `IsolatedWorktreeExact`; compute real line insertions/deletions instead of substituting `added_symbols.len()`; remove wall-clock `now` from `cone_blake3_hex`.
6. **Fix silent-green on unsupported languages & broken `ReplaceSymbol` / `collect_rust_sigs` / `compute_divergence_and_lca`**:
   - Replace `syntax_clean: bool` with `SyntaxStatus { Clean, Invalid(Vec<SyntaxErrorSpan>), Unparsed }` so `.lean`/`.toml`/`.sql` never fake syntax verification.
   - Include attached leading `attribute_item` + `line_comment`/`block_comment` trivia in `ReplaceSymbol` spans ([L1060-L1111](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L1060-L1111)).
   - Fix `compute_divergence_and_lca` ([L850-L923](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L850-L923)) to return true **maximal common ancestors** (filter out any common ancestor that is an ancestor of another common ancestor, instead of taking `argmin(da + db)`).
   - Remove the `O(W × repo)` `certify_tree_transition` call from `summarize_world` ([L2113](file:///Users/ember/sig/v2-pool/slot-8/crates/sig-vcs/src/live_image.rs#L2113)) immediately.

### (b) Core Algebraic & Semantic Organs Buildable Right Now (~1,250–1,500 LOC Real Rust, Zero New Heavy Deps)

Every dependency needed (`gix`, `imara-diff`, `tree-sitter-*`, `oxc_*`, `roaring`, `dashmap`, `blake3`, `sig-analyze`, `sig-intentions`) is **already in [Cargo.toml](file:///Users/ember/sig/v2-pool/slot-8/Cargo.toml)**. Split monolithic `live_image.rs` (`2,889` LOC) into four focused, zero-stub organs:

1. **`crates/sig-vcs/src/live_image/module_ir.rs` (~350 LOC)**
   - Content-addressed `BlobOid -> Arc<ParsedModule>` cache (`DashMap`).
   - Disambiguated `DefKey` (`mod` scopes + `impl Trait for Type` + TS via `oxc_parser` + Python class scopes + lightweight Lean 4 `namespace`/`def`/`theorem`/`structure`/`inductive` decl scanner).
   - Attached leading doc/attribute trivia + split `header_hash` / `body_hash` (comment-free) + structured `ImportSet` and `ContainerSlots` (`struct` fields, `enum` variants).
   - **Falsifiable `#tooth`:** Editing a doc comment inside a `struct` or `trait` produces identical `header_hash` (0 invalidations); `ReplaceSymbol` on a `#[inline] /// doc fn foo()` replaces cleanly without duplicating `#[inline]`; two `impl From<A> for X` / `impl From<B> for X` blocks get distinct `DefKey`s.

2. **`crates/sig-vcs/src/live_image/algebra_merge.rs` (~300 LOC)**
   - Incremental path-only Git tree builder (`patch_gix_tree`: only rewrites tree objects along modified path ancestors, $O(\text{depth} \cdot |\Delta|)$).
   - 3-tier commutative merge: Import join-semilattice -> `DefKey` declaration map merge -> struct-field / enum-variant map merge -> intra-`DefKey` `imara-diff` fallback -> structured `DefConflict`.
   - **Falsifiable `#tooth`:** Two concurrent agents from the same `base_oid` both add imports at line 1, both append sibling functions at EOF, and both add fields to `struct Config` -> **zero `ConcurrentClash`, single clean `SplicedLive` on `trunk`**, while two concurrent edits to the same function body still produce a typed `DefConflict`.

3. **`crates/sig-vcs/src/live_image/resident_index.rs` (~350 LOC)**
   - Resident `LiveRepoImage` stored in `AppState::live_images: DashMap<(String, String), Arc<RwLock<LiveRepoImage>>>` (hydrated lazily once per repo, updated incrementally in $O(|\Delta F|)$).
   - Incremental `SymbolIndex` wiring `sig-analyze::semantic_cone` (`oxc_semantic` barrel-peeling!) for TS/JS, module/`use`-scoped call+method resolution for Rust, and import maps for Python.
   - `ImageCondition` + `OpenObligation` registry + three working `Restart`s: `CoexistWithAdapter` (forwarding shim generation), `OpenObligationWorld` (monotonic caller countdown + auto-promote at `0`), and `MechanicalCascade` (safe symbol rename / arg append).
   - **Falsifiable `#tooth`:** Changing `a::parse(x)` arity flags *only* callers importing `a::parse` (never `b::parse`!), blocks raw broken splice onto `trunk`, creates an Obligation World with `remaining_callers = 2`, and **automatically promotes to `trunk`** the millisecond two separate agents patch the two callers; latency stays `<5ms` on a 1,000-file synthetic repo (`O(|Δ|)`, verified by walltime/blob-read counter assertion).

4. **`crates/sig-vcs/src/live_image/multiverse.rs` + `sigd` query endpoints (~350–450 LOC)**
   - Warth-style `WorldNode` store with `RoaringBitmap` `touched_defs` / `dep_defs`, true maximal-ancestor LCA, TTL GC, **automatic forward percolation** on every `trunk` advance (disjoint worlds fast-forward in `O(1)`), and **continuous pairwise shadow-join $W_A \bowtie W_B$** detecting both clashes and obligation-discharging synergies.
   - Add `sig_image_probe` (dry-run simulator), `sig_image_trace` (`WHO-CALLS` + `sig-analyze` cone), and `sig_image_read` MCP/HTTP endpoints; run incremental `sig-analyze` passes on `promote(..., target_branch="main")` before enqueuing onto `ReleaseGate`.
   - **Falsifiable `#tooth`:** Agent A forks a breaking signature world $W_A$; Agent B lands an unrelated edit onto `trunk` -> $W_A$ auto-percolates forward with `behind_trunk == 0`; Agent C opens $W_C$ updating the remaining caller -> shadow-join automatically detects `obligations(W_A ⋈ W_C) == 0` and surfaces the composable green join without a manual `weave` call.

### (c) What Genuinely Requires Warm External Language-Server / Compiler Daemons (Tier 2 & Tier 3)

Do **not** pretend in-process `tree-sitter` + `oxc` can replace real typecheckers or proof kernels. Keep `sigd` pure, zero-checkout, and `SIG_PUBLIC_HOST=1`-safe for Tier 0 + Tier 1, and push Tier 2 + Tier 3 to **persistent warm worker daemons** (on worker boxes like `hbox`/`bb2`, fed via a `LiveImage` delta stream -> LSP `textDocument/didChange` VFS overlays):

- **Rust (Tier 2):** Warm `rust-analyzer` LSP sidecar + warm `cargo check --message-format=json` with persistent `CARGO_TARGET_DIR` (required for trait coherence, borrow checking, generic inference, and proc-macro expansion like `#[derive]`/`sqlx!`).
- **TypeScript (Tier 2):** Warm `tsgo` / persistent `tsserver` VFS worker (required for structural subtyping, mapped/conditional types, and cross-package `.d.ts` inference — `oxc` gives `<1ms` AST/scoping/CFG, *not* full TS typechecking).
- **Lean 4 (Tier 2):** Warm `lake env lean --server` per repo/toolchain (Lean 4 natively supports incremental per-declaration snapshot elaboration over LSP `didChange` — required for dependent type checking, tactic proofs, and `sorry` enforcement).
- **Python (Tier 2):** Warm `basedpyright` / `ty` + `ruff` daemon (required for type narrowing, dynamic imports, and protocol conformance).
- **Execution & Ratification (Tier 3):** Sandboxed `sig-exec` runners subscribing to `trunk` snapshots and executing **cone-filtered** test suites (`SymbolIndex` -> narrowest `cargo nextest` / `vitest` / `pytest` targets) + `multiverse_witness_api` sweeps asynchronously, posting signed `Observed` verdicts back onto `(world_oid, tier2/tier3)` to satisfy `ReleaseGate` when promoting `trunk -> main`.
