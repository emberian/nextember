# Agentic Archaeology (`~/pug`, `~/aidev-release`, `cv` & `~/.claude`) → Laws & Transplants for SIG

> [!IMPORTANT]
> **Three Controlled Precedents Already Solved SIG's Exact Failure Mode:**
> Across **10,924 sessions (`1,007,322` messages)** in `cv --frozen`, **24,167 prompts (`1,549` sharp corrections)** in `~/.claude/history.jsonl`, **47.9 GB** in `~/aidev-release`, **`mission-control`** (`262k LOC`), and **`~/pug/fleet-gen3` + `xray`** (`532,295 LOC`), you have already lived through, measured, and cured the exact failure mode currently eating Alif & Vesper alive inside SIG (`531.6k LOC` in `scripts/` + `722k LOC` in `docs/` vs `402k LOC` in `src/`).

Detailed raw excavation dossiers:
- `~/pug` & `cv` (`clustervision` v0.20): [spelunk-pug-and-cv.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/spelunk-pug-and-cv.md)
- `pug-p14s` `eclo`, `ClaudeSDKClient` (`sdkport`), Advanced `cv` & `{ember}`/`{david}` Steers (`2.13 GiB` curated packs): [spelunk-eclo-agentsdk-steers.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/spelunk-eclo-agentsdk-steers.md) + [CURATED-TIMELINE-AND-REASONS.md](file:///Users/ember/pug/aidev-share-2026-11-23/CURATED-TIMELINE-AND-REASONS.md)
- `~/aidev-release` & `~/dev/aidev`: [spelunk-aidev-release.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/spelunk-aidev-release.md)
- 1-Year Claude Pathologies & `mission-control`: [spelunk-claude-year-learnings.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/spelunk-claude-year-learnings.md)

---

## 1. The Quantitative Proof Behind the ~15× Velocity Gap

Why are we moving ~15× faster per target while holding the entire repo in mutual attention, whereas Vesper + Alif are pinned down? Every bottleneck in SIG has an exact measured twin in your archives:

| Mechanism | Measured in Your Archives (`xray` / `aidev` / `mission-control`) | What SIG (`Vesper` + `Alif`) Is Currently Doing |
| :--- | :--- | :--- |
| **Pre-Turn-1 Schema & Rule Bloat** | In [WHY-THE-OLD-RITUALS-BROKE.md](file:///Users/ember/pug/xray/src/docs/WHY-THE-OLD-RITUALS-BROKE.md), `33,338` pre-Turn-1 tokens (`19.6k` tool schemas + `11.6k` rules) collapsed defect recall **`9/9 → 3/9`**, burned **`1.79×` tokens** & **`1.52×` wall time**, and produced **50% more bugs** than Vanilla Claude Code (`21/25` tie). Cutting unused tools + `≤12 KB` briefs dropped overhead **`3.8×` (`8,734` tokens)**. | Exposes **141 MCP tools across 7 servers** and **~80,000 fixed tokens before Turn 1** ([067-clustervision-transcript-instrument.md:37](file:///Users/ember/sig/superintelligent.group/docs/architecture/decisions/067-clustervision-transcript-instrument.md#L37)) + `306` `*-00.md` plan docs. |
| **Handoff & Compaction Fidelity** | `aidev` `10-07` 24-question blind study: Full transcript = **`24/24`** \| Deterministic `cv distill` = **`21.5/24`** \| Worker `STATUS` file = **`11.5/24`** \| **Coordinator prose summary = `0.5/24` (!)**. | Vesper compacted 5× near `968k` tokens (`88` unledgered promises, `283` human relay lines), relays lossy `.md` summaries, bans transcripts in `58_pod_checkpoints.sql`, and left `ADR-067` (`cv`) unused since Oct 4. |
| **Nanny Hooks & Suite-Wide Gate Stampedes** | `xray` Gate 7: `339` nanny-hook responses (`8` refusals in 10m = `1.04M` wasted tokens). [CLAUDE.md:62-86](file:///Users/ember/.claude/CLAUDE.md#L62-L86): unfiltered `-p` suite burned `9.5 GB` for `1h52m` on tests that couldn't refute the diff. | Every landing runs single-slot `HOT-WRITER.lock` + `Claude review + Neon` + 280s suite ritual (`58.9%` red/busy rate in `RED-RATE-00`), forcing `99.52%` of `build/hot` pushes to bypass `SIG-Proof`. |
| **Self-Justifying Accretion** | `fleet-gen3` ([census-by-program.md](file:///Users/ember/pug/xray/review/census-by-program.md)): **532,295 LOC** in 13 days (`530` state files, `32` multi-writer, `4` clock regimes); 54 `"delete/retire"` commits added **`+1,464` net LOC**. `mission-control` ([FOR-DAVID.md](file:///Users/ember/dev/mission-control/FOR-DAVID.md)): `6.8k → 262k LOC` (**3–5%** load-bearing). | **531,600 LOC** in `scripts/` (within **0.1%** of `fleet-gen3`!), `722k LOC` in `docs/`, **7** competing state/lease stores, `sig-ops-loop.mjs:65-75` dumping full state into every JSONL line, and `DURABLE-SWARM-00` nearly adding store #8. |
| **Blueprint Checking vs. Walking Into the Room** | `simbi` / `breadstuffs` / `mission-control`: `readFileSync` / Ruby regex mocks & `P → P` tautologies stayed 100% green while real browsers/binaries crashed. | **683 `readFileSync` test files (`75,459 LOC`)** + `12.7k LOC` `ghost`-erased Dafny JS stayed "green" while live `:5173` served a **0-char white void on all 22 `/app/*` routes**, an infinite `/docs` loop, and 9 infinite `/admin/*` spinners. |
| **Cognitive Heterogeneity vs. Single-Model Loops** | `fn` (`18,849` commits in 3 weeks, `339` commits/session) + `~/pug` `da6985ac` (75 worktrees): **Gemini** (global breadth & synthesis) × **Codex `gpt-6.2-astra`** (hostile byte-exact systems/worktree surgery) × **Claude** (empowered fix-in-place deputy, *never* narrow diff-review ping-pong). | Homogeneous Claude builders + narrow diff-review telephone (`"reviewer is not author"` multi-hop queue on trivial slices) + human (`Alif`) trapped as notification bus. |

---

## 2. The Crown Jewels From Each Excavation

```mermaid
flowchart LR
  subgraph Problem["The Trap (mission-control 262k / fleet-gen3 532k / SIG 1.65M)"]
    A["Vague Goal + Calm Per-Session Review"] --> B["Additive Wrappers, *-00 Plans & Nanny Hooks"]
    B --> C["80k Pre-Turn-1 Tokens + 58.9% Gate Reds"]
    C --> D["Blueprint Source-Greps & Self-Attested DONE"]
  end
  subgraph Cure["Ember's Structural Antidotes (~/pug + ~/aidev + ~/dev + cv)"]
    E["cv v0.20 (lanes --stranded, adopt, distill 21.5/24, prune --revive, rewind)"]
    F["successor-cut3 (15 Relations / 9 Record Kinds: attested != observed != decided)"]
    G["landd (19k Rust git merge-tree CAS train + Destination-Dominant Delivery)"]
    H["keygate (14k Rust UID-Separated MacaroonV1 + 64KiB EchoGuard)"]
    I["#tooth Negative Mutation Plants + Live Browser/Binary Oracles"]
  end
  Problem ==>|"Delete & Replace in Place"| Cure
```

### A. From `~/pug` (`xray`, `successor-cut3`, `builders-dev`, `clockdag`, `homelab`)
1. **`successor-cut3.md`'s 15 Relations Replace 532k LOC of Ad-Hoc State Files:**
   - **Three Epistemic Regimes (`builders-dev`):** `attested` (agent prose) $\neq$ `observed` (runner/tool/git receipt) $\neq$ `decided` (human or signed-gate verdict). Never let an `attested` event advance a `decided` counter.
   - **`CURRENT` (`Relation 2`) Fixes `RED-RATE-00` (`58.9%` Red Rate):** Stamp every verdict with `(head_sha, base_sha, coverage_scope)` and evaluate candidate diffs *differentially* against base (`no redder than base`), opening **one** tip-cure episode when trunk drifts instead of failing 5 unrelated builders in a row.
   - **`ENDING` (`Relation 14`) Separates the 4 Clocks:** Queue-wait TTL $\neq$ attempt heartbeat $\neq$ claim lease $\neq$ settlement retention (curing SIG's `POD-01` bug where `'done'` tasks self-destructed after 10m!).
   - **Crash-Proof Dirty Worktrees (`builders-dev`):** Snapshot every exit path (crash/timeout/cancel) to `refs/sig/runs/<run_id>` so dirty tree work survives without Postgres outboxes.
   - **`clockdag-protocol` (`349`-line spec + `10` cross-language golden vectors) & `homelab` (`76`-line `wenyan-omega` ops algebra + `until`/`while` hold expiry + 1-round fix-in-place deputy):** Proof that tight wire specs + golden vectors beat 500k LOC of prose guards.

### B. From `cv` (`clustervision` v0.18–v0.20) vs. SIG's Frozen Oct 4 Fork (`ADR-067`)
SIG's fork (`/Users/ember/sig/superintelligent-clustervision`) is frozen at Oct 4 (`c3e87e3`)—**before** the exact capabilities SIG needs were built in `cv`:
- **`cv lanes --stranded`:** Detects stranded workers via **4 zero-regex structural `OpenObligations`** (unreturned child subagents, unmatched `ToolUse`, endpoint-bound `Claimed` tasks, unanswered `NeedsDecision`) + reboot-safe `(pid, start_time, boot_id)`.
- **`cv adopt` + `cv retire`:** Rescues orphaned subagents across dead parent sessions via byte-exact top-level `sessionId` restamping (**preserving 100% prompt-cache prefixes** and `.meta.json` model pinning, avoiding silent model downgrades) + `--model` quota failover.
- **`cv distill`:** Zero-LLM deterministic compiler (**`21.5/24` fidelity vs `0.5/24` prose summaries**), keeping verbatim brief + own words + facts index + **verbatim last 12 turns** so resumed agents wake *in first-person motion*.
- **`cv prune --revive --thinking`:** Snips old `>2 KiB` tool outputs into sidecars (`cv cat`) and rewrites `iterations[-1]` usage (`976k → 149k`) so `/resume` doesn't immediately re-compact.
- **`cv blame` (`ContentHunk` rebase-surviving hashes) + `cv rewind --commit <sha>`:** Forks the original author agent *at the exact moment it wrote a module* as an instant warm-context keeper-reviewer.

### C. From `~/aidev-release` & `~/.claude` (`FOR-DAVID.md` + `/parsimony-closeout`)
- **Prose Prohibitions Lag 6 Months & Trigger Pink-Elephanting:** Only executable mechanisms hold (`swarm-build` cgroups, PID-file kills, `#tooth` negative tests, narrow `-E` refuting test filters, `git commit -F`).
- **Multi-Copy `tool_use_id`-Following Redaction (`aidev` `v2`):** Stubbing a tool output must follow `tool_use_id` into `toolUseResult`, `wireToolInputs`, `progress`, `<session>/tool-results/` sidecars (`36,856` files!), and later compaction summaries (`<REDACTED:rule:sha8>` + `.verify` rescan).
- **Parsimony Closeout (`parsimony-closeout.md`):** Because calm review always re-justifies local additions, end every wave with a bounded alarm pass (*"multiply this session by 365"*), blind-defend deletions, and **name the 3-module attractor**.

### D. From `pug-p14s` (`2026-11-23` Curated Packs): `eclo`, `ClaudeSDKClient` (`sdkport`) & `cv#41–#46`
- **`eclo` ("Eclosion" — Zero-Compaction Multi-Day Continuity):**
  - **Species 1A (`sessionfold.py`):** Walks across all `compact_boundary` records (`logicalParentUuid`) and rescues off-chain `/rewind` human prompts + mid-turn `queued_command` prompts; preserves human prompts verbatim while collapsing old tool pairs to `[folded ... | cv cat <orig_sid> <tool_use_id>]` (retaining `<orig_sid>` across fold-of-fold so pointers never rot), strips signature-only thinking blobs, stamps *both* `message.usage` and `iterations[-1]` (preventing immediate `/resume` autocompaction), and verifies deterministically.
  - **Species 1B (Same-Pane `/resume <fold_id>` + `"300+300"` Band):** Issuing `/resume <fold_id>` in the *same* terminal pane keeps the OS process and **all running subagents/background shells alive**, delivering `<task-notification>`s directly into the folded successor (`550k → 300k` every ~2.5–3h, saving `$22/hr → ~$5` cache write) after asealed-prefix + `PostToolUse` delta-carry + 1-turn fork probe.
  - **Species 2 (`selfeclo` + Pre-GOTO `cv splice --agent-of` Interview + HiGHS MILP 7-Move Knapsack):** Curated `EDITS.md` (`KEEP`/`NOTE`/`SHED`/`TOOLS`) + `check_quotes.py` verified quotes sustained `xray`'s 109-decision build across 10 cuts with **0 compactions**, extended with `CROW` (`[mement-no]` dead-end suffix rewinds) and a HiGHS MILP span-knapsack ($d^* = \sqrt{2GK/A}$) compiling a `43.6k`-token successor (`14/20` blind recall, `0` hallucinations).
- **Five `ClaudeSDKClient` (`fleetrt/sdkport`) Laws That Cure `session-runner.mjs`:**
  1. **Death-Bound Child Wrapper (`PR_SET_PDEATHSIG(SIGKILL)` + `getppid()` + `flock`):** Raw SDK `SIGKILL` left `claude` alive for `6.69s` firing **3 unapproved frontier API calls**; wrapper kills in `5–42 ms` (`0` orphan calls).
  2. **Kill OS Process Before `disconnect()`:** `ClaudeSDKClient.disconnect()` waits `5s` before `SIGTERM` while spending tokens.
  3. **Defuse Silent 3-Request `MAX_OUTPUT_TOKENS` Continuations:** Hitting `max_tokens` fires up to 3 hookless continuations; set `CLAUDE_CODE_MAX_OUTPUT_TOKENS = max(4*cap, cap+8192)` and stream-count to `client.interrupt()`.
  4. **Zero-`await` Synchronous `owner.py` + `"PostToolBatch"`:** Pure synchronous `apply()` (`Retire, Never Guess` on cancelled writes) + `PostToolUse` `updatedToolOutput` condense-on-arrival (`13,474 → 829` cache-write tokens in `2.56 ms`).
  5. **The `$6.74` Tool-Schema Cache Trap:** Forked read-only `ask(Point)` calls *must* pass identical tool schemas (enforcing read-only via `can_use_tool` deny; passing `--tools ""` busted cache on `420,546` tokens = `$6.74`), and subagent `.meta.json` must ride along on resume to prevent silent model upgrades (`66M` input-equivalent leak).
- **Fresh `emberian/cv` Heavy-Duty Findings (`2026-11-23`, `11,794` Sessions):**
  - `#41` (P0): `cv index --subagents` aborts the whole subagent pass on 1 dangling symlink (`os error 2`).
  - `#42` (P0): `cv index` spawns `available_parallelism()` threads → `95.8%` `futex` contention on 128 cores (`479s` vs `5.6s` capped at `min(cores, 8)`).
  - `#43` (P1): `cv pack` leaves `Commands run:` unbounded (one 348 KB heredoc emitted a `1.06 MB` / `~835k`-token pack).
  - `#44`: `cv hint` (<40-token zero-IO `SessionStart` verb map) + `cv hooks install --nudge`.
- **60-Second CPU Guard Postmortem (`hubcost.py`):** Killing stateful local commands (`cv index` at `304s`) via wall/CPU `SIGTERM` nanny hooks leaked `14,900` trap files; isolate `sig-control.slice` (`CPUWeight=100`) vs `sig-agents.slice` (`CPUWeight=idle`) via cgroup v2 instead.

---

## 3. Concrete Next Moves: How We Use This Right Now

1. **Upgrade `/Users/ember/sig/superintelligent-clustervision` (`ADR-067` Step 0 + v0.20 Fast-Forward):**
   - Sync `superintelligent-clustervision` (`main` + `sig` branch) from Oct 4 `c3e87e3` to `cv` v0.20 (`lanes --stranded`, `adopt`, `distill`, `prune --revive`, `rewind`, `blame`, `doctor`) + project-root allowlist & `aidev` v2 multi-copy `tool_use_id` redaction (`SUP-3447` / `ADR-067`).
2. **Fix `sig-ops-loop.mjs` Full-State JSONL Amplification & Turn-1 MCP Bloat in `superintelligent.group`:**
   - Stop `packages/cli/lib/sig-ops-loop.mjs:65-75` from serializing the entire `this.state` + `scheduler` snapshot into every row of `events.jsonl`, price cached prompt reads at `0.1×` instead of `1.0×`, and cut default seat MCP exposure from `141` tools (`~80k` pre-Turn-1 tokens) to `≤12` core tools.
3. **Write a Compassionate, Ground-Truth *"For Alif (Why the Old Rituals Broke & The 3-Module Attractor)"* Handoff:**
   - Modeled directly on [FOR-DAVID.md](file:///Users/ember/dev/mission-control/FOR-DAVID.md) + [WHY-THE-OLD-RITUALS-BROKE.md](file:///Users/ember/pug/xray/src/docs/WHY-THE-OLD-RITUALS-BROKE.md) + [successor-cut3.md](file:///Users/ember/pug/xray/design/successor-cut3.md)—showing Alif with real numbers why *he isn't crazy*, why his instincts when clicking `:5173` are right, why calm agent reviews keep approving bloat, and naming the concrete **Attractor** (`landd` `<2s` batch merge train + `cv` transcript continuity + `keygate` UID capability broker + live `:5173` Playwright teeth, deleting `~450k LOC` of `scripts/` & `ghost` Dafny theater).
