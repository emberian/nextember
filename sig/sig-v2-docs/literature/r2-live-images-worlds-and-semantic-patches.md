# Live Lisp/Smalltalk/Unison Images, First-Class Multiverse Worlds, Commutative AST Patches & Demand-Driven Incremental Certification

**Grounded Literature & Systems Architecture Synthesis for `sig-v2` and `obend`**
**Date:** 2026-11-24

---

## 0. Corpus Grounding in `/Users/ember/paperbin/`

Every formalism, inference rule, complexity bound, and failure mode in this report is extracted directly from full-text primary sources in `/Users/ember/paperbin/` (18 newly archived `.pdf` + `pdftotext` `.txt` pairs written with `O_CREAT | O_EXCL` zero-overwrite discipline, plus 12 pre-existing primary papers inspected in full).

### 0.1 Newly Archived Primary `.pdf` + `.txt` Pairs (`18` Pairs)

| # | Domain | Citation | Archived Text in `/Users/ember/paperbin/` |
|---:|---|---|---|
| 1 | Multiverse State | Warth & Kay (VPRI RN-2008-001, 2008), *Worlds: Controlling the Scope of Side Effects* | [warth-ohshima-kaehler-kay2011-worlds-controlling-scope-of-side-effects.txt](file:///Users/ember/paperbin/warth-ohshima-kaehler-kay2011-worlds-controlling-scope-of-side-effects.txt) |
| 2 | Multiverse State | Warth, Ohshima, Kaehler, Kay (VPRI TR-2010-001 / ECOOP 2011), *Worlds: Controlling the Scope of Side Effects* | [warth-ohshima-kaehler-kay2010-worlds-ecoop-vpri-tr2010001.txt](file:///Users/ember/paperbin/warth-ohshima-kaehler-kay2010-worlds-ecoop-vpri-tr2010001.txt) |
| 3 | Continuous Image Versioning | Steinert, Cassou, Hirschfeld (DLS 2012), *CoExist: Preserving Immediate Access to Source Code and Run-time Information of Previous Development States* | [steinert-cassou-hirschfeld2012-coexist-continuous-versioning.txt](file:///Users/ember/paperbin/steinert-cassou-hirschfeld2012-coexist-continuous-versioning.txt) |
| 4 | Live Examples & Probes | Rauch, Rein, Ramson, Lincke, Hirschfeld (*Programming* 2019), *Babylonian-style Programming: Design and Implementation of an Integration of Live Examples into General-purpose Source Code* | [rauch-rein-ramson-lincke-hirschfeld2019-babylonian-style-programming.txt](file:///Users/ember/paperbin/rauch-rein-ramson-lincke-hirschfeld2019-babylonian-style-programming.txt) |
| 5 | Cross-Cutting Live Traces | Rein, Flach, Ramson, Krebs, Hirschfeld (*Programming* 2024), *Broadening the View of Live Programmers: Integrating a Cross-Cutting Perspective on Run-Time Behavior into a Live Programming Environment* | [rein-ramson-lincke-hirschfeld2024-broadening-view-live-programmers-2403.02428.txt](file:///Users/ember/paperbin/rein-ramson-lincke-hirschfeld2024-broadening-view-live-programmers-2403.02428.txt) |
| 6 | Copy-Flow Trees | Edwards (OOPSLA 2005), *Subtext: Uncovering the Simplicity of Programming* | [edwards2005-subtext-uncovering-simplicity-of-programming.txt](file:///Users/ember/paperbin/edwards2005-subtext-uncovering-simplicity-of-programming.txt) |
| 7 | Live Schema/DB Transactions | Edwards, Chen, Warth (LIVE 2016), *Live End-User Programming: Chorus* | [edwards2016-chorus-live-programming-manifesto.txt](file:///Users/ember/paperbin/edwards2016-chorus-live-programming-manifesto.txt) |
| 8 | Typed Structure Editing | Omar, Voysey, Hilton, Aldrich, Hammer (POPL 2017), *Hazelnut: A Bidirectionally Typed Structure Editor Calculus* | [omar-voysey-hilton-aldrich-hammer2017-hazelnut-structure-editor-calculus.txt](file:///Users/ember/paperbin/omar-voysey-hilton-aldrich-hammer2017-hazelnut-structure-editor-calculus.txt) |
| 9 | Total Error Marking | Zhao, Maroof, Dukkipati, Blinn, Pan, Omar (POPL 2024), *Total Type Error Localization and Recovery with Holes* | [zhao-maroof-dukkipati-blinn-pan-omar2024-total-type-error-localization-holes.txt](file:///Users/ember/paperbin/zhao-maroof-dukkipati-blinn-pan-omar2024-total-type-error-localization-holes.txt) |
| 10 | Commutative Graph Patches & Conflict Holes | Adams, Griffis, Porter, Satish, Zhao, Omar (POPL 2025), *Grove: A Bidirectionally Typed Collaborative Structure Editor Calculus* | [adams-griffis-porter-satish-zhao-omar2025-grove-collaborative-structure-editing.txt](file:///Users/ember/paperbin/adams-griffis-porter-satish-zhao-omar2025-grove-collaborative-structure-editing.txt) |
| 11 | AST Move Differencing | Falleri, Morandat, Blanc, Martinez, Monperrus (ASE 2014), *Fine-grained and Accurate Source Code Differencing* (**GumTree**) | [falleri2014-ase-gumtree-fine-grained-source-code-differencing.txt](file:///Users/ember/paperbin/falleri2014-ase-gumtree-fine-grained-source-code-differencing.txt) |
| 12 | Format-Preserving 3DM AST Merge | Larsén, Falleri, Baudry, Monperrus (IEEE TSE 2022/2023), *Spork: Structured Merge for Java with Formatting Preservation* | [larsen-falleri-baudry-monperrus2022-spork-structured-merge.txt](file:///Users/ember/paperbin/larsen-falleri-baudry-monperrus2022-spork-structured-merge.txt) |
| 13 | Generic Tree-Sitter Structured Merge | Duarte, Borba, Cavalcanti (2025), *LastMerge: A Language-Agnostic Structured Tool for Code Integration* | [lastmerge2025-language-agnostic-structured-code-integration-2507.19687.txt](file:///Users/ember/paperbin/lastmerge2025-language-agnostic-structured-code-integration-2507.19687.txt) |
| 14 | Semistructured Polyglot Merge | Lopes, Borba, Accioly, Cavalcanti (2026), *MergirafSemi: A Language-Agnostic Semistructured Merge Tool* | [mergirafsemi2026-language-agnostic-semistructured-merge-2608.11345.txt](file:///Users/ember/paperbin/mergirafsemi2026-language-agnostic-semistructured-merge-2608.11345.txt) |
| 15 | Incremental Datalog Typecheckers | Pacak, Erdweg, Szabó (OOPSLA 2020), *A Systematic Approach to Deriving Incremental Type Checkers* | [pacak-erdweg-szabo2020-systematic-incremental-type-checkers.txt](file:///Users/ember/paperbin/pacak-erdweg-szabo2020-systematic-incremental-type-checkers.txt) |
| 16 | LSP/Static-Analysis Logit Masking | Agrawal, Kanade, Goyal, Lahiri, Rajamani (NeurIPS 2023), *Monitor-Guided Decoding of Code LMs with Static Analysis of Repository Context* | [agrawal-kanade-goyal-lahiri-rajamani2023-monitor-guided-decoding-2306.10763.txt](file:///Users/ember/paperbin/agrawal-kanade-goyal-lahiri-rajamani2023-monitor-guided-decoding-2306.10763.txt) |
| 17 | Def-Ref Ego-Graph Navigation | Ouyang et al. (ICLR 2025), *RepoGraph: Enhancing AI Software Engineering with Repository-level Code Graph* | [ouyang2024-repograph-repository-level-code-graph-2410.14684.txt](file:///Users/ember/paperbin/ouyang2024-repograph-repository-level-code-graph-2410.14684.txt) |
| 18 | Prefix-Automaton Type Inhabitation | Mündler, He, Wang, Sen, Song, Vechev (PLDI 2025), *Type-Constrained Code Generation with Language Models* | [mundler-marklund-greggio-vechev2025-type-constrained-code-generation-2504.09246.txt](file:///Users/ember/paperbin/mundler-marklund-greggio-vechev2025-type-constrained-code-generation-2504.09246.txt) |

### 0.2 Pre-Existing `/Users/ember/paperbin/` Primary Sources Read in Full

- **Live Holes & Incremental Evaluation:** [omar2019-hazelnut-live-live-functional-programming-typed-holes.txt](file:///Users/ember/paperbin/omar2019-hazelnut-live-live-functional-programming-typed-holes.txt) (POPL 2019), [porter2025-incremental-bidirectional-typing.txt](file:///Users/ember/paperbin/porter2025-incremental-bidirectional-typing.txt) (*Malcom*, 2025), [blinn2024-statically-contextualizing-llms-typed-holes.txt](file:///Users/ember/paperbin/blinn2024-statically-contextualizing-llms-typed-holes.txt) (*ChatLSP*, OOPSLA 2024), [chordata2026-incremental-live-programming-shortcut-memoization-2603.19560.txt](file:///Users/ember/paperbin/chordata2026-incremental-live-programming-shortcut-memoization-2603.19560.txt) (*Chordata*, 2026).
- **Patch Algebra, Lenses & CRDTs:** [mimram-digiusto2013-categorical-theory-of-patches.txt](file:///Users/ember/paperbin/mimram-digiusto2013-categorical-theory-of-patches.txt) (Pijul pushout theory, 2013), [angiuli-morehouse-licata-harper2014-homotopical-patch-theory.txt](file:///Users/ember/paperbin/angiuli-morehouse-licata-harper2014-homotopical-patch-theory.txt) (ICFP 2014 / JFP 2016), [kaki2019-mergeable-replicated-data-types-oopsla19.txt](file:///Users/ember/paperbin/kaki2019-mergeable-replicated-data-types-oopsla19.txt) (MRDTs, OOPSLA 2019), [litt-vanhardenberg-henry2020-project-cambria-translate-data-with-lenses.txt](file:///Users/ember/paperbin/litt-vanhardenberg-henry2020-project-cambria-translate-data-with-lenses.txt) (*Cambria*, 2020), [cho-lee2026-agentroom-concurrent-multi-agent-crdt-workspace-2608.23740.txt](file:///Users/ember/paperbin/cho-lee2026-agentroom-concurrent-multi-agent-crdt-workspace-2608.23740.txt) (*AgentRoom*, NeurIPS 2026).
- **Demand-Driven Incrementality & Image Versioning:** [hammer2014-adapton.txt](file:///Users/ember/paperbin/hammer2014-adapton.txt) (PLDI 2014), [mokhov-mitchell-peytonjones2018-build-systems-a-la-carte.txt](file:///Users/ember/paperbin/mokhov-mitchell-peytonjones2018-build-systems-a-la-carte.txt) (ICFP 2018), [unison2026-docs-the-big-idea-content-addressed-code.txt](file:///Users/ember/paperbin/unison2026-docs-the-big-idea-content-addressed-code.txt), [belyakova2020-julia-world-age-in-julia.txt](file:///Users/ember/paperbin/belyakova2020-julia-world-age-in-julia.txt) (OOPSLA 2020), plus primary technical specifications for Ink & Switch *Upwelling* (2023) and *Patchwork* (2024), Kent Pitman's *Condition Handling in the Lisp Language Family* (LNCS 2022, 2001), *Salsa* / `rust-analyzer` durable incrementality, and *Jujutsu* (`jj`) conflict algebra.

---

## 1. First-Class Multiverses & Scoped State (*Worlds*, *Babylonian Programming*, *Upwelling / Patchwork / Cambria*, *Subtext / Chorus*)

### 1.1 Warth, Ohshima, Kaehler & Kay — *Worlds: Controlling the Scope of Side Effects*

Conventional imperative languages scatter program state across heap addresses (`obj.field = v`), making all mutations globally visible to every alias; conversely, conventional Software Transactional Memory (STM) ties speculative state strictly to lexical control blocks (`atomic { ... }`) that evaporate upon exit. Warth, Ohshima, Kaehler, and Kay ([warth-ohshima-kaehler-kay2010-worlds-ecoop-vpri-tr2010001.txt](file:///Users/ember/paperbin/warth-ohshima-kaehler-kay2010-worlds-ecoop-vpri-tr2010001.txt)) invert the heap: **object identity $x$ is universal across all worlds, while mutable state is reified into first-class, garbage-collectable `World` values** supporting four primitives: `thisWorld`, `w.sprout()`, `in w { ... }` (`WWorld>>eval:`), and `w.commit()`.

#### Exact Formalism: Precedence, Read-Pinning ("No Surprises"), Forward Percolation & Serializability

In `Worlds/Squeak` (§5.1–5.5), the top-level root world $w_{\top}$ stores slots in-place inside each `WObject` (zero hash-table indirection on $w_{\top}$). Every sprouted child world $w$ with `parentWorld(w) = p` maintains a weak-keyed map:
$$\Delta_w : \text{ObjId} \rightharpoonup (\text{reads}_w : \text{Slot} \to \text{Val} \cup \{\mathsf{Don'tKnow}\}) \times (\text{writes}_w : \text{Slot} \to \text{Val} \cup \{\mathsf{Don'tKnow}\})$$

1. **World-Over-Prototype Lookup Precedence (§4.2, Fig. 5):** When object $x''$ delegates to prototype $x'$, and world $w''$ is sprouted from $w'$, `lookup(x'', p, w'')` traverses the **entire world ancestry $(w'' \to w' \to w_{\top})$ for $x''$ (`getOwnProperty(x'', p, w'')`) before stepping up the prototype chain to $x'$**. This preserves copy-on-write slot override semantics identically inside every child world.
2. **Slot Read $(x_i)_w$ — Continuous Forward Percolation vs. Read-Pinning (§2.2.1 & §5.3):**
   - Walk $w_{\text{cur}} \leftarrow w, \text{parent}(w), \dots, w_{\top}$:
     - If $\text{writes}_{w_{\text{cur}}}[x, i] = v \neq \mathsf{Don'tKnow}$, bind $\text{ans} \leftarrow v$ and stop.
     - Else if $\text{reads}_{w_{\text{cur}}}[x, i] = v \neq \mathsf{Don'tKnow}$, bind $\text{ans} \leftarrow v$ and stop.
   - **Crucial Pinning Step (Step 6):** Before returning $\text{ans}$ to the caller in $w$, if $\text{reads}_w[x, i] = \mathsf{Don'tKnow}$, record $\text{reads}_w[x, i] \leftarrow \text{ans}$.
   - **Why this matters (Continuous Forward Percolation):** Suppose parent world $A$ sprouts siblings $B$ (`p.y = 3`), $C$ (`p.y = 7`), and $D$ (`p.x = 5`). When $D.\text{commit}()$ writes `p.x = 5` into $A$, **both $B$ and $C$ immediately see `p.x == 5` without rebasing** because $\text{reads}_B[p, x] = \text{writes}_B[p, x] = \mathsf{Don'tKnow}$! Conversely, if $B$ *already read* `p.x == 1`, $\text{reads}_B[p, x] = 1$ shields $B$ from spontaneous mid-computation mutation (**"No Surprises" invariant**).
3. **Commit Serializability & Read-Set Upward Propagation (§2.2.2 & §5.5):** `w_child.commit()` into `w_parent` executes atomically:
   $$\forall (x, i, v) \in \text{reads}_{w_{\text{child}}},\; v \neq \mathsf{Don'tKnow} \implies (x_i)_{w_{\text{parent}}} = v$$
   - If violated, `commit()` aborts with `CommitFailed`, leaving **both `w_parent` and `w_child` completely intact** so callers/handlers can still inspect and extract values out of `w_child` via `in w_child { ... }` (§5.6, Fig. 7D)!
   - If satisfied: (a) $\text{writes}_{w_{\text{child}}}$ overwrites $\text{writes}_{w_{\text{parent}}}$; (b) **upward read-pinning** copies $\text{reads}_{w_{\text{child}}}[x, i]$ into $\text{reads}_{w_{\text{parent}}}[x, i]$ *whenever $\text{reads}_{w_{\text{parent}}}[x, i] = \mathsf{Don'tKnow}$* (preventing $w_{\text{parent}}$ from later committing a causally stale computation to its own grandparent!); (c) $\Delta_{w_{\text{child}}}$ is cleared so $w_{\text{child}}$ remains reusable.
4. **The `flatten` Snapshot Primitive & Lazy Shadow-Joins (§6.2–6.3):**
   - Foreign C/OS/GPU primitives (e.g., Squeak `BitBlt` over a $500 \times 500$ bitmap) cannot chase world hash tables. Warth et al. introduce a VM `flatten(x, w)` primitive that materializes a contiguous read-only snapshot of $x$ at world $w$ while routing primitive mutations strictly into $\text{writes}_w[x]$ (`delta`).
   - **Empirical Breakdown:** Across a $1{,}000$-world chain on a $250{,}000$-slot bitmap, Smalltalk-level lookup takes `27.17 s` (`~1 fps`); VM `lookup` drops to `0.36 s`; `flatten` drops to **`0.038 s` (`< 1 ms` at $50\%$ slot load factor)** — a $715\times$ speedup, though frame rates still degrade below `30 fps` when sparse delegation chains exceed depth $\sim 50$ (`0.005%` load factor forces $O(\text{depth})$ parent scans per uncached read).
   - **Lazy Shadow-Joins & World Age Contrast:** Follow-up work on *CoExist* ([steinert-cassou-hirschfeld2012-coexist-continuous-versioning.txt](file:///Users/ember/paperbin/steinert-cassou-hirschfeld2012-coexist-continuous-versioning.txt)) and Julia's *World Age* calculus `Juliette` ([belyakova2020-julia-world-age-in-julia.txt](file:///Users/ember/paperbin/belyakova2020-julia-world-age-in-julia.txt)) expose the dual problem for *code* vs *heap data*: Julia stamps every method definition with `[birth_age, death_age]` and freezes the dispatch table at each top-level entry (`4,011`-package corpus: `71%` age-agnostic, only `4–9%` require `invokelatest`), enabling aggressive inlining/devirtualization without deoptimization. In multi-agent live images, **lazy shadow-joins** combine two sibling worlds $w_1, w_2$ sprouted from $w_0$ into a derived join world $w_{1 \sqcup 2}$ *without copying unmodified state*, computing $\Delta_{w_{1 \sqcup 2}}[x, i]$ lazily on demand and flagging write-write or read-write serializability collisions only on slots actually demanded by observers.

#### Failure Modes of Classic *Worlds*
1. **False Read-Write Aborts on Coarse Slots:** Reading an entire collection/file pins all its slots in $\text{reads}_w$, killing forward percolation from siblings that append disjoint keys.
2. **$O(\text{depth})$ Sparse Lookup Chains:** Long linear undo/agent-turn chains without periodic compaction (`flattenHistory`) degrade read latency linearly when load factor $\to 0$.
3. **Opaque `CommitFailed` Aborts:** Classic `Worlds` throws a binary exception on serializability failure rather than reifying conflicted slots as first-class values inside a merged child world.
4. **Irreversible External I/O (§9):** Network/filesystem effects escape `WWorld` unless virtualized behind capability membranes (precisely what `obend`'s `HouyhnhnmMonitor` and `Vault/IrreversibleOutbox` solve).

---

### 1.2 Babylonian-Style Programming (2019 & 2024 Cross-Cutting Perspectives)

Rauch, Rein, Ramson, Lincke, and Hirschfeld ([rauch-rein-ramson-lincke-hirschfeld2019-babylonian-style-programming.txt](file:///Users/ember/paperbin/rauch-rein-ramson-lincke-hirschfeld2019-babylonian-style-programming.txt)) and Rein, Flach, Ramson, Krebs, and Hirschfeld ([rein-ramson-lincke-hirschfeld2024-broadening-view-live-programmers-2403.02428.txt](file:///Users/ember/paperbin/rein-ramson-lincke-hirschfeld2024-broadening-view-live-programmers-2403.02428.txt)) tackle the cognitive gulf of abstract parameterized code across multi-module systems:

1. **Four First-Class Annotations Attached to AST Coordinates (Not Textual `println`):**
   - **Examples (`E_k`):** Named, color-coded concrete invocations `(receiver_template, arg_exprs, prescript, postscript)` attached directly to functions/methods; multiple examples (happy path, edge case, adversarial witness) run **simultaneously and isolated** from each other.
   - **Probes (`P_loc`):** Side-effect-free observers attached to any AST expression across *any* module (including deep callees far from the example's entry point), displaying chronologically ordered `(example_id, iteration_idx, value_before -> value_after)` tuples.
   - **Replacements (`R_loc -> expr`):** Scoped AST-node overrides active *only* during specified example runs — deterministic mocking/fault-injection without polluting production code or adding DI boilerplate!
   - **Assertions & Loop/Activation Sliders:** Per-example invariants plus interactive scrubbing that projects all probes inside a scope onto a single activation step $t$.
2. **Solving the "Diamond Problem of Live Programming" (2024):**
   - Local probes alone fail when a method `velocity:` is reached via multiple distinct call chains within one example (`addAtoms:` vs `initialize`), leaving observed values causally ambiguous ([rein-ramson-lincke-hirschfeld2024-broadening-view-live-programmers-2403.02428.txt](file:///Users/ember/paperbin/rein-ramson-lincke-hirschfeld2024-broadening-view-live-programmers-2403.02428.txt), §2.1).
   - Rein et al. (2024) fuse local probes with **three live cross-cutting call-trace projections**: (a) *Full Call Tree* (exact frame IDs + coroutine/resumed-exception edges), (b) *Summarized Call Paths* (equivalence classes of call stacks from example root to probe, highlighting the **lowest common ancestor frame** in green and painting matching path-color bars directly under each inline probe value!), and (c) *Inline Value Succession Arrows* showing exact temporal predecessor/successor probe hits inside a method on hover.
3. **Failure Modes:**
   - **Whole-Image Instrumentation Tax:** Bytecode-rewriting every method in `Babylonian/S` imposes a **`10×` average / `23×` worst-case** runtime slowdown (§3.1, p. 12), forcing manual package-whitelist filtering and limiting live responsiveness to examples under `<100 ms` uninstrumented runtime.
   - **No Static Early-Cutoff:** Without a fine-grained dependency/signature graph, editing a leaf helper re-runs *all* active examples rather than only examples whose dynamic trace or static cone intersects the edit.

---

### 1.3 Ink & Switch (*Upwelling*, *Patchwork*, *Cambria*) & Jonathan Edwards (*Subtext*, *Chorus*)

#### *Upwelling* (2023) & *Patchwork* (2024): Dissolving the Fishbowl vs. Merge-Hell Dichotomy
- **The "Fishbowl Effect" vs. Stale Branches:** Real-time character-CRDT collaboration forces premature exposure to half-baked edits ("fishbowl effect" — for coding agents, concurrent uncoordinated writes to a shared directory crash compilation mid-edit, as quantified in *AgentRoom* §2.2 where pairwise file collision hits $p \approx 0.20$ at $N=2, K=5$). Conversely, long-lived isolated Git branches accumulate silent semantic drift.
- **Floating Draft Layers (*Upwelling*):** Edits happen in named *Draft Layers* (private or shared) backed by an Automerge CRDT op-log. Accepted drafts append to an immutable linear **Stack** (`main`). Crucially, **all unmerged drafts float atop the Stack**: when Draft $A$ merges onto the Stack, Draft $B$ is notified (`Pending Changes`) and — at a user/agent-chosen quiescent boundary — incorporates $A$'s ops via CRDT join so Draft $B$ always previews the exact post-merge state *before* landing.
- **Formality on Demand & Universal Pointers (*Patchwork*):** Records 100% granular keystroke/edit history automatically, supporting **retroactive branching** (peeling an in-progress edit group off `main` into a branch after realizing it is risky) and decoupling review/diff/commenting from domain storage via **Universal Pointers** (typed anchors into text spans, AST symbols, table cells, or canvas nodes).

#### *Project Cambria* (2020): Bidirectional Edit Lenses & The Compatibility Trilemma
Litt, van Hardenberg, and Henry ([litt-vanhardenberg-henry2020-project-cambria-translate-data-with-lenses.txt](file:///Users/ember/paperbin/litt-vanhardenberg-henry2020-project-cambria-translate-data-with-lenses.txt)) compose bidirectional edit lenses (`rename`, `hoist`, `plunge`, `wrap`, `head`, `convert`, `add/default`) into a **schema graph** translating Automerge CRDT patches between peers running divergent schema versions:
1. **Translate-on-Read, Never Eagerly on Write (p. 494–500):** Early prototypes translated writes eagerly into all known schemas, failing catastrophically when a write raced with concurrent registration of a new schema. Storing the canonical op-log tagged with the **writer's schema hash** and composing shortest-path lenses **lazily on read** is both race-free and $O(1)$ on write.
2. **The Interoperability Trilemma (p. 462–480):** Across lossy schema changes (e.g., `assignee: string | null` $\leftrightarrow$ `assignees: string[]`), **no lens can simultaneously satisfy all three of:**
   - *Consistency* (both views observe projections of one underlying state),
   - *Conservation* (an older/narrower view never destroys hidden fields it cannot observe — identical to `obend`'s `Form.peval` `residual_reads_nothing_known`!), and
   - *Predictability* (local `PutGet` holds: deleting `"Bob"` in the scalar view shouldn't make `"Alice"` pop into the box!).

#### Jonathan Edwards — *Subtext* (OOPSLA 2005) & *Chorus* (LIVE 2016)
- **Isomorphic, Continual Copying & Link Conservation ([edwards2005-subtext-uncovering-simplicity-of-programming.txt](file:///Users/ember/paperbin/edwards2005-subtext-uncovering-simplicity-of-programming.txt), §3.2–4.2):** Subtext banishes symbolic identifier lookup as the ground truth of binding. Program trees consist of *structures* and *first-class UID links* (`source` pointers); human-readable names are **purely non-semantic display labels** ("every label could be `foo`, confusing the programmer no end, but not the computer"). Calling or instantiating a prototype creates a lazy *continual copy*; child **variants** block upward projection (**divergences**) while continuing to inherit non-overridden parent edits (identical to *Worlds* forward percolation!), with `revert` and `equalize` (upward commit) as duals. Moving a node preserves link topology (*Link Conservation*).
- **Live Schema+State Transactions (*Chorus*, [edwards2016-chorus-live-programming-manifesto.txt](file:///Users/ember/paperbin/edwards2016-chorus-live-programming-manifesto.txt), §3):** Unifies code, schema, and persistent database into one typed tree where schema edits run inside long-lived isolated transactions concurrent with live user traffic and can either migrate current state forward *or* replay full historical event logs retroactively as continuous regression witnesses.

#### Architectural Steals for `sig-v2` & `obend` (Front 1)
1. **Upgrade `sig-vcs` Worktrees into First-Class Sprouted `World` Refs (`refs/sig/worlds/<world_id>`):** Combine *Worlds* continuous forward percolation + *Upwelling* floating drafts: each active agent run operates in a sprouted `World` over `BareHost` (`crates/sig-vcs`). When a sibling run lands on `main` via `MergeTrain`, `sigd` computes whether the landed `SymbolImpactCone` (`sig-analyze`) intersects the active run's **read/write symbol set** (`reads_w`, `writes_w`). If disjoint, the active world **percolates forward automatically at its next tool-turn boundary** without interrupting the agent; if overlapping, `sigd` flags a `PendingPercolation` alert before conflict accumulates.
2. **Adopt Babylonian `Replacement` + `Example` Annotations in `multiverse_witness_api.rs`:** Instead of running 64 heavyweight full-repo shell sweeps (`MAX_REPO_SWEEP_UNIVERSES = 64` at [multiverse_witness_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/multiverse_witness_api.rs#L50)), bind curated `BabylonianExample` fixtures directly to `(file, DefId)` nodes so sub-`50ms` targeted witnesses re-run automatically whenever a symbol's reverse cone changes.
3. **For `obend` (`Vault/Replay.lean:82`):** Steal *Cambria*'s **writer-pinned log + lazy read-time lens graph** to solve `obend`'s open "migration-time relinking" gap without rewriting historical `cSHAKE256`-chained vault turns!

---

## 2. Total Live Images Where Conflicts & Incomplete Edits Stay Well-Typed & Runnable (*Hazel*, *Grove*, *Unison*, *Lisp Conditions & Restarts*)

### 2.1 *Hazelnut* (POPL 2017), *Hazelnut Live* (POPL 2019), & *Marked Lambda Calculus* (POPL 2024)

Conventional compilers and merge tools suffer from the **Semantic Gap Problem**: ~40% of real-world IDE edits leave source text syntactically malformed ([omar2019-hazelnut-live-live-functional-programming-typed-holes.txt](file:///Users/ember/paperbin/omar2019-hazelnut-live-live-functional-programming-typed-holes.txt), §1), and a single unresolved Git `<<<<<<<` marker or type mismatch blinds downstream typechecking, LSP navigation, and test execution.

1. **Bidirectional Hole Membranes (*Hazelnut* POPL 2017 & *MLC* POPL 2024):**
   - Empty expression/type holes $\llparenthesis\![\!]\!\rrparenthesis^u$ synthesize the gradual unknown type $?$, which is universally consistent ($? \sim \tau$ and $\tau \sim ?$, reflexive and symmetric, **intentionally non-transitive** so $\mathsf{Int} \sim \,?\, \sim \mathsf{Bool} \not\Rightarrow \mathsf{Int} \sim \mathsf{Bool}$!).
   - Type-inconsistent expressions are wrapped in **non-empty marked holes** (e.g., $\llparenthesis \check{e} \rrparenthesis_{\not\sim} \Leftarrow \tau$ when $\check{e} \Rightarrow \tau'$ and $\tau \not\sim \tau'$; free variables become $\llparenthesis x \rrparenthesis_{\emptyset} \Rightarrow ?$, [zhao-maroof-dukkipati-blinn-pan-omar2024-total-type-error-localization-holes.txt](file:///Users/ember/paperbin/zhao-maroof-dukkipati-blinn-pan-omar2024-total-type-error-localization-holes.txt), §2.1.2–2.1.3).
   - **Marking Totality & Well-Formedness (Theorems 2.1 & 2.2, Agda-mechanized):** For *every* syntactically well-formed unmarked expression $e$ and context $\Gamma$, bidirectional marking $\Gamma \vdash e \leadsto \check{e} \Rightarrow \tau$ is **total**, **deterministic**, and **erasure-preserving** ($\check{e}^{\square} = e$), guaranteeing zero cascading downstream false errors.
   - **Neutral Unification Layer (§4):** Global unification constraints solve only for provenance-tagged type holes $?^q$. Conflicting uses of an unannotated binding never arbitrarily blame the last call site; they mark the *hole itself* unfillable and offer **maximal consistent subsets** as interactive candidate types.
2. **Evaluating *Around* Holes via CMTT Hole Closures (*Hazelnut Live* POPL 2019, §3–4):**
   - Elaboration produces internal terms $d$ typed under a **Contextual Modal Type Theory (CMTT) hole context** $\Delta$ with entries $u :: \tau[\Gamma]$, equipping every hole instance with an explicit **hole closure environment** $\sigma : \Gamma$ ($\Delta; \Gamma_{\text{ext}} \vdash \llparenthesis\![\!]\!\rrparenthesis^u_\sigma : \tau$ and $\Delta; \Gamma_{\text{ext}} \vdash \llparenthesis d \rrparenthesis^u_\sigma : \tau$).
   - Substitution records live bindings into the closure rather than aborting:
     $$[d/x]\llparenthesis\![\!]\!\rrparenthesis^u_\sigma = \llparenthesis\![\!]\!\rrparenthesis^u_{[d/x]\sigma}, \qquad [d/x]\llparenthesis d' \rrparenthesis^u_\sigma = \llparenthesis [d/x]d' \rrparenthesis^u_{[d/x]\sigma}$$
   - Dynamic cast mismatches step to **indeterminate failed casts** $d\langle \tau_1 \Rightarrow ? \not\Rightarrow \tau_2 \rangle$ (`ITCastFail`) rather than throwing fatal exceptions, and evaluation proceeds **inside** non-empty error holes (`FHNEHoleInside`: $E ::= \dots \mid \llparenthesis E \rrparenthesis^u_\sigma$).
   - **Total Progress & Fill-and-Resume Commutativity (Theorems 3.11 & 4.2):** Every closed well-typed incomplete term either steps ($d \mapsto d'$), is a `boxedval`, or is `indet` (an evaluation spine blocked strictly on a hole closure or failed cast in elimination position). Filling hole $u$ with $\Delta; \Gamma' \vdash d' : \tau'$ via contextual substitution $\llbracket d'/u \rrbracket \llparenthesis\![\!]\!\rrparenthesis^u_\sigma = [\llbracket d'/u \rrbracket \sigma]d'$ **commutes with reduction**:
     $$d_1 \mapsto^* d_2 \implies \llbracket d'/u \rrbracket d_1 \mapsto^* \llbracket d'/u \rrbracket d_2$$
     allowing live evaluation to resume directly from cached hole closures without restarting from `main` (valid for pure/deterministic reducers; requires世界-scoped replay when non-commutative I/O effects occur).

---

### 2.2 *Grove: Collaborative Structure Editing* (POPL 2025) — First-Class Typed Conflict Holes

Adams, Griffis, Porter, Satish, Zhao, and Omar ([adams-griffis-porter-satish-zhao-omar2025-grove-collaborative-structure-editing.txt](file:///Users/ember/paperbin/adams-griffis-porter-satish-zhao-omar2025-grove-collaborative-structure-editing.txt)) eliminate heuristic `diff` synthesis and 3-way OT/line-merge entirely, turning the repository itself into a **commutative graph CmRDT whose decomposition yields syntax trees with first-class typed conflict holes**.

#### Exact Graph CmRDT & Bijective Grove Decomposition (§3.1–3.2, Agda-Mechanized)
1. **2P-Set Labeled Directed Multigraph:**
   - Vertices $v = (u, k) \in \mathcal{V} = \mathcal{U} \times \mathcal{K}$ pair a globally unique vertex UID $u$ with an AST constructor $k$ of child positions $\mathsf{arity}(k) \subseteq \mathcal{P}$.
   - Locations $\ell = (v, p) \in \mathcal{L}$ ($p \in \mathsf{arity}(k)$) are child slots; edges $\varepsilon = (w, \ell, v_{\text{dst}}) \in \mathcal{E} = \mathcal{W} \times \mathcal{L} \times \mathcal{V}$ carry edge UID $w$.
   - State is a map $g : \mathcal{E} \to \Sigma$ over the 3-element join-semilattice $\Sigma = \{\bot \sqsubset \top \sqsubset \dagger\}$ (`uncreated` $\sqsubset$ `live` $\sqsubset$ `permanently deleted`).
   - **The Entire Patch Language (`+ε = (⊤, ε)`, `−ε = (†, ε)`):**
     $$g \xrightarrow{(s, \varepsilon)} g[\varepsilon \mapsto s \sqcup g(\varepsilon)]$$
     - **Theorem 3.2 (Unconditional Patch Commutativity):** Because $(\Sigma, \sqcup)$ is an associative, commutative, idempotent join-semilattice and `Relocate(ℓ_new)` deletes incoming edges `(†, (w, ℓ_old, v))` while inserting fresh edges `(⊤, (w', ℓ_new, v))` **pointing to the exact same vertex UID $v$**, *all edits — including concurrent edits inside a concurrently relocated subtree — commute unconditionally without heuristics!*
2. **Exact Classification & $O(|V|\log|V| + |E|\log|V|)$ Decomposition into Partitioned Groves:**
   - Let $G = \{\varepsilon \mid g(\varepsilon) = \top\}$ be the live subgraph. Every vertex $v$ falls into **exactly one** mutually exclusive root class (Lemma 3.8):
     - **NP root** (`|parents_G(v)| = 0`): distinguished program root $\ell_r$ or deleted/orphaned subtrees;
     - **MP root** (`|parents_G(v)| > 1`): **relocation conflict** (two branches moved $v$ to two different parent locations!);
     - **U root**: minimal-UID vertex along a **disconnected unicycle** ($v_1 \leftarrow \dots \leftarrow v_n = v_1$ with every $|\mathsf{parents}_G(v_i)| = 1$, arising when Alice moves $A$ under $B$ while Bob moves $B$ under $A$!);
     - **Non-root** (`|parents_G(v)| = 1`, acyclic to an NP/MP/U root).
   - `decompLoc_G(ℓ)` maps child count at location $\ell$ directly to `ChildTerm`:
     - `0` live out-edges $\implies$ **Empty Hole** `${}^\ell\square$;
     - `1` live out-edge $(w, v')$ $\implies$ `${}^w \mathsf{decompChild}_G(w, v')$;
     - `>1` live out-edges $\implies$ **Local Conflict Hole** ${}^\ell\{{}^{w_i}\mathsf{decompChild}_G(w_i, v_i)\}_{i < n}$;
     - where `decompChild_G(w, v')` emits a **Relocation Conflict Reference** $\bullet_{(w, v')}$ if $v'$ is an MP root, a **Unicycle Conflict Reference** $\blacktriangle_{(w, v')}$ if $v'$ is a U root, and recurses otherwise.
   - **Theorem 3.18 (Exact Bijection):** $\mathsf{recomp}(\mathsf{decomp}(G)) = G$ — zero graph structure is ever lost when projecting to trees!

#### Exact Static Semantics of Conflict Holes (§5.2, Rules `MKSLocalConflict`–`MAUnicycleConflict`)
1. **Local Conflict Holes `${}^\ell\{{}^{w_i} e_i\}_{i<n}$:**
   - **Synthetic Marking (`MKSLocalConflict`):** Marks every branch $e_i \leadsto \check{e}_i \Rightarrow \sigma_i$ under $\Gamma$, while the conflict node *as a whole* synthesizes $?$ (`?^{exp(\ell)}`), insulating callers from the unresolved merge! Unification (`MSLocalConflict`) emits $\bigcup_i C_i \cup \{?^{\mathsf{exp}(\ell)} \approx \check{\sigma}_i\}_{i<n}$: if all branches agree on `Int`, callers see `Int`; if Alice wrote an `Int` and Bob wrote a `String`, callers see `?` without cascading errors!
   - **Analytic Marking (`MKALocalConflict`):** Checks *every* conflicting branch against the expected type $\sigma$ ($\Gamma \vdash e_i \leadsto \check{e}_i \Leftarrow \sigma$), immediately flagging inside the conflict widget if Alice's branch typechecks in context while Bob's branch violates the caller's expected type!
2. **Relocation & Unicycle References (`._{(w,v)}`, `\hat{}_{(w,v)}`):** Synthesize $?^{\mathsf{ref}(w)}$ while recording every candidate site's context and mode $(v, w, \Gamma, \mathsf{syn} \mid \mathsf{ana}(\check{\sigma}))$ into a **Location Conflict Context $L$**, enabling the IDE/agent to inspect how the moved subtree typechecks at each competing destination.
3. **Theorem 5.1 (Marking Totality for Groves):** Every reachable collaborative graph state — regardless of concurrent local, move, or cyclic conflicts — has a unique, total static typing derivation.

#### Subtle Failure Modes of *Grove* (Crucial to Guard Against!)
1. **Silent Edits Under Orphaned Subtrees (§2.3.4):** If Bob deletes edge $e_{\text{parent}}$ to subtree $T$ while Alice edits deep inside $T$, patches commute cleanly (`NP` partition retains $T$ with Alice's edits), **silently disconnecting Alice's new work from the root** unless an explicit **Orphaned-Edit Detector** flags live edits inside `NP \ {v_r}` as a Modify/Delete conflict!
2. **Convergent Identical Edits Have Distinct UIDs (§2.4.1):** If Alice and Bob both fill `${}^\ell\square$ with literal `42`, distinct vertex UIDs create a spurious `{ 42_u1 | 42_u2 }` conflict unless an AST-hash quotient rule auto-collapses α-equivalent conflict branches.
3. **Tombstone Growth:** Because 2P-Set deletion (`†`) is permanent, long-lived repositories accumulate dead edges unless epoch-compacted behind causal checkpoints.

---

### 2.3 *Unison* Content-Addressed Definitions & Kent Pitman's *Common Lisp Condition/Restart Protocol*

#### *Unison*: `#hash`-Pinned ASTs & Non-Breaking Refactoring Frontiers
In Unison ([unison2026-docs-the-big-idea-content-addressed-code.txt](file:///Users/ember/paperbin/unison2026-docs-the-big-idea-content-addressed-code.txt)), every term and type definition is canonicalized by replacing local parameter names with positional de Bruijn indices (`#arg1`) and replacing all free term/type references with their **512-bit SHA3 content hashes** (`increment = (#arg1 -> #a8s6df921a8 #arg1 1)`):
1. **Names Are Mutable Metadata Pointers (`Intention` $\to$ `Extension`):** Renaming `foo` to `bar` mutates *only* the namespace table (`Name -> Hash`), producing a **zero-byte AST diff**, zero rebuilds, and zero downstream breakage.
2. **Permanent Memoization of Typechecking & Pure Tests:** Because `#hash` pins the *entire transitive dependency DAG*, once any node or agent typechecks `#h` or passes a deterministic pure test on `#h`, that certificate is permanently valid in the CAS store (`0` cache-invalidation bugs).
3. **The "Second Skyscraper" Propagation Frontier (`update` Workflow):**
   - When an agent edits `foo#h1` into `foo#h2`:
     - **Case A (Signature-Preserving Edit):** UCM automatically rewrites direct callers `caller#c1(foo#h1)` $\to$ `caller#c2(foo#h2)` up the reverse dependency cone without creating a branch.
     - **Case B (Signature-Changing Edit):** Existing callers remain bound to `foo#h1` (**100% of the codebase stays compilable and runnable!**). UCM creates an explicit refactoring branch (`/update134`) and populates a **tracked `todo` propagation frontier** listing only the direct reverse dependents whose types no longer unify with `foo#h2`.
   - **Documented Unison Failure Modes (Rebecca Mark 2023):** (a) *Accidental Hash Leakage* (pretty-printing raw `#a8s6df` into scratch buffers when two definitions compete for one human name); (b) *Hidden `todo` Drift* if callers bound to stale `#h1` aren't surfaced visually on `main`; and (c) *Cyclic Edit-Order Loops* on mutually recursive type updates unless strongly connected components (SCCs) are updated atomically as one group.

#### Kent Pitman — *Common Lisp / Symbolics Zetalisp Condition & Restart System* as an Agentic Repair Protocol
Pitman ([pitman-conditions-2001.html.txt](file:///Users/ember/.gemini/antigravity-cli/brain/51c9d424-91ca-4dd9-a7e4-cfa76421b898/scratch/pitman-conditions-2001.html.txt)) shows why `try/catch` exceptions are fatally impoverished for autonomous recovery: **throwing unwinds the stack, destroying the exact dynamic state and local continuation options needed to repair the problem in place.**

Common Lisp (inheriting Symbolics Zetalisp's *New Error System*) splits exceptional situations into **three orthogonal, decoupled roles**:
1. **Signaler (`signal` / `error`):** Detects an anomaly or ambiguity and packages a typed `CONDITION` object (not just errors — resource limits, schema drift, merge conflicts, blocked slots) **without deciding policy**.
2. **Restart Establisher (`restart-case` / `restart-bind`):** Low-level code that owns local state registers **named first-class continuations (`restarts`)** on the dynamic stack, each carrying programmatic parameters, `:report` descriptions, and `:test` applicability predicates (e.g., `use-value`, `store-value`, `keep-old-pin`, `rewrite-caller`, `insert-conflict-hole`).
3. **Handler (`handler-bind`, NOT `handler-case`):** Runs **inside the dynamic context of `signal` BEFORE any stack unwind occurs**, introspecting available restarts reflectively via `(compute-restarts c)` / `(find-restart tag c)` *without* committing to a transfer until invoking `(invoke-restart r args...)` (or declining by returning normally so outer handlers or a human debugger proxy can arbitrate).
4. **Pitman's 2001 Multi-Advisor Prophecy (lines 472–487):** Pitman explicitly notes the next evolutionary step beyond Common Lisp: handlers that *return structured candidate restart rankings with motivations, consequences, and quality scores* so multiple "sources of wisdom" (e.g., static analyzer + cross-family reviewer + human cofounder) can confirm before invoking the continuation!

#### Architectural Steals for `sig-v2` & `obend` (Front 2)
1. **Unify `sig-intentions::SupportSheaf` (`Blocked { dead_supports }`), Unison Propagation Frontiers, and Common Lisp Restarts:** Notice that `sig-intentions` ([sheaf.rs](file:///Users/ember/sig/sig-v2/crates/sig-intentions/src/sheaf.rs#L129-L146)) *already* implements `obend`'s 4-valued `SlotReading<C>` (`Empty | Rejected | Usable | Blocked { candidate, dead_supports }`) and `renew_slot`! Today `LocusId` tracks only coarse `RepoBranch`, `Doc`, `TestSuite`, `DissentFree`. Extending `LocusId` with `DefSig { repo_id, def_id }` (`PinValue::Digest(sig_blake3)`) turns **every cross-symbol caller in `sig-v2` into a Unison/Obend `Slot`**: when `foo`'s `sig_blake3` mutates, `apply_world_delta` transitions affected callers to `SlotReading::Blocked { dead_supports }` in $O(|\text{callers}(foo)|)$ time and surfaces Pitman-style **typed `RestartOption`s** (`PinToOldHash`, `AutoAdaptViaLLM`, `WrapInConflictHole`, `EscalateToCommonGround`)!
2. **Replace Destructive Textual Hunks in `sig-vcs::conflict_algebra` with Typed Grove Conflict Nodes:** Today [conflict_algebra.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/conflict_algebra.rs#L84-L162) runs `imara_diff` Histogram line-diff and refuses to write a merged Git blob whenever `file.hunks` is non-empty (leaving the merge blocked until full-file replacement bytes arrive via `resolve_conflict_tree`). Upgrading `ConflictHunkWire` to carry Grove-style typed AST alternatives (`LocalConflict`, `RelocationConflict`, `OrphanedEditWarning`, `DuplicateSignatureConflict`) lets conflicted worlds compile, typecheck, and run tests *before* human resolution!

---

## 3. Semantic / AST Patch Commutation & Demand-Driven Incremental Certification

### 3.1 Patch Category Theory (*Mimram & Di Giusto / Pijul*, *Homotopical Patch Theory*, *MRDTs*, *Jujutsu*)

1. **Mimram & Di Giusto (2013) — *A Categorical Theory of Patches* ([mimram-digiusto2013-categorical-theory-of-patches.txt](file:///Users/ember/paperbin/mimram-digiusto2013-categorical-theory-of-patches.txt)):**
   - Models clean linear files as objects $[n] \to L$ in the free monoidal category $\mathcal{L}$ generated by line insertions $\eta_a : I \to a$ ($s_i^n$) and deletions $\varepsilon_a : a \to I$ ($d_i^n$) satisfying simplicial identities ($s_{j+1}^{n+1} s_i^n = s_i^{n+1} s_j^n$, $d_i^n s_i^n = \mathsf{id}_n$). Morphisms are partial injective order-preserving maps tracking surviving lines.
   - Merging coinitial patches $B \xleftarrow{g} A \xrightarrow{h} C$ is universal **pushout** $(E, h/g, g/h)$. Because conflicting edits lack pushouts in $\mathcal{L}$, Mimram & Di Giusto construct the **free finite conservative cocompletion $\mathcal{P} \hookrightarrow \widehat{\mathcal{L}}$** (limit-preserving presheaves over $\mathcal{L}$, Theorem 6 & Theorem 32):
     - Concrete objects of $\mathcal{P}$ are **finite pointed transitive graphs** (`pGraph`: vertices $[n] \uplus \{\bot_{\text{deleted}}\}$ labeled by $L$ with a transitive relation $x \to y$, which **necessarily admits cycles** when concurrent patches reorder items!).
     - A repository is a **categorical event structure** $(E, \le, \#, \lambda : \mathcal{T}(E) \to \mathcal{L})$ whose conflict relation $\#$ vanishes ($\#_0 = \emptyset$) upon embedding $I \circ \lambda : \mathcal{T}(E) \to \mathcal{P}$ (Definition 35): **every set of causally valid patches merges associatively, commutatively, and idempotently via graph pushout without nested conflict markers!**
   - **Pijul vs. Grove:** Pijul operates on linear text lines and requires causal delivery so vertices exist before edge deletion; Grove ([adams-griffis-porter-satish-zhao-omar2025-grove-collaborative-structure-editing.txt](file:///Users/ember/paperbin/adams-griffis-porter-satish-zhao-omar2025-grove-collaborative-structure-editing.txt), §6.3.2) lifts vertices to *typed AST constructors* and embeds vertex metadata directly inside edge commands `(s, (w, (v_src, p), v_dst))`, achieving **causal-order-free full commutativity**.
2. **Angiuli, Morehouse, Licata & Harper (2014) — *Homotopical Patch Theory* ([angiuli-morehouse-licata-harper2014-homotopical-patch-theory.txt](file:///Users/ember/paperbin/angiuli-morehouse-licata-harper2014-homotopical-patch-theory.txt)):**
   - Encodes repository schemas/contexts as 0-cells (points), invertible patches as 1-paths ($p : A = B$ with $\mathsf{refl}$, $p \cdot q$, $!p$), and commutation/cancellation laws as 2-paths in a Higher Inductive Type (HIT). Darcs-style cherry-picking and merging reduce to **pseudocommutation** $\mathsf{pc}(f, g) = (h, k)$ satisfying three exact axioms (§3, p. 4): (i) composition preservation $f \cdot g = h \cdot k$, (ii) involution $\mathsf{pc}(h, k) = (f, g)$, and (iii) inverse rotation $\mathsf{pc}(g, !k) = (!f, h)$. **Failure Mode:** Darcs conflictors can suffer exponential blowup when commuting chains of conflicting patches because $\mathsf{pc}$ is partial/non-canonical on conflicts, whereas $\mathcal{P}$ / Grove / `jj` embed conflicts directly into the state space so merge is total.
3. **Kaki et al. (OOPSLA 2019) — *Mergeable Replicated Data Types (MRDTs)* ([kaki2019-mergeable-replicated-data-types-oopsla19.txt](file:///Users/ember/paperbin/kaki2019-mergeable-replicated-data-types-oopsla19.txt)) & *Jujutsu* (`jj`):**
   - Given any inductive data structure $D$ equipped with an invertible relational Galois abstraction $(\alpha, \gamma)$ into sets/relations (e.g., membership $R_{\text{mem}}$ and occurs-before $R_{\text{ob}}$), the 3-way LCA merge over Git's content-addressed ODB is synthesized closed-form as:
     $$R(v_{\text{merged}}) = \big(R(l) \cap R(v_1) \cap R(v_2)\big) \cup \big(R(v_1) \setminus R(l)\big) \cup \big(R(v_2) \setminus R(l)\big)$$
     followed by $\gamma$ concretization! Dually, *Jujutsu* (`jj`) represents conflicted trees in Git ODB as formal multiset sums $A + B - C$ (`adds - removes`), making rebase of conflicted commits associative and eliminating `git rerere` / nested `<<<<<<<` pathology.

---

### 3.2 Syntactic & Semistructured 3-Way AST Merge (*GumTree*, *Spork*, *LastMerge*, *Mergiraf / MergirafSemi*)

When agents run standard text-based CLIs (`claude`, `agy`, `vim`, `rustfmt`) rather than a captive structure editor, edits arrive as `(Base, Left, Right)` source blobs. Four landmark papers establish the exact engineering laws here:

1. **GumTree (Falleri et al., ASE 2014 — [falleri2014-ase-gumtree-fine-grained-source-code-differencing.txt](file:///Users/ember/paperbin/falleri2014-ase-gumtree-fine-grained-source-code-differencing.txt)):**
   - Avoids NP-hard move-edit-distance and $O(n^3)$ RTED (which OOMs/times out on `17%` of real Java/JS commits, §4.2) via a **$O(n^2)$ worst-case (`20 ms` Java / `74 ms` JS mean) two-phase matcher**:
     - *Phase 1 (Top-Down Greedy Height-Indexed Priority Queue, `minHeight = 2`):* Hashes subtrees (Merkle structural hash) to match maximal isomorphic subtrees in $O(1)$ per check; ambiguous multi-matches are ranked by parent Dice similarity.
     - *Phase 2 (Bottom-Up Container + Bounded Recovery, `minDice = 0.5`, `maxSize = 100`):* Post-order matches unmatched internal nodes sharing $>50\%$ anchored descendants:
       $$\mathsf{dice}(t_1, t_2, M) = \frac{2 \cdot |\{x \in s(t_1) \mid \exists y \in s(t_2), (x, y) \in M\}|}{|s(t_1)| + |s(t_2)|}$$
       then runs exact tree-edit recovery (`RTED`/`Chawathe`) *only* on residual unmatched subtrees of size $<100$. Across `12,792` fine-grained JDT ASTs, GumTree produces shorter edit scripts than ChangeDistiller in **`80.97%`** of cases (vs `1.37%` worse).
2. **Spork (Larsén, Falleri, Baudry, Monperrus, IEEE TSE 2022 — [larsen-falleri-baudry-monperrus2022-spork-structured-merge.txt](file:///Users/ember/paperbin/larsen-falleri-baudry-monperrus2022-spork-structured-merge.txt)):**
   - Adapts Lindholm's XML `3DM` algorithm to code via **Parent-Child-Successor (`PCS`) triples** $\mathsf{pcs}(\text{parent}, \text{pred}, \text{succ})$ with virtual boundary sentinels $(\bot, \vdash, \dashv)$ plus separate **content sets** $c(v, m)$ (so renaming a method `c(01, "sum")` merges cleanly with editing its body or adding `public` + `static` modifiers!).
   - **Three Crucial Fixes Over Raw `3DM`:**
     1. *Virtual Slot Separator Nodes (§3.3.2, Fig. 4):* Inserts mandatory virtual nodes (`parameters`, `thrown`) so appending a parameter never collides with adding a `throws` clause at the boundary!
     2. *Conservative Left$\leftrightarrow$Right Classmapping (§3.3.1):* Only equates `v_left` and `v_right` if neither matched `Base` *and* their parents already share a class representative (preventing unrelated `int x` parameters in different methods from cross-wiring!).
     3. *High-Fidelity Source Slice Reuse (§3.5):* Re-emits verbatim byte slices from `Base`/`Left`/`Right` for any subtree originating from a single revision, cutting formatting drift by **`78%`** (`65` vs `308.5` line diff median), conflict hunks by **`40%`**, and conflicting lines by **`63%`** (`2,446` vs `13,975`) across `1,740` Java merges with **`0` timeouts** (vs `16` timeouts for JDime).
3. **LastMerge (2025) & Mergiraf / MergirafSemi (2026) — THE FALSE-NEGATIVE DISCOVERY ([lastmerge2025-language-agnostic-structured-code-integration-2507.19687.txt](file:///Users/ember/paperbin/lastmerge2025-language-agnostic-structured-code-integration-2507.19687.txt), [mergirafsemi2026-language-agnostic-semistructured-merge-2608.11345.txt](file:///Users/ember/paperbin/mergirafsemi2026-language-agnostic-semistructured-merge-2608.11345.txt)):**
   - Both generalize AST merge across polyglot repositories via **Tree-sitter Concrete Syntax Trees (CSTs)** (which retain comments, punctuation, and exact byte spans!) plus declarative per-language **profiles** specifying:
     - **Commutative parents:** `use`/`import` blocks, `struct` fields, `trait`/`impl`/`class` member lists, modifier sets, `Cargo.toml`/`package.json` maps — merged as MRDT sets $L_{\text{children}} \setminus (B \setminus R) \cup (R \setminus B)$!
     - **Signature keys** (Tree-sitter S-expression queries `@name`, `@params`): post-merge pass flags **Duplicate Signature Conflicts** when Left and Right independently add `fn sum(...)` at opposite ends of a file (catching silent overrides/compile errors that `git merge` misses!).
     - **Delete/Modify Covering Check (*Mergiraf*):** In `3DM`, deleting parent block $E$ on Right silently drops Left's edits inside $E$! Mergiraf tracks all deleted base nodes and checks whether every modified descendant $D \subseteq E$ was *relocated elsewhere in Right*; if covered, the move+edit merges cleanly; if not covered, it raises an explicit Delete/Modify conflict!
   - **Empirical Bombshell (`21,615` merges across Rust, TypeScript/JS, Python, Go, Java — *MergirafSemi* Table 1):**
     - On `4,253` real Rust merges, **fully structured CST merge (`Mergiraf`) resolves `88.38%` of conflicts (`9` aFPs) ONLY by silently introducing `81` Added False Negatives (`aFNs` — merges that fail to compile or fail tests!)**, whereas **semistructured CST merge (`MergirafSemi`, truncating function bodies to line-merge while keeping declarations/imports/signatures structural) cuts Rust `aFNs` by `3.1×` (`81` $\to$ `26`) and Phase-2 median latency by `8.7×` (`781.9 ms` $\to$ `89.5 ms`)!**
     - **Root Cause:** Inside imperative statement blocks, two branches inserting non-conflicting AST statements at adjacent PCS positions often mutate shared local state incompatibly. **Structured merge at module/declaration/import/signature level + conservative statement-block merging + mandatory incremental type/test certification is strictly superior to blind statement-level AST auto-merge.**

---

### 3.3 Demand-Driven Incremental Certification (*Adapton*, *Build Systems à la Carte*, *Salsa / `rust-analyzer`*, *IncA*, *Malcom*, *Chordata*) & LSP-Guided LLM Loops

1. **Adapton ($\lambda_{\text{ic}}^{\text{cdd}}$, Hammer et al. PLDI 2014 — [hammer2014-adapton.txt](file:///Users/ember/paperbin/hammer2014-adapton.txt)):**
   - Enforces a static Call-By-Push-Value **layer stratification** $\ell \in \{\mathsf{inner}, \mathsf{outer}\}$: `outer` mutators may `ref`/`set`, while memoized `inner` thunks may only `get`/`force` (purity of the Demanded Computation Graph, DCG). Outer `set` marks reverse-dependent edges dirty without eager recomputation; `force` repairs dirty nodes bottom-up along demanded edges, unlocking *Sharing*, *Swapping*, and *Switching* ($7\times$–$2000\times$ speedups on interactive demand; $1.5\times$–$3.5\times$ overhead if 100% of outputs are forced).
2. **Build Systems à la Carte (Mokhov, Mitchell, Peyton Jones ICFP 2018 — [mokhov-mitchell-peytonjones2018-build-systems-a-la-carte.txt](file:///Users/ember/paperbin/mokhov-mitchell-peytonjones2018-build-systems-a-la-carte.txt)) & Salsa / `rust-analyzer` ([ra-durable.txt](file:///Users/ember/.gemini/antigravity-cli/brain/51c9d424-91ca-4dd9-a7e4-cfa76421b898/scratch/ra-durable.txt)):**
   - Mokhov et al. factor incremental engines into **Scheduler** (`Suspending` for monadic dynamic dependencies `Task Monad k v`) $\times$ **Rebuilder** (`Verifying Traces` with content-hash **early cutoff**, synthesizing Shake + Bazel).
   - **Salsa's Red-Green Algorithm + Backdating:** Global revision `R` increments in $O(1)$ on input write. Each derived query `(Q, key)` stores `(value, verified_at, changed_at, deps)`. To validate `Q(k)` at `R`: recursively check `deps` (`may_have_changed_after(verified_at)`). If any dep's `changed_at > verified_at`, re-execute `Q(k)`; **if `new_val == old_val`, backdate `changed_at` (leave `changed_at` unchanged, set `verified_at = R`) -> EARLY CUTOFF!**
   - **The `rust-analyzer` Signature Firewall:** Splitting `parse_file -> ItemTree (position-independent signatures) -> FnSignature(DefId)` from `FnBody(DefId) -> InferBody(DefId)` ensures that **95%+ of edits (which occur inside function bodies and alter line numbers below the edit!) produce an identical `ItemTree` / `FnSignature`**, backdating `changed_at` and triggering **ZERO re-typechecking of downstream callers!** (Crucial warning from Kladov: *never store byte offsets/line numbers inside signature structs*, or every newline above a function defeats early cutoff!).
   - **Salsa Durability Version Vectors:** Replaces scalar revision `R` with `R = (R_low, R_med, R_high)` (`workspace_volatile`, `locked_manifest`, `stdlib_external`), where `durability(Q) = min_{d in deps(Q)} durability(d)`. Editing a workspace file increments only `R_low`, validating the entire `HIGH`/`MED` query subgraph in **$O(1)$** (eliminating `~300 ms` of dead dependency-graph walks per keystroke!).
3. **Fine-Grained Type & Interpreter Incrementality (*Pacak et al. 2020*, *Malcom 2025*, *Chordata 2026*):**
   - **Pacak, Erdweg, Szabó ([pacak-erdweg-szabo2020-systematic-incremental-type-checkers.txt](file:///Users/ember/paperbin/pacak-erdweg-szabo2020-systematic-incremental-type-checkers.txt)):** Prove that naive Datalog typechecking $\mathsf{typed}(C, e, T)$ fails incrementally because changing one top-level `let id` invalidates the entire context map $C$ for every expression in scope (**Context Propagation Trap**, §2 Challenge 4). Deforesting $C$ into demand-driven upward lexical resolution $\mathsf{findBinding}(x, e, T)$ + side-channel $\mathsf{errors}(e, \text{err})$ keeps updates in tens of milliseconds.
   - **Porter et al. *Malcom* ([porter2025-incremental-bidirectional-typing.txt](file:///Users/ember/paperbin/porter2025-incremental-bidirectional-typing.txt)):** Maintains direct binder$\to$bound-use pointers and prioritizes dirty-type frontier propagation via **Dietz–Sleator order-maintenance structures**, achieving **`275.96×`** incremental typechecking speedups with Agda-proved confluence under interleaved edits.
   - **Kirisame, Porter, Omar, Panchekha *Chordata* ([chordata2026-incremental-live-programming-shortcut-memoization-2603.19560.txt](file:///Users/ember/paperbin/chordata2026-incremental-live-programming-shortcut-memoization-2603.19560.txt)):** Composes CEK small-step rules via Most General Unifiers $(p_1 \mapsto p_2) \circ (p_3 \mapsto p_4) = \sigma_1[p_1] \mapsto \sigma_2[p_4]$ indexed in discrimination trees, speeding up live re-execution across edits by **`13.03×`** (at `19.97×` RAM overhead).
4. **LSP, Code-Graph & Typechecker-Guided LLM Code Editing (2023–2026):**
   - **Monitor-Guided Decoding (Agrawal et al. NeurIPS 2023 — [agrawal-kanade-goyal-lahiri-rajamani2023-monitor-guided-decoding-2306.10763.txt](file:///Users/ember/paperbin/agrawal-kanade-goyal-lahiri-rajamani2023-monitor-guided-decoding-2306.10763.txt)):** Queries LSP at dereference/call/enum/typestate trigger points (`L_θ || M_φ`) to mask invalid subtoken prefixes; `SantaCoder-1.1B + MGD` beats `175B` `text-davinci-003` on compilation rate (`73.03%` vs `62.66%`), with `+21.8%`–`+27.9%` gains on multi-subtoken repository-private identifiers.
   - **ChatLSP / Typed-Hole Static Contextualization (Blinn, Li, Kim, Omar OOPSLA 2024 — [blinn2024-statically-contextualizing-llms-typed-holes.txt](file:///Users/ember/paperbin/blinn2024-statically-contextualizing-llms-typed-holes.txt)):** Unfolds the hole's expected type $\tau$ transitively (`getExpectedType -> extractAliases -> getTypeDefinition` + type-scored context headers, penalizing `?`-heavy incomplete defs) + 2-round total-error-localized repair. Unlike vector RAG, static hole retrieval is **scope-exact and necessarily relevant** (never pulling homonymous `Model`/`Action` types from unrelated components!).
   - **RepoGraph (Ouyang et al. ICLR 2025 — [ouyang2024-repograph-repository-level-code-graph-2410.14684.txt](file:///Users/ember/paperbin/ouyang2024-repograph-repository-level-code-graph-2410.14684.txt)):** Line-level Tree-sitter `def`/`ref` graph (`E_invoke`, `E_contain`, stdlib-filtered) serving $k$-hop ego-graphs (`k <= 2`; `k >= 3` degrades via context noise!), boosting SWE-bench resolve rates by **`+32.8%` relative** across both procedural and agentic harnesses.
   - **Type-Constrained Decoding (Mündler et al. PLDI 2025 — [mundler-marklund-greggio-vechev2025-type-constrained-code-generation-2504.09246.txt](file:///Users/ember/paperbin/mundler-marklund-greggio-vechev2025-type-constrained-code-generation-2504.09246.txt)):** Shows **`94%` of LLM TypeScript compile errors are type errors** (only `6%` syntax!). Prefix automata $L_p = \{s \mid \exists s', s \circ s' \in L\}$ + bounded type-reachability search cut compile errors by **$>50\%$** and lift repair pass rates by **`+30%`**.
   - **AgentRoom (Cho & Lee NeurIPS 2026 — [cho-lee2026-agentroom-concurrent-multi-agent-crdt-workspace-2608.23740.txt](file:///Users/ember/paperbin/cho-lee2026-agentroom-concurrent-multi-agent-crdt-workspace-2608.23740.txt)):** Proves **uncoordinated parallel-merge is worse than a single solo agent** (`0.456` vs `0.544`, $p=0.003$ due to silent file overwrites), and raw CRDT sharing alone yields only `0.575`, whereas pairing the shared workspace with **explicit atomic MCP claim/broadcast primitives** lifts quality to `0.669` and cuts lone-agent stub-and-exit abandonment odds by **`13.7×`** ($p < 10^{-5}$; optimal room size $N=2$, degrading at $N \ge 3$ without structural symbol partitioning!).

---

## 4. Concrete Polyglot Live-Image Design for `sig-v2` (`crates/sig-vcs` + `sig-analyze` + `sig-intentions` + `sigd`) — and Convergence with `obend`

### 4.1 Audit of `sig-v2`'s Current Substrate & Exact Bottlenecks Today

Inspecting `sig-v2` on disk reveals strong building blocks with four sharp seams:
1. [crates/sig-vcs/src/conflict_algebra.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/conflict_algebra.rs#L84-L270): Pure-`gix` worktree-free 3-way merge, **but** uses line-level `imara_diff` (`Algorithm::Histogram`) where adjacent insertions (`import` blocks, `struct` fields, new `pub fn` items, Axum `.route(...)` lines) collide spuriously, and any non-empty `file.hunks` prevents writing a runnable merged tree.
2. [crates/sig-vcs/src/footprint.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/footprint.rs#L21-L346): Already parses Rust, TypeScript/TSX, and Python with `tree-sitter` to distinguish `FileOverlap` from `SymbolOverlap`, **but** stores 1-based line spans (`SymbolSpan { start_line, end_line }`) without position-independent `sig_blake3` vs `body_blake3` digests, and lacks Lean 4 (`SourceLanguage::Lean`).
3. [crates/sig-analyze/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/lib.rs#L192-L226) & [semantic_cone.rs](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/semantic_cone.rs#L78-L375): `SymbolModuleGraph` peels JS/TS barrels cleanly, **but** `analyze_files_with_graph` re-parses `&[SourceFile]` from scratch on every revision (no Salsa `verified_at`/`changed_at` query memoization or Durability vector, and no Rust/Python/Lean cross-file `SymbolModuleGraph`).
4. [crates/sig-vcs/src/merge_train.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs#L386-L450) & [crates/sigd/src/merge_api.rs](file:///Users/ember/sig/sig-v2/crates/sigd/src/merge_api.rs#L114-L195): `compose_batch` drops any `git merge-tree` textual conflict immediately (`ComposeDrop::Conflict`), and `SandboxJudge` checks out full worktrees to run repository-wide `test_cmd` (`300 s` timeout) even when a candidate's `def_pin_blake3` cone is already certified!

---

### 4.2 Architecture of the Bidirectional Polyglot Live Image (`DefGraph` $\leftrightarrow$ `gix` File Trees)

```mermaid
flowchart LR
    subgraph GitLayer["Bare Git ODB (crates/sig-vcs + gix)"]
        WT["Agent Worktrees & Smart-Git Push\n(.rs / .ts / .tsx / .py / .lean)"]
        Refs["refs/sig/worlds/<world_id>\n+ CAS DefGraph Sidecar Blobs"]
    end

    subgraph Lens["Bidirectional CST <-> DefGraph Lens"]
        Ingest["ingest_tree_into_world()\nTree-sitter CST + High-Fidelity Span Slice\n+ Spork/Mergiraf Semistructured 3DM"]
        Project["project_world_to_tree()\nExactTree Byte Reuse +\nTarget-Typed Conflict-Hole Lowering"]
    end

    subgraph Image["Resident Multiverse Image (sig-vcs + sig-analyze + sig-intentions)"]
        W["World Table (Sprout / Read-Pin /\nForward Percolation / Shadow-Join)"]
        Firewall["Salsa Red-Green DB + 3-Tier Durability\nsig_blake3 (Firewall) vs body_blake3 vs def_pin_blake3"]
        Sheaf["SupportSheaf<DefSlot>\nUsable | Blocked(dead_supports) +\nCommon Lisp Restart Options"]
    end

    WT -->|"Checkpoint / Push"| Ingest --> W
    W --> Firewall --> Sheaf
    W -->|"Checkout / Compiler Materialize"| Project --> WT
    W <--> Refs
```

#### Layer 1: Position-Independent Dual-Hash Definition Nodes (`DefNode` & `SigFirewall`)

Replace raw line-span `SymbolSpan` as the primary identity with a canonical, position-independent `DefNode` across **Rust (`tree-sitter-rust` / `RustLex`), TypeScript/TSX (`oxc_parser` + `oxc_semantic`), Python (`tree-sitter-python`), and Lean 4 (`Lean4HeaderAndDeclLex`)**:

```rust
/// Stable logical address of a top-level or member definition across worlds.
#[derive(Clone, Debug, PartialEq, Eq, PartialOrd, Ord, Hash, Serialize, Deserialize)]
pub struct DefKey {
    pub lang: SourceLanguage,      // Rust | TypeScript | Tsx | Python | Lean
    pub module_path: String,       // e.g. "crates/sig-vcs/src/conflict_algebra.rs"
    pub namespace: Vec<String>,    // e.g. ["impl BareHost"] or ["namespace Obend.Slot"]
    pub kind: SymbolKind,          // Function | Method | Struct | Enum | Trait | Theorem | ...
    pub name: String,              // logical identifier (decoupled from rename history via uid)
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct DefNode {
    pub uid: [u8; 16],             // Grove/Subtext persistent node UID across renames/moves
    pub key: DefKey,
    /// Position- & trivia-stripped canonical interface hash (Salsa Early-Cutoff Shield!).
    /// Includes visibility, generic params, param types, return/theorem type, where-clauses,
    /// SQL security attributes, and mounted `/v1/...` route templates.
    /// Excludes line numbers, comments, whitespace, and body/proof tokens!
    pub sig_blake3: [u8; 32],
    /// Normalized AST/token digest of the implementation body or Lean proof term.
    pub body_blake3: [u8; 32],
    /// Unison-style transitive closure pin:
    /// BLAKE3("SIG-DEF-PIN-V1" || sig_blake3 || body_blake3 || sorted(callee_sig_pins))
    pub def_pin_blake3: [u8; 32],
    /// Verbatim byte span `(blob_oid, byte_range)` from originating `gix` blob for zero-diff printing!
    pub exact_origin_slice: Option<(gix::ObjectId, std::ops::Range<u32>)>,
    pub body_state: DefBodyState,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub enum DefBodyState {
    Complete,
    /// Grove/Hazelnut first-class conflict or incomplete hole!
    ConflictHole(TypedConflictHole),
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct TypedConflictHole {
    pub hole_id: String,
    pub kind: ConflictKind, // LocalBody | SignatureClash | RelocationMP | Unicycle | DeleteModifyOrphan | DuplicateSig
    pub expected_sig_src: String,
    pub arms: Vec<ConflictArm>, // >= 2 concurrent alternatives (Base-diffed a la Jujutsu A + B - C)
}
```

> [!IMPORTANT]
> **Why `sig_blake3` + `exact_origin_slice` Solves Both Compiler Churn and Formatting Churn**
> 1. **Early-Cutoff Firewall:** Adding 50 lines of helper code or logging inside `fn merge_text` changes `body_blake3` and shifts every downstream line number in `conflict_algebra.rs`, **but leaves `sig_blake3` of `merge_text` and every sibling function in `conflict_algebra.rs` 100% unchanged!** Under Salsa Red-Green backdating, `changed_at(DefSig(id))` does not advance, so `0` downstream callers are invalidated.
> 2. **Zero Pretty-Printer Diff Noise (Spork §3.5 + Mergiraf `ExactTree`):** Because every unmodified `DefNode` retains `exact_origin_slice: Some((blob_oid, start..end))`, `project_world_to_tree` splices the exact original bytes from `gix` ODB — preserving comments, alignment, and `rustfmt`/`prettier` style byte-for-byte (`GetPut` identity!).

---

#### Layer 2: Bidirectional CST $\leftrightarrow$ `DefGraph` Lens & Polyglot Semistructured Merge (`crates/sig-vcs`)

How do standard file-based tools (`cargo`, `tsc`, `pytest`, `lake`, `git push`) and `DefGraph` stay in lockstep?

1. **Ingestion (`ingest_tree_into_world(base_world, git_tree_oid) -> WorldDelta`):**
   - Diffs `gix` tree entries in $O(|\text{changed blobs}|)$ using `BareHost` (`<1 ms`, zero subprocesses).
   - Parses only changed blobs into lossless CSTs (`tree-sitter` for `.rs`/`.py`/`.lean`, `oxc_parser` for `.ts`/`.tsx`).
   - **GumTree-Style Two-Phase Identity Matching (`uid` Continuity):** Matches post-edit `DefNode`s against `base_world` `DefNode`s in the file (and across renamed/split files in the commit) via: (i) exact `(kind, name)` + `sig_blake3`, (ii) exact `body_blake3` (detecting **pure rename/move** and preserving `uid`!), and (iii) bottom-up token Dice similarity $> 0.6$ when both signature and body were edited simultaneously.
2. **Commutative Container Merge + Semistructured Body Merge (Replacing Line-Only `conflict_algebra.rs`):**
   - **Level A — Commutative Unordered CST Containers (MRDT / Mergiraf Profile):**
     - Rust: `use_declaration` groups, `mod` items, `struct` named `field_declaration_list`, `trait`/`impl` item sets, `Cargo.toml` dependency tables.
     - TypeScript: `ImportDeclaration` / `ExportNamedDeclaration` specifiers, `TSInterfaceBody` properties, object-literal route/command registries.
     - Python: `import_statement` / `import_from_statement` sets, class method sets.
     - Lean 4: `import` header sets (`obb cone`-compatible!), independent `theorem`/`def`/`lemma` declarations when neither references the other's newly added name.
     - Merged via MRDT set algebra $L \setminus (B \setminus R) \cup (R \setminus B)$ + **Mandatory Duplicate-Signature Trap** (two lanes independently adding `pub fn foo` emit `ConflictKind::DuplicateSig` rather than a silent compile error!).
   - **Level B — Intra-Body Merge (Obeying MergirafSemi's Rust `aFN` Law!):**
     - Inside function/theorem bodies, apply `imara_diff` Histogram 3-way merge **guarded by Grove's Orphaned-Edit Covering Check** (if Right deletes a block `B_sub` that Left edited, verify whether `B_sub`'s subtree hash relocated elsewhere in Right; if not, emit `ConflictKind::DeleteModifyOrphan`).
     - Whenever intra-body or signature hunks conflict, **do NOT emit `<<<<<<<` markers and do NOT drop the candidate from the world!** Internalize the conflict as `DefBodyState::ConflictHole(TypedConflictHole)`!

---

#### Layer 3: How External Compilers (`cargo`, `tsc`, `pytest`, `lake`) Compile & Test Conflicted Worlds!

This is the linchpin bridge between Grove/Hazelnut theory and real polyglot toolchains: **`project_world_to_tree(world_id, mode: ProjectionMode)`** materializes a valid, type-correct `gix` tree for external compilers *even when `world_id` contains unresolved `ConflictHole`s*!

| Language & Toolchain | Projected Well-Typed Surface Code for `ConflictHole(h_id)` | Static & Dynamic Behavior Under Real External Compiler |
|---|---|---|
| **Rust (`cargo check` / `cargo test`)** | Keep agreed `pub fn f(x: A) -> R` signature intact (or if signatures clash, keep `base` signature for callers and emit shadow `f__arm_ours` / `f__arm_theirs` items!). Body lowers to:<br>`#[doc = "sig:conflict_hole:h7"]`<br>`{ match ::std::env::var_os("SIG_ARM_h7").as_deref().and_then(|s| s.to_str()) {`<br>`  Some("ours") => { /* arm_ours if typechecks against R */ },`<br>`  Some("theirs") => { /* arm_theirs if typechecks against R */ },`<br>`  _ => ::std::panic!("__SIG_HOLE__:h7:env={:?}", (&x,)),`<br>`} }` | 1. **`cargo check --workspace` succeeds** across all downstream crates! If `arm_theirs` has a local type error against `R`, `sigd` wraps *only* `arm_theirs` in a marked hole stub (`panic!("__SIG_MARKED_ERR__:h7:theirs")`) so `arm_ours` and the rest of the workspace still compile (**Grove `MKALocalConflict`!**).<br>2. **`cargo test` evaluates around the hole**: unaffected tests pass; tests hitting `h7` either test both arms (`SIG_ARM_h7=ours\|theirs` shadow-join sweep!) or emit a structured `__SIG_HOLE__:h7` closure trace (**Hazelnut Live hole closure!**). |
| **TypeScript (`tsc --noEmit` / `oxc` / `vitest`)** | `export function f(x: A): R { return globalThis.__sigHole<R>("h7", { x }, { ours: () => ..., theirs: () => ... }); }` (with `@ts-expect-error` localized strictly around any marked ill-typed arm) | `tsc --noEmit`, `sig-analyze` (`oxc_semantic` + `oxc_cfg`), Vite bundling, and Playwright live app previews **never flicker out** during concurrent multi-agent UI edits! |
| **Python (`pyright` / `ruff` / `pytest`)** | `def f(x: A) -> R: return __sig_hole__("h7", {"x": x}, ours=lambda: ..., theirs=lambda: ...)` | `ruff` / `pyright` verify all callers against `-> R`; `pytest` captures live `locals` hole closures and supports per-arm Babylonian probe runs. |
| **Lean 4 (`lake build` + `obb` gate)** | **Strict Two-Clock Separation (honoring `0 sorry` law!):**<br>- In **unlanded World (`refs/sig/worlds/<w>`)**: theorem statement `.stmt` stays intact; conflicted proof body projects to `private axiom __sig_conflict_hole_h7 : <Goal>` registered in `SupportSheaf` as `Blocked`.<br>- On **`main` / `MergeTrain::Land` / `ReleaseGate`**: `sig-vcs::verify_push_jail` + `obb` **categorically refuse** any tree with non-empty `conflict_holes` or `__sig_conflict_hole_*` axioms! | Downstream Lean files that depend only on `theorem T`'s statement (`.stmt` pin in `obend`'s `Journal.lean`) continue elaborating under `lake build` in parallel while proof-repair agents resolve `h7` — **zero vacuity and zero `sorry` ever lands on `main`!** |

---

#### Layer 4: First-Class `World` Multiverse, Salsa Durability & Common Lisp Restarts in `sigd`

1. **World Table & Lazy Shadow-Joins (`crates/sig-store` + `crates/sig-vcs`):**
   - Each workspace maintains a `WorldGraph` where `main` is the root world $w_{\top}$ and every active agent run or speculative merge batch is a sprouted `WorldId`:
     ```rust
     pub struct WorldRecord {
         pub world_id: String,
         pub parent_world: Option<String>,
         pub base_tree_oid: String,
         pub overlay_defs: BTreeMap<DefKey, DefNode>, // writes_w
         pub read_pins: BTreeMap<DefKey, [u8; 32]>,   // reads_w -> expected sig_blake3 ("No Surprises"!)
         pub conflict_holes: BTreeMap<String, TypedConflictHole>,
         pub examples: Vec<BabylonianProbeSpec>,
     }
     ```
   - **Continuous Forward Percolation Rule:** When sibling world $w_A$ commits onto $w_{\top}$, any active world $w_B$ whose `read_pins` and `overlay_defs.keys()` are disjoint from $w_A$'s mutated `sig_blake3` set (`!w_A.changed_sigs.intersects(&w_B.read_pins)`) **advances its `base_tree_oid` automatically** with zero agent interruption and zero rebase conflict!
   - **Lazy Shadow-Join (`shadow_join(w_A, w_B) -> WorldRecord`):** `MergeTrain` ([merge_train.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs#L1-L15)) no longer treats `InteractionFailed` as an opaque black-box `cargo test` failure requiring $O(\log K)$ full-sandbox worktree bisections! Instead, `shadow_join` computes in `<5 ms` in memory:
     1. Exact `SymbolOverlap` / `DuplicateSig` / `DeleteModifyOrphan` holes;
     2. Cross-lane **Signature-Breakage Edges**: $w_A$ changed `sig_blake3(foo)` while $w_B$ added a new call citing old `read_pins[foo] = sig_h1`! `SupportSheaf::apply_world_delta` pinpoints the *exact* `(caller_in_B, foo_in_A)` pair in $O(|\Delta|)$ time *before spawning a single sandboxed compiler process!*
2. **3-Tier Salsa Query Database + Content-Addressed Certification Cache (`crates/sig-analyze` + `sig-store/src/cas.rs`):**
   - Partition workspace inputs by Salsa **Durability**:
     - `Durability::HIGH`: `Cargo.lock` / `pnpm-lock.yaml` / Rust toolchain / Lean `lean-toolchain` external signatures;
     - `Durability::MEDIUM`: Cross-layer schema/proto definitions (`crates/sig-proto`, `schema.rs`, `package.json` entrypoints);
     - `Durability::LOW`: Active run's modified module blobs.
   - Cache deterministic certifications in `sig-store` keyed by `(check_kind, def_pin_blake3 | cone_sig_blake3, test_def_blake3)`: if `sig_blake3` early-cuts off, downstream `SIG-API-001`, `SIG-UI-001`, `SIG-TENANT-001`, and unaffected crate unit tests **hit in `O(1)` (`<1 ms`)** instead of re-running `300 s` `test_cmd` suites!
3. **Common Lisp Condition & Restart Protocol Exposed Over `sig mcp` (`7-Tool` Mesh):**
   - When an agent calls `sig mcp` to checkpoint, query diagnostics, or enqueue a merge and hits a `ConflictHole` or `SlotReading::Blocked { dead_supports }`, `sigd` does **not** return a flat textual error string or abort the run's world. It returns a structured **Pitman Condition + Reflective Restart Menu** (augmented with *ChatLSP* transitive type definitions + *RepoGraph* 1-hop `def`/`ref` ego-graph for the hole!):
     ```rust
     pub struct AgentConditionEnvelope {
         pub condition_id: String,
         pub world_id: String, // live world preserved intact (zero stack/state unwind!)
         pub anomaly: ConditionPayload, // SignatureMoved { dead_supports } | MergeConflictHole(TypedConflictHole) | ProbeRegression { ... }
         pub static_hole_slice: HoleSemanticContext, // Blinn et al. ChatLSP expected type + transitive type defs + 1-hop RepoGraph callers
         pub restarts: Vec<RestartDescriptor>,
     }

     pub enum RestartAction {
         /// Keep caller bound to foo#<old_hash> shim while landing urgent unrelated fix (Unison skyscraper!)
         PinCallerToVersionedShim { target_def: DefKey, pinned_hash: [u8; 32] },
         /// Supply merged body filling `hole_id` and resume cached test cone (Hazelnut Live fill-and-resume!)
         FillConflictHole { hole_id: String, replacement_src: String },
         /// Sprout a dedicated child repair world for the reverse caller cone (`Unison /update` branch)
         SproutPropagationWorld { blocked_slots: Vec<SlotId> },
         /// Escalate genuine architectural disagreement to Common Ground (`FactId<Decided>` Dissent)
         EscalateToCommonGround { summary: String, competing_world_ids: Vec<String> },
     }
     ```
4. **Convergence Bridge to `obend` (`/Users/ember/dev/obend`):**
   - Every abstraction in this design is **strictly isomorphic** to `obend`'s kernel-checked Lean primitives — turning `sig-v2` from a "preformal" sibling into an executable fast-path runtime whose wire artifacts map 1-to-1 onto `obend`:
     - `DefKey` $\leftrightarrow$ `Obend.Intention` ([Intention.lean](file:///Users/ember/dev/obend/lean/Obend/Intention.lean));
     - `def_pin_blake3` / `sig_blake3` + `SupportSheaf<DefSlot>` $\leftrightarrow$ `Obend.Slot` + `Journal.lean` (`.stmt` vs `.proof` supports);
     - `WorldRecord` over `BareHost` $\leftrightarrow$ `Obend.Vault.WorldTree` (`ChunkedWorld` COW shards) + `HouyhnhnmMonitor` speculative fork confinement;
     - `Grove` 2P-Set / `Mimram–Di Giusto` pushout conflict graph $\leftrightarrow$ `Obend.Doc` Pijul pushout graphs;
     - `TypedConflictHole` with captured local context $\leftrightarrow$ `Obend.Vault.Form.peval` residual forms with typed holes!

---

### 4.3 Falsifiable `#tooth` Verification Matrix for `sig-v2` Implementation

To meet the `seL4` / `obb` bar (no source-grep theater, every invariant backed by a planted fault that turns red):

1. **`tooth_signature_firewall_early_cutoff`:** Mutate the body + line count of a core helper `f` in `crates/sig-vcs` without changing its signature. Assert `sig_blake3(f)` and `sig_blake3` of all functions below `f` in the same file remain bit-identical, and `SupportSheaf::apply_world_delta` evaluates **`0`** caller slots (`evaluated_slots.is_empty()`). *Planted fault:* include `start_line` in `sig_blake3` $\implies$ tooth turns red.
2. **`tooth_commutative_ast_merge_and_duplicate_sig_trap`:** Concurrent runs $A$ and $B$ both add distinct `use` imports, distinct `WorkspaceCommand` enum variants, and distinct `pub fn` helpers at the exact same line of `lib.rs`. Assert `ingest + merge` produces `0` conflict holes and byte-identical formatting on untouched items (`GetPut`). *Planted fault:* $A$ and $B$ independently add `pub fn validate_token(...)` at lines 10 and 400 $\implies$ must emit `ConflictKind::DuplicateSig` (refusing Mergiraf/diff3 false-negative silent merge!).
3. **`tooth_orphaned_edit_covering_guard`:** Run $A$ edits `x += 1` inside `fn settle()`, while Run $B$ deletes `fn settle()` in file `a.rs`: (i) if $B$ moved `fn settle()` to `b.rs`, assert clean relocation merge (**Grove / Mergiraf covering**); (ii) if $B$ truly deleted `fn settle()`, assert `ConflictKind::DeleteModifyOrphan` is raised (refusing silent data loss!).
4. **`tooth_conflict_hole_compiles_and_blocks_release`:** Materialize a `World` containing a genuine `LocalBody` `ConflictHole` in `crates/sig-ledger` (with one well-typed arm and one ill-typed arm). Assert: (i) `project_world_to_tree` produces a workspace where `cargo check --workspace` exits `0` and unrelated `sig-ledger` unit tests execute and pass; (ii) `SIG_ARM_<id>=ours` executes the green arm; and (iii) `ReleaseGate` / `MergeTrain::Land` deterministically **refuses** to advance `refs/heads/main` while `conflict_holes` is non-empty!
