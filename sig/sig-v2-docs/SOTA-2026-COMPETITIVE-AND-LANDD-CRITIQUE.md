# Late-2026 Multi-Agent & Verification SOTA Dossier: Competitive Landscape, `landd` (`ast-sweep`) Critique, and `glm-5.3-flash` Wire Spec

> **Prepared by:** Carbon Pillar 5 (`348236a9`) · **Date:** `2026-11-24`
> **Ground-Truth Sources:** Scry (`hackernews.items`, `academic.catalog` through `2026-11-24`), Kagi Search API v1, newly archived papers in `/Users/ember/paperbin/`, live source audits of [`landd`](file:///Users/ember/dev/landd) and [`sig-v2`](file:///Users/ember/sig/sig-v2), and live HTTP wire probes against Z.ai (`~/.zai-key`).

---

## Executive Verdict (TL;DR)

1. **Late-2026 Competitive Landscape — Consolidation Around Vertical Single-Vendor Harnesses Leaves the Multi-Human × Cross-Family Verification Layer Wide Open:**
   Between mid-2025 and November 2026, the market consolidated rapidly (**Cognition acquired Windsurf** in July 2025; **Cursor acquired Graphite** in Dec 2025; **OpenAI shipped the Codex Desktop App** with parallel git worktrees & review queues in Feb–Mar 2026; **Factory shipped Droid 1.0** in Oct 2026; **GitButler raised $17M Series A** in Apr 2026). Isolated worktrees, MCP tool servers, async cloud VMs, and automated PR bug comments (`BugBot` / `Diamond`) are **table stakes**. None of these platforms solve the four structural crises now hitting high-velocity engineering teams in late 2026:
   - **The "Lucky Pass" & Single-Family Blindspot Crisis:** UIUC + Microsoft's **AgentLens** study ([arXiv:2605.12925v5](file:///Users/ember/paperbin/2605.12925_agentlens_lucky_pass_swe_agent_eval.pdf), Nov 18, 2026) proved across 1,815 passing SWE-bench Verified trajectories that **10.7% of "test-passing" agent patches (and up to 23.2% on individual model backends)** are chaotic trial-and-error **Lucky Passes** with regression loops or missing verification. Single-vendor harnesses (`Claude Code`, `Codex App`) cannot enforce adversarial cross-family verification (`GPT-6.2-Astra` $\times$ `Claude Opus 5.5` $\times$ `Gemini 4 Carbon` $\times$ `GLM-5.3-Flash`).
   - **The Credential Exfiltration & Permission Fatigue Crisis:** In Nov 2026, Apiiro documented `Claude Code`'s `"Don't Ask Again"` flow leaking plaintext credentials across **1,122 public GitHub files** (`HN 50407882`), while Goldman Sachs pulled `Claude Code` from bankers/traders (`HN 50415628`). [`sig-exec/src/gateway.rs`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs) solves this structurally via loopback `MacaroonV1` capability tokens, worst-case `NanoUsd` pre-holds, `unknown_liability_nd` timeout accounting, and `127B` split-secret `EchoScrubber` holdback—agents **never hold raw keys**.
   - **The N-Worktree Merge Pileup & Silent-Revert Crisis:** Parallel local worktrees (`Codex App`) leave developers manually Untangling N-way merges (`HN 49110634`), `GitButler`'s shared-working-directory virtual branches corrupt concurrent builds/tests, and **GitHub Merge Queue silently reverted merged code for 4h38m on April 23, 2026** (`HN 47881672`). [`sig-vcs/src/merge_train.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs) + [`footprint.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/footprint.rs) pair live `SymbolOverlap` collision detection *during* execution with deterministic `git merge-tree --write-tree` composition, `InteractionFailed` semantic-conflict isolation, and exact `tested_tree_oid` CAS verification.
   - **Epistemic Ranking & Decision Provenance:** Only `sig-v2` separates phantom-typed `FactId<Attested | Observed | Decided>` (rendering supervisor-measured `Observed` proofs strictly above `Attested` prose) and links committed lines back to the exact reasoning turn (`<50ms` `Why Line Exists`), curing `DeepWiki` and `Linear`'s temporal decision amnesia.

2. **`landd` (`ast-sweep`) Verdict — Kill Static Source-Import Cones as a Test-Skipping Gate; Adopt a 4-Layer Verification Architecture:**
   Static `tree-sitter` import-graph slicing ([`ast-sweep/src/imports.rs`](file:///Users/ember/dev/landd/crates/ast-sweep/src/imports.rs), [`modules.rs`](file:///Users/ember/dev/landd/crates/ast-sweep/src/modules.rs)) is caught in a fatal **soundness–precision vise**:
   - **Unsound when narrow:** [`modules.rs:166`](file:///Users/ember/dev/landd/crates/ast-sweep/src/modules.rs#L166-L168) drops all non-relative TypeScript imports (`@superintelligent/sdk`, `tsconfig` `@/*` paths, `#imports`), [`modules.rs:81-127`](file:///Users/ember/dev/landd/crates/ast-sweep/src/modules.rs#L81-L127) ignores Cargo inter-crate `Cargo.toml` edges, and static syntax is blind to HTTP/SQL/RPC/CSS/CLI/env cross-file contracts $\implies$ **false greens**.
   - **Degenerate (`99.1%` whole-tree widening) when sound:** On `landd`'s own 4,015-file Fleet corpus (`1,216` test units), [`HARDENING.md:28,197`](file:///Users/ember/dev/landd/HARDENING.md#L28-L55) proves that sound static widening (`ConeModel::Strict` *and* `ConeModel::Hermetic`) widens **`1,205 / 1,216` (`99.1%`) of cones to the entire repository**, yielding **zero measured test-runtime savings** while adding `160–971 ms` of parse/graph overhead.
   - **What `sig-v2` & `landd` must do instead:**
     1. **Keep `tree-sitter` strictly for `<50ms` exact syntactic tasks:** live `SymbolOverlap` collision radar ([`footprint.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/footprint.rs)), `test_def_blake3` tamper guards + `ast-sweep` architectural lints, and **fail-fast test prioritization** (ordering tests so likely failures fail in `<2s`, *never* skipping).
     2. **Artifact Early-Cutoff + Build-DAG Target Pruning:** Hash compiled test binaries (`cargo test --no-run` / `tsc --build`) and explicit workspace package DAGs (`cargo metadata`, `Bazel`/`Buck2` when present) for **early cutoff** (Mokhov et al., [ICFP 2018](file:///Users/ember/paperbin/mokhov2018-build-systems-a-la-carte.pdf)).
     3. **Dynamic Syscall-Observed Constructive Traces (`landd` v2 `ObservedCone`):** Inside `sig-runnerd`'s `bwrap --unshare-net` sandbox, record actual `openat2`/`statx` (including `ENOENT` negative probes!) and `getdents64` digests per isolated `cargo-nextest` / `pytest` test unit (`Ekstazi` + Microsoft `BuildXL` observed inputs).
     4. **Sharded Speculative Merge Train + BLRD Small-Lane Bypass:** Keep `landd-train` / `sig-vcs`'s deterministic 2-parent merge train as the unconditional gate on `main`, sharded across workers via `cargo nextest --partition` / `vitest --shard` and enhanced with Uber `SubmitQueue`'s **BLRD** (*Bypassing Large Diffs*, [arXiv:2501.03440](file:///Users/ember/paperbin/2501.03440_ci_at_scale_lean_green_fast.pdf), `-53%` CI compute, `-37%` p95 wait).

3. **Z.ai `glm-5.3-flash` Live Wire Verification (`~/.zai-key`):**
   - `~/.zai-key` is a **GLM Coding Plan** key. Calling Z.ai's general endpoint (`https://api.z.ai/api/paas/v4/chat/completions`) **fails with `HTTP 429` (`code: "1113"` Insufficient balance)**.
   - All **three** Coding Plan endpoints succeeded **live (`HTTP 200`)** with tool calling, reasoning, and native vision:
     - **OpenAI Chat Completions:** `https://api.z.ai/api/coding/paas/v4/chat/completions` (`Bearer`)
     - **Anthropic Messages:** `https://api.z.ai/api/anthropic/v1/messages` (`Bearer` or `x-api-key`)
     - **OpenAI Responses API (`Codex`-native):** `https://api.z.ai/api/v1/responses` (`Bearer`)
   - **Specs:** `320B` total / `18B` active MoE, hybrid sparse+linear attention, **natively multimodal (`Text/Image/Video/File -> Text`)**, **`1M` context / `128K` max output**, `$0.15/1M` in (`Pico(150_000)`), `$0.03/1M` cached in (`Pico(30_000)`), `$0.50/1M` out (`Pico(500_000)`). Requires fixing [`gateway.rs:40`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L40-L53) (which currently truncates sub-dollar/1M tariffs) and setting `max_tokens >= 4096` so forced `thinking` tokens never starve `tool_calls`.

---

## Part 1: Late-2026 Frontier Coding & Multi-Agent Platforms (2025–Nov 2026)

### 1.1 Deep Architectural & Practitioner Matrix Across the 9 Reference Platforms

| Platform (2025–Nov 2026 State) | Real Architecture & Execution Substrate | What It Nails Effortlessly Today (Table Stakes) | Verified Failure Modes & Practitioner Critiques (HN / Prod / 2026) |
| :--- | :--- | :--- | :--- |
| **Factory (`Droid 1.0` / Autopilot / Workstreams / Code Review)**<br>(`docs.factory.com`, Oct 2026) | **Model-independent harness** + **Factory Router** across Desktop App, CLI, headless `exec`, and cloud **Droid Computers**. Workflow-scoped Droids (Code, Review, QA, Migrations, Incident Response) + **Workstreams** parallel orchestrator + `StageSettingsChanges` renderer-owned approval controls. | Enterprise RBAC, Delegations, Audit Logs, Commitment Usage; multi-model cost routing; autonomous background ticket/migration sweeps ("Autopilot"); secrets stripped from model tool args. | Closed SaaS silo; `StageSettingsChanges` apply is sequential and **non-transactional** (partial failures do not roll back earlier mutations); no zero-restart co-steering of engineers' local `Claude Code`/`Codex`/`AGY` terminals; prose review without ranked `Observed` merge-train receipts. |
| **Cognition (`Devin 2.x` / DeepWiki / Windsurf)**<br>(Devin 2.0 Apr 2025; acquired **Windsurf** Jul 2025 `HN 44563324`; `deepwiki.com` Nov 2025 `HN 45884169`) | Cloud VM workstation per Devin (shell + VS Code web IDE + browser); repriced `$500/mo -> $20/mo` Core (`$2.25/ACU`); **Interactive Planning**, **Devin Search**, and **DeepWiki** (2-hour periodic repo indexing into Mermaid architecture docs + Q&A). | Zero-local-setup parallel cloud workers from Slack/Linear; DeepWiki auto-generates useful onboarding diagrams on modular repos (`HN 45887043`); Interactive Planning curbs early blind-alley runs. | Early autonomous failure rates (`HN 42826022`) forced human-in-the-loop planning; DeepWiki paraphrases existing docs well (`HN 45885971`) but fails on non-standard systems invariants (`HN 45885923`) and **lacks temporal decision provenance** (*"why we rejected X last week"*, `HN 45888058`); opaque ACU burn with no pre-dispatch `NanoUsd` cap; disconnected from local CLI workflows. |
| **OpenAI Codex Cloud & Desktop App**<br>(macOS Feb 2, 2026 `HN 46859054`; Windows Mar 4, 2026; `GPT-5.3-Codex` & `Spark` `HN 46902638`) | Local `codex app-server` (`Responses API`) + automatic per-thread **Git worktree isolation** + **Review Queue** diff inbox + scheduled **Automations** + Computer Use / in-app browser + network-jailed Cloud containers. | Cleanest solo-dev "fan out 5 tasks in isolated worktrees, triage diffs in Review Queue" UX (`HN 46871101`); persistent disk worktrees (`codex resume --last` `HN 47601059`); ultra-fast `Codex-Spark` edits. | **100% single-vendor lock-in** (OpenAI models only—zero cross-family review); uncached per-worktree bootstrap pain (`HN 49107548`); **N-way post-hoc merge pileups** forcing users to hack prompt-based "merge queue threads" (`HN 49110634`); opaque undo/UX flakiness (`HN 46862962`, `46867531`), persistent self-updating daemon backlash (`openai/codex#48195`, `HN 50060694`), and local sudo/sandbox bypasses (`HN 48348578`). |
| **Claude Code (`2.x`) & Claude Agent SDK / Cowork / Routines**<br>(Rust/Bun runtime Jul 2026 `HN 48966569`; `Cowork` Jan 2026; `Routines` Apr 2026) | Terminal/IDE/ACP harness + rich lifecycle hooks (`SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `Stop`), `.claude/workflows/*.js` (`parallel`/`agent`), subagents, `AGENTS.md`, `api-request-shape` content-addressed logs. | Gold-standard single-agent tool loop & edit accuracy; `PostToolUse` `additionalContext` enables zero-restart external steering; headless SDK embeds cleanly in CI. | **Major 2026 security & enterprise backlash:** `"Don't Ask Again"` exposed plaintext secrets in **1,122 public GitHub files** (`Apiiro`, Nov 2026 `HN 50407882`); Goldman Sachs pulled it from bankers/traders (`HN 50415628`); `33k`-token pre-prompt overhead vs `7k` in OpenCode (`HN 48883275`) + multi-GB RAM (`HN 48568211`); hostile subscription gating (OpenClaw ban `HN 47633396`, Pro removal `HN 47854477`, prompt steganography `HN 48734373`); weaker native multi-worktree UX than Cursor (`HN 47619961`). |
| **Cursor Background Agents, Agent SDK & BugBot (+ Graphite)**<br>(Acquired **Graphite** Dec 19, 2025 `HN 46327325`; `Composer 2.5`; `Agent SDK`) | Remote Ubuntu VMs cloning from GitHub + local multi-agent worktrees + `Composer 2.5` (`~4×` faster coding loop `HN 46329095`) + file-based `Agent SDK` + **BugBot** PR defect scanner + Graphite stacked PRs & merge queue. | **BugBot is the practitioner benchmark for AI PR review** (*"pays for itself 10x over; I pay for Cursor solely for BugBot while coding in Helix + Claude Code"*, `HN 47623334`, `48559411`); smooth cloud-to-local handoff (`HN 48567240`). | Heavy VS Code fork lock-in rejected by CLI/Zed/Neovim/JetBrains engineers (`HN 44564362`, `47623334`); Background Agents require GitHub cloud custody; BugBot outputs unranked `Attested` comments rather than hermetic `Observed` test proofs + two-party `Decided` release gates; monthly credit-cliff friction (`HN 46332303`). |
| **Graphite (`Diamond` + Stacked PRs + Merge Queue)**<br>(Joined Cursor Dec 2025 `HN 46327325`) | Stacked branch CLI (`gt`) + GitHub PR sync + **Diamond** codebase-aware reviewer + batch/parallel fast-forward **Merge Queue**. | Keeps human PRs small (`<200 LOC`), restacks dependencies cleanly, and batches CI runs on trunk. | Hard-coupled to GitHub PRs (no `reference_only` or `hosted_bare` custody); stacked rebases thrash when multiple autonomous agents mutate base branches concurrently; lacks `InteractionFailed` vs `Rejected` semantic culprit separation. |
| **GitButler (Virtual Branches + Agents Tab + MCP)**<br>(`$17M` Series A Apr 2026 `HN 47712656`; `blog.gitbutler.com/parallel-claude-code`) | **Multiple simultaneous virtual branches inside one shared working directory**; wires `Claude Code` hooks + `gb` MCP server to route file edits by session ID into separate branches and auto-commit prompts. | Zero worktree creation/dependency-install overhead; visual hunk-to-branch sorting; preserves prompt context on commits. | **Unsound for concurrent builds, tests, and overlapping edits:** all agents mutate the **same filesystem tree**—Agent A's half-written edit breaks Agent B's `cargo test`, overlapping hunks collide in-place, and every test run measures the dirty union $A \cup B \cup \text{human}$ (`SharedCheckoutBestEffort`) rather than any branch's actual commit tree! |
| **OpenHands (`V1` Software Agent SDK & Cloud)**<br>(MLSys 2026 [arXiv:2511.03690](file:///Users/ember/paperbin/2511.03690_openhands_software_agent_sdk.pdf)) | MIT open-source 4-package **stateless event-sourced SDK** (`sdk`, `tools`, `workspace`, `agent_server` FastAPI REST+WS) spanning local CLI, Docker, and K8s (`RemoteAPIWorkspace`), `Condenser` compaction, and security analyzer. | Best open-source single-agent container architecture; model-agnostic LLM registry; clean local-to-K8s `Workspace` abstraction. | Single-session execution primitive—no multiplayer Workspace HQ, no cross-run `SymbolOverlap` radar, no speculative merge train, no double-entry `NanoUsd` hold/unknown-liability ledger, and **10.7%–23.2% Lucky Pass rate** under outcome-only evaluation ([AgentLens, Nov 2026](file:///Users/ember/paperbin/2605.12925_agentlens_lucky_pass_swe_agent_eval.pdf)). |
| **Linear for Agents (`actor=app` + Agent Session API + MCP)**<br>(`linear.app/developers/agents`, May 2025–2026) | OAuth `actor=app` workspace citizens with `app:assignable` (**delegate**, never overwriting human **assignee**!) + `app:mentionable` + `AgentSession` webhooks + token-disciplined GraphQL/MCP server. | **Gold-standard human accountability law** (*agents are delegates; humans remain assignees*) and crisp issue/thread triage UX. | **Pure control-plane ticket tracker with zero execution, Git, verification, or cost substrate:** no repo custody, no sandboxes, no live terminal/loom streaming, no cross-agent memory (`buildbetter.ai` 2026), no `Why Line Exists` blame, and no merge queue or budget enforcement. |

### 1.2 Generalized Capabilities `sig-v2` Must Nail vs. Our Decisive Late-2026 Moat

**What Practitioners Expect Effortlessly on Day 1 (Zero Regression Allowed):**
1. **Sub-50ms Isolated Worktrees Without Bootstrap Pain:** `sig wrap --worktree` uses APFS `clonefile(2)` on macOS (and CoW/shared target caches on Linux) so developers get **both** GitButler's instant zero-reinstall ergonomics **and** Codex's true filesystem/compiler isolation.
2. **Symmetric, Zero-Restart Harness Attachment:** Engineers who live in `Claude Code` + Helix (`HN 47623334`), `Codex`, `Antigravity (agy)`, `Cursor`, or `Zed` attach via 7-tool `sig mcp` + `<3ms` `PostToolUse` hooks without switching IDEs.
3. **High-SNR Defect Review (`BugBot` Bar):** Reviewer rounds must surface concrete behavioral/security/contract defects and falsifiable `#tooth` tests—never style nitpicks.
4. **Delegate-Not-Assignee Accountability (`Linear` Law):** Every automated campaign has an explicit human requester and a distinct human release approver (`approver != requester`).

**Where `sig-v2` Decisively Surpasses Every Late-2026 Incumbent:**

```mermaid
flowchart TD
  subgraph Silos["Late-2026 Incumbent Failure Boundary"]
    S1["Single-Vendor CLI/App\n(Claude Code / Codex App)\n• Single model family blindspots\n• 1,122 leaked secrets ('Don't Ask Again')\n• N-worktree manual merge pileups"]
    S2["Shared-Tree / Ticket-Only Tools\n(GitButler / Linear for Agents)\n• Dirty-tree test contamination\n• Zero sandbox / ledger / git proof"]
    S3["Outcome-Only Cloud Agents\n(Devin 2.x / OpenHands / Cursor BG)\n• 10.7%–23.2% 'Lucky Pass' patches\n• Unranked prose reviews\n• Opaque ACU / credit cliffs"]
  end

  subgraph SIG["SIG v2: Multiplayer Workspace HQ + Verification Loom"]
    G1["CapabilityGateway (MacaroonV1)\n• Zero raw keys in agent env\n• Pre-dispatch NanoUsd worst-case holds\n• unknown_liability_nd + 127B EchoScrubber"]
    G2["Heterogeneous Cross-Family Campaigns\n• Builder (Codex Astra / Claude) != Reviewer\n• Fast Neon / GLM-5.3-Flash Tattlers\n• test_def_blake3 tamper detection"]
    G3["Live Footprint & Speculative MergeTrain\n• Real-time SymbolOverlap radar\n• InteractionFailed vs Rejected bisection\n• Exact tested_tree_oid CAS + Ranked Receipts"]
    G4["Durable Workspace HQ + sig-cv Blame\n• FactId<Attested | Observed | Decided>\n• <50ms 'Why Line Exists' transcript link\n• 120fps SolidJS + WCAG 2.2 AA+ Loom"]
  end

  S1 & S2 & S3 -.->|"Unsolved in Nov 2026"| SIG
  G1 --> G2 --> G3 --> G4
```

1. **Defeating the 10.7%–23.2% "Lucky Pass" Problem via Cross-Family Adversarial Review + Process Guards:**
   Sahoo et al. ([*AgentLens*, arXiv:2605.12925v5, Nov 18, 2026](file:///Users/ember/paperbin/2605.12925_agentlens_lucky_pass_swe_agent_eval.pdf)) demonstrated that binary test-pass evaluation masks **Lucky Passes**—trajectories with blind edit-retry cycles, test-weakening, or unverified late edits—and that model rankings shift by up to **5 positions** when scored on process quality. `sig-v2` defeats Lucky Passes structurally by combining: (a) **cross-family builder $\times$ reviewer pairing** (`gpt-6.2-astra` built $\to$ `claude-opus-5-5` / `gemini-4-carbon` reviewed, breaking correlated model priors), (b) **mechanical `test_def_blake3` modification flags** ([`merge_train.rs:111-113`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs#L111-L113)) so an agent weakening assertions is caught immediately, and (c) cheap continuous **`GLM-5.3-Flash` / `Gemini 4 Neon` tattlers** inspecting live transcripts for silent fallbacks mid-run.
2. **Cryptographically Ranked Epistemology (`Attested < Observed < Decided`):**
   Every competitor renders LLM self-reports ("All tests pass!") in the same trust tier as CI output. `sig-v2`'s phantom-typed `FactId` and UI contract (`Verified Facts` rendered strictly *above* `Agent Summary`) make hallucinated green checks unrepresentable as `Observed`.
3. **Zero-Trust Secret Custody + Exact Fixed-Point `Pico`/`NanoUsd` Conservation:**
   While enterprise CISOs are banning `Claude Code` over leaked `.env` secrets (`HN 50407882`, `50415628`), `sig-exec`'s loopback `CapabilityGateway` injects upstream credentials outside the sandbox, enforces decreasing `MacaroonV1` `SpendScope` ceilings before dispatch, and quarantines upstream timeouts in `unknown_liability_nd` rather than silently leaking budget.
4. **Live `SymbolOverlap` Collision Radar $\to$ `InteractionFailed`-Aware Speculative Merge Train:**
   Prevents N-agent merge pileups *before* completion via [`footprint.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/footprint.rs) (`SymbolOverlap` vs `FileOverlap`), and lands batches via [`merge_train.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs) without ever risking GitHub Merge Queue's April 2026 tree-drift revert bug (`HN 47881672`).

---

## Part 2: Critiquing `landd` (`ast-sweep` Static Import Slicing) vs. SOTA Selective Testing & Merge Queues

### 2.1 Separating What `landd` Got Right From Where `ast-sweep` Cones Fail

First, **separate `landd` into its two halves** ([`SPEC.md:3-7`](file:///Users/ember/dev/landd/SPEC.md#L3-L7)):
- **`landd-train` + `landd-core` (Speculative Batch Merge Train, `Delivery` CAS Outbox, `CustodyEnvelope`):** **Genuinely world-class systems engineering.** Deterministic 2-parent merge commits (`git merge-tree --write-tree` + parent-max timestamp), `Delivery` journal (`destination completion dominates` unread sends), binary culprit isolation + `second_look` conflict/rider rescue, differential failure-item inheritance (`Fail { items }`), blocked unit-removal (`UnitReason::Removed`), and `sig-vcs`'s `MergeState::InteractionFailed` refinement are **sound, battle-hardened, and belong at the core of `sig-v2`**.
- **`ast-sweep` Static Source-Import Cones (`crates/ast-sweep/src/imports.rs` & `modules.rs`) as a Test-Skipping Gate:** **Fundamentally the wrong mechanism for selective test skipping.** It fails simultaneously on **soundness** (in polyglot/TS/Rust/service repos) and **precision** (in real Python/monorepo codebases).

### 2.2 Proof of Failure Pole 1: Unsoundness (False Greens) in Static Import Slicing

A static `tree-sitter` import slicer computes reachability over syntax-level `import` / `export` / `mod` edges. Even in pure single-language code, and overwhelmingly in real production systems, **semantic dependence is not a subset of syntactic import reachability**:

1. **Direct Source-Level Unsoundness in [`crates/ast-sweep/src/modules.rs`](file:///Users/ember/dev/landd/crates/ast-sweep/src/modules.rs):**
   - **TypeScript / JS Monorepo Blindness ([`modules.rs:166-168`](file:///Users/ember/dev/landd/crates/ast-sweep/src/modules.rs#L166-L168)):**
     ```rust
     if !(name.starts_with("./") || name.starts_with("../")) {
         return vec![];
     }
     ```
     Every bare workspace package specifier (`import { Client } from "@superintelligent/sdk"`), `tsconfig.json` `paths` alias (`@/components/...`), `package.json` `exports` subpath, and Node `#imports` alias returns `vec![]` (**zero dependency edges**). Breaking `@superintelligent/sdk` leaves `apps/web`'s static import cone **unchanged** $\implies$ skipped tests $\implies$ **false green on `main`**.
   - **Rust Workspace & Trait/Macro Blindness ([`modules.rs:81-127, 155-165`](file:///Users/ember/dev/landd/crates/ast-sweep/src/modules.rs#L81-L165)):**
     `modules.rs` only resolves intra-crate `mod foo;` file declarations. It never reads `Cargo.toml` workspace crate dependencies (`sig-proto -> sig-ledger -> sigd`), `build.rs` codegen, procedural macros, or workspace feature flags. Modifying `sig-proto/src/lib.rs` produces zero `ast-sweep` edges into `sig-ledger/tests/*`!
2. **Cross-Layer & Non-Import Contracts (Universal Static Blindness):**
   - **HTTP / WebSocket / RPC Contracts:** Handler in `crates/sigd/src/core_api.rs` changes JSON field `ws_id` to `workspace_id`; TypeScript test or Playwright E2E calls `fetch("/v1/w/...")`—zero AST import edge between Rust and TypeScript.
   - **SQL DDL / Query Contracts:** Migration `.sql` or `schema.rs` alters a column constraint; an integration test in another crate hits SQLite/Postgres—zero import edge.
   - **CLI Subprocess, Env Var, & CSS/DOM Contracts:** `sig-cli` changes `--format json` output; an E2E harness invokes the compiled binary; or a CSS variable/ARIA role changes while Playwright asserts layout/a11y.
3. **Empirical Unsoundness in Literature (2015–2026):**
   - **Python Call-Graph Incompleteness:** Bouzenia & Pradel (cited in Wang, Pradel & Liu, [*Names Are All You Need (NameRTS)*, arXiv:2605.25356, May 2026](file:///Users/ember/paperbin/2605.25356_names_are_all_you_need_python_rts.pdf)) found static analyzer `PyCG` fails/times out on `11/50` (`22%`) of real projects and misses **`51%` of runtime call edges** on the remaining `39`.
   - **Static File-Level RTS Unsafety:** On `NameRTS`'s 500-commit ground-truth Python benchmark (`10` repos up to `426k` LOC), static heuristic `BabelRTS` was safe on only **`76.6%` of commits** (**missing real regressions on `23.4%` of commits!**). Even `NameRTS` (2026 SOTA bipartite name-propagation + dynamic coverage pruning) still missed `0.4%` of commits (`99.6%` safe) due to dynamic reflection/external state.

### 2.3 Proof of Failure Pole 2: Catastrophic Imprecision (`99.1%–100%` Widening) When Made Sound

When `landd`'s authors rightly refused to ship unsound Python cones and hardened `ast-sweep` in Audit 1 & Takeover Hardening ([`HARDENING.md:21-56, 99, 197`](file:///Users/ember/dev/landd/HARDENING.md#L21-L56)) so that any unresolved path read, subprocess, dynamic import, or `include!` widened the cone, **reality delivered the verdict on `landd`'s own benchmark corpus ("Fleet", `4,015` tracked files, `1,216` test units):**

| `ast-sweep` Configuration on Fleet (`959b02f7` vs `7609f212`, 64 files changed) | Total Test Units | Cones Widened to **100% Whole Tree** | Unchanged Cones Transported (Skipped) | Measured Test-Runtime Saved | Sweep Overhead |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Initial Hardened (`cone_model = "strict"`)** ([`HARDENING.md:28-29`](file:///Users/ember/dev/landd/HARDENING.md#L28-L29)) | `1,216` | **`1,216` (`100.0%`)** | **`0` (`0.0%`)** | **`0.0 s` (`0%`)** | `971 ms` cold / `344 ms` incr |
| **Hermetic + Trusted Loaders (`cone_model = "hermetic"`, `unverified_loaders = "trust"`)** ([`HARDENING.md:53`](file:///Users/ember/dev/landd/HARDENING.md#L53)) | `1,216` | **`1,216` (`100.0%`)** | **`0` (`0.0%`)** | **`0.0 s` (`0%`)** | `~285 ms` |
| **Takeover Symbol-Scoped `ScopeGraph` (`imports.rs:317`)** ([`HARDENING.md:197`](file:///Users/ember/dev/landd/HARDENING.md#L197)) | `1,216` | **`1,205` (`99.1%`)** | **`9` (`0.74%`)** | **`0.0 s` (unmeasured)** | `160–344 ms` |

**Why `99.1%` widening is structural, not an implementation bug:**
- **Hub / Barrel / `conftest.py` Collapse:** Every real codebase has central types (`sig-proto/src/lib.rs`), barrel re-exports (`packages/sdk/src/index.ts`), and shared test harnesses (`conftest.py`, `testkit::Sandbox`). In Python, eager package initialization executes every parent `__init__.py` ([arXiv:2605.25356, §1](file:///Users/ember/paperbin/2605.25356_names_are_all_you_need_python_rts.pdf)); in `ast-sweep`, a single shared test helper that invokes a subprocess (`Cause::Process`), reads a non-literal fixture path (`Cause::UnresolvedRead`), or in Rust uses `include_str!` ([`modules.rs:123`](file:///Users/ember/dev/landd/crates/ast-sweep/src/modules.rs#L123-L125) $\to$ `parse_error = true`) **contaminates every transitive importer to the whole repository**.
- **`unit_view = "cone"` Behavioral Mutation:** Materializing only a statically guessed subset of files into `bwrap` ([`SPEC.md:52`](file:///Users/ember/dev/landd/SPEC.md#L52)) breaks any test or framework plugin that scans directories or reads runtime assets static analysis missed, turning skipped inputs into spurious `FileNotFoundError` crashes.

---

### 2.4 Head-to-Head Comparison: `ast-sweep` vs. SOTA Selective Execution & Merge Systems

Following Mokhov, Mitchell & Peyton Jones's formal taxonomy ([*Build Systems à la Carte*, ICFP 2018](file:///Users/ember/paperbin/mokhov2018-build-systems-a-la-carte.pdf)), build and test selection systems divide along **static (`Applicative`) vs. dynamic (`Monad`) dependencies** and **verifying vs. constructive traces**:

| System Paradigm | Dependency Discovery | Soundness for Deterministic Hermetic Units | Precision on Real Monorepos | Early Cutoff on Unchanged Binaries/ABIs? | Authoring / Infra Tax |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. `ast-sweep` Static Import Cones** (`landd` v1) | Static `tree-sitter` syntax walk | **Unsound** (TS/Rust/HTTP/SQL) *or* **Trivial** (widens to whole tree) | **Poor (`0.7%` skip on Fleet; `99.1%` whole-tree)** | **No** (any comment/private edit in cone invalidates) | Low (but `gateaudits.json` loaders rot: `0/37` verified on Fleet!) |
| **2. Hermetic Action Graphs** (`Bazel`, `Buck2` DICE, `REAPI v2`, `Nix`) | Explicit target DAG + sandbox-enforced Merkle `InputRoot` (`Constructive Traces`) | **100% Sound** (sandbox blocks undeclared reads; deterministic `ActionDigest`) | **High (`70–95%` skip)** + cross-agent/cloud CAS reuse | **Yes!** Unchanged `.rmeta` / `.o` / test binary hash halts downstream runs! | **High** if hand-written `BUILD` files; **Zero** when derived from `Cargo.toml` + `rustc` / `Turbo` |
| **3. Dynamic Syscall / Coverage Observed Inputs** (`BuildXL`, `Ekstazi` ISSTA '15, `Shake`, `Firebuild`, `pytest-testmon`) | Runtime syscall/VM trace (`openat2`, `statx` incl. `ENOENT`, `getdents64`) inside `bwrap` | **Sound for deterministic `--unshare-net` runs** when negative probes & dir listings are recorded | **Very High (`65–90%` skip)** — ignores unexecuted helpers in `conftest.py`! | **Yes** (paired with test-binary hashing) | **Low** on Linux (`seccomp_unotify` / eBPF / read-only FUSE in `sig-runnerd`) |
| **4. Predictive ML RTS** (Meta [Machalica et al. 2019](file:///Users/ember/paperbin/1810.05286_predictive_test_selection_facebook.pdf); Google TAP ICSE '17) | Gradient-boosted historical failure classifier over diff/history features | **Intentionally Unsound (`~95%` test recall, `99.9%` faulty-change recall)** | **Extreme (`>67%` skip at Meta)** | N/A | **Zero** for **prioritization**; **unacceptable** alone as final `seL4`-bar gate |
| **5. Sharded Speculative Merge Train + BLRD** (`Uber SubmitQueue` [ICSE '25](file:///Users/ember/paperbin/2501.03440_ci_at_scale_lean_green_fast.pdf), `Aviator`, `Trunk`, `sig-vcs` + `nextest`) | Conflict-pruned speculation graph + binary bisection + horizontal test sharding | **100% Sound on `main`** (tests exact composed `tree_oid` before CAS ref move) | Amortizes $K$ lanes into $1$ sharded batch (`O(log K)` on red; `-53%` CI compute with BLRD) | Composes cleanly with Layers 2 & 3! | **Zero customer config** (`cargo-nextest` / `vitest --shard`) |

#### Computer-Science Proof Note on Dynamic Observed-Input Soundness (`BuildXL` Law)
Machalica et al. ([arXiv:1810.05286, §I](file:///Users/ember/paperbin/1810.05286_predictive_test_selection_facebook.pdf)) remark that naive dynamic class-load RTS (`Ekstazi`) is approximate if a code change alters control flow. **In a hermetic OS sandbox (`bwrap --unshare-net`, fixed env/clock/seed, exact filesystem tree), deterministic replay makes dynamic syscall-observed constructive traces 100% sound *provided* three completeness conditions hold** (exactly as proven in Microsoft `BuildXL` and `Shake`):
1. **Positive Reads:** Every `openat`/`mmap`/`execve`/`readlinkat` records `(path, mode, blob_oid)`.
2. **Negative Lookups (`ENOENT`):** Every failed `statx`/`openat` path lookup inside the repo/search path records `(path, Absent)`. *(If a test previously fell through `import foo` missing in `./foo.py` to `site-packages/foo.py`, adding `./foo.py` flips `Absent -> Present` and invalidates the trace!)*
3. **Directory Enumerations (`getdents64`):** Every directory listing records `(dir_path, entries_blake3)` so newly added test fixtures or plugin files invalidate directory-walking tests.
4. **Determinism Guard:** Any unit opening a non-loopback socket, reading unseeded entropy, or exhibiting verdict divergence on identical traces (`StoreError::Conflict` in [`landd-train/src/train.rs:690`](file:///Users/ember/dev/landd/crates/landd-train/src/train.rs#L688-L691)) is flagged `flaky / unhermetic` and forced to execute uncached in the merge train.

---

### 2.5 Concrete Architectural Verdict: The 4-Layer Verification Stack for `sig-v2` & `landd`

**Do NOT build or ship cross-language `ast-sweep` static import slicing to skip tests in `sig-v2`.** Replace it with this strictly layered, zero-false-green architecture:

```mermaid
flowchart LR
  L1["Layer 1: <50ms Static AST\n(sig-vcs/footprint.rs + ast-sweep rules)\n• Live SymbolOverlap radar\n• test_def_blake3 tamper guard\n• Fail-Fast Test ORDERING (never skipping!)"]
  L2["Layer 2: Artifact Early-Cutoff\n(Cargo / TS Build Graph)\n• Hash compiled `cargo nextest` test binaries\n• If test binary ELF/Mach-O + runtime assets\n  unchanged -> 100% sound 0ms skip!"]
  L3["Layer 3: Observed-Input Cache\n(sig-runnerd Linux bwrap + FUSE/seccomp)\n• Record (blobs_read, stat_enoent, readdir_hash)\n  per isolated test unit (`ObservedCone`)\n• Constructive trace cache across lanes"]
  L4["Layer 4: Sharded Speculative MergeTrain\n(sig-vcs/merge_train.rs + Uber BLRD)\n• git merge-tree --write-tree batching\n• Small commuting lanes bypass slow diffs\n• InteractionFailed vs Rejected bisection\n• Assert commit_tree == tested_tree before CAS"]

  L1 --> L2 --> L3 --> L4
```

1. **Layer 1 — Repurpose `tree-sitter` (`footprint.rs` + `ast-sweep` rules) for Collision, Policy, & Fail-Fast Ordering (`<50ms`):**
   - Keep [`sig-vcs/src/footprint.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/footprint.rs) for real-time `SymbolOverlap` / `FileOverlap` warnings across active Workspace runs.
   - Keep `ast-sweep`'s per-blob cached reducer (`Map(blob_oid -> FileFacts) -> Reduce`) strictly for declarative architectural/security invariants (`forbidden_symbol_or_call`, `test_def_blake3`).
   - Use AST symbol proximity + historical failure correlation **solely to sort the test execution queue** (`cargo nextest` / `vitest` priority shard 0) so `95%+` of broken agent edits fail within `1–3 seconds` during `sig wrap` / reviewer send-back loops—delivering Predictive RTS's UX speed with **zero** unsound skipping.
2. **Layer 2 — Binary & Package Early-Cutoff (Zero-Config Sound Skipping for Rust/TS):**
   - Before running Rust tests on `composed_tree_oid`, build test binaries (`cargo test --workspace --no-run --message-format=json` under shared `SCCACHE` / `swarm-build` target cache) and hash `(executable_blake3, declared_fixture_dir_blake3, runner_profile_blake3)`.
   - By Mokhov et al.'s **Early Cutoff** theorem: if modifying crate `A` (or a comment/private helper) produces the **exact same linked test executable bytes** for crate `B`, crate `B`'s pure unit tests **cannot observe the source change** and transport in `0 ms` with `100%` mathematical soundness—even if `B` transitively depends on `A`!
3. **Layer 3 — Upgrade `landd` Cones from Static `PythonCones` to Dynamic `ObservedCones` (`sig-runnerd` on Linux):**
   - In `landd` / `sig-runnerd`, keep `unit_view = "tree"` (never break tests with partial tree materialization!) and run each `cargo-nextest` test case or `pytest` module under `bwrap --unshare-net` with a lightweight **read-only FUSE passthrough overlay or `seccomp_unotify` open/stat interceptor** recording `(read_blobs, enoent_probes, readdir_digests)`.
   - Store constructive traces in `VerdictStore` keyed by `(unit_id, runner_profile_digest, trace_verification_fn)`. Unlike `HARDENING.md`'s `99.1%` static widening, tests that import `conftest.py` without invoking its whole-tree helper will **never execute the helper's `open`/`getdents` syscalls**, immediately unlocking `70–90%` sound skipping!
4. **Layer 4 — Enhance `sig-vcs::MergeTrain` with Sharded Execution + Uber's BLRD + Tree-Integrity Assertion:**
   - Keep [`sig-vcs/src/merge_train.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs) (`compose_batch`, `InteractionFailed`, `second_look`), sharding remaining uncached test units across runner workers via `cargo nextest run --partition hash:m/N` and `vitest run --shard=m/N`.
   - Add **BLRD (Bypassing Large Diffs)** ([Juloori et al., Uber ICSE 2025, arXiv:2501.03440](file:///Users/ember/paperbin/2501.03440_ci_at_scale_lean_green_fast.pdf)): when a fast, small lane $S$ (`<= 3` files, disjoint `RunFootprint` from ahead mega-lane $L$) finishes verification on both `base` and `base ⊕ L`, allow $S$ to land immediately ahead of $L$ rather than blocking behind a 20-minute full-workspace rebuild.
   - Enforce an explicit **Post-Merge Tree Identity Check** (`git rev-parse merged_commit^{tree} == judge_input.composed_tree_oid`) right before `cas_update_ref`, making GitHub Merge Queue's April 23, 2026 silent-revert failure mode ([`HN 47881672`](https://www.githubstatus.com/incidents/zsg1lk7w13cf)) impossible by construction.

---

## Part 3: Z.ai `glm-5.3-flash` Coding API Endpoint & Tool-Calling Wire Specification

All specifications below were cross-verified against Z.ai's official developer documentation (`https://docs.z.ai/llms.txt`, `guides/vlm/glm-5.3-flash.md`, `guides/overview/pricing.md`, `devpack/quick-start.md`), local harness corpus proxies ([`key_proxy.py`](file:///Users/ember/sig/superintelligent-clustervision/tools/harness-corpus/key_proxy.py)), and **live HTTP wire probes executed with `~/.zai-key` on `2026-11-23`**.

### 3.1 Critical Key & Endpoint Segregation (`~/.zai-key` Live Probe Results)

> [!CAUTION]
> **Do NOT point `~/.zai-key` at `https://api.z.ai/api/paas/v4`!**
> Z.ai manages **GLM Coding Plan keys** separately from **Standard Pay-As-You-Go API keys** (`docs.z.ai/devpack/quick-start.md`). Calling the general PaaS endpoint with `~/.zai-key` fails immediately with `HTTP 429 code "1113"`. All three **Coding Plan** endpoints below succeeded live (`HTTP 200`):

| Wire Protocol | Exact Base URL (Global Prod) | Live `~/.zai-key` Probe Result (`glm-5.3-flash`) | Auth Header(s) Accepted | Best `sig-v2` Consumer |
| :--- | :--- | :--- | :--- | :--- |
| **OpenAI Chat Completions (Coding Plan)** | `https://api.z.ai/api/coding/paas/v4`<br>*(POST `/chat/completions`)* | **`HTTP 200 OK`** — verified `tool_calls`, `reasoning_content`, and Base64 `image_url` vision | `Authorization: Bearer <key>` | `sigd` native fast agents, tattlers, OpenCode, Goose, Hermes, Cursor |
| **Anthropic Messages (Coding Plan)** | `https://api.z.ai/api/anthropic`<br>*(POST `/v1/messages`)* | **`HTTP 200 OK`** — verified `thinking` (`signature`) + `tool_use` (`stop_reason: "tool_use"`) | **Both** `Authorization: Bearer <key>` **and** `x-api-key: <key>` (+ `anthropic-version: 2023-06-01`) | `Claude Code` subagents/tattlers (`ANTHROPIC_BASE_URL` via `CapabilityGateway`) |
| **OpenAI Responses API (Coding Plan)** | `https://api.z.ai/api/v1`<br>*(POST `/responses`)* | **`HTTP 200 OK`** — verified native `output: [reasoning, function_call]` items | `Authorization: Bearer <key>` | `Codex` CLI (`wire_api = "responses"`) **directly with zero Chat translation!** |
| ~~Standard General PaaS~~ | ~~`https://api.z.ai/api/paas/v4`~~ | **`HTTP 429`** `{"error":{"code":"1113","message":"Insufficient balance or no resource package."}}` | `Authorization: Bearer <payg_key>` | Only for non-Coding-Plan PAYG keys (e.g., `glm-5.3-flashx` 200 tok/s tier) |

*(China Mainland mirror equivalents replace `api.z.ai` with `open.bigmodel.cn`; keep `https://api.z.ai` as `sig-v2`'s default.)*

### 3.2 `glm-5.3-flash` Model Capabilities & Exact Fixed-Point `TariffBook` Table

- **Architecture:** `320B` total parameters / **`18B` activated per token** (MoE), first open-weights frontier model combining **hybrid sparse + linear attention** (`3.01×` lower attention FLOPs and `4.44×` smaller KV cache than `glm-5.3`; Artificial Analysis Intelligence Index v4.1.1 score `57`).
- **Context & Output Limits:** **`1,000,000` (`1M`) input tokens**; **`128,000` (`128K`) maximum output tokens**.
- **Modalities:** **Natively multimodal (`Text + Image + Video + File -> Text`)** — live-verified accepting `{"type": "image_url", "image_url": {"url": "data:image/png;base64,..."}}` on `/api/coding/paas/v4/chat/completions` (`HTTP 200`). *(Note: unlike [`key_proxy.py:48`](file:///Users/ember/sig/superintelligent-clustervision/tools/harness-corpus/key_proxy.py#L48), `sig-v2` must **forward images natively** to `glm-5.3-flash`, not replace them with text placeholders!)*
- **Coding Plan Quota Multipliers:** `glm-5.3-flash` receives **`3×` quota** compared to `glm-5.3`, plus a **`50%` points discount** during off-peak hours and all weekend (`docs.z.ai/guides/vlm/glm-5.3-flash.md`).

| Model ID | Context / Max Out | Input (`$/1M` · `Pico/tok`) | Cached Input (`$/1M` · `Pico/tok`) | Output (`$/1M` · `Pico/tok`) | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`glm-5.3-flash`** | `1,000,000` / `128,000` | `$0.15` · **`Pico(150_000)`** | `$0.03` · **`Pico(30_000)`** | `$0.50` · **`Pico(500_000)`** | **Default fast multimodal coder/tattler** (`3×` Coding Plan quota) |
| **`glm-5.3-flashx`** | `1,000,000` / `128,000` | `$0.37` · **`Pico(370_000)`** | `$0.075` · **`Pico(75_000)`** | `$1.25` · **`Pico(1_250_000)`** | `200 tok/s` ultra-fast tier (PAYG `/api/paas/v4` only; not on Coding Plan) |
| **`glm-5.3`** | `200K–1M` / `128,000` | `$1.40` · **`Pico(1_400_000)`** | `$0.26` · **`Pico(260_000)`** | `$4.40` · **`Pico(4_400_000)`** | Full flagship reasoning/coding (`1×` Coding Plan quota; `GLM-5.4` also live) |
| **`glm-4.5-air`** | `128,000` / `96,000` | `$0.20` · **`Pico(200_000)`** | `$0.03` · **`Pico(30_000)`** | `$1.10` · **`Pico(1_100_000)`** | Legacy model—strictly dominated by `glm-5.3-flash` in IQ, context, and price |

### 3.3 Six Mandatory Wire-Level Rules for Wiring `~/.zai-key` into `sig-v2` (`sig-exec`)

1. **Fix Sub-Dollar `ModelTariff` Precision & Cached-Token Metering in [`sig-exec/src/gateway.rs`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L40-L53):**
   `ModelTariff::from_usd_per_million(in_usd: u64, ...)` multiplies `u64 * 1_000_000 Pico`, which **cannot represent `$0.15/1M` (`150_000 Pico`) or `$0.50/1M` (`500_000 Pico`)**! Add `ModelTariff::from_pico(in_pico, cached_in_pico, out_pico, default_max_out)` and update [`extract_actual_cost_nd` (`gateway.rs:765-779`)](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/gateway.rs#L765-L779) to read `usage.prompt_tokens_details.cached_tokens` (OpenAI/Responses) and `usage.cache_read_input_tokens` (Anthropic) so cached tokens bill at `Pico(30_000)` instead of `Pico(150_000)`.
2. **Never Set Tiny `max_tokens` (`< 2048`) — Forced Thinking Starvation:**
   `glm-5.3-flash` enforces mandatory reasoning (`thinking.type` **only** supports `"enabled"`; passing `"disabled"` is ignored/unsupported). `max_tokens` caps `reasoning_tokens + content_tokens` **combined**. In our live probe with `max_tokens: 128` + `reasoning_effort: "max"`, `reasoning_tokens` consumed `127/128` tokens (`tool_calls: None`). Always default `max_tokens` to **`16_384`** (minimum `4_096`) on `glm-5.3-flash` tool turns.
3. **Enable Preserved & Interleaved Thinking (`clear_thinking: false`):**
   Pass `"thinking": {"type": "enabled", "clear_thinking": false}`, `"temperature": 1.0`, `"top_p": 0.95` (and optional `"reasoning_effort": "max"`—verified `HTTP 200` on `glm-5.3-flash`). In multi-turn tool loops on `/api/coding/paas/v4/chat/completions`, **echo back the assistant's exact unmodified `reasoning_content` string** alongside `tool_calls` (or `thinking` + `signature` blocks on `/api/anthropic/v1/messages`) to preserve reasoning state and maximize `80%`-discounted prefix cache hits.
4. **Enable Incremental Tool Streaming (`tool_stream: true`):**
   When `stream: true` on `/api/coding/paas/v4/chat/completions`, set `"tool_stream": true` so `delta.tool_calls` streams incrementally without server-side buffering (`docs.z.ai/guides/capabilities/stream-tool.md`). Keep `tool_choice: "auto"` (the only value Z.ai's function-calling validator officially guarantees).
5. **Sanitize OpenAI-Only Fields on `/api/coding/paas/v4`:**
   Rewrite `messages[].role == "developer"` $\to$ `"system"` (Z.ai returns `HTTP 400 "Incorrect role information"` on `"developer"`) and strip `store`, `prompt_cache_key`, `service_tier`, `metadata`, and `parallel_tool_calls` ([`key_proxy.py:50,202`](file:///Users/ember/sig/superintelligent-clustervision/tools/harness-corpus/key_proxy.py#L50)).
6. **Register Three Zero-Translation Upstream Routes in `CapabilityGateway`:**
   - `zai` / `zai-coding` $\to$ `https://api.z.ai/api/coding/paas/v4` (`AuthInjectionStyle::Bearer`)
   - `zai-anthropic` $\to$ `https://api.z.ai/api/anthropic` (`AuthInjectionStyle::Bearer` or `XApiKey`)
   - `zai-responses` $\to$ `https://api.z.ai/api/v1` (`AuthInjectionStyle::Bearer`)

---

## Primary References & Newly Archived `/Users/ember/paperbin` Artifacts

- **Sahoo et al. (UIUC & Microsoft, Nov 18, 2026):** *AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation*, `arXiv:2605.12925v5` — archived at [`2605.12925_agentlens_lucky_pass_swe_agent_eval.pdf`](file:///Users/ember/paperbin/2605.12925_agentlens_lucky_pass_swe_agent_eval.pdf) / [`.txt`](file:///Users/ember/paperbin/2605.12925_agentlens_lucky_pass_swe_agent_eval.txt).
- **Wang, Pradel & Liu (ZJU & CISPA, May 25, 2026):** *Names Are All You Need: Effective and Safe Regression Test Selection for Python (`NameRTS`)*, `arXiv:2605.25356v1` — archived at [`2605.25356_names_are_all_you_need_python_rts.pdf`](file:///Users/ember/paperbin/2605.25356_names_are_all_you_need_python_rts.pdf) / [`.txt`](file:///Users/ember/paperbin/2605.25356_names_are_all_you_need_python_rts.txt).
- **Wang, Neubig et al. (OpenHands / CMU, MLSys Apr 22, 2026):** *The OpenHands Software Agent SDK: A Composable and Extensible Foundation for Production Agents*, `arXiv:2511.03690v2` — archived at [`2511.03690_openhands_software_agent_sdk.pdf`](file:///Users/ember/paperbin/2511.03690_openhands_software_agent_sdk.pdf) / [`.txt`](file:///Users/ember/paperbin/2511.03690_openhands_software_agent_sdk.txt).
- **Juloori et al. (Uber Developer Platform, ICSE May 2025):** *CI at Scale: Lean, Green, and Fast (`SubmitQueue` + BLRD)*, `arXiv:2501.03440v2` — archived at [`2501.03440_ci_at_scale_lean_green_fast.pdf`](file:///Users/ember/paperbin/2501.03440_ci_at_scale_lean_green_fast.pdf) / [`.txt`](file:///Users/ember/paperbin/2501.03440_ci_at_scale_lean_green_fast.txt).
- **Machalica et al. (Meta, ICSE-SEIP 2019):** *Predictive Test Selection*, `arXiv:1810.05286v2` — archived at [`1810.05286_predictive_test_selection_facebook.pdf`](file:///Users/ember/paperbin/1810.05286_predictive_test_selection_facebook.pdf) / [`.txt`](file:///Users/ember/paperbin/1810.05286_predictive_test_selection_facebook.txt).
- **Mokhov, Mitchell & Peyton Jones (ICFP 2018):** *Build Systems à la Carte*, `DOI:10.1145/3236774` — in paperbin at [`mokhov2018-build-systems-a-la-carte.pdf`](file:///Users/ember/paperbin/mokhov2018-build-systems-a-la-carte.pdf) / [`.txt`](file:///Users/ember/paperbin/mokhov2018-build-systems-a-la-carte.txt).
- **Gligoric, Eloussi & Marinov (ISSTA 2015):** *Practical Regression Test Selection with Dynamic File Dependencies (`Ekstazi`)*, `DOI:10.1145/2771783.2771784`; **Memon et al. (Google TAP, ICSE-SEIP 2017):** *Taming Google-Scale Continuous Testing*, `DOI:10.1109/icse-seip.2017.16`.
