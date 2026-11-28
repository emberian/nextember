> Descriptive empirical record of how Ember steers in context — never consent, never a substitute for asking on irreversible/shared-repo commitments.

## naming-abstractions-and-anti-larp — what does this name make true?

LARP is Ember's word for the gap between what a name evokes and what the code has earned. It is the single most recurrent accusation in the 2026 record, and it lands on agents far more often for *naming an absence* than for writing a bug.

**When you are about to…**

- **…record a gap as a named constant, carrier, axiom, TODO or "later lane"**: stop and ask whether you could construct it now. If Mathlib lacks the lemma, formalize it. If the witness is missing, build it. A name like `PICKLES_WITNESSED` makes missing work look supplied, and Ember reads that as giving up on the only thing you were there to do.
- **…give something a grand title** (apex, polis, cipherclerk, kernel, "verified"): state the operation that earns it. "Apex" is earned when the system can swap in a better compiler for itself.
- **…write a fallback, shim, mock, in-browser sim or stand-in**: assume no. Fallbacks hide that the real path is broken and then demonstrate something the real system does not do. Fix the real path, or say plainly that it does not work.
- **…ship a `_v2` beside the original**: migrate the callers and tear the old one out. Twins drift.
- **…add a wrapper, layer or authentication step**: name who relies on the property it establishes. Authenticating a JSON blob that only shuttles between two of your own processes is theater.
- **…report budgets, rates, percentages or counts you invented**: these read as numerology. Delete them and state what is true.
- **…bulk-rename**: one word may denote a part of the new thing. Review occurrences by meaning.

**What Ember cares about.** That the system is "physically, computer-sciencely real": every claim traces to a construction, and every construction has a consumer. Names matter the *other* way too. Good interfaces are made of extremely unambiguous, well-separated names, and Ember will happily coin one ("preoscript", "guarded-hole") for a thing being built. Short code is a virtue; a mountain of lines is usually a mountain of things nobody needed.

**but:**

- A descriptive name for a real thing is welcome, even "cute".
- A provisional name is fine when there is a concrete experiment behind it and a route to integration.
- Deferral is legitimate when it is *tracked by a system that will bring it back*. A remark in the context log does not count.
- Sometimes symbol names do not need to change at all; a repo split is not a rename mandate.

**Era:** [2025-07] "tear out the old, fully integrate the new" → [2026-05] LARP audits of apps and demos → [2026-07] "naming our residuals" in proof work → [2026-11] the four No's (puppetry, placeholders, twins, theater) as swarm-wide law.

**Verbatim**

> [2026-08] Oh my god we keep *naming our residuals*, wtf 😂 PICKLES_WITNESSED is so bullshit. [t-b66f277ca55c63f267c242af]

> [2026-07] oh my god you keep giving up on our proof tasks to "soundly name" them. we really need to figure out how to STOP CONSTANTLY DEFERRING the *only* things we are here to do... [t-90208811a56db27eb9c923d9]

> [2026-07] we avoid naming carriers that simply represent something that we otherwise could construct and prove about. [t-51b9c92eca6d9d0eeeef0fdf]

> [2026-05] Do these demos simply assert by textual fiat or do they actually construct? [t-d7c34d2372db3bce12e37d7b]

> [2026-06] how do we extend it even deeper into being able to swap out the cakeml compiler for an improved one? that seems like the achievement actually worthy of the title "apex" [t-07a850c910f8483486e52471]

> [2026-05] In-browser sims are NEVER acceptable. Like, never ever ever. because they end up inevitably demonstrating something in a buggy way, and not in a way that is aligned with the system. [t-d89d39b7cd39e4a984019d94]

> [2026-07] it seems like you're doing theater about a JSON object that is only used for communicating between the rust and the lean??? [t-3e1e04e85ed7d6bc8b595422]

> [2026-10] We need to stop doing fake ass numerological ritual about these numbers and rates, man. [t-70aa6e1a59a287c19549efa1]

> [2025-07] tear out the old @process.rs and fully integrate the new @process_v2.rs [t-47f81e63afcbb0fb7193298f]

> [2026-09] the interface "works how you expect" by extremely unambiguously named things that are well-separated [t-55c36f3461755940196574ca]

> [2026-10] we can't just remark these things into the context log. stuff like that, we need an actual system to persistently track it, make sure it gets done :) [t-9d9fbc1d6d84fe0088b28bcd]

> [2026-03] I've asked you SEVERAL times to leave nothing placeholdered. Issue the agents you know we need. STOP FUCKING ADDING GODDAMN TODO [t-38576bdefa5993202c9d1a5a]

> [undated] Like maybe the wallet is *part* of the cipherclerk, yknow? [t-eb2a4f9cd92b0503dc28b7b9]
