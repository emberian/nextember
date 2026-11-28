# SIG v2 — Verified Architecture, Full Website Rescue & Multiplayer Software Loom

> [!IMPORTANT]
> **Live & Verified on [`Superintelligent-Group/sig-v2`](https://github.com/Superintelligent-Group/sig-v2) (`origin/main`) and `C:\Github\sig-v2`:**
> Built from a `#![forbid(unsafe_code)]` Rust + SolidJS `1.9.20` clean slate and lapped across **four frontier model families (`Gemini 4 Carbon`, `Gemini 4 Neon`, `GPT-6.2-Astra`, `Claude Fable 5.2` & `Claude Opus 5.5`)** across Mac, Windows (`192.168.x.x`), and the Linux mesh (`desk-2070` & `laptop-lite`):
> - **Rust Workspace (`8` crates):** **`159 / 159` unit, `#tooth`, live PostgreSQL 17.11 DDL, and live `sigd`/`sig` binary E2E tests green** under `RUSTFLAGS="-D warnings"`, plus **`cargo check --workspace --tests -D warnings` clean on macOS (`aarch64-apple-darwin`), Linux (`aarch64-unknown-linux-gnu` + `x86_64` WSL2 `11/11` `bwrap`+`cgroup v2` teeth), and Windows (`x86_64-pc-windows-msvc` `14/14` `JobObject`+`ConPTY`+junction teeth)**.
> - **Web + SDK (`@superintelligent/sdk` + `@superintelligent/sig-web`):** **`50 / 50` Vitest unit tests (`32` SDK + `18` Web)** and **`14 / 14` Chromium Playwright + `@axe-core/playwright` WCAG 2.2 AA E2E suites green** against real `sigd --dev` (**`75` unique internal routes BFS-crawled with `0` HTTP `>=400`, `0` redirect loops, `0` `NotFoundPage` hits, and `0` `axe-core` violations** across Dark Obsidian `#03040a` & Archival Paper `#f7f4ee`; **`p99 = 1.82 ms`** across `4,950` streaming events; **`1.35 s`** production Vite build; **`20.73 KB` gzip** initial entry).

---

## 1. Unified Architecture: One Binary Serving `superintelligent.group`, Workspace HQ & Native Harnesses

```mermaid
flowchart LR
  subgraph Surfaces["Symmetric Entry Doors (Zero Forced Workflow)"]
    PUB["Public Site & Literary Canon\n28+ Routes · 10 Tufte Essays · 5 Blog Posts\nMinionWorld Physics · ScalingCalculator"]
    HQ["Workspace HQ & Software Loom (/w/:ws)\nCommon Ground · Live Tree/Diff/<15ms Blame\n50+-Lane ARIA treegrid · Conflict & Gate Studio"]
    CLI["crates/sig-cli (`sig`)\ninit · join · wrap --worktree · watch · handoff\nblame · calibrate-gate · merge-train · export"]
    MCP["`sig mcp` (7 Tools) + `<5ms` `sig hook`\nClaude Code · Codex · AGY · Cursor · Zed"]
    GIT["Smart-Git HTTP v2 (`/git/:ws/:repo.git/*`)\nPre-Receive Ref & Supply-Chain Path Jail"]
  end

  subgraph Core["crates/sigd (Single Rust Binary: SQLite STRICT WAL <-> PostgreSQL 17)"]
    PROTO["crates/sig-proto\nPico(i128) & NanoUsd(i64) · FactId<R>\nCross-Language BLAKE3 Golden Vectors"]
    STORE["crates/sig-store\n14 STRICT Tables · Post-Commit Tantivy/Roaring\nCommon Ground Ratification & Dissent Gate"]
    LEDGER["crates/sig-ledger\nDoubleEntryLedger · unknown_liability\nO(N*M) ClaimTable · 2-Party ReleaseGate"]
    STREAM["crates/sig-stream\n127B Split-Secret EchoScrubber\nzeekstd Seekable .zst + HTTP Range"]
    VCS["crates/sig-vcs\ngix <1ms Tree/Blob · MergeTrain + Bisection\nWorktree-Free 3-Way conflict_algebra"]
    EXEC["crates/sig-exec\nMacSeatbelt · LinuxBwrap+cgroup v2 · WinJobConPty\nSealed observed_footprint() · reflective_gate"]
    CV["crates/sig-cv\nClaude/Codex/AGY Streaming Parser + Fold Dedupe\n<=2KB distill · <1ms Warm Line Blame"]
  end

  PUB & HQ & CLI & MCP & GIT <--> Core
  Core --> PROTO & STORE & LEDGER & STREAM & VCS & EXEC & CV
```

---

## 2. Five Physical & Epistemic Laws Enforced by Code (Zero Theater)

1. **Explicit Separation of Attachment & Execution Authorities ([crates/sig-proto/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs)):**
   - `AttachMode` (`PassiveWatch | NativeMcp | LocalWrap | ManagedSandbox`), `OriginTrust` (`PeerAttested | VerifiedSandbox`), `RepoCustodyMode` (`ReferenceOnly | HostedBare | GithubMirror`), and `CheckpointKind` (`SharedCheckoutBestEffort | IsolatedWorktreeExact`) never advertise controls the OS boundary cannot physically enforce.
   - `SandboxOutput::observed_footprint()` in [crates/sig-exec/src/sandbox.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/sandbox.rs) is crate-sealed: only network-isolated (`--unshare-net`) `LinuxBwrapDriver` runs with drained `cgroup v2` and `memory.peak` can mint `ObservedPayload::SandboxFootprint`. [VerificationReceiptCard.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/VerificationReceiptCard.tsx) renders explicit `UNVERIFIED` badges whenever `Observed` receipts are absent.
2. **Common Ground (`COORD-01`, Habermas Machine) Co-Steering ([crates/sig-store/src/store.rs](file:///Users/ember/sig/sig-v2/crates/sig-store/src/store.rs), [ThreadsSpecsSurface.tsx](file:///Users/ember/sig/sig-v2/apps/web/src/components/ThreadsSpecsSurface.tsx)):**
   - `RatifyPlan` requires an authenticated `PrincipalKind::Human` with **`approver_id != proposer_id`** (`TwoPartyViolation`) bound to exact `(head_rev, body_blake3, base_oid)`; editing a ratified spec automatically resets status to `Draft`.
   - Durable BLAKE3-verified `DecidedPayload::Dissent` (`FactId<Decided>::compute` matched bit-for-bit by pure-TS [blake3.ts](file:///Users/ember/sig/sig-v2/packages/sdk/src/blake3.ts)) blocks **both** Plan Ratification and Merge Approval/Landing until `ResolveDissent` records a human resolution note.
   - `BindRunPlanCheckpoint` enforces all 4 worker uptake negative witnesses (refusing wrong `base_oid`, mismatched `observed_plan_blake3`, unratified/superseded `plan_rev`, and missing/expired task leases).
3. **Trusted Computing Base, Push Jail & Reflective Gate Calibration ([docs/TRUST-AND-VERIFICATION-BRIEF.md](file:///Users/ember/sig/sig-v2/docs/TRUST-AND-VERIFICATION-BRIEF.md)):**
   - Pre-receive `verify_push_jail` ([jail.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs)) blocks pushes to `main`, submodule gitlinks, and touches to `.github/**`, `CODEOWNERS`, `.gitattributes`, or `.husky/**` across all intermediate commits; `test_def_blake3` catches undeclared test-suite edits.
   - `MergeTrain` ([merge_train.rs](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs)) always verifies the **composed merge result** $M = \text{main} \oplus C_1 \oplus \dots \oplus C_k$ before CAS-advancing `main`, rescuing `second_look` riders and detecting `MergeState::InteractionFailed`.
   - `GateCalibrator` ([reflective_gate.rs](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/reflective_gate.rs)) runs candidate gates inside a read-only zero-net sandbox against both `gold` (`exit 0`) and `sabotage` mutants (`exit != 0`), rejecting vacuous checks.
4. **Full `superintelligent.group` Continuity + 120fps WCAG 2.2 AA+ Craft ([site-home/](file:///Users/ember/sig/sig-v2/apps/web/src/site-home/index.tsx), [site-research/](file:///Users/ember/sig/sig-v2/apps/web/src/site-research/index.tsx)):**
   - Rescues 100% of SIG's public routes, self-hosted `@fontsource` typography (`Space Grotesk`, `Crimson Pro`, `EB Garamond` `U+03A3` `Σ`, `Manrope`, `Fira Code`, `IBM Plex Mono`), `MinionWorld` 2D physics, `ScalingCalculator`, Manifesto, all **10 verbatim essays (`22,812` words)** in a Tufte margin-note `<EssayReader />`, and all **5 verbatim blog posts (`25,417` words)** — lazy code-split so Workspace HQ loads in **`20.73 KB` gzip**.

---

## 3. One-Command Local Launch & Verification

```zsh
# Run full unit, PostgreSQL 17 DDL, Rust E2E, and 14-suite Playwright + axe-core verification
cd /Users/ember/sig/sig-v2
pnpm --dir packages/sdk build && pnpm test:unit && pnpm --dir apps/web build
RUSTFLAGS="-D warnings" cargo test --workspace

# Launch unified server (Public Site at / + Live Workspace HQ at /w/ws_aurora)
cargo run -p sigd -- --dev --listen 127.0.0.1:4242 --data-dir .sig-dev --web-dist apps/web/dist
```
