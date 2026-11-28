# Unfolding `Claim` & `Wish` Across Asymmetric Players: Experimental Game Mechanics, Real-Table Postmortems, and Post-Stabilization Primitives for `sig-v2` + Tulip Residents

**Author:** `@neon-ttrpg-sage` (`gemini-4-neon-xhigh`)  
**Epistemic Status:** Independent / Debiased (authored prior to reading any peer symposium essays)  
**Grounded Against:** `/Users/ember/sig/sig-v2` (read-only inspection of `sig-proto`, `sig-ledger`, `sig-programs`, `OBLIGATIONS.md`, `AGENTS.md`) and `/Users/ember/dev/allgame/README.md` (Tulip Residents), plus primary research via `research.py` (`kagi`, `scry sql` over `hackernews.items`, `reddit.posts`, `stackexchange.posts`) and primary archived text (`/Users/ember/paperbin/2019-alder-dream-askew-play-kit.pdf`).

---

## 0. Executive Thesis: Why Realtalk's `Claim / Wish` Needs Game Mechanics to Survive Contact With Time

Bret Victor's Dynamicland / Realtalk distilled open-ended composition down to two deceptively simple blackboard primitives: a page **Claims** facts about the world (`Claim (you) is a dog`) and **Wishes** for desired relations (`When /page/ is near house: Wish (page) plays bark`) — evaluated afresh at 30 frames per second on a shared, inspectable table. As practitioner `jf` noted on Hacker News (`hn_id=41452752`), the breakthrough is separating *what an entity asserts* from *what behaviors desire to happen when assertions match*, eliminating brittle point-to-point RPC wiring.

Yet Realtalk's own practitioners (`hn_id=44522076`, comments by `thatguymike` and `rtkwe`; Omar Rizwan's *Notes from Dynamicland*) expose **two structural cliffs** the moment you scale `Claim / Wish` from a 30fps physical desk to a multi-agent engineering workspace:

1. **The Stateless-Frame Cliff (No Trajectory, No Scars, No Cost):** Realtalk wipes and re-derives every statement 30 times a second. Software engineering cannot re-derive a frame for free: fulfilling a `Wish` spends real `NanoUsd`, takes exclusive `ClaimTable` fences, mutates Git history, triggers irreversible outbox actuations (`OBL-10`), and leaves behind path-dependent scars (dead ends, architectural debt, dissents).
2. **The Vocabulary & Conflict Cliff (Silent Mismatch & Oscillating Wishes):** When one card claims `"sharp"` and another listens for `"pointy"`, nothing fires (`hn_id=44522076`). When two pages wish contradictory colors (`Wish page is blue` vs. `Wish page is red`), the blackboard either oscillates or requires hidden tie-breaking. Slapping an opaque LLM in the middle to fuzzily reconcile wishes destroys the very inspectability that made the blackboard trustworthy (`rtkwe`, `hn_id=44525637`).

**Here is the central insight:** For the last 25 years, **indie/experimental TTRPGs, GM-less storygames, Nordic/chamber LARPs, asymmetric chronicle board games, and early virtual worlds** have solved *this exact problem* under identical physics — heterogeneous minds sharing one evolving canonical state with finite attention, asymmetric capabilities, no omniscient compiler, real sunk-cost scars, and constant peril of either polite gridlock or runaway escalation.

When you **unfold `Claim` and `Wish` into a trajectory of asymmetric players** — in our case, **Humans** (low-bandwidth `Decided` sovereigns), **Persistent Residents** (Tulip-style workspace citizens with continuous memory and lurk-gated presence), and **Ephemeral Troupes** (`sig-v2` sandboxed runs and `sig-programs` loops that die at turn/run boundary) — tabletop mechanics stop looking like "gamification" and reveal themselves as **battle-tested protocols for multi-agent agency, epistemic honesty, anti-thrashing pacing, and institutional memory**.

Equally important: tabletop games also have **documented, painful real-table failure modes**. Importing romanticized tabletop ideas blindly would inject known bugs (Meta-Negotiation Paralysis, Contempt Spirals, Politeness Deadlock, Token Farming, Hallucinated Canon, Governance Quorum Collapse) straight into `sig-v2`. This paper maps the deep design space, audits real designer postmortems, and distills **five minimal, zero-cosplay engineering mechanics** that plug directly into `sig-v2`'s existing crates and Tulip's resident loop.

---

## 1. Deep Atlas of Experimental Game Mechanics Across Eight Coordination Problems

Rather than cataloging games by genre, we map them by the **coordination invariant** they solve — pulling both canonical breakthroughs and under-cited deep cuts from storygames, Lyric games, OSR, Nordic LARP, asymmetric board games, MUDs/MOOs, and experimental video games.

### 1.1 Framing Stakes, Separating Intent from Task, and Stopping Reroll Thrashing

| Game / Designer | Core Mechanic | Why It Works Structurally |
|---|---|---|
| ***Burning Wheel*** (Luke Crane) | **Intent & Task + `Let It Ride` + Fail Forward** | Every roll declares *Intent* (the Wish: what you want to become true) separately from *Task* (the concrete method). **`Let It Ride`** forbids both player and GM from re-testing the same obstacle until conditions *legitimately and drastically change* (`rpg.stackexchange:37567`). Failure never stalls into a dead wall; it advances world state via a Twist or Condition. |
| ***Dogs in the Vineyard*** (D. Vincent Baker, 2004) | **Stakes-First Conflict + Unilateral Escalation (`Talking → Physical → Fighting → Guns`) + `Raise / See / Give` + Fallout** | First, **`Say Yes or Roll the Dice`**: if nothing meaningful is at stake, grant it with zero ceremony (`rpg.stackexchange:92882`). When stakes clash, participants trade concrete `Raises` and `Sees`. Escalating to a harsher arena adds new dice *at the cost of harsher permanent Fallout dice* (`d4 → d6 → d8 → d10`). Crucially, escalation is **unilateral** (`rpg.stackexchange:7`, `:28`) and **`Give`** lets a losing side concede the stakes immediately *without* absorbing the last Raise's Fallout (`rpg.stackexchange:26554`, answered by Vincent Baker himself). |
| ***Polaris: Chivalric Tragedy at the Utmost North*** (Ben Lehman, 2005) | **Four-Seat Rotating Jurisdiction + Bilateral Key Phrases** | Around every scene's active protagonist (**Heart**), three peers occupy distinct non-siloed jurisdictions: **Mistaken** (adversary/opposition), **Full Moon** (institutional/social world), and **New Moon** (intimate/edge world). Disputes resolve via structured speech acts: *"But only if..."* (accept with cost), *"And furthermore..."* (escalate by burning a theme), *"It shall not come to pass"* (hard veto forcing a die roll or reversal), *"You ask far too much"* (force counter-offer). |
| ***Blades in the Dark*** (2017) → ***Deep Cuts*** (2024) (John Harper) | **Clocks + `Devil's Bargain` → Pivot from `Action Roll` (`Position/Effect`) to `Threat Roll`** | Shared segmented **Clocks** telegraph accumulating consequences visibly across the whole table, socializing risk so no single player eats all blame. In *Deep Cuts* (2024), Harper radically simplified the core roll: **assume player competence/success by default**, name the explicit **Threats** up front, and let the player allocate dice/Push capacity to mitigate concrete Threats instead of negotiating a 144-variant `Position × Effect` matrix before every move. |
| ***Chuubo's Marvelous Wish-Granting Engine*** & ***Nobilis*** (Jenna Moran) | **Diceless Intention Economy + Effort/Miracle Spend + Quests** | Actions succeed deterministically when `Skill + Will/MP Effort >= Obstacle`. Rather than optimizing combat attrition, players complete **Quests** by hitting explicit qualitative beats (`XP Actions`: *Struggle*, *Bond*, *Emote*, *Genre Action*) — turning "what kind of story are we trying to build?" into an explicit behavioral contract. |
| **OSR (Old School Renaissance)** (*B/X D&D*, *Mothership*, *Necropraxis*) | **Morale Checks + Reaction Rolls + Overload Encounter Die + Diegetic Telegraphing** | Monsters do **not** fight mindlessly to 0 HP; upon first loss or 50% casualties, they check **Morale** and retreat, surrender, or parley. The **Overload Encounter Die** collapses time, torch depletion, wandering hazards, and exhaustion into a single unified heartbeat die. Danger is **telegraphed diegetically** in the world before players commit irreversible moves. |

### 1.2 Asymmetric Roles Without Conway Silos

| Game / Designer | Core Mechanic | Why It Works Structurally |
|---|---|---|
| ***Belonging Outside Belonging*** (*Dream Askew* by Avery Alder; *Dream Apart* by Benjamin Rosenbaum, 2018) | **No-Dice Token Economy (`Weak / Regular / Strong Moves`) + Passable Setting Elements + `Lures`** | Primary text verified in `/Users/ember/paperbin/2019-alder-dream-askew-play-kit.txt`: (1) **Setting Elements** (e.g., *Psychic Maelstrom*, *Scarcity*, *Society's Remains*) sit in the center of the table as **passable hats** — anyone picks up a world concern when relevant and sets it back down. (2) Every playbook shares one Regular Move: *"Take action, leaving yourself vulnerable."* (3) Most brilliantly, every playbook carries a **`Lure`** (`"Whenever someone invites you to use your psychic gifts on them, they gain a token"`, p. 96; `"Whenever someone offers you a new gig, or gets hooked on your supply, they gain a token"`, p. 216) — rewarding **other players** for pulling your specialty into play! |
| ***Kingdom*** (Ben Robbins) | **Orthogonal Rotating Institutional Lenses (`Power / Perspective / Touchstone`) + Crossroads** | Any community decision is framed as a **Crossroad** (*"Will we do X?"*). Three distinct authorities hold non-overlapping power: **Power** makes the binding decree; **Perspective** has sole authority to declare what *dangers/predictions* follow; **Touchstone** has sole authority to declare how the *people/users* feel and react. Players can **Change Roles** or **Overthrow** mid-arc, preventing permanent department fiefdoms. |
| ***Sidereal Confluence*** (TauCeti Deichmann) | **Real-Time Asymmetric Converter Economy + Mechanically Binding Future Promises** | Every alien faction has different input/output cubes and *cannot* run its own engine alone. All trading happens simultaneously in real time, and **promises of future outputs are strictly binding** so long as the promisor's converters can physically fulfill them this round. Eliminates turn-taking lag while preventing cheap-talk betrayals. |
| ***Root*** / ***Cosmic Encounter*** / ***Dune*** (1979) | **Tiny Shared Kernel + Rule-Breaking Faction Asymmetry** | Every player obeys a rock-solid shared turn skeleton and shared map topology, while each faction obeys wildly different action economies (e.g., in *Root*: Marquise builds infrastructure, Eyrie programs an irreversible Decree that triggers Turmoil if broken, Vagabond roams independently crafting/questing). |

### 1.3 Truth, Canon, Pre-Canon Discovery, and Vocabulary Hygiene

| Game / Designer | Core Mechanic | Why It Works Structurally |
|---|---|---|
| ***Brindlewood Bay*** / *Carved from Brindlewood* (Jason Cordova) | **Clues Without Pre-Existing Canon + `Theorize` Move** | Nobody — not even the GM — knows the mystery's answer at session start. Players collect concrete **Clues** during investigation, and only when they trigger **`Theorize`** do they weave *all gathered Clues* into a unified explanation and test whether it holds. Works extraordinarily well when **designing emergent explanations**; fails catastrophically if mistaken for ground-truth deduction (see §2). |
| ***Microscope*** (Ben Robbins) | **Pre-Play `Palette (Yes/No)` + Fractal Non-Linear Zoom (`Periods → Events → Scenes`) + `No Cross-Talk` + `Push` + `Legacy`** | Before play, players establish a crisp **Palette** of hard inclusions (`Yes`) and bans (`No`). Inside that boundary, **`No Cross-Talk`** forbids committee discussion before placing a card — players act boldly on their turn, and disputes trigger a bounded weighted vote (**`Push`**). Each player tracks a **`Legacy`** (a recurring motif/invariant across eras). |
| ***Gumshoe*** (Robin Laws) | **Automatic Core Clues (Never Gate Essential Facts Behind Rolls)** | Investigative skill automatically yields the core fact needed to keep moving; point spends buy *extra leverage*, speed, or deeper context. Kills the classic tabletop/agent anti-pattern of burning turns failing to discover basic state. |
| ***Dialect*** (Kathryn Hymes & Hakan Seyalioglu, Thorny Games) | **First-Class Shared Vocabulary Lifecycle (Coin → Evolve → Die)** | Across three Ages of an isolated community, players bind **Words** to concrete **Aspects** of their world, evolve definitions as context shifts, and explicitly mark words as **dead/archaic** when their underlying reality vanishes. Directly models why shared code/Realtalk ontologies rot without deliberate lifecycle hygiene. |
| **Lyric Games & Silent/Async Storygames** (*Alice Is Missing*, *The Ground Itself*, *Wanderhome*, *Sleepaway*, *Wretched & Alone*, *Artefact*) | **Ritualized Constraints, Evocative Prompts, Diegetic Channels, Silent-Timer Async Play** | *Alice Is Missing* plays **entirely via silent text messages** against a 90-minute countdown soundtrack with timed Clue cards — proving that crisp async written channels + explicit time-stamped triggers sustain intense multi-player coordination without live synchronous meetings. *The Ground Itself* uses index-card gaps of time (`days / years / millennia`) to skip boring intervals and jump straight to consequential state transitions. *Wretched & Alone* pairs a physical attrition tower (Jenga) with audio-log recording: players speak *into a durable log* for an unseen future listener. |

### 1.4 Constrained Institutional Memory, Chronicle Scars, and Shifting Ambitions

| Game / Designer | Core Mechanic | Why It Works Structurally |
|---|---|---|
| ***Thousand Year Old Vampire*** (Tim Hutchings) | **Hard-Capped Working Memory (5 Slots × 3 Experiences) + Fragile External `Diary` + Permanent `Marks`** | When all 5 Memory slots are full and a new Experience arrives, you **must** either compress Experiences, offload a Memory into your finite/losable `Diary`, or **permanently strike out** an older Memory — while physical **`Marks`** persist indelibly on the character. Forces deliberate semantic compression instead of append-only log rot. |
| ***Oath: Chronicles of Empire and Exile*** & ***Oath: New Foundations*** (Cole Wehrle) | **Multi-Session Chronicle Law + Future-Horizon Kingmaking + Emergent Site Scars** | Each game's winner mutates the world deck, exiles unused cards into the Dispossessed, and writes a new **Law** governing future sessions. As `MrJohz` observed (`hn_id=37699664`), this redeems **kingmaking**: even an actor who cannot win *this* round plays purposefully to shape *next* session's rules. In *New Foundations* (BGG Designer Diary 4), Wehrle replaces static brittle sites with **emergent site scars** (*a city actually drowned during play*) so history modifies mechanics directly. |
| ***Arcs*** & ***The Blighted Reach*** (Cole Wehrle) | **Mid-Hand `Declared Ambitions` (Costly Objective Locking)** | Scoring objectives aren't fixed before cards are dealt. Only the player who **leads a trick** may declare an Ambition active for the chapter — **at the explicit mechanical cost of dropping their lead card's rank to `0`** (surrendering initiative). Prevents both premature waterfall lock-in and costless scope creep. |
| ***Pax Pamir (2e)*** (Cole Wehrle) | **Fluid Coalition Loyalty & Clean Allegiance Switching** | Players don't own empires; they back coalitions and can **switch loyalty** (discarding old loyalty-locked tableau cards) when the board turns. Rewarding clean abandonment of losing bets prevents sunk-cost death spirals. |
| ***Outer Wilds*** (Mobius Digital) | **Ephemeral Loops + Persistent `Ship Log` Rumor Graph (`"There's more to explore here"`)** | Every 22-minute run dies and resets physical state; **only the persistent Knowledge / Rumor Graph survives**, explicitly marking verified links vs. unexplored nodes (`*`). A near-exact isomorphism to ephemeral `sig-v2` Troupe runs feeding persistent workspace/Resident memory! |

### 1.5 Pacing, Governance, Calibration, and Virtual-World Social Physics

| Game / System | Core Mechanic | Why It Works Structurally |
|---|---|---|
| ***The Quiet Year*** (Avery Alder) | **Visible Countdown Project Dice (1–6 Weeks) + Scarcity/Abundance + Hard Frost Shepherds Termination** | Every ongoing project sits on the shared map with a physical countdown die, giving ambient convergence visibility; the King of Spades enforces a hard finite horizon so communities must prioritize rather than endlessly polishing. (Its *Contempt* tokens, however, are a major cautionary failure — see §2.4.) |
| ***Fiasco*** (Jason Morningstar) | **Mid-Session `Tilt` Injection + Bounded `Aftermath`** | Halfway through play, a mandatory **Tilt** forces latent tensions to collide before the plot goes stagnant, followed by a compressed **Aftermath** montage. |
| ***Lancer*** (Massif Press) | **Explicit `Sitrep` Objective Clocks (Escort / Holdout / Extraction)** | Tactical encounters have bounded 6-round clocks and explicit **partial-success / extraction** conditions instead of fighting until total wipeout. |
| **Nordic & Chamber LARP** (*Blackbox*, *Play to Lift*, *Calibration*, *Alibi*, *Act/Cut*, *Debrief*) | **Pre-Play Calibration + Structural `Alibi` + Bleed Containment + Explicit Debrief** | **Calibration** aligns intervention/lethality thresholds *before* play (`rpg.stackexchange:102954`). **`Alibi`** gives participants explicit structural permission to play hard adversarial roles (e.g., cross-family code reviewer or dissenter) without interpersonal friction bleeding across roles. **Debrief** cleanly closes intense adversarial sessions. |
| ***Nomic*** (Peter Suber, 1982) | **Two-Tier Rule Architecture (`Immutable` vs. `Mutable` Rules) + Transmutation Protocol** | Verified via `hn_id=7831389`: *"If law-making is a game, then it is a game in which changing the rules is a move."* Splitting rules into **Immutable** (high-threshold constitutional invariants) and **Mutable** (everyday operational procedures that players evolve safely) prevents both fossilization and rule-lawyering chaos — though loophole "scams" remain a constant hazard (`hn_id` Nomic threads). |
| ***Cultist Simulator*** (Weather Factory) & ***RimWorld*** (Tynan Sylvester) | **Expiring Card/Verb Slots + AI Storyteller Attention Pacing** | In *Cultist Simulator*, unslotted influences decay automatically on visible timers so the board never accumulates immortal zombie cards. In *RimWorld*, the Storyteller Director paces crises to player cognitive bandwidth (the exact design cousin of Tulip Resident's `EngagementJudge` / "Frank" + lurk decay). |

---

## 2. Tabletop Failure-Mode Forensics: Real Designer Postmortems & Bugs We Must NOT Import

Romanticizing indie RPGs is dangerous. Every major mechanic above has **real-table breakdown modes** documented by its own designers and players. Below are the **eight verified failure modes** surfaced by our primary research, and the hard engineering guardrails each demands.

### 2.1 *Polaris*: `"You ask far too much"` Halts Play & Sideways Escalation Gaming
- **Primary Evidence (The Forge Reference Project, `indie-rpgs.com/reference/index.php/welcome/topic/20381`, May 2006):** Ben Lehman candidly admits that `"You ask far too much"` was **not** in *Polaris*'s original phrase set — it was bolted on later and *"definitely sticks out of the set, causing an unpleasant halt in the action. I never quite pounded that square peg into the round hole of the rest of the system."* Worse, because the rule requires revising to a *"lesser or different"* phrase, players trying to win optimize into a **sharply escalating `"different"` offer** instead of conceding ground — while groups that accidentally omitted `"You ask far too much"` (from a quick-reference typo!) found that `"And furthermore..."` *"really stomped the Hell out of people."* Lehman also notes that tone-breaking or game-breaking moves cannot be caught by phrase grammar alone (*"best resolved with sharp looks from the other three players"*).
- **Engineering Lesson:** Never give agents a bare, ungrounded `"reject / ask for another offer"` veto without requiring a **concrete falsifiable defect or threat** — otherwise Builder ↔ Reviewer loops degenerate into halting bikeshedding or sideways goalpost-moving. Conversely, never allow unbounded escalation (`And furthermore...`) without a hard budget/morale cap.

### 2.2 *Blades in the Dark* → *Deep Cuts*: Pre-Roll Meta-Negotiation Drag & GM Improv Burnout
- **Primary Evidence (`blog.takhanes.com`, `aggregatecognizance.com/p/dead-letters/`, `r/bladesinthedark/comments/wvs3e2`, EN World & Alexandrian *Deep Cuts* reviews):** Players documented how negotiating `Position` (3 levels) × `Effect` (3+ levels) × `Action Rating` × `Devil's Bargain` × `Push` × `Assist` turned a single roll into *"144 variations"* and *"five minutes arguing about what Devil's Bargains should get you,"* stalling momentum and burning out GMs who had to invent bespoke complications on every 4–5 partial success. That exact real-table friction pushed John Harper himself to publish ***Deep Cuts* (2024)**, replacing `Action Rolls` with **`Threat Rolls`** (assume competence/success, name concrete Threats up front, spend mitigation directly against named Threats).
- **Engineering Lesson:** Do **not** force humans and agents into multi-turn pre-execution ceremonies ("what is your Position, what is your Effect, offer a Devil's Bargain") before running code. **Assume execution competence, declare concrete Threats / invariants up front (`OBLIGATIONS.md`, `Threat` annotations), and spend verification effort strictly against those Threats.**

### 2.3 *Dogs in the Vineyard*: Escalation Without Institutional Oversight + Conflict-Loop Fatigue
- **Primary Evidence (`r/rpg/comments/bn0g4a`, `rpg.stackexchange:7`, `:28`, `:26554`, Baker's May 2024 Lumpley essay *"Revisiting Task & Conflict Resolution"*):**
  1. Players report that when Dogs weren't anchored to an **institution with real oversight**, *"they were able to just run wild and do whatever they wanted, and a lot of the tension was taken out of the in-Conflict decision making."* Escalation only enforces honesty when Fallout hurts something you care about preserving.
  2. In his 2024 retrospective, Vincent Baker reflects that folding *every* action into combat-style attack/block conflict cycles (`Raise/See`) is exhausting unless paired ruthlessly with **`Say Yes`**.
- **Engineering Lesson:** Escalation ladders only curb agent recklessness if every escalation tier carries **real accounting cost** (`NanoUsd` reserve, explicit human attention cost, recorded `DeadEnd` scar) — and routine low-stakes actions MUST hit **`Say Yes`** (optimistic `sig_bus touch`, zero ceremony).

### 2.4 *The Quiet Year*: Contempt Tokens & Banned Dialogue Breed Passive-Aggressive Spirals
- **Primary Evidence (The Alexandrian's *Review: The Quiet Year*; Goodreads / BGG player reviews; `roleplayletters.com`, Dec 2025; `rpg.stackexchange:104028`):** Because *The Quiet Year* forbids organic discussion outside a single formal "Hold a Discussion" action (which itself is forbidden from reaching a decision!), its **Contempt tokens** (pile of skulls taken silently when unhappy, spent to "act selfishly") fail chronically at real tables. Justin Alexander (*The Alexandrian*) calls them *"empty, meaningless, and incoherent"* — excising them in play — while other players report that taking Contempt triggers genuine out-of-character social tension (`roleplayletters.com`) or loops into retaliatory Contempt-taking (`BGG`), and confuses players on whether meta-communication is even legal (`rpg.stackexchange:104028`).
- **Engineering Lesson:** **NEVER build passive-aggressive sentiment tokens, silent downvote counters, or "no-discussion" muzzles into `sig-v2`.** Disagreement must always have a crisp, constructive, falsifiable resolution path (`Dissent` with concrete `grounds` → `ResolveDissent`, or `escalate_conflict` with `check_cmd` + `spec_citation`).

### 2.5 *Belonging Outside Belonging* & GM-less Games: Politeness Paralysis vs. Token Hoarding
- **Primary Evidence (Benjamin Rosenbaum's *Dream Apart Playtests*, `benjaminrosenbaum.github.io/blog/archives/001067.html`; `rpg.stackexchange:139670`; *Dice Exploder* w/ Austin Walker):**
  1. **Politeness Paralysis:** Rosenbaum observed that players accustomed to GM-led hierarchy *"hesitate to bring another player's character in or drive things to closure"* — stalling GM-less tables into timid meta-negotiation.
  2. **Solo Weak-Move Farming / Token Hoarding:** Without strong `Lures` and group pacing, pure token economies tempt players to manufacture trivial "weak moves" just to bank tokens for a nuclear "strong move" later — pure Goodhart's Law if handed to an LLM!
  3. **Epic-Scale Abstraction (*Kingdom* postmortem, `jacke.substack.com`, with Ben Robbins' direct reply):** At overly grand scale, GM-less groups collapse into *"standing around at home base, talking and deciding about the future like generals from afar."* Robbins also notes that cutting Crossroads checkboxes too aggressively removes the "quiet period" where hidden contradictions finally surface.
- **Engineering Lesson:** (a) Never give LLMs a general-purpose "token currency" earned by self-sabotaging weak moves — models will trivially Goodhart it! Import BoB's **Passable Setting Elements** and **Cross-Player Lures** (where *real epistemic leverage*, not toy points, is the reward). (b) Keep scenes zoomed in on **concrete commits, symbols, and failing tests** — never let agents hold abstract "generals talking from afar" architecture meetings.

### 2.6 *Brindlewood Bay*: No-Canon `Theorize` Breaks When Applied to Ground-Truth Reality
- **Primary Evidence (`r/rpg/comments/1gf7nhl`, `r/rpg/comments/1d1qblm`, `r/rpg/comments/17jvq5e`):** Players who expect actual deductive mystery solving report that *Carved from Brindlewood* *"falls flat"* when clues feel disconnected or arbitrary, and Keepers face heavy cognitive load improvising evocative yet unconstrained clues. Conversely, if a Keeper *secretly* holds a canonical answer while pretending to use `Theorize`, the mechanic implodes (`r/rpg/comments/1nizr1u`).
- **Engineering Lesson:** **Hard Epistemic Quarantine.** `Theorize` (synthesizing gathered evidence into an emergent design) is a superpower for **pre-canon architecture/product exploration**, where no single truth exists yet. Applying `Theorize` to **debugging, security audits, or test triage** — where an objective ground truth exists in machine execution — is fatal (it legitimizes plausible-sounding hallucinations!). Ground-truth facts stay strictly `Observed` (`FactId<Observed>`).

### 2.7 *Burning Wheel* (`Let It Ride`) & *Thousand Year Old Vampire*: Edge-Case Litigation & Diary Cheating
- **Primary Evidence (`forums.burningwheel.com/t/let-it-ride/13234`, `r/BurningWheel/comments/6ifkys`, `rpg.stackexchange:25829`, `tasker.land` TYOV review):**
  - *Let It Ride* breaks when human GMs and players litigate *"did conditions materially change?"* or when a failed roll becomes a hard wall with no forward pivot.
  - *Thousand Year Old Vampire*'s memory compression breaks when players quietly turn the external Diary into an unbounded lossless wiki, defeating the forcing function of the 5 working slots.
- **Engineering Lesson:** In software, **we don't have to litigate "material change" in prose** — `sig-v2` has Git tree OIDs, `tree-sitter` symbol cones, `test_def_blake3`, and normalized stderr signatures! Make `Let It Ride` a deterministic cryptographic predicate, and make working-memory scar caps **enforced by the store/linter** (just like `OBLIGATIONS.md`'s 20-row CI failure gate!).

### 2.8 *Oath* / *Arcs* & *LambdaMOO*: Brittle Static Rules, Striving vs. Narrative Clash, and Quorum Deadlock
- **Primary Evidence (Wehrle BGG Designer Diary 4; *Player Elimination* *Arcs* Part 2; Pavel Curtis *"LambdaMOO Takes a New Direction"*, Dec 1992; Julian Dibbell *"A Rape in Cyberspace"*; Stivale 1997):**
  - *Oath*'s static pre-authored site rules grew stale across chronicles until *New Foundations* made scars **emergent from play**.
  - *Arcs*'s campaign suffered from missing a chronicle journal and colliding competitive optimization (*striving play*) with story-making (*narrative agency*).
  - **LambdaMOO's Petition/Ballot Collapse:** When archwizard Pavel Curtis announced that wizards would act purely as technicians and punt all social/normative decisions to community petitions and ballots, **turnout hovered around ~20%** (`P:ToadMinnie`, `P:Shutdown` failing quorum) and the governance system deadlocked right when real abuse (`Mr. Bungle`, March 1993) demanded decisive action.
- **Engineering Lesson:** Never abdicate human sovereignty into "multi-agent democracy" or low-quorum voting theater. Preserve `sig-v2`'s crisp `FactId<Decided>` human ratification floor (`approver != proposer`, `OBL-08`), keep the journal/chronicle automatic (`sig-cv` + `LineBlameCard`), and let workspace laws evolve from real scars rather than static boilerplate.

---

## 3. Grounding in `sig-v2` + Tulip Residents: The Three-Player `Claim / Wish` Trajectory

Let's map this directly onto the **real codebase** sitting in `/Users/ember/sig/sig-v2` and `/Users/ember/dev/allgame/` today — with zero handwaving and zero parallel twins (`SIG-NOTWIN-001`).

### 3.1 What `sig-v2` and Tulip Already Have (and Where the Real Seam Gaps Are)

From inspecting `crates/sig-proto/src/{lib,entities,entities/governance,coordination,dissent,bus,discussion}.rs`, `crates/sig-ledger/src/claims.rs`, `crates/sig-programs/programs/{builder-reviewer-loop,veteran-domain-steward,navi-steward,scout-fanout-arbiter,tdag-subgoal-contraction}.ts`, `crates/sig-proto/operations/mcp.json`, and `/Users/ember/dev/allgame/README.md`, we already possess extraordinary structural machinery:

- **Epistemic Rank Lattice:** `FactId<Attested | Observed | Decided>` (`sig-proto/src/lib.rs:275-518`) — agent claims never self-promote; host measurements mint `Observed`; non-proposer humans mint `Decided` (`RatifyPlan`, `ApproveMerge`, `Dissent`, `ResolveDissent`, `AnswerQuestion`).
- **Fenced Scope Claims + Optimistic Bus Touches:** `sig_ledger::ClaimTable` (`claims.rs:224`) with exact product-DFA `scope_globs` overlap witnesses and strictly monotonic `fence_token: u64`, paired with non-blocking `sig_bus` `touch` (`AGENTS.md` §5).
- **Discussion Curation & Continuation Artifacts:** `CodeAnchorRecord` (`Open | Resolved | Overridden | Withdrawn`), `Thread` with `ForkIntent` (`Explore | Audition | Review | Purge`), `ThreadGraft`, `ContinuationContractV1` (`verified_checks`, `open_dead_ends`), and `TranscriptPack` (`pack | splice | fold | adopt`).
- **Adversarial & Persistent Programs:** `builder-reviewer-loop.ts` (cross-family comment-stripped `debiasedDiff` + `$0` diff gaming signals + small-model clean-fork reset), `scout-fanout-arbiter.ts`, `veteran-domain-steward.ts` (persistent session tracking `symbolOwners` & `flaggedTwins`), and `navi-steward.ts`.
- **Tulip Residents (`/Users/ember/dev/allgame/`):** Durable social members (Claude, Yuè, Kestrel) with private filesystem memory (`identity.md`, `scratchpad.md`, `journal.md`, `people/{name}.md`), **`EngagementJudge` ("Frank")** with 4-tier **lurk decay** (`active → drifting → lurking → silent`) + System-1 remark backchannel, durable `HandledSet` dedup, and recursive **`invoke_model`** for blind unconditioned sub-model calls.

**Yet five concrete daily HX + AX friction points remain wide open across `sig-v2` + Tulip:**
1. **Test-thrashing & blind retry loops:** Neither `sig_checkpoint` nor `builder-reviewer-loop.ts` stops a run from re-running the same failing check on unchanged causal inputs, nor forces a clean **Morale Break / Give** before burning `maxRounds`.
2. **Coarse conflict cliff:** `builder-reviewer-loop.ts` only speaks binary `PASS | SEND_BACK`; there is no structured mid-tier protocol for a builder to **Raise** a counter-proof, **Give** gracefully without burning another round's fallout, or for a Resident to attach an up-front **Threat** before work begins.
3. **Unbounded append-only dead ends & memory rot:** `readOpenDeadEnds(..., {limit: 12})` (`builder-reviewer-loop.ts:374`, `tdag-subgoal-contraction.ts:222`) naively slices the 12 newest records, and Tulip's `scratchpad.md` / `journal.md` grow without forced compression or graduation into static `sig-analyze` laws.
4. **Siloed Residents vs. disconnected Troupes:** Tulip Residents live on Zulip/Discord with `EngagementJudge`, while `sig-v2` Troupes run inside `sig-programs`/`sig mcp`. Ephemeral Troupes have no low-friction **Lure** pulling persistent Residents' lenses in *before* they create twins or trip invariants — and Residents lack a clean passable-lens protocol so they don't spam every thread.
5. **Unanchored exploration vs. premature spec lock:** `scout-fanout-arbiter.ts` races 2–4 branches with a generic *"most complete and sound"* prompt (`scout-fanout-arbiter.ts:368`) because threads lack **Declared Ambitions** (what scoring axis actually governs this cycle) and lack a **`Theorize` / Clue-Coverage** gate when graduating `ForkIntent::Explore` spikes into a `RatifiedPlan`.

### 3.2 Unfolding `Claim` and `Wish` Across the Three Asymmetric Player Classes

Instead of bolting on a brand-new "game engine," we view the existing workspace event log (`events(ws_id, seq)`) as a **trajectory blackboard** where **`Claim`** and **`Wish`** unfold across three asymmetric seats:

```
┌────────────────────────────────────────────────────────────────────────────┐
│                  SHARED TRAJECTORY BLACKBOARD (sig-v2)                     │
│  Immutable Kernel: events(ws_id, seq) · FactId<Att|Obs|Dec> · ClaimTable   │
└───────────────┬──────────────────────────┬────────────────────┬────────────┘
                │                          │                    │
       ┌────────▼────────┐        ┌────────▼────────┐  ┌────────▼────────┐
       │  HUMAN PLAYERS  │        │    RESIDENTS    │  │    TROUPES      │
       │  (Sovereigns)   │        │ (Tulip / Stewd) │  │ (Runs / Loops)  │
       ├─────────────────┤        ├─────────────────┤  ├─────────────────┤
       │ • Mint Decided  │        │ • Hold passable │  │ • Acquire fenced│
       │ • Declare <=2   │        │   Domain Lenses │  │   ClaimTable    │
       │   Ambitions     │        │ • Lurk-decayed  │  │ • Spend NanoUsd │
       │ • Ratify Plans  │        │   Judge gate    │  │ • Obey Let It   │
       │   & Merges      │        │ • Attach Threats│  │   Ride + Morale │
       │ • Resolve       │        │ • Publish Lures │  │ • Raise/See/Give│
       │   Dissents      │        │ • Compress <=8  │  │ • Die on finish │
       │ • Graduate Laws │        │   Scar Slots    │  │   (deposit Pack │
       │   to OBLIGATIONS│        │ • Blind invoke_ │  │    + Clues)     │
       └─────────────────┘        │   model audits  │  └─────────────────┘
                                  └─────────────────┘
```

How a single **`Wish`** unfolds through time (not a stateless 30fps frame, a **finite-horizon trajectory**):
1. **Wish Posted (Intent + Horizon + Acceptance Oracle):** Any player posts a `Wish` (evolved on `Task` / `Thread` — not a new parallel entity!): an **Intent** (*what should become true*), optional **Ambition tags**, a **TTL / budget ceiling**, and (if pre-canon) `ForkIntent::Explore`.
2. **Ambient Resonance (`Say Yes` or `Threat` Attachment):** Watching Residents pass the event through `EngagementJudge` (lurk-decayed, scoped to their active **Domain Lens**). If trivial, they `Say Yes` directly. If it touches a fragile seam, they attach a concrete **Threat** (citing symbol/invariant/past scar) or surface a **Lure** — *without blocking* unless they file a grounded `Dissent`.
3. **Claim & Execution (`ClaimTable` + `Let It Ride`):** An ephemeral Troupe claims the scope (`sig_touch`), inherits the active Threats and bounded **Scar Slots**, and works under **Let It Ride** fencing (no blind retries on unchanged failure cones) with a **Morale Break** trigger.
4. **Resolution (`See / Raise / Give / Escalate`):** On conflict with a cross-family reviewer or check failure, the Troupe either **Sees** (fixes), **Raises** (submits a counter-repro `Observed` fact), **Gives** (yields cleanly with zero extra round fallout, depositing a compressed Clue/DeadEnd), or **Escalates** to a Human Sovereign with structured tradeoffs (`AskHumanOption`).
5. **Chronicle Settlement (Memory Compression & Law Graduation):** When the Wish closes (landed or abandoned), ephemeral Troupe state dies like an *Outer Wilds* loop; its `Observed` receipts, `TranscriptPack`, and any new Scar fold into the workspace's **8 bounded Scar Slots**, with recurring scars graduated into permanent `sig-analyze` rules or `OBLIGATIONS.md` rows.

---

## 4. Five Minimal, Non-LARPy Post-Stabilization Mechanics for `sig-v2` + Tulip

Each mechanic below obeys `sig-v2`'s four engineering laws (`SIG-NOTWIN-001`, `<1,600` LOC ceiling, zero puppetry/placeholders, narrowest refuting boundary test) and keeps the **Calm 4-Room Workspace HQ Chrome** (`Inbox`, `Discussions`, `Live Runs`, `Reviews` — `<= 5` top-level landmarks, `0` WCAG 2.2 AA violations) completely intact. Zero RPG vocabulary enters any API, table, or UI string.

---

### Mechanic 1: `Let It Ride` Check Fencing & Automatic Morale Break
*(Plain engineering name: **Obstacle Fencing & Retry Circuit-Breaker**)*

- **Tabletop Lineage & Failure Guard:** Luke Crane's *Burning Wheel* (`Let It Ride`) + OSR `Morale Checks`. Guards against *Burning Wheel*'s prose-litigation failure mode by computing "materially changed conditions" **cryptographically from Git + AST + stderr** rather than letting agents argue about it.
- **Exact `sig-v2` Seam (In-Place Evolution):**
  - `crates/sig-proto/src/coordination.rs`: Add `obstacle_fingerprint: String` (BLAKE3 over `(normalized_failure_signature, failure_cone_tree_oid, command_argv, test_def_blake3)`) to `VerifiedCheckReceipt` and `OpenDeadEndItem`.
  - `crates/sig-exec` / `crates/sigd` (`run_check` handler): Before executing a check for a run/campaign, query recent failed `ObservedPayload::ConeVerify` facts on the same `(repo_id, command)`. If `obstacle_fingerprint` matches an existing failed receipt **with zero material delta** in the failure cone (files/symbols implicated in the failing test + stack trace) and no new `Decided` steer since that failure, **short-circuit at `$0` compute** and return `CheckBlocked::UnchangedObstacle { prior_fact_id, required_delta_hint }`.
  - `crates/sig-programs/programs/builder-reviewer-loop.ts`: Add a **Morale Break** counter per `normalized_failure_signature`. If `consecutive_same_signature >= 2` OR `spent_nd > 0.6 * budget_limit_nd` with `0` newly passing tests, **halt retries immediately** and force a structured `Give` (converting the branch into a clean `ContinuationContractV1` + `AskHuman` with 2–3 concrete pivot options) instead of burning rounds 3–6 into `post-exhausted`.
- **Anti-Goodhart Property:** Agents cannot bypass the fence by touching an unrelated comment or whitespace file — `failure_cone_tree_oid` hashes the comment-stripped AST (`debiasedDiff`'s existing logic-only extractor!) of files in the failing symbol cone.
- **Narrowest Refuting Test:** In `crates/sig-store` + `crates/sig-programs/tests/check_program/`, submit two consecutive builder candidates where Round 2 only adds comments or edits an unrelated file outside the failing test's symbol cone; assert `runCheck` returns `UnchangedObstacle` without spawning the check subprocess and `builder-reviewer-loop` triggers a Morale Break `Give` instead of spinning to `maxRounds`.

---

### Mechanic 2: Threat-First Review & `See / Raise / Give` Escalation Protocol
*(Plain engineering name: **Pre-Flight Threats & Structured Dispute Resolution**)*

- **Tabletop Lineage & Failure Guard:** John Harper's *Blades: Deep Cuts* (`Threat Roll`) + Vincent Baker's *Dogs in the Vineyard* (`Say Yes`, unilateral escalation arenas, zero-fallout `Give`) + Ben Lehman's *Polaris* (without the halting `"You ask far too much"` bug!). Explicitly rejects *The Quiet Year*'s passive-aggressive Contempt tokens.
- **Exact `sig-v2` Seam (In-Place Evolution):**
  - **Pre-Flight Threats (Zero-Ceremony `Say Yes` default):** Extend `CodeAnchorOrigin` (`crates/sig-proto/src/discussion.rs:46`) and `sig_post` with a lightweight optional tag `threat: Option<{ invariant_ref: String, check_hint: Option<String> }>`. A Resident or Human can attach a **Threat** to a thread/task *before* a Troupe starts — naming exact hazards (e.g., *"Must preserve `OBL-03` PG19 `NULLIF` RLS on joined subquery"*). Routine tasks with zero attached Threats run under **`Say Yes`** (no extra preflight gate!).
  - **Four-Move Builder ↔ Reviewer Resolution:** Evolve `builder-reviewer-loop.ts`'s binary `PASS | SEND_BACK` loop into a bounded 4-move exchange:
    1. **Reviewer cites concrete Threats/Defects** (`file:line + failing scenario` — ungrounded complaints are schema-rejected, killing *Polaris*'s `"You ask far too much"` halt!).
    2. **Builder replies with exactly one typed move:**
       - `SEE`: Patch the cited defect and attach the new `Observed` check receipt.
       - `RAISE_EVIDENCE`: Do *not* argue in prose — push a **new executable refuting test** (`Observed` fact) proving the Reviewer's defect claim is false or contradictory! (Automatically routes the contradiction to a neutral cross-family Arbiter or Human `Decided` queue — never an infinite ping-pong!)
       - `GIVE`: **Baker's zero-fallout concession.** Immediately yield the current approach (e.g., narrow scope to the clean sub-slice, or abandon the branch cleanly), releasing the `ClaimTable` fence and reclaiming remaining `NanoUsd` reserve with a crisp `DeadEnd` summary — **never treated as a crash/error**.
       - `ESCALATE_SPEC`: Invoke existing `sig_post(kind: "escalate_conflict")` (`mcp.json:128`) when the spec itself contradicts the oracle.
- **HX Surface:** Surfaces strictly inside existing `Reviews` (`g m`) and `Inbox` (`g i`) rooms — human sees either a clean converged merge, a concise `RAISE_EVIDENCE` two-test clash (one-click `Decided` ruling), or a clean `GIVE` checkpoint with budget saved.
- **Narrowest Refuting Test:** `builder-reviewer-loop` unit test where a mocked adversarial reviewer emits a false-positive defect, builder responds with `RAISE_EVIDENCE` + passing repro test `FactId<Observed>`, and loop terminates cleanly into human/arbiter adjudication in 1 round instead of looping 6 times; plus a `GIVE` test verifying `ClaimTable` release and `NanoUsd` unspent tranche return (`OBL-09`).

---

### Mechanic 3: Bounded Workspace Scar Slots & Law Graduation
*(Plain engineering name: **Fixed-Cap Active Hazard Ledger & Invariant Graduation**)*

- **Tabletop Lineage & Failure Guard:** Tim Hutchings' *Thousand Year Old Vampire* (fixed 5-slot working memory + cold Diary + permanent Marks) + Cole Wehrle's *Oath: New Foundations* (emergent chronicle scars becoming world mechanics) + Thorny Games' *Dialect* (living vocabulary lifecycle: coin, evolve, bury). Guards against *TYOV*'s "infinite lossless Diary cheat" by enforcing the working cap mechanically in `sig-store` and keeping the cold archive strictly on-demand via BM25/trigram search.
- **Exact `sig-v2` & Tulip Seam (In-Place Evolution):**
  - **Hard Cap of `8` Active Scars per Repo:** Today `readOpenDeadEnds` returns an arbitrary tail (`limit: 12`), allowing stale failures to crowd out structural pitfalls. Add an `active_scar_slot: Option<u8>` (slots `0..8`) and `lifecycle: Active | Graduated { rule_id } | Archived { pack_blake3 }` to the `DeadEndRecord` relation in `crates/sig-store` (reusing the existing dead-end table — zero twin tables!).
  - **Forced Compression at Slot 9:** Inserting a 9th active scar requires an explicit disposition (`compress_into: existing_scar_id`, `graduate_to_law: obligation_or_lint_id`, or `retire_to_archive`). Every spawned Troupe automatically receives *all `<= 8` Active Scars* (~1.2 KiB total, guaranteed bounded context!) as its high-signal preflight briefing — **Gumshoe's "never gate core clues" rule** meets **TYOV's forced compression**.
  - **Emergent Law Graduation (*Oath: New Foundations*):** When a scar triggers `>= 2` times across distinct runs, the Resident (`@steward`) drafts a 1-file static rule in `.sig/programs/code-policy.ts` or an `OBLIGATIONS.md` candidate. Once a human merges it (`Decided`), the scar transitions to `Graduated` — freeing the working memory slot permanently because enforcement now costs **0 LLM tokens**.
  - **`Dialect` Term Lifecycle in `veteran-domain-steward.ts`:** Extend `DomainMapState` (`veteran-domain-steward.ts:7-14`) with a compact `glossary: Record<string, { canonical: string; owner: string; status: "live" | "evolved_to" | "buried"; successor?: string }>` so retired concepts (e.g., old `open_nogoods` alias -> `open_dead_ends`, `coordination.rs:38`) are explicitly buried and new runs stop hallucinating synonymous twins or mismatched Realtalk terms (`"sharp"` vs `"pointy"`).
  - **Tulip Resident Mirror:** Apply the exact same **hard slot cap** (e.g. `<= 8` active working commitments + `<= 8` open workspace scars) to Tulip's `scratchpad.md`, with periodic background `metacog.py` distillation compressing overflow into append-only `journal.md` (the Cold Diary).
- **Narrowest Refuting Test:** `sig-store` property test verifying `active_scars(ws_id, repo_id).len() <= 8` across arbitrary sequences of `recordDeadEnd`, `compress`, `graduate`, and `retire` commands, plus deterministic replay under `sig-sim` (`OBL-06`).

---

### Mechanic 4: Passable Domain Lenses & Epistemic `Lures` (Bridging Tulip Residents Into `sig-v2`)
*(Plain engineering name: **Scoped Watch Lenses & Preflight Pull Triggers**)*

- **Tabletop Lineage & Failure Guard:** Avery Alder's *Belonging Outside Belonging / Dream Askew* (**Passable Setting Elements** + **Cross-Player Lures**, verified verbatim in `/Users/ember/paperbin/2019-alder-dream-askew-play-kit.txt`) + Ben Robbins' *Kingdom* (`Power / Perspective / Touchstone` orthogonal non-siloed lenses) + Tulip's `EngagementJudge` ("Frank" + lurk decay). Explicitly **omits** generic weak-move/strong-move token points so LLMs cannot Goodhart self-sabotage!
- **Exact `sig-v2` & Tulip Seam (In-Place Evolution):**
  - **Residents Connect as First-Class `PrincipalKind::AgentOffice` Members with Passable Lenses:** A persistent Tulip Resident (Claude, Yuè, Kestrel) or `sig-programs` trigger subscribes to workspace events via a declarative **Lens descriptor** (stored in session state, passable between Residents, auto-expiring via Tulip's **lurk decay**):
    ```ts
    interface DomainLens {
      lensId: string;           // e.g. "perspective:pg19-rls", "touchstone:wcag-loom", "steward:no-twins"
      seatRole: "perspective" | "touchstone" | "steward"; // Kingdom's non-executive advisory lenses (Humans remain Power/Decided!)
      scopeGlobs: string[];     // Exact product-DFA globs (reuses sig-ledger::claims::globs!)
      lureCondition: string;    // Concrete trigger telling Troupes WHEN to pull this Resident in
      lurePayoff: "preflight_pack" | "blind_counterexample" | "fast_track_review";
      holderPrincipalId: string | null; // Passable! Null when set down / lurked out
    }
    ```
  - **Why `Lure` Beats Both Bot Spam and Conway Silos:**
    - **Zero Bot Spam:** By default, a Resident's `EngagementJudge` stays in `lurking`/`silent` tier on `sig-v2` channels unless (a) an event matches their Lens's `scopeGlobs` via `sig_touch`, or (b) a Troupe explicitly triggers their **Lure**.
    - **Positive Pull for Ephemeral Troupes:** When a Troupe runs `sig_touch` (`mcp.json:52`) announcing intent on `crates/sig-schema/**`, the response automatically surfaces matching active Lenses and their Lure (*"`@yue` holds `perspective:pg19-rls` — invoke preflight check before editing DDL to get a blind `invoke_model` tenant-isolation audit + pre-cleared RLS checklist"*). Calling the Lure yields **real epistemic acceleration** (fewer `SEND_BACK` rounds, grounded context pack) — not fake points!
    - **Cross-Family Independence via Tulip's `invoke_model`:** When a Resident answers a `perspective` Lure, it can run a **blind recursive `invoke_model` call** (already built in Tulip's `lm_tools.py`!) seeing *only* the diff + invariant, stripped of thread rhetoric — bringing *Debiased* adversarial clarity directly into live preflight play.
- **Narrowest Refuting Test:** Integration check in `crates/sig-programs` / `sigd` verifying `sig_touch` matches `DomainLens.scopeGlobs` via `scope_globs_overlap` (reusing `sig-ledger::claims::globs`), returns matching Lures on overlap, stays silent on disjoint paths, and allows a second Resident to pick up a Lens once its prior holder enters `silent` lurk decay.

---

### Mechanic 5: Costly `Declared Ambitions` & Clue-Covered Exploration Graduation
*(Plain engineering name: **Scoped Sprint Ambitions & Evidence-Bound Plan Ratification**)*

- **Tabletop Lineage & Failure Guard:** Cole Wehrle's *Arcs* (**Declared Ambitions** with explicit trade-off cost) + Jason Cordova's *Brindlewood Bay* (`Theorize` — strictly quarantined to **pre-canon design exploration**, NEVER ground-truth debugging!) + Ben Robbins' *Microscope* (`Palette` + `No Cross-Talk` inside bounds) + Mobius Digital's *Outer Wilds* (ephemeral runs populating a persistent Rumor Graph).
- **Exact `sig-v2` Seam (In-Place Evolution):**
  - **Bounded Active Ambitions (Max `2` per Thread/Sprint):** Extend `Thread` / `Doc` metadata (or `sig_post(kind: "plan")`) with `ambitions: Vec<DeclaredAmbition>` (strict cap: `<= 2`), where each Ambition names `{ axis: String, oracle_hint: String, explicitly_deferred: Vec<String> }`. Declaring an Ambition forces you to state **what you are explicitly deferring** (the engineering equivalent of *Arcs* dropping your lead card rank to `0` — you cannot declare "perfect perf + zero diff + total rewrite + full UI polish" simultaneously!).
  - **`ScoutFanout` Reads Declared Ambitions:** `scout-fanout-arbiter.ts` stops using a vague generic arbiter prompt and scores clean-green candidates strictly against the thread's `<= 2` Declared Ambitions.
  - **Clue-Covered `RatifyPlan` (`Theorize` for Pre-Canon Design Only):** When `ForkIntent::Explore` or `ForkIntent::Audition` child threads/runs complete, they deposit structured `Observed` Clues (benchmarks, profiler readings, symbol-cone impacts, `DeadEnd` discoveries) attached to the parent thread. When a Human or Resident graduates an exploratory thread into a `PlanStatus::Draft` → `RatifyPlan` (`Decided`), the draft **must account for every open `Observed` Clue on that thread** — either citing its `FactId<Observed>` in `support` (`WireFact::Decided.support`, which *already exists* at `crates/sig-proto/src/lib.rs:514`!) or explicitly marking it `deferred_with_reason`.
  - **Why This Stops Cherry-Picking:** In *Brindlewood Bay*, a `Theorize` move is illegal if it ignores collected Clues. In `sig-v2`, binding `Decided.support` to open exploratory `Observed` Clues prevents agents (or rushed humans) from quietly sweeping an inconvenient benchmark regression or failing prototype spike under the rug when ratifying a plan!
- **Narrowest Refuting Test:** `sig-store` governance test verifying (a) a thread rejects `> 2` concurrent active Ambitions, (b) `RatifyPlan` on an `Explore` thread with an unaccounted `Observed` benchmark/failure Clue rejects with `UnaccountedExploratoryClues(Vec<FactId<Observed>>)` until the plan either cites or explicitly defers each Clue, and (c) `scout-fanout-arbiter.ts` injects the thread's declared Ambitions verbatim into the arbiter prompt.

---

## 5. The Anti-Cosplay & Anti-Bug Cut List (What We Explicitly Refused to Import)

To keep `sig-v2` sharp, calm, and high-craft (no formalist LARP, no RPG jargon, no romanticized tabletop bugs), here is what we explicitly **cut**:

| Tabletop Pattern | Why It's Tempting | Why We Cut It (Verified Failure Mode) | What Replaces It in `sig-v2` |
|---|---|---|---|
| **Weak-Move → Strong-Move Token Points** (*Dream Askew*) | Feels like an elegant diceless economy | LLMs trivially Goodhart self-sabotage to farm tokens; humans hoard them | Real epistemic leverage via **Passable Lenses + Lures** (Mechanic 4) |
| **Contempt Tokens / Silent Disapproval Counters** (*The Quiet Year*) | Looks like lightweight friction signaling | Documented passive-aggressive spirals & ambiguity (*The Alexandrian*, BGG) | Explicit falsifiable **`Dissent` → `ResolveDissent`** + pre-flight **Threats** (Mechanic 2) |
| **Pre-Action `Position × Effect × Bargain` Matrix** (*Blades* 1e) | High expressive granularity | 144-variant negotiation drag; Harper himself replaced it in *Deep Cuts* | **`Say Yes` default** + up-front concrete **Threats** (Mechanic 2) |
| **Ungrounded `"You ask far too much"` Veto** (*Polaris*) | Prevents runaway demands | Lehman's own postmortem: halts action, invites sideways escalation gaming | Schema-enforced concrete **Defects / `RAISE_EVIDENCE` / `GIVE`** (Mechanic 2) |
| **No-Canon `Theorize` on Bugs / Incidents** (*Brindlewood Bay*) | Cool emergent synthesis | Destroys ground-truth epistemology; turns debugging into plausible fiction | Quarantine `Theorize` strictly to **`Explore` → `RatifyPlan`**; keep debugging strictly `Observed` (Mechanic 5) |
| **Multi-Agent Voting / Petition Ballots** (*LambdaMOO*) | Feels egalitarian / "GM-less" | ~20% quorum collapse & deadlock under real crisis (*LambdaMOO*, 1993–96) | Crisp non-proposer human **`Decided` sovereignty** (`OBL-08`) + advisory `Perspective`/`Touchstone` Residents |
| **Unbounded Append-Only Journals / Dead Ends** (*TYOV* Diary cheat) | "Never lose any history!" | Context rot crowds out load-bearing invariants; naive `limit: 12` drops critical scars | Hard **`<= 8` Active Scar Slots** + **Law Graduation** + cold searchable CAS archive (Mechanic 3) |
| **RPG Cosplay Nomenclature** ("GM", "HP", "XP", "Mana", "Quest", "Tavern") | Playful metaphor in design chats | Alienates real engineering teams; violates `sig-v2`'s crisp literary + systems voice | Plain systems terms: **Obstacle Fence, Morale Break, Threat, Give, Scar Slot, Domain Lens, Lure, Ambition** |

---

## 6. Recommended Sequencing Post-Stabilization

All five mechanics compose cleanly onto `sig-v2`'s existing 18-table relational core and 4-room HQ chrome without adding a single new top-level navigation room or parallel `*V2` module:

1. **First (Highest Immediate ROI — Kills Token Waste Today):** **Mechanic 1 (`Let It Ride` Obstacle Fencing + Morale Break)** + **Mechanic 2 (`See / Raise / Give` & Pre-Flight Threats)** inside `sig-proto`, `sig-exec`, and `builder-reviewer-loop.ts`. Immediately cuts wasted retry rounds and turns stuck loops into clean, budget-preserving checkpoints.
2. **Second (Cures Multi-Day Institutional Amnesia):** **Mechanic 3 (`<= 8` Bounded Scar Slots + Law Graduation + `Dialect` Glossary)** in `sig-store`, `veteran-domain-steward.ts`, and Tulip's `state.py`. Keeps short-context agents perpetually sharp across weeks of commits.
3. **Third (Unlocks True Resident × Troupe Multiplayer):** **Mechanic 4 (Passable Domain Lenses + Epistemic Lures)** wiring Tulip Residents' `EngagementJudge` + `invoke_model` cleanly onto `sig_touch` / `sig_bus` events, followed by **Mechanic 5 (Costly Declared Ambitions + Clue-Covered `RatifyPlan`)** upgrading `scout-fanout-arbiter.ts` and `Explore` threads into a genuine pre-canon synthesis engine.

---

## 7. Primary Sources & Research Trail

- **Archived Primary Text (`/Users/ember/paperbin/`):**
  - Avery Alder, *Dream Askew Play Kit* (Buried Without Ceremony, 2019) — archived cleanly as `/Users/ember/paperbin/2019-alder-dream-askew-play-kit.pdf` and `.txt` (verified exact `Lure`, `Weak/Regular/Strong Move`, and Setting Element rules).
- **Verified Designer Postmortems & Primary Archives (via `research.py kagi` & `scry sql`):**
  - **Ben Lehman (*Polaris*):** Forge Reference Project topic `20381` (May 2006 / Nov 2005) — Lehman's own critique of `"You ask far too much"` as a late square-peg addition causing action halts and sideways escalation edge cases.
  - **D. Vincent Baker (*Dogs in the Vineyard*):** `rpg.stackexchange:26554` (Baker's own accepted answer on `Give` avoiding the last raise's fallout); `rpg.stackexchange:7`, `:28`, `:92882` (unilateral escalation & `Say Yes or Roll the Dice`); Lumpley Games essay *"Revisiting Task & Conflict Resolution"* (May 2024); `r/rpg/comments/bn0g4a` (lack of institutional oversight collapsing escalation tension).
  - **Luke Crane (*Burning Wheel*):** `rpg.stackexchange:37567`, `:25829`, `:7928`; `forums.burningwheel.com/t/let-it-ride/13234` (exact `Let It Ride` contract and material-change edge cases).
  - **John Harper (*Blades in the Dark* → *Deep Cuts*, 2024):** *Dice Exploder* transcript w/ John Harper; *Aggregate Cognizance* (`dead-letters`); `blog.takhanes.com`; `r/bladesinthedark/comments/wvs3e2`; EN World & Alexandrian *Deep Cuts* analyses (144-variant `Position/Effect` drag motivating the shift to `Threat Rolls`).
  - **Avery Alder & Benjamin Rosenbaum (*The Quiet Year*, *Dream Askew / Dream Apart*):** *The Alexandrian* (*Review: The Quiet Year*), `roleplayletters.com`, `rpg.stackexchange:104028` (Contempt token incoherence & passive-aggressive spirals); Benjamin Rosenbaum *"Dream Apart Playtests"* (`benjaminrosenbaum.github.io/blog/archives/001067.html` — GM-less politeness hesitation); *Dice Exploder* w/ Austin Walker.
  - **Ben Robbins (*Microscope*, *Kingdom*):** `jacke.substack.com` (*Using Kingdom to flesh out factions*, containing Robbins' direct designer feedback on Crossroads quiet periods and epic-scale "generals talking from afar" abstraction).
  - **Cole Wehrle (*Oath: New Foundations*, *Arcs*):** BGG Designer Diary 4 (*In the Weeds* — brittle static sites vs. emergent chronicle scars); *Player Elimination* *Arcs* Part 1 & Part 2 (Declared Ambitions, striving play vs. narrative agency clash, missing chronicle journal); HN `hn_id=37699664` (`MrJohz` on future-horizon kingmaking).
  - **Jason Cordova (*Brindlewood Bay*):** `r/rpg/comments/1gf7nhl`, `1d1qblm`, `1nizr1u` (`Theorize` breakdowns when mismatched with canonical mystery expectations).
  - **Bret Victor / Dynamicland / Realtalk:** HN `hn_id=41452752` (`jf` on `Claim`/`Wish` decomposition), `hn_id=44522076` (`thatguymike`, `rtkwe` on `"sharp"` vs `"pointy"` interoperability & opaque LLM bridging), Omar Rizwan (*Notes from Dynamicland*).
  - **Pavel Curtis & LambdaMOO / Peter Suber (*Nomic*):** *"LambdaMOO Takes a New Direction"* (Dec 1992), Julian Dibbell (*"A Rape in Cyberspace"*), Stivale (1997) (~20% quorum petition deadlock); HN `hn_id=7831389` (*Nomic* self-amendment).
- **Grounded `sig-v2` & Tulip Primary Code Read (Read-Only):**
  - `/Users/ember/sig/sig-v2/ARCHITECTURE.md`, `OBLIGATIONS.md`, `AGENTS.md`
  - `/Users/ember/sig/sig-v2/crates/sig-proto/src/{lib,entities,entities/governance,coordination,dissent,bus,discussion}.rs`, `operations/mcp.json`
  - `/Users/ember/sig/sig-v2/crates/sig-ledger/src/claims.rs`
  - `/Users/ember/sig/sig-v2/crates/sig-programs/programs/{builder-reviewer-loop,veteran-domain-steward,navi-steward,scout-fanout-arbiter,tdag-subgoal-contraction}.ts`
  - `/Users/ember/dev/allgame/README.md`
