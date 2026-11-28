# SIG v2 (`Superintelligent Group`) — Architecture & Invariants

## 1. Purpose
`sig-v2` unifies two workflows on one linearizable, zero-bloat substrate:
1. **Workspace HQ ("Everything-Store" Home Base):** Durable, `<5ms`-searchable Projects/Repos, Channels/Threads, Handoffs, Living Specs/Docs, Tasks, Runs, Artifacts, Subdomain-Isolated Live App Previews, Budgets/Ledger, and Cryptographically Ranked Merge Receipts (`Attested < Observed < Decided`).
2. **Fluid Local & Multi-Machine Co-Steering:** First-class integration with native `Claude Code`, `Codex`, `Antigravity (agy)`, `Cursor`, and `Zed` via `sig mcp` (7 sharp tools, `<= 2 KB` bounded outputs), `<3ms` native lifecycle hooks, `sig wrap --worktree` PTY supervision, and isolated `bwrap`/Firecracker sandboxes.

## 2. Acyclic Package & Crate Layout
- `crates/sig-proto`: Leaf domain types, `Pico(i128)` & `NanoUsd(i64)` fixed-point money, phantom-typed `FactId<Attested | Observed | Decided>`, `AttachMode` (`PassiveWatch | NativeMcp | LocalWrap | ManagedSandbox`), `WorkspaceCommand -> WorkspaceEvent(seq)` algebra, and 42-byte binary stream framing.
- `crates/sig-ledger`: Double-entry conservation & hierarchical shard-leased budget ledger, worst-case pre-dispatch holds, `unknown_liability` timeout accounting, monotonic fencing `ClaimTable`, and idempotent two-party `ReleaseGate` (`approver != requester`).
- `crates/sig-stream`: Stateful cross-chunk `EchoScrubber` (`127`-byte split-secret boundary holdback + JSON/URL escape variants), `zeekstd` Zstd-Seekable (`128 KiB` frames) log packs, `O(log F)` HTTP `Range` viewport reader, and live ring-buffer fanout.
- `crates/sig-vcs`: Pure-Rust `gix` + `imara-diff` + bare-Git engine: Two-Contract Checkpoints (`SharedCheckoutBestEffort` lock-free snapshot vs `IsolatedWorktreeExact` + macOS APFS `clonefile`), supply-chain ref/path jail (`^refs/heads/sig/*`; blocks `.github/**`, `CODEOWNERS`, `.gitmodules`, `.gitattributes`, `.husky/**`), speculative batch merge train (`test_def_blake3` guard + binary bisection + `interaction_failed`), and `tree-sitter` symbol footprint extraction.
- `crates/sig-store`: 14-table `STRICT` SQLite WAL (solo/LAN `<2ms` cold boot) & PostgreSQL-isomorphic authority, `(ws_id, actor_id, op_id)` idempotent command processor, polymorphic `entity_links` graph, `Tantivy` BMW + `Roaring` trigram `<5ms` search, and `sig export` <-> `sig import` lossless portability.
- `crates/sig-exec`: Cross-platform runner & preview bridge (macOS `portable-pty` + `kqueue` + Seatbelt loopback MAC; Linux `bwrap --unshare-net` + `cgroup v2`; loopback `keygate` proxy; RFC 6761 `<run>--<port>.preview.localhost` HTTP/WS reverse proxy).
- `crates/sigd`: Single-binary HTTP/2 + Multiplexed WebSocket + Smart-Git + Live-Preview + Static SPA Workspace server.
- `crates/sig-cli`: `<20ms` `sig` CLI + `sig mcp` stdio server (`init`, `join`, `handoff`, `thread`, `search`, `wrap`, `mcp`, `export`, `import`).
- `packages/sdk`: `@superintelligent/sdk` TypeScript client, normalized $O(C \log W)$ reactive store, and `SharedArrayBuffer` / Worker frame protocol.
- `apps/web`: SolidJS `1.9.20` + `@ark-ui/solid` + `@pierre/*` Workspace HQ & Software Loom (`<165 KB` Brotli, `<2.0 ms/frame` main-thread JS, Figma-style spatially aligned ARIA `role="treegrid"` Mirror DOM over 120fps 2D Canvas swimlanes, `hidden="until-found"` + `content-visibility: auto`, `4s` `LiveRegionCoalescer`, WCAG 2.2 AA+ / `0` `axe-core` violations).
