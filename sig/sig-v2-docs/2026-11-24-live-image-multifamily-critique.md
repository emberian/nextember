# Live LISP-Machine Image & Multiverse Juggler — Tri-Family Adversarial Review Synthesis

> [!IMPORTANT]
> **Why This Review Happened:** `slot-8` drafted `crates/sig-vcs/src/live_image.rs` (`2,889` LOC) + `crates/sigd/src/live_image_api.rs` (`1,008` LOC) from a single-model first-pass sketch without multifamily review. Three independent frontier reviewers examined the actual code cold-eyed:
> - **Reviewer A (Systems / Compiler / PL Formalist):** [astra.out.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/multifamily-live-image/astra.out.md)
> - **Reviewer B (Minimalist Systems / Lisp & Unison Critic):** [fable.out.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/multifamily-live-image/fable.out.md)
> - **Reviewer C (Incremental Graph & Concurrency Auditor):** [neon.out.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/multifamily-live-image/neon.out.md)

---

## 1. Unanimous Teardown: Where `slot-8` Was "Faster Git-in-RAM LARP"

| Defect Caught in `slot-8` | Caught By | Exact Failure Mode |
|---|---|---|
| **1. `symbol_coherent` computed and thrown in the trash (`let (cert, _) = ...`)** | **A, B, C** | All 5 trunk-mutating splice & promote call sites (`live_image.rs:1939, 1998, 2022, 2422, 2474, 2543`) discard `symbol_coherent` with `_`. Deleting a function with 12 live callers advances `trunk` as long as braces match. |
| **2. Zero resident image + $O(W \times \text{repo})$ cold blob rescans on Tokio threads** | **A, B, C** | `AppState` holds **zero** in-RAM image state. Each rebased splice snapshots the full repo tree **5 times**, rewrites every directory tree twice, and scans/reparses every repo blob on a signature edit synchronously on the async executor (`40,000+` blob reads on `GET /image` with 20 worlds). |
| **3. Ignored existing `sig-analyze::semantic_cone` (`oxc_semantic`)** | **A, B, C** | `crates/sig-analyze/src/semantic_cone.rs` already implements `oxc_parser` + `oxc_semantic::Scoping` + ECMA-262 barrel re-export `SymbolModuleGraph`. `slot-8` ignored it and wrote an unscoped bare-identifier substring grep (`new` / `parse` matches half the repo; `x.foo(a)` method calls and `impl Trait for Type` collide or are skipped). |
| **4. `ReplaceSymbol` deletes same-line siblings & orphans Rust attributes** | **A, C** | Locates AST node then splices **whole inclusive lines** (`live_image.rs:1070`), so `fn a() {} fn b() {}` deletes `b`; in `tree-sitter-rust`, `///` docs and `#[derive]`/`#[inline]` are sibling AST nodes, leaving orphaned/duplicated attributes. |
| **5. Unsupported languages certified vacuously clean + wrong-tree certificate** | **A, B, C** | `.lean`, `.toml`, `.sql`, `.json` hit `continue` and return `syntax_clean: true`. On stale-base syntax failure, `slot-8` returns the *agent* commit paired with a certificate computed on the *composed* tree. |
| **6. Broken concurrency, orphan ref leaks & broken DAG LCA** | **A, B, C** | Iterating on `target_world` mints a fresh `w_<run>_<salt>` ref on every clash/error; explicit `weave` clobbers via `PreviousValue::Any`; `promote` deletes `world_id` without CAS (losing concurrent edits); homemade BFS `argmin(da + db)` is **not** a maximal common ancestor on merge DAGs and resurrects deleted code. |
| **7. Four-way semantic composition failure (`rustc E0004`)** | **A** | Base has `enum E { A, B }` + match `A` and `_`. World 1 adds `E::C`. World 2 replaces `_` with `E::B` in another file. Base, World 1, and World 2 all compile cleanly in `rustc`, touch disjoint files/defs, and `C` never appears in World 2 — yet **`W_1 ⋈ W_2` fails with `E0004` (non-exhaustive match)** because World 2 depended on the *closed variant set* of `E`. |
| **8. Zero read / mental-simulation surface** | **C** | Only built write verbs (`splice`/`weave`/`promote`) — zero `WHO-CALLS`, `DESCRIBE`, or dry-run `"what breaks if I splice this?"` simulation tools for agents to trace before mutating. |

---

## 2. Synthesized Architecture: A Genuine Polyglot Live Image

```mermaid
flowchart LR
    Probe["MCP Read/Simulate (<3ms)<br/>sig_image_trace · sig_image_probe · sig_image_read"] -.-> Img
    Splice["Inbound Edit<br/>(DefEdit · ImportDelta · Snippet)"] --> T0["T0 (<1ms): Jail + BlobOid->ParsedModule<br/>+ Path-Local O(depth·|Δ|) Tree Patch"]
    T0 --> Merge["Keyed Module Merge<br/>Import Set Union + DefKey Map<br/>+ Owned Trivia Byte-Spans"]
    Merge --> Img["Resident LiveRepoImage (AppState)<br/>DefKey HeaderHash/BodyHash Firewall<br/>+ oxc/Rust Scoped Reverse Index"]
    Img -->|Coherent| W1["Watermark 1: optimistic / coherent<br/>(refs/sig/image/trunk)"]
    Img -->|SignatureDrift / Clash| Cond{"Condition & Restart"}
    Cond -->|CoexistWithAdapter (foo_v1 shim)<br/>or MechanicalCascade| W1
    Cond -->|OpenObligationWorld / Speculate| World["Floating Warth World<br/>(In-Place CAS + Roaring DefMask)"]
    W1 -->|O(1) Disjoint Fast-Forward<br/>or Delta Re-Apply| World
    World <-->|Continuous W_A ⋈ W_B<br/>Clash + Obligation-Discharge Synergy| Join["Shadow-Join Matrix"]
    W1 -.->|Async Warm Workers| W2["Watermark 2: typed (LSP VFS)<br/>Watermark 3: tested / runnable (ConeVerify)"]
```

### Pillar 1: Three Explicit Watermarks Instead of One Overloaded Ref
1. **`optimistic` / `coherent` (`refs/sig/image/trunk`):** Immediate `<5ms` admission after Tier-0 parse + keyed `DefKey` merge + Tier-1 resolved-symbol coherence (`header_hash` early-cutoff firewall: body-only edits *never* invalidate callers' signature cones!). Never blocks on locks or cold builds.
2. **`typed` (`Watermark::Typed`):** Advanced asynchronously by warm language-server VFS overlays (`rust-analyzer`, `tsserver`/`tsgo`, `lean --server`, `pyright`) on worker boxes.
3. **`tested` / `runnable` (`Watermark::Tested` -> `ReleaseGate`):** Exact `(tree_oid, closure_blake3)` verification receipt catching closed-world semantic interactions (like Reviewer A's `enum E` `E0004` exhaustiveness case) before switching the runnable artifact or landing on `main`.

### Pillar 2: Resident `BlobOid -> Arc<ParsedModule>` & Keyed `DefKey` Merge Algebra
- **Disambiguated `DefKey`:** `(package, module_path, namespace_or_mod_scope, impl_trait_and_type_header, kind, name)` — `mod a { fn f() }` vs `mod b { fn f() }` and `impl From<A> for X` vs `impl From<B> for X` never collide.
- **Owned Leading Trivia Byte-Spans:** Every `DeclItem` owns its attached `///` doc comments and `#[...]` / `@...` attributes and splices by **exact byte span** (never whole lines — sibling declarations on the same line survive intact).
- **Split Fingerprints (`header_hash` vs. `body_hash`):** Comment-stripped signature hash vs. body hash. Editing a function body or doc comment leaves `header_hash` identical -> **$O(0)$ downstream signature invalidations**.
- **Honest Per-File `SyntaxTier`:** `ParsedClean | SyntaxInvalid(Vec<SyntaxErrorSpan>) | OpaqueUnparsed` — `.lean` (until decl-scanned), `.toml`, `.sql`, and order-sensitive top-level macro/statement blocks fall back honestly without faking `syntax_clean: true`.
- **Keyed 3-Way Module Merge + $O(\text{depth} \cdot |\Delta|)$ Tree Patcher:**
  - Untouched Git directory subtrees keep their `ObjectId`s untouched (`patch_gix_tree`).
  - Compatible `use` / ES `import` additions merge by set union (`(base ∪ adds_A ∪ adds_B) \ (dels_A ∪ dels_B)`), preserving order-sensitive side-effect imports.
  - Sibling declarations (`DefKey` map) and named container fields (`struct` fields / `enum` variants) merge by key; `imara-diff` runs *only* inside a single `DefKey` body when two edits mutate the same definition.

### Pillar 3: LISP-Machine Conditions, Executable Restarts & Unison Coexistence
When Agent A mutates `foo`'s `header_hash` while $k$ resolved callers still invoke the old signature, `trunk` is **neither poisoned red nor locked** — the image returns `ImageCondition::SignatureDrift` with executable `Restart`s:
1. **`Restart::CoexistWithAdapter` (Unison Move Projected to Files):** Keeps `foo_v1` (or the old entry point with a forwarding shim) alive alongside the new signature on `trunk`, registering an `OpenObligation { obligation_id, remaining_callers }` so `trunk` stays 100% buildable while callers migrate incrementally.
2. **`Restart::OpenObligationWorld`:** Places the breaking change in a floating Migration World tracking `remaining_callers` (`12 -> 7 -> 0`); as peers patch callers, the world **auto-promotes to `trunk` via CAS** the moment `remaining_callers == 0`.
3. **`Restart::MechanicalCascade`:** Applies resolved AST call-site rewrites (renames / default-arg appends) atomically across the module graph in memory.

### Pillar 4: Floating Warth *Worlds*, Forward Percolation, Synergy Joins & Mental-Simulation Tools
- **In-Place World Evolution + CAS Retirement:** Updating `target_world` mutates that world's `StructuredDelta` in place with `PreviousValue::MustExistAndMatch` (zero orphan `w_*` ref explosions, zero `PreviousValue::Any` clobbers).
- **Continuous Forward Percolation:** Each world indexes `touched_defs` and `dep_defs` (`RoaringBitmap`). On `trunk` advance $\Delta D_{\text{trunk}}$, disjoint worlds fast-forward their base pointer in $O(1)$; intersecting worlds re-apply their `StructuredDelta` immediately and push a live `/live` WS condition only if newly obstructed.
- **Synergy + Clash Shadow-Joins ($W_A \bowtie W_B$):** Runs pairwise joins not only when `touched_defs` overlap (early clash warning), **but also when $W_B$ touches a caller in $W_A$'s `OpenObligation` set** — automatically discovering when a peer's world discharges your migration obligation!
- **Agent Mental-Simulation Surface (`<3ms`, Zero Subprocesses):**
  - `sig_image_probe`: Dry-run any `SpliceRequest` against the resident image -> exact `header_hash` delta, `ImageCondition`s, broken callers, peer world clashes, and available `Restart`s without writing refs.
  - `sig_image_trace`: LISP `WHO-CALLS` / `DESCRIBE` returning resolved `DefKey` signature, reverse caller cone (`oxc_semantic` + Rust module/use index), cross-layer Axum/SDK/SQL edges, and open obligations.
  - `sig_image_read`: Zero-checkout `DefKey` or path read from `trunk` or any floating world.
