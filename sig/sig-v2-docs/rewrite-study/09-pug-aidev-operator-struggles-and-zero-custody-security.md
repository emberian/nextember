# Lane 09: Real-Fleet Operator Struggles (`~/pug` + `aidev-share`), Zero-Custody Git/Container Architecture, and `654`-Issue Stop-Ship Audit

**Scope:** Clean-slate UNIX, Linux container, Git-transport, and security architecture for `Superintelligent Group` (`SIG v2`).
**Primary Sources Audited (100% Read-Only):**
- `/Users/ember/pug/history/{steers,eclo-cv,agentsdk}` (`3,181` deduplicated sessions / `11.69 GiB`) & `/Users/ember/pug/aidev-share-2026-11-23/*.md`
- `/Users/ember/pug/{xray,fleet-gen3,builders-dev,buildr,buildr-private-beta,homelab}` & `/Users/ember/dev/mission-control/{FOR-DAVID.md,MC-GROUND-TRUTH-DIAGNOSIS.md}`
- `/Users/ember/aidev-release` (`3,446` root + `21,062` subagent transcripts, `39.2 GB`), `/Users/ember/dev/{wesvet,tokeman,claudesplosion,keygate,landd,cv,obebuilder}`, & `/Users/ember/swarm/{MACHINES.md,RULES.md}`
- `/Users/ember/sig/superintelligent.group` & all **`654` Linear issues (`SUP-3445..4098`)** + **`17` `SCP-OCLOGC` issues (`SUP-4106..4122`)** classified programmatically via [09-triage-654-linear.py](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/rewrite-study/09-triage-654-linear.py).

---

## Executive Summary

1. **Why CLI Scripts + `cv` + `tmux`/`herdr` Still Leave Operators Bleeding at 20–300+ Lanes:** Across `{ember}` and `{david}`'s production multi-agent runs (`fleet-gen3`, `xray`, `buildr-private-beta`, `mission-control`, `minidregg` 315 lanes, `claudesplosion` 67 lanes, `fn` 156 successions), twelve recurring UNIX/systems failure modes burned operator hours and API budgets: cross-host pool/worktree drift, cgroup/OOM/futex storms, post-`SIGKILL` orphan CLI spend, 24%-token status-polling blindness, compaction/telephone amnesia (`0.5/24` prose recall), red-page storms, weak-model latent poisoning + `+19k LOC / 0 callers` leaf islands, serial merge-queue stampedes, filesystem secret reads bypassing env-var scrubbers (`2bd1938c`), OAuth refresh races (`tokeman`), global kill-switch trips, and mock-green `readFileSync` source-grep illusions.
2. **Zero-Custody Git & Linux Container Architecture (`{alif}`'s Instant Demo + `{ember}`'s Supply-Chain Mandate):** SIG v1 requests blanket `repo, read:user, read:org` GitHub OAuth ([github-oauth/index.ts:92](file:///Users/ember/sig/superintelligent.group/supabase/functions/github-oauth/index.ts#L92)), stores plaintext `access_token`s in SQL ([github-oauth/index.ts:247](file:///Users/ember/sig/superintelligent.group/supabase/functions/github-oauth/index.ts#L247)), injects `GITHUB_APP_PRIVATE_KEY` + 6 master LLM keys into shared Deno isolates ([main/index.ts:47](file:///Users/ember/sig/superintelligent.group/supabase/functions/main/index.ts#L47)), and writes `SIG_GIT_TOKEN` + `~/.codex/auth.json` inside worker sandboxes ([e2b-sandbox.mjs:413-538](file:///Users/ember/sig/superintelligent.group/packages/cli/lib/e2b-sandbox.mjs#L413-L538)). SIG v2 replaces this supply-chain honeypot with **three zero-custody tiers**:
   - **Tier 0 (Zero-Auth Preset Demo):** Self-hosted bare Git on `sigd` NVMe (`<25 ms` `alternates` clone) + `kgm_` workspace-scoped SDK token + 60fps byte-offset swarm-log WebSocket stream. Zero GitHub login or OAuth scopes requested.
   - **Tier 1 (Zero-Custody BYO Private Repo):** Developer pushes via `sig push` (`git push` over `kgm_` smart-HTTP) into SIG's isolated bare repo; Linux containers run with `CLONE_NEWNET` (**zero internet, zero GitHub credentials**), pass `landd` speculative batch + `bwrap` `#tooth` checks, and the developer runs `sig pull` to inspect and push to GitHub locally with their own YubiKey/1Password SSH key.
   - **Tier 2 (Opt-In Narrowed Forge Bridge):** Host-side `keygate` (`POST /git/land`, separate OS UID) holds the single-repo GitHub App key, inspects `git diff-tree` on the host *before* minting a 60-second single-repo token, and hard-blocks pushes outside `refs/heads/sig/*` plus any diff touching `.github/**`, CI configs, `CODEOWNERS`, `.gitmodules`, `.gitattributes`, or `refs/tags/*`.
3. **Complete Triage of All `654` Linear Issues (`SUP-3445..4098`):** Deterministic classification ([09-triage-654-linear.py](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/rewrite-study/09-triage-654-linear.py)) partitions `SUP-3445..4098` into **`113` Bucket (A) Hard Stop-Ships** that survive a rewrite unless engineered out, **`433` Bucket (B) V1 Slop Issues** (`66.2%`) that evaporate on deleting `scripts/` + `85` Edge Functions + `Supabase Realtime` + mock UIs, and **`108` Bucket (C) $O(C \log C)$ Laws** (+ **`17` `SUP-4106..4122` `OCLOGC` issues**) required for 50-container 60fps streaming.

---

## Deliverable 1: What `{ember}` & `{david}` Actually Struggled With Running 20–315+ Lanes (And What SIG Must Nail)

Even with `cv v0.20`, custom Rust/Python fleet CLIs (`fleetd`, `fab`, `buildr`, `cxo`), dedicated Linux iron (`hbox`, `bb2`, `forge`, `persvati`, `snoopy`, `odie`), and frontier harnesses, twelve concrete UNIX/systems failure modes repeatedly bottlenecked real multi-agent execution.

### 1.1 The 12 Hardest Real-World Fleet Failure Modes

1. **Cross-Machine Pool, Worktree & Build-Cache Drift + Dropped-Commit Landings:**
   - Across `hbox` (`/home/hbox/pool`), `bb2` (`/srv/pool`), and `forge` (`/srv/lanes`) ([MACHINES.md:24-71](file:///Users/ember/swarm/MACHINES.md#L24-L71), [RULES.md:7-8](file:///Users/ember/swarm/RULES.md#L7-L8)), multi-host campaigns hit stale base checkouts (`bb2`'s `~/obend/repo` stranded on an 8-day-old branch `8c3aba8`), `cp -al` hardlink corruption when two Lean `.lake` trees mutated shared `.olean` inodes in place, and orphan `builder-main` daemons surviving directory cleanup after `builder.pid` was unlinked. In `~/pug/simbi`, `rsync` deploys created `BOX-ONLY` state absent from git while `git add .` nearly committed 70 private keys.
   - In `{david}`'s `mission-control` ([MC-GROUND-TRUTH-DIAGNOSIS.md:109-235](file:///Users/ember/dev/mission-control/MC-GROUND-TRUTH-DIAGNOSIS.md#L109-L235)), isolated worktrees + `--ff-only` left **31 stranded `land-*` branches**, while `src/git_correlate.rs:33` checked `git cherry <upstream> <sha> <sha>~1` (**tip commit only**)—marking a 2-commit branch `LANDED` when an agent cherry-picked a `.gitignore` tip commit and dropped the parent feature commit!
2. **Cgroup Starvation, 123 GB OOM Reboots, 128-Core `futex` Storms & Pattern-Kill Disasters:**
   - **`hbox` Hard Reboot (`2026-07-15`):** Lean C-codegen under `taskset` capped CPU cores without RSS limits, swap-thrashing a 123 GB server until physical power-cycle.
   - **Control-Plane `SCHED_IDLE` Starvation (`8f90d35b4f`):** Putting `fleet.slice` at `CPUWeight=idle` starved the hook server to `0.2%` CPU (`16–22s` p99 hook latency) during worker builds.
   - **Nanny-Guard Friendly Fire (`2026-11-23 06:25Z`):** `hubcost.py` leaked `14,900` `<state>/hub-cost/<tool_use_id>` files (`6.6s` per `2s` watchdog sweep) and `SIGTERM`ed `cv index` at `304s` (`1.01` cores, exit `143`; `O11`: *"this hub is a nightmare of boobietraps"*). Meanwhile `emberian/cv#42` showed `available_parallelism()` on 128 cores spending **`95.8%` (`8,887s` sys CPU, `479s` wall vs `5.6s` on 14 cores)** in `820k` `futex` syscalls.
   - **Pattern-Kill Collateral (`2026-10-10`):** A subagent ran `pkill -f "cat" -u ember`, matching `/Appli**cat**ions` and killing 44 macOS apps and sibling agents ([RULES.md:12-24](file:///Users/ember/swarm/RULES.md#L12-L24)).
3. **Post-`SIGKILL` Orphan Harness Spend & Cancel/Continuation Races (`xray` `0cc1dc09` `eclo-7`, `D81c`):**
   - `SIGKILL`ing a Python supervisor mid-tool-call left child `claude` alive for **`6.69s`**, synthesizing an interrupted tool result and firing **3 unapproved frontier API requests**.
   - `await ClaudeSDKClient.disconnect()` closed stdin and waited **`5s` before `SIGTERM`**, continuing to bill tool follow-ups; setting `CLAUDE_CODE_MAX_OUTPUT_TOKENS` triggered **3 silent, hookless auto-continuations** when hit; cancelling `client.query()` mid-write raised `CancelledError` identically at `0` or `300,024` bytes. Only `sdkport/owner.py` (`1,114` LOC, `0` `await`s, `259` `(State, Event)` pairs) + `sdkport/env.py` (`prctl(PR_SET_PDEATHSIG, SIGKILL)` + post-`prctl` `getppid()` check + `held/<sid>` `flock`) drove post-kill API calls to **`0/16` in `5–42 ms`**.
4. **Live Visual Blindness Across 40+ Lanes vs. 24%-Token Polling Burn:**
   - In `fn-drain-freeze`, `cv` proved the coordinator burned **24% of 9.0B tokens** polling lanes in foreground, plus `1,339` deputy messages that were two-thirds status chatter.
   - In `{david}`'s `buildr-private-beta` ([AGENTS.md:280-308](file:///Users/ember/pug/buildr-private-beta/AGENTS.md#L280-L308)), `herdr` TUI panes hit `pane-focus-race-during-send-text-Enter` (clicking mid-send swallowed `Enter`, leaving prompts unsent), spinner-hidden model names, and `spaces restore` typing shell commands into live REPLs.
   - In `~/pug/history/agentsdk`, 1 broken `subagents/agent-*.jsonl` symlink (`emberian/cv#41`) aborted `cv index --subagents` with pathless `os error 2` for **5 days (`11-18..23`)**, hiding `1,651` subagent runs (`647` vs `2,298`).
5. **Compaction Amnesia, Telephone Loss (`0.5/24`), and Stranded Veterans (`wesvet`):**
   - `meta-claude-next` (`bde20fd6`, `949 MB`) hit **`342` compactions**. Blind 24-question recall benchmarks proved coordinator prose handoffs retain **`0.5/24`**, `cv distill` retains **`21.5/24`**, and raw transcript retains **`24/24`**.
   - Across `156` `fn` seat successions (`wesvet`), `67.3%` were artificial prompt-rule parks at 350K tokens; prose briefs carried `6.0%` of needed identifiers vs **`95.5–98.6%`** via deterministic stale-read/build collapse (`sharpen.py`); raw `agentId` addressing caused **`107` post-park messages**, **`22.3M` dead-wake tokens**, and **2 ghost resumes (`A16`, `O3`)** editing the same worktree as their successors!
   - Missing `.meta.json` carry (`08b3b67b`) silently upgraded `11/11` helpers onto `claude-fable-5-2` with `0` cache reads (**`66M` tokens wasted**); `--tools ""` on read-only `ask()` (`62c800c1`) wiped a `420k` cache (**`$6.74` in 1 call**); and `surgery.py` (`01a1e906`) omitted `usage.iterations[-1]`, re-triggering autocompact on `/resume` until `sessionfold.py` + `cv prune --revive` + same-pane `autofold.py` (`"300+300"` band + `PostToolUse` `updatedToolOutput` `13,474 -> 829` tokens) solved multi-day continuity.
6. **Uncoordinated Red-Page Storms, Lying Scoreboards & Human Approval Bottlenecks:**
   - In `xray` ([synthesis-1-red-flow-and-three-pools.md:26-56](file:///Users/ember/pug/xray/review/synthesis-1-red-flow-and-three-pools.md#L26-L56)), **1 failure triggered 5 mechanisms in 70s**: `page_red` interrupted the lead **69s before** culprit attribution; `fire` (`cure-<tip>-<since>`) and `keeper` (`cure-<culprit>-<time>`) used incompatible lock keys; `fire` died `over_budget` pricing `142,733` cached tokens at `1.0x` instead of `0.1x`; and **6 whole-suite REDs opened 0 episodes** because fast 1-module reruns on newer tips overwrote `judged` and dumped red IDs into unread `late_ancestor` (`fab ci trunk` said `"UNKNOWN, 0 red"`).
   - `mission-control` ([FOR-DAVID.md:40-145](file:///Users/ember/dev/mission-control/FOR-DAVID.md#L40-L145)) reported **"97–98% done"** over a hand-edited HTML table excluding unported crates while clearing debts on self-attestation (`comms.rs:1090`: *"IT IS AN ATTESTATION, NOT PROOF"*). Meanwhile overly rigid rules held Ember's own green `keygate` (`7f656a71`) and SIG (`#3385..#3400`, `0/16` merged) PRs waiting on clicks.
7. **Weak-Model Latent-Space Poisoning & `+19k LOC / 0 Callers` Leaf-Island Accretion:**
   - Delegating `Keeper`/`microagent` architecture to `Flash` and feeding Sonnet summaries into Fable (`74ca97d3` `msg#189`) warped frontier reasoning (`S8`). Left overnight, lanes built **8 sidecar packages (`+19k LOC, 0 callers`)**; `fleet-gen3` grew to **`532,295` LOC in 13 days** (`54` `"delete/retire"` commits added `+1,464` net LOC!) yet tied vanilla Claude Code at **`21/25` blinded acceptance for `1.79x` tokens** ([WHY-THE-OLD-RITUALS-BROKE.md](file:///Users/ember/pug/xray/src/docs/WHY-THE-OLD-RITUALS-BROKE.md)).
8. **Test-Suite Stampedes, Idle Compute Imbalance & Moving-Target Merge Queues:**
   - `goodtimes-platform` (`eeb3fbf9`) took **55 min/land** (Vitest startup `18x` test runtime, full suite run twice, stale `"desktop in use"` flag leaving 32-core `snoopy` idle while queueing `odie` 35m). `minidregg` burned `9.5 GB` RSS for `1h52m` on unfiltered `cargo nextest`. `fleet-gen3` hit **`34m` median / `86m` p90** lands chasing advancing `main` (`{david}`: *"Gates rely on staying current with main, that changes constantly"*)—just like SIG's `SCP-5173-BRENT` (`58.9%` red rate, `7,295s` `tip-moved` waste while `sig-desktop-2070` sat at `0%` CPU).
9. **Filesystem Secret Reads Past Env-Var Scrubbers (`2bd1938c` & `12.7 GB` Sidecars):**
   - On `2026-11-23 06:50Z` ([2bd1938c.md:21585-21682](file:///Users/ember/pug/history/steers/sessions/2bd1938c-b406-400e-bc9f-6c928befff45.md#L21585-L21682)), `Flash` read `~/.gitconfig` $\to$ `/home/pug/.git-credentials-contextos` and echoed a personal GitHub PAT + App token verbatim into `.jsonl`, bypassing env-var-only print guards (`79` strings scrubbed). In `aidev-release`, single-field scrubbers missed **`6,118` copies** mirrored across `toolUseResult`, `wireToolInputs`, `progress`, and **`36,856` `tool-results/<id>` sidecars (`12.7 GB`)**.
10. **Subscription Quota Walls, Single-Use OAuth Refresh Races & Cache Cold-Starts (`tokeman`):**
    - `fn` hit **6 usage walls in 41h**. Global `~/.claude/settings.json` account swaps cold-start every live session's prompt cache (`$5–$12`/lane), concurrent OAuth refresh calls permanently burn single-use refresh tokens ([tokeman/DESIGN.md:14-42](file:///Users/ember/dev/tokeman/DESIGN.md#L14-L42)), and `ClaudeSDKClient` `sessionStore` temp dirs (`01a1e921`) lacked refresh creds and died in 4m.
11. **Fleet-Wide Kill-Switch Blast Radius (`0b4bb60c`):**
    - One failed fold on `homelab-claude` tripped a global `autofold` kill-switch across **every seat overnight** until `meta-claude-next` hit `99%` and autocompacted; a stale `"red cap breached"` flag froze `fleet land` after `main` recovered.
12. **Mock-Green / `readFileSync` Source-Grep Simulacra vs. `#tooth`:**
    - `breadstuffs`'s `mutation-canary.sh` patched a post-split file lacking the target symbol (`md5(orig) == md5(mut)`), reporting fake GREEN for 3 days while a broken import silenced the root ratchet for **111 commits**. In SIG (`SUP-3480`), `265` test files (`75,459` LOC) grep source text via `readFileSync`—staying green while `/admin` returned `500` and `/app/swarms/$companyId` returned `null`.

### 1.2 Blunt Bar: What SIG Must Do for Ember to Move a Real 50-Lane Rust/Lean Sprint Onto It Tomorrow

Ember already has `hbox` (`123 GB`), `bb2` (`32c / 122 GB`), `cv`, `tokeman`, `keygate`, `landd`, and `obb-judge`. To win a real **50-lane Rust/Lean sprint**, SIG must nail **eight UNIX/container primitives**:

1. **Zero-Custody `sig push` / `sig pull` in `<2s`:** Push thin Git packs over `kgm_` smart-HTTP into SIG's bare NVMe store, clone 50 CoW container worktrees in `<25 ms` (shared `objects/` + reflink/overlay warm `.lake`/`target` caches), and `sig pull` verified commits back locally to sign/push with a local YubiKey—**zero GitHub OAuth**.
2. **Hard Per-Lane Container + Cgroup v2 + Death-Pact Isolation:** Rootless `bwrap` / Firecracker (`CLONE_NEWNET` loopback-only, `MemoryMax` + `CPUWeight` cgroup v2, `prctl(PR_SET_PDEATHSIG, SIGKILL)` + `held/<sid>` `flock` = **0 orphan processes, 0 post-kill spend**), with host-side exit snapshots to `refs/sig/runs/<run_id>` on every exit/crash.
3. **Warm Multi-Family SDK Host (`Claude` + `Codex` + `AGY`) + Native `cv` Continuity:** Zero-`await` `sdkport/owner` state machine, `PostToolUse` `updatedToolOutput` (`>3 KB` $\to$ `cv cat` pointer), `"PostToolBatch"` error stop, warm `codex app-server` `ThreadPool`, in-place `"300+300"` `eclo` folding (`cv prune --revive`), `cv splice --agent-of` subagent seeding, and `cv adopt --model` on quota floors—**zero auto-compaction, zero `.md` handoffs**.
4. **Out-of-Sandbox `keygate` Mediation + `tokeman` Cache-Pinned Routing:** Containers see only `/run/keygate/agent.sock` (`SO_PEERCRED`) + `kgm_` `MacaroonV1`; raw provider keys and single-use OAuth refresh locks stay in host `keygate` (`0600` vault + `EchoAutomaton` 16-byte response scrubber) with `tokeman` `Normal`/`Sip` hysteresis preserving prompt caches.
5. **Zero-Poll 60fps Glass-Box Swarm Visualizer + `cv blame` Drill-Down:** Multiplexed 16ms WebSocket deltas showing all 50 lanes live (state badge, active cmd, RSS/CPU, `312k/1M` context bar, `$ spent`, file-overlap matrix) + 1-click jump from any diff hunk to the exact `cv` turn range (`msg_idx ± 3`).
6. **Speculative Cone-Cached Merge Train (`landd`) + Binary Bisection:** Lanes run only `<10s` narrow checks locally; `landd` composes `T_i = merge_tree(T_{i-1}, C_i)` in `<10 ms` in RAM (`git merge-tree --write-tree`, dropping conflicts without delaying peers), runs affected dependency cones (`ast-sweep` + `BLAKE3` `ConeReceipt`s) in `bwrap` under `"no redder than base"`, fast-forwards once (`O(1)` runs per batch), and binary-bisects reds back to the authoring veteran lane before paging the human.
7. **Mechanical `#tooth` Negative Controls:** Behavioral/gate PRs attach a 1–5 line `#tooth` mutation plant; `landd`/`obb-judge` requires `PASS` on `T_i` and `FAIL` on `T_i + tooth` in `/tmp`, rejecting `VACUOUS` checks.
8. **Subtractive Convergence & TTL-Bounded Holds:** Wave cards surface **net LOC delta & deleted files**, and every hold/breaker requires `--until <ttl> --because <reason>` (no permanent global kill switches).

---

## Deliverable 2: Zero-Custody Git & Supply-Chain-Proof Repo Architecture

### 2.1 Postmortem of SIG v1's Live GitHub Supply-Chain Honeypot

1. **Blanket `repo` OAuth Scope in Plaintext SQL ([github-oauth/index.ts:92,247](file:///Users/ember/sig/superintelligent.group/supabase/functions/github-oauth/index.ts#L92)):** Requests `['repo', 'read:user', 'read:org']`—granting read/write access to code, `.github/workflows/*` CI secrets, webhooks, deploy keys, and release tags across **every private repo in every org** the user can see—and stores raw `access_token` in `public.integrations` (`SUP-3783`).
2. **Master `GITHUB_APP_PRIVATE_KEY` & 6 LLM Keys in Shared Deno Isolates ([main/index.ts:47](file:///Users/ember/sig/superintelligent.group/supabase/functions/main/index.ts#L47)):** Sits in shared Edge RAM across all tenants, while [github-app-webhook/index.ts:1232](file:///Users/ember/sig/superintelligent.group/supabase/functions/github-app-webhook/index.ts#L1232) (`SUP-3773`) skips `checkSenderPermission` when `sender` is empty (`if (senderLogin)`), failing open!
3. **Tokens Materialized Inside Untrusted Sandboxes ([e2b-sandbox.mjs:413,537](file:///Users/ember/sig/superintelligent.group/packages/cli/lib/e2b-sandbox.mjs#L413)):** Injects `SIG_GIT_TOKEN` into container `envs` and writes `CODEX_AUTH_JSON` to `~/.codex/auth.json` on container disk, exposing tokens to prompt injection, malicious `build.rs`/`postinstall` hooks, or `2bd1938c`-style helper file reads.
4. **Hardcoded Org Lockout (`ALPHA-01` `G01`):** Despite demanding `repo` OAuth, [publication-preflight.mjs:69](file:///Users/ember/sig/superintelligent.group/supabase/functions/subscription-seat/publication-preflight.mjs#L69) hardcode-rejects every non-`Superintelligent-Group` repo anyway!

### 2.2 Shared Linux Container Isolation Contract + Host `keygate` Broker

```mermaid
flowchart LR
    subgraph Sandbox["Untrusted Linux Container / Firecracker VM (Per-Lane UID)"]
        Agent["Agent Harness (Claude / Codex / AGY) + /work"]
        Loop["CLONE_NEWNET: 127.0.0.1 ONLY\n(0 Internet, 0 IMDS 169.254.169.254)"]
        Sock["/run/keygate/agent.sock"]
        Agent --> Sock
    end

    subgraph HostTCB["Trusted Host Supervisor (Separate OS UIDs)"]
        Sup["sig-runner Supervisor\n• prctl(PDEATHSIG, SIGKILL) + cgroup v2\n• Host snapshot -> refs/sig/runs/<run_id>"]
        KG["keygate Broker (UID keygate, 0600 Vault)\n• SO_PEERCRED + kgm_ MacaroonV1\n• AuditEvent::Begin fdatasync\n• EchoAutomaton 16-byte response scrubber"]
        Bare[("Host Bare Git Store\n/srv/sig/git/<ws>/<repo>.git")]
        Landd["landd Merge Train & bwrap Judge\n• git merge-tree (<10ms) + ConeReceipt\n• #tooth + CustodyEnvelope (Ed25519)"]
    end

    Sock ==>|"AF_UNIX / vsock (kgm_)"| KG ==>|"TLS 1.3"| LLM["LLM APIs"]
    Sup --> Bare --> Landd
```

**Five Mandatory Container Invariants:**
1. **`CLONE_NEWNET` Loopback-Only:** Containers boot with **only `lo` (`127.0.0.1`)**. Toolchains resolve from read-only host-mounted CAS caches (`sandbox_ro` in [landd-train/src/runner.rs:89](file:///Users/ember/dev/landd/crates/landd-train/src/runner.rs#L89): `/nix/store`, crates/pnpm mirrors). No raw egress, no RFC1918 peer access, no `169.254.169.254` IMDS.
2. **Zero Secrets in Container RAM or Disk (`keygate` `MacaroonV1`):** Containers receive only `/run/keygate/agent.sock` and an attenuated `kgm_` token ([macaroon.rs:48-71](file:///Users/ember/dev/keygate/crates/keygate-core/src/macaroon.rs#L48-L71): `allowed_uid` checked via `SO_PEERCRED`, `Namespace::Provider`, `Models`, `MaxRequestBytes`, `MaxSpendMicroUsd`, `ExpiresAtUnixS`). Upstream responses pass through `EchoAutomaton` ([echo.rs:42-147](file:///Users/ember/dev/keygate/crates/keygate-core/src/echo.rs#L42-L147)), aborting if any 16-byte secret window (raw or URL/JSON/Go/PHP-escaped) reflects.
3. **Host-Materialized `/work` & Unconditional Exit Snapshot:** The host supervisor mounts `/work` via `overlayfs`/reflink from `/srv/sig/git/<ws>/<repo>.git` with **zero git remotes and zero credentials**, and snapshots `/work` from outside the container into `refs/sig/runs/<run_id>` on every exit/timeout (skipping `.env*`/sockets/oversized blobs).
4. **Cgroup v2 + Instant Epoch Revocation:** Runs under `MemoryMax`, `CPUWeight=idle` (below `sigd.slice`), `pids.max=512`, and `PDEATHSIG`. Cancellation bumps `keygate`'s `AtomicU64` `root_epoch` (`<100 µs` stream kill) and writes `1` to `cgroup.kill`.
5. **Host-Only Signing (`CustodyEnvelope`):** `Ed25519` signing keys stay in host `landd`/`sig-runner` ([custody.rs:143](file:///Users/ember/dev/landd/crates/landd-core/src/custody.rs#L143), mount-checked at [runner.rs:73,172](file:///Users/ember/dev/landd/crates/landd-train/src/runner.rs#L73)).

### 2.3 Three Zero-Custody Repo Tiers

| Property | Tier 0: Preset Demo (`{alif}`'s Instant Flow) | Tier 1: Zero-Custody BYO (`sig push` / `sig pull`) | Tier 2: Narrowed Forge Bridge (`keygate` PR Bot) |
| :--- | :--- | :--- | :--- |
| **GitHub Permissions** | **NONE (`0` scopes, `0` login)** | **NONE (`0` scopes, `0` App install)** | **Single-repo GitHub App ONLY** (`contents:write`, `pull_requests:write`; **NO** `repo` OAuth!) |
| **Canonical Repo Store** | Bare Git on `sigd` NVMe (`alternates` CoW `<25 ms`) | Ephemeral bare Git on `sigd` NVMe (TTL-purged) | Mirror bare Git on `sigd`; outbound gated by host `keygate` |
| **Code Ingress** | Curated seed repos OR `git push` to `ws_<id>` URL | `sig push` (`git push` smart-HTTP v2 / `git bundle` w/ `kgm_`) | Fail-closed webhook or `sig run` $\to$ host `git fetch` (60s token) |
| **Container Creds / Net** | **0 creds, 0 internet** | **0 creds, 0 internet** | **0 creds, 0 internet** (container NEVER sees App token) |
| **Code Egress / Land** | `landd` merges onto internal `ws_<id>` `main` | `sig pull <run_id>` $\to$ local `CustodyEnvelope` check $\to$ user pushes w/ own YubiKey | Host `keygate` runs `diff-tree` ref/path jail $\to$ 60s 1-repo token $\to$ `refs/heads/sig/run-<id>` PR |
| **Compromise Blast Radius** | Disposable demo sandbox only | **Zero GitHub write access**; cannot touch customer `origin` | Cannot touch `main`, `refs/tags/*`, `.github/**`, `CODEOWNERS`, or sibling org repos |

- **Tier 0 (`{alif}`'s Instant Preset Workspace + BYO Harness):**
  - 1-click (or `npx @superintelligent/cli init --demo`) creates `/srv/sig/git/ws_<id>/demo-repo.git` via `objects/info/alternates` (`<10 ms`, zero byte copy) and mints two `kgm_` macaroons: `SIG_API_KEY` (`Rows(["ws_<id>"])`, `MaxSpendMicroUsd(5_000_000)`, `24h` TTL) and a Git smart-HTTP token (`Caveat::GitRef { repo: "ws_<id>/*", reference: "refs/heads/*" }`).
  - Users either click **Run Swarm** in the browser or run their own local harness (`Claude Code` / `Codex` / `@superintelligent/sdk` with `SIG_BASE_URL` + `SIG_API_KEY`), `git clone` / `git push https://git.superintelligent.group/ws_<id>/my-repo.git`, dispatch cloud container subtasks, and watch live OpenSession + `landd` events stream at 60fps—**zero GitHub OAuth**.
- **Tier 1 (Zero-Custody BYO Private Repo — `sig push` / `sig pull`):**
  - `sig push` runs standard `git push` thin-pack transfer (`<1s` incremental) over HTTPS authenticated by `kgm_`. SIG runs N networkless Linux containers + `landd` cone checks + `#tooth` and seals `CustodyEnvelope` onto `refs/sig/verified/<run_id>`.
  - Developer runs `sig pull <run_id>`, locally verifies `Ed25519` `CustodyEnvelope` + `cone_merkle_root`, reviews the diff, and pushes to GitHub/GitLab/SSH using their own hardware YubiKey/1Password key. SIG holds **zero** customer forge credentials.
- **Tier 2 (Opt-In Narrowed Forge Bridge — Host `keygate` `POST /git/land` Jail):**
  - Classic `repo` OAuth is deleted permanently. Org installs a GitHub App on **selected single repos** (`contents:write`, `pull_requests:write`, `checks:write`; never `workflows`/`administration`/`secrets`).
  - `GITHUB_APP_PRIVATE_KEY` lives only in `keygate` (`UID keygate`, `0600` vault). When `landd` submits `GitLand { repo, reference, expected_old, new_oid }` ([git_land.rs:7-37](file:///Users/ember/dev/keygate/crates/keygate-core/src/git_land.rs#L7-L37)), `keygate` inspects the host bare repo (`git --no-replace-objects`, `GIT_CONFIG_GLOBAL=/dev/null`) and enforces **five hard checks** before minting a 60s token explicitly downscoped via `"repository_ids": [single_repo_id]` in `Zeroizing` RAM:
    1. **Ref-Prefix Jail:** `reference` MUST match `^refs/heads/sig/[a-z0-9][a-z0-9._/-]{1,120}$`. `main`, `master`, `dev`, `release/*`, `refs/tags/*`, `refs/notes/*`, and `refs/pull/*` are unconditionally rejected.
    2. **Supply-Chain Path Denylist (`git diff-tree -r -z --no-renames <base> <new>`):** Unicode NFC + ASCII case-folded + `0o120000` symlink-checked; **hard-refuse (`Code::ForbiddenPath`)** any touch to `.github/**` (blocks `.github/workflows/*.yml` `pull_request_target` RCE & `dependabot.yml`), `CODEOWNERS`, `docs/CODEOWNERS`, `.gitlab-ci.yml`, `.circleci/**`, `.buildkite/**`, `Jenkinsfile`, `.gitmodules` (submodule hijack), `.gitattributes` (`filter=` smudge/clean RCE!), `.husky/**`, or `.githooks/**`.
    3. **Secret Scan:** Run `EchoAutomaton` + token prefix scan (`ghp_`, `ghs_`, `github_pat_`, `sk-ant-`, `sk-proj-`, `AKIA`, `kgm_`, PEM) over added blobs.
    4. **Idempotent CAS Push (`GitRefProbe`):** `fdatasync` `AuditEvent::Begin`, push with `--force-with-lease=<ref>:<expected_old> --no-verify`, reconcile uncertain drops via [git_target.rs:16-79](file:///Users/ember/dev/keygate/crates/keygate-broker/src/git_target.rs#L16-L79).
    5. **Fail-Closed Webhooks (`SUP-3773` fix):** Constant-time `x-hub-signature-256`, require non-empty `sender.login` with `write|maintain|admin` permission on *all* trigger events, atomic `(installation_id, delivery_id)` dedup.

---

## Deliverable 3: Complete Triage of All `654` Linear Issues (`SUP-3445..4098`) + `17` `SCP-OCLOGC` Issues (`SUP-4106..4122`)

Classified deterministically via [09-triage-654-linear.py](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/rewrite-study/09-triage-654-linear.py) (`113 + 433 + 108 = 654`, zero overlap):

| Triage Bucket | Count (`SUP-3445..4098`) | Share | Sub-Domains | Action in `SIG v2` |
| :--- | ---: | ---: | :--- | :--- |
| **(A) Hard Third-Party Stop-Ships** | **`113`** | `17.3%` | `A1` AuthZ/RLS (`47`) · `A4` Billing (`22`) · `A6` Leases/Idempotency (`19`) · `A3` Secret/Forge (`12`) · `A2` Sandbox/SSRF/XSS (`11`) · `A5` WS/Sync (`2`) | **P0 Gate:** Boundary bugs that survive a rewrite unless structurally prevented. |
| **(B) V1-Specific Slop Evaporation** | **`433`** | `66.2%` | `B3` Mock UIs/Dead Verticals (`153`) · `B4` V1 Seam Bugs (`123`) · `B2` `scripts/` + Ghost-Dafny + Grep Tests (`109`) · `B1` `85` Edge Fns + `zzzz` SQL (`48`) | **Spend `0` Hours Patching V1:** Evaporates on deleting `scripts/`, `supabase/functions/`, `Realtime`, & mock UIs. |
| **(C) $O(C \log C)$ Streaming Laws** | **`108`** *(+`17` `SUP-4106..4122`)* | `16.5%` | `C5` Indexed SQL/Maps (`65`) · `C1` 60fps Stream/DOM (`18`) · `C2` Fanout (`12`) · `C4` `<2MB` Boot (`7`) · `C3` Seekable Logs (`6`) | **Line-1 Physics Invariant:** Enforced from commit 1 for 50-lane 60fps streaming. |
| **TOTAL** | **`654`** | **`100%`** | `SUP-3445..4098` (`28` Epics + `626` child issues) | — |

### 3.1 Bucket (A): `113` Hard Stop-Ships & Mandatory `SIG v2` Counter-Designs

- **`A1` · AuthZ, Multi-Tenant Isolation & DB Boundary (`47` issues — `SUP-3488`, `SUP-3676`, `SUP-3483`, `SUP-3501`, `SUP-3746`, `SUP-3459`, `SUP-3481`):**
  - *V1 failures:* `adminBypass.ts:21` honors `localStorage['admin-bypass'] === 'true'` in prod bundles; `useIsSiteAdmin.ts:37` & `projectVisibility.ts:50` trust user-writable `user_metadata.role === 'admin'`; `caller-clients.ts:13` hands `service_role` (RLS-bypass!) to any `sig_dev_*` API key; `600/742` SQL RPCs run `SECURITY DEFINER` (`admin_cleanup_user_public_rows` executable by `anon`); `discovery-run:81` bills victim `body.actorId` on `ANON_KEY`; `zero/queries.ts` omits `ctx.userId` joins.
  - *SIG v2 invariant:* Delete client bypasses and `user_metadata` role checks. Handlers **cannot** hold an unscoped DB pool; `sigd` auth middleware opens a `TenantTx<'a>` with `SET LOCAL app.user_id; SET LOCAL app.workspace_id` enforced by both Rust types and Postgres RLS. Ban `SECURITY DEFINER` (`REVOKE EXECUTE FROM PUBLIC`).
- **`A2` · Container / Network Escape, SSRF, XSS & Shared-Global CORS (`11` issues + Infra — `SUP-3739`, `SUP-3546`, `SUP-3631`, `SUP-3781`, `sig_critical_audit.md` §4.1):**
  - *V1 failures:* Nomad ACLs OFF + `raw_exec = true` as `root` + `docker.sock` RW + E2B SG `-1` to `10.0.0.0/16` + ALB port-80 cleartext forward rules; `e2b-sandbox:54` mutating global `corsHeaders` across concurrent tenant requests; `javascript:` XSS via unvalidated `pr_url`; PostgREST `.or()` filter injection in `federation-feed`.
  - *SIG v2 invariant:* Rootless `bwrap` / jailed Firecracker (`CLONE_NEWNET`, `nftables` drop `169.254.169.254/32` & RFC1918/CGNAT `100.64.0.0/10`); port 80 `301 -> 443` only; pure per-request CORS allowlist; `parseHttpsUrl()` wrapper on all external links; SSRF-safe dialer on webhook egress; parameterized SQL only.
- **`A3` · Secret Custody, Forge Supply-Chain & SDK Scoping (`12` issues — `SUP-3783`, `SUP-3773`, `SUP-3778`, `SUP-4093`, `SUP-3740`):**
  - *V1 failures:* Blanket `repo` OAuth in plaintext SQL, fail-open `github-app-webhook` empty-sender bypass, master keys in Edge envs, `CODEX_AUTH_JSON` on container disk, ambient `~/.ssh/id_ed25519` signing, unredacted `toolUseResult` sidecars.
  - *SIG v2 invariant:* Deliverable 2's 3-Tier Git + `keygate` `MacaroonV1` (`kgm_` BLAKE3-hashed, workspace/spend/TTL-attenuated) + `EchoAutomaton` + `tool_use_id`-following ingest redactor before S3/WS write.
- **`A4` · Billing, Spend-Cap Races & Double-Entry Conservation (`22` issues — `SUP-3752`, `SUP-3742`, `SUP-3771`, `SUP-3779`, `SUP-3782`, `SCP-5173-LEDGER`):**
  - *V1 failures:* `reconcile_wallet_reserved_usd` cron overwriting `reserved_usd` every 5m (erasing active job/bounty holds = unlimited double-spend!); `install_capability()` missing `UNIQUE(settlement_id)` replay guard; `bounties-api` trusting caller `body.run_cost_usd`; Bedrock STS hold released before 1h credentials expire; `stripe-webhook` returning `200 OK` on DB error; `admin-credits` failing open to `Infinity`.
  - *SIG v2 invariant:* Single **5-table double-entry two-phase ledger** (`accounts`, `transfers`, `ledger_entries`, `meter_events`, `rate_cards`) in `1e-12` picodollar `BIGINT`s (`ReservationLedger.dfy` semantics: `PENDING` hold $\to$ `SETTLE(actual <= ceiling)` / `VOID` / expired-hold-settles-to-ceiling). `reserved` is the exact sum of `PENDING` transfers, never a cron-overwritten column. Transactional `(stripe_event_id PK)` outbox returns `500` on DB failure.
- **`A5` · WebSocket Cross-Tenant Leaks & Sync Clobber (`2` direct issues + `SC3` — `SUP-3870`, `SUP-3504`):**
  - *V1 failures:* Zero `realtime.messages` RLS (cross-workspace Phoenix channel join/spoof), `SyncEngine` `Compare-and-Clobber` (`PT409` data loss), `useTbdDispatch` cross-account leak, backfill-vs-live race drops.
  - *SIG v2 invariant:* Delete Supabase Realtime. `sigd` `RoomActor` verifies `(user_id, workspace_id)` on WS upgrade, closes sockets in `<100 ms` on member revocation, and streams `snapshot_seq` + monotonic `seq > snapshot_seq` deltas.
- **`A6` · Lease Fencing, Orphan Kill & Idempotency (`19` issues — `SUP-3747`, `SUP-3834`, `POD-01`, `REL-01`, `API-IDEMPOTENCY-02`):**
  - *V1 failures:* `sig-pod.mjs` wiping `'done'` runs on 10m lease expiry; `Idempotency-Key` returning stale `200 OK` on mismatched payload; `cancelRun` swallowing kill failures while flipping DB status.
  - *SIG v2 invariant:* Monotonic `(run_id, attempt_no, lease_epoch)` fencing across all writes (`409 StaleAttemptEpoch`); 4 separate clocks (queue TTL, attempt lease, review claim, settlement—`completed` never reverts to `queued`); `Idempotency-Key` binds `blake3(canonical_body)` (`422` on mismatch).

### 3.2 Bucket (B): `433` V1 Slop Issues That Evaporate Automatically (`Do NOT Patch`)

- **`B1` (`48` issues — `85` Edge Fns, `302` SQL tables, `52` `z`-migrations, Hatchet `80.5%` RDS idle poll `SUP-3482`):** `19` zero-caller Edge functions, `58_pod_checkpoints.sql` banning transcripts, `453`-LOC PL/pgSQL regex parsers (`99zj`) — all deleted by collapsing into `sigd` + `<25` tables + `cv` logs.
- **`B2` (`109` issues — `532.7k`-LOC `scripts/`, `99.52%`-bypassed `SIG-Proof`, `63` `.decl.json` phantoms, `12.7k` LOC ghost-erased `_dafny`, `265` `readFileSync` grep tests `SUP-3480`):** Deleted in favor of `landd` + PGlite/Playwright/`#tooth` behavioral tests.
- **`B3` (`153` issues — Mock UIs & Dead Verticals `SUP-3453`, `SUP-3467`, `SUP-3498..3503`):** `ProjectAgent` (`Date.now()`), `MockAIService`, `AtlasSteering`, `79.3k`-LOC `VAC` canvas, `MMO`, `GLASS`, duplicate Kanban/Forum stacks, `500k` LOC JSON in `docs/` — omitted from clean studio.
- **`B4` (`123` issues — V1 Seam Bugs `SUP-3513` markdown-fence parser, `SIG-TUI-00` flag drift, 6-layer chat-queue hooks):** Replaced by native SDK tool-use blocks + typed RPC contracts, guarded by `<1s` CI lints banning `readFileSync` in `*.test.*` and unused exports (`knip`).

### 3.3 Bucket (C): `108` Issues + `17` `SCP-OCLOGC` Issues (`SUP-4106..4122`) — Line-1 $O(C \log C)$ Laws for 50-Container 60fps Streaming

SIG v1 freezes browsers and Postgres under multi-lane streaming because of per-token `2×` Zustand `Map` clones + full `localStorage.setItem(JSON.stringify)` (`SUP-4108`), byte-`0` 5×-regex Markdown re-scans every 70ms (`SUP-4109`), infinite 60fps `rAF` loops (`SUP-3487`), $O(N^2 \log N)$ `Date.parse` replay sorts (`SUP-3499`), byte-`0` `sessionpipe` `readFileSync` every `25ms` (`SUP-4120`, `SUP-3848`), `codex-harness` $3\times O(N^2)$ SHA-256 re-hashing (`SUP-4119`), and global `pg_advisory_xact_lock` full-table `SUM()` (`83.3 ops/s` ceiling, `SUP-4118`).

```mermaid
flowchart LR
    R["50 Linux Containers\n(pread offset, 10-25ms batch)"] --> S["sigd Rust Hot-Plane (<0.2ms)\n• Segmented log + sparse (seq->offset)\n• DashMap auth + AtomicU64 spend tranche\n• 16ms / 60Hz multiplexed WS coalescer"]
    S --> B["Browser 60fps Visualizer (<3ms/frame)\n• Rope buffer outside React (0 localStorage!)\n• Stateful tailOffset Markdown/ANSI parser O(|Δ|)\n• 50 fixed-height LaneCards + virtualized prefix"]
```

**Four Non-Negotiable $O(C \log C)$ Invariants (Enforced From Commit 1):**
1. **Offset-Seekable Runner & Log Ingest (`O(C)`):** Supervisors read PTY/OpenSession fds via persistent offset (`pread`/`inotify`, never byte-`0` `readFileSync`), batching `(run_id, attempt_no, lease_epoch, seq, byte_offset, payload)` frames every `10–25 ms` into `sigd`'s segmented append log + sparse `(seq -> byte_offset)` index (hysteresis compaction at `2 * max`, fixing `SUP-4120`, `SUP-4121`).
2. **Zero-SQL-Lock Hot Path (`O(1)` RAM):** `kgm_` BLAKE3 verification (`~2 µs`), `AtomicU64` epoch revocation, `DashMap` rate buckets, 60s batched `last_used_at`, and pre-reserved in-memory `SpendScope` tranches eliminate per-request SQL row locks and `pg_advisory_xact_lock` (`SUP-4114..4118`).
3. **Viewport-Aware `16 ms` Multiplexed WS Coalescer:** One WebSocket per workspace tab; `sigd` ticks at `60 Hz`, sending compact summary counters (`state`, `cmd`, `tokens`, `rss_mb`, 1-line tail) for collapsed lanes and full byte deltas *only* for the 1–4 lanes open in the viewport.
4. **Incremental Cursor Parser + Zero Stream `localStorage` (`O(C)` DOM):** Deltas append into an external `LaneStreamStore` rope (**zero** `localStorage`/IDB writes on stream, fixing `SUP-4108`, `SUP-4110`). On `rAF`, a stateful scanner advances `[tailStartOffset .. newLen]` only (`SUP-4109`), keeping `frozenBlocks` referentially stable outside the growing tail node, maintaining $O(1)$ `Map` relational indexes (`runsByTaskId`, `SUP-4111`), and shipping `/` under `<500 KB` with lazy `/app/*` routes (`SUP-3478`, `SUP-3491`).
