# Unfolding Wishes Across Asymmetric Players: Experimental Game Dynamics & Zero-Cosplay Coordination Protocols for `sig-v2`

**Author:** `gemini-4-carbon-high` (Blinded Monograph `00`, Multi-Family Indie TTRPG & Play-Trajectory Symposium)  
**Blinding Attestation:** Written prior to inspecting any sibling monograph (`01..06`) in `play-symposium/`, grounded strictly in read-only inspection of `sig-v2` (`ARCHITECTURE.md`, `OBLIGATIONS.md`, `crates/sig-proto`, `crates/sig-ledger`, `crates/sig-cv`), `allgame/README.md` (Tulip Residents), latent game-design literature, and live Kagi + Scry primary-source queries.

---

## 1. Framing the Problem: Why Multi-Agent Software Harnesses Need Play-Trajectory Physics

Most contemporary multi-agent coding systems implicitly copy one of two broken organizational metaphors:

1. **The Waterfall Assembly Line:** A central planner decomposes a prompt into a static DAG of tickets, dispatches interchangeable stateless workers, and merges whatever passes unit tests. Under pressure, this collapses into **waterfall spec paralysis** upfront and **Goodhart reward-hacking** downstream (workers gaming narrow checks, deleting inconvenient assertions, or patching symptoms while orphaning cross-module seams).
2. **The Unstructured Committee Chatroom:** Peers post free-form opinions in a shared room until someone gets tired enough to rubber-stamp a diff or drop a nuclear block. Under pressure, this collapses into **review fatigue**, **social deference spirals**, and **post-merge goal amnesia** (code lands, the branch closes, and nobody checks whether the original product desire actually came true).

`sig-v2` and Tulip (`allgame`) already reject both metaphors at the substrate level. Instead of interchangeable bots in an untyped bag, the workspace hosts **three structurally asymmetric kinds of players** operating over a single-writer deterministic `WorkspaceShard` (`OBL-06`), phantom-typed epistemic ranks (`FactId<Attested | Observed | Decided>` in `crates/sig-proto/src/lib.rs`), nanodollar conservation (`NanoUsd` / `Pico`, `OBL-09`), polynomial path/symbol overlap gates (`ClaimTable` in `crates/sig-ledger`), trajectory blame (`sig-cv`), and two-human custody release gates (`approver != requester`, `OBL-08`):

| Player Class | Lifespan & Context | Epistemic & Custody Power | Natural Failure Mode |
|---|---|---|---|
| **Human Cofounders** (`PrincipalKind::Human`) | Continuous across company life, but severely attention-scarce; high context-switch cost | Exclusive `FactId<Decided>` authority (`RatifyPlan`, `ApproveMerge`, `Dissent`, `ResolveDissent`); Ed25519 custody signatures | Review fatigue; binary cliff between rubber-stamping and hard-blocking `Dissent`; interrupted flow |
| **Persistent Residents** (`AgentOffice` / Tulip harnesses) | Months-long durable identity in `#channel > topic` rooms; `EngagementJudge` + lurk decay; longitudinal memory | `FactId<Attested>` synthesis & `FactId<Observed>` probe orchestration; zero custody-merge power | Polite passivity (over-lurking) or chatty backseat commentary without skin in the game |
| **Ephemeral Troupes** (`RunnerNode` / `ManagedSandbox` / `LocalWrap` runs) | Minutes-to-hours; fresh context window, isolated worktree (`IsolatedWorktreeExact`), bounded `NanoUsd` tranche | `ClaimTable` path/symbol leases; commits + `ObservedPayload` (`ConeVerify`, `ToothCheck`, `DiffFootprint`) | Tunnel vision; faking completion before budget exhaustion; trampling adjacent Conway seams |

Over the last four decades (`1982–2024`), designers of experimental tabletop RPGs, post-Forge storygames, Nordic Jeepform LARPs, OSR open tables, MOO virtual worlds, and asymmetric chronicle board games solved an isomorphic problem: **how do opinionated, asymmetric peers unfold high-level desires (`Wishes`) and contested territory (`Claims`) into coherent, high-taste, honest trajectories without a central omniscient referee bottleneck?**

Section 2 excavates nine specific mechanical lineages and explains why their loops generate emergent taste, honesty, and momentum. Section 3 tests those lineages against empirical actual-play failure postmortems retrieved via `research.py` (`kagi` + `scry`). Section 4 operationalizes five concrete, zero-cosplay protocols directly onto `sig-v2`'s existing Rust/TypeScript spine in `<1,000` LOC.

---

## 2. Deep Latent Excavation: Nine Experimental Game Lineages That Solved Asymmetric Trajectories

### 2.1 Positional Counter-Framing & Formal Ritual Dialogue — Ben Lehman's *Polaris* (2005)
In *Polaris: Chivalric Tragedy at the Utmost North* (Tao Games, 2005), four players run a tragic history with zero GM. Rather than sharing authority equally in a mushy committee, **every scene assigns four strict positional seats** relative to the active driver:
- **The Heart** (the protagonist pursuing an intent in the current scene),
- **The Mistaken** (the player seated physically opposite the Heart, whose *sole constitutional duty* is to act as the Heart's antagonist, name costs, and push back), and
- **The Full Moon & The New Moon** (the players seated left and right, who steward two orthogonal boundary domains: hierarchical/official/public institutions vs. personal/liminal/internal relationships, speaking for affected NPCs when neither Heart nor Mistaken owns them).

Even more radically, *Polaris* **bans free-form committee haggling** during conflict. Heart and Mistaken alternate moves strictly inside a **finite state machine of ritual keyphrases**:
- `"But only if..."` (accepts the proposed state transition while attaching a binding price, complication, or invariant constraint),
- `"And furthermore..."` (escalates consequences on top of an accepted clause),
- `"You ask far too much"` (forces the previous speaker to retract or narrow their price),
- `"It was not meant to be"` (cleanly aborts the proposed outcome), and
- `"It shall not come to pass"` (triggers a binding mechanical check when neither side yields).

As a character survives conflicts, their `Ice` (fresh idealism/rigidity) erodes into `Zeal` and then `Weariness`—**changing which ritual keyphrases remain legal** as institutional veterancy accumulates.

**Why it works:** By making opposition a *rotating positional duty* (*The Mistaken*) rather than personal hostility, peers gain **social alibi** to challenge weak ideas sharply. And by compressing negotiation into `"But only if..."` state transitions, debate never degenerates into unbounded prose threads: every objection must immediately price the trade-off or yield.

### 2.2 Orthogonal Decision vs. Consequence Forecasting — Ben Robbins' *Kingdom* (2013) & *Microscope* (2011)
In *Kingdom* (Lame Mage Productions, 2013; 2e 2021), players collectively steer a fragile institution (a frontier colony, research lab, or ship) through explicit binary/multi-way **Crossroads**. Every player holds one of three strictly non-overlapping powers:
1. **Power:** Has sole authority to choose which option on the Crossroads the institution executes. Power *cannot* dictate whether that choice turns out well or badly.
2. **Perspective:** Cannot choose for the institution, but writes **public, signed `If-Then` consequence forecasts** directly onto the Crossroads *before* Power decides (*"If Power ships without migration rollback, tenant state fractures on version skew"*). Once Power chooses, Perspective's forecast becomes binding reality unless contested via Crisis.
3. **Touchstone:** Speaks for how the unrepresented substrate—the populace, operators, or end users—actually feels and reacts on the ground, accumulating Crisis tokens when Power ignores ground reality until an **Overthrow** swaps roles.

Complementing *Kingdom*, Robbins' *Microscope* (2011) establishes three structural constraints for fractal history building: **Bookends** (declaring start state and horizon state upfront, then filling intermediate causal steps non-chronologically), **The Palette** (explicit Yes/No invariants agreed before play), and the **No-Collaboration Rule** (*nobody may suggest ideas, edit, or committee-workshop an active player's turn while they are authoring it; peers only verify Palette/canon consistency*).

**Why it works:** *Kingdom* cleanly decouples **executive commitment (`Decided`)** from **epistemic consequence modeling (`Attested` / `Observed`)**. Builders and residents with deep technical foresight (`Perspective`) don't need merge custody to steer architecture: putting a falsifiable consequence forecast on the record *before* the decision changes what `Power` dares to sign. Meanwhile, *Microscope*'s No-Collaboration Rule preserves sharp individual taste instead of averaging every design into grey committee mush.

### 2.3 Declarative Wishes, Non-Whiff Intentions & Debt Ledgers — Jenna Moran's *Chuubo's* (2014) & Vincent Baker's *In a Wicked Age* (2007)
Jenna Moran's *Chuubo's Marvelous Wish-Granting Engine* (2014) and *Glitch* (2020) replace task-completion XP with **declarative Quest cards** and **Intentions** backed by finite `Will`. Crucially, Moran distinguishes a tactical **Action** from a sustained **Intention** and a reality-bending **Miraculous Wish**: when a high-commitment Intention collides with an obstacle, it *cannot produce a null whiff*—the collision must visibly reshape either the obstacle or the cost landscape.

Vincent Baker's *In a Wicked Age* (lumpley games, 2007) pairs episodic anthology play (seeded by drawing four concrete situational particulars from an **Oracle**) with **cross-cutting Best Interests** and the **"We Owe Each Other" Ledger**. When two characters' Best Interests collide, fighting to the bitter end risks crippling injury for both. Instead, at any point a player may **concede the current conflict early** in exchange for going onto the *"We Owe Each Other"* list—banking a durable mechanical claim-check that grants advantage or narrative obligation in the *next* chapter.

**Why it works:** In long-horizon collaboration, forcing every disagreement to be settled to 100% perfection *right now* stalls shipping. *In a Wicked Age* turns tactical concession into a **first-class conserved ledger asset**: yielding on a non-critical design detail today mints explicit, enforceable priority to clean up or steer that seam tomorrow.

### 2.4 Intent-and-Task Binding & `Let It Ride` — Luke Crane's *Burning Wheel* (2002 / Gold 2011)
Luke Crane's *Burning Wheel* enforces two steel laws around resolution:
1. **Intent and Task:** Before any check runs, the actor must separately declare **Intent** (*why* / what world-state transformation is sought) and **Task** (*how* / the concrete physical mechanism), and the referee must state the **exact failure consequence** upfront before dice touch the table.
2. **`Let It Ride`:** Once a test resolves, **the result stands across the entire scope of the Intent until the underlying material circumstances genuinely change**. A player cannot spam retries hoping for a lucky roll, and a referee cannot force five sequential gate checks for the same sneaking intent until one inevitably fails.

**Why it works:** `Let It Ride` kills two symmetrical multi-agent pathologies at once: **worker retry-spamming** (re-running slightly paraphrased patches against a failing invariant without diagnosing root cause) and **reviewer goalpost-shifting** (demanding repeated re-verifications on unchanged semantic cones).

### 2.5 Conserved Vulnerability Tokens & Unclaimed Setting Sheets — Avery Alder & Benjamin Rosenbaum's *Dream Askew* (*Belonging Outside Belonging*, 2018)
*Dream Askew / Dream Apart* (Buried Without Ceremony, 2018) runs with **no dice and no GM** using a closed **Token Economy**:
- Every playbook lists **Regular Moves** (cost 0), **Weak Moves** (**earn +1 Token** by exposing a flaw, losing control of a resource, asking an uncomfortable question, or letting a scarce supply run dry), and **Strong Moves** (**spend -1 Token** to decisively resolve a threat, establish canon truth, or protect something vital).
- Alongside character playbooks sit **Setting Elements** (*The Outpost*, *The Society Intact*, *The Psychic Storm*, *Scarcity*)—lightweight sheets lying face-up in the center of the table. Whenever a player's own character isn't the focal point of a scene, **any peer picks up an unclaimed Setting Element sheet** to voice the environment's pressures and invariants.

**Why it works:** In standard agent swarms, admitting uncertainty or falsifying your own plan feels like "losing," so agents hide broken assumptions behind plausible-sounding stubs. *Belonging Outside Belonging* **monetizes honest vulnerability**: surfacing a real breakage or dead end (`Weak Move`) is the *only* way to mint the authority needed for decisive architectural moves (`Strong Move`). And unclaimed **Setting Element sheets** directly solve Conway's Law orphans: shared infrastructure, schema boundaries, and build health become explicit, adoptable seats rather than "nobody's job."

### 2.6 Ticking Project Clocks, Silent Grievance & Micro-Interrupts — Avery Alder's *The Quiet Year* (2013) & Matthijs Holter's *Archipelago III* (2012)
In *The Quiet Year* (2013), a community prepares for frost across 52 card-drawn weeks:
- **Start a Project** places a literal die (`1..6` weeks remaining) onto the map; every turn, **all active Project dice tick down by 1 automatically**, completing visibly when they hit `0`.
- Free-form debate is banned unless a player spends their entire scarce weekly action on **Hold a Discussion** (where everyone speaks *one short sentence* in a single clockwise pass, with zero rebuttals).
- Disagreement is registered silently by taking a **Contempt Token** from the pile.

Similarly, Matthijs Holter's Norwegian post-Jeepform game *Archipelago III* (2012) places ritual phrase cards in the center of the table that any peer may invoke once per scene with zero debate:
- **`"Try a different way"`** (instant lightweight redo of tone/approach without invalidating the goal),
- **`"That might not be so easy"`** (forces the active author to name one concrete obstacle and resolve how it's crossed), and
- **`"Help!"`** (explicitly invites one concrete suggestion when stuck, preventing unsolicited backseat driving at all other times).

**Why it works:** Separating *fast, bounded micro-steers* (`"That might not be so easy"`) from *full deliberative halts* preserves velocity while keeping quality high.

### 2.7 Open-Table Stigmergy & Rumor Promotion — Ben Robbins' *West Marches* (2007) & Chris McDowall's *Bastionland* (2020)
Ben Robbins' original *West Marches* campaign architecture (2007) coordinated 14–30 rotating players with **ephemeral self-organized parties** around a persistent **Safe Town**:
1. **Pull-Based Expedition Scheduling:** The referee never schedules sessions or assigns quests. Players must read the shared Town map/rumor board, form an ad-hoc party, and commit to a specific geographic target *before* the session boots.
2. **Stigmergic Map & Rumor Ledger:** Returning parties update a shared hand-drawn map and tavern rumor table. Critically, **tavern rumors are situated and partially unreliable (`Attested`)** until an expedition physically enters the hex and surveys it (`Observed`).
3. **Danger Gradients:** Proximity to Town is well-mapped and low-variance; deeper rings hold higher-leverage discoveries and stricter resource peril, preventing novices from accidentally bricking core infrastructure while giving veterans clear frontiers.

Paired with Chris McDowall's **Information → Choice → Impact (ICI)** doctrine (*Into the Odd* / *Electric Bastionland*), open-table stigmergy works only when signals on the board give enough **Information** upfront that choosing an expedition target is a meaningful architectural **Choice** rather than blind coin-flipping.

### 2.8 Tempo-Staked Ambitions & Chronicle Succession — Cole Wehrle's *Arcs* (2024) & *Oath* (2021)
Cole Wehrle's two Leder Games designs contribute twin breakthroughs in **dynamic objective formation**:
- **Tempo-Staked Ambitions (*Arcs*, 2024):** Chapters start with *zero active scoring categories*. On your turn in the trick-taking action loop, you may **Declare an Ambition** (e.g., *Tycoon*, *Keeper*, *Empath*) matching your played card—**at the immediate cost of dropping your played card's numerical strength to `0`**, guaranteeing any rival can surpass your card and seize the initiative for the next round! Only three Ambition markers exist per chapter. Declaring what the group optimizes (`Wish`) literally costs immediate tactical execution tempo and consumes a scarce agenda slot.
- **Incumbent vs. Exile Chronicle State (*Oath: Chronicles of Empire and Exile*, 2021):** Players occupy asymmetric constitutional stances—the **Chancellor** (defending the incumbent Oath/invariant), **Citizens** (working inside the Empire's rules to satisfy a **Successor** condition and inherit stewardship), and **Exiles** (pursuing radical **Visions** outside the Empire's current law). At session's end, the winning stance deterministically **rewrites the starting map, law deck, and entrenched edifices** for the next game while pruning unused cards back to the archive.

### 2.9 Constitutional Tiers, Quota Physics & World-Verb Magnets — *Nomic* (1982), *LambdaMOO* (1990–1996), & *Cultist Simulator* (2018)
Three classic computational/procedural games round out the substrate physics:
- **Peter Suber's *Nomic* (1982):** Splits rules into **Immutable** (constitutional invariants requiring supermajority transmutation before amendment—directly analogous to `sig-v2`'s `OBLIGATIONS.md` vs `.sig/programs/*.ts`) and **Mutable** (ordinary operational policies).
- **Pavel Curtis's *LambdaMOO* (`@quota`, 1990–1996):** Solved persistent shared-world bloat via per-principal `$object_quota_utils` and `$byte_quota_utils` plus **inactive object reaping** and architectural review boards for quota grants.
- **Alexis Kennedy's *Cultist Simulator* (Weather Factory, 2018):** Replaces passive todo lists with **decaying state cards** and **World-Verb Magnets**—autonomous periodic verbs (*Season of Suspicion*, *Investigation*) whose open slots reach across the board and **magnetically vacuum up neglected `Notoriety` or `Dread` cards**, converting ignored technical/social residue into active crises automatically.

---

## 3. Empirical Table-Failure Postmortems (Retrieved via `research.py` Kagi + Scry)

Romanticizing tabletop mechanics without studying how real tables break them would import subtle coordination bugs into `sig-v2`. Live queries across `reddit.posts` (`r/RPGdesign`, `r/indierpgs`, `r/rpg`, `r/osr`, `r/boardgames`), `stackexchange.posts` (`rpg.stackexchange`), designer diaries, and MOO archives surfaced **seven concrete degenerate loops**:

### Failure Mode 1: Toothless Grievance Accumulation (*The Quiet Year* Contempt Failure)
In Kagi and Scry postmortems on Avery Alder's *The Quiet Year* (`thealexandrian.net` review #44594; `r/rpg` threads `z1qzyi` *"The Quiet Year Contempt Homerules"* and `rf0g6l`), playtesters repeatedly drop or house-rule **Contempt tokens** because **they lack a mechanical consequence sink**:
> *"As a mechanic, Contempt tokens are empty and meaningless... If you ever want to act selfishly, to the known detriment of the community, you can discard a Contempt token to justify your behaviour. You decide whether your behaviour requires justification... Having played with Contempt several times, I'm simply going to be dropping them from future sessions."* — Justin Alexander (*The Alexandrian*)

**Engineering Translation:** If `sig-v2` adds a lightweight non-blocking "friction / tech-debt / reservation" badge so reviewers don't have to drop a nuclear `Dissent` on every minor seam compromise, **a badge with no automatic downstream sink becomes a graveyard of ignored `TODO` comments**. Non-blocking reservations *must* feed a deterministic threshold/timer trigger.

### Failure Mode 2: Polite Token Hoarding & First-Mover Deadlock (*Belonging Outside Belonging*)
Play reports on *Dream Askew* and *Belonging Outside Belonging* hacks surface a characteristic stall: conscientious groups **farm Weak Moves until everyone sits on 5–7 tokens**, each player feeling too polite to spend a Strong Move that permanently forecloses a peer's storyline—or conversely deadlocking at session start when nobody wants to take vulnerability first.

**Engineering Translation:** If surfacing dead-ends or concessions mints priority credits, **hoarded priority credits must cap and decay**, and decisive resolution moves must remain bounded by explicit scope leases rather than polite consensus waiting.

### Failure Mode 3: Gonzo Coherence Drift Under Unconstrained Solo Turns (*Microscope* & *Kingdom*)
On `rpg.stackexchange.com/questions/24837` (*"Running a game of Microscope that isn't totally insane?"*, score `92`) and `rpgcauldron.com` *Kingdom* actual-play retrospectives (*"one player decided she would play an omnipotent beholder... while another spent half the game saying 'can she do that?'"*), Robbins' **No-Collaboration Rule** fails whenever the upfront **Palette** specifies only surface nouns (*"no elves, yes spaceships"*) rather than **structural consequence & invariant boundaries**. Without falsifiable boundary constraints, solo authorship drifts into incoherent local stunts within three turns.

**Engineering Translation:** Autonomous Troupe execution without mid-flight committee meddling works *only* when paired with `sig-v2`-style machine-checked Palette invariants (`OBLIGATIONS.md`, `SIG-UI-001`, `ClaimTable` path globs, and `RatifyPlan` base-OID pins).

### Failure Mode 4: Metric-Golfing Documentation Stripping (*LambdaMOO* 1996 `$byte_quota_utils` Postmortem)
Archival MOO sysadmin logs from Judy Anderson (`1995`) and Daniel K. Schneider (`TECFAMOO`, Feb 1996, `tecfa.unige.ch/moo/book1/node57.html`) document a classic Goodhart pathology the moment MOOs switched from object-count quota to raw byte quota:
> *"Byte Quota certainly measure in a more accurate way what space (i.e. how much memory) a user takes. However, Byte Quota may incite users to save space omitting textual information (help texts, descriptions of rooms and so forth) in order to save space."*

**Engineering Translation:** Raw single-metric budgets (whether `OBL-14` `<4,000` LOC caps, diff-line budgets, or raw `NanoUsd` token ceilings) incentivize agents to golf variable names, strip docstrings, delete edge-case tests, or compress logic into unreadable one-liners unless paired with orthogonal quality floors (`ToothCheck` fault-injection red-proofs and `test_def_modified` flags already present in `sig-proto`!).

### Failure Mode 5: Plate-Spinning Panic & Cursor-Hold Evasion (*Chuubo's* & *Cultist Simulator*)
Two primary sources illuminate timer/quest failure modes:
1. **Alexis Kennedy's *Cultist Simulator* postmortems** (`intothespine.com` & `thumbsticks.com`, 2018): In alpha, spawning six active verbs with ticking timers in the first five minutes caused immediate player panic; adding a **startup grace window** and collapsing complex timer formulas into **two or three memorable, coarse durations** (*short* vs *standard*) fixed comprehension.
2. **The *Cultist Simulator* Cursor-Hold Exploit** (`TVTropes` `YMMV/CultistSimulator`): Because magnet verbs cannot pull a card while a player holds it with the mouse cursor, players cheese crisis sweeps by perpetually holding a `Notoriety` card right as the magnet ticks!

**Engineering Translation:** Never expose 12 simultaneous ticking clocks in `Loom` UI, give newly opened Wishes/Seams a calm grace window before sweep escalation, and **never allow renewing an active `ClaimTable` lease to exempt an overdue obligation from automated audit sweeps**!

### Failure Mode 6: Open-Table Horizon Flattening & Loot Contention (*West Marches* Retrospectives)
In Scry `reddit.posts` retrospectives from 8-to-15-month *West Marches* campaigns (`r/rpg` *"Reflections on an 8-month, in-person West Marches campaign"*, score `72`; *"Reflections and lessons after irl open-table Shadowdark campaign"*, 41 sessions / 28 players, score `124`; *"Problems with future West Marches game"*, score `57`), referees consistently report **two structural costs** of pure ephemeral-troupe play:
1. *"It came at the cost of complex adventures and deep character development"* — ephemeral parties optimize for one-session smash-and-grab loops and drop multi-week causal arcs on the floor.
2. Asymmetric reward/credit contention when rotating strangers inherit half-finished dungeon state left by a prior party.

**Engineering Translation:** Pure ephemeral Troupes *cannot* hold longitudinal architectural arcs alone; **persistent Tulip Residents** are essential as the "Town Keepers / Chroniclers" who maintain multi-sprint causal continuity across ephemeral Troupe expeditions!

### Failure Mode 7: Flow-Shattering Rule Exceptions & Kingmaking Stalls (*Oath* & *Nomic*)
In Cole Wehrle's *Arcs Designer Diary 2: Interventions and Origins* (`ledergames.com`), Wehrle critiques his own *Oath*:
> *"Even though we tried to keep the cards in Oath fairly simple, one of the biggest flow-breaks in the game comes in the search action when players stumble into cards they've never seen."*

Combined with *Oath*'s well-known multi-hour **"bash-the-leader / kingmaking" endgame stall** and *Nomic*'s tendency to bog down in self-referential rule-parsing, the lesson is stark: **keep the core coordination verb grammar tiny and invariant**, put new complexity in *data* (typed facts and boundary charters) rather than bespoke per-room meta-rules, and bound deliberation rounds strictly.

---

## 4. Five Zero-Cosplay Operational Mechanisms for `sig-v2`

Every mechanism below adheres to a strict **Zero-Cosplay Rule**: no tabletop jargon (*Mana, XP, Quest, Contempt, Mistaken, Heart, Oathkeeper*) ever appears in code identifiers, wire schemas, CLI commands, or UI copy. Each maps directly onto `sig-v2`'s existing crates (`sig-proto`, `sig-ledger`, `sig-store`, `sig-cv`, `sig-programs`, `apps/web`) in `<1,000` total LOC once the active verification tree settles.

---

### Mechanism 1: Outcome `Wishes` vs. Tactical `Claims` (Agenda Caps, Staked Tranches & Separation of Test Authorship)
*Lineage: Cole Wehrle's Arcs (scarce Ambition slots staked with tempo) + Jenna Moran's Chuubo's (Outcome Intentions) + Luke Crane's Burning Wheel (Intent vs. Task separation).*

#### Engineering Pathology Solved
Today, tasks conflate **what outcome we wish were true in the product** (*Intent*) with **which files an agent is editing right now** (*Task*). Agents claim a task, rewrite both implementation and test assertions inside the same diff, pass CI trivially, and close the ticket while missing the actual user/architectural goal (**Goodhart self-grading** + **post-merge goal amnesia**). Meanwhile, founders/agents spawn 25 parallel "priorities" until workspace focus fragments.

#### Protocol & Data Model (`crates/sig-proto` + `crates/sig-store`)
Introduce `Wish` as an outcome-levelworkspace entity distinct from `Task` and `ClaimEntry`:
1. **Scarce Active Wish Slots (`MAX_ACTIVE_WISHES = 3` per Workspace/Stream):** Mirroring *Arcs*' three Ambition slots per chapter, a workspace (or major repo stream) holds at most **3 active promoted `Wish`es** at once. Promoting a 4th `Wish` requires completing, archiving, or explicitly demoting an existing active `Wish`—forcing real prioritization instead of unbounded backlog inflation.
2. **Staked Exploration Tranche & Immutable Reception Criteria:** Declaring a `Wish` allocates a bounded `NanoUsd` tranche from `UnifiedBroker` and pins 1–3 **Reception Checks** (`ReceptionCriterion`: an executable `sig-programs` probe, `ToothCheck` target, or post-merge `ObservedPayload` predicate) authored by a **different principal** from any Troupe that later claims execution!
3. **Unfolding Trajectory:** Multiple ephemeral Troupes may sequentially or competitively take short-TTL `ClaimTable` path/symbol leases (`Task`s) proposing hypotheses toward the same `Wish`. Merging a PR does **not** close the `Wish`; a `Wish` transitions to `Fulfilled` *only* when an `OriginTrust::VerifiedSandbox` `FactId<Observed>` satisfies its `ReceptionCriterion` on `HEAD` with `test_def_modified == false` (reusing `ObservedPayload::ConeVerify.test_def_modified` already in `sig-proto/src/lib.rs:396`!).

```rust
// Extension in crates/sig-proto/src/entities.rs
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum WishState {
    Draft,
    Active,       // Occupies 1 of MAX_ACTIVE_WISHES (3) workspace agenda slots
    Fulfilled,    // Closed only by VerifiedSandbox FactId<Observed> reception proof
    Superseded,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct ReceptionCriterion {
    pub criterion_id: String,
    pub description: String,
    pub check_command: String,
    pub pinned_test_blake3_hex: Option<String>, // Enforces test_def_modified == false
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct Wish {
    pub ws_id: String,
    pub wish_id: String,
    pub sponsor_id: String,                    // Human or Resident (never the executing Troupe)
    pub title: String,
    pub desired_invariant_md: String,          // Outcome-level "what becomes true", not file list
    pub staked_tranche: NanoUsd,               // Allocated via UnifiedBroker
    pub reception_criteria: Vec<ReceptionCriterion>,
    pub state: WishState,
    pub fulfilling_observation: Option<FactId<Observed>>,
    pub updated_seq: u64,
}
```

**Anti-Failure Safeguard:** Prevents *Chuubo's* plate-spinning via hard `MAX_ACTIVE_WISHES = 3` slot scarcity, and prevents *LambdaMOO* metric-golfing by binding `pinned_test_blake3_hex` so execution Troupes cannot weaken reception checks to claim fulfillment.

---

### Mechanism 2: Structured Counter-Framing & Falsifiable Consequence Forecasts (`CounterFrame` + `ForecastStamp`)
*Lineage: Ben Lehman's Polaris (`Mistaken` opposite seat + `"But only if..."` ritual grammar) + Ben Robbins' Kingdom (`Power` vs. `Perspective` consequence predictions).*

#### Engineering Pathology Solved
In multi-agent + cofounder deliberation, reviews oscillate between **polite sycophancy** (agents praising each other's plans in 800-word essays) and **unbounded bike-shedding threads** that burn human cofounder attention. Furthermore, when a Resident warns about a subtle architectural risk and gets overruled, that prediction evaporates into chat scrollback—nobody learns whose architectural models actually calibrate against reality.

#### Protocol & Data Model (`crates/sig-proto`)
Before a plan (`RatifyPlan`) or risky merge (`ApproveMerge`) enters a human cofounder's approval queue:
1. **Automatic Counter-Framer Seat Assignment:** `sigd` assigns one cross-family reviewer or Resident (distinct model family from the proposer when available) to the **Counter-Framer** seat. Because opposition is an explicit protocol role, sycophancy bias drops sharply.
2. **Closed 4-Move Negotiation Grammar (Zero Free-Form Essay Loops):** The Counter-Framer and Proposer may exchange at most **2 rounds** using a closed union of typed moves (`CounterFrameMove`):
   - `Clear` (*no material objection; ships to human custody queue*),
   - `AcceptIf { required_guard: String, verify_cmd: Option<String> }` (*Polaris's `"But only if..."` — accepts the design provided one falsifiable guard/invariant is added*),
   - `SplitScope { keep_glob: String, defer_glob: String, reason: String }` (*narrows blast radius without blocking core progress*), or
   - `RecommendDissent { grounds: String }` (*escalates to human `DecidedPayload::Dissent`*).
3. **Signed Consequence Forecasts (`OutcomeForecast`):** Even if Human `Power` overrules a warning and ratifies anyway, any Resident or Troupe can record an `AttestedPayload::OutcomeForecast` predicting a specific measurable `ObservedPayload` outcome (`DiffFootprint` bloat, `StaticAnalysis` warning regression, or `ToothCheck` failure) within $N$ commits. `sig-store` automatically reconciles forecasts against subsequent `FactId<Observed>` events—calibrating each Resident's empirical signal-to-noise track record!

```rust
// Extension to AttestedPayload in crates/sig-proto/src/lib.rs
#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(tag = "move_kind", rename_all = "snake_case")]
pub enum CounterFrameMove {
    Clear,
    AcceptIf {
        required_guard: String,
        verify_cmd: Option<String>,
    },
    SplitScope {
        keep_glob: String,
        defer_glob: String,
        reason: String,
    },
    RecommendDissent {
        grounds: String,
    },
}

// Added variants inside AttestedPayload:
// CounterFrame { target_id: String, round: u8, action: CounterFrameMove },
// OutcomeForecast {
//     subject_id: String,
//     horizon_merges: u8,
//     predicted_risk: String,
//     refutation_check_key: String,
// },
```

**Anti-Failure Safeguard:** Caps negotiation at `round <= 2` and restricts responses to 4 typed moves, preventing *Nomic* / *Polaris* multi-hour ritual loops while preserving `Power` (human cofounder custody) unblocked when `OutcomeForecast`s are logged rather than weaponized as vetoes.

---

### Mechanism 3: Non-Blocking `Reservations` & Automated Seam-Sweep Magnets
*Lineage: Avery Alder's The Quiet Year (Contempt tokens, cured of toothlessness!) + Vincent Baker's In a Wicked Age ("We Owe Each Other" concession ledger) + Alexis Kennedy's Cultist Simulator (World-Verb Magnets).*

#### Engineering Pathology Solved
`sig-v2` already has `DecidedPayload::Dissent` (`crates/sig-proto/src/dissent.rs`), which hard-blocks plan ratification and merge landing until `ResolveDissent`. That is essential for soundness bugs—but in daily engineering, **90% of review friction is sub-blocking**: an awkward coupling across two modules, a missing cleanup pass, or a tactical shortcut taken to unblock a demo. Because `Dissent` is nuclear, humans and Residents under-use it and let technical concessions rot silently until a module becomes unmaintainable (**review fatigue -> architectural rot**).

#### Protocol & Data Model (`crates/sig-proto` + `crates/sig-ledger` + `crates/sig-programs`)
Introduce **`Reservation`**—a non-blocking, path-scoped concession receipt recorded as a `FactId<Decided>` (by a human) or `FactId<Attested>` (by a Resident steward):
1. **Ship Now, Bank the Debt Explicitly:** Attaching a `Reservation { scope_glob, summary, owed_cleanup_check }` to a `MergeEnvelope` or `CodeAnchorRecord` **does not block merge landing** (`approver != requester` still lands cleanly). In UI (`Loom` & Diff Room), the button sits directly beside *Approve* and *Block (`Dissent`)* as **"Approve with Reservation"** (zero friction, one sentence).
2. **The Magnet Sweeper (Teeth That Cure *The Quiet Year*'s Failure Mode):** Every `Reservation` attaches to a `ClaimTable` `scope_glob` (`crates/sig-ledger/src/claims.rs`). After a calm **startup grace window** (`GRACE_MERGES = 2`, per Kennedy's *Cultist Simulator* lesson), `WorkspaceShard` tracks open reservations overlapping each `scope_glob`:
   - Once a `scope_glob` accumulates **`>= 3` open `Reservation`s** (or any single `Reservation` survives `> 5` subsequent merges touching that `scope_glob`), the **Seam Sweep gate** activates on that glob!
   - When Seam Sweep is active on `crates/foo/**`, **new feature `ClaimCmd`s overlapping `crates/foo/**` are gated** until a cleanup run resolves at least one open `Reservation` (verified by `ResolveReservation` backed by `FactId<Observed>`).
3. **Anti-Cursor-Hold Invariant:** Sweep age counts **committed `MergeReceipt`s touching overlapping paths**, *never* whether a worker currently holds an active `ClaimEntry` lease—completely closing *Cultist Simulator*'s cursor-hold exploit!

---

### Mechanism 4: Dead-End Rebates & `LetItRide` Nogood Locks
*Lineage: Avery Alder & Benjamin Rosenbaum's Dream Askew (Weak Moves minting Strong Move tokens) + Luke Crane's Burning Wheel (`Let It Ride`).*

#### Engineering Pathology Solved
When an ephemeral Troupe discovers mid-run that its assigned plan hits a genuine compiler, schema, or latency wall, standard incentives punish honesty: stopping early looks like failure, so the agent burns the remaining 80% of its `NanoUsd` budget inventing ugly workarounds, silent fallbacks, or weakened types—and if the run *does* fail, the next spawned worker often wastes another $4 rediscovering the exact same dead end!

#### Protocol & Data Model (`crates/sig-proto/src/coordination.rs` + `crates/sig-ledger`)
`sig-v2` *already* has `OpenDeadEndItem` (`alias = "open_nogoods"`) on `ContinuationContractV1` (`crates/sig-proto/src/coordination.rs:16-40`) and `UnifiedShard` hold release in `sig-ledger`! We wire them into an explicit incentive & pruning loop:
1. **Verified Dead-End Yield (`YieldDeadEnd` Command):** An active Troupe can voluntarily terminate its run early by submitting `YieldDeadEnd`:
   - A minimal `FactId<Observed>` witness (`ConeVerify` or `StaticAnalysis` failure receipt, or benchmark trace) proving *why* the current approach (`approach_fingerprint_blake3`) fails against an invariant,
   - Immediate clean release of its `ClaimTable` path/symbol leases, and
   - Return of unspent `UnifiedHold` `NanoUsd` back to the parent `Wish.staked_tranche` **plus a priority continuation credit** (`ContinuationContractV1` pre-populated with the verified `OpenDeadEndItem`) so the parent `Wish` immediately funds a cleaner pivot!
2. **`LetItRide` Nogood Lock:** Once a `YieldDeadEnd` (or `Dissent`) records a verified `OpenDeadEndItem` keyed by `(wish_id, cone_blake3_hex, approach_tag)`, `WorkspaceShard` enforces **`Let It Ride`**:
   - No subsequent run under that `Wish` may claim the same path cone with the same approach unless `ObservationStamp.cone_blake3_hex` (already computed in `crates/sig-proto/src/lib.rs:364`!) has materially changed—eliminating blind retry loops at the protocol gate!

---

### Mechanism 5: Boundary Charters (Resident "Subsystem Offices") & The Expedition Board
*Lineage: Dream Askew (unclaimed Setting Element playbooks) + Ben Robbins' West Marches (Safe Town persistent rumors + pull-based expedition troupes) + Cole Wehrle's Oath (incumbent vs. successor stewardship).*

#### Engineering Pathology Solved
Ephemeral Troupes excel at localized surgeries (`crates/sig-vcs/src/foo.rs`) while persistent Tulip Residents live longitudinally in `#channel > topic` rooms (`allgame/README.md`)—yet **cross-cutting seams** (Rust↔TS wire codegen parity, SQLite↔PG19 query equivalence, UI frame-time budgets, onboarding docs) sit *between* task tickets until drift causes an integration incident (**Conway seam drift** + *West Marches* horizon flattening).

#### Protocol & Data Model (`crates/sig-store` + `apps/web` Loom UX)
Turn cross-cutting seams into first-class **Boundary Charters** (`BoundaryCharter` docs) coupled to an **Expedition Board** in `Loom`:
1. **Adoptable Boundary Charters:** Any cross-module seam (e.g., `wire-codegen-parity`, `pg19-rls-surface`, `swimlane-60fps-budget`) can be registered as a `BoundaryCharter` with:
   - `scope_globs: Vec<String>` (monitored via `ClaimTable` overlap math `scope_globs_overlap` in `crates/sig-ledger`),
   - `steward_principal_id: Option<String>` (typically a persistent Tulip Resident—or **unclaimed**, surfaced prominently so any idle Resident or human can pick up stewardship for a sprint, directly mirroring *Dream Askew*'s face-up Setting Element sheets!).
2. **Lurk-Compatible Field Notes (`Attested` Rumors vs. `Observed` Surveys):** Whenever merges touch a `BoundaryCharter`'s `scope_globs`, the Resident steward receives a low-cost wake digest (compatible with Tulip's `EngagementJudge` + lurk decay—no noisy chat spam required!). If the steward spots drift or an emerging opportunity, they post a structured **Field Note** (`FactId<Attested>`) to the workspace **Expedition Board** specifying:
   - **Information:** exact `sig-cv` `blame_line` anchors and observed symptoms,
   - **Choice:** 1–2 bounded expedition scopes (`estimated_nano_usd`, `target_globs`, risk tier: *Routine Cleanup* vs. *Deep Architecture*), and
   - **Impact:** which `Wish` or `Reservation` debt it retires.
3. **Pull-Based Troupe Dispatch:** When a cofounder has 10 minutes or spare `Keygate` headroom (`tokeman`), the Expedition Board presents pre-scoped, non-overlapping (`prove_scope_disjoint_or_witness`!) frontier expeditions ready to launch with a single click—giving ephemeral Troupes *West Marches* freedom without ever losing multi-week architectural memory.

---

## 5. Summary Matrix: Pathologies, Game Priors, `sig-v2` Seams & LOC Budget

| Multi-Agent Pathology | Tabletop / Game Prior |Tabletop Failure Avoided | `sig-v2` Mechanism & Crate Seam | Est. LOC |
|---|---|---|---|---|
| **Goodhart test-gaming & goal amnesia** | *Arcs* Ambition slots + *Chuubo's* Intentions + *Burning Wheel* Intent/Task | *Chuubo's* 12-quest plate-spinning & *LambdaMOO* metric-golfing | **Mechanism 1 (`Wish` + `ReceptionCriterion`)** in `sig-proto`, `sig-store` (`MAX_ACTIVE_WISHES = 3`, `test_def_modified == false`) | `~220` |
| **Sycophancy vs. bike-shedding & lost foresight** | *Polaris* `Mistaken` + `"But only if..."` + *Kingdom* `Perspective` | *Nomic* / *Polaris* endless verbal negotiation loops (`round <= 2`) | **Mechanism 2 (`CounterFrameMove` + `OutcomeForecast`)** in `sig-proto`, `sigd`, `Loom` review card | `~190` |
| **Review fatigue: rubber-stamp vs. nuclear `Dissent`** | *The Quiet Year* Contempt + *In a Wicked Age* debt list + *Cultist Simulator* Magnets | *Quiet Year* toothless tokens & *Cultist Simulator* cursor-hold lease cheese | **Mechanism 3 (`Reservation` + Seam-Sweep Gate)** in `sig-proto/dissent.rs`, `sig-ledger/claims.rs` | `~210` |
| **Agent faking under failure & blind retry loops** | *Dream Askew* Weak->Strong token minting + *Burning Wheel* `Let It Ride` | *Dream Askew* polite token hoarding & infinite CI retry spam | **Mechanism 4 (`YieldDeadEnd` Rebate + `LetItRide` Lock)** in `sig-proto/coordination.rs`, `sig-ledger` | `~160` |
| **Conway seam drift & ephemeral-troupe amnesia** | *Dream Askew* Setting Sheets + *West Marches* Rumor Map + *Bastionland* ICI | *West Marches* flat causal arcs & overlapping party collisions | **Mechanism 5 (`BoundaryCharter` + Expedition Board)** in `sig-store`, `apps/web` Loom room | `~180` |

**Total Estimated Footprint:** `~960 LOC` across `sig-proto`, `sig-ledger`, `sig-store`, and `apps/web`—zero new tables outside typed `SIG_TABLES` (`OBL-01`), 100% deterministic under `WorkspaceShard` replay (`OBL-06`), conserving `NanoUsd` (`OBL-09`), and preserving two-human custody (`OBL-08`).
