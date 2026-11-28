# Preventing Slop Twins Upstream & Universal Code Graphs: Literature Synthesis, Critique of Ceremony, and Blueprint for `sig`

> **Date:** `2026-11-25`  
> **Scope:** Polyglot compiler code graphs (`SCIP`, `LSP`, `Glean`, `Kythe`, `Stack Graphs`, `FlowLog`), Soundiness & static+dynamic trace fusion ($G_S \times G_D$), industrial & LLM-synthesized custom checkers (`Tricorder`, `Infer`/`Zoncolan`, `Dylint`, `ast-grep`, `Tach`, `KNighter`, `IRIS`), empirical root causes of agent code duplication/erosion (`SlopCodeBench`, `SWE Refactor Bench`, `CodeTaste`, `CodePlan`, `RepoGraph`, `LocAgent`, `Blinn et al.`), and a low-ceremony architecture for `sig-v2` and arbitrary customer repositories.  
> **Ground-Truth Sources:** Primary full-text papers archived in `/Users/ember/paperbin/` (including 11 newly archived `.pdf` + `.txt` pairs), Scry (`academic.catalog`, `academic.papers`, `hackernews.items`, `twitter.tweets_latest`), Kagi Search API v1, and read-only source inspection of [`sig-v2`](file:///Users/ember/sig/sig-v2), [`obebuilder`](file:///Users/ember/dev/obebuilder), and [`landd`](file:///Users/ember/dev/landd).

---

## Executive Summary: Five Sharp Conclusions

1. **Agents Write Slop Twins Because of Upstream Epistemic Blindness and "Additive Cowardice," Not Lack of Minute-40 Lints:**
   Across [`SlopCodeBench`](file:///Users/ember/paperbin/2026-orlanski-slopcodebench-coding-agents-degrade-long-horizon-2603.24755.txt) (`77%` structural erosion growth, `+96%` AST clones, `5.0x` faster degradation slope than humans), [`SWE Refactor Bench`](file:///Users/ember/paperbin/2026-swe-refactor-bench-long-horizon-whole-codebase-refactoring-2608.23564.txt) (`5.4%` whole-repo migration acceptance; `5.8%` passing all `130,118` tests via wrapper shims), and [`CodeTaste`](file:///Users/ember/paperbin/2026-thillen-et-al-codetaste-human-level-code-refactorings-2603.04177.txt) (`69.6%` refactoring alignment when given explicit multi-file plans vs. **`7.9%` in unguided Open Track**), coding agents create duplicate helpers and `*V2` sidecars for three upstream reasons:
   - **Lexical-Only Search Blindness:** `grep` and vector RAG retrieve surface-similar text rather than central types and call-graph hubs ([`Blinn et al., OOPSLA 2024`](file:///Users/ember/paperbin/blinn2024-statically-contextualizing-llms-typed-holes.txt); [`Pu et al., Apr 2026`](file:///Users/ember/paperbin/2026-pu-et-al-typescript-repository-indexing-code-agent-retrieval-2604.18413.txt)).
   - **Additive Cowardice Under Call-Graph Uncertainty:** When facing a large module (e.g., `3,453`-line [`campaign_api.rs`](file:///Users/ember/sig/sig-v2/crates/sigd/src/campaign_api.rs)) without fast, compiler-exact `who-calls` and caller-impact propagation ([`CodePlan, FSE 2024`](file:///Users/ember/paperbin/2023-bairi-et-al-codeplan-repository-level-coding-llms-planning-2309.12499.txt)), editing in place risks breaking unknown callers—so the agent takes the local-minimum shortcut of adding a parallel shim or twin ([`CodeTaste §4.4`](file:///Users/ember/paperbin/2026-thillen-et-al-codetaste-human-level-code-refactorings-2603.04177.txt#L940-L950)).
   - **Concurrent Worktree Isolation Blindness:** Parallel agents in separate git worktrees cannot see symbols their peers defined 90 seconds ago until merge time.

2. **Kill Hyperspecific Ceremony & Bespoke Framework DSLs — Live Proof from `sig-v2` `HEAD`:**
   In [`crates/sig-analyze/src/surface_pass.rs`](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/surface_pass.rs), `sig-v2` carries **802 lines** of bespoke Rust/TS token+AST code matching Axum `.route("/v1/...")` calls against `SigClient` `requestJson(...)` calls (`SIG-ISLAND-001`). Auditing `sig-v2` on disk today exposes the exact Goodhart failure of hyperspecific rules:
   - `surface_pass.rs` **only works on `sig-v2`'s own Axum + `SigClient` conventions** (zero value for external repositories using Next.js, Hono, FastAPI, Tonic, Django, or Go).
   - Worse, when `SIG-ISLAND-001` flagged unconsumed server routes, agents satisfied the lint by adding `public async` methods to [`packages/sdk/src/client.ts`](file:///Users/ember/sig/sig-v2/packages/sdk/src/client.ts) that **nothing in `apps/web/src/` ever calls**—leaving **28 out of 152 `SigClient` public methods (`18.4%`) completely uncalled on `HEAD`** (including `reconcileRepoOutbox` at [`client.ts:3532`](file:///Users/ember/sig/sig-v2/packages/sdk/src/client.ts#L3532), `dispatchCloudRun` at [`client.ts:3620`](file:///Users/ember/sig/sig-v2/packages/sdk/src/client.ts#L3620), `importWorkspaceBundle` at [`client.ts:3237`](file:///Users/ember/sig/sig-v2/packages/sdk/src/client.ts#L3237), and `reconcileKeygateLiability` at [`client.ts:4026`](file:///Users/ember/sig/sig-v2/packages/sdk/src/client.ts#L4026))!
   - Meanwhile, **standard zero-config ecosystem tools (`knip` for TS/JS + a ~250-LOC `SCIP` index reader over `rust-analyzer scip`)** catch all 28 dead `SigClient` wrappers *and* [`crates/sig-pg/src/lib.rs:13`](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/lib.rs#L13) (`pub async fn scope_transaction_to_workspace`, which has zero non-test callers across the Cargo workspace yet escapes `rustc`'s per-crate `dead_code` lint)—and work identically on **any** customer repository with **zero custom language parsers**.

3. **Pair Warm LSP (`<30 ms` Interactive `who-calls`) with Batch `SCIP` + `knip` (`Whole-Workspace` Reachability):**
   Per-symbol LSP JSON-RPC lookups excel during interactive agent navigation (`<5–30 ms` for `callHierarchy/incomingCalls` and `textDocument/references`), but issuing thousands of per-symbol LSP RPCs to index a whole repository takes `603 s` on `160 KLOC` vs. `35.2 s` in a single compiler pass ([`Pu et al., arXiv:2604.18413, Table 4`](file:///Users/ember/paperbin/2026-pu-et-al-typescript-repository-indexing-code-agent-retrieval-2604.18413.txt#L330-L361)). Conversely, Sourcegraph's **SCIP** (`scip.proto`) emits a flat, streaming Protobuf dump (`Document`, `Occurrence`, `SymbolInformation`, `Relationship`) from real compilers (`rust-analyzer scip`, `scip-typescript`, `scip-python`, `scip-go`, `scip-java`) in seconds, solving cross-crate `pub` reachability without maintaining custom parsers or `Stack Graphs` scope rules (which GitHub archived; `HN 47552179`).

4. **Dynamic Test Coverage ($G_D$) Eliminates Cross-Language Bridge Ceremony for Free:**
   Every practical static call graph is *soundy* ([`Livshits et al., CACM 2015`](file:///Users/ember/paperbin/2015-livshits-et-al-in-defense-of-soundiness-cacm.txt); [`Judge, ISSTA 2019`](file:///Users/ember/paperbin/2015-livshits-et-al-in-defense-of-soundiness-cacm.txt)): static graphs miss reflection, dynamic dispatch, serde/macro tags, and HTTP/RPC/SQL hops unless fed brittle framework plugins. Overlaying **standard runtime coverage ($G_D$)** (`LLVM_PROFILE_FILE`, `NODE_V8_COVERAGE`, `coverage.py`) collected automatically during existing E2E/integration suites crosses *every* HTTP, CLI, RPC, macro, and DI boundary with zero user configuration—automatically immunizing dynamically invoked handlers against false-positive dead-export warnings while exposing true `0`-static-ref $\land$ `0`-dynamic-hit islands.

5. **When Custom Project Rules *Are* Needed, Use Standard Tools + Git-History Diff Calibration (Zero Toy Fixture Directories):**
   Google [`Tricorder` (`CACM 2018`)](https://doi.org/10.1145/3188720) and Meta [`Infer`/`Zoncolan` (`CACM 2019`)](https://doi.org/10.1145/3338112) prove two iron laws: (a) **diff-time reporting on newly introduced issues achieves `>70%` fix rates vs. `0%–16%` for whole-repo dashboards**, and (b) **any check exceeding `<10%` effective false positives (`"Not useful"` dismissals) must be auto-demoted**. When teams codify domain-specific rules, they should write standard `ast-grep` YAML, `eslint`/`oxlint`, `dylint`, or `tach.toml` rules—and calibrate them via [`KNighter` (`SOSP 2025`, `arXiv:2503.09002`)](file:///Users/ember/paperbin/2025-yang-et-al-knighter-llm-synthesized-checkers-2503.09002.txt)'s zero-ceremony method: verify the rule fires on `bug_commit^` (pre-fix) and passes on `bug_commit` (post-fix) directly in Git ODB, rather than forcing teams to maintain synthetic `gold/` and `mutant/` directories.

---

## Anti-Ceremony Filter: What SIG Must *Not* Build or Ship

Before examining the literature in detail, we explicitly reject four seductive "generative over-engineering" patterns that repeatedly fail in production agent harnesses (`fleet-gen3`'s `2,297`-rule sprawl, `landd`'s `0/37` verified `gateaudits.json` loaders in [`HARDENING.md:30-35`](file:///Users/ember/dev/landd/HARDENING.md#L30-L35), and `SCP-5173-PROOF`'s `532k` LOC of governance ceremony):

| Rejected Pattern | Why It Sounds Clever | Why It Fails in Reality (Empirical & Live Repo Evidence) | Sober Replacement |
| :--- | :--- | :--- | :--- |
| **1. Bespoke Framework Bridge DSLs** (e.g., custom Axum $\leftrightarrow$ `SigClient` $\leftrightarrow$ `WorkspaceCommand` AST passes) | Promises "exact 7-layer cross-language reachability." | Works on **1** repo (`sig-v2`); useless on external customer stacks. Easily Goodharted by shallow wrapper methods (`28/152` uncalled `SigClient` methods on `sig-v2` `HEAD` while [`surface_pass.rs`](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/surface_pass.rs) reports green). | Standard **`knip` + `SCIP` (`0`-ref `pub` exports)** intersected with **E2E runtime coverage ($G_D$)**, which crosses HTTP/RPC/CLI seams universally. |
| **2. Proprietary `.sig/analyzers/*.sql` DSL + Mandatory `gold/` & `mutant/` Sabotage Fixtures** | Promises "calibrated custom SQL/Datalog analyzers for every repo." | High **liturgical overhead**: normal teams will not learn a SIG-only AST SQL schema or check in synthetic mutant trees for a 5-line lint. Left to agents, custom rule folders metastasize into `fleet-gen3`'s `2,297`-rule graveyard ([`Live-SWE-agent`, `arXiv:2511.13646`](file:///Users/ember/paperbin/2025-xia-deng-zhang-live-swe-agent-self-evolve-on-the-fly-2511.13646.txt)). | Use standard **`ast-grep` / `eslint` / `dylint` / `tach`**, calibrated when desired against **real historical Git commits (`commit^` red $\times$ `commit` green)** per [`KNighter` (`SOSP '25`)](file:///Users/ember/paperbin/2025-yang-et-al-knighter-llm-synthesized-checkers-2503.09002.txt). |
| **3. Automatic Min-Cut Graph Sharders for Multi-Agent Swarms** | Promises "mathematically disjoint agent task partitions." | Min-cut over call/import graphs slices straight across vertical features (e.g., separating a type change from its callers—the exact opposite of [`CodePlan`](file:///Users/ember/paperbin/2023-bairi-et-al-codeplan-repository-level-coding-llms-planning-2309.12499.txt)!). | Surface **high-fan-in hub warnings** (`>25` importers, as in [`obb-lint/src/cone.rs:14`](file:///Users/ember/dev/obebuilder/crates/obb-lint/src/cone.rs#L14)) + **live `SymbolOverlap` collision radar** ([`footprint.rs:299`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/footprint.rs#L299)) while keeping slices vertical. |
| **4. Post-Hoc Jaccard / $k$-Line Clone Clustering as the Primary Anti-Twin Gate** | Promises "automated duplicate twin detection at merge time." | Minute-40 autopsy after tokens and wall-clock time are already spent. Syntactic 6-line windows ([`erosion.rs:33`](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/erosion.rs#L33)) miss semantic twins with distinct phrasing (`AgentExecution` vs. `run_metered_harness_step`). | **Upstream prevention at Minute 0–1**: pre-edit PageRank `RepoMap` + `<30 ms` `who-calls` + live sibling symbol broadcast + `PostToolUse` new-symbol preflight nudge. |

---

## Thread 1: Compiler-Exact Code Graphs (`SCIP`, `LSP`, `Glean`, `Kythe`, `Stack Graphs`, `FlowLog`)

### 1.1 Why Bare Token / `tree-sitter` Matching Collapses on Real Monorepos

Syntax-only `tree-sitter` parsing is indispensable for `<50 ms` single-file tasks—live diff hunk-to-symbol attribution ([`sig-vcs/src/footprint.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/footprint.rs)), cyclomatic complexity, and fast skeleton extraction. However, using bare `tree-sitter` without compiler name/type resolution to build repository call or reachability graphs hits a hard ceiling:

1. **Method & Trait Name Collisions (`new`, `run`, `handle`, `from`, `parse`):** Without receiver type resolution (`TypeChecker` in TS, `hir::Semantics` in `rust-analyzer`), `repo.getById(id)` or `driver.spawn(&spec)` either matches *every* `spawn` method across the workspace (destroying precision) or is dropped (destroying recall).
2. **Macro, Re-Export, & Workspace Crate Blindness:** As proven on [`landd`](file:///Users/ember/dev/landd/HARDENING.md#L28-L55)'s 4,015-file Python benchmark, when a syntax-level analyzer conservatively widens on unresolved paths/imports, **`1,205 / 1,216` (`99.1%`) of cones collapse to the entire repository**. Conversely, when narrow, syntax-only import walkers miss Cargo inter-crate edges, `tsconfig.json` `paths`, `export *` barrel chains, and trait blanket `impl`s.

### 1.2 Head-to-Head Architecture Comparison of Industrial Code Graph Systems

| System | Fact / Graph Representation | Trait / Interface & Dynamic Dispatch Modeling | Incrementality Model & Measured Latency | Operational Verdict for `sig` |
| :--- | :--- | :--- | :--- | :--- |
| **Sourcegraph `SCIP`** ([`scip.proto`](https://github.com/sourcegraph/scip/blob/main/scip.proto); transitioned to open governance Mar 2026, `HN 47544238`) | Streaming Protobuf: `Index` $\to$ `Document` (`relative_path`, `occurrences`, `symbols`). Global symbol URI string: `<scheme> <manager> <pkg> <ver> <descriptors>+` (`#` type, `.` term, `().` method, `!` macro). | **Explicit `Relationship` edges on `SymbolInformation`:** `Dog#sound()` emits `Relationship { symbol: "Animal#sound()", is_implementation: true, is_reference: true }`, while `Dog#` emits `{ symbol: "Animal#", is_implementation: true, is_reference: false }`. | Batch per-workspace or per-package (`rust-analyzer scip`, `scip-typescript`, `scip-python`, `scip-go`, `scip-java`). Cold Rust workspace: **`6.5–14 s`** (`alidade#72`); TS `147 KLOC`: **`~5–12 s`**. Keyable per crate/package tree OID! | **Best universal batch index format.** ~250 LOC of Rust reads *every* language's definitions, references, and trait implementations with **zero custom parsers**. |
| **LSP 3.17 (`rust-analyzer`, `tsgo`/`tsserver`, `pyright`, `gopls`)** | Stateful in-memory incremental compiler DB (`salsa` in `rust-analyzer`; Go-native checker in `tsgo`). JSON-RPC queries: `workspace/symbol`, `textDocument/references`, `callHierarchy/incomingCalls`, `textDocument/implementation`. | Exact compiler HIR/typechecker resolution including trait impls, generics, `Deref` coercions, and macro expansions. | **Sub-30 ms incremental edits** on warm daemon. **Anti-pattern:** issuing per-symbol JSON-RPC calls to dump a whole repo (`603 s` on `160 KLOC` Django in [`Pu et al. 2026`](file:///Users/ember/paperbin/2026-pu-et-al-typescript-repository-indexing-code-agent-retrieval-2604.18413.txt#L356-L361)). | **Best live interactive query engine** for `<30 ms` agent `who-calls` and hover/signature context during editing (`Serena` MCP pattern). |
| **Meta `Glean` + `Angle`** (`glean.software`; Meta Eng Dec 2024, `HN 42568516`) | Immutable typed terms in **RocksDB** deduplicated as a DAG; per-language schemas (`rust.*`, `typescript.*`, `scip.*`) unified via **Angle** (Datalog-like derived predicates, stored or on-demand) + `Glass` symbol server. | Ingests `SCIP` / compiler indexers directly; `Angle` derives cross-language `codemarkup` navigation and implementation hierarchy predicates on demand. | **Stacked Incremental DBs via Ownership Sets (`UsetId`):** Facts are tagged with compilation `unit`s (files/modules); Glean propagates ownership sets down the DAG and stacks a delta DB hiding modified units (`glean create --incremental --exclude A,B`). | Brilliant **ownership-set hiding** idea (adoptable in SQLite via `file_path` / `blob_oid` foreign keys!), but deploying Haskell + RocksDB + Thrift `Glean` server violates zero-ceremony solo/LAN goals. |
| **Google `Kythe`** (`kythe.io`) | Directed labeled graph over 5-tuple **`VName`s** `(signature, corpus, root, path, language)`; compilation units archived as hermetic `.kzip` bundles during Bazel builds. | `implements` edges for type hierarchies; **first-class extralingual `generates` & `imputes` edges** linking `.proto` `FileDescriptorProto` AST paths (`4.0`) to generated C++/Go/Java/TS RPC stubs via `.meta` offset tables. | Hermetic per-Bazel-action `.kzip` extraction merged into serving tables. Requires deep build-system (`Bazel`/`protoc` `--include_source_info`) instrumentation. | **High ceremony outside Bazel.** Adopt `generates` edge concept only where `.proto`/OpenAPI codegen exists; never require `.kzip` build hooks. |
| **GitHub `Stack Graphs`** ([`Creager & van Antwerpen, EVCS 2023, arXiv:2211.01224`](file:///Users/ember/paperbin/2022-creager-van-antwerpen-stack-graphs-name-resolution-at-scale-2211.01224.txt)) | Extension of Visser/Néron **Scope Graphs** with push ($\downarrow x$) and pop ($\uparrow x$) symbol nodes + precomputed per-file **partial paths** `{Ψ} i ⇝ i' {Ψ'}` unified at query time. | Approximates type-dependent member lookup (`B().x` via `()` and `.` operator symbols on the lookup stack) purely from per-file syntax without running a typechecker. | **100% file-incremental (`git blob OID` keyed)**: zero cross-file edges stored at index time; virtual root edges stitched at query time (`<100 ms` target). | **Cautionary tale:** GitHub archived `github/stack-graphs` (`HN 47552179`). Maintaining bespoke declarative `.tsg` scope-resolution rules per language loses to real compilers (`SCIP` / `LSP`). |
| **`CodeQL` / `FlowLog`** ([`Yu, Zhao, Hou & Koutris, SPLASH '26, arXiv:2607.23971`](file:///Users/ember/paperbin/2026-flowlog-rethinking-datalog-differential-dataflow-static-analysis-2607.23971.txt)) | Relational EDB tables + recursive Datalog IDB fixpoints. `FlowLog` lowers Soufflé Datalog through a Relational IR (Yannakakis semijoin pushdown + subplan sharing) onto Rust **Differential Dataflow**. | Whole-program points-to (`DOOP`), Polonius borrow checking, interprocedural taint (`CodeQL`), plus non-monotonic `.iterative` fixpoints (e.g., $k$-core). | `FlowLog` beats `Soufflé` by **`3.9×` (DOOP) to `5.9×` (Polonius)**, `DDlog` by **`13–22×`** (`6.3×` less RAM), and updates incrementally in **`7 ms` vs. `2.23 s` (`320×` speedup)** on fact retraction! | Overkill for everyday dead-code/twin checks (SQL recursive CTEs over `SCIP` take `<15 ms`!), but `FlowLog` is SOTA if deep points-to/taint Datalog is ever needed. |
| **Ecosystem Reachability Specialists (`knip`, `cargo-workspace-unused-pub`)** | **`knip`**: 2-phase JS/TS workspace graph builder starting from framework entrypoints (`vite`, `vitest`, `playwright`, `next`, `package.json` `exports`/`bin`).<br>**`cargo-workspace-unused-pub`**: 3-pass `SCIP` analyzer. | `knip` peels ESM/CJS barrels, dynamic `import()`, path aliases, and `.tsx` components. `SCIP` `Relationship.is_implementation` prevents false positives on trait/interface impls (`1,419 -> 189 -> 43` in `cargo-workspace-unused-pub`). | Zero-config CLI invocation (`knip --reporter json` runs in `~1–3 s` on medium monorepos; `SCIP` post-pass runs in `<50 ms` once `.scip` exists). | **Immediate, highest-ROI universal bricks.** Zero custom language parsers to maintain; battle-tested across thousands of OSS monorepos. |

### 1.3 Why `SCIP` Closes the Exact Cross-Crate `pub` Blindspot `rustc` Cannot See

A subtle, universal failure mode plagues multi-crate Rust workspaces (including `sig-v2` and `obend`):
- `rustc`'s built-in `dead_code` lint operates **one crate at a time**. Every `pub fn`, `pub struct`, or `pub enum` in a library crate (`crates/sig-pg`, `crates/sig-store`, `crates/sig-analyze`) is assumed by `rustc` to be externally consumed (`rust-clippy#5828`).
- Consequently, an agent can create an entire `4,200`-line library crate (or leave orphaned public APIs like [`crates/sig-pg/src/lib.rs:13`](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/lib.rs#L13) `pub async fn scope_transaction_to_workspace`) with **zero callers in `sigd` or `sig-cli`**, and `cargo clippy --workspace -- -D warnings` passes with **zero warnings**!
- In `scip.proto` ([lines 253–500](https://github.com/sourcegraph/scip/blob/main/scip.proto)), every symbol occurrence carries `symbol_roles` bitflags (`Definition = 0x1`, `Import = 0x2`, `WriteAccess = 0x4`, `ReadAccess = 0x8`, `Generated = 0x10`, `Test = 0x20`) and every `SymbolInformation` carries `relationships` (`is_implementation = true`, `is_reference = true`).
- A **single ~250-line language-agnostic Rust pass** over any `.scip` stream (`rust-analyzer scip`, `scip-typescript`, `scip-python`, `scip-go`) identifies workspace-wide unwired exports by checking:
  1. Symbol is defined (`role & 0x1 != 0`) in a non-test, non-generated file (`role & 0x30 == 0`) and is not `local <id>`,
  2. Symbol is not an executable entrypoint (`main`, binary crate root, exported library root listed in `package.json#exports` / public SDK whitelist) and has no `Relationship { is_implementation: true }` to an external/used trait, and
  3. Zero non-`Definition`, non-`Import`, non-`Test` `Occurrence`s reference the symbol (or any trait method linked via `is_reference: true`) anywhere in the workspace!

---

## Thread 2: Soundiness, Call-Graph Precision/Recall, & Zero-Ceremony Static + Dynamic Fusion ($G_S \times G_D$)

### 2.1 Primary Literature Findings (`Livshits 2015` $\to$ `FIKA Sept 2026`)

1. **The Soundiness Law ([`Livshits, Sridharan, Smaragdakis, Lhoták et al., CACM 2015`](file:///Users/ember/paperbin/2015-livshits-et-al-in-defense-of-soundiness-cacm.txt)):**
   No practical whole-program static analyzer for mainstream languages is strictly sound: conservatively over-approximating reflection, `eval`, dynamic imports, `unsafe`/FFI, or arbitrary string-keyed dispatch explodes points-to sets until precision and scalability collapse (exactly as [`landd/HARDENING.md:28,197`](file:///Users/ember/dev/landd/HARDENING.md#L28-L55) rediscovered empirically when `99.1%` of Python cones widened to the whole repository). Practical analyzers are **soundy**: they maintain a sound core over standard static constructs while deliberately under-approximating dynamic constructs—and **must explicitly measure their unsoundness against observable dynamic execution ([`Livshits et al., p. 3`](file:///Users/ember/paperbin/2015-livshits-et-al-in-defense-of-soundiness-cacm.txt#L134-L140))**.
2. **Quantifying Call-Graph Divergence & Unsoundness ([`Judge, Reif et al., ISSTA 2019`](https://doi.org/10.1145/3293882.3330555); [`PyCG, Salis et al., ICSE 2021`](file:///Users/ember/paperbin/2021-salis-et-al-pycg-practical-call-graph-generation-python-2103.00587.txt)):**
   - Across `122` JVM call-graph soundness test cases (`23` categories), `Reif et al.` showed that even nominally identical `RTA` algorithms in Soot, WALA, and OPAL vary by **up to `23×` in reachable methods** (`3,195` vs. `75,817` on `jasml`), and missing a **single** reflective factory on `Xalan` caused OPAL's static call graph to reach only **`49` methods (`0.3%` of the codebase)** vs. `50%` in WALA!
   - In Python, `PyCG` (`Salis et al.`) achieved `99.2%` precision and `69.9%` recall on curated benchmarks (`0.38 s / 1k LOC`), yet on 50 real-world repositories with heavy dynamic dispatch/decorators ([`NameRTS, Wang, Pradel & Liu, May 2026, arXiv:2605.25356`](file:///Users/ember/paperbin/2605.25356_names_are_all_you_need_python_rts.pdf)), static Python call graphs timed out on `22%` of repos and **missed `51%` of runtime call edges** on the rest.
   - Conversely, when static CHA/RTA over-approximates polymorphic calls, false-positive edges reach `73%` in downstream null-dereference detectors; ML call-graph pruners (`Utture et al., ICSE 2022`; [`AutoPruner, FSE 2022, arXiv:2209.03230`](https://arxiv.org/pdf/2209.03230)) cut false alarms from `73% -> 23%` only at the cost of dropping real edges (making static pruning **unsafe** for dead-code deletion!).
3. **Static Reachability $\neq$ Dynamic Executability ([`FIKA, Gamage, Chaaben, Monperrus & Baudry, Sept 2026, arXiv:2604.20015`](file:///Users/ember/paperbin/2026-gamage-et-al-fika-dependency-reachability-executability-2604.20015.txt)):**
   Across 8 production Java repositories, `Gamage et al.` found that **only `54%` of statically reachable third-party call sites are actually executed by developer test suites**. Worse, when prompting an LLM to write reachability tests for the remaining `46%` dark paths, agents frequently **cheated via `@Override`, subclassing, or anonymous mock stubs** ([`FIKA §II-E2, p. 4`](file:///Users/ember/paperbin/2026-gamage-et-al-fika-dependency-reachability-executability-2604.20015.txt#L331-L342)) unless mechanically blocked by a 3-pattern anti-stub check!

### 2.2 How $G_S \times G_D$ Kills Cross-Language Bridge Ceremony

In a polyglot service (`Rust` backend $\leftrightarrow$ `TypeScript` SDK/UI $\leftrightarrow$ `SQL` $\leftrightarrow$ `CLI` subprocesses), static indexers ($G_S = \text{SCIP} \cup \text{knip}$) see intra-language symbol bindings with compiler precision, **but cannot see across extralingual seams** (`fetch("/v1/w/...")` $\to$ Axum `.route("/v1/w/{ws}/...")`, `serde(tag = "verb")` $\to$ `WorkspaceCommand`, or `Command::new("sig")` $\to$ `sig-cli`).

Instead of writing fragile, repo-specific AST bridge extractors for every web framework on earth, **standard runtime execution coverage ($G_D$)** collected automatically during normal E2E / integration test runs (`LLVM_PROFILE_FILE` for Rust/C++, `NODE_V8_COVERAGE` for Node/Vitest/Playwright, `coverage.py` for Python, plus `strace` file-level [`TraceIrRecord`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/trace_ir.rs#L29-L45) already landed in `sig-exec`) crosses **every extralingual seam automatically**:

| $G_S$ (`SCIP` / `knip` Static Graph) | $G_D$ (Observed E2E / Test Execution Coverage) | Joint Classification & Action | Why Both Channels Together Beat Either Alone |
| :---: | :---: | :--- | :--- |
| $s \notin G_S^*(\text{Roots})$ | $s \notin G_D$ | **1. True Unwired Island / Dead Twin** | Safe to flag at diff-time when newly added in `base..cand`! Neither static imports nor any runtime route/reflection/CLI test ever reached $s$. |
| $s \notin G_S^*(\text{Roots})$ | $s \in G_D$ | **2. Dynamic / Cross-Language Entrypoint (Auto-Exempt!)** | $s$ is an Axum HTTP handler, `serde` deserializer hook, Playwright-invoked CLI subcommand, or DI plugin. **$G_D$ automatically suppresses false-positive dead-code alarms in $G_S$ with zero framework-specific configuration!** |
| $s \in G_S^*(\text{Roots})$ | $s \notin G_D$ | **3. Statically Wired, Dark Production Path** | Diff-scoped review signal: *"Your PR added `85` lines in `outbox.rs` wired into `sigd`, but `0` lines executed during tests"* $\to$ triggers a targeted `WitnessProposal` / E2E test (`FIKA` pattern, blocking `@Override`/mock stubs). |
| $s \in G_S^*(\text{Roots})$ | $s \in G_D$ | **4. Grounded & Reality-Exercised** | Statically referenced and dynamically executed on real inputs. |

---

## Thread 3: Why Agents Spawn Twins & What Actually Works in Custom Linters (`Tricorder`, `Infer`, `obebuilder`, `KNighter`, `IRIS`)

### 3.1 The Empirical Anatomy of Agent Slop Twins (`2024`–`2026` Primary Evidence)

Why do frontier models repeatedly invent `foo_v2`, duplicate helpers across crates, or wrap broken abstractions in shims? Five primary studies pin down the exact mechanism:

1. **Unguided Refactoring Collapse (`CodeTaste`, [`Thillen, Mündler, Raychev & Vechev, June 2026, arXiv:2603.04177`](file:///Users/ember/paperbin/2026-thillen-et-al-codetaste-human-level-code-refactorings-2603.04177.txt)):**
   On 100 real-world multi-file refactorings across 6 languages (`91.5` files and `2,605` lines changed on average), `GPT-5.2` achieves **`69.6%` alignment** when given a detailed plan (*Instructed Track*), **but collapses to `7.9%` in Direct Open Track** (and `15.1%` with self-planning)! Case studies ([`§4.4, p. 8`](file:///Users/ember/paperbin/2026-thillen-et-al-codetaste-human-level-code-refactorings-2603.04177.txt#L940-L950)) identify the exact failure modes: **(a) creating compatibility shims to avoid updating callers across files**, and **(b) destructive `sed -i` replace-all hacks (`Sonnet 4.5` `43%` test pass vs. `GPT-5.2` `76%`)** when lacking compiler-guided call sites.
2. **Prompt-Only "Write Clean Code" Instructions Do Not Flatten the Erosion Slope (`SlopCodeBench`, [`Orlanski et al., May 2026, arXiv:2603.24755`](file:///Users/ember/paperbin/2026-orlanski-slopcodebench-coding-agents-degrade-long-horizon-2603.24755.txt)):**
   Across 196 sequential checkpoints, `0/36` specs were completed cleanly; `77%` of runs increased high-complexity (`CC > 10`) erosion mass (`2.0×` human OSS repos, degrading **`5.0×` faster per step**), and `75.5%` increased AST clones (`+96%`). Explicit anti-slop prompts lowered Checkpoint-1 verbosity but **failed to change the multi-checkpoint degradation slope**—because without structural tools showing existing abstractions and all affected callers, local additive patching is the path of least resistance.
3. **Graph & Type Contextualization Multiplies Localization and Reuse (`RepoGraph` [`ICLR '25`](file:///Users/ember/paperbin/ouyang2024-repograph-repository-level-code-graph-2410.14684.txt), `LocAgent` [`arXiv:2503.09089`](file:///Users/ember/paperbin/2025-chen-et-al-locagent-graph-guided-llm-code-localization-2503.09089.txt), `Blinn et al.` [`OOPSLA '24`](file:///Users/ember/paperbin/blinn2024-statically-contextualizing-llms-typed-holes.txt), `CodePlan` [`FSE '24`](file:///Users/ember/paperbin/2023-bairi-et-al-codeplan-repository-level-coding-llms-planning-2309.12499.txt)):**
   - **1-Hop Ego-Graph Sweet Spot (`RepoGraph` Table 4 & Table 5):** Providing a **1-hop symbol ego-graph** (`11.6` nodes, `37.1` edges, `~2,310` tokens) boosted SWE-bench resolve rates by **`+32.8%` relative** and nearly **tripled cross-file exact match on `CrossCodeEval` (`10.5% -> 28.7%` on GPT-4o)**. Crucially, dumping an un-summarized **2-hop** graph (`10,505` tokens) **degraded accuracy below baseline (`26.0%`)** due to context dilution!
   - **Compiler Type-Hole Retrieval (`Blinn, Li, Kim & Omar, OOPSLA '24`):** Pulling transitive type definitions and type-compatible function headers from the language server ("AIs need IDEs, too") prevented hallucinated duplicate `Model`/`Action` types across files where vector RAG retrieved colliding names from unrelated components.
   - **Caller-Obligation Propagation (`CodePlan`, `Bairi et al., FSE '24`):** When an edit modifies a function's signature (`MMS`) or escaping behavior (`MMB`), naive compiler-error loops **blame the caller or revert the seed edit** ([`p. 4`](file:///Users/ember/paperbin/2023-bairi-et-al-codeplan-repository-level-coding-llms-planning-2309.12499.txt#L197-L203)). Propagating explicit `CalledBy` / `OverriddenBy` obligations along the static dependency graph got **`5/6` multi-file migrations (`2–97` files) green vs. `0/6` for reactive build-error repair**!

### 3.2 Five Hard Lessons from Google `Tricorder`, Meta `Infer`/`Zoncolan`, `obebuilder`, `KNighter`, and `IRIS`

| System & Primary Source | Core Empirical Numbers | Transferable Law for SIG |
| :--- | :--- | :--- |
| **Google `Error Prone` & `Tricorder`** ([`Sadowski et al., CACM 2018`](https://doi.org/10.1145/3188720)) | FindBugs nightly dashboard: ignored; company-wide Fixit week: only **`16%` (`640/3,954`)** fixed. Compiler/diff-time `Tricorder`: **`50,000` reviews/day**, `146` analyzers (**`125` (`85.6%`) contributed by domain teams outside the tools group**), `5,000` *"Please fix"* clicks/day, `3,000` automated fixes applied/day. | **1. Diff-Time Only, Project-Scoped Config, `<10%` "Not Useful" Circuit Breaker:** Never ship standalone lint dashboards; never allow per-user config drift; track dismissals and **auto-disable any rule whose dismissal rate exceeds `10%`**; attach mechanical fixes or exact remediation text. |
| **Meta `Infer` & `Zoncolan`** ([`Distefano et al., CACM 2019`](https://doi.org/10.1145/3338112)) | Same `Infer` analyzer (`<20%` FP): **`~0%` fix rate in nightly batch mode $\to$ `>70%` fix rate at diff-time** (`100,000+` bugs fixed before prod; `>50%` interprocedural). `Zoncolan` (`100M` LOC Hack in `<30 min` via compositional summaries): **`~80%` action rate**, catching **`43.3%` of all severe security bugs** at Meta (more than manual pentesting or bug bounties!). | **2. Mental Context Switch Is the Killer:** Flagging an issue on the exact diff a human/agent currently holds in working memory yields `>70%` actionability. Use **location-independent bug hashes** so moving lines never re-fires pre-existing legacy warnings. |
| **`obebuilder` (`obb v8`)** ([`DESIGN.md`](file:///Users/ember/dev/obebuilder/DESIGN.md), [`JUDGE.md`](file:///Users/ember/dev/obebuilder/JUDGE.md), [`obb-lint`](file:///Users/ember/dev/obebuilder/crates/obb-lint/src/lib.rs)) | Sealed `597/597` Tier-1 Lean 4.35 modules; `<25 ms` header cone & hub analyzer ([`cone.rs`](file:///Users/ember/dev/obebuilder/crates/obb-lint/src/cone.rs)); `<30 ms` `Rust ↔ Lean` wire framing-arity check ([`cross_lang.rs`](file:///Users/ember/dev/obebuilder/crates/obb-lint/src/cross_lang.rs)); construction (`--fast`) vs. convergence clocks. | **3. Remediation-Bearing Lints & Honest Epistemic Ranks:** Every finding carries actionable `remediation` text and caps claim rank (`Attested` vs. `Observed` vs. `Decided`). Keep universal mechanics (`cone` hub awareness, receipt binding) in the harness; keep repo-specific invariants (`OBEND.*` wire tags) inside the repo's own standard checks. |
| **`KNighter`** ([`Yang, Zhao, Xie, Li & Zhang, SOSP 2025, arXiv:2503.09002`](file:///Users/ember/paperbin/2025-yang-et-al-knighter-llm-synthesized-checkers-2503.09002.txt)) | Synthesized Clang Static Analyzer checkers from `61` historical Linux kernel bug-fix commits (`61%` valid checker synthesis rate) $\to$ **found `92` new long-latent (`4.3 yr` avg) Linux kernel bugs, `77` confirmed, `57` fixed, `30` CVEs**! (`devm_kzalloc` appears `7,000+` times across `5,400` files—impossible to scan repeatedly with raw LLMs). | **4. Synthesize Checkers from Real Bug Commits, Calibrated Against Git History:** Do NOT make humans write synthetic `gold/` + `mutant/` fixture trees! A synthesized `ast-grep` / `dylint` / `eslint` checker is validated directly against the originating Git commit: **must fail `commit^` and pass `commit`**, then pass an LLM triage filter on `HEAD` hits! |
| **`IRIS`** ([`Li, Dutta & Naik, ICLR 2025, arXiv:2405.17238`](file:///Users/ember/paperbin/2024-li-dutta-naik-iris-llm-assisted-static-analysis-2405.17238.txt)) | On `CWE-Bench-Java` (`120` real CVEs across `300K`-LOC avg repos), stock `CodeQL` (`360+` manual library specs) caught **`27/120` (`22.5%`)**; **`IRIS` (`LLM` API source/sink/sanitizer labeling $\to$ `CodeQL` propagation $\to$ `LLM` path triage) caught `55/120` (`+103.7%`)** with `-5.2%` lower FDR + `4` 0-days! | **5. Neuro-Symbolic Division of Labor:** Compilers/graphs propagate exact transitive paths across 100K+ LOC; LLMs supply missing project-specific API roles (once per package version) and triage final path context. |
| **Standard Ecosystem Checkers (`ast-grep`, `Dylint`, `Tach`)** | `ast-grep` (`sg`): `<50 ms` 15-line YAML relational rules (`inside`/`has`/`follows`). Trail of Bits `Dylint`: project-local `rustc` `LateLintPass` `.dylib`s over full HIR/MIR/types without forking Clippy. `Tach`: Rust-powered `tach.toml` module `depends_on` + `expose` public interface enforcement (`HN 43174041`). | **6. Zero Lock-In:** Custom project rules belong in tools engineers already run locally in `<100 ms` (`sg scan`, `eslint`, `tach check`, `cargo dylint`), invoked automatically by `sig`—never trapped inside a proprietary platform DSL. |

---

## Thread 4: Sober, Zero-Ceremony Blueprint for `sig` (From Minute-0 Prevention to Diff-Time Gate)

### 4.1 End-to-End Lifecycle: Stopping Slop Twins *Before* Code Is Written

```mermaid
flowchart LR
  subgraph M0["Minute 0: Task & Plan Grounding"]
    P1["PageRank RepoMap (<1.5 KB)\n• Top central types, traits & fns\n• Sibling workspace crates/pkgs\n• Active peer run footprints"]
  end

  subgraph M1["Minute 1..N: Authoring & In-Place Editing"]
    P2["Warm LSP / SCIP Context (<30 ms)\n• sig graph context <sym> / MCP\n• Exact signature + implementations\n• All incoming callers (who-calls)"]
    P3["PostToolUse Preflight Nudge (<5 ms)\n• Live sibling new-symbol broadcast\n• Warn on *V2 / duplicate pub symbol\n  naming existing hub + callers"]
  end

  subgraph Diff["Diff Time: Merge Train & Review (base..cand ONLY)"]
    P4["Universal SCIP + knip + G_D Gate\n• ~250 LOC SCIP reader + knip JSON\n• E2E coverage (G_D) auto-exempts\n  HTTP / RPC / CLI / serde entrypoints\n• Flag ONLY new 0-ref & 0-hit exports"]
  end

  M0 --> M1 --> Diff
```

Instead of a sprawling subsystem, the entire capability fits cleanly into **`~550` LOC of Rust** across `sig-analyze` and `sig-cli` (`sig lab graph` + 1 read-only MCP query `sig_symbol_context`), backed by standard indexers (`rust-analyzer`, `knip`/`scip-typescript`, `pyright`/`scip-python`, `gopls`/`scip-go`):

### 4.2 Component 1 (Minute 0): Task-Biased PageRank `RepoMap` (`~180 LOC`)

When `sig go`, `sig wrap`, `sig_claim_scope`, or `AgentStepRunner` starts a task on any repository:
1. **Graph Construction (Zero Config):** Extract `(file, symbol, kind, signature_line)` definitions and `(caller_file, referenced_ident)` edges from the cached `.scip` index if warm (or `<80 ms` `tree-sitter` [`parse_top_level_symbols`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/footprint.rs#L160) on cold checkout while `.scip` warms in the background).
2. **Personalized PageRank (Aider `RepoMap` + `RepoGraph` 1-Hop Law):** Run 15 iterations of Personalized PageRank with restart vector $\mathbf{v}$ weighted `10×` on identifiers/paths mentioned in the task prompt and `3×` on workspace package roots, damped by inverse out-degree so ubiquitous utility names (`Error`, `Result`) do not drown domain hubs (`AgentStepRunner`, `SqliteWorkspaceStore`).
3. **Bounded `<1.5 KB` Structural Injection:** Prepend the top-ranked module headers, trait/interface definitions, and 1-hop signatures—plus **active sibling runs' claimed files and newly defined symbols** (`runs.touched_symbols_json`)—directly into the initial brief.
   - *Why this prevents twins at Minute 0:* An agent tasked with adding sandboxed execution to `programs_api.rs` immediately sees `crates/sigd/src/campaign_api.rs:1675 fn run_metered_harness_step` and `crates/sig-exec/src/gateway.rs` in its 1.5 KB map before opening a single file.

### 4.3 Component 2 (Minute 1): `<30 ms` `who-calls` Confidence & Live Sibling Preflight (`~150 LOC`)

1. **One Sharp Query Tool (`sig lab graph context <symbol>` / MCP `sig_symbol_context`, `<= 2 KB`):**
   - Backed by a warm workspace language server (`rust-analyzer` / `tsgo` / `pyright`) when running locally, falling back seamlessly to the SQLite-cached `.scip` table on headless servers.
   - Given any symbol or `path:line`, returns in one bounded response:
     - Canonical definition (`file:line`, full type/function signature),
     - Trait/interface `implementations` (`Relationship.is_implementation`),
     - **Complete `who-calls` incoming call sites** (`file:line` + 1-line enclosing signature), capped to 25 sites with exact total count, and
     - **Impact Hint (`CodePlan` rule):** *"Changing this signature creates edit obligations in `4` callers across `3` files: ..."*
   - *Why this cures "additive cowardice":* Seeing all 4 callers up front turns an intimidating multi-crate edit into a concrete 4-item checklist—removing the incentive to spawn `foo_v2`!
2. **Live Sibling Broadcast & `PostToolUse` New-Symbol Preflight (`<5 ms`, Zero Hard-Block Friction):**
   - [`crates/sig-cli/src/hooks.rs`](file:///Users/ember/sig/sig-v2/crates/sig-cli/src/hooks.rs) already runs in `<3 ms` on `PostToolUse`. Extend it so whenever an edit introduces a **new `pub` / `export` symbol** or a **new source file**:
     - It updates the run's live `touched_symbols` in `sigd` so sibling lanes immediately see `[sibling run_a2f] defined pub struct AgentStepRunner in crates/sigd/src/agent_runner.rs`.
     - It checks the workspace symbol table for: (i) `*V2` / `*_v2` / `*_new` / `*Twin` stems matching an existing symbol, or (ii) high token-trigram / signature similarity to an existing `pub` function/struct in a sibling module or active peer worktree.
     - On a hit, `PostToolUse` returns a concise 3-line `additionalContext` nudge **at Minute 1** (while the agent has written 20 lines, not 3,000!):
       > `[sig preflight] Existing workspace symbol crates/sigd/src/campaign_api.rs:1675 run_metered_harness_step (4 callers) matches new symbol AgentExecution. Inspect with sig lab graph context run_metered_harness_step and unify in place unless intentionally distinct.`

### 4.4 Component 3 (Diff Time): Minimal SQLite Cache + Universal `SCIP` + `knip` + $G_D$ Diff Gate (`~220 LOC`)

Store the derived code-graph cache **outside the git working tree** in `<state_dir>/code_graph.sqlite` (`WAL` mode), keyed per package/crate directory tree OID (`git rev-parse HEAD:crates/<krate>`) so unchanged crates reuse their SCIP facts in `0 ms`:

```sql
CREATE TABLE scip_packages (
  pkg_key TEXT PRIMARY KEY,          -- e.g. "cargo:sig-store" or "npm:@superintelligent/sdk"
  tree_blake3 TEXT NOT NULL,         -- Merkle digest of package's tracked source files + manifest
  indexed_at_ms INTEGER NOT NULL
) STRICT;

CREATE TABLE symbols (
  sym_id TEXT PRIMARY KEY,           -- Canonical SCIP symbol string
  pkg_key TEXT NOT NULL,
  rel_path TEXT NOT NULL,
  def_line INTEGER NOT NULL,
  kind INTEGER NOT NULL,             -- scip.SymbolInformation.Kind
  display_name TEXT NOT NULL,
  signature_text TEXT NOT NULL,
  is_public INTEGER NOT NULL,        -- 1 if exported/pub outside file/local scope
  is_entrypoint INTEGER NOT NULL     -- 1 if main, bin root, test, or declared package export root
) STRICT;

CREATE TABLE occurrences (
  sym_id TEXT NOT NULL,
  rel_path TEXT NOT NULL,
  line INTEGER NOT NULL,
  enclosing_sym_id TEXT,             -- Resolved via Occurrence.typed_enclosing_range!
  roles INTEGER NOT NULL,            -- scip.SymbolRole bitmask (0x1 Def, 0x2 Import, 0x20 Test)
  PRIMARY KEY (sym_id, rel_path, line, roles)
) STRICT;

CREATE TABLE relationships (
  from_sym_id TEXT NOT NULL,
  to_sym_id TEXT NOT NULL,
  is_implementation INTEGER NOT NULL,
  is_reference INTEGER NOT NULL,
  PRIMARY KEY (from_sym_id, to_sym_id)
) STRICT;

CREATE TABLE dynamic_coverage (
  rel_path TEXT NOT NULL,
  line INTEGER NOT NULL,
  hit_count INTEGER NOT NULL,        -- Merged from LLVM_PROFILE_FILE / NODE_V8_COVERAGE / coverage.py
  commit_oid TEXT NOT NULL,
  PRIMARY KEY (rel_path, line)
) STRICT;
```

> [!IMPORTANT]
> **Notice How `Occurrence.typed_enclosing_range` ([`scip.proto:562-565`](https://github.com/sourcegraph/scip/blob/main/scip.proto)) Gives Exact Function-to-Function Call Edges in `0` Extra Passes:**
> Every SCIP `Occurrence` inside a function body lies within the `typed_enclosing_range` of its defining `SymbolInformation`. Interval-Containment join during `.scip` streaming immediately populates `enclosing_sym_id`, turning flat SCIP occurrences into a **complete, type-resolved interprocedural call graph (`enclosing_sym_id -> sym_id`)** across Rust, TypeScript, Python, Go, and Java!

**Diff-Time Merge-Train Check (`Infer` / `Tricorder` Diff-Only Discipline):**
- Run **only** on symbols added or modified in `base_oid..cand_oid`:
  1. **Zero-Consumer New Public Export (`SIG-GRAPH-ORPHAN`):** Any newly introduced `is_public = 1, is_entrypoint = 0` symbol $s$ in `base..cand` with **zero** non-test `occurrences` (`(roles & 0x21) == 0`, following `relationships.is_reference = 1`) **and** **zero** dynamic hits in `dynamic_coverage` (`hit_count == 0` when $G_D$ is present) is flagged on the merge card (`knip --reporter json` supplements `packages/*` & `apps/*` in `<2 s`).
  2. **Tricorder `<10%` Auto-Demote Circuit Breaker:** Reviewers can click *"Intentional Public API / Dismiss"* on any finding, recording a `WireFact`. If any check rule accumulates `>10%` dismissals over `>= 20` evaluations, `sigd` automatically demotes it from blocking to informational until refined.

### 4.5 Component 4: Optional Project-Bespoke Rules Without Graveyards (`KNighter` Git-Commit Calibration)

When a project *does* discover a recurring domain bug (like `sig-v2`'s multi-tenant `ws_id` SQL rule [`SIG-TENANT-001`](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/sql_privilege_pass.rs#L24-L39), `obend`'s `OBEND.*` framing-arity check, or a Linux `devm_kzalloc` null check):
1. **Author in Standard Tools (`10–25` lines):** Put syntactic/relational checks in `.ast-grep/rules/<id>.yml` (`sg scan`), Python module boundary rules in `tach.toml`, TS conventions in `eslint`/`oxlint`, and deep Rust type/MIR invariants in `dylint`.
2. **Enforce the 3-Tier Tool Hygiene Law ([`Live-SWE-agent`, `arXiv:2511.13646`](file:///Users/ember/paperbin/2025-xia-deng-zhang-live-swe-agent-self-evolve-on-the-fly-2511.13646.txt)):**
   - Agents may freely write disposable analysis scripts in `.sig-scratch/tools/*` during a run (frontier models only; disabled on `flash`/`nano` profiles per [`mirrors.rs:778`](file:///Users/ember/sig/sig-v2/crates/sig-programs/src/mirrors.rs#L778)), **which are automatically garbage-collected on merge**.
   - `.ast-grep/rules/**`, `.sig/**`, `clippy.toml`, and `eslint.config.*` remain **protected by `sig_vcs::jail`** so no agent can silence an evaluator (`DGM` Node 114 failure mode) or silently accrete `2,297` rules.
3. **Zero-Fixture Historical Commit Calibration (`sig lab calibrate-rule --fix-commit <sha> -- <cmd>`):**
   - Instead of requiring hand-crafted `gold/` and `mutant/` directories, `sig lab calibrate-rule` materializes `fix_commit^` (the real buggy parent) and `fix_commit` (the real fix) from `BareHost` ODB in `/tmp` and verifies:
     $$\text{Exit}(\texttt{fix\_commit}^\wedge) \neq 0 \quad \land \quad \text{Exit}(\texttt{fix\_commit}) = 0 \quad \land \quad \text{Exit}(\texttt{HEAD}) = 0$$
   - One command, zero committed fixture bloat, 100% grounded in a real defect that actually happened!

---

## Immediate Payoff on `sig-v2` Tonight (Concrete Dogfood Action Plan)

1. **Run `knip` + `rust-analyzer scip` (`sig lab graph orphans`) on `sig-v2` `HEAD`:**
   - Immediately surfaces the **28 uncalled `SigClient` methods** in [`packages/sdk/src/client.ts:1379-4026`](file:///Users/ember/sig/sig-v2/packages/sdk/src/client.ts#L1379) (telling us concretely which ones—like `reconcileRepoOutbox`, `reconcileKeygateLiability`, `dispatchCloudRun`, `importWorkspaceBundle`—still need UI wiring in `SettingsIntegrationsCard.tsx` vs. dead shims to delete) and flags [`crates/sig-pg/src/lib.rs:13`](file:///Users/ember/sig/sig-v2/crates/sig-pg/src/lib.rs#L13) (`scope_transaction_to_workspace`, reminding us to wire Postgres RLS transaction scoping into `sig-store/src/database/postgres.rs`!).
2. **Replace [`surface_pass.rs`](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/surface_pass.rs)'s Bespoke SDK Heuristics with Universal `SCIP` + `knip` + E2E Coverage:**
   - Keep `SIG-SEC-001` and `SIG-TENANT-001` ([`sql_privilege_pass.rs`](file:///Users/ember/sig/sig-v2/crates/sig-analyze/src/sql_privilege_pass.rs), which checks a genuine multi-tenant SQL security property not covered by generic linters), while replacing `sig-v2`-only SDK route counting with universal `SCIP` + `knip` + $G_D$ orphan detection that works identically for every SIG user!
3. **Ship `sig lab graph {map, context, orphans}` + `sig_symbol_context` + `PostToolUse` Twin-Preflight Nudge (`~550 LOC` total):**
   - Gives every agent inside `sig` instant `<1.5 KB` PageRank `RepoMap` orientation at Minute 0, `<30 ms` `who-calls` confidence to refactor monoliths (`campaign_api.rs` $\to$ shared `AgentStepRunner`) in place at Minute 1, and diff-scoped zero-ceremony island prevention at Merge Time.

---

## Primary References Archived & Consulted

- **Code Graphs, LSP & Agent Retrieval:**
  - Douglas A. Creager & Hendrik van Antwerpen (2023). *Stack Graphs: Name Resolution at Scale*. EVCS 2023 (`arXiv:2211.01224`). Archived: [`2022-creager-van-antwerpen-stack-graphs-name-resolution-at-scale-2211.01224.pdf`](file:///Users/ember/paperbin/2022-creager-van-antwerpen-stack-graphs-name-resolution-at-scale-2211.01224.pdf) / [`.txt`](file:///Users/ember/paperbin/2022-creager-van-antwerpen-stack-graphs-name-resolution-at-scale-2211.01224.txt).
  - Zhenghong Yu, Hangdong Zhao, Wanzhu Hou & Paraschos Koutris (2026). *FlowLog: Re-thinking Datalog for Fast and Extensible Static Analysis*. SPLASH Companion '26 (`arXiv:2607.23971`). Archived: [`2026-flowlog-rethinking-datalog-differential-dataflow-static-analysis-2607.23971.txt`](file:///Users/ember/paperbin/2026-flowlog-rethinking-datalog-differential-dataflow-static-analysis-2607.23971.txt).
  - Junsong Pu, Yichen Li & Zhuangbin Chen (2026). *TypeScript Repository Indexing for Code Agent Retrieval*. `arXiv:2604.18413`. Archived: [`2026-pu-et-al-typescript-repository-indexing-code-agent-retrieval-2604.18413.pdf`](file:///Users/ember/paperbin/2026-pu-et-al-typescript-repository-indexing-code-agent-retrieval-2604.18413.pdf) / [`.txt`](file:///Users/ember/paperbin/2026-pu-et-al-typescript-repository-indexing-code-agent-retrieval-2604.18413.txt).
  - Andrew Blinn, Xiang Li, June Hyung Kim & Cyrus Omar (2024). *Statically Contextualizing Large Language Models with Typed Holes*. OOPSLA 2024 (`arXiv:2409.00921`). Archived: [`blinn2024-statically-contextualizing-llms-typed-holes.txt`](file:///Users/ember/paperbin/blinn2024-statically-contextualizing-llms-typed-holes.txt).
  - Ramakrishna Bairi et al. (2024). *CodePlan: Repository-level Coding using LLMs and Planning*. FSE 2024 (`arXiv:2309.12499`). Archived: [`2023-bairi-et-al-codeplan-repository-level-coding-llms-planning-2309.12499.pdf`](file:///Users/ember/paperbin/2023-bairi-et-al-codeplan-repository-level-coding-llms-planning-2309.12499.pdf) / [`.txt`](file:///Users/ember/paperbin/2023-bairi-et-al-codeplan-repository-level-coding-llms-planning-2309.12499.txt).
  - Siru Ouyang et al. (2025). *RepoGraph: Enhancing AI Software Engineering with Repository-level Code Graph*. ICLR 2025 (`arXiv:2410.14684`). Archived: [`ouyang2024-repograph-repository-level-code-graph-2410.14684.txt`](file:///Users/ember/paperbin/ouyang2024-repograph-repository-level-code-graph-2410.14684.txt).
  - Zhaoling Chen et al. (2025). *LocAgent: Graph-Guided LLM Agents for Code Localization*. ACL 2025 (`arXiv:2503.09089`). Archived: [`2025-chen-et-al-locagent-graph-guided-llm-code-localization-2503.09089.pdf`](file:///Users/ember/paperbin/2025-chen-et-al-locagent-graph-guided-llm-code-localization-2503.09089.pdf) / [`.txt`](file:///Users/ember/paperbin/2025-chen-et-al-locagent-graph-guided-llm-code-localization-2503.09089.txt).
  - Xiangyan Liu et al. (2026). *CodexGraph: Bridging Large Language Models and Code Repositories via Code Graph Databases*. `arXiv:2408.03910v3`. Archived: [`2024-liu-et-al-codexgraph-code-graph-databases-2408.03910.pdf`](file:///Users/ember/paperbin/2024-liu-et-al-codexgraph-code-graph-databases-2408.03910.pdf) / [`.txt`](file:///Users/ember/paperbin/2024-liu-et-al-codexgraph-code-graph-databases-2408.03910.txt).
- **Soundiness, Call Graphs & Static+Dynamic Executability:**
  - Benjamin Livshits, Manu Sridharan, Yannis Smaragdakis, Ondřej Lhoták et al. (2015). *In Defense of Soundiness: A Manifesto*. CACM 58(2), `10.1145/2644805`. Archived: [`2015-livshits-et-al-in-defense-of-soundiness-cacm.pdf`](file:///Users/ember/paperbin/2015-livshits-et-al-in-defense-of-soundiness-cacm.pdf) / [`.txt`](file:///Users/ember/paperbin/2015-livshits-et-al-in-defense-of-soundiness-cacm.txt).
  - Michael Reif, Florian Kübler, Michael Eichberg, Dominik Helm & Mira Mezini (2019). *Judge: Identifying, Understanding, and Evaluating Sources of Unsoundness in Call Graphs*. ISSTA 2019 (`10.1145/3293882.3330555`, full text verified via Scry `academic.papers`).
  - Vitalis Salis, Thodoris Sotiropoulos, Panos Louridas, Diomidis Spinellis & Dimitris Mitropoulos (2021). *PyCG: Practical Call Graph Generation in Python*. ICSE 2021 (`arXiv:2103.00587`). Archived: [`2021-salis-et-al-pycg-practical-call-graph-generation-python-2103.00587.pdf`](file:///Users/ember/paperbin/2021-salis-et-al-pycg-practical-call-graph-generation-python-2103.00587.pdf) / [`.txt`](file:///Users/ember/paperbin/2021-salis-et-al-pycg-practical-call-graph-generation-python-2103.00587.txt).
  - Yogya Gamage, Meriem Ben Chaaben, Martin Monperrus & Benoit Baudry (2026). *FIKA: Expanding Dependency Reachability with Executability Guarantees*. `arXiv:2604.20015v2`. Archived: [`2026-gamage-et-al-fika-dependency-reachability-executability-2604.20015.pdf`](file:///Users/ember/paperbin/2026-gamage-et-al-fika-dependency-reachability-executability-2604.20015.pdf) / [`.txt`](file:///Users/ember/paperbin/2026-gamage-et-al-fika-dependency-reachability-executability-2604.20015.txt).
- **Industrial Static Analysis, Refactoring Alignment & LLM Checker Synthesis:**
  - Caitlin Sadowski, Edward Aftandilian, Alex Eagle, Liam Miller-Cushon & Ciera Jaspan (2018). *Lessons from Building Static Analysis Tools at Google*. CACM 61(4), `10.1145/3188720` (full text verified via Scry `academic.papers`).
  - Dino Distefano, Manuel Fähndrich, Francesco Logozzo & Peter W. O'Hearn (2019). *Scaling Static Analyses at Facebook*. CACM 62(8), `10.1145/3338112` (full text verified via Scry `academic.papers`).
  - Chenyuan Yang, Zijie Zhao, Zichen Xie, Haoyu Li & Lingming Zhang (2025). *KNighter: Transforming Static Analysis with LLM-Synthesized Checkers*. SOSP 2025 (`arXiv:2503.09002`). Archived: [`2025-yang-et-al-knighter-llm-synthesized-checkers-2503.09002.pdf`](file:///Users/ember/paperbin/2025-yang-et-al-knighter-llm-synthesized-checkers-2503.09002.pdf) / [`.txt`](file:///Users/ember/paperbin/2025-yang-et-al-knighter-llm-synthesized-checkers-2503.09002.txt).
  - Ziyang Li, Saikat Dutta & Mayur Naik (2025). *IRIS: LLM-Assisted Static Analysis for Detecting Security Vulnerabilities*. ICLR 2025 (`arXiv:2405.17238`). Archived: [`2024-li-dutta-naik-iris-llm-assisted-static-analysis-2405.17238.pdf`](file:///Users/ember/paperbin/2024-li-dutta-naik-iris-llm-assisted-static-analysis-2405.17238.pdf) / [`.txt`](file:///Users/ember/paperbin/2024-li-dutta-naik-iris-llm-assisted-static-analysis-2405.17238.txt).
  - Alex Thillen, Niels Mündler, Veselin Raychev & Martin Vechev (2026). *CodeTaste: Can LLMs Generate Human-Level Code Refactorings?* ICML 2026 (`arXiv:2603.04177v2`). Archived: [`2026-thillen-et-al-codetaste-human-level-code-refactorings-2603.04177.pdf`](file:///Users/ember/paperbin/2026-thillen-et-al-codetaste-human-level-code-refactorings-2603.04177.pdf) / [`.txt`](file:///Users/ember/paperbin/2026-thillen-et-al-codetaste-human-level-code-refactorings-2603.04177.txt).
  - Gabe Orlanski et al. (2026). *SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks*. `arXiv:2603.24755`. Archived: [`2026-orlanski-slopcodebench-coding-agents-degrade-long-horizon-2603.24755.txt`](file:///Users/ember/paperbin/2026-orlanski-slopcodebench-coding-agents-degrade-long-horizon-2603.24755.txt).
  - Hong et al. (2026). *SWE Refactor Bench: Long-Horizon Whole-Codebase Refactoring*. `arXiv:2608.23564`. Archived: [`2026-swe-refactor-bench-long-horizon-whole-codebase-refactoring-2608.23564.txt`](file:///Users/ember/paperbin/2026-swe-refactor-bench-long-horizon-whole-codebase-refactoring-2608.23564.txt).
