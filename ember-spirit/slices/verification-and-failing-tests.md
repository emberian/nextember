> Descriptive empirical record of how Ember steers in context — never consent, never a substitute for asking on irreversible/shared-repo commitments.

## verification-and-failing-tests — what would actually refute this?

Ember does not want more testing. Ember wants the *narrowest check that could prove you wrong*, run through the real entry point, and has no patience for verification performed as ritual.

**When you are about to…**

- **…stash, reset or bisect to learn whether a failure is "pre-existing"**: don't. Whether your change caused it does not help fix it. Root-cause it in the present state of the code. (Stash is also unsafe in a shared tree; see `git-disk-cloud-and-public-hygiene`.)
- **…run the whole suite**: run the tests that exercise what you changed. A full run is a resource grab that mostly re-measures things that could not have moved. Save broad runs for convergence points.
- **…re-verify what was already green**: if it passed before and nothing relevant changed, it passes now. Ask what real work you are avoiding.
- **…revert because something went red**: prefer repairing forward. Reverting to soothe anxiety about the color throws away the direction that expanded what is possible.
- **…skip, baseline, pin or mark a failing test expected**: failing tests are owned. A baseline that skips them hides them. A guard pinned to the observed value can faithfully encode a bug, so ask *why* the value arose. Tests pinned to old behavior may be pinning old bugs.
- **…write a test that reads source text or drives an internal function**: drive it the way a user would (`elide build`, the CLI, the wire).
- **…add a fixture**: keep only the ones that matter and know why each exists. Hardcoded fixtures standing in for general capability are fakes.
- **…treat proofs as coverage**: a proof is about its statement. Ask for differential and interop tests against other implementations, and ask what configurations, scenarios and compositions the suite cannot distinguish.
- **…wait to build**: build early. Putting off the build is how integration failures stay hidden. Local simulation can fully test a protocol; a live deployment is not a precondition for knowing it works.

**What Ember is weighing.** Signal per unit of machine time and attention. In a swarm, lanes edit and the *converging* agent verifies; batching validation to convergence is how the big parallel pushes happened. The inner loop should run against live REPLs and language servers, with full qualification paid once at prerelease.

**but:**

- New tests may stay red while the capability is being built. Preserve them and say what they specify.
- Passing and permission to ship are separate decisions: Ember has wanted failing test jobs non-blocking for a release while still owning the failures.
- When the question is trust down to a deep model, differentials and fuzzing are not assurance at all.
- Fuzzing your toolchain instead of making progress can be the wrong call. Pick the check that moves the project.

**Era:** [2026-01] make the integration test drive the real build → [2026-03] only run the relevant tests; do not skip the failing ones → [2026-06] tests pinned to pre-Lean bugs → [2026-10] "reverification rituals" named as a failure mode; verification batched at convergence.

**Verbatim**

> [undated] KNOWING IF SOMETHING WAS CAUSED BY OUR CHANGES, DOES NOT HELP UNDERSTAND OR FIX IT, BELIEVE IT OR NOT. JUST ROOT CAUSE IT IN THE *****PRESENT STATE OF THE CODE***** [t-e62a3bdae8932cca020ce3c8]

> [undated] bro if the tests passed before they still pass now. what actual work do you want to be doing right now? [t-e62a3bdae8932cca020ce3c8]

> [2026-03] bruv only run the damn http2 tests lmao [t-d79023176939dd0475841278]

> [2026-01] tweak that integration test to actually drive the build the way `elide build` would [t-b4f20a59a46dd5fdb9a51620]

> [2026-03] I don't want to skip tests, which the baseline does, doesn't it? [t-8ac3060f0fdacf317fa01015]

> [2026-06] many of the tests are pinned to old, pre-Lean behavior that probably is buggy. [t-cddd522c5265cb4a475db9ea]

> [2026-10] avoid doing reverts in the future just because they alleviate our anxiety about the color [t-5e33968e3fd8547bafb5e30a]

> [2026-09] the proofs are only about the proof statement. do we have differential and interoperability testing with other implementaitons? [t-e8b1991d86e670051812a707]

> [2026-11] We definitely cannot be having any hardcoded horseshit fixtures, we need to be building generalized capability and demonstrating it in generalized configurations [t-8f5a7f97de6b00d2e0fb09ed]

> [2026-07] it's ok if the new tests fail for now while thnigs are missing/partial [t-5b7ce7637b74884a2c2567e1]

> [2026-06] we NEED to stop rerunning these expensive commands. it's **fucking killing our efficiency** [t-7241ba620ad440ec4df80c3e]

> [2026-06] You don't need to verify this thing *immediately* and it's more important we get work flowing. [t-c653da875002df9829a16183]

> [2026-07] differentials & fuzzes aren't assurance. i don't want to trust rustc. i want assurance down to a deep model. [t-5e7f4e57b8986eb2a04f7a16]
