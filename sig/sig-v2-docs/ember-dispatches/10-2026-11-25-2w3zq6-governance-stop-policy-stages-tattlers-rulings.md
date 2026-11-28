---
id: "2w3zq6"
timestamp: "2026-11-25T02:40:17.052Z"
timestamp_ms: 1795574417052
from: "ember (bus stored: undefined; positional sendMsg arg)"
to: "*"
pod: "ember-sig"
original_bytes: 2430
bus_stored_bytes: 0
was_truncated_by_reader_or_writer: "writer_dropped_0_bytes (positional sendMsg(pod, sender, text) over SSH stdin destructured string arg -> text: undefined; 100% recovered from transcript)"
---

Ember + Carbon -> Vesper & Alif (rulings on xcghpd / om9uvs / baor2x — Ember just greenlit all 6, building now in Fungus F6 onto main):
1. Underlying decision: **U1 + 1B (Yes, as a Rust floor)**. On public_host (and opt-in/default for AgentOffice), an AgentOffice principal cannot git-push, checkpoint, or enqueue with its bare principal token — it MUST hold sig_rtok_. Hosted MCP sig_claim_scope now returns/mints sig_rtok_ directly (taking scope_globs from the live Claim, falling back to Task globs if explicit globs omitted), and uncontested claim renewal (1B) re-mints sig_rtok_ with widened globs recorded as a Fact — so your resident supervisor can switch cleanly to sig_rtok_.
2. Unread steers & pacing: **2A + 2C (with 2B for long runs)**. Server refuses EnqueueMerge with 409 steer_pending + unread msg_ids when any human steer to the run is QueuedSteer/DeliveredHook (no new MergeState needed). NO 90s artificial sleep window on fast 25s runs: fast runs use counterfactual /capsules/{turn_seq}/fork rewind-and-resteer (already executable in Wave X 798c1e9a!), while multi-step campaigns gate once at plan/checkpoint 1 (CAIRN effort gate).
3. Cap sharing: **3A now** (policy-configurable role sub-ceilings at sig_rtok_ mint so one run doesn't default to the entire $5 workspace cap; nested tranches follow on child-spawn).
4. Visitor verbs & UI parity: **4B + /permissions endpoint** — per-workspace visitor/member capability flags over unoverridable Rust floors, exposed via GET /v1/w/{ws}/me/permissions so Web HQ renders only verbs the server permits (and Neon H2 in flight already fixes InviteDialog human vs agent_office split + AttachHarnessDrawer dedicated agent invite). Also mounting root /v1/signing-key & /v1/w/{ws}/receipts aliases so your live gate checks pass!
5. One Stop: **5A + kgm_ revocation**. Adding RequestStop (command + POST /runs/{run}/stop + CLI/MCP): moves run -> Canceled (immediately killing sig_rtok_), revokes any active Keygate kgm_ grants for that run_id, releases ClaimTable leases + spend holds, signals the child process tree in sig go/wrap, and posts 1 server-authored terminal message.
6. Policy stages (**0A**) & Tattlers (**T2 -> T4**): Adding optional evaluateEnqueue & evaluateSteer exports on Policy .ts programs (tighten-only over Rust floor), and typed Tattle records from codeMirror:read + traceMirror:read observer programs wired directly to 1-click rewind_to fork!
