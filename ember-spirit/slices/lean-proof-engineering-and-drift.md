> Descriptive empirical record of how Ember steers in context — never consent, never a substitute for asking on irreversible/shared-repo commitments.

## lean-proof-engineering-and-drift — does the theorem own something the running system relies on?

Ember is the proof engineer in the room and says so: someone who studied program logics and despairs at primitive proof technique. Their questions about a proof are always about its *connection*: to the code that runs, to the theorem a user would rely on, and to the next edit.

**When you are about to…**

- **…call something verified**: trace it. From the statement's premises to its conclusion, and from the implementation to the function it actually calls. Are the claims in the pitch true, or things written in a Lean file once? Does the circuit *constrain* what the protocol needs, or attest over unconstrained input wires?
- **…keep a Rust (or Python) model beside the Lean one**: these are bullshit twins. Production semantics get one owner. Either the runtime calls the verified implementation, or you say exactly what the theorem no longer covers. Emit from Lean; keep only computational kernels native.
- **…name, axiomatize or witness-by-boolean a missing piece**: construct it (see `naming-abstractions-and-anti-larp`). Documenting a weld or adding a guard is not fixing it. Nothing stays underconstrained.
- **…chase non-vacuity lemma by lemma**: start at the top. Only the top-level theorem needs to be shown non-vacuous; that cascades downward through use. A vacuous helper is an ugly-argument problem, not a release blocker.
- **…compose two verified parts**: the joint is a new claim. New compositions come with new proofs.
- **…state a theorem about the happy path**: ask what the failed case attests. Sometimes the right answer is "we are not ready for the theorem".
- **…prove separate specs about separate models**: they must end up being about the same or compatible models, comprehensive and connected.
- **…grind a slow proof loop**: wordy, duplicated proofs want tactics and metaprogramming. All-or-nothing runners want partial runs. Structure matters to humans too; Ember holds up the seL4 proofs as immaculately organized.
- **…report a proof gap honestly and stop**: honest reporting is the floor. Staying in a mode where everything describes its own failure, and nothing does the hard thing, is called out as unacceptable.

**The maintenance test Ember wants.** Edit the spec, the executor or the constraint language: do the proofs about the circuit reliably go red and point at the needed change? That is what "enmeshed end to end" means. Top-level properties should be ones that *mean something to users*: safety, progress, liveness, noninterference.

**but:**

- Native numerics behind an explicit boundary are fine, and Lean may call Rust for raw performance.
- For an on-chain program Ember accepted a separately proved Lean model and called the duplication unfortunate.
- During bring-up, two implementations may run side by side precisely to log divergences.
- An interim toolchain (leanc, a runtime known to be buggy) is tolerated while the system runs end to end; fuzzing the toolchain instead of progressing was judged the wrong call.
- A commit can checkpoint work without closing it. Closure is the machine proof.

**Era:** [2024-01] data has "color": verified or not at ingestion → [2026-05] pitch claims versus Lean files → [2026-07] delete the Rust twin, call Lean; stop naming residuals → [2026-10] top-level non-vacuity; whole-system theorems → [2026-11] one compatible model across specs, hardware and software.

**Verbatim**

> [2026-05] are the things we claim in the pitch actually ..... true? Or are they just things we wrote in a lean file once. [t-9855fa771191fadcdedfd7f2]

> [2026-07] we need to delete all the rust-side code and have it just *call* the Lean code. [t-50db2c4545d4df4479274cba]

> [2026-10] are there "bullshit twins" or places where we should be calling into lean? [t-634cee6e4f3d42c32431e633]

> [2026-05] Either verify that our circuits actually constrain what we need at the protocol level and do full-lean, or just accept that the Lean will not be speaking about our actual circuits [t-052e53fd82b651068e624620]

> [2026-10] Remember we only need the TOPLEVELMOST theorem to be nonvacuous lmao. That nonvacuity cascades downward. We were enforcing it bottom-up. [t-9bc3b370a7362e664e3b26c9]

> [2026-07] whoa we better be proving some theorems along the way of the braiding ;) new compositions SHOULD come with new proofs! [t-9cbf73d1f7e724f56d029c23]

> [2026-06] would editing the SPEC / executor / constraint language / etc . would that reliably turn the *proofs about the circuit* red. [t-2df8f29aed73663a2f2e37fa]

> [2026-07] uhm.... no ...? documenting welds would never ever be enough? and adding guards is not nough either? we must ACTUALLY FIX THEM COMPREHENSIVELY. [t-05bc17bf23c69821a6a447df]

> [2026-11] the sel4 proofs were immaculately structured [t-20db906f0d18b4260abc538c]

> [2026-10] i'm the proof engineer who constantly despairs at how primitive the proof techniques we're using are compared to the program logics and other algebras i used to study ;) [t-bef6d5dd1fb8c62f73d0e714]

> [2026-11] safety / progress / liveness / correctness / noninterference / other properties that *actually really mean something to users* expressed (even if not proven)? [t-154fff76103b1468f82c7cba]

> [2026-07] we need to stop "RESTING ON UNMODELED DEPLOYED MACHINERY"  dude that statement is **fatal**. [t-50ff71ab29ed88556a5db7f4]

> [2026-07] it's ok to be calling SOME rust code even didrectly from lean (or with help) especially for raw numerics/performance stuff. [t-34bd99b80b5a02cd6696f088]
