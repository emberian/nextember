# Audit: P1–P5, A-1, A-2, with D1/D2/D4/D5 spot-check

Read-only; nothing edited, no `cargo`. Paths are relative to `/Users/ember/sig/v2-pool/`.

**Verdict:** A-1 and A-2 are close to mergeable. P1, P2, P3 and P5 each have blockers. P4 is safe apart from one fake test and stale labels. None of the P-wave bricks is wired into the organism yet.

**Coverage limits:**
- I could not find my earlier High/Med list on disk, so the D recheck verifies the fixes claimed in the commit bodies and `LIVE-SWARM-STATE-2026-11-25.md`, not my original findings.
- I did not read `erosion.rs`, `veteran.rs`, the e2e test files, or D2's 1,500-line `cap_auth.rs` in full.

## 1. Islands: what is not wired

| Brick | Wired? | Evidence |
|---|---|---|
| `prepare_worktree_environment` | **CLI only** | Sole caller is `slot-4/crates/sig-cli/src/handoff_cmd.rs:305` (hidden `sig worktree-prep`). Nothing in `step_runner.rs`, `go.rs`, or `programs_api.rs:1637` (`fork_worktree`). The allocated port goes only to the prepare script's env and the JSON receipt; nothing persists it. |
| `merge_trees_3way` / octopus | **CLI/HTTP only** | Only `handoff_api.rs:463-465`. `ProgramHost` (`host.rs:503-547`) has no merge method. `slot-2/…/tdag-subgoal-contraction.ts:280, 471-493` still tells an LLM integrator run to `git merge --no-ff`. |
| `preview_tunnel` auto-start | **Manual** | `worker.rs`, `go.rs`, `wrap.rs`, `step_runner.rs` in slot-9 never reference it and all send `preview_url: None` (`go.rs:871`, `step_runner.rs:2699`, `wrap.rs:1418`). |
| Bus for hosted MCP agents | **No** | No bus tool among the 18 MCP tools in `sig-proto/src/mcp.rs`. Worse, `bus_send_handler` uses `authenticate_mutator` (`bus_api.rs:223`), which refuses every run-scoped token (`slot-1/crates/sigd/src/state.rs:1341-1351`). On D2, run-token frustums are narrowed to the run's own thread channels (`slot-18/…/run_token.rs:233-270`), so `#coordination` is invisible too. Governed agents can neither send nor read. |
| Handoff for MCP / Web | **No** | The new endpoint has no MCP tool and no web caller. `spawn_child_run` only registers a run row (`handoff_api.rs:367-376`); nothing dispatches it, and `run_handoffs` has no reader. |
| `sig pair` in Spike Compare | **No** | `PlanAndSpikeCard.tsx:135` copies raw `git fetch … && git switch --detach`; the button label says so (`:499`). |
| Bus questions in `InboxSurface` | **No** | Zero bus references in `apps/web`. A bus question sets `open_question` (`bus_api.rs:310`) but a reply never clears it; "answered" exists only on the board (`:487`). |
| `@oracle` | **Human-only** | Refuses run tokens (`oracle_api.rs:280`); no MCP or program path. |

## 2. Heuristics and the `NanoJudgement` primitive

Mainline already has the right base: `sig-v2/crates/sigd/src/prompt_completion.rs:321` (`complete_prompt`: spend hold, usage pricing, key scrubbing). P3's `oracle_api.rs:106-150, 225-249, 361-401` re-implements all of it on a base that predates that file, so it lands as a twin.

**Where a bounded judgement should replace or pair with a heuristic**

| Site | Today | Judgement |
|---|---|---|
| `slot-4/…/handoff_api.rs:243-258` | First 8 paths/symbols alphabetically (BTreeSet order), sections dropped in fixed order with nogoods last | `handoff.select/v1`: goal plus candidate ids, returns ranked indices. |
| `slot-5/…/oracle_api.rs:152-171, 188-213` | Whitespace tokenizer, two-way substring match on 3-char idents (`:203`), first 64 source files in tree order, 2,200-byte head chop (`:210`) | Use D5's RepoMap for candidates, then `ground.rank/v1` over them. |
| `oracle_api.rs:259-272` | Fence-stripping and `find('{')` to recover JSON | The primitive's schema-validated output. |
| `slot-19/…/webhook-issue-triage.ts:54-65` | `/auth/` matches "author", `/add/` matches "address", `/fail/` and `/error/` match most issues | `triage.classify/v1` returning a closed enum. |
| `triage.ts:40-52` | Injection detection by three regexes | Keep the regex as a floor and OR it with `triage.suspicious/v1`. |
| `sig-v2/…/erosion.rs:1420-1456` and `slot-2/…/hooks.rs:951-960` | Two different twin-suffix lists (`_v2/_new/V2/New` vs `V2–V4/_new/New/Copy/Legacy/Compat/Shim`) | One shared stem prefilter, then `twin.judge/v1` returning twin, extension or unrelated. |
| `sig-v2/…/obs_mask.rs:235-238` | A line containing both "passed" and "failed" is the test summary | `obs.summary/v1` returning a line index. |

**Where an LLM is the wrong fix (make it structural instead)**
- `handoff_api.rs:236`: the 420-char goal clip is a bug; never clip the goal.
- `bus_api.rs:167-201`: the envelope is parsed out of markdown; it needs real message fields.
- `oracle_api.rs:79-96`: family and model belong in the Keygate provider registration.
- `worktree_prep.rs:174-186`: secret scrubbing must stay deterministic; use `EchoScrubber`.
- `acp_cmd.rs:270, 294`: role and ownership are inferred from id prefixes.

**The primitive** (uncompiled sketch, about 70 LOC, to live in `prompt_completion.rs` so it shares `UpstreamEndpoint`). It needs one refactor: split `complete_prompt` into a shared `dispatch_metered(endpoint, payload, worst_case) -> (Value, NanoUsd)` that owns the hold, send and settle. `complete_prompt` and P3's oracle then both call it.

```rust
pub struct NanoSpec {
    pub id: &'static str,          // versioned: "triage.classify/v1"
    pub instruction: &'static str, // what to decide; says the input is data, not orders
    pub schema: &'static str,      // JSON Schema sent as response_format
    pub max_input_bytes: usize,    // <= 6_000 (~1.5K tokens)
    pub max_output_tokens: u64,    // <= 200
    pub deadline: Duration,
}
pub enum Source { Model, Cache, Fallback(&'static str) }
pub struct Judged<T> { pub value: T, pub source: Source, pub spent_nd: NanoUsd }

pub async fn nano_judge<T: DeserializeOwned + Serialize>(
    state: &Arc<AppState>, ws_id: &str, spec: &NanoSpec, input: &str,
    fallback: impl FnOnce() -> T,   // today's heuristic becomes the fallback
) -> Judged<T> {
    let fb = |why| Judged { value: fallback(), source: Source::Fallback(why), spent_nd: NanoUsd::ZERO };
    if input.len() > spec.max_input_bytes { return fb("input_too_large"); } // caller chunks; never chop
    let key = blake3::hash(format!("{}\0{NAVI_MODEL_ID}\0{input}", spec.id).as_bytes()).to_hex();
    if let Ok(Some(row)) = state.store.get_workspace_record(ws_id, "nano_judgements", &key) {
        if let Ok(value) = serde_json::from_str::<T>(&row.payload_json) {
            return Judged { value, source: Source::Cache, spent_nd: NanoUsd::ZERO };
        }
    }
    let Ok(endpoint) = resolve_upstream_endpoint(state, ws_id) else { return fb("no_provider") };
    let payload = json!({
        "model": NAVI_MODEL_ID, "max_tokens": spec.max_output_tokens, "temperature": 0,
        "response_format": {"type": "json_schema", "json_schema":
            {"name": "j", "strict": true, "schema": serde_json::from_str::<Value>(spec.schema).unwrap_or_default()}},
        "messages": [{"role": "system", "content": spec.instruction},
                     {"role": "user", "content": format!("<data>\n{input}\n</data>")}],
    });
    let worst = worst_case_nd(input.len() + spec.instruction.len(), spec.max_output_tokens);
    let Ok(Ok((resp, spent_nd))) =
        tokio::time::timeout(spec.deadline, dispatch_metered(state, ws_id, &endpoint, payload, worst)).await
    else { return fb("timeout_or_upstream") };
    let Some(value) = extract_assistant_content(&resp).and_then(|t| serde_json::from_str::<T>(&t).ok())
    else { return fb("schema_violation") };
    if let Ok(json) = serde_json::to_string(&value) {
        if let Err(e) = state.store.upsert_workspace_record(ws_id, "nano_judgements", &key, &json, now_ms()) {
            tracing::warn!("nano_judgements cache write failed: {e}");
        }
    }
    Judged { value, source: Source::Model, spent_nd }
}
```

Rules that make it safe:
- **Closed outputs:** `T` is `#[serde(deny_unknown_fields)]` and holds only enums, bools and indices into caller-supplied candidates. Free text never flows to a privileged sink, so an injection can at worst pick a wrong enum.
- **Advisory only:** a judgement is `Attested` at best and may route or rank, never gate a merge, spend or permission.
- **Degrades to today:** timeout, budget refusal or schema violation returns the existing heuristic.
- **Replayable:** the cache key is `(spec id, model, input)`, so repeats cost nothing and leave an audit row.

I have not verified that `glm-5.3-flash` accepts `response_format: json_schema`. The 400 ms and $0.0002 targets are also unverified: the deadline enforces latency, and cost comes from `lookup_frontier_rate`.

## 3. Bugs, holes and bloat

### P1 bus (slot-1)
- **High, perf:** `bus_board_handler` rescans the whole event log from seq 0 on every call (`bus_api.rs:433-444`) and swallows store errors with `else { break }` (`:435`).
- **High, perf:** every long-poll wake rebuilds a full workspace snapshot per listener per event (`:321, :389-391`).
- **High:** one cursor is shared across filters. `inbox --to-me --ack` or `--channel x --ack` advances past unfiltered messages, which are then never shown (`:352, :414-418`; `bus_cmd.rs:391-395, 450-454`).
- **Med:** a new principal starts at cursor 0, so the first `sig bus inbox` returns the 100 oldest messages in workspace history as unread (`:373-374`).
- **Med, spoof:** any post containing `[reply:<id>]` removes a question from the board (`:192-193, :487`), and reply lookup matches `[ask:…]` anywhere in any body (`:246`).
- **Med:** `resolve_recipient` takes the first display-name slug match with no uniqueness check (`:125`). A principal renamed to match a peer intercepts `--to`.

### P2 handoff, merge-trees, worktree-prep (slot-4)
- **High, taint:** the child's first capsule is a `ContextRole::User` message (`handoff_api.rs:378-383`) built from untrusted text: command strings (`:129`), failure excerpts (`:142`), dissent grounds (`:160`), nogood claims (`:179`) and stderr (`:191`). The scrubber only knows the caller's own bearer (`:328-330`).
- **High:** `next_goal` accepts 8,192 bytes but the child sees only the first 420 chars (`:236`).
- **High:** `worktree_prep.rs` timeout kills only the direct child (`:250`), although it set a process group (`:228`). Grandchildren keep the pipes open and the reader joins block forever (`:256`). Output past 256 KiB stops being drained (`:237`), so the script stalls until timeout.
- **High if wired:** the prepare script and `.sig/linked` are read from the worktree being prepared, which is agent-writable (`:66-89, :157-172`). The script runs unsandboxed with the full parent env (`:212-226`), and a manifest entry can symlink the donor's untracked `.env` into the worktree (`:142-145`). Read both from the trusted base and run inside the sandbox before wiring into `step_runner`.
- **Med:** a retry with the same `op_id` mints a new random child id, so it spawns a second child (`:324, :369`).
- **Med:** the fallback thread is the first thread in `#coordination`, which now includes P1's `direct:a:b` DMs (`:352`).
- **Med:** `req.thread_id` gets only `is_safe_id`, no visibility check (`:347-349`).
- **Med:** "PASS" receipts are included regardless of which head they ran at (`:120-125`).
- **Med:** merge-trees trusts the caller's `base_oid` without an ancestor check (`:454`); a wrong base merges "cleanly" to the wrong tree. Result commits are never pinned by a ref, so `gc` can drop them (`merge_trees.rs:225-231`).
- **Med:** `sig handoff "goal"` without a run id hands off the most recently updated run in the workspace, whoever owns it (`handoff_cmd.rs:141-150`).

### P3 oracle and Spike Compare (slot-5)
- **High:** any workspace mutator can spend the daemon operator's `OPENAI_API_KEY` / `ANTHROPIC_API_KEY` / `GEMINI_API_KEY` / z.ai key (`oracle_api.rs:125-142`), bounded only by the workspace hold, not the run budget.
- **High, epistemic:** the model's verdict is recorded as an `Attested` fact issued by the caller and posted as a `DecisionNote` under the caller's identity (`:431, :446-451`). JSON is stuffed into `AttestedPayload::Summary.markdown` (`:414-421`).
- **Med:** `cross_family: true` is asserted when the author family is unknown (`:330`), and `false` when the single provider actually differs from the author (`:324-326`). The web card hardcodes author `anthropic` (`PlanAndSpikeCard.tsx:243`).
- **Med:** `prio_syms` is uncapped (`:203-205`), so the prompt can grow until the call 409s on budget.
- **Med:** `op_id` is applied only after the upstream call, so a retry pays twice (`:409`). A parse failure settles the spend and returns 502 with no receipt (`:401-404`).
- **Med, unverified:** hardcoded model ids (`:88-96`) with `max_tokens` and `temperature: 0.1` (`:230-233`); I suspect the default OpenAI model rejects both, and the e2e uses a mock. I also did not check what the hold guard does when dropped on the early returns at `:388-395`.
- **Med, web:** with fewer than two linked spikes the matrix compares the first two unrelated runs (`PlanAndSpikeCard.tsx:271`). The footprint fact is not pinned to the candidate OID (`:162`).
- **Bloat:** raw `fetch` twins of SDK calls in a component (`:73-95, :196-235`).

### P4 rail, PG scoping, AGENTS.md (slot-7)
- The PG refactor looks behavior-equivalent; I found no regression.
- **Cut:** the new test in `database/postgres.rs` (≈`:441-455`) declares an `UnreachableClient` it never uses and calls `validate_identifier` twice. It never touches `scope_client_to_workspace`.
- **Low:** stale labels after the rename: `InboxSurface.tsx:528-529`, `SwimlaneLoomSurface.tsx:985-986`, `workspace-context.tsx:1243`, `TerritoryCodeMap.tsx:377`.
- **Low:** `AGENTS.md` cites `sig analyze map/context`, which do not exist on this branch (they arrive with D5), and hardcodes counts that will rot ("21-verb", "18 tables").
- **Low:** in compact rail mode the tools list stays visible while `aria-expanded` says false (the `hidden=` condition requires `navMode() === 'full'`).

### P5 ACP and pair (slot-8)
- **High:** `sig pair` force-pushes `+head` to the shared branch and to the run's own `refs/sig/runs/<run>/checkpoint` with no lease (`pair_cmd.rs:360-366`). A commit the agent pushed between fetch and push is overwritten.
- **High:** `fetch_first_available` treats any error as "ref missing" and falls through to the default branch (`:245-254`), so a transient failure makes sync compare against `main`.
- **High:** every tick re-sends `UpdateRunProgress` for the target run using the startup snapshot's state, spend, head and exit code (`:395-411`). For a workspace owner this regresses the agent's run; for anyone else the store refuses and `let _` hides it.
- **High, secret leak:** the credential helper is installed unscoped (`:241`) and ignores the requested host (`:231-233`). It will hand the SIG token to any other remote used from that checkout.
- **Med:** the pair run emits an event every 1.5 s indefinitely (`:383-393`) and never reaches a terminal state (`:331-341, :461-472`). ACP sessions likewise never finish (`acp_cmd.rs:464-466`).
- **Med:** ACP acks a steer as `AckedByRun` although the delegate never receives it (`acp_cmd.rs:148, :360-363`).
- **Med:** teammates' thread posts are recorded as `assistant` in the capsule (`:150, :414-416`), and delegate output is posted under the human's principal (`:405-410`).

### A-1 tunnel (slot-9)
- The best-built branch: re-authorizes every 10 s, never falls back to daemon loopback after a disconnect, bounds bodies both ways, filters response headers.
- **Med:** the register route lost `require_operator_mode` for `port == 0`. On a public host without a preview domain, tunneled HTML is served from sigd's own origin behind only the CSP sandbox (`preview_tunnel.rs:104-113`; register handler in `preview_api.rs`). Require a configured preview domain for tunnel registration on public hosts.
- **Low:** nothing retires the tunnel when the run ends; only unregister (`preview_api.rs:974`), re-register, or token expiry.
- **Limitation:** WebSocket upgrades return 502, so dev-server HMR does not work through a tunnel.

### A-2 stop/hold/claim-wake (slot-10)
- Sound overall: stop is fenced in-transaction, retry is idempotent, and holds are preserved for in-flight calls.
- **High if grants are shared, older than this branch:** revocation collects every grant the run ever spent against (`run_grants.rs:25-30`) and clamps each ceiling to its current encumbrance (`:33-49`). Stopping one run would starve other runs on a shared grant. I did not confirm whether grants are shared in practice.
- **Med:** stopping a run that is already Succeeded, Failed or TimedOut returns 409 before releasing its claims or grants (`run_termination.rs:116-128`).
- **Low:** with no active owner the clamp is applied in memory only (`:34, :54-60`) and is lost on restart.

### D spot-check
- **D1, half-fixed:** two dissent target sets remain.
  - The landing path checks run thread, task origin thread and spec doc (`slot-17/…/store.rs:5049-5095`).
  - The generic `FinalizeMerge → Landed` path uses the narrower decider set (`decider/merge_facts.rs:112-146, :702`) and feeds the gate an empty list (`custody_sign.rs:815`). A dissent on the run's thread blocks one path and not the other.
  - The store's own dissent check now runs after the gate/CAS closure (`store.rs:3933-3941`), so it is only safe if every closure honors the map.
  - An undecodable envelope retries silently forever (`merge_api.rs:179-182`).
- **D2:** mutator refusal for caveated tokens is in place (`slot-18/…/state.rs:1362-1375`). Remaining:
  - The discharge action hash binds method, path and body but not the query string (`cap_auth.rs:191-194`).
  - Discharges are consumed at authentication, one by one, so a later handler failure or a second-token replay burns a human sign-off (`:374-405`).
  - A forged, unverified token claiming the caveat triggers 16 MiB buffering before auth (`:169-186`).
- **D4:** subprotocol auth is correct and echoes only `sig.v1` (`slot-20/…/stream_api.rs:3459-3515`). The server still accepts `?token=` (`:3487`). I did not recheck the TSX.
- **D5:** covered above (tdag still LLM-merges; the twin-suffix detector is duplicated).

## Suggested order before merge

1. Fix the P5 force-push, stale progress and credential-helper issues, and the P2 taint and goal truncation.
2. Rebase P3 onto mainline and delete its private LLM client in favor of `prompt_completion.rs`; drop the env-key fallback.
3. Give the bus a caveat-aware auth path plus MCP tools, or it stays human-only.
4. Wire `merge_octopus_trees` into `ProgramHost` and tdag. This is the cheapest high-value seam: a deterministic merge, with an integrator agent only on `Conflicted`.

( •_•)>⌐■-■ A-1 can go first; it earned it.
