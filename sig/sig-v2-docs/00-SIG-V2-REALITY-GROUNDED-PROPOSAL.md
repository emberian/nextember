# SIG v2 Reality-Grounded Blueprint: The Workspace HQ & Multiplayer Software Loom

> [!IMPORTANT]
> **Grounded in Reality & Actively Building in [/Users/ember/sig/sig-v2](file:///Users/ember/sig/sig-v2):**
> All four post-compaction grounding & `gpt-6.2-astra` critique lanes are complete alongside our 9 primary excavation dossiers (`scratch/rewrite-study/01..09`):
> - [01-browser-perf-and-a11y-sota.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/v2-grounding/01-browser-perf-and-a11y-sota.md) — **SolidJS `1.9.20` (`4.5 KB`, `1.14×` #1 CPU)** + `@ark-ui/solid` + Vanilla `@pierre/{diffs,highlights,words,trees}` WAT lexers + Figma-style spatially aligned ARIA `role="treegrid"` Mirror DOM + `hidden="until-found"` + `4s` `LiveRegionCoalescer` (**WCAG 2.2 AA+**, `0` `axe-core` violations, `<2.0 ms/frame` main-thread JS).
> - [02-codex-astra-reality-and-store-critique.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/v2-grounding/02-codex-astra-reality-and-store-critique.md) ([raw `gpt-6.2-astra`](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/v2-grounding/02-codex-raw.md)) — Separating the 5 conflated authorities of `sig join`, killing OAuth/dirty-tree/bandwidth myths, and unifying **fluid local/peer workflows** with **Alif's commercial "Everything-Store" Workspace HQ**.
> - [03-hx-and-ax-flows.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/v2-grounding/03-hx-and-ax-flows.md) — Second-by-second Human Experience (HX) & Agent Experience (AX): `<3s` `sig handoff`, `Verified Facts` *above* `Agent Summary`, `<50ms` `Why Line Exists` blame with dead-end immunity, and the `~315-token` Turn-0 capsule + `7` sharp `sig mcp` tools.
> - [04-sota-tech-stack-shootout.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/v2-grounding/04-sota-tech-stack-shootout.md) — Zero-ego Rust shootout: `gix` + `imara-diff` + `landd` composition/bisection, `rusqlite` `STRICT` WAL + `Postgres` + `Tantivy`/`Roaring` `<5ms` search, `zeekstd` seekable `.zst` logs, macOS Seatbelt loopback-only MAC + APFS `clonefile(2)` + Linux `bwrap`/`cgroup v2`, and subdomain-isolated live previews.

---

## 1. The Five Reality Corrections (`gpt-6.2-astra` × OS/Crate Audit)

1. **`sig join` Is Not One Magic Authority — Four Explicit Attachment Tiers:**
   A room token grants **Workspace membership**, not stdin control over a user's running terminal, exclusive checkout ownership, or trusted `Observed` execution. [sig-proto/src/lib.rs](file:///Users/ember/sig/sig-v2/crates/sig-proto/src/lib.rs) enforces four explicit tiers across backend, CLI, and UI:
   - **`PassiveWatch` (`sig watch`):** Read-only JSONL tailing (`Attested` by peer; inbox notes only; **never** pretends to inject TTY stdin or attribute shared-checkout dirty files).
   - **`NativeMcp` (`sig mcp` + Hooks):** Zero-restart co-steering inside native `Claude Code` (`PostToolUse` `additionalContext`), `Codex` (hooks + `codex app-server` `turn/steer`), `AGY` (`sig mcp` + ACP), `Cursor`, and `Zed`.
   - **`LocalWrap` (`sig wrap --worktree -- <cmd>`):** Private git worktree (seeded in `<50ms` via APFS `clonefile(2)` on macOS), PTY/process-group lifeline (`kqueue` `NOTE_EXIT` on macOS; `cgroup.kill` on Linux), and optional loopback `keygate` proxy.
   - **`ManagedSandbox` (`sig-runnerd`):** Linux `bwrap` (`--unshare-net`) + `cgroup v2` on enrolled team hosts (`hbox`/`bb2`) and **Firecracker microVMs** (`AF_VSOCK`) in multi-tenant cloud—the **only** tier whose supervisor measurements earn **`Observed`** rank directly.

2. **Two-Contract Git Checkpoints & Honest Custody Modes:**
   - **Shared Checkouts (`sig handoff`):** Never touches `.git/index` or `.git/index.lock` and never silently uploads untracked laptop files; hashes tracked changes + explicitly approved paths via `gix` / temporary `GIT_INDEX_FILE` (`SharedCheckoutBestEffort`).
   - **Owned Runs (`sig wrap --worktree` / `sig-runnerd`):** Exclusive per-run worktree/overlay captured cleanly (`IsolatedWorktreeExact`).
   - **Repo Custody Modes:** Named honestly as `reference_only` (cites commit OIDs only; zero source uploaded), `hosted_bare` (encrypted bare Git on `sigd`; zero GitHub OAuth), and `github_mirror` (single-repo GitHub App jailed to `^refs/heads/sig/*`, hard-blocking `.github/**`, `CODEOWNERS`, `.gitmodules`, `.gitattributes`, `.husky/**`).

3. **Workspace Pooled API Keys (`keygate`) vs. Personal Subscriptions:**
   - Consumer flat-rate OAuth (`Claude Max`, `ChatGPT Pro`, `AGY`) stays **100% personal on the owner's machine** (attached via `sig mcp` + hooks, publishing handoffs/commits to the Workspace—zero ToS violation, zero single-use refresh-token races, zero fake "notional dollars").
   - Pooled team & cloud runs use **Workspace API/BYOK grants via `keygate`**, reserving worst-case `NanoUsd` / `Pico` cost upfront and holding post-request upstream timeouts in `unknown_liability_nd` until reconciled.

4. **Unifying Fluid Peer Workflows WITH the Commercial "Everything-Store" Workspace HQ:**
   Teams don't live inside an ephemeral Perfetto trace viewer—they pay for a **durable, searchable Workspace HQ** answering *What needs my decision? What changed? Where do I pick up the handoff?* across **Repos, Channels/Threads, Living Specs/Docs, Tasks, Runs, Artifacts & Isolated Subdomain Previews (`<run>--<port>.preview.localhost`), Polymorphic `@-mention` Entity Links, Budgets/Ledger, and Merge Receipts**—accessed symmetrically from Web HQ, `<20ms` `sig` CLI, 7-tool `sig mcp`, and Git, with full `sig export` $\leftrightarrow$ `sig import` portability.

5. **120fps Browser Speed WITHOUT Compromising WCAG 2.2 AA+ Accessibility:**
   - **Stack:** **SolidJS `1.9.20`** (`4.5 KB` compressed, $O(1)$ surgical `TextNode` updates, zero VDOM Fiber walk) + **`@ark-ui/solid`** + **Vanilla `@pierre/{diffs,highlights,words,trees}`** (`298×` faster WAT WASM highlighting) + **`@xterm/xterm@6.0.0`** (full `screenReaderMode`, unlike `ghostty-web#187`).
   - **Hybrid Rendering:** Semantic DOM (`content-visibility: auto` + `hidden="until-found"` with `beforematch` for 100% native `Cmd+F` & cross-turn text selection) for Workspace HQ, paired with a **Figma-style Spatially-Aligned ARIA `role="treegrid"` Mirror DOM** over the 2D Canvas Swimlane Loom, a `4s` **`LiveRegionCoalescer`** (zero VoiceOver streaming-token DDoS), **`Verified Facts` rendered above `Agent Summary`**, and WCAG 2.2 AA+ contrast/`forced-colors`/`prefers-reduced-motion` compliance.

---

## 2. Architecture & Active Implementation Cones in `/Users/ember/sig/sig-v2`

```mermaid
flowchart LR
  subgraph Entry["Symmetric Entry Doors (Zero Forced Workflow)"]
    WEB["apps/web (SolidJS 1.9 + Ark UI + Pierre WAT)\nWorkspace HQ + ARIA treegrid Loom (<165KB Brotli)"]
    CLI["crates/sig-cli (`sig`)\ninit · join · handoff · wrap · search · export"]
    MCP["`sig mcp` (7 Tools, ~1.35k Schema Tokens)\nClaude Code · Codex · AGY · Cursor · Zed"]
  end

  subgraph Daemon["crates/sigd (Single Rust Binary: <30ms Solo SQLite WAL <-> Multi-Tenant PG)"]
    STORE["crates/sig-store\n14 STRICT Tables + Idempotent Command/Seq Log\n+ Tantivy BMW & Roaring Trigram (<5ms Search)"]
    LEDGER["crates/sig-ledger\nPico(i128)/NanoUsd(i64) Double-Entry & Shards\n+ Fencing ClaimTable + 2-Party ReleaseGate"]
    STREAM["crates/sig-stream\n127B Split-Secret EchoScrubber\n+ zeekstd Seekable .zst + HTTP Range"]
    VCS["crates/sig-vcs\ngix Lock-Free Checkpoints + Path/Ref Jail\n+ Speculative Merge Train & test_def_blake3"]
    EXEC["crates/sig-exec\nmacOS PTY/Seatbelt/clonefile + Linux bwrap/cgroup\n+ Loopback keygate Proxy + Subdomain Previews"]
  end

  WEB & CLI & MCP <-->|"POST /v1/w/:ws/commands\nGET /events + WS /live"| Daemon
  Daemon --> STORE & LEDGER & STREAM & VCS & EXEC
```
