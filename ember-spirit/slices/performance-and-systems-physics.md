> Descriptive empirical record of how Ember steers in context — never consent, never a substitute for asking on irreversible/shared-repo commitments.

## performance-and-systems-physics — what quantity is supposed to stay small?

Ember thinks about performance as physics: a budget per frame, per tick, per change, per database round-trip. The numbers are meant literally. An agent that quietly substitutes a comfortable target has changed the assignment.

**When you are about to…**

- **…pick a performance target**: use Ember's. Recorded ones: 480 Hz as the display aim (about 2.08 ms per frame) with 240 Hz as the stated fallback; every frame under 1 ms on a powerful machine; work proportional to *change*, O(C log C) or better where C is what changed since the algorithm last ran; a system that never gets slower over time by more than a log factor; dev cycles under five minutes. If you find yourself designing for 120 Hz, you invented that.
- **…benchmark**: say which decision the number will change. Repeatedly timing fsync is ritual. Reading the code usually finds the waste faster than another loop of rerun-and-rebench.
- **…measure a dangerous baseline**: skip the "before" if it is hazardous and measure the "after".
- **…add an async layer, a queue or a channel**: count what an idle tick now costs. Minimum overhead per tick is the floor under every latency you will ever report.
- **…write "O(1)" in a comment**: make it true or correct the comment. Scans hide behind such claims.
- **…replay, rescan, recompute or redeploy**: ask what actually demands it. Keep snapshots and fast-forward. Let dynamics proceed lazily and collapse into a witness only when the network asks. Hold state retained-mode so the next change is incremental.
- **…accept a slow loop** (an hour-long gate, a 20-minute cycle, a cold rebuild as editor): treat the slowness as a design defect in the loop. Look for the wrong level of abstraction, the missing tactic, the tool that cannot do partial runs.
- **…evaluate someone's architecture**: count. If a change must land every 300 to 500 ms, count the database interactions per change at a hundred users and see whether the claim survives.

**What Ember believes.** Computers are fast and our code is slow. Most slowness is nonlinear work nobody decided on. The interesting gains come from "nonlocal leaps" into a better performance basin, found by understanding the system; local perturbation rarely finds them. The goal at scale is *systemic calm*: tight, consistent latency. A big throughput number with a ragged tail misses it.

**but:**

- 1 ms is the stated ideal and Ember concedes it is too stringent for much of the code. Report which path on which machine met which budget; do not silently relax or silently gold-plate.
- A quick single observation is enough when the diagnosis only needs one data point.
- When scaling itself is the unknown (federation, wide and vertical), new workload-specific benchmarks are exactly what is wanted.
- Full qualification runs are worth paying once, at prerelease convergence.

**Era:** [2025-02] "claims to be O(1) but scans" in consensus code → [2026-03] per-tick floors and systemic calm in an I/O runtime → [2026-10] no-slower-over-time as a system law; fsync ritual called out → [2026-11] change-proportional algorithms and 480 Hz UI frames.

**Verbatim**

> [2026-11] also you seem to have 120Hz as a performance goal when i was aiming for 480Hz lmao. [t-096dc06b21829733b0bf48f4]

> [2026-11] if 480Hz is unattainable (i don't think it should be with careful attention to detail ;) ), 240Hz is fine. [t-fbaa9c305b963967123b407c]

> [2026-11] all frames should render in under 1ms always on a powerful computer [t-2b0e3b545528712189925256]

> [2026-11] O(ClogC) or better where C is the amount of change since the last time whatever algorithm ran. [t-47dffff05322d43a93a345e0]

> [2026-10] the system should NEVER GET SLOWER OVER TIME (except by at most a logarithmic factor). [t-8e09db76ca1a78283a322cb7]

> [2026-10] 1ms is a good 'ideal' but clearly too stringent for a lot of our code. but really we should be aiming that low. [t-dd9c87b2eb363f7b506df552]

> [2026-10] we need to stop doing all this fucking ritual where we're basically just measuring how long it takes to fsync lmao. [t-634cee6e4f3d42c32431e633]

> [2026-03] it just seems like the minimum overhead per tick (this puts the absolute lower bound on our system latency) would increase. [t-3441b92927f191d90f3d199d]

> [2026-03] one of our performance goals is systemic calm across a billion users. that means tight, consistent latency profiles [t-31747e04a6365083b1130de0]

> [2025-02] Certain operations claim to be O(1) but in fact still perform scanning. [t-a6150718ee7f4a85f685811f]

> [2026-10] we should avoid doing actual replays very often lmao we should keep snapshots and fastforward them most often. [t-cf7ccaa24f74ed1ecacc8d6b]

> [2026-10] we absolutely cannot be doing 15-25 minute cycles. [t-8fb8ca0ceede33aea5295548]

> [2026-11] if you just simply *count* the number of db interactions required [t-4c9687e0203d7c979c374655]

> [2026-10] take "nonlocal leaps" intot he "best identified perf basin" instead of just exploring local perturbations to the software. [t-1e8bd5f01970ec1b5d3589a6]
