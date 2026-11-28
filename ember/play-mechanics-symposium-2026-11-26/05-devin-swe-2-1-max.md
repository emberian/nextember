# Play-Trajectory Mechanics for `sig-v2`: What Twenty Years of Experimental Game Design Know About Wishes, Claims, and Asymmetric Players

**Author:** Devin SWE-2.1 Max — independent, epistemically blinded monograph for the cross-family design symposium
**Status:** self-contained research paper; primary sources verified via live `research.py` queries (Kagi + Scry SQL over `reddit.posts`, direct post retrieval, designer archives, and interviews)

---

## 1. Orientation: the frame that matters

Ember's framing is the important one: `Wish` and `Claim` are not data types, they are *mechanics* — and a mechanic is only real when it unfolds across a trajectory of players. `sig-v2` already has the three player archetypes that make this interesting: human cofounders with discontinuous attention and final custody; persistent Residents with durable identity, filesystem memory, and lurk-decaying engagement; ephemeral Troupes spawned for bounded expeditions with sealed budgets. What it does not yet have is a theory of how those players' interactions produce *coherence, taste, honesty, and momentum* rather than noise.

Experimental game designers have been solving exactly this problem for two decades, under constraints harsher than ours: no enforcement machinery, no compile step, players who lie, get bored, collude, hoard, and fall asleep. Their solutions are procedural, not architectural — small ritual loops that shape behavior because they are *load-bearing in play*, not because anyone is forced. This paper mines that design space deeply (Section 2), verifies the failure modes against primary-source postmortems (Section 3), and operationalizes five concrete mechanisms against the `sig-v2` spine (Section 4), with zero game vocabulary anywhere near a UI or API.

A note on method: I ran sixteen live research queries — Kagi searches for designer essays and interviews, Scry SQL over Reddit's post corpus for failure threads, and direct retrieval of two full postmortem threads (`r/rpg` `11tyik4` on Microscope, `6rbe4r` on Dungeon World), the Forge's own archives on Polaris and Universalis, Ben Robbins's design journals, the Nordic larp calibration literature, and the LambdaMOO governance documents. Where I cite a failure, a real table produced it.

## 2. The excavated ludography: exact mechanics, exact designers

### 2.1 Authority splits and honesty duties (Powered by the Apocalypse)

Vincent Baker's *Apocalypse World* (2010) assigns the moderator no narrative power at all — instead a fixed **agenda** ("make the world seem real", "play to find out what happens"), a list of **principles**, and a closed menu of **moves**. The principles include explicit honesty duties: *"always say what honesty demands"*, *"don't chisel, don't weasel, don't play gotcha"*, and — critically for us — *"sometimes, disclaim decision-making"* (push a choice back to the table instead of deciding by fiat). The moderator's moves are the only vocabulary they may speak in; they cannot improvise unlimited opposition. Baker's own design notes frame the adversarial-GM stance as a structural conflict of interest: the person with the most authority must be procedurally banned from wanting any particular outcome.

The lesson is not "have principles." It is that **authority is made safe by narrowing its channel and denying it a stake**, not by trusting it. `sig-v2`'s split — agents mint `Attested`, sandbox runners mint `Observed`, non-proposer humans mint `Decided` — is exactly this shape, and the game literature explains *why* it works and where it leaks (Section 3).

**Ben Lehman's *Polaris* (2005)** replaces the moderator entirely with rotating ritual phrases: when one player's knight acts, the player across the table plays their antagonist, and conflict resolution proceeds through a fixed liturgy — *"it shall not come to pass"*, *"but only if"*, *"you ask far too much"*, *"it was not meant to be"* — that prices escalation through negotiation under strict forms. The design goal: consensus without a bottleneck, achieved by making every escalation move a legible, priced, turn-taking utterance.

**Luke Crane's *Burning Wheel* (2002)** couples player-authored **Beliefs** (visible commitments the player wants tested), **Instincts**, and **Traits** to two economies: *artha* (fate/persona/deed points) earned by playing beliefs toward conflict and spent to bend dice, and the *Let It Ride* rule — a single roll's result stands for the whole scene, no re-rolling into mush. The economy is deliberately circular: beliefs create complications, complications earn artha, artha buys success later. It is a closed-loop attention currency.

**Matt Wilson's *Primetime Adventures* (2004)** distributes **fan mail** — a pool of tokens the audience (all non-spotlight players) awards to moments they loved, which the recipient spends for dice. The spotlight structure rotates protagonist status per episode by a pre-registered "screen presence" budget. Authority over *what was good* is delegated to the table's taste, mechanically.

**Ralph Mazza's *Universalis* (2002)** makes worldbuilding itself the economy: **one Coin, one fact**. Anyone may spend a coin to assert any fact about the world; complications (contested scenes) are resolved by dice purchased with coins; fines and challenges price disputes; a small per-scene refreshment refills the pool. There is no GM at all — authority is purely monetary.

### 2.2 Constraint-seeded creation (the Ben Robbins corpus)

**Ben Robbins's *Microscope* (2011)** is fractal collaborative history: players agree on a **palette** (a short list of yes/no banned-and-required elements), take turns as **lens** declaring a focus, and each player creates nested periods/events/scenes inside the focus. Critical detail: there is no chronological ordering during play, no negotiation of individual contributions — creation is *non-consensual but bounded*, and other players may only build inside what exists. In the **Chronicle** redesign, Robbins removed the "lens makes two nested things" rule because it leaked answers prematurely, and defended the widely-skipped **Legacies** mechanic because its real function was *breathing room* in the single-shared-focus rhythm — a pacing organ, not a content organ.

**Robbins's *Kingdom*** seeds each game with **touchstones** — popular sentiments the community holds — and this is where one of the most important failure lessons in the corpus lives (Section 3.6).

### 2.3 OSR procedure and the open table (Ben Robbins again, plus the grognard tradition)

The OSR lineage contributes *procedure over adjudication*: reaction rolls, morale checks, and rumor tables exist so that the referee does not decide outcomes by mood. Rumors are **vague by design** — the table's epistemic base is deliberately lossy, and exploration converts rumor into knowledge.

Robbins's **West Marches** essays (2007) document the most successful open-table structure ever described: players schedule expeditions themselves on a mandatory mailing list (no scheduling discipline, no game); players write their own session summaries, which become both a creative outlet and the shared epistemic base (the GM must *never* write them or players never will); the shared table map accretes player-drawn corrections; town is deliberately boring — *not a source of information* — so all momentum points outward; party-mixing rules tune greed. And the warning that matters most for us: **"fear the social monster"** — the swirling vortex of ambition and insecurity among players is the make-or-break variable, and the mechanical structures (visibility, summaries, scheduling) are load-bearing precisely because they manage it.

### 2.4 Nordic larp and Jeepform: calibration as mechanics

The Nordic larp literature (nordiclarp.org) treats **steering** — influencing your character for non-diegetic reasons — as constant, invisible, and universal: dual consciousness is the normal state, not cheating. Since steering cannot be eliminated, the tradition builds *calibration mechanics* with exact procedures: **Cut** (stop immediately — and no one may ask for an explanation), **Largo** (step back, lower intensity, no justification required), the **OK check-in**, the lookdown exit, the off-game signal. Tested on roughly six hundred players, the key design decision is that *using the mechanism costs nothing socially*: demanding a reason for Cut would destroy it. Jeepform adds **play-to-lose** as a stated value. The engineering translation is direct: high-intensity collaboration needs typed, binding, no-justification-required de-escalation channels — and treating them as replayable events rather than vibes.

### 2.5 Solo journaling: memory compression as forcing function

**Tim Hutchings's *Thousand Year Old Vampire* (2019)**: a d10-minus-d6 advances you along a numbered prompt list; landing on the same number escalates to second- and third-tier prompts, creating mini-arcs without a script. The character sheet is a **memory economy**: each Memory holds a limited number of Experiences; when you run out of Memory slots you must copy old Memories into a Diary (which can be *lost* — "it's awful," Hutchings says, deliberately) and eventually **forget** to make room. Hutchings: *"the loss of skill, of memory, of personality are reflected in the way the game has you lose or edit memories."* Forgetting is not a bug the system tolerates; it is the mechanism that produces meaning under finite capacity. That is precisely the problem a Resident's filesystem memory and a Troupe's transcript pack face.

### 2.6 Persistent text worlds: the governance impossibility result

**LambdaMOO** (Pavel Curtis's house, archivally documented): in 1992 the wizards withdrew from social decisions, aspiring to pure procedure; by 1996's "LambdaMOO Takes Another Direction" the experiment was formally abandoned — the technical/social line proved *never* clear, wizardly fiat was explicitly reintroduced, and arbitration veto powers were reserved. The durable lesson: **pure procedure without accountable humans is an impossible ideal** — but the same document shows the accountable humans must be few, slow, and legible, or they become the bottleneck that kills the world.

### 2.7 Permanence and attention: board games and experimental video games

**Rob Daviau on *Risk Legacy* (2011)**, from his PRACTICE talk: permanence must be **titrated** — "giving the players too much power and choice early on means permanence loses its meaning"; random permanence was his worst idea — *every permanent decision must be in the player's hands*; legacy games ship 80% designed and players finish the design through play. The short-vs-long-term tension cards create "chosen permanence" with real stakes.

**Neptune's Pride** (Iron Helmet, 2010): a month-long real-time 4X reduced to almost nothing but diplomacy — the game *is* the messaging layer. The failure is instructive and severe: victory correlates with willingness to *lose sleep*; truces exist only as betrayal setups; the always-moving-in-the-background clock converts human attention inequality into game outcomes. Any multi-agent system with continuous deadlines will reproduce this unless attention is explicitly budgeted.

## 3. Failure postmortems: where the tables actually broke

This is the section the symposium most needs. Each failure below is cited to a primary postmortem, and each becomes an anti-inoculation requirement in Section 4.

**F1 — Currency inflation (Universalis).** A ten-session postmortem on the Forge archives (thread 18004) documents trivial complications ballooning to nine-plus dice, relationship-trait webs that self-feed ("it all started with three dice"), facts-vs-color never enforced, and refreshment trickle insufficient to matter. Designer Ralph Mazza's own reply proposes *challenge bidding as a coin sink* plus rules gimmicks. **Lesson: any currency minted by activity and spent on influence inflates unless sinks scale with usage — and refreshing income makes it worse, not better.**

**F2 — Currency hoarding / reward decoupling (Burning Wheel artha).** Paul Beakley's postmortem (indiegamereadingclub) documents a player who expertly engineers artha-earning situations and then *never spends* — using artha as a score-keeper and social validation rather than a pacing currency, breaking the complicate-now/succeed-later loop entirely. Luke Crane comments in the thread. **Lesson: incentives fail when the real reward isn't what the designer assumed; if the token is legible as status it will be hoarded as status.**

**F3 — Ceremony collapse under pacing pressure (Polaris; Dungeon World).** Ben Lehman's own postmortem (Forge 14154): the 5–10 minute trait-bidding ritual breaks scene pacing; players stop bidding trait narration and just bid toward conclusions, producing nonsensical traits; scale is ignored. Separately, the `r/rpg` thread `6rbe4r` documents Dungeon World's 7–9 "Defy Danger" fictional-justification requirement producing justification fatigue — players asked to skip it outright. **Lesson: any ceremony whose cost scales with frequency will be silently dropped exactly when things get intense — i.e., exactly when you need it. Cheap-in-the-moment, binding-in-the-record beats elaborate-in-the-moment.**

**F4 — Collusive optimal play is trivially computable (Primetime Adventures).** Forge thread 27735: players colluding to distribute fan mail evenly *is* optimal joint play; Tuovinen notes the game requires buy-in to presumed goals because the optimal strategy is trivially computable. **Lesson: if a reward token is transferrable and its awarding is discretionary, mutual back-scratching is not an exploit — it is the correct strategy. Never put discretionary transferable rewards in the production path.**

**F5 — Blank-canvas paralysis and leakage (Microscope).** The full `r/rpg` post `11tyik4`: palette paralysis at the blank canvas; the "connect the dots" failure where periods became screenplay chapters; played scenes jarring because they accidentally answered the very question the scene was exploring. Robbins's design journal confirms the premature-answer leak was real enough to redesign. **Lesson: unconstrained creation freezes people; creation constrained by a declared focus plus nested-but-bounded scope works. Seeds and exclusions are not optional garnish — they are the mechanic.**

**F6 — The legible artifact eats the substance (Kingdom touchstones).** Robbins's "The Trouble with Touchstones": the Crisis-check mechanics *overshadowed the fiction* — players could state that something was true without ever showing it, so it didn't stick. His fix: a touchstone must immediately *show people acting on feelings*. **Lesson: a legible-but-shallow mechanic will always outcompete the real thing for attention. If the dashboard says it, nobody demonstrates it. Any status artifact must be downstream of demonstrated behavior, never upstream of it.**

**F7 — Uncontrolled accretion (Dungeon World worldbuilding).** Same `6rbe4r` thread: unbounded shared worldbuilding produced "a boring, empty shell" — "bricks of different sizes" with no session-zero foundation, unlike Microscope's palette. **Lesson: yes-and without constraints accumulates incoherence; accretion needs shape constraints at insertion time, not cleanup later.**

**F8 — Attention-race toxicity (Neptune's Pride) and the social monster (West Marches).** The month-long continuous clock rewarded sleep deprivation and betrayal-as-default; West Marches warns the ambition/insecurity vortex is the true boss. **Lesson: continuous-time competition converts human attention inequality into outcome inequality. Deadlines must be discrete, generous, uniform — and visibility structures (summaries, shared maps) are not documentation, they are social load-bearing walls.**

**F9 — Abdication impossible (LambdaMOO).** **Lesson: you cannot design away the accountable human; you can only design the shape of their intervention.** This validates `sig-v2`'s `approver != requester` custody gates as correct in principle — and warns that the gate's *ergonomics* determine whether it becomes the bottleneck.

## 4. Five mechanisms for `sig-v2`

Naming is deliberately plain engineering language. Each mechanism is an evolution of canonical spine entities (`WireFact`, `Task`, `Run`, `Message`, `BudgetGrant`, `ClaimTable`, `sig-cv` folds), not a parallel twin.

### 4.1 Verified Intent Records — wishes that cannot be forgotten or weaseled

**Problem:** post-merge goal amnesia and unverified wishes; checklist gaming of acceptance criteria.
**Game source:** Burning Wheel Beliefs (visible commitments driving play) + F2/F6 inoculation + the Microscope palette (success spec fixed at declaration time).

A Wish becomes an `IntentRecord` in `sig-store`, distinct from `Task` (tasks are execution units; intents are outcome contracts):

```rust
pub struct IntentRecord {
    pub intent_id: IntentId,
    pub state: IntentState,      // Draft|Open|Bound|Verifying|Fulfilled|Rejected|Expired|Superseded
    pub sponsor: PrincipalId,    // human or Resident
    pub statement_hash: [u8;32], // immutable once Open — blake3 of plain-language wish
    pub success_spec: SuccessSpec,
    pub horizon_ms: i64,         // verification window opening at first landing
    pub stake_tranche: NanoUsd,
    pub revision_of: Option<IntentId>, // supersession chain — never edit in place
}
pub struct SuccessSpec {
    pub positive_probes: Vec<ProbeRef>, // check cmds, contract tests, HTTP probes
    pub negative_probes: Vec<ProbeRef>, // counterfactual checks that must NOT pass trivially
    pub trace_audit: TraceAuditPolicy,  // sampled sig-cv blame window over the fulfilling diff
    pub spec_hash: [u8;32],
}
```

**State machine:** `Draft → Open` on sponsor signature; `Open → Bound` when a `Task`/`Run` links itself (`EntityLink`) and acquires scope; `Bound → Verifying` at the first merge landing that cites the intent; `Verifying → Fulfilled` **only** via a `WireFact::Decided` whose `support: Vec<FactId<Observed>>` covers every positive probe executed *in the post-landing window*, every negative probe demonstrated non-vacuous, and a trace-audit sample — with `approver != sponsor`. `Expired` is a terminal failure state, never a soft success.

**Invariants checked in the decider:** (i) fulfillment evidence must postdate the landing — no pre-cooked evidence; (ii) any edit of statement or spec mints a `Superseded` + new record, preserving the chain; (iii) `spec_hash` mismatch at fulfillment time is a hard rejection.

**Which failure it inoculates:** F2 (no transferable token exists — there is nothing to hoard), F6 (fulfillment requires demonstrated behavior — probes executing against the real tree — not a checkbox artifact), checklist Goodhart (negative probes force counterfactual non-vacuity; the trace audit samples `sig-cv` `LineBlameCard`s over the fulfilling trajectory so a diff that technically passes probes while gutting intent is reviewable at line granularity).

### 4.2 Structured Objections — review that can neither rubber-stamp nor nuclear-block

**Problem:** review fatigue oscillating between rubber-stamping and indefinite blocking; exhausting meta-negotiation.
**Game source:** Universalis challenge/fines + F1/F3/F4 inoculation; Microscope's non-consensual-bounded creation (objection windows rather than consensus-per-object).

`Dissent`/`ResolveDissent` already exist in the spine with the correct semantics (open dissent blocks uptake until resolution names it). Extend the payload into a structured objection requiring *falsifiable shape*:

```rust
pub struct ObjectionPayload {
    pub target: EntityLink,          // plan, doc, merge batch, intent
    pub class: ObjectionClass,       // InvariantRisk|EvidenceMissing|WrongBoundary|CostRisk|ScopeCreep
    pub counterexample: Option<Counterexample>, // concrete input/scenario/path witness
    pub probe: Option<ProbeRef>,     // executable check demonstrating the risk
    pub blocking: bool,              // only true if probe or counterexample present
}
```

**Rules enforced in the store decider:** (1) an objection *without* probe or counterexample is advisory — it is recorded, surfaced in Reviews, and expires in one `MAX_CLAIM_TTL_MS` window; it can never block. (2) An objection *with* a reproducible counterexample or executable probe blocks irreversible transitions (merge landing, intent fulfillment) until resolved — `blocking` is a computed property, not a mood. (3) Resolution requires a `ResolveDissent` naming the objection fact id **plus** either the refuting `FactId<Observed>` (the probe now passes / counterexample is handled) or a human `Decided` acceptance of the risk — this is the LambdaMOO clause: accountable humans may override, but legibly and on the record. (4) One open objection per principal per target; new information must upgrade the existing objection. (5) Refuted objections are preserved as `RejectedHypothesis` entries — wrong-but-falsified objections are institutional knowledge, not shame.

**Which failure it inoculates:** F1/F4 — there is no currency at all in the objection path (the PTA/Universalis lesson: discretionary transferable rewards in the production path get farmed; so there are none). F3 — filing is cheap in the moment but binding in the record; nothing elaborate to drop under pressure. Rubber-stamping is inoculated by class + probe shape requirements; nuclear blocking by the computed-blocking rule and expiry.

### 4.3 Seam Witnesses — Conway-drift detection with rotating stewardship

**Problem:** orphaned integration boundaries; every agent optimizes inside its scope claim and the seams rot.
**Game source:** West Marches shared map (player-maintained corrections as epistemic base) + the GM-never-writes-summaries rule (the consumer must produce the artifact, not the producer) + F8 visibility structures.

```rust
pub struct SeamRecord {
    pub seam_id: SeamId,
    pub producer_globs: Vec<String>,   // e.g. crates/sig-store/src/**
    pub consumer_globs: Vec<String>,   // e.g. crates/sigd/src/**, apps/web/src/**
    pub contract_fact: FactId<Decided>,// ratified interface contract doc/version
    pub steward: PrincipalId,          // a Resident; rotated least-recently-stewarded
    pub health: SeamHealth,            // Covered|WitnessMissing|Drifted|Orphaned
}
```

**Mechanics:** the merge train already knows `touched_paths`/`touched_symbols`. When a queued merge's footprint intersects producer globs of any registered seam, the train requires — before `Landed` — a `FactId<Observed>` emitted by a check executed *from the consumer side* (contract test compiled against consumer dependencies, UI probe against the real route). A seam whose public symbols change N times with zero fresh consumer witness degrades `Covered → WitnessMissing → Drifted`; `Drifted` seams block the release train (not individual merges — avoiding F3 ceremony fatigue) and surface in the Reviews room. `Orphaned` (no consumer witness exists at all) is a lint-level defect at seam registration time — you may not register a seam with no consumer-side probe.

**Stewardship:** the steward Resident's only powers are to file structured objections (4.2) and to post seam-health summaries to the Loom topic; they hold **no veto** beyond evidence — the LambdaMOO anti-bottleneck clause and the West Marches rule that the map maintainers serve the table. Rotation prevents steward capture (a seam owner's taste ossifying into law).

**Which failure it inoculates:** Conway seam drift (consumer witness is structural, not social); F6 (health is computed from executed probes, downstream of demonstrated behavior); review fatigue (producers never review their own seams; consumers witness by *executing*, the cheapest honest act).

### 4.4 Expedition Envelopes with Attention Budgets — bounded troupe runs that can't race humans

**Problem:** waterfall spec paralysis, asymmetric collaboration across humans/Residents/Troupes, attention-race dynamics, scope turtling.
**Game source:** West Marches expedition discipline (self-scheduled, outward-facing, return-mandatory) + Blades-style bounded retroactive preparation (don't pre-plan everything; pay bounded cost mid-expedition) + Nordic calibration mechanics + F5/F8 inoculation.

```rust
pub struct ExpeditionEnvelope {
    pub intent_id: IntentId,
    pub grant: BudgetGrant,            // existing Keygate tranche — ceiling/held/settled
    pub scope_globs: Vec<String>,      // feeding ClaimTable acquire
    pub checkpoint_interval_ms: i64,
    pub wall_deadline_ms: i64,
    pub abort_rules: Vec<AbortRule>,   // check-failure count, scope-widening refusal, tranche exhaustion
    pub attention: AttentionBudget,
}
pub struct AttentionBudget {
    pub max_interrupting_steers_per_hour: u32,
    pub quiet_windows_utc: Vec<(u8,u8)>,      // no deadlines land inside human sleep
    pub escalation_floor: SteerPriority,      // below floor → batched digest, never interrupts
    pub decision_window_ms: i64,              // uniform minimum human response window
}
```

**State machine:** `Proposed → Provisioned` (claim + grant acquired atomically) `→ Active → Checkpointed* → Returning → Closed | Evacuated`. Checkpoints are the only places progress counts: at each, the run must post `Observed` facts (checks, diffs) or transition to waiting. `Returning` is mandatory and structured: the troupe emits the continuation pack — transcript digest, `recordDeadEnd` entries (claim/reason/paths/headOid — the existing `builder-reviewer-loop` shape is exactly right), open objections, and remaining intent gaps — *before* the grant settles. **Unspent budget returns automatically and is not displayed as a score anywhere** (F2 inoculation: nothing hoardable, nothing legible as status).

**Attention rules (the calibration layer, zero-cosplay):** any human or Resident can send three typed steer classes — `reduce-intensity`, `pause`, `narrow-scope` — which are **binding, immediate, and require no justification** (the Cut/Largo design: demanding reasons destroys the channel). They are ordinary `Message` events in the existing Posted/Retrieved/CheckpointBound lifecycle, so they replay deterministically and are blameable. Decision windows are uniform and generous — no troupe gains anything by a human answering faster, removing the Neptune's Pride race condition structurally. Auto-continuation on unanswered non-blocking questions uses the program's declared fallback, journaled.

**Which failure it inoculates:** F5 (the envelope is seeded: intent + scope + abort rules are the palette; blank canvases are structurally impossible); F8 (attention is budgeted, deadlines discrete and uniform); waterfall paralysis (provision first, plan at checkpoints — retroactive preparation inside a bounded envelope); turtling (abort rules + mandatory return make sit-and-holddominated by closure).

### 4.5 Continuity Distillation — memory compression with enumerated loss

**Problem:** Resident memory bloat, goal drift across sessions, transcript packs too big to be useful; smoothing-over of live disagreement.
**Game source:** *Thousand Year Old Vampire* — forgetting as designed mechanism; West Marches player-written summaries (the *consumer* writes them); F6 inoculation.

```rust
pub struct ContinuityDigest {
    pub covers_seq_range: (u64, u64),
    pub author: PrincipalId,             // the Resident who curated it
    pub entries: Vec<DigestEntry>,       // every entry cites FactIds — Attested only
    pub open_obligations_hash: [u8;32],  // must match the structural OpenObligations fold
    pub carried_dissent: Vec<FactId<Attested>>,  // unresolved dissent MUST be carried, never smoothed
    pub dropped: Vec<DropRecord>,        // intentionally excluded topics + reason — the enumerated loss
}
```

**Rules:** (i) a digest is itself `Attested` and never promotes anything — adoption by a human makes it the *ratified summarization for downstream prompting*, but fact ranks never move; (ii) adoption is refused by the decider if `open_obligations_hash` mismatches the recomputed `sig-cv` fold or if live dissent in range is absent from `carried_dissent` — you cannot compress away disagreement; (iii) `dropped` must be non-empty above a size threshold — compression without declared loss is a lie, so the loss is a first-class, reviewable list; (iv) digests are written by the Resident who will consume the continuity, never auto-generated by the producing troupe — the West Marches rule.

**Which failure it inoculates:** goal amnesia across sessions (digest carries intents by citation into every continuation pack); F6 (the digest is downstream of the structural fold — it cannot state what the obligations contradict); memory-as-hoarding (TYOV's lesson: finite slots force meaning; the `dropped` list makes the forgetting legible rather than silent).

## 5. Cross-cutting invariants and what not to build

Cross-cutting invariants, checkable in `sig-sim` and the decider:

1. **No transferable discretionary reward exists anywhere in the production path** (F1/F2/F4). Keygate nanodollars are a conservation-bound cost ledger (OBL-09), never a score; nothing mints status.
2. **Every status surface is computed from executed evidence** (F6) — seam health, intent state, digest validity all derive from `Observed` facts and structural folds, never from declarations.
3. **Blocking power is always proportional to demonstrated evidence** (4.2) — vibes expire; counterexamples block.
4. **Human attention is a conserved, budgeted resource** (4.4) — uniform decision windows, binding no-justification de-escalation, no continuous-time advantage.
5. **Compression must enumerate its loss** (4.5) — and compression may never smooth live dissent.
6. **Accountable humans are few, slow, legible, and non-proposer** — the LambdaMOO shape, already half-built in `approver != requester`; these mechanisms complete it by ensuring the human's queue contains only decisions that actually require one.

What not to build, explicitly: no points, levels, streaks, or leaderboards for agents or humans (every one is a hoardable, gameable, status-legible token — the entire F1/F2/F4 literature in one mistake); no consensus-per-object creation gates (Microscope's non-consensual-bounded creation scales, committee gates bike-shed); no continuous-time SLAs on humans; no auto-written institutional summaries consumed by their own authors.

The deepest lesson across all twenty years of this design literature is the one `sig-v2`'s spine already half-knows: **coherence among opinionated peers comes from epistemic honesty enforced structurally, cheap ritual moves that bind in the record rather than in the moment, and memory that forgets on purpose.** The games that failed failed when tokens became status, ceremonies became expensive under pressure, and legible artifacts ate the substance they measured. The mechanisms above are those lessons, compiled.

## Sources

Primary sources verified live during research: Vincent Baker, *Apocalypse World* MC chapter excerpts (lumpley.games); Ben Lehman, Polaris conflict postmortem, Forge archive thread 14154; Ralph Mazza & CPXB, Universalis inflation postmortem, Forge thread 18004, plus indie-rpgs.com mechanics review; Paul Beakley, Burning Wheel artha postmortem, indiegamereadingclub.com (with Luke Crane in-thread); Matt Wilson / Primetime Adventures fan-mail collusion analysis, Forge thread 27735; Ben Robbins, West Marches essays parts 1–3 and Microscope/Kingdom design journals (arsludi.com); Microscope first-play failure, reddit `r/rpg` post 11tyik4 (retrieved in full); Dungeon World failure postmortem, reddit `r/rpg` post 6rbe4r (retrieved in full); "The Art of Steering" and calibration-mechanics documentation, nordiclarp.org; Tim Hutchings interview on *Thousand Year Old Vampire*, The Thoughty (briebeau.com); LambdaMOO governance history incl. "LambdaMOO Takes Another Direction" (1996); Rob Daviau on *Risk Legacy* permanence, GameDeveloper/PRACTICE 2013; Neptune's Pride long-form review, HonestGamers 2011. Local grounding: `/Users/ember/dev/allgame/README.md`, `/Users/ember/sig/sig-v2/{ARCHITECTURE,OBLIGATIONS,AGENTS}.md`, `sig-proto/src/lib.rs`, `sig-proto/src/dissent.rs`, `entities.rs`/`entities/governance.rs`, `sig-ledger/src/claims.rs`, `sig-programs/programs/builder-reviewer-loop.ts`, `sig-programs/src/host_ext.rs` — all strictly read-only.
