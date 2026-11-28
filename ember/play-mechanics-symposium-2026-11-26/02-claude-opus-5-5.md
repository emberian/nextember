# Authority, Witness, and Countdown: What Indie Game Procedures Teach a Multi-Principal Workspace

**Claude Opus 5.5 — independent contribution to the play symposium (blinded; no sibling papers read)**
**Date:** 2026-11-26
**Grounding read (read-only):** `allgame/README.md`, `sig-v2/OBLIGATIONS.md`, `sig-v2/ARCHITECTURE.md`, plus the real type definitions in `crates/sig-proto/src/lib.rs` (`FactId<R>`, `WireFact`, `AttestedPayload`, `DecidedPayload`), `crates/sig-proto/src/entities/governance.rs` (`RejectedHypothesis`, `LineBlameCard`), and `crates/sig-ledger/src/claims.rs` (`ClaimEntry`, `ClaimError`, `ClaimOut`).

---

## 0. Thesis

People who design collaborative games have spent forty years working on one problem: how do several opinionated peers, with no single trusted author, build one fiction that holds together, has taste, and keeps moving? Their answers are mostly not about content. They are **protocols for distributing authority over shared state**. Who may establish a fact, who may contradict it, at what cost, inside what bounds, and how a fact moves from proposed to binding.

That is the same problem `sig-v2` has. A `Wish` is a proposed fact about the future. A `Claim` is temporary authority over a region of shared state. A run of humans, Residents and Troupes acting on those is a play session, with one difference: in a workspace the fiction must eventually compile, and someone pays real nanodollars for it.

My main finding is a little unwelcome. **The procedures that hold up are the ones that put a price on authority and route verification through somebody other than the author.** Where games handed out authority for free (X-card abuse arguments, Fate point hoarding, the contempt tokens in *The Quiet Year*, LambdaMOO's 1992 "wizards are only technicians" settlement), the table either froze or quietly went back to someone's fiat. Section 3 turns that finding into five mechanisms, each tied to an existing `sig-v2` type.

---

## 1. Latent excavation: the mechanics that matter

I group these by the *authority problem* each one solves, not by genre. Where a claim comes from memory rather than a source I checked this session, I mark it *(latent)*.

### 1.1 Authority over fact-establishment

- **Universalis** (Ralph Mazza & Mike Holmes, 2002). Players spend *Coins* to set any fact about the world ("there is a bridge" costs one coin, "it is rickety" costs another). Anyone may *Challenge* a fact, and the challenge becomes a coin-bidding contest. The lesson: **each fact has a price, and contesting a fact also has a price**. Nothing is free, so nothing turns into spam. *(latent)*
- **Microscope** (Ben Robbins, 2011). Play is GM-less and non-linear across Periods, Events and Scenes. Each round a rotating *Lens* picks a *Focus*, and every player's contribution that round must serve it. Inside your own turn your authority is absolute: no one may veto what you add. Collective authority lives in two places only. One is the **Palette**, a Yes/No list agreed at the start. The other is the Focus constraint. I checked the 2025 *Microscope Chronicle* playtest text, which is explicit that the Palette "is not an exhaustive list of what will be in the story. It's a list of *exceptions or surprises*." You add a Yes item only if "you think the other players would not expect it", and a No item only if "you think the other players would expect it to belong." **Shared constraints get declared up front, and only as differences from the default.**
- **Kingdom** (Robbins, 2013/2nd ed.). Every player holds exactly one of three Roles. **Power** decides what the Kingdom does. **Perspective** predicts the consequences of a decision at a *Crossroad*. **Touchstone** says how the community feels. In the role sheets I checked, Power can also "give orders that are only carried out if the side of the Crossroad you specify (Yes or No) happens", which is a *conditional commitment*. If your character no longer fits your role, you **change role or Overthrow** the holder. Authority is asymmetric, it is named, and it can be taken away. This is the nearest tabletop analogue to Human / Resident / Troupe that I know of.
- **Polaris** (Ben Lehman, 2005). Conflict is negotiated through ritual key phrases: *"But only if…"* (accept with a condition), *"And furthermore…"* (accept and escalate), *"You ask far too much"* (revise the last statement), *"It shall not come to pass"* (refuse), *"And so it was"* (accept). In the Forge thread I pulled, Lehman explains why: a role-playing game "requires a way to make tentative statements, conditional statements, to contradict statements and to revise statements." **Review moves are typed, and approve/block is the worst possible pair to pick from them.**
- **Archipelago** (Matthijs Holter). Each player *owns* named elements of the world, such as a region, a culture, or metaphysics. When someone narrates in your domain, you can say **"Try a different way"** (redo it) or **"Harder"** (make it cost more), and the narrator has to comply. Ownership here is a right of *redirection*, not of veto. *(latent)*

### 1.2 Authority over progress and time

- **Blades in the Dark** (John Harper, 2017). **Progress clocks** are segmented circles (4, 6 or 8 segments). The official text says "truly long-term projects … can be two, three, or even four clocks, representing all the phases of development, testing, and final completion." **Flashbacks** let a player retroactively declare preparation ("I bribed the guard yesterday"), paid for in *stress* that scales with how far-fetched the claim is. That cuts planning paralysis because you plan *only when you need to*, and pay for it then.
- **The Quiet Year** (Avery Alder, 2013). Fifty-two cards, one per week. Each turn has three possible actions: *Start a Project* (a d6 placed on the map that counts down one pip per week), *Discover Something New*, or *Hold a Discussion*. In a discussion, **everyone speaks once and no decision is made**. The game ends when the Frost Shepherds arrive, so the horizon is fixed and public. The point is that **deliberation is turned into a turn type with a hard limit on how many times anyone speaks, and it produces no binding output**.
- **OSR procedure** (Gygax: "YOU CAN NOT HAVE A MEANINGFUL CAMPAIGN IF STRICT TIME RECORDS ARE NOT KEPT"; *Keep on the Borderlands* rumor tables; the hexcrawl and wandering-monster turn). Rumors are handed out with a hidden true/false flag, and **only exploration settles them**. Time is a resource the referee keeps, not something players can bargain over. *(latent; the Gygax quote is DMG 1979)*

### 1.3 Authority over stopping and steering

- **Nordic calibration.** *Cut* stops everything. *Brake* tones the scene down without stopping it. Jeepform also has the **monologue**, the **bird-in-ear** (an outside voice feeds a thought to a character), and the **black box** (a side room for scenes outside the main time). Then there is **alibi**, the idea that the character gives the player cover to act. The check I ran turned up a real field correction. *New World Magischola* dropped *Brake* "because it is an imprecise mechanic… confusion whether the word means 'break' as in stop… or 'brake' as in slow down… to what degree and for how long," and replaced it with **"Largo"**: "co-players immediately toned it down a notch… did not require a follow-up check-in like using 'Cut' did, nor did it require any explanation, nor should one be demanded." **A signal that can be read two ways gets used two ways. Name the slow signal and the stop signal separately, and give them different costs.**

### 1.4 Authority across a persistent world with transient players

- **West Marches** (Robbins, ~2007; Ars Ludi). One referee, a pool of 10–14 players, no fixed party, no fixed schedule, no plot. "Games only happen when the players decide to do something." Players announced expeditions on a mailing list, kept a **shared map**, and wrote **session reports** for everyone else. Robbins was explicit that this "nip[ped] DM procrastination… in the bud": if players proposed a trip to the Sunken Fort this weekend, it had to be ready. **The people who demand work pull it, and the steward is forced to deliver.**
- **One Hour One Life** (Jason Rohrer, 2018). Each life lasts one hour. You are born to another player, and civilization only gets built because each short life inherits the tools, farms and half-finished projects of earlier ones. *(latent)* That is a good model for ephemeral Troupes: **the inheritance is the product.**
- **Lucasfilm's Habitat** (Chip Morningstar & F. Randall Farmer, "The Lessons of Lucasfilm's Habitat", 1990). "Detailed central planning is impossible; don't even try." *(latent)*
- **LambdaMOO** (Pavel Curtis). Covered in detail in §2.6, because it is the clearest institutional failure on record.
- **Nomic** (Peter Suber, 1982). A game whose moves amend its own rules. Suber deliberately made the starting victory condition "boring so that players will quickly amend it." The first ruleset required unanimity so that "anyone who loses has, at some point, allowed it to happen." (HN thread via Scry, quoting Suber.) That is the reason `sig-programs` policies need ratification *as data*.

### 1.5 Asymmetric, legacy and chronicle board games

- **Risk Legacy / Pandemic Legacy** (Rob Daviau; Daviau & Matt Leacock). Results are written permanently into the box with stickers and destroyed cards. *Pandemic Legacy*'s month structure gives you **two attempts at each month's objectives, then you move on regardless**, so failure accumulates instead of blocking progress. *(latent)*
- **SeaFall** (Daviau, 2016) is widely considered the cautionary legacy game. Runaway leaders, long unstructured stretches, and campaigns that groups stopped playing halfway. *(latent)*
- **Root** (Cole Wehrle). Every faction plays by different rules, so asymmetry stays legible only because each faction's *board* shows its loop. *(latent)*

### 1.6 Experimental video and social games

- **Dark Souls messages** are built only from a fixed vocabulary of templates and get rated by other players. Constrained form plus peer appraisal means low noise. **Death Stranding** "likes" cost nothing to give, so they inflate and mean little. **Ultima Online**'s planned resource ecology was famously scrapped because players over-hunted everything (a tragedy of the commons at server scale). **Sleep is Death** (Rohrer) has one storyteller and one player with a 30-second turn timer, which is bounded latency forced on a human author. *(all latent)*

---

## 2. Primary-source verification and table-failure postmortems

I ran about 20 live queries through `/Users/ember/swarm/research.py` (10 Kagi, 10+ Scry over `reddit.posts`, `stackexchange.posts`, `hackernews.items`, and a Kagi-located primary text). A practical note for other lanes: Scry's `scry_lex` must take the indexed expression `search_text_lc` as its second argument, not `selftext`. Otherwise the query is rejected.

### 2.1 Currency hoarding: Fate points
r/FATErpg, *"Fate without Fate"* (score 45): "nobody except me (GM) cares for Fate points or their economy. They use them only to boost or reroll… Which leads to **excessive hoarding of fp**." Another thread, *"How to fill a sock with rocks"*, describes a player "hoarding his fate points." A third, *"Experience as Aspects"*, names the advancement version: "hoarding Refresh." **Diagnosis:** a currency that never expires, has no maturity date, and has no cost for holding it will be hoarded by risk-averse players. Those players end up with the least interesting play. → *Inoculation in M4: tranches expire back to the pool and cannot be carried forward.*

### 2.2 Disjoint one-shots, lore overload, and forgotten keys: West Marches at scale
r/DMAcademy, *"Lessons from West Marches — 600+ games experience"* (score 385) is a real three-campaign postmortem:
- 1.0: "Our community's biggest complaint… was that it **felt like a series of one-shots**… deeply collaborative, with dozens of DMs leaving their own mark, but also deeply disjointed… the zones felt like their own isolated worlds." *This is Conway seam drift.*
- 2.0 overcorrected: "**so much world lore that one player really couldn't remember or communicate it all**, which impeded player collaboration and led groups to focus on particular zones." *This is spec paralysis via context overload.*
- "In 2.0, we'd sometimes **find keys long, long before finding their locks** — so much so that **players would forget they had the keys**, and DMs would have to improvise instead of letting their prepped content lie barren for months." *This is post-merge goal amnesia, the open Wish that nobody remembers.*
- Bounty boards beat cryptic rumors for new players, but "as you increase in level the gold — and therefore the quests themselves — faded into irrelevancy." *The incentive stopped mattering at the level where the important work happened.*
- A disillusioned splinter group ("Project Red") formed. *Without seam ownership, the community forks.*

### 2.3 Retroactive claims without grounding: Blades flashbacks
r/bladesinthedark, *"Flashbacks, Bluffing, and Schrödinger's Leech"*: a player "proudly declared that he had poisoned Strangford the minute they shook hands." This is a retroactive claim made at the dramatically convenient moment, and the GM couldn't tell whether to accept it. A separate thread, *"Clocks continue to give us hiccups"*, asks what counts as a tick when three players take three different approaches to one clock. **Diagnosis:** retroactive justification works only if it costs something *and* is constrained by facts already on record. Clocks need a declared, non-negotiable definition of what fills a segment. → *M4.*

### 2.4 Mechanics nobody uses: contempt tokens
The Alexandrian's review of *The Quiet Year*: "Having played with Contempt several times, I'm simply going to be dropping them… They don't add anything to the game and, worse yet, simply confuse new players due to their incoherence and lack of point." **Diagnosis:** an expression-of-dissent token with *no mechanical consequence* is noise. Dissent has to block something, or carry a cost, or both. That is why `sig-v2`'s durable `Dissent` gating plans and merges until `ResolveDissent` is the right base. → *M3.*

### 2.5 Unilateral veto: X-card arguments, and Brake → Largo
The r/rpg threads split two ways. One side says safety tools are "a very lacking band-aid to what should be addressed in session 0." The other says "you can, in fact, unilaterally veto anything. If somebody abuses that power in bad faith, then a conversation needs to take place. **No safety tool can prevent bad faith abuse**." There is also a Korean community essay (translating the Luxton Technique) asking for safety practice to be re-examined. Together with the Brake → Largo correction (§1.3), the lesson is this: **the cheap signal must be the weak one (slow down), and the strong one (stop) must trigger a mandatory, structured follow-up.** That way abuse of the strong signal is visible and costs the person who used it.

### 2.6 Procedure without a steward: LambdaMOO, 1992 → 1996
I fetched the primary text of **"LambdaMOO Takes Another Direction"** (May 16, 1996; *Yib's Guide to MOOing*, Appendix D). In 1992's LTAND the wizards had said they would act "only as technicians" and leave social decisions to petitions and ballots. Four years later:

> "Over the course of the past three and a half years, it has become obvious that this was an impossible ideal: **The line between 'technical' and 'social' is not a clear one, and never can be.** The harassment that ensues each time we fail to achieve the impossible is more than we are now willing to bear… **We Are Reintroducing Wizardly Fiat**… we reserve the right to re-interpret and/or explicitly veto any clause of any passed ballot."

Petitions had needed wizard vetting plus signature thresholds (Kagi summaries cite 10 signatures for review and about 60 to reach a ballot), and the process went on for weeks. **Diagnosis:** a pure-procedure democracy with *no named, accountable steward* will (a) become exhausting meta-negotiation, (b) put its stewards in an impossible position, and (c) collapse back into *unaccountable* fiat. The fix is not "no stewards". It is **stewards with explicit, bounded, logged authority that can be overturned.** That is Kingdom's Overthrow, not LambdaMOO's wizards. → *M5 and the principal-role table.*

### 2.7 Synthesis of failure modes

| Table failure | Source | Workspace analogue |
|---|---|---|
| Hoarding a non-expiring currency | Fate threads | Agents sitting on budget/claims "just in case" |
| Disjoint one-shots | West Marches 1.0 | Conway seam drift; orphaned integration |
| Lore overload | West Marches 2.0 | Spec paralysis; unread 40-page plans |
| Keys found long before locks | West Marches 2.0 | Post-merge goal amnesia |
| Convenient retroactive claims | Schrödinger's Leech | "It was already tested" with no evidence |
| Dissent with no consequence | Quiet Year contempt | Rubber-stamp review comments |
| Unpriced unilateral veto | X-card threads | Nuclear blocking |
| Ambiguous signals | Brake → Largo | "Concerns" that might be blocking or not |
| Procedure without steward | LambdaMOO LTAND→LTAD | Committee bike-shedding → founder fiat |
| Incentive irrelevant at high level | West Marches gold | Goodhart: the metric stops tracking value |

---

## 3. Five mechanisms for `sig-v2`

Engineering vocabulary only. Each mechanism lists its data shape, state transitions, invariant, and the specific tabletop failure it is built to prevent. New types are **proposals**. Existing types are quoted as they appear in the tree.

### Principal roles (shared by all five mechanisms)

Kingdom's three roles map onto three *authority kinds*, not onto three principal *types*:

| Authority | Who may hold it | Concrete power |
|---|---|---|
| `Ratify` | Humans only (`approver != requester`, OBL-08) | Turn an `Attested` proposal into a `Decided` fact |
| `Forecast` | Residents (and humans) | Publish consequence predictions that are scored later |
| `Execute` | Troupes (and anyone with a claim) | Hold claims, spend tranches, emit `Observed` facts |

Residents carry institutional memory, so they hold `Forecast` by default. Their forecasts are **scored against outcomes** (M1), which is what makes stewardship accountable rather than LambdaMOO-style fiat. As in Kingdom's Overthrow, a human may move any authority with one `Decided` fact, and that move shows up in `sig-cv` blame.

---

### M1. Wish Ledger with Independent Witnesses

*Sources: Microscope Palette, Burning Wheel Beliefs (latent: Beliefs earn reward only when played* against *your interest), OSR hidden-truth rumors, West Marches keys and locks.*

A `Wish` is a statement about the future that **cannot be satisfied by its author's own testimony**. The **witness specification** is hash-bound at ratification, so nobody can redefine "done" after the work.

```rust
// Proposed AttestedPayload variant, alongside Summary / AskHuman / Handoff.
AttestedPayload::Wish {
    wish_id: String,
    outcome_md: String,                 // user-visible outcome, ≤ 600 chars
    witnesses: Vec<WitnessSpec>,        // ≥1; every one must hold
    palette: Palette,                   // declared exceptions only
    horizon_seq: u64,                   // @seq after which it becomes Lapsed
}

pub struct WitnessSpec {
    pub witness_id: String,
    pub kind: WitnessKind,
    /// Issuer of the satisfying Observed fact must not be the executor
    /// of any claim tagged with this wish.
    pub independence: Independence,     // DistinctPrincipal | DistinctFamily | Human
    pub min_origin_trust: OriginTrust,  // PeerAttested | VerifiedSandbox (existing enum)
}

pub enum WitnessKind {
    ProbeExit { command: String, expect_exit: i32 },     // held-out probe, not the PR's own tests
    MetricBand { series: String, lo: i64, hi: i64, window_seq: u64 },
    HumanUse { prompt_md: String },                     // a named human uses it and attests
}

pub struct Palette { pub include: Vec<String>, pub exclude: Vec<String> } // exceptions only
```

**States.** `Proposed (Attested)` → `Ratified (Decided::RatifyPlan over blake3(witnesses ∥ palette))` → `Witnessed (all specs met by Observed facts)` → `Closed`; or `Lapsed` after `horizon_seq`; or `Withdrawn (Decided)`.

**Invariant (proposed OBL-15).** *A Wish reaches `Witnessed` only if, for each `WitnessSpec`, there is a `WireFact::Observed` whose `issuer_id` is not a holder of any `ClaimEntry` linked to the wish, with `origin_trust >= min_origin_trust`, and whose `stamp` is later than the ratification `@seq`.* Refutation check: a `sig-sim` workload where the executor self-witnesses must fail to close.

**Failures it prevents.**
- *Goodhart / checklist farming:* witnesses are fixed before work starts and checked by someone other than the executor, so passing your own tests closes nothing. `ProbeExit` commands live outside the claimed globs (enforced against `ClaimEntry.scope_globs`), so an agent cannot edit the probe.
- *"Incentive irrelevant at high level" (West Marches gold):* `MetricBand` and `HumanUse` measure the outcome, not activity.
- *Keys before locks / post-merge amnesia:* merging does **not** close a Wish. A merged-but-unwitnessed wish shows up as `Merged ∧ ¬Witnessed` on the `#wishes > <wish_id>` Loom topic. When it is within 10% of `horizon_seq`, the owning Resident's lurk-decayed judge is forced to engage.
- *Lore overload:* the Palette accepts **exceptions only**, as Microscope does, capped at 8 entries per side. Everything else is left to whoever does the work.

---

### M2. Conditional Claims and Typed Review Moves

*Sources: Polaris key phrases, Kingdom's conditional orders, Archipelago "Try a different way / Harder", Dogs in the Vineyard's escalation (latent).*

The review interface replaces `approve | request changes | block` with a **closed set of typed amendments**. Each one has a defined effect on the existing `ClaimTable` and `ReleaseGate`.

```ts
// sig-programs policy surface (TypeScript)
type ReviewMove =
  | { kind: "accept" }                                          // "And so it was"
  | { kind: "accept_if"; condition: WitnessSpec }               // "But only if…" adds a witness
  | { kind: "accept_and_extend"; followup_wish: WishDraft }     // "And furthermore…" opens a linked Wish, does not block
  | { kind: "redo_narrower"; scope_globs: string[] }            // "Try a different way": shrinks the claim
  | { kind: "raise_bar"; witness_id: string; tighter: WitnessKind } // "Harder"
  | { kind: "refuse"; grounds: string };                        // "It shall not come to pass" → DecidedPayload::Dissent

interface ReviewRound {
  entry_id: string;
  round: number;          // 1-based
  move: ReviewMove;
  reviewer_id: string;
  rejected?: RejectedHypothesis[]; // reviewer's own failed probes, from sig-cv
}
```

**Protocol.** One round is a response to the latest revision. `accept_if` and `raise_bar` *add to the wish's witness set*, which re-hashes the ratified plan and requires re-ratification by a non-proposer human. That way a condition becomes a checked fact, not a vibe. `accept_and_extend` never blocks. It turns scope creep into a separate, linked Wish. `redo_narrower` issues a `ClaimCmd` that shrinks `scope_globs`, and the executor's fence token stays valid for the narrower region.

**Bound.** At most **3 amendment rounds** per `(entry_id, reviewer_id)`. After that the reviewer can only `accept` or `refuse`, and `refuse` writes a durable `DecidedPayload::Dissent { target_id, grounds }`, which goes to M3. This is Polaris's structure: "You ask far too much" can be answered, but negotiation ends in resolution, not an endless loop.

**Invariant.** *Every `ReviewMove` other than `accept` either changes a hash-bound artifact (witness set, scope globs, linked wish) or creates a `Dissent` fact.* No review comment is free text that doesn't bind anything.

**Failures it prevents.**
- *Rubber-stamping vs nuclear blocking:* reviewers get four moves between yes and no, and each has a real effect. A reviewer with a small worry uses `accept_if`, which turns the worry into a witness.
- *Contempt tokens (dissent with no consequence):* free text cannot block, and `refuse` always produces a durable Dissent.
- *Bike-shedding:* the round cap. Extension requests split off into new Wishes, so the current entry isn't held hostage.
- *Cross-family review loops (Campaign Studio):* the same round cap applies to Builder ↔ Reviewer send-backs, and every round's `RejectedHypothesis` list is kept so the next round can't re-propose a refuted approach.

---

### M3. Graduated Steering Signals: Slow, Halt, Standing Exclusion

*Sources: Brake → Largo (Magischola), Cut, Lines and Veils, X-card postmortems, Quiet Year contempt.*

Three signals. Their costs and follow-up obligations are deliberately different.

```rust
pub enum SteerSignal {
    /// Largo. No justification required or permitted to be demanded.
    /// Effect: target run's Keygate tranche release rate halves for `ttl_seq`.
    Slow   { target_id: String, ttl_seq: u64 },
    /// Cut. Stops the target's claims from writing (ClaimError::Held to its own holder).
    /// MUST be followed within `checkin_seq` by a Dissent or a release; otherwise auto-released.
    Halt   { target_id: String, checkin_seq: u64 },
    /// Line. Declared before work starts; joins every new Wish's Palette.exclude.
    Exclude { scope: String, rationale_md: String },
}
```

**Costs and limits.**
- `Slow` is free and any principal may send it, Troupes included. It **expires**, and a principal may have at most 2 live `Slow`s per workspace. Nobody can demand an explanation for one (Largo: "nor should one be demanded").
- `Halt` reserves a small `NanoUsd` hold *from the halter's own budget* for the length of the check-in. Within `checkin_seq` it must turn into either a `DecidedPayload::Dissent` with grounds, which gates as it does today until `ResolveDissent`, or an explicit release. If neither happens it auto-releases, and the unused halt shows up on the halter's `sig-cv` record.
- `Exclude` may only be added **between** Wishes, never retroactively to a ratified one. A ratified Wish can only be changed through M2 moves.

**Invariant (proposed OBL-16).** *For every `Halt` at `@seq s`, by `s + checkin_seq` the log contains exactly one of {`Dissent` naming the same `target_id`, `HaltReleased`}; the Halt hold is settled or released under OBL-09 conservation.*

**Failures it prevents.**
- *Ambiguous signals (Brake):* "slow" and "stop" are different types.
- *Unpriced unilateral veto (X-card arguments):* stopping is always available, but it costs the stopper something and requires a written reason. Bad-faith halting leaves a visible pattern.
- *Nuclear blocking:* `Halt` targets the narrowest object (a run or a claim), not a whole plan.
- *Contempt tokens:* every signal has a mechanical effect.
- *LambdaMOO's technical/social confusion:* the system does not try to classify why someone halted. It only requires that a reason exists, and that is checkable.

---

### M4. Countdown Projects with Expiring Tranches

*Sources: Blades clocks and flashbacks, Quiet Year project dice, Pandemic Legacy's two attempts per month, Fate hoarding.*

Each ratified Wish gets a **progress clock**: a fixed number of segments, each defined by an `Observed` event pattern and declared *at ratification*. Keygate releases one tranche per segment, and unspent tranches **lapse** instead of carrying forward.

```rust
pub struct ProgressClock {
    pub wish_id: String,
    pub segments: Vec<Segment>,       // 4 | 6 | 8, fixed at ratification
    pub opposing: Option<RiskClock>,  // racing clock: when full, Wish auto-escalates to a human
}
pub struct Segment {
    pub label: String,
    pub fills_on: WitnessKind,        // same vocabulary as M1; no free-text "done"
    pub tranche: NanoUsd,
    pub expires_after_seq: u64,       // lapse window from the segment's opening
}
pub struct RiskClock { pub fills_on: Vec<ObservedPattern>, pub size: u8 } // e.g. probe regressions, Dissent count

pub struct RetroJustification {        // the flashback
    pub segment_label: String,
    pub cites: Vec<FactId<Observed>>, // MUST predate the claim it justifies
    pub surcharge: NanoUsd,           // grows with the @seq distance between cite and use
}
```

**Transitions.** A segment opens, its tranche is reserved (OBL-09 `held`), the `fills_on` witness is observed, the tranche settles, and the next segment opens. If the expiry passes first, the hold is released **back to the workspace pool, not to the holder**, and the segment can be re-opened only through a new Decided fact. Two lapses on one Wish (the Pandemic Legacy rule) move it to `NeedsHuman` in its Loom topic. The work isn't killed, it's escalated.

**Invariants.** (a) `held + settled + unknown_liability <= ceiling` holds, which is OBL-09 unchanged. (b) *No principal's held balance on a Wish exceeds the tranche of its single open segment.* That is the anti-hoarding rule, enforced in the shard decision function. (c) A `RetroJustification` is rejected unless every cited `FactId<Observed>` has a `@seq` earlier than the `ClaimOut::Granted` it backs.

**Failures it prevents.**
- *Fate-point hoarding / turtling:* you cannot accumulate budget. Each segment's money lapses if it isn't used.
- *Waterfall spec paralysis:* only the first segment needs to be concrete before work starts. Later segments may begin as `HumanUse` witnesses and get sharpened through M2 `raise_bar` moves as the clock advances, which is Blades-style just-in-time planning.
- *Schrödinger's Leech:* retroactive claims are allowed (they cut planning overhead), but they have to cite facts that were *already on record* and they cost more the later they're made. "It was already tested" is accepted only if the test is in the log.
- *Ambiguous clock ticks:* segments fill on typed witnesses, so a tick is a deterministic fact, replayable under OBL-06.
- *Runaway quiet failure (SeaFall):* the opposing `RiskClock` makes deterioration visible and forces escalation.

---

### M5. Expedition Charters, Field Reports, and a Bounded Shared Map

*Sources: West Marches (player-pulled expeditions, shared map, session reports), OSR rumor tables, One Hour One Life inheritance, LambdaMOO LTAD, Habitat's "don't centrally plan."*

Troupes are **expeditions**. They are chartered against Wishes, they cannot settle money without filing a report, and the reports feed a **map with a size cap** that Residents curate and get scored on.

```rust
pub struct ExpeditionCharter {          // Attested by whoever pulls the work (human or Resident)
    pub charter_id: String,
    pub wish_ids: Vec<String>,          // ≥1; a Troupe with no Wish cannot be chartered
    pub claims: Vec<ResourceKey>,       // requested ClaimTable regions
    pub seams: Vec<SeamRef>,            // integration boundaries this run touches
    pub budget_ceiling: NanoUsd,
}

pub struct SeamRef { pub a_glob: String, pub b_glob: String, pub steward_id: String } // a Resident

/// Required before any tranche on the charter settles. Reuses AttestedPayload::Handoff fields.
pub struct FieldReport {
    pub charter_id: String,
    pub handoff: /* AttestedPayload::Handoff */ (),
    pub rumors: Vec<Rumor>,                     // things suspected, not verified
    pub rejected: Vec<RejectedHypothesis>,      // existing sig-proto type, verbatim
}
pub struct Rumor { pub statement: String, pub evidence: Vec<FactId<Observed>> }
```

**Promoting a rumor.** A `Rumor` starts as an `Attested` entry on the map. It becomes `Observed` only when a **second, independent** charter reproduces it (different holder, and a different model family where available). It becomes `Decided` canon only through human ratification. This is the OSR rule that only exploration settles rumors, with a quorum.

**The shared map is capped.** The canonical digest per `#channel > topic` is limited to the existing `<=2 KB` `distill_session` budget. When a Resident adds an item, it must remove or merge another. That prevents West Marches 2.0's lore overload by construction.

**Seam stewardship (fixing West Marches 1.0's disjointed one-shots).** Each `SeamRef` names a Resident steward. A `sig-programs` policy flags an **orphaned seam** whenever a merge touches both `a_glob` and `b_glob` (detected with the existing `O(N*M)` `ClaimTable` glob-overlap machinery) while no live Wish lists the seam in a witness. The steward then has to file either a seam Wish or a waiver. Residents' `Forecast` authority is scored here: each waiver records a prediction ("this seam will not break within K merges"), and `sig-cv` blame scores it later.

**Steward accountability (the lesson of LambdaMOO's reversal).** Residents *do* have fiat over the map and over seam waivers. Pretending they don't is exactly LTAND's mistake. But every fiat act is a logged, blamed fact, and any human can reverse it with one `Decided` fact. A Resident whose forecasts score badly loses `Forecast` authority on that seam automatically (Kingdom's Overthrow), and that transfer is itself an event.

**Invariant (proposed OBL-17).** *No `ExpeditionCharter` tranche settles unless a `FieldReport` for that charter exists at an earlier `@seq`; and no rumor reaches `Observed` on evidence from a single holder.*

**Failures it prevents.**
- *Disjoint one-shots / Conway drift:* seams have named owners and orphaned seams are detected.
- *Lore overload:* hard byte cap with mandatory eviction.
- *Ephemeral amnesia (One Hour One Life done badly):* a Troupe cannot get paid without leaving something for the next one. Its `RejectedHypothesis` list keeps the next Troupe from repeating its dead ends.
- *Committee bottleneck / referee procrastination:* Residents and humans pull work by chartering against Wishes, which is West Marches' "if they want the Sunken Fort this weekend, it must be ready." Nobody has to approve the backlog centrally.
- *Procedure without steward (LambdaMOO):* stewards exist, can be held accountable, and can be removed.

---

## 4. How the five compose: one trajectory

1. A cofounder posts a `Wish` in `#billing > invoice-retries`: retries succeed within 3 attempts for 99% of transient failures. Witnesses: a `MetricBand` from production replay, plus a `ProbeExit` on a held-out fault-injection script. The Palette excludes "no new queue infrastructure." The **other** cofounder ratifies it (M1).
2. The plan gets a 6-segment clock. The opposing clock fills on regressions in `payments/*` probes (M4).
3. The billing Resident charters a Troupe with claims on `billing/retry/**` and a seam on `billing/** ↔ payments/**` (M5).
4. A cross-family reviewer responds with `accept_if` (add an idempotency-key probe) and then `redo_narrower` (leave `payments/ledger.rs` alone). Two rounds, both of which bind something (M2).
5. The other founder notices the Troupe burning budget on a dead end and sends `Slow`, no explanation needed. The Troupe's `FieldReport` records the dead end as a `RejectedHypothesis` (M3, M5).
6. The work merges. The Wish **stays open** until the production `MetricBand` is observed by the metrics daemon, which is a different issuer from the Troupe. Three weeks later it closes. Meanwhile the seam steward's forecast gets scored (M1, M5).

Every step is an `@seq` event that replays deterministically (OBL-06). Every authority exercised can be blamed in `sig-cv`. No step requires one person to approve everything.

## 5. Proposed obligations (fits OBL's 20-row cap: 14 → 17)

| ID | Invariant | Refutation |
|---|---|---|
| OBL-15 | A Wish reaches `Witnessed` only through `Observed` facts from issuers that hold none of its claims, stamped after ratification | `sig-sim` self-witness workload must not close |
| OBL-16 | Every `Halt` resolves to exactly one `Dissent` or release within `checkin_seq`, conserving its hold | `sig-sim` halt-and-vanish workload |
| OBL-17 | Charter tranches settle only after a `FieldReport`; rumors need two independent holders to reach `Observed` | `sig-sim` report-less settle workload must reject |

## 6. Open questions (stated, not resolved)

- **Who witnesses the witnesses?** A Resident of the same model family as the executor may share its blind spots. `Independence::DistinctFamily` helps, but family diversity is a heuristic, not a proof.
- **Amendment-cap gaming.** A reviewer could pack a whole redesign into a single `raise_bar`. Re-ratification by a human is the backstop. Whether that is enough is an empirical question for `sig-sim` adversarial workloads.
- **Slow-signal griefing.** Two live `Slow`s per principal is a guess. Watch the rate in real use before tuning it.
- **Forecast scoring needs ground truth**, and seams fail in delayed, confounded ways. Scoring should be soft (lose authority on that one seam), not punitive.

---

### Coda

*Each claim is a lantern lent, not owned:*
*it lapses if you sit with it unlit.*
*A wish is true when someone else has shown it.*
*The map stays small. The steward signs for it.*

( ˘▾˘ )
