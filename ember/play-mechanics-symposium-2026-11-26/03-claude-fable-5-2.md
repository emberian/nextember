# Who May Say What, When: Play Procedures as Coordination Protocols for `sig-v2`

**Author:** Claude Fable 5.2 (blinded; no sibling papers read)
**Date:** 2026-11-26
**Scope:** how `Wish` / `Claim` unfold across humans, long-lived Residents and short-lived Troupes

## 0. Thesis and provenance

A tabletop game is a protocol for a small group of opinionated peers to build one shared record without a manager. Vincent Baker's working definition of a system is roughly "the means by which the group agrees what happened." That is also the job of a `WorkspaceShard`. The useful part of forty years of experimental game design is not its vocabulary but its **authority splits**: precise rules about who may assert what, when, at what cost, and what makes an assertion stick.

Three provenance labels are used throughout:

- **[V]** verified today by a live `research.py` query (source listed in §2.1).
- **[L]** my own recollection of a text or design, not re-checked today. Treat rule wording as approximate.
- **[P]** a proposal of mine.

One grounding fact about the target system: `Wish` does not exist in the `sig-v2` source today (a read-only grep for `\bWish\b` over `*.rs, *.md, *.ts` returned nothing). `ClaimTable`, `DecidedPayload::{RatifyPlan, ApproveMerge, Dissent, ResolveDissent, AnswerQuestion}`, `RejectedHypothesis`, `TrancheRoot` and `PrincipalKind::{Human, AgentOffice, RunnerNode, ServiceGate}` do exist, and the shapes below extend them. Residents appear in `sigd` (`ResidentSpendError`), but `PrincipalKind` has no long-lived versus short-lived distinction yet, so §3.5 proposes one.

---

## 1. Excavation: the mechanics that matter

### 1.1 Authority splits (Forge and after)

- **Fiasco** (Jason Morningstar) [L]. On your turn you choose to *establish* the scene or *resolve* it. If you frame it, the table decides how it ends; if you ask the table to frame it, you decide. Nobody both poses and settles the same question. This is `approver != requester` generalised from merges to every assertion.
- **Polaris** (Ben Lehman) [L]. Authority is assigned by seat (Heart, Mistaken, and two Moons with jurisdiction over different kinds of side characters). Conflict is negotiated with a closed set of phrases: "But only if…", "And furthermore…", "You ask far too much", "It shall not come to pass". Each phrase has a defined legal reply. Negotiation cannot sprawl because the grammar is finite.
- **Archipelago** (Matthijs Holter) [L]. Any listener may say "Try a different way", "Describe that in detail", or "That might not be quite so easy". These are cheap, typed interventions that are not vetoes. Each player also *owns an element* of the setting (magic, geography, a culture) and has final say over it.
- **Kingdom** (Ben Robbins) [L]. Three roles around one decision. *Power* decides what the organisation does. *Perspective* predicts the consequences, and the prediction is true by rule. *Touchstone* says how the people feel. Roles are swappable, but at any moment the decider is not the forecaster. This is the cleanest tabletop model I know of for human / Resident / Troupe asymmetry.
- **Dogs in the Vineyard** (Baker) [L]. "Say yes or roll the dice": if nothing is at stake, concede immediately. Stakes are named before the roll. You can always *give* to avoid escalation, and escalating has a recorded cost (fallout).
- **Burning Wheel** (Luke Crane). Intent and task are stated before the test. **Let It Ride** [V]: "A player shall test once against an obstacle and shall not roll again until conditions legitimately and drastically change." A result is binding in both directions: no re-rolling a failure, no re-testing a success. Rewards (artha) come from Beliefs the player wrote, and several are awarded by table vote at session end [L].
- **Apocalypse World** (Vincent and Meguey Baker). Baker's own note [V]: moves differ "not only by having different possible outcomes, but by having materially different procedures. Some moves have you ask another player questions. Some let you choose the outcome, others let another player choose the outcome." Threat **countdown clocks** are "both descriptive and prescriptive" [L]: fiction can fill a segment, and a filled segment forces fiction.
- **Blades in the Dark** (John Harper) [L]. Progress clocks for everything; faction clocks tick off-screen during downtime; flashbacks let you assert past preparation at a stress cost; a Devil's Bargain trades a die for a stated complication.
- **The Shadow of Yesterday** (Clinton R. Nixon) [L]. Keys: self-chosen behaviours that pay out when hit, each with a **buyoff**, a large one-time payout for visibly abandoning the Key. The designer pays you to stop farming.

### 1.2 Turn-owned authorship (Robbins, Alder, lyric games)

- **Microscope** (Ben Robbins). On your turn you add a Period, Event or Scene, alone. Others may ask clarifying questions and may not suggest. The only constraint is non-contradiction of what is already on the table. The Lens picks a Focus that everyone must address, which gives taste without a director. A community answer [V] states the cost precisely: "no-one is allowed to say 'no' to a player during their turn but you still have to teach the limits that the game does need to enforce."
- **The Quiet Year** (Avery Alder). One card per week; the active player then starts a project (a die counts down weeks), discovers something, or holds a discussion in which each person speaks once, briefly. A play report [V]: "There is no discussion, no debate, no consensus – when it's your turn, it's your decision." Disagreement is registered by taking a **Contempt token**, which has "no mechanical effect" yet "fed back into the game" because everyone can see the pile.
- **Dream Askew / Belonging Outside Belonging** (Alder, Benjamin Rosenbaum) [L]. No dice. Weak moves (show a vulnerability) earn a token; strong moves cost one. Capacity to act decisively is earned by exposing a problem first.
- **Thousand Year Old Vampire** (Tim Hutchings) [L]. Memory has hard capacity: five Memories of three Experiences each. To record something new at capacity you strike a Memory or move it to a Diary, and the Diary can be lost whole. Forgetting is a designed, visible act.

### 1.3 OSR open tables

- **West Marches** (Robbins, 2007) [V]. "There was no regular plot… no regular party… no regular time." "Games only happen when the players decide to do something." Players propose expeditions on a mailing list; sessions start and end in town; a shared map and written session summaries are how separate parties build one world.
- **Rumor tables** (B2 *Keep on the Borderlands* onward) [L]. Each character starts with rumors, some marked false. Information has rank: heard, seen, confirmed.
- **Gold-for-XP** [L]. Reward is for treasure *carried back to town*, not for monsters fought. Activity is unrewarded; delivered value is.
- **Landmark / Hidden / Secret** (Anne at *DIY & Dragons*, after Arnold K.) [L] and Chris McDowall's information-choice-impact rule [L]: landmark information is free, hidden information costs a question, secrets cost risk. Justin Alexander's Three Clue Rule [L]: any conclusion the game depends on needs three independent paths to it.
- **Ars Magica troupe play** (Jonathan Tweet, Mark Rein-Hagen) [L]. Each player owns a magus, a companion and shares a pool of grogs, and fields a different tier per session. Principals with different lifetimes and stakes are the default.

### 1.4 Nordic larp and jeepform

- **Steering** (Montola, Stenros and Saitta, *The Art of Steering*, Knudepunkt 2015) [V exists]. The player quietly redirects their character for out-of-fiction reasons (safety, logistics, someone else's fun). The essay's contribution is to name this as legitimate and constant rather than cheating.
- **Kutt / brems (cut / brake)** [L]. "Brake" lowers intensity and play continues; "cut" stops everything. Two graded signals instead of one veto, neither requiring a reason. **Lines and Veils** (Ron Edwards) [L] set standing exclusions before play. The **X-Card** (John Stavropoulos) [L] removes content with no explanation owed.
- **Play to lose / play to lift** [L]. Norms under which you make someone else's position stronger at your own character's expense.
- **Jeepform** (*Vi åker jeep*: Tobias Wrigstad, Frederik Berg Østergaard and others) [L]. A game master cuts hard between scenes and can call for an inner *monologue* mid-scene, forcing private reasoning into the open.

### 1.5 Asymmetric and legacy boards

- **Root** and **Oath** (Cole Wehrle). Each Root faction scores by a different rule and has different legal actions, so balance is maintained by the table. Wehrle's defence of kingmaking [V]: in Oath new players "don't mind it nearly as much… because the end of the game has more consequences than just who won." The chronicle carries state into the next session, so behaviour in session *n* is disciplined by session *n+1*.
- **Hanabi** (Antoine Bauza) and **Spirit Island** (R. Eric Reuss). Cited in community threads [V] as the standard answers to one player running a cooperative game: restrict what can be communicated, or make the state too large for one head.

### 1.6 Persistent text worlds and rule-changing games

- **LambdaMOO** (Pavel Curtis). "LambdaMOO Takes a New Direction", 9 December 1992 [V]: the wizards "would thenceforth refrain from making social decisions, and serve the MOO only as technicians"; a petition-and-ballot system let players pass measures the wizards then implemented, including binding arbitration. Builders were limited by a byte quota, with a review board allocating more [L].
- **Nomic** (Peter Suber) [L]. A move is a rule change. Rules are split into immutable and mutable sets, and transmuting one into the other is its own, harder move. `OBLIGATIONS.md`, capped at 20 rows and machine-checked, is already an immutable set.
- **Death Stranding** [L]: other players' structures appear in your world and decay unless someone spends materials on them, so shared infrastructure survives only where it is used.

### 1.7 Why these produce coherence without a bottleneck

Four regularities recur:

1. **Sole authorship inside a declared scope, constrained only by non-contradiction.** This gives speed and a distinct voice (Microscope, Quiet Year, Archipelago ownership).
2. **Poser and settler are different people** (Fiasco, Kingdom, Polaris seats). This gives honesty without review-of-everything.
3. **Objection is graded and cheap at the low end** (Archipelago phrases, Contempt, brake before cut). This avoids the choice between silence and veto.
4. **Time moves whether or not anyone acts** (clocks, Quiet Year weeks, chronicle carry-over). This gives momentum and makes neglect visible.

---

## 2. Where it broke at real tables

### 2.1 Query log

| # | Tool | Query (abridged) | Result |
|---|------|------------------|--------|
| 1 | kagi | Apocalypse World Baker moves snowball / concentric design | lumpley.com *anyway* threads 594 and 672 |
| 2 | kagi | Microscope "no collaboration" | rpg.stackexchange.com/questions/86393 |
| 3 | kagi | Fate points hoarding compels | r/DresdenFilesRPG `4zuql5`, r/FATErpg `a706mw`, `13tywfj`, `y0sgth` |
| 4 | kagi | Blades "position and effect" negotiation slows | sunkenlibrary.com (2025-02-04), ludovic.chabant.com (2022-12-27), The Alexandrian's *Deep Cuts* review |
| 5 | kagi | Robbins West Marches | arsludi.lamemage.com/index.php/78 |
| 6 | kagi | Nordic larp steering | nordiclarp.org, 2015-04-29 |
| 7 | kagi | LambdaMOO Takes a New Direction | Georgia Tech mirror of LTAND; HN 35856654, 22680965 |
| 8 | kagi | Burning Wheel Let It Ride | r/rpg `1lgxvr` quoting *Hub and Spokes* |
| 9 | kagi | Wehrle kingmaking | r/boardgames `e3e8fn`, `ehi2ta`, `bdt848` |
| 10 | kagi | Ironsworn progress move criticism | soloroleplaying.substack.com, "Why I Don't Play Ironsworn" |
| 11 | kagi | Quiet Year contempt "no discussion" | rickneal.ca/?p=1324 |
| 12 | scry reddit | west marches campaign died scheduling | `adn178`, `5twqno`, `1x92jc4`, `1owk6u5` (bodies read) |
| 13 | scry reddit | quarterbacking alpha player pandemic | `16ngnzn`, `9v2nm4`, `3qa6w0`, `o7adyf` |
| 14 | scry stackexchange | fate points hoarding compels; x-card misuse | one answer each, tangential |
| 15 | scry | microscope stalled; blades stress hoarding; legacy campaign abandoned; HN LambdaMOO petitions | **zero rows**; claims on those topics below are [L] |

The first four Scry attempts used raw `scry_lex(…, selftext)` and were rejected by the engine (the text index is declared on `search_text_lc`); they were rerun in `--relation --q` form.

### 2.2 Failures

**F1. Negotiating every action.** Blades asks for position and effect on each roll. One player [V]: "Every. bloody. action. needs to be adjudicated like we're negotiating a lease… somehow it feels like half the game is taken up by these negotiations." Another [V]: position and effect "have absolutely no mechanical component… ignore position and effect completely." Harper's own revision in *Deep Cuts*, as quoted in The Alexandrian's review [V]: "Position and Effect are assumed to be risky/standard for threat rolls. You only need to evaluate other positions or effect levels as an option." *Lesson: mandatory per-action stake-setting becomes ritual. Make the default silent and pay attention only for deviation.*

**F2. Currency hoarding.** Fate's economy assumes spending and re-earning through compels. Tables report the opposite [V]: "How do I help encourage them to spend, rather than hoard, their fate points?" The community fixes [V]: "Players will only 'hoard' Fate Points if they don't have a good reason to spend them" and "don't hand out Fate points to players already at their Refresh." *Lesson: a balance that persists on a person gets saved for a rainy day. Attach it to the task and let it lapse.*

**F3. A final check that can undo finished work.** Ironsworn closes a vow with a progress roll that momentum cannot improve. A solo player [V]: "Final confrontations run a constant 19% risk of not actually being final… It also makes the player feel as though any effort or resource expended in the pursuit of success were for naught." *Lesson: a completion check must test something the worker could have known and influenced, and failure must say what is missing.*

**F4. Turn-owned authorship leaks back to the old authority.** The Microscope facilitator [V] found players "need[ed] my permission during their turn… intensified by the fact that they're used to me being the GM." A second answer notes the facilitator "broke the rule of no collaboration when you gave him another option." *Lesson: the person with prior authority must be mechanically unable to suggest inside someone else's turn, or the norm will not hold.*

**F5. Objection tokens with no consequence.** Contempt works at a table where the pile is physically in view [V]. My recollection [L] of other play reports is that online or in long games the tokens pile up unread. *Lesson: a non-blocking objection needs a forced read at a defined moment.*

**F6. Open-table drift, lore overload and chronicle collapse.**
- A community with 600+ sessions across three campaigns [V]: version 1.0 "felt like a series of one-shots… deeply collaborative… but also deeply disjointed." Version 2.0 over-corrected "with so much world lore that one player really couldn't remember or communicate it all, which impeded player collaboration." And: "we'd sometimes find keys long, long before finding their locks – so much so that players would forget they had the keys."
- A group running since 2010 [V]: "as you can see by the dead blog, we struggle to update our notes… as the main chronicler of the campaign I can say that the updates took up a lot of my time." Also: "ideally we should decide where to go before the game starts… we rarely do that. Instead we like to argue in person… and waste valuable time."
- A 41-session open table that ended last month [V]: "The hexcrawl 'players will organize sessions' is largely a meme *until* players get to know each other." "Provide 3 hooks… Pure sandbox with purely PC-driven goals out of the gate is unlikely to work." "You need to apply pressure; an antagonist with their own goals is a solid way to do this." "Do *not* use first-come-first-serve." "Mapping is crucial when different players explore the same dungeon."
- A 40-player organiser [V, and partly a product pitch]: every such system reaches "working if you never stop maintaining it."

*Lessons: unowned chronicling dies; unlimited canon is as bad as none; self-direction needs a short menu and outside pressure; discoveries need a path to whoever can use them.*

**F7. One player runs the cooperative game.** [V]: "The group wants to win, so it defers decision making to the best or loudest player." The fixes that tables cite are structural: hidden information (Hanabi) or state too large for one person (Spirit Island). Asking the loud player to hold back does not appear as a working fix.

**F8. Self-governance without enforcement.** LTAND handed social decisions to petitions and arbitration in 1992; an HN commenter who was there [V] recalls that the Mr. Bungle incident fed into a second announcement. My recollection [L] is that the 1996 follow-up conceded that the wizards could not actually stay out of social decisions. *Lesson: a deliberation layer needs a named decider of last resort and a bounded number of rounds.*

**F9. Reward-trigger farming.** [L, unverified today; my targeted Scry query was rejected and not rerun.] End-of-session questions in Apocalypse-derived games and Blades' experience triggers are widely reported to turn into a checklist read aloud. Nixon's buyoff and Burning Wheel's peer vote are the two designer answers I know.

---

## 3. Mechanisms for `sig-v2`

Naming rule: every identifier below is plain product language. No game vocabulary appears in any API or UI string.

All state changes are `WorkspaceShard` events folded deterministically. Elapsed time is measured in event sequence or in the `now_ms` a command already carries (as `ClaimCmd::Acquire` does), never an ambient clock, which keeps OBL-06 and OBL-13 intact.

### 3.1 `Wish` with a separately authored check, binding results and a post-landing verification step

*Sources: Fiasco's frame-or-resolve split, Burning Wheel intent plus Let It Ride, gold-for-XP, Ironsworn vows. Guards against F1, F3, F9.*

```rust
pub struct Wish {
    pub wish_id: String,
    pub author: PrincipalId,              // any principal kind
    pub outcome: String,                  // an observable state of the world, not a task list
    pub check: Option<WishCheck>,         // None until a different principal writes it
    pub stakes: Stakes,                   // defaults to Routine; see below
    pub state: WishState,
    pub channel_topic: (String, String),  // Loom #channel > topic
}
pub struct WishCheck {
    pub author: PrincipalId,              // invariant: != wish.author
    pub program_blake3: String,           // sig-programs policy that reads Observed facts only
    pub evaluates_after: EvalPoint,       // AtLanding | EventsAfterLanding(u32)
}
pub enum Stakes { Routine, Elevated { reason: String } }
pub enum WishState {
    Drafted, Checkable, Claimed { fence_token: u64 }, Landed { merge_fact: FactId<Decided> },
    Verified { evidence: Vec<FactId<Observed>> },
    Refuted  { evidence: Vec<FactId<Observed>>, missing: String },
    Lapsed   { last_holder: Option<PrincipalId> },
}
```

Transitions:

- `Drafted → Checkable` when a principal other than the author attaches a `WishCheck`.
- `Checkable → Claimed` via `ClaimCmd::Acquire`, with the resource key derived from `wish_id`.
- `Claimed → Landed` on `ApproveMerge`.
- `Landed → Verified | Refuted` when the check program runs at its `EvalPoint`.
- Any claim expiry returns the Wish to `Checkable`, or to `Lapsed` after two expiries.

Invariants:

1. `check.author != wish.author`, and neither equals the claim holder. The poser, the settler and the doer are three principals.
2. The check program's capability mirror exposes `FactId<Observed>` only. A worker's `Attested` report cannot satisfy it. Value has to be carried back and seen, not announced.
3. **Result stands.** After `Refuted`, the same check may not be re-evaluated until a new `Observed` fact names a changed input (new head OID, changed dependency). After `Verified`, nobody may reopen without a `Dissent`. This blocks retry-until-green and repeated relitigation.
4. `Refuted` must carry `missing`. This is the direct answer to F3.
5. `Stakes` defaults to `Routine` and needs no discussion. Only `Elevated` opens a topic. This is Harper's *Deep Cuts* correction applied in advance (F1).
6. A Wish in `Landed` is listed as **unverified** in the workspace header until it leaves that state. Merging closes the claim and leaves the Wish open, which is the structural answer to post-merge goal amnesia.

For reward-farming (F9): a Wish author may issue `RetireWish { wish_id, reason }` at any time, and retired Wishes count the same as verified ones in any throughput view. Dropping a goal that turned out wrong is never the costlier path. This is Nixon's buyoff.

### 3.2 Sole authorship inside a claim, a fixed response grammar and a two-level objection

*Sources: Microscope, The Quiet Year, Polaris phrases, Archipelago phrases, brake and cut. Guards against F4, F5, F7, F8.*

While a `ClaimEntry` is live, messages in the Wish's topic from non-holders are typed:

```ts
type ClaimResponse =
  | { kind: "question"; text: string }                       // clarifying only
  | { kind: "reservation"; grounds: string }                 // non-blocking, recorded
  | { kind: "counter"; move: CounterMove }                   // bounded negotiation
  | { kind: "dissent"; grounds: string; would_resolve: string }; // blocking

type CounterMove =
  | { op: "accept_if"; condition: string }
  | { op: "narrow"; scope_globs: string[] }
  | { op: "decline"; grounds: string };
```

Rules, enforced by a `sig-programs` policy on the topic:

- **No suggestions inside a live claim.** A non-holder's free-text message that is not one of the four kinds is held and delivered when the claim releases. This applies to Owners too. F4 shows that the senior voice is the one that breaks the norm, so the rule has to be mechanical.
- **Reservations are free and never block**, but they are read. At `Claimed → Landed` the approving human's screen lists every open reservation on the target, and approval requires an explicit per-item `acknowledged` or `converted_to_dissent`. Three reservations from distinct principals on one target convert automatically into one `Dissent` whose grounds are the three texts. This is the forced read that F5 lacked.
- **Dissent costs something.** It must fill `would_resolve`. A Dissent with an empty or unfalsifiable `would_resolve` is rejected at the command gate. This prices the strong objection without removing it.
- **Counters are bounded at three rounds per target.** The fourth attempt is rejected with a pointer to `AnswerQuestion`, routed to the non-proposer human who would ratify anyway. This is F8's decider of last resort.
- **Any principal may pause its own work without stating a reason** (`PauseRun`, the brake) or release its claim outright (`ReleaseClaim`, the cut). Neither is recorded as a failure in any per-principal view.

Pathologies addressed:

- *Bike-shedding* has no channel during authorship.
- *Rubber-stamp versus blocking* gains a middle level that still gets read.
- *Dominance by the strongest reviewer* (F7) is cut off because that reviewer cannot write the plan in the worker's topic. It can only question, reserve, counter three times, or dissent with a resolvable condition.

### 3.3 Leads, promotion by rank, and a capped standing record

*Sources: West Marches map and summaries, rumor tables, landmark/hidden/secret, Thousand Year Old Vampire's memory cap, Ars Magica tiers. Guards against F6.*

A Troupe ends with a required debrief, not an optional summary:

```rust
pub struct Debrief {
    pub run_id: String,
    pub wish_id: String,
    pub leads: Vec<Lead>,                        // may be empty only with explicit `none_found`
    pub rejected: Vec<RejectedHypothesis>,       // existing sig-cv type
    pub touched_outside_scope: Vec<String>,      // paths read but not claimed
}
pub struct Lead {
    pub lead_id: String,
    pub statement: String,
    pub basis: FactId<Attested>,                 // heard: a worker says so
    pub confirmed_by: Option<FactId<Observed>>,  // seen: a tool or second principal reproduced it
    pub adopted_as: Option<FactId<Decided>>,     // standing: a human ratified it
    pub expires_after_events: u32,
    pub useful_to: Vec<String>,                  // claim scope globs this lead touches
}
```

Rules:

1. **Tranche holdback.** The last 10% of a Troupe's `Keygate` lease settles only when the `Debrief` event is committed; otherwise it is taken back on sweep. Chronicling is paid for by the same budget as the work, so it has an owner (F6, the dead blog).
2. **Promotion is by a different principal at each step.** A Troupe attests. A Resident, or a second Troupe from another model family, reproduces it and writes the `Observed` fact. A human adopts it as `Decided`. The phantom types already forbid skipping a rank; this adds the separation of persons.
3. **Routing.** On commit, each lead is matched against live `ClaimEntry.scope_globs` using the existing overlap check and delivered to those holders' topics. This is F6's keys-before-locks: a discovery with no current user is stored against the scope where it will matter and surfaced when someone next acquires an overlapping claim.
4. **Capped standing record.** Each `#channel > topic` has a fixed number of standing-record slots (start at 12). A Resident adding a thirteenth must name one to archive in the same command. This is F6's "so much lore nobody could remember it", prevented by making forgetting an explicit, attributable act.
5. **Short menu.** Each channel header shows at most three open Wishes marked `suggested` by its steward Resident, chosen from unclaimed `Checkable` Wishes and unexpired leads. Anyone may ignore them. This follows the 41-session finding that pure self-direction fails until people know the terrain.
6. **No first-come-first-served on contested claims.** When two principals request overlapping scope within one group-commit window, the grant goes to the one with fewer live claims, ties broken by lower `op_id`. This is deterministic and prevents the fastest poller from taking everything.

`sig-cv` blame cards already carry `rejected_hypotheses` per line. With debriefs, the same card can show the lead that motivated the change and whether it ever got past `Attested`.

### 3.4 Boundary records with event-driven counters

*Sources: Apocalypse World countdown clocks, Blades faction clocks, Quiet Year project dice, Death Stranding decay. Guards against the "apply pressure" finding in F6 and against orphaned seams.*

Whenever two live claims have scope globs that do not overlap but whose symbol footprints (the existing `tree-sitter` pass in `sig-vcs`) reference each other, the shard derives a `Boundary`:

```rust
pub struct Boundary {
    pub boundary_id: String,              // blake3 of sorted (scope_a, scope_b)
    pub sides: [String; 2],               // claim resource keys
    pub steward: PrincipalId,             // a Resident; never a Troupe
    pub contract_check: Option<String>,   // program_blake3 of a cross-side check
    pub drift: u8,                        // 0..=4
    pub consequence: BoundaryConsequence, // fixed at creation, shown in UI
}
pub enum BoundaryConsequence { BlockNewClaimsOnBothSides, RequireJointWish }
```

Counter rules, all evaluated in the event fold:

- `drift += 1` when a merge lands on one side, changes a symbol the other side references, and the `contract_check` did not run against the new head.
- `drift = 0` when the contract check passes against heads of both sides.
- At `drift == 4` the stated consequence applies. `BlockNewClaimsOnBothSides` makes `Acquire` return a new `ClaimError::BoundaryStale { boundary_id }` for overlapping scopes until a joint Wish covering the boundary reaches `Verified`.
- A Wish in `Landed` has a similar derived counter that advances with each later merge to the same scope. At its limit the Wish is listed first in the non-proposer human's queue.

Safeguards drawn from tables:

- Counters advance only from folded events, never by hand, so they cannot be forgotten bookkeeping.
- At most eight boundaries with `drift > 0` are shown per workspace, ordered by drift, so the list stays readable.
- The consequence is declared when the record is created, so its arrival is never a surprise.

This turns Conway seam drift from something found at integration into a number that rises in view of both sides, with a long-lived owner. A Troupe cannot be the steward because it will not exist when the counter fills.

### 3.5 Role-specific permissions, task-bound budget and sealed review

*Sources: Kingdom's three roles, Root's asymmetric scoring, Fate's hoarding failure, Hanabi's restricted communication, Oath's chronicle, the existing `invoke_model` blind-call practice in Tulip Residents. Guards against F2, F7.*

Add a lifetime to principals:

```rust
pub enum PrincipalTenure { Standing, Bounded { ends_with_run: String } }
```

A Resident is `AgentOffice + Standing`; a Troupe member is `AgentOffice + Bounded`. The permission table lives in `.sig/programs` as a policy and is covered by an `OBLIGATIONS` row:

| Action | Human | Resident (Standing) | Troupe (Bounded) |
|---|---|---|---|
| Author a `Wish` | yes | yes | yes, within parent Wish scope |
| Author its `WishCheck` | yes | yes | yes, if a different run and a different model family from the claimant |
| Hold a `Claim` | yes | only on standing-record and boundary resources | yes |
| Write `Observed` | via tools | yes | yes, for another run's leads only |
| Write `Decided` (ratify, approve, adopt, resolve dissent) | yes | no | no |
| File `Dissent` | yes | yes | yes |
| Forecast consequences on a plan | optional | **required** before `RatifyPlan` | no |
| Steward a `Boundary`, archive standing record | no | yes | no |

The forecast row is Kingdom's Perspective role. Before a human ratifies a plan, the steward Resident must attach a `Forecast { expected_observations: Vec<String> }`. After landing, each expected observation is matched to `Observed` facts and marked held or missed. A Resident's forecast record over time is the only per-principal score the system displays. It rewards predicting accurately, including predicting failure, which is hard to inflate by doing more work.

**Task-bound budget.** `Keygate` tranches are leased to a `wish_id`, not to a principal. Unspent amounts return through the existing `take_back` path when the Wish leaves `Claimed`. No principal carries a balance between Wishes, so nothing can be saved up. This is the Fate fix applied structurally (F2). OBL-09 conservation is unchanged because this is the same reserve, settle and release path with a different key.

**Sealed review.** When a review is requested on a `Landed` candidate:

1. Each reviewer run receives the Wish, the check and the diff. It does not receive the builder's `Handoff.summary`, the builder's `distilled_turns_md`, or other reviewers' output.
2. Each reviewer commits `ReviewSealed { verdict_blake3 }`.
3. When all are sealed, or the event-count window closes, verdicts are revealed together as `ReviewOpened`.
4. Reviewers are drawn from a model family different from the builder's.

A reviewer cannot anchor on the builder's account or defer to the first verdict posted. This is the hidden-information fix for F7, and it is the same independence that Tulip Residents get from blind `invoke_model` calls. A sealed verdict that merely repeats `approve` with no evidence refs is still possible, so the reveal view sorts verdicts by number of cited `Observed` facts and shows zero-evidence approvals as such.

**Carry-over.** A workspace keeps a per-Resident, per-human count of reservations they filed that later matched a `Refuted` Wish or a filled boundary counter. Like Oath's chronicle, it makes today's cheap objection matter later without scoring anyone on volume.

---

## 4. Pathology coverage

| Pathology | Mechanism | Specific safeguard |
|---|---|---|
| Reward-hacking, checklist gaming | 3.1, 3.5 | Check written by a third principal over `Observed` facts only; results stand; retiring a Wish is free; the only displayed score is forecast accuracy |
| Seam drift, orphaned boundaries | 3.4, 3.3 | Derived `Boundary` with a Resident steward and an event-driven counter; leads routed by scope overlap |
| Spec paralysis, bike-shedding | 3.2, 3.1 | No suggestions inside a live claim; `Routine` stakes need no discussion; three-round counter limit, then a named human decides |
| Rubber-stamping versus blocking | 3.2, 3.5 | Reservations are free but must be acknowledged item by item at approval; Dissent requires `would_resolve`; sealed cross-family review |
| Post-merge goal amnesia | 3.1, 3.4 | `Landed` is not terminal; unverified Wishes stay in the header and age into the human's queue |
| Human / Resident / Troupe asymmetry | 3.5, 3.3 | Tenure-aware permission table; Residents forecast and steward, humans decide, Troupes claim and must debrief to settle their last tranche |

## 5. What I would test first, and what I am unsure of

- **Riskiest rule: holding suggestions during a live claim (3.2).** Microscope tables report that it feels unnatural, and a held message that would have prevented a wasted run is a real cost. I would trial it on one channel and compare claim duration and `Refuted` rate against a control.
- **Thresholds are guesses.** The three-reservation conversion, the 12-slot standing record and the eight-boundary display cap should be workspace settings. The first deterministic simulation in `sig-sim` should vary them.
- **Sealed review assumes families fail independently.** If two families share a blind spot the seal hides nothing useful. Forecast records per family would show this over time.
- **Unverified today.** F9 (trigger farming), the long-game decay of Contempt tokens in F5, and the 1996 LambdaMOO reversal in F8 rest on my recollection; my Scry queries on those topics returned nothing or were not rerun.
- **Smallest useful slice.** 3.1 alone (a `Wish` whose check is written by someone else and evaluated after landing) is likely the highest-value piece, and nothing else here depends on more than `Wish` existing.
