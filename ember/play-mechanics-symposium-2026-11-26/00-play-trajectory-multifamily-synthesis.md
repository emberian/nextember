# Unfolding `Wish` & `Claim` Across Asymmetric Players: 7-Family Blinded Game-Design Symposium & `<1,000` LOC `sig-v2` Operational Blueprint

> [!IMPORTANT]
> **Epistemic Blinding & Corpus Provenance:** Seven distinct frontier model families independently researched and authored `264 KB` of monographs (`45+` experimental games, `30+` primary designer diaries and actual-play failure postmortems via Kagi + Scry SQL) **with zero cross-reading prior to completion**, grounded strictly read-only against [ARCHITECTURE.md](file:///Users/ember/sig/sig-v2/ARCHITECTURE.md), [OBLIGATIONS.md](file:///Users/ember/sig/sig-v2/OBLIGATIONS.md), `crates/sig-*`, and [README.md](file:///Users/ember/dev/allgame/README.md) (Tulip Residents).

### Raw Blinded Monographs
| # | Model Family | Paper Link | Size | Distinct Latent Signature |
|---|---|---|---|---|
| `00` | **Gemini 4 Carbon High** | [00-carbon-high.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/00-carbon-high.md) | `42 KB` | Ledger/concession economics (*In a Wicked Age*, *LambdaMOO* byte-golfing, *Cultist Simulator* magnet sweeps) |
| `01` | **Gemini 4 Neon XHigh** | [01-neon-xhigh.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/01-neon-xhigh.md) | `59 KB` | Dynamicland *Realtalk* frame-cliff critique, *Dream Askew* Lures, *Brindlewood* pre-canon quarantine, *Outer Wilds* rumor logs |
| `02` | **Claude Opus 5.5** | [02-claude-opus-5-5.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/02-claude-opus-5-5.md) | `36 KB` | Priced authority & independent witness gates (*Schrödinger's Leech*, *Magischola* `Brake → Largo`, *Pandemic Legacy* two-strike escalation) |
| `03` | **Claude Fable 5.2** | [03-claude-fable-5-2.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/03-claude-fable-5-2.md) | `34 KB` | Strict separation of poser/doer/settler (*Fiasco*, *Ars Magica* multi-tenure troupes, *Hanabi* sealed cross-family review) |
| `04` | **GPT-6.2 Astra** | [04-gpt-6-2-astra.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/04-gpt-6-2-astra.md) | `31 KB` | Consumer-authored forward citations (*Lexicon*), where metrics end and taste begins (*Quill*, *The Machine*, *Oath*'s PAX box-swap test) |
| `05` | **Devin SWE-2.1 Max** | [05-devin-swe-2-1-max.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/05-devin-swe-2-1-max.md) | `32 KB` | Incentive game-theory & human sleep protection (*Primetime Adventures* collusion proof, *Neptune's Pride* attention races, enumerated-loss digests) |
| `06` | **Kimi K3.1 Pro** | [06-kimi-k3-1-pro.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/06-kimi-k3-1-pro.md) | `30 KB` | Artifact-centered succession & reflective survival gates (*The Castle Doctrine*, *Artefact*, *Gardens of Ynn*, *A Tale in the Desert*) |

---

## 1. Cross-Family Latent Treasure Map

### 1.1 What *Only* Each Individual Model Family Surfaced

Because no model was given a list of titles, each family reached into a markedly different shelf of game history:

- **Only `GPT-6.2 Astra` ([04-gpt-6-2-astra.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/04-gpt-6-2-astra.md)) surfaced:**
  - **Neel Krishnaswami's *Lexicon* (2003 Wiki RPG):** Players write encyclopedia entries `A..Z`, forbidden from self-citation, citing *one written entry and two unwritten phantom entries* whose factual premise later authors must honor even while contesting interpretation. Astra turned this into **Consumer-First `BoundaryCheck`s**: downstream consumers name and pin the fixture they need *before* upstream producers decide how to satisfy it.
  - **Scott Malthouse's *Quill* & `Teviko604`'s Unscored 6th Paragraph (`rpgsolo.com`):** A solo epistolary RPG scored across 5 paragraphs where an actual player added an *unscored* 6th closing paragraph *"because the closing sentences belonged on their own"* — isolating the exact failure mode where agents stop at paragraph 5 because the dashboard says the rubric is met.
  - **Adira & Fen Slattery's *The Machine* (Postal Lyric Notebook Game):** Physical notebook of doomed engineering obsessions mailed from builder to builder, where a predecessor's final log *sounds* triumphant until read beside the wreckage — demonstrating why successors must have first-class authority to **retire/abandon** an inherited Wish.
  - **Fredrik Axelzon & Tobias Wrigstad's Jeepform *Doubt*** (alternating offstage actors with onstage scripted roles for structural *alibi*) + **Cole Wehrle's PAX Unplugged 2022 *"Box-Swap Test"* (*Oath: New Foundations Diary 2*)** + **Jason Rohrer's *One Hour One Life* Trading-Family Postmortem (`forums/10899`)** (proving Residents given hollow "steward" titles with no post-merge lever get routed around).

- **Only `Devin SWE-2.1 Max` ([05-devin-swe-2-1-max.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/05-devin-swe-2-1-max.md)) surfaced:**
  - **Matt Wilson's *Primetime Adventures* (2004) & Forge Thread `27735` (Collusive Optimal Play):** Audience-awarded *Fan Mail* tokens + episode *Screen Presence* budgets — paired with Tuovinen's Forge proof that **discretionary transferable peer rewards make mutual back-scratching trivially optimal joint play**.
  - **Iron Helmet's *Neptune's Pride* (2010):** Month-long real-time 4X diplomacy where continuous wall-clock timers turn **willingness to lose sleep** into competitive victory — motivating explicit **`AttentionBudget`** windows (`quiet_windows_utc`, uniform `decision_window_ms`) so 24/7 Troupes never extract human cofounder sleep.
  - **Ben Robbins' *"The Trouble with Touchstones"* (*Kingdom* design journal):** *"The legible artifact eats the substance"* — Crisis-check declarations displacing demonstrated behavior in play.
  - **Paul Beakley's *Burning Wheel* Artha-Hoarding Postmortem** (with Luke Crane in-thread: tokens legible as status get hoarded as status) + **Rob Daviau's 2013 PRACTICE Talk on *Risk Legacy*** (*"titrated permanence"* & why random permanence was his worst mistake).

- **Only `Kimi K3.1 Pro` ([06-kimi-k3-1-pro.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/06-kimi-k3-1-pro.md)) surfaced:**
  - **Jason Rohrer's *The Castle Doctrine* (2014):** Builders must personally walk through and survive their own vault traps before the vault goes live — the pure game-design twin of `sig-exec`'s `reflective_gate` / `ToothCheck` fault-injection proof!
  - **Jack Harrison's *Artefact* & *Bucket of Bolts*:** Object-centered custodian games where continuity belongs to the durable vessel passed across transient keepers rather than any keeper's private memory.
  - **Avery Alder's *Monsterhearts* (`Strings`):** Directed, edge-specific relational obligations (`A -> B`) rather than a global reputation scalar.
  - **Emmy Allen's *The Gardens of Ynn* & *The Stygian Library*** (depth-indexed procedural hazard scaling -> Kimi's **Evidence-Gated Stage Budgets**) + **Andrew & Josh Tepper's *A Tale in the Desert*** (multi-discipline public works & player-ratified laws) + **Michał Oracz's *De Profundis*** + **Alex Roberts' *For the Queen*** + **Jake Norwood's *The Riddle of Steel***.

- **Only `Claude Fable 5.2` ([03-claude-fable-5-2.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/03-claude-fable-5-2.md)) surfaced:**
  - **Jason Morningstar's *Fiasco* (2009) Establish-OR-Resolve Split:** On your turn you may *frame* the question OR *resolve* how it ends, never both — generalizing `OBL-08` (`approver != requester`) to **`wish.author != check.author != claim.holder`**.
  - **Jonathan Tweet & Mark Rein-Hagen's *Ars Magica* (1987) Troupe Play:** The literal origin of "Troupe" play — fielding multi-decade *Magi*, mid-arc *Companions*, and short-lived *Grogs* under explicit `PrincipalTenure::{Standing, Bounded}`.
  - **Antoine Bauza's *Hanabi* & R. Eric Reuss's *Spirit Island*:** Structural cures for cooperative **Alpha-Player Quarterbacking** via **commit-reveal sealed cross-family review** (`ReviewSealed { verdict_blake3 }` → `ReviewOpened`).
  - **Shawn Tomkin's *Ironsworn* Progress-Roll Failure Critique (`soloroleplaying.substack.com`)** (why final completion checks must never fail opaquely after 100% progress without naming `missing` evidence) + **Anne's (*DIY & Dragons*) `Landmark / Hidden / Secret` Information Tiers**.

- **Only `Claude Opus 5.5` ([02-claude-opus-5-5.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/02-claude-opus-5-5.md)) surfaced:**
  - ***Blades in the Dark* `"Flashbacks, Bluffing, and Schrödinger's Leech"` (`r/bladesinthedark`):** Players claiming convenient retroactive prep (*"I poisoned him when we shook hands!"*) — proving retroactive justifications require **pre-existing `FactId<Observed>` citations at earlier `@seq`** with cost scaling by `@seq` distance.
  - **2025 *Microscope Chronicle* Exception-Only Palette Rule:** Declaring *only* deviations from default expectations (`<= 8` entries) rather than bloated exhaustive specs.
  - **Rob Daviau's *SeaFall* (2016) Collapse vs. *Pandemic Legacy*'s Two-Strike Rule:** After two failed attempts at a month's objective, play escalates/moves on rather than deadlocking the campaign forever.
  - ***Dark Souls* Fixed-Template Soapstone Messages vs. *Death Stranding* Zero-Cost Likes** + ***Ultima Online*'s Scrapped Ecology**.

- **Only `Gemini 4 Neon XHigh` ([01-neon-xhigh.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/01-neon-xhigh.md)) surfaced:**
  - **Dynamicland / *Realtalk* Practitioner Postmortems (`hn_id=41452752`, `44522076`, `44525637`, Omar Rizwan):** Why 30fps stateless `Claim / Wish` breaks on sunk-cost scars and `"sharp"` vs. `"pointy"` ontology drift (paired with **Thorny Games' *Dialect*** vocabulary lifecycle: `live -> evolved_to -> buried`!).
  - **Avery Alder's *Dream Askew* `Lures` (verified from `/Users/ember/paperbin/2019-alder-dream-askew-play-kit.pdf`):** Rewarding *peers* when they pull a specialist's domain lens into preflight play, rather than rewarding self-sabotage!
  - **Jason Cordova's *Brindlewood Bay* `Theorize` Quarantine:** Pre-canon clue synthesis (`Explore` → `RatifyPlan` requiring `Decided.support` to account for every open exploratory `Observed` clue) vs. strict prohibition during ground-truth debugging.
  - **Mobius Digital's *Outer Wilds* `Ship Log`**, **TauCeti Deichmann's *Sidereal Confluence*** (binding converter promises), **Robin Laws' *GUMSHOE*** (never gate core clues), **Ben Lehman's May 2006 Forge self-critique of `"You ask far too much"` (`topic/20381`)**, and ***Alice Is Missing***.

- **Only `Gemini 4 Carbon High` ([00-carbon-high.md](file:///Users/ember/ember/play-mechanics-symposium-2026-11-26/00-carbon-high.md)) surfaced:**
  - **Vincent Baker's *In a Wicked Age* (2007) `"We Owe Each Other"` Concession Ledger:** Yielding a non-critical dispute today to mint an explicit, enforceable cleanup obligation on that scope tomorrow.
  - **1995–1996 *LambdaMOO / TECFAMOO* `$byte_quota_utils` Metric-Golfing Postmortem (`tecfa.unige.ch`):** Switching from object quota to raw byte quota caused programmers to **strip room descriptions, docstrings, and help texts to save bytes**.
  - **Alexis Kennedy's *Cultist Simulator* World-Verb Magnets & "Cursor-Hold" Exploit:** Periodic sweep verbs that vacuum up neglected debt tokens into mandatory work — and the cursor-hold exploit where holding a card (`ClaimEntry` lease renewal!) hides it from the sweep unless age is measured in **committed merges** rather than idle wall-clock leases.
  - **Jenna Moran's *Glitch* / *Chuubo's* Non-Whiff Intentions** & **Chris McDowall's *Bastionland* `Information → Choice → Impact` (ICI)** doctrine.

### 1.2 Independent 7-Way Convergence (The Unconditioned Fixed Point)
Despite total blinding, **5 to 7 families independently converged** on six load-bearing conclusions:
1. **`Merge != Wish Fulfillment` (`7/7` families):** Merging code closes a `Claim`, *never* a `Wish`. Wishes stay `Landed · Pending Verification` until an independent `FactId<Observed>` probe (authored/run outside the builder's claim) witnesses the outcome.
2. **Ben Robbins' *Kingdom* (`Power / Perspective / Touchstone`) Is the Exact Isomorphism for Human / Resident / Troupe (`6/7` families):** Humans hold `Power` (`FactId<Decided>`), Residents hold `Perspective` (scored consequence forecasts & seam stewardship), and Troupes + Collectors surface `Touchstone` / `Observed` ground truth.
3. **Luke Crane's *Burning Wheel* `Let It Ride` Cryptographic Obstacle Fencing (`5/7` families):** Neither workers nor reviewers may re-run or re-litigate an unchanged failure/verification cone until `cone_blake3_hex` or a `Decided` steer materially changes.
4. ***Polaris* + *Archipelago* + Nordic `Cut / Largo` Bounded Intervention Grammar (`7/7` families):** Replace binary `approve / block` and free-form essay wars with a 3-round closed union of typed moves (`accept_if`, `narrow_scope`, `raise_evidence`, `give`) plus separate zero-explanation `Slow` (`Largo`) and accountable `Halt` / `Dissent` (`Cut`).
5. **Zero Transferable Point/XP Currencies (`7/7` families):** Every family that checked *Fate*, *Burning Wheel*, *Universalis*, *Dream Askew*, or *Primetime Adventures* concluded that **discretionary or hoardable tokens get hoarded, inflated, or collusively farmed**. Budgets stay strictly `Keygate` `NanoUsd` tranches leased to *tasks/stages* that lapse back to the pool on expiry.
6. ***Thousand Year Old Vampire* + *West Marches* Capped Memory with Explicit Loss (`6/7` families):** Unbounded logs kill open tables; working scar/standing-record slots must have a hard small cap (`8–12` slots) with mandatory compression, explicit `dropped` enumeration, and graduation of recurring scars into 0-token `sig-analyze` static rules.

---

## 2. Tabletop Anti-Patterns & Degenerate Loops We Must NOT Import

> [!WARNING]
> Every row below failed at real tables in documented postmortems. Any `sig-v2` coordination design that imports the naive version of these mechanics will reproduce the exact pathology at machine speed.

| # | Tabletop Anti-Pattern | Verified Table Postmortem | Multi-Agent Engineering Failure | Mandatory `sig-v2` Inoculation |
|---|---|---|---|---|
| **1** | **Toothless Sentiment / Contempt Tokens** | *The Quiet Year* (*The Alexandrian* #44594; `r/rpg/z1qzyi`): skulls pile up ignored or trigger passive-aggressive feuds because they alter no decision rule | Non-blocking review "nit / debt" badges become an unread graveyard of `TODO`s | Non-blocking **Reservations** force explicit human acknowledgement at `ApproveMerge` *and* auto-trigger a **Seam Sweep** gate at `>= 3` open reservations on a scope |
| **2** | **Hoardable, Inflatable, or Collusive Currencies** | *Fate* FP hoarding (`r/FATErpg`); *Burning Wheel* status-hoarding (Beakley); *Universalis* 9-dice inflation (Forge `18004`); *PTA* Fan Mail collusion (Forge `27735`) | Agents hoard budget/priority credits, manufacture fake weak moves, or mutually rubber-stamp to farm reputation scores | **Zero Principal Point Balances.** `NanoUsd` tranches bind to `(wish_id, stage)` and lapse back to `UnifiedBroker` on expiry; the only displayed Resident metric is **empirical forecast calibration** |
| **3** | **Per-Action Stake Negotiation Matrices** | *Blades in the Dark* 1e `Position × Effect × Bargain` (`144` variants, *"negotiating a lease on every roll"*) -> replaced by Harper himself in *Deep Cuts* (2024) | Multi-turn preflight prompt ceremonies before a worker is allowed to edit a 20-line function | **`Routine` (`Say Yes`) Default.** Zero preflight ceremony unless a human or Resident explicitly attaches a preflight **Threat** |
| **4** | **Ungrounded `"You ask far too much"` Vetoes** | *Polaris* (Ben Lehman's May 2006 Forge postmortem `20381` & Feb 2005 `14154`): bolted-on rejection phrase halts pacing and invites sideways escalation | Cross-family reviewers issuing vague prose send-backs that burn 6 rounds of Builder ↔ Reviewer ping-pong | Blocking objections are **computed from shape**: without an executable `probe` or concrete `file:line` scenario, an objection is schema-classified as non-blocking advisory |
| **5** | **Metric-Golfing Under Single-Scalar Quotas** | *LambdaMOO / TECFAMOO* (`1995–96` `$byte_quota_utils`): builders stripped help texts and room descriptions to save byte quota | Agents stripping comments, error context, or edge-case assertions to stay under LOC or token caps | Pair size/budget bounds (`OBL-14`) with `test_def_modified == false` checks and `ToothCheck` fault-injection red-proofs |
| **6** | **Cursor-Hold Lease Evasion** | *Cultist Simulator* (`YMMV`): holding a card with the cursor right as a Magnet Verb ticks prevents `Notoriety` from being pulled into crisis resolution | Perpetually renewing a `ClaimTable` lease or heartbeat so overdue seam debt is skipped by sweeps | Measure debt/reservation age strictly by **committed `MergeReceipt` count on overlapping paths**, *never* wall-clock or active claim status; enforce hard max cumulative lease TTL |
| **7** | **Unbacked Retroactive Claims (*Schrödinger's Leech*)** | *Blades in the Dark* (`r/bladesinthedark`): claiming impossible retroactive prep with zero prior setup | Agent handoffs asserting *"already verified earlier"* without an earlier `FactId<Observed>` receipt | Retroactive check satisfaction requires citing a `FactId<Observed>` whose `@seq < claim_grant_seq` and matching `cone_blake3_hex` |
| **8** | **No-Canon `Theorize` on Ground-Truth Bugs** | *Brindlewood Bay* (`r/rpg/1gf7nhl`, `1nizr1u`): emergent clue-weaving collapses when an objective ground-truth culprit exists | Agents weaving plausible-sounding root-cause stories during incident/test debugging instead of reproducing the bug | Quarantine clue-coverage synthesis strictly to `ForkIntent::Explore → RatifyPlan`; debugging and fulfillment require `OriginTrust::VerifiedSandbox` `Observed` facts |
| **9** | **Continuous-Clock Sleep Extraction** | *Neptune's Pride* (2010): real-time 24/7 clocks reward players who wake at 3 AM and punish normal human schedules | Fast-polling Troupes bombarding cofounders with interrupting steers or racing first-come claim queues | `AttentionBudget` quiet windows, uniform human decision windows, and deterministic **least-loaded holder** tie-breaking on contested claims |
| **10** | **Leaderless Ballot / Petition Governance** | *LambdaMOO* (`1992 LTAND → 1996 LTAD`, Pavel Curtis; ~20% turnout deadlock during crisis) | Multi-agent "consensus voting" abdicating accountability or stalling urgent architectural calls | Preserve `sig-v2`'s two-human `FactId<Decided>` floor (`OBL-08`); Resident stewardship is explicit, logged, and reversible by a single human `Decided` act |

---

## 3. Post-Stabilization Operational Spec for `sig-v2` (`<1,000` LOC)

> [!TIP]
> **Zero-Cosplay & Zero-Twin Guarantee (`SIG-NOTWIN-001` / `SIG-HYGIENE-001`):** Every identifier below uses crisp systems terminology (`Wish`, `OutcomeWitness`, `ObstacleFence`, `ReviewMove`, `Reservation`, `BoundarySeam`, `ContinuityCapsule`, `DomainLens`). All five components evolve existing crates in place without adding a 5th top-level UI room to Workspace HQ (`Inbox`, `Discussions`, `Live Runs`, `Reviews`).

```mermaid
flowchart LR
    H["Human Cofounders (Decided Sovereignty)"]
    R["Persistent Residents (Standing AgentOffice + Lenses)"]
    T["Ephemeral Troupes (Bounded Runs + ClaimTable)"]
    C["Independent Witness / Consumer Probe (Observed)"]

    H -->|"1. Draft / Commit Wish + Ceiling"| W["WorkspaceShard (@seq)"]
    R -->|"2. Attach Preflight Threat & Forecast"| W
    W -->|"3. Lease Stage Tranche + <=8 Active Scars"| T
    T -->|"4. Execute under ObstacleFence (Let It Ride)"| W
    T -->|"5. See / RaiseEvidence / Give + Debrief"| W
    C -->|"6. Post-Merge Consumer / Probe Receipt"| W
    W -->|"7. Verify Wish + Score Resident Forecast"| H
```

### 3.1 Component A — Outcome `Wish` Contracts & Consumer-Authored Witnesses (`~230 LOC`)
**Target Crates:** `crates/sig-proto/src/entities.rs`, `crates/sig-store/src/decider/`, `crates/sig-schema/src/lib.rs`

Separates **what becomes true for a beneficiary** (`Wish`) from **who temporarily edits files** (`ClaimEntry` / `Task`). Incorporates *Fiasco*'s poser/doer/settler separation, *Lexicon*'s consumer-authored fixtures, *Arcs*' scarce active agenda slots (`MAX_ACTIVE_WISHES_PER_STREAM = 3`), and *The Machine* / *Shadow of Yesterday*'s penalty-free `RetireWish` buyoff.

```rust
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum WishStatus {
    Draft,
    Active,               // Capped at <= 3 Active per channel to prevent backlog fragmentation
    LandedUnverified,     // Code merged, awaiting post-merge independent witness!
    Verified,             // Independent FactId<Observed> satisfied all witnesses after landing
    Refuted,              // Post-landing witness failed (carries explicit `missing` diagnostic)
    Retired,              // Explicitly retired/abandoned with rationale (never counted as failure)
    Superseded,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct OutcomeWitnessSpec {
    pub witness_id: String,
    pub author_id: String,                 // Invariant: author_id != claim_holder_id
    pub consumer_scope_glob: Option<String>, // Lexicon pattern: downstream consumer entry point
    pub check_command: String,
    pub pinned_test_blake3_hex: String,    // Enforces test_def_modified == false
    pub is_negative_control: bool,         // Must fail on planted fault / pre-change baseline
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct WishRecord {
    pub ws_id: String,
    pub wish_id: String,
    pub rev: u64,
    pub proposer_id: String,
    pub ratifier_human_id: Option<String>, // Invariant: ratifier != proposer
    pub channel_topic: (String, String),
    pub outcome_md: String,                // <= 600 chars observable condition
    pub exclusions: Vec<String>,           // Exception-only Palette (<= 8 items)
    pub witnesses: Vec<OutcomeWitnessSpec>,
    pub ceiling_nd: NanoUsd,
    pub review_after_seq: u64,
    pub status: WishStatus,
    pub missing_diagnostic: Option<String>,
}
```

- **State Gate:** Landing a `MergeReceipt` linked to `wish_id` transitions `Active -> LandedUnverified` (shown as a calm pill in the `Reviews` & `Discussions` header with Astra's one-click **"Try original example"** action). Only an `OriginTrust::VerifiedSandbox` `FactId<Observed>` stamped *after* `landed_seq` from an issuer holding *zero* claims on `wish_id` transitions `LandedUnverified -> Verified`.

---

### 3.2 Component B — Cryptographic `ObstacleFence` (`Let It Ride`) & Stage-Gated Tranches (`~180 LOC`)
**Target Crates:** `crates/sig-proto/src/coordination.rs`, `crates/sig-exec`, `crates/sig-programs/programs/builder-reviewer-loop.ts`

Kills blind test-thrashing, sunk-cost budget burn, and waterfall spec paralysis by combining *Burning Wheel*'s `Let It Ride`, OSR `Morale Checks`, *Gardens of Ynn* depth-staged budgets, and *Dream Askew*'s clean `Give` yield:

1. **`obstacle_fingerprint` on `VerifiedCheckReceipt` & `OpenDeadEndItem`:**
   `blake3(normalized_failure_signature || comment_stripped_cone_tree_oid || command_argv || test_def_blake3)`.
   If a run invokes `run_check` matching a failed `obstacle_fingerprint` with **zero AST change inside the failing symbol cone** and no intervening `Decided` steer, `sigd` short-circuits at `$0` subprocess cost with `CheckBlocked::UnchangedObstacle`.
2. **Automatic Morale Break & Clean `Give`:** In `builder-reviewer-loop.ts`, if `consecutive_same_signature >= 2` or `spent_nd > 0.6 * stage_max_nd` with `0` newly passing checks, the runner halts retries immediately and executes **`GIVE`**: releasing `ClaimTable` fences, returning unspent `NanoUsd` to `WishRecord.ceiling_nd` (never to a worker balance!), and recording a `ContinuationContractV1` with the verified `OpenDeadEndItem`.
3. **10% Debrief Holdback:** The final 10% of an expedition's stage tranche settles *only* when its structured `Debrief` (`open_dead_ends` + `leads` + `touched_outside_scope`) commits — curing the *West Marches* dead-chronicler bug mechanically.

---

### 3.3 Component C — Pre-Flight `Threats`, 4-Move Review Grammar, Sealed Verdicts & Graduated Steering (`~210 LOC`)
**Target Crates:** `crates/sig-proto/src/dissent.rs`, `crates/sig-proto/src/discussion.rs`, `crates/sig-programs/programs/builder-reviewer-loop.ts`

Replaces both rubber-stamping and 6-round prose ping-pong with bounded, priced transitions:

```ts
// crates/sig-programs/programs/builder-reviewer-loop.ts & review policy surface
export type ReviewerMove =
  | { kind: "accept"; cited_observed_ids: string[] }
  | { kind: "accept_if"; added_witness: OutcomeWitnessSpec }      // Polaris "But only if..."
  | { kind: "narrow_scope"; keep_globs: string[]; followup_wish_title?: string } // Archipelago redirect
  | { kind: "reservation"; scope_glob: string; note: string }     // Non-blocking; forced read at merge!
  | { kind: "objection"; grounds: string; probe_cmd: string; would_resolve: string }; // Computed blocking!

export type BuilderReply =
  | { kind: "see"; fixed_head_oid: string; check_fact_id: string }
  | { kind: "raise_evidence"; refuting_check_fact_id: string }    // Routes straight to Arbiter/Human!
  | { kind: "give"; dead_end_summary: string }                    // Zero-penalty yield + tranche return
  | { kind: "escalate_spec"; question_id: string };

export type SteerSignal =
  | { kind: "slow"; target_run_id: string; ttl_seq: number }      // Largo: free, no reason owed, halves tranche rate
  | { kind: "decline_review"; assignment_id: string }             // Lookdown: quiet re-route without halting
  | { kind: "halt"; target_id: string; checkin_seq: number };     // Cut: stakes halter hold; requires Dissent or release
```

- **Sealed Cross-Family Review (*Hanabi* Anti-Quarterbacking):** When `>= 2` cross-family reviewers inspect a candidate, neither sees the builder's prose `Handoff.summary` nor sibling verdicts until each commits `ReviewSealed { verdict_blake3 }`, followed by simultaneous `ReviewOpened` sorted by `cited_observed_ids.length`.
- **Hard Round Cap (`<= 3` rounds) & Forced Reservation Sink:** After round 3, reviewers may only `accept` or file a formal `Dissent`. Open `reservation` items appear on the approving human's `ApproveMerge` checklist, and **`>= 3` unretired reservations overlapping any `scope_glob` (counted across committed merges, immune to lease-renewal cursor-holding!)** gate new non-cleanup claims on that glob (`ClaimError::BoundaryStale`).

---

### 3.4 Component D — Resident `DomainLenses`, `BoundarySeams`, and Scored Forecasts (`~170 LOC`)
**Target Crates:** `crates/sig-ledger/src/claims.rs`, `crates/sig-programs/programs/veteran-domain-steward.ts`, `/Users/ember/dev/allgame/`

Gives persistent Tulip Residents consequential, non-sovereign work (*One Hour One Life* + *Dream Askew* Passable Lenses/Lures + *Kingdom* `Perspective` + *LambdaMOO* accountable/reversible stewardship):

1. **`PrincipalTenure::{Standing, Bounded { run_id }}`:** Distinguishes persistent Residents (`Standing`) from ephemeral Troupes (`Bounded`). Residents cannot mint `Decided` custody signatures, and Troupes cannot hold long-lived `BoundarySeam` stewardship.
2. **Passable `DomainLens` + Preflight `Lure` on `sig_touch`:** Residents register passable lenses (`scope_globs`, `lure_condition`, `seat_role: "perspective" | "touchstone"`). Their `EngagementJudge` stays quietly lurk-decayed until `sig_touch` overlaps `scope_globs`, returning the Resident's Lure to the Troupe (*"Invoke `@yue` preflight lens on `crates/sig-schema/**` for a blind `invoke_model` PG19 RLS audit"*).
3. **Tree-Sitter `BoundarySeam` Drift Counter & Forecast Calibration:** When a merge mutates exported symbols in `producer_globs` referenced by `consumer_globs` (`sig-vcs` symbol graph) without running the seam's consumer witness, `drift` increments (`0..=4`); at `4`, `ClaimTable` gates overlapping feature claims until reconciled. Before `RatifyPlan`, the steward Resident attaches a falsifiable `OutcomeForecast` scored automatically against post-landing `FactId<Observed>` telemetry; inaccurate stewards can have a lens reassigned by a single human `Decided` command (*Kingdom*'s Overthrow).

---

### 3.5 Component E — `<= 8` Active Scar Slots, Enumerated-Loss Capsules & Law Graduation (`~130 LOC`)
**Target Crates:** `crates/sig-cv/src/distill.rs`, `crates/sig-store`, `crates/sig-programs/programs/veteran-domain-steward.ts`

Cures context rot, hallucinated synonyms, and smoothed-over dissent (*Thousand Year Old Vampire* + *Oath: New Foundations* + *Dialect*):

1. **Hard Cap of `8` Active Scars per Repo:** Replaces `readOpenDeadEnds(..., {limit: 12})` tail-slicing with `8` explicit working slots (`~1.2 KiB` total, injected into every Troupe preflight pack per *GUMSHOE*'s core-clue rule). Inserting a 9th requires `compress_into`, `retire_to_archive`, or **`graduate_to_law`** (turning a recurring runtime failure into a `0`-token `.sig/programs/code-policy.ts` AST rule!).
2. **Rank-Preserving `ContinuityCapsule` with Enumerated Loss:** Written by the *consuming* Resident (never self-summarized by the builder!), carrying `observed: Vec<FactId<Observed>>`, `carried_dissent: Vec<FactId<Decided>>` (decider rejects any capsule that drops live dissent!), `dropped: Vec<DropRecord>` (explicitly naming what was forgotten and why), and a `Dialect` `glossary` (`live | evolved_to | buried`) preventing dead-term resurrection.

---

### 3.6 Proposed `OBLIGATIONS.md` Additions & LOC Budget (`14 -> 18` Rows, Within the 20-Row Gate)

| Proposed ID | Falsifiable System Invariant | Enforcing Seam | Refutation Check (`sig-sim` / Tooth) | Est. LOC |
|---|---|---|---|---|
| **OBL-15** | A `WishRecord` transitions to `Verified` only via `OriginTrust::VerifiedSandbox` `FactId<Observed>` receipts stamped after `landed_seq` with `test_def_modified == false` from principals holding zero claims on that Wish | `crates/sig-store/src/decider/` | Self-witnessing executor or pre-landing stamp workload must remain `LandedUnverified` | `~230` |
| **OBL-16** | `run_check` rejects unchanged `obstacle_fingerprint` cones without spawning a subprocess, and expedition stage tranches release unspent holds back to the Wish pool on `Give` or expiry (zero principal carry-over) | `crates/sig-exec`, `crates/sig-ledger` | Comment-only retry workload must return `UnchangedObstacle` at `$0` spend | `~180` |
| **OBL-17** | Every `SteerSignal::Halt` resolves within `checkin_seq` to a grounded `Dissent` or explicit release conserving its hold, and `ContinuityCapsule` adoption rejects if any live `Dissent` in `covers_seq_range` is omitted | `crates/sig-proto/src/dissent.rs`, `crates/sig-cv` | Halt-and-vanish workload and dissent-smoothing capsule workload must fail | `~210` |
| **OBL-18** | Active repo scars never exceed `8` slots without an explicit disposition (`compress`, `graduate`, `archive`), and `>= 3` unretired `Reservation`s or `drift == 4` on a `BoundarySeam` gate non-cleanup `ClaimCmd::Acquire` | `crates/sig-store`, `crates/sig-ledger/src/claims.rs` | 9th-scar insertion without disposition and 4-drift feature claim must reject | `~300` |

**Total Implementation Footprint:** **`~920 LOC`** across existing Rust crates, `sig-programs` TypeScript policies, and calm status pills inside the existing 4 Workspace HQ rooms — zero edits required until the active `sig-v2` verification tree is completely settled.
