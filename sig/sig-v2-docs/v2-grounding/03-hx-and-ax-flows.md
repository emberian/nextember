# SIG v2 Grounding (03) — Human Experience (HX) & Agent Experience (AX) End-to-End Flows

> **Role:** R3 — HX & AX End-to-End Flows Architect (`Gemini 4 Carbon`) · **Date:** `2026-11-23`  
> **Grounded In:** Founder intent & operator postmortems ([01-human-intent-vs-llm-distortion.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/rewrite-study/01-human-intent-vs-llm-distortion.md), [04-clean-ontology-and-costeering-ux.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/rewrite-study/04-clean-ontology-and-costeering-ux.md), [09-pug-aidev-operator-struggles-and-zero-custody-security.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/rewrite-study/09-pug-aidev-operator-struggles-and-zero-custody-security.md), [08-carbon-beyond-sota-architecture.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/rewrite-study/08-carbon-beyond-sota-architecture.md)) + 2025–2026 practitioner evidence across Hacker News, X/Twitter, Kagi, and HCI/SE benchmarks.

---

## 0. What Actually Delights vs. Frustrates Practitioners in 2025–2026

Cross-examining practitioner reports (`hackernews.items`, `twitter.tweets_latest`, product docs, and empirical studies) across the seven leading 2025–2026 human-agent tools reveals a sharp pattern: **every tool nails one slice of the loop while stranding teams in tab-juggling, blind collisions, or review fatigue.**

| Reference System | What Practitioners Love (Steal & Elevate) | Where Practitioners Bleed (Eliminate by Construction) |
| :--- | :--- | :--- |
| **Devin 2.0** | **Interactive Planning** (researches repo first, drafts editable plan); **Devin Search / DeepWiki** (Q&A linked to symbols); split **IDE + Live Preview**. | Spins for days on impossible tasks (`hn:42735023`, `15%` audit pass `hn:42734681`); unrequested drive-by edits (`hn:42734916`); prose plans mask subtle code bugs. |
| **Linear & "Linear for Agents"** | `<16ms` keyboard speed (`Cmd+K`, `j/k`); **Triage Inbox** duplicate hints; two clear rules (`@thenanyu`, `twitter:1950604339178786996`): *agents reveal themselves* and *only humans hold accountability*. | Stops at the ticket edge: zero live diff, zero preview, zero seekable transcript, zero merge queue. Filing tickets first feels like PM bureaucracy in a 2-person sprint. |
| **Claude Code, Cowork & Artifacts** | Instant terminal velocity (`CLAUDE.md` grounding); **Artifacts** rendering live UI/tables/SVGs beside chat instead of raw markdown walls. | Single-player terminal islands (`0` peer visibility $\to$ manual Discord status pastes); compaction amnesia; `Cowork`'s 10 GB VM hit prompt-injection exfil in 48h (`hn:46622328`). |
| **OpenAI Codex App (macOS & Cloud)** | Dedicated **Review Queue** with GitHub-style inline diff comments (`hn:49978362`); parallel worktrees; concise `AGENTS.md` maps. | Single-user desktop silo (teammates cannot see your running agents, previews, or steers); "Slop Fridays" (`20%` of week cleaning drift); silent context cuts (`hn:48965850`). |
| **GitButler (Virtual Branches & Agents)** | Pre-edit file locks + auto-committing each parallel agent to its own branch while verifying all branches in **one local dev env** (`hn:46031327`, `hn:47716150`); drag-to-amend hunks. | Fragile local index magic—hard to recover unpushed work when state breaks (`hn:46030143`); laptop-only (cannot span `Mac` + `hbox` + cloud); file locks miss AST breaks (`hn:47870607`). |
| **Cursor Background Agents** | Zero-setup fire-and-forget cloud VMs triggered from editor or Slack (`hn:48554254`). | Blind worktrees pass `git merge` cleanly while breaking AST builds (`hn:47870607`); relaxes zero-storage privacy (`hn:48737226`); floods tired reviewers with unverified PRs (`hn:48751213`). |
| **Vercel v0 & Deploy Previews** | Every branch gets an instant URL + toolbar where anyone clicks a DOM node to pin a visual comment & screenshot. | Preview comments sit in a separate web UI instead of streaming into the active agent's steer queue; cloud-frontend-only (ignores local `:5173` servers and backend repos). |

**SIG's Synthesis:** Combine **Claude Code's zero-ceremony terminal speed**, **GitButler's live footprint awareness**, **Vercel's click-to-comment app previews**, **Codex App's inline diff review**, and **Linear's `<16ms` keyboard triage**—unified inside **one multiplayer workspace** backed by mechanical verification (`landd` + `#tooth`) and searchable `cv` memory.

---

## Part 1 — The Workspace Mental Model & Information Architecture

### 1.1 Bridging 2-Person Hackathon Fluidity and the Company "Everything-Store"

SIG v1 forced users through a 6-step onboarding wizard and 9 colliding nouns (`Company`, `VAC`, `Swarm`, `Pod`, `TBD`, `Locus`) before running a line of code. SIG v2 obeys one law: **Structure is ambient exhaust, never an entry tax.**

* **Day 1 (2-Person Hackathon — Lighter Than Linear):** Ember runs `sig join` in `~/dev/my-app` and codes in `agy` or `claude`. Alif opens the workspace URL in his browser. Neither files a single ticket, project, or mandate form. As their agents edit files, boot dev servers, and land commits, SIG *automatically* lights up live file footprints, tunnels live app previews, records seekable transcripts, and batches verified merges—faster than Linear + Discord + GitHub because **you never stop building to update a tracker.**
* **Day 300 (50-Person Org — The Hosted "Everything-Store"):** Because every thread, living spec, live preview, benchmark artifact, agent trajectory, test receipt, and landed commit already shares one content-addressed graph (`sigd` bare Git + seekable `.zst` logs + SQL index), that same workspace scales effortlessly into the company's **Everything-Store**. Six months later, any engineer clicks a line of code to jump in `<50ms` from commit $\to$ spec $\to$ rejected agent benchmark $\to$ review note. Hosted repo/artifact retention, pooled cloud runners, and team guardrails become natural SaaS upgrades with zero lock-in (`sig pull` exports standard Git + JSONL anytime).

```mermaid
flowchart TD
    WS["Workspace (e.g. sig.dev/aurora)"]
    WS --> S1["1. Inbox & Pulse (Key: g i)\nZero-noise triage: Ask Human, Ready Reviews, Alerts"]
    WS --> S2["2. Threads & Specs (Key: g t)\nMultiplayer rooms, living specs, pinned decisions"]
    WS --> S3["3. Repos & Previews (Key: g p)\nCode tree, live Footprint Radar, live HTTP app previews"]
    WS --> S4["4. Runs & Artifacts (Key: g r)\nLocal CLI + remote runs, 120fps scrubber, plans & tables"]
    WS --> S5["5. Merge Train (Key: g m)\nSpeculative batch queue, #tooth checks, 1-key land/pull"]
    WS --> S6["6. Search & Memory (Key: Cmd+K / /)\n<50ms code + spec + commit + agent-turn blame"]
```

### 1.2 Spatial Layout on Screen (The 3-Zone Adaptive Shell)

When you open SIG (`sig.dev/aurora`), there are **zero dashboard pie charts, zero 3D particle canvases, and zero empty Kanban columns.** Everything lives in a crisp, 60fps dark-craft 3-zone shell (`Left Rail` · `Main Stage` · `Context Inspector`) framed by a **Presence & Command Header** and a persistent **`36px` Bottom Merge Bar**:

```text
┌────────────────────────────────────────────────────────────────────────────────────┐
│ [⚡ aurora]  ⌘K Search...           ● Ember (agy·Mac)  ● Alif (:5173)  [$4.18 today]│
├─────────────────┬──────────────────────────────────────────┬───────────────────────┤
│ NAVIGATION      │ INBOX — 2 items need you · 6 runs active │ INSPECTOR · r_84      │
│                 │                                          │                       │
│ ● Inbox      [2]│ ▼ [1] ASK HUMAN · @opus-4.7 · auth       │ VERIFIED FACTS        │
│   Threads/Specs │   "Expire idle tokens at 24h or 7d?"     │ • src/auth/token.rs   │
│    #general     │   [1] 7d sliding (Rec)   [2] 24h hard    │ • fn verify_session() │
│    📄 auth-spec │   Meanwhile: unit tests in Cone B        │ • +34 / -61 LOC (-27) │
│   Repos/Preview │                                          │ • Tests: 14/14 (1.1s) │
│    📦 core-api  │ ▼ [2] READY TO LAND · @codex-6.2 · r_84  │ • #tooth: RED->GREEN ✓│
│    🌐 ui-theme ●│   Fix refresh race in src/auth/token.rs  │ • 0 net · 0 new deps  │
│   Runs       [6]│   ✓ Verified: 14 tests · #tooth pass     │ ───────────────────── │
│    ● agy·ember  │   [a] Land   [d] Diff   [p] Preview      │ Turn 18/18 ($0.38)    │
│    ● codex·hbox │                                          │ ▁▂▃▅█▅▂▃▇ [◄ Scrub ►] │
│    ● claude·ui  │ ── QUIETLY HANDLED (3) ───────────────── │ ───────────────────── │
│   Merge Train[1]│ ✓ r_81 (@agy·ember) auto-queued · -42 LOC│ AGENT SUMMARY         │
│   Search/Memory │ ✓ r_79 (@claude·ui) preview updated      │ "Replaced Mutex..."   │
├─────────────────┴──────────────────────────────────────────┴───────────────────────┤
│ 🚂 MERGE TRAIN: #1 r_81 verifying batch (0.8s) │ 🟢 Footprints clear (0 overlaps)  │
└────────────────────────────────────────────────────────────────────────────────────┘
```

**Why This Layout Stays Effortless at Both Scales:**
1. **Collapsible Left Rail (`220px`, `Cmd+\`):** Six calm surfaces; active runs/previews use 6px pulse dots—never anxious spinners.
2. **Focused Main Stage:** Switches in `<8ms` (local IndexedDB delta cache) between **Inbox**, **Thread / Spec**, **Diff**, or **Live Preview**.
3. **Context Inspector (`340px`, `Cmd+I`):** Pins **Verified Facts** at the top, a **120fps Turn Scrubber** in the middle, and **Steer** below.
4. **Persistent `36px` Bottom Bar:** Peripheral team radar—`landd` Merge Train on the left, **Footprint Radar** (`0 overlaps`) on the right.

---

## Part 2 — Five Concrete Human Experience (HX) Flows

### Flow H1 — Zero-Friction Start (`0:00 → 0:30`, Browser Demo AND `sig join` CLI)

SIG never gates first value behind workspace questionnaires or blanket `repo` GitHub OAuth.

#### Path A: Hosted Browser Instant Workspace (`0:00 → 0:25`)
1. **`0:00` (`sig.dev`):** Visitor clicks **`[ Open Live Sandbox — No Login ]`**.
2. **`0:01` (`<25ms` server provision):** `sigd` clones a curated full-stack TypeScript + Rust starter repo via bare-Git `alternates` (`0` bytes copied), issues a browser-pinned `$5.00` sandbox token, boots a warm preview on `https://demo-7f2a.preview.sig.dev`, and lands the user directly inside the 3-zone Workspace.
3. **`0:05` (Immediate Multiplayer Feel):** Two real tasks are already mid-flight: one agent fixing a layout bug (live preview visibly hot-reloading on the right), one asking a 1-keystroke `Ask Human` question in the Inbox.
4. **`0:15` (Steer & Land):** User presses `1` to answer the question, clicks an element on the live preview to type *"make this button high-contrast amber"*, watches the diff + `#tooth` check turn green in `4s`, and presses `a` to land it onto `main`. Only when they click **`Save Workspace`**, SIG asks for passkey/email/GitHub sign-in (with **zero repo scopes**).

#### Path B: Local `sig join` CLI on a Private Repo (`0:00 → 0:30`, Zero GitHub Custody)
1. **`0:00` (Terminal inside `~/dev/aurora`):** Developer runs:
   ```zsh
   npx @sig/cli join
   ```
2. **`0:04` (Auto-Discovery, Zero Forms):** `sig` inspects `.git`, detects Cargo + Vite (`cargo nextest` + `pnpm test`), finds `claude`, `codex`, and `agy` on `$PATH`, and prints:
   ```text
   ⚡ Ready to pair `aurora` (branch: main @ 8f31c9a)
   🔒 Zero-Custody Mode: SIG never asks for GitHub OAuth. Code syncs via `sig push` / `sig pull`.
   👉 Press [Enter] to open https://sig.dev/pair/k9x2-m4p1 in your browser (or copy link for cofounder)
   ```
3. **`0:12` (1-Click Pair + MCP Auto-Wire):** Pressing `Enter` opens the browser, binds the workspace in 1 click, writes a scoped `kgm_` token to `~/.config/sig/credentials` (`0600`), and registers the 7-tool `sig mcp` server for `claude`, `codex`, and `agy`.
4. **`0:22` (Live!):** Running `sig claude` (or using `agy` directly with `sig mcp`) immediately streams live footprints, transcripts, and local dev-server previews into the shared Workspace.

---

### Flow H2 — Multiplayer Co-Building (Replacing the "17:16 Discord Status Update")

**Scene:** Ember is in `agy` on her Mac refactoring session tokens in `crates/auth/src/session.rs`. Alif is in another room iterating on the Settings UI in `web/src/Settings.tsx` with Claude Code and a local Vite server on `:5173`.

#### 1. Ambient Situational Awareness (Zero Status Messages Needed)
* **Header Presence Pills:** Alif glances at the top bar and sees `● Ember · agy (Mac) · crates/auth/** · 12/12 tests green`. Ember sees `● Alif · claude + 🌐 :5173 (Settings)`.
* **Live App Preview Sharing (`0` Config):** Because Alif's agent ran `sig_publish(preview_port: 5173)`, Ember presses `g p` (or clicks `🌐 :5173` next to Alif's avatar) and interacts with Alif's live hot-reloading Vite app right inside her browser over an authenticated `sigd` tunnel—even while Alif's server runs on his own machine.
* **Proactive Footprint Radar (Before Merge Conflicts Happen):** When Alif's UI agent reads `packages/shared/src/AuthTypes.ts` and prepares to edit `SessionResponse`—a struct Ember's Rust crate exports via `ts-rs`—both of their **Footprint Bars** softly shift from `🟢 Clear` to:
  ```text
  🟡 HEADS UP: @claude (Alif) & @agy (Ember) both touch `SessionResponse` in AuthTypes.ts · [View Diff]
  ```
  Neither is hard-blocked by a bureaucratic lock; both humans *and* both agents (`via sig_inbox_poll`) know instantly before writing incompatible shapes.

#### 2. The `<3 Second` Context Slice Handoff (Local Mac $\to$ Cofounder OR `hbox` Worker)
While testing auth, Ember spots a subtle CSS layout overflow on expired-session banners—or a heavy Rust property-test regression she wants offloaded to `hbox`. Instead of copying stack traces into Discord:

1. **`0:00` (`Cmd+Shift+H` in UI, or `/handoff` in CLI):** Ember types one line in her terminal or SIG command bar:
   ```zsh
   sig handoff @alif "Expired banner overflows mobile nav at 375px; backend 401 payload is ready on my branch"
   # (Or to offload heavy compute to her Linux server: `sig handoff @codex:hbox "Bisect proptest seed 0x9fa2..."`)
   ```
2. **`0:01` (Automatic Capsule Packaging):** `sig` snapshots her uncommitted working tree to `refs/sig/runs/r_88/dirty` (`0` `git stash` needed!), bundles the exact failing assertion/screenshot, and runs `cv distill` over the last 10 relevant turns into a **`1.4 KB` Context Slice Card**.
3. **`0:02` (1-Keystroke Pickup):** A crisp card chimes softly in Alif's `#general` stream and Inbox:
   ```text
   +─ HANDOFF FROM EMBER (2s ago) ──────────────────────────────────────────────────────────+
   | "Expired banner overflows mobile nav at 375px; backend 401 payload ready on my branch" |
   | Ref: refs/sig/runs/r_88/dirty · Context: 8 distilled turns · 401 JSON sample           |
   | [Enter] Spawn @claude on this slice   [c] Checkout locally   [o] Open Turn 14 Scrubber |
   +────────────────────────────────────────────────────────────────────────────────────────+
   ```
   Alif hits **`Enter`**. His agent starts with the exact commit tree, exact 401 JSON fixture, and distilled context—zero `Ctrl+C`/`Ctrl+V` telephone game.

---

### Flow H3 — Calm Triage, Mid-Flight Steer & High-Trust Review (`Inbox` + `Merge Bar`)

**Scene:** 8 agents are running concurrently (2 on Ember's Mac, 4 on `hbox`, 2 on cloud runners). In other tools, 8 terminal panes scrolling at 60 lines/sec destroy human focus. In SIG, **routine work is silent**; your `Inbox` (`g i`) only surfaces genuine decisions and ready-to-land proofs.

#### State (a): Silent Green Auto-Queued (Zero Interruption)
Three agents finish small, disjoint refactors inside pre-approved low-risk directories (docs, narrow unit tests, internal helpers) where cone tests + `#tooth` checks pass with net negative LOC. They **never hit your Inbox**—they collapse into one calm line above the Merge Bar:
```text
✓ 3 low-risk runs verified & queued on Merge Train (r_81, r_82, r_85 · +48 / -112 LOC · $0.94)  [Undo / Inspect]
```

#### State (b): Crisp Inline `Ask Human` Decision Card (With Timeout Fallback)
Agent `r_86` (`@opus-4.7` on `hbox`) hits a real product fork while implementing rate limiting. Instead of guessing silently or spinning for hours, it emits a structured `Ask Human` card:
```text
+─ [1] ASK HUMAN · @opus-4.7 (hbox) · Webhook Retry Limiter ─────────────── 1m ago ─+
| Should exceeded webhook retries drop to a dead-letter table or pause the endpoint? |
|                                                                                    |
|  [1] Dead-letter table + alert badge (Recommended)                                 |
|      Keeps healthy event types flowing; +1 SQL table (`webhook_dlq`), 0 drops.     |
|  [2] Pause endpoint after 5 consecutive 5xx                                        |
|      Matches strict ordering; blocks all subsequent events until manual resume.    |
|  [r] Reply with custom steer...                                                    |
|                                                                                    |
| Working meanwhile: writing signature parser tests in `crates/webhooks/verify.rs`.  |
| Timeout fallback (15m): pauses cleanly ($0.00/hr compute, prompt cache preserved). |
+────────────────────────────────────────────────────────────────────────────────────+
```
**Interaction:** Press **`1`**. The card folds away in `<16ms` with a green check; `@opus-4.7` receives `{ "selected": "1" }` on its next tool boundary and builds the dead-letter path without breaking stride.

#### State (c): Gentle Mid-Flight Steer (Text OR Live Preview Pin)
Alif glances at `r_89` (`@codex-6.2` building a billing modal) in the Run list and notices in the live file stream that it just read `package.json` looking for Tailwind.
1. Alif presses **`s`** on `r_89` (or clicks a DOM node directly inside `r_89`'s live Preview iframe!) and types:
   > `use existing CSS variables in src/styles/theme.css — don't add Tailwind or inline hex colors`
2. Press **`Enter`**. No `Ctrl+C` process kill, no corrupted Git index, no lost prompt cache:
   * `sigd` queues the steer (plus DOM selector + screenshot crop if pinned on a Preview) into `r_89`'s inbox.
   * Right after `r_89`'s current file read completes (`Turn 11`), `sig` appends the steer as a clean tool-boundary note.
   * Within `1.8s`, the UI badge updates: **`✓ Applied at Turn 12: switched imports to src/styles/theme.css`**.

#### State (d): The Verification Receipt Card (Verified Facts *Above* Agent Prose)
Empirical studies show humans rubber-stamp `56%–94%` of subtle bugs when persuasive agent prose sits at the top of a PR. SIG flips the visual hierarchy permanently: **host-measured facts come first in high-contrast monospace; the agent's narrative sits below a hard divider.**

```text
+─ [2] READY TO LAND · r_84 (@codex-6.2 · hbox) · Owner: Ember ────── $0.38 · 1m 42s ─+
| Fix concurrent OAuth refresh token burn in `crates/auth/src/refresh.rs`             |
|                                                                                     |
| === VERIFIED FACTS (Recorded Outside Sandbox by Host Verifier @ 9f4e2a1) ========== |
| Files & Symbols  : crates/auth/src/refresh.rs (`RefreshGate::acquire`, `-Mutex`)    |
| Net Size Delta   : +41 / -79 lines (Net: -38 LOC · 0 new files · 1 helper deleted)  |
| Cone Tests       : 18 / 18 passed in `crates/auth` + `crates/api` (1.34s)           |
| #tooth Check     : PASS — planted race (`drop(guard)` L84) turned `test_single` RED |
|                    (exit 101) in 0.4s; candidate commit turned it GREEN.            |
| Sandbox Footprint: 0 external network hosts · 0 dependency changes · 0 CI edits     |
| Live Preview Diff: No UI routes affected (API latency p99: 4.2ms -> 3.9ms)          |
| =================================================================================== |
|                                                                                     |
| -- Agent Summary (@codex-6.2 · Unverified Narrative) ------------------------------ |
| Collapsed the two-step check-then-refresh lock into a single broadcast channel per  |
| account ID so 10 concurrent 401s share one upstream refresh request.                |
|                                                                                     |
| [a] Approve & Land   [d] Diff (2 files)   [t] #tooth & Logs   [b] Turn Scrubber     |
+─────────────────────────────────────────────────────────────────────────────────────+
```
If the agent touched `Cargo.toml`, `.github/workflows/*`, or made an outbound network call, the **Sandbox Footprint** line turns bright **Amber/Red** (`⚠️ 1 new crate: reqwest-retry`), making hidden supply-chain or scope creep impossible to hide behind polite prose.

---

### Flow H4 — Institutional Memory & Instant Blame ("Why does this line exist?")

Six weeks later, Alif opens `crates/auth/src/refresh.rs` in SIG's code viewer (or runs `sig blame crates/auth/src/refresh.rs:62` in his terminal) and wonders why line 62 uses a `tokio::sync::watch` channel instead of a standard `RwLock`.

1. **Click Line 62 (or press `b` on any diff hunk, commit, or spec section):** In **`<50ms`** (served from `sigd`'s warm `git cat-file --batch` + SQLite/Postgres `(repo_id, commit_sha, path)` span index + seekable `.zst` frame offsets), an inline **Why Card** opens right beside the line:
   ```text
   +─ WHY LINE 62 EXISTS (`crates/auth/src/refresh.rs` @ 9f4e2a1 · Nov 23) ──────────────+
   | Owner: Ember · Built by: @codex-6.2 (Run r_84) · Reviewed by: Alif                  |
   | Spec / Thread: #auth-reliability ("Stop single-use OAuth refresh token burns")      |
   |                                                                                     |
   | Rejected Hypothesis (Turn 9 — 0.4s jump):                                           |
   |   Tried `tokio::sync::RwLock`; failed `test_cancel_safety` when first caller dropped|
   |   its future mid-refresh, stranding 9 waiters. [View Turn 9 Diff & Stderr]          |
   |                                                                                     |
   | Winning Proof (Turn 16):                                                            |
   |   `watch` channel + dedicated refresh task survived caller drop; #tooth RED->GREEN. |
   |                                                                                     |
   | [Enter] Scrub Full Run r_84 at Turn 9    [f] Fork New Agent With This Context       |
   +─────────────────────────────────────────────────────────────────────────────────────+
   ```
2. **Dead-End Immunity:** Notice the **Rejected Hypothesis** entry! If Alif hits `f` (*Fork New Agent With This Context*) to extend `refresh.rs`, SIG automatically injects that historical postmortem into the new agent's Turn-0 capsule so the new agent **never re-attempts the `RwLock` dead end**.

---

### Flow H5 — Full Keyboard & Screen-Reader Flow (Zero-Mouse Speed & Accessibility)

Every action in SIG executes in `1–2` keystrokes with deterministic focus management, semantic HTML5 landmarks, and screen-reader noise discipline (`VoiceOver` on macOS, `NVDA`/`JAWS` on Windows, `Orca` on Linux).

#### Complete Single-Key & Chord Map

| Shortcut | Scope | Action |
| :--- | :--- | :--- |
| **`Cmd+K`** *(or `/`)* | Global | Open `<10ms` Omnibar: jump to file, symbol, spec, run, or run a `sig` command |
| **`g i` / `g t` / `g p` / `g r` / `g m`** | Global | Go to **I**nbox / **T**hreads & Specs / **P**reviews & Repos / **R**uns / **M**erge Train |
| **`j` / `k`** *(or `↓` / `↑`)* | Any List / Diff | Move focus to next / previous card, run, or changed diff hunk (`[ ` / `]` for files) |
| **`Enter`** / **`Esc`** | Any Card | Expand into Inspector (or open focused hunk) / Collapse & restore exact prior focus |
| **`1` / `2` / `3`** | `Ask Human` Card | Choose Option 1 (Recommended), Option 2, or Option 3 immediately |
| **`s`** | Any Run / Card | Focus **Steer Bar** to send a mid-flight redirect (`Enter` sends, `Esc` cancels) |
| **`d` / `p` / `t` / `b`** | Any Run / Receipt | Toggle **D**iff / Live **P**review / **T**ooth & Test Logs / Instant **B**lame & Scrubber |
| **`←` / `→`** *(in Scrubber)* | Run Timeline | Step backward / forward 1 turn (`Shift+←/→` jumps between `Edit`, `Fail`, and `Steer` turns) |
| **`a`** | Ready Receipt | **A**pprove & enqueue onto Merge Train (triggers WebAuthn passkey prompt if policy requires) |
| **`x`** | Any Run / Train | Hold / Pause run with mandatory TTL (`15m`, `1h`, `4h`) and 1-line reason |
| **`Cmd+Shift+H`** | Global | Package current run/diff + distilled turns into a `<3s` **Handoff Slice** |

#### How a Blind / Screen-Reader Engineer Flies Faster Than a Mouse User
1. **Zero Streaming Token Babble (`aria-live` Discipline):** Live agent transcripts **never** sit inside an `aria-live="polite"` region (which would trap VoiceOver reading thousands of streaming code tokens aloud). Instead, a dedicated status region announces **only state transitions**: *"Inbox: 2 items. Ask Human from opus-4.7 on Webhook Retry Limiter."*
2. **Structured First-Sentence Announcements:** Pressing `j` onto a Verification Receipt Card reads a crisp, front-loaded `aria-label` computed from Verified Facts *before* any prose:
   > *"Ready to land, Run 84 by codex-6.2, owner Ember. Fix concurrent OAuth refresh burn. Verified: 2 files, minus 38 lines, 18 tests passed, tooth check passed, zero network or dependency changes. Press A to land, D for diff, T for test log."*
3. **Accessible Diff & Turn Scrubbing:** Pressing `d` opens diffs as semantic navigable hunks (`h` / `Shift+h` jumps hunk-to-hunk; deleted lines prefix `-` and added lines prefix `+` with explicit line numbers). Pressing `b` focuses the Turn Scrubber as an ARIA `slider` (`role="slider"`, `aria-valuetext="Turn 9 of 18: Failed test_cancel_safety, 1 error"`) where `Shift+←/→` jumps straight across key milestones in milliseconds.

---

## Part 3 — The Agent Experience (AX) Specification (Inside the Context Window)

SIG v1 poisoned its own agents before Turn 1 by dumping **`141` MCP tool definitions (`~80,000` tokens)** plus bloated `docs/plans/*.md` novels into every session (`hn:46942341`, `hn:47200338`). SIG v2 treats the agent's context window as sacred high-speed cache: **one `<600-token` Turn-0 Orientation Capsule** + **exactly `7` sharp tools (`~1,350` schema tokens total)**.

### 3.1 The Turn-0 Orientation Capsule (`WORKSPACE.md` / Dynamic `sig mcp` Brief)

Injected **once** at session start (and held byte-for-byte immutable so prompt caches never invalidate!), compiled dynamically by `sigd` for the repo + target directory:

```xml
<sig_workspace workspace="aurora" repo="core" base_branch="main" base_sha="8f31c9a4" run_id="r_90">
## 1. Repo Map & Layer Direction (Strict: types -> store -> engine -> api -> web)
- crates/types/    Shared domain structs & ts-rs bindings
- crates/auth/     OAuth, session tokens, single-flight refresh
- crates/api/      Axum HTTP/WS handlers
- web/src/         Vite + React UI (`src/styles/theme.css` tokens; NO Tailwind)

## 2. Fast Narrow Verification (NEVER run unfiltered workspace-wide test suites!)
- Rust narrow test : `cargo nextest run -p <crate> -E 'test(<pattern>)'`
- Web narrow test  : `pnpm --filter web test <file>`
- Type/lint check  : `cargo check -p <crate>` | `pnpm --filter web typecheck`
- Submit & #tooth  : Call `sig_verify_and_submit` when ready (runs full affected AST cone on host).

## 3. Live Peer Footprints (Updated at Turn 0; call `sig_footprints` before editing new dirs)
- r_84 (@codex-6.2, owner: ember) : `crates/auth/src/refresh.rs` (`RefreshGate`) —Ready to land
- r_88 (@claude-4.6, owner: alif) : `web/src/Settings.tsx` — Preview live at `:5173`

## 4. Pinned Decisions & Past Landmines Near Your Task
- [D-14] `web/src`: Use CSS vars in `src/styles/theme.css`; never add Tailwind or inline hex.
- [Postmortem r_84] In `crates/auth`, avoid `tokio::sync::RwLock` across upstream refresh awaits
  (cancellation drops strand waiters); prefer `watch` channel. Span: `sig://run/r_84/turn/9..16`.
</sig_workspace>
```
*(Exact count: **~315 tokens**—giving the agent instant architectural bearings, exact narrow test commands, live peer awareness, and local landmine immunity before reading a single file!)*

---

### 3.2 The `sig` MCP & CLI Tool Surface (`7` Sharp Tools, `1:1` CLI Parity)

Every MCP tool maps 1-to-1 to a `sig` CLI subcommand so terminal harnesses (`claude`, `codex`, `agy`) and cloud sandboxes share identical muscle memory.

#### Tool 1: `sig_footprints` — Inspect Peer Cones & Claim Your Edit Footprint
Prevents blind worktree collisions (`hn:47870607`) before code is written.
* **CLI:** `sig footprints` · `sig claim crates/api/src/webhooks.rs --symbols WebhookRouter`
* **JSON Input Schema:**
  ```json
  {
    "type": "object",
    "properties": {
      "action": { "type": "string", "enum": ["list", "claim", "release"] },
      "paths": { "type": "array", "items": { "type": "string" }, "description": "Repo-relative file or glob paths you plan to edit" },
      "symbols": { "type": "array", "items": { "type": "string" }, "description": "Optional exported types/functions you plan to change" },
      "intent": { "type": "string", "maxLength": 140 }
    },
    "required": ["action"]
  }
  ```
* **Compact Output (`260 B`):**
  ```json
  {
    "ok": true,
    "claimed": ["crates/api/src/webhooks.rs"],
    "overlaps": [],
    "adjacent_peers": [
      { "run_id": "r_86", "agent": "@opus-4.7", "owner": "ember", "paths": ["crates/webhooks/verify.rs"], "relation": "imports_your_crate" }
    ]
  }
  ```

#### Tool 2: `sig_memory_search` — Hybrid Code, Spec, Commit & Postmortem Search
Searches specs, threads, commit messages, and distilled `cv` run transcripts (BM25 + symbol/path filter), returning **compact ranked snippets + `span_id`s** (`mode: "expand"` fetches a specific `span_id` up to `4 KB`).
* **CLI:** `sig search "webhook retry dead letter" --path crates/webhooks` · `sig span sig://run/r_84/turn/9..12`
* **JSON Input Schema:**
  ```json
  {
    "type": "object",
    "properties": {
      "query": { "type": "string", "description": "Keywords, symbol names, or error strings" },
      "scope": { "type": "string", "enum": ["all", "specs", "runs", "commits"], "default": "all" },
      "path_prefix": { "type": "string" },
      "expand_span": { "type": "string", "description": "Pass a `sig://...` span URI from a prior hit to read verbatim turns" },
      "limit": { "type": "integer", "minimum": 1, "maximum": 10, "default": 5 }
    }
  }
  ```
* **Compact Output (`410 B`):**
  ```json
  {
    "hits": [
      {
        "span": "sig://spec/auth-reliability#retry-policy",
        "kind": "decision",
        "updated": "2026-11-23",
        "snippet": "Exceeded webhook retries route to `webhook_dlq` rather than pausing healthy event types (decided by @ember)."
      },
      {
        "span": "sig://run/r_84/turn/9..12",
        "kind": "rejected_hypothesis",
        "snippet": "RwLock across refresh future caused deadlock on caller timeout; switched to tokio::sync::watch."
      }
    ],
    "truncated": false
  }
  ```

#### Tool 3: `sig_publish` — Publish Structured Artifacts OR Expose a Live App Preview
Replaces markdown walls and localhost isolation: publishes plans, benchmark tables, screenshots, or handoff slices, **or** exposes a running HTTP dev server port (`:5173`, `:3000`) to the Workspace with visual pin-comment support.
* **CLI:** `sig publish --kind plan --title "Webhook DLQ" --file plan.md` · `sig preview 5173 --route /settings`
* **JSON Input Schema:**
  ```json
  {
    "type": "object",
    "properties": {
      "kind": { "type": "string", "enum": ["plan", "benchmark_table", "screenshot", "handoff_slice", "live_preview"] },
      "title": { "type": "string", "maxLength": 120 },
      "markdown_or_json": { "type": "string", "description": "Structured content for plan, table, or handoff_slice" },
      "file_path": { "type": "string", "description": "Local path for screenshot/image artifact" },
      "preview_port": { "type": "integer", "minimum": 1024, "maximum": 65535, "description": "For kind=live_preview: local HTTP port to tunnel" },
      "preview_route": { "type": "string", "default": "/" }
    },
    "required": ["kind", "title"]
  }
  ```
* **Compact Output (`195 B`):**
  ```json
  {
    "ok": true,
    "artifact_id": "art_409",
    "preview_url": "https://r90-aurora.preview.sig.dev/settings",
    "note": "Live in Workspace Previews. Visual comments from teammates will arrive via sig_inbox_poll."
  }
  ```

#### Tool 4: `sig_ask_human` — Non-Blocking or Blocking Taste-Fork Escalation
Surfaces crisp multiple-choice tradeoffs in the human's `Inbox`. When `blocking: false`, the agent **keeps working immediately** on independent files/tests (`meanwhile_plan`), receiving the human's answer asynchronously via `sig_inbox_poll`.
* **CLI:** `sig ask "Drop to DLQ or pause endpoint?" --opt "DLQ table (Recommended)" --opt "Pause endpoint" --non-blocking`
* **JSON Input Schema:**
  ```json
  {
    "type": "object",
    "properties": {
      "question": { "type": "string", "maxLength": 200, "description": "Single crisp decision sentence" },
      "options": {
        "type": "array",
        "minItems": 2,
        "maxItems": 4,
        "items": {
          "type": "object",
          "properties": {
            "id": { "type": "string" },
            "label": { "type": "string" },
            "tradeoff": { "type": "string", "maxLength": 160 },
            "recommended": { "type": "boolean" }
          },
          "required": ["id", "label", "tradeoff"]
        }
      },
      "blocking": { "type": "boolean", "default": false, "description": "Set false whenever independent work remains!" },
      "meanwhile_plan": { "type": "string", "maxLength": 140, "description": "What you will work on while waiting (if blocking=false)" }
    },
    "required": ["question", "options", "blocking"]
  }
  ```
* **Compact Output (`170 B`):**
  ```json
  { "queued": true, "question_id": "q_19", "mode": "non_blocking", "note": "Proceed with meanwhile_plan; answer arrives in sig_inbox_poll." }
  ```

#### Tool 5: `sig_spawn_run` — Delegate Isolated Sub-Run or Adversarial `#tooth` Verifier
Offloads parallelizable slices, heavy Rust/Lean builds, or cross-model adversarial `#tooth` checks onto pooled compute (`local`, `hbox`, `cloud`) with a scoped budget cap—**never requiring busy-wait polling** (`completion` arrives in `sig_inbox_poll`).
* **CLI:** `sig spawn --target hbox --model codex-6.2 --cone crates/webhooks/tests --cap-usd 0.80 "Write #tooth plant..."`
* **JSON Input Schema:**
  ```json
  {
    "type": "object",
    "properties": {
      "role": { "type": "string", "enum": ["implementer", "tooth_verifier", "critic", "bisector"] },
      "target": { "type": "string", "enum": ["auto", "local", "hbox", "cloud"], "default": "auto" },
      "model_hint": { "type": "string", "description": "Optional cross-family model e.g. codex-6.2, opus-4.7, gemini-4-carbon" },
      "paths_cone": { "type": "array", "items": { "type": "string" } },
      "max_usd": { "type": "number", "maximum": 5.0, "default": 1.0 },
      "brief": { "type": "string", "description": "Concrete task with exact file paths, signatures, and done criteria" }
    },
    "required": ["role", "paths_cone", "brief"]
  }
  ```
* **Compact Output (`165 B`):**
  ```json
  { "spawned": true, "child_run_id": "r_91", "runner": "hbox", "base_ref": "refs/sig/runs/r_90/head", "note": "Completion pushed via sig_inbox_poll." }
  ```

#### Tool 6: `sig_verify_and_submit` — Run Cone + `#tooth` Check & Enqueue on Merge Train
Pushes `HEAD` to `refs/sig/runs/<run_id>/head`, runs narrow cone verification + optional `#tooth` fault-injection check in an isolated host `bwrap` judge, and enqueues onto `landd`'s speculative Merge Train.
* **CLI:** `sig submit --tooth-patch tooth.diff --test "cargo nextest run -p auth -E 'test(single_flight)'"`
* **JSON Input Schema:**
  ```json
  {
    "type": "object",
    "properties": {
      "title": { "type": "string", "maxLength": 100 },
      "summary": { "type": "string", "maxLength": 400 },
      "narrow_test_cmd": { "type": "string", "description": "Exact narrow test command proving this change" },
      "tooth_diff": { "type": "string", "description": "Unified 1-10 line diff planting the bug your test claims to catch (must FAIL narrow_test_cmd!)" }
    },
    "required": ["title", "summary", "narrow_test_cmd"]
  }
  ```
* **Compact Output on Green (`320 B`):**
  ```json
  {
    "status": "queued_on_merge_train",
    "train_position": 1,
    "verified_facts": {
      "head_sha": "9f4e2a1",
      "net_loc_delta": -38,
      "narrow_test": "pass (1.34s)",
      "tooth_check": "pass (planted fault exited 101 in 0.41s)",
      "new_deps": 0
    }
  }
  ```

#### Tool 7: `sig_inbox_poll` — KV-Cache-Safe Mid-Flight Steer & Event Drain
Drains any pending human mid-flight steers, `Ask Human` answers, live preview pin comments, child `sig_spawn_run` completions, or peer footprint alerts. In `claude` / `codex` / `agy`, SIG's lightweight `PostToolUse` hook automatically appends non-empty inbox items after tool calls so the agent doesn't even have to remember to poll—while keeping the system prompt **100% untouched** (`$0` cache invalidation!).
* **CLI:** `sig inbox --drain`
* **JSON Input Schema:**
  ```json
  {
    "type": "object",
    "properties": {
      "wait_ms": { "type": "integer", "minimum": 0, "maximum": 10000, "default": 0, "description": "0 = non-blocking check; >0 only when completely idle waiting on a blocking dependency" }
    }
  }
  ```
* **Compact Output (`290 B`):**
  ```json
  {
    "events": [
      { "seq": 14, "kind": "human_steer", "from": "alif", "text": "Use existing CSS vars in src/styles/theme.css; no Tailwind." },
      { "seq": 15, "kind": "ask_human_reply", "question_id": "q_19", "selected": "1", "label": "Dead-letter table + alert badge" }
    ]
  }
  ```

---

### 3.3 Five Anti-Slop & Ergonomic AX Laws

1. **Strict `<= 2 KB` Default Output Budget + `span` Cursors:** Every `sig_*` tool caps default JSON replies at **`<= 2,048 bytes`**, returning ranked snippets plus deterministic `sig://...` `span` URIs (`sig_memory_search(expand_span=...)`) so tool calls never context-bomb long-horizon runs.
2. **Append-Only KV-Cache Sanctity (`0%` Prefix Mutation):** Editing system prompts mid-run or toggling `--tools` wipes `400k+` prompt caches (`$6.74` per incident). In SIG, the Turn-0 capsule and 7-tool schema **never mutate**; steers, answers, and peer alerts append strictly at the conversation tail via `sig_inbox_poll` / `PostToolUse`.
3. **Errors That Teach Recovery:** Every refusal is deterministic and includes `why` + `next_action`:
   ```json
   {
     "ok": false,
     "error": "tooth_remained_green",
     "why": "Applying `tooth_diff` to `crates/auth/src/refresh.rs:84` still passed `test_single_flight` (exit 0).",
     "stderr_tail": "test refresh::tests::test_single_flight ... ok",
     "next_action": "Assert upstream refresh_count == 1 in `test_single_flight` or target the live path in `tooth_diff`, then re-run `sig_verify_and_submit`."
   }
   ```
4. **Zero Foreground Polling Loops:** Coordinators never burn 24% of tokens running `sleep` + status checks; `sig_spawn_run` and `sig_ask_human(blocking: false)` return immediately and push completions into `sig_inbox_poll`.
5. **Mechanical Parsimony Mirror (`net_loc_delta` & Orphan Exports):** `sig_verify_and_submit` runs `<80ms` `tree-sitter` symbol diffing and echoes `net_loc_delta` plus any **new exported symbols with `0` non-test callers** right in the pre-merge reply—nudging agents to prune dead wrappers before asking a human to review.
