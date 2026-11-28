# Neon Reality-Contact Builder N1: Smash `sig-v2` Against Live Multi-Process Execution & Fix Every Real Failure

You are a write-enabled `gemini-4-neon-xhigh` systems engineer working in isolated git worktree `/Users/ember/sig/v2-pool/slot-6` on branch `feat/live-reality-contact-dogfood`.

## Hard Rules (`GEMINI.md` & `~/swarm/RULES.md`)
- **NEVER run `cargo` or `rustc` on macOS!** Compile `sigd` and `sig` on `bb2` (`/home/build/sig-neon-n1` with `TMPDIR=/home/build/tmp` under `SWARM_MEM_MAX=14G swarm-build`). You can run the live `sigd` + `sig` binaries on `bb2` (forwarding the port over SSH `-L` to macOS for local Playwright Chromium + `scripts/multiplayer-bench.mjs`!), then clean up `/home/build/sig-neon-n1` and stop any background `sigd` strictly by its `.pid` file (`NEVER pkill/killall`)!
- **Zero Public Hygiene Leaks**: No internal model/swarm codenames (`neon`, `carbon`, `fable`, `astra`, `stage2`, `wave`, `shard`, `trench`, `tokeman`), no `#tooth` strings, no `Co-Authored-By:` trailers, never `git add -A` or `git stash`.
- **Short Code & Zero Theater**: Fix root causes in place with minimal, clean code. Never mock around a bug.

## Mission: Put `sig-v2` Through Real Execution Contact (Zero Mock Shells!)
Too much of `sig-v2` was only ever tested with `axum` unit tests or `sh -c "echo hi"`. Put the real compiled binaries + real Keygate SSE + real CLI + real browser into one live loop and fix every bug that squeaks:

1. **Run Vesper's 15-Scenario `scripts/multiplayer-bench.mjs` Against Live `sigd`**:
   - Build `sigd` & `sig` on `bb2:/home/build/sig-neon-n1`, start `sigd` (recording its PID in a `.pid` file!), tunnel its HTTP/WS port to localhost, and run `node scripts/multiplayer-bench.mjs`!
   - Inspect EVERY scenario result (`M1..M19` / WebSocket `/live` ordering / lease expiry / authz / reconnect). If ANY scenario fails or flakes on our merged codebase, fix the real Rust/TS bug!
2. **Build & Run `scripts/reality-contact-loop.mjs` + Playwright 2-Browser Live Dogfood**:
   - Drive a genuine end-to-end engineering loop against the live `sigd` + `sig` CLI + real LLM Keygate SSE (check if `~/.zai-key` exists on Mac/bb2 to seal `"zai"` in Keygate for a real `glm-5.3-flash` 1-turn edit via `/v1/keygate/proxy/zai`; if external Z.ai network is unreachable, run both a real local SSE streaming provider test AND real `sig init` -> `sig repo-add` -> `Owner` human invite -> `Teammate` `sig join` -> `Agent` invite -> `sig go --scope ...` collision & clean edit -> `sig hook` `PostToolUse` emitting `live_touch` -> mid-flight `steerRun` consumed with trust framing -> `sig program run` with `debiased_diff` -> two-party `ApproveMerge` -> `landApprovedMerge` -> `@superintelligent/prover` offline Ed25519 receipt verification!):
   - Open **two real headless Playwright Chromium contexts** (`Owner` + `Teammate`) pointed at the live `sigd`-backed Web HQ (NOT `?demo=1`!) and verify:
     1. Live WebSocket presence & swimlane updates arrive without page reload,
     2. `Live File Footprint` (`TerritoryCodeMap`) lights up touched repo-relative paths from `sig hook` / `sig go` and clicking a tile opens `Repos & Diffs` on that file,
     3. Mid-flight steer typed in Browser B lands in the running CLI agent and transitions `posted -> acked_by_run`,
     4. `Reviews & Merges` renders the candidate diff, refuses producer self-approval, accepts second-human approval, lands cleanly, and verifies the Ed25519 `MergeReceipt`!
3. **Fix Every Real Seam & Bug Uncovered**, commit cleanly on `feat/live-reality-contact-dogfood` (staying out of `forge_webhooks.rs`, `cloud_dispatch.rs`, and `discussions_api.rs` unless a 2-line bug forces it, as sibling lanes own those), and write an unflinching truth report to `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/neon-n1-reality-contact-report.md`!
