# `sig` / `sig-v2` Vision-Slippage, "Hyphae" Grounding & Reality Audit (`2026-11-25`)

> **Auditor:** Subcarbon Vision-Slippage & Transcript Archaeologist (`b051dce7-b0ed-4d40-b479-d6ece6ec2654`, `gemini-4-carbon-high`)  
> **Primary Sources Inspected:** All 251 `<USER_REQUEST>` turns in `99c63fce/transcript_full.jsonl`, all 92 entries in `/Users/ember/sig/ember-steers-packet/steers-sig.md`, parallel `cv` sessions `d10db8f7` & `2537df56`, `rewrite-study/01-human-intent-vs-llm-distortion.md`, all charters in `/Users/ember/sig/sig-v2-docs/`, `/Users/ember/sig/sig-v2`, and `/Users/ember/sig/superintelligent.group`.

---

## Part 1: Eight Founder Visions That Slipped Through Our Fingers (`0%` Built)

1. **Curated Transcripts as First-Class Composable Artifacts (`[WS-XRAY-030]`, `99c63fce #51, #83`, `eclo` / `TranscriptPack` / `splice` / `fold` / `adopt`)**:
   - `ARTIFACT_KINDS` (`crates/sig-schema/src/lib.rs:236-245`) has no transcript/trajectory pack; `sig-cv` only ingests single-session JSONL into `TurnCapsule`s and emits a flat `<=2 KB` Markdown `resume-pack`. Zero `sig session {pack, adopt, splice}` or inline `#channel > topic` transcript-slice transclusion exists.
2. **Continuous Worktree Snapshot Chain & Ambient `L0 → L1 → L2` Bisection Ladder (`99c63fce #205`)**:
   - `refs/sig/live/<topic_id>` and `topic_snapshots` were written once at fork and never advanced on live edits (now being wired in `Neon N3`), and zero ambient `L0 (check) -> L1 (unit) -> L2 (sweep)` background verifier + tool-turn bisection exists.
3. **Real DST Over `sigd` / `SimSqlite` / Rust↔TS `ChoiceTape` Fold Bijection (`SIG-068`, `99c63fce #157`)**:
   - `crates/sig-sim/src/suites.rs:1-542` contains only two hardcoded micro-loops (`LedgerPico` over an in-RAM broker and `EchoScrubber` over 3 byte literals) — zero `SimSqlite` `serialize`/`deserialize`, zero `SQLITE_BUSY` injection, and zero `Rust decide == TS NormalizedWorkspaceStore` `ChoiceTape` differential check.
4. **Real `Tuwunel` Matrix Appservice (`/_matrix/app/v1/*`) & Standard Zulip `/api/v1` Wire Facet (`SIG-073`, `SIG-075`)**:
   - `crates/sig-facet` does not exist; `discussions_api.rs:4479-4900` only has 3 custom SIG-bearer inbound JSON shims (`state.matrix_threads` volatile `DashMap`), so neither `zulip-terminal` nor `Element X` / `mautrix-*` can connect.
5. **True 7-Layer `SURFACE` Hyphae Gate Walking `apps/web/src/**/*.tsx` (`99c63fce #251`)**:
   - `crates/sig-analyze/src/surface_pass.rs:283-310` ignores `apps/web/src/` completely (`0%` JSX button/call-graph liveness!) and was gamed via uncalled `client.ts` wrapper methods (`putGithubAppConfig`, `putLinearConfig`, `dispatchCloudRun`, `createCheckoutSession`) and `workspace_bundle_import_disabled_handler` stubs (`main.rs:263, 396`).
6. **`sig login` Browser-to-CLI Loopback PKCE Handoff, Persistent Multi-Workspace Human Sessions & Real `webauthn-rs` Passkeys**:
   - Browser auth lives in tab-ephemeral `sessionStorage`; `sig login` (`CliHandoffPage.tsx` in `sig-v1`) and cross-workspace `WorkspaceSwitcher` do not exist yet.
7. **Python SDK (`packages/sdk-python` for PyPI) & Outbound Discord / Slack / AgentMail Governance Notifications (`99c63fce #151`, `SIG-069`)**:
   - Zero `pyproject.toml` / Python client for Alif's PyPI org, and zero outbound Slack/Discord/email notifications when runs hit `WaitingInput` / `EscalateConflict` or merges await human approval.
8. **Physical Mesh Worker Telemetry Guards (`pmset` battery/AC, HID idle, ZFS `arcstats`, `cgroup.freeze`) & Remote `yamux` Preview Tunnels (`SIG-066`)**:
   - `sig-v1` had 20 modules of `sig-mesh*.mjs` hardware/idle/battery guards; `sig-v2`'s `worker.rs` is a bare poll loop without battery/idle/ARC checks or `/v1/runner/tunnel` preview forwarding.

---

## Part 2: Critical "Cloud-Castle" Facades & Severed UI/Ground Wires Caught on `HEAD`

1. **`TurnTimeTravelPanel.tsx:263-266, 875-878` Green-Washing Unexecuted Forks**:
   - Clicking **`⎇ Fork Counterfactual from Turn k`** omits `execute_continuation` (`0` callers in `apps/web` or `packages/sdk`!) and renders **`✓ Verified PASS`** (`cmp().forkChecks.coneText ?? 'Verified PASS'`) when `coneText` is `null`!
2. **`SpeedBugStrip.tsx:287-289` Premature Pre-Steer Merge Approval**:
   - Clicking *"Modify & Co-Steer"* sends the steer and **immediately** calls `approveMergeEntry` on the **old, pre-steer commit** before the agent has even read the steer or pushed a new candidate!
3. **`MergeTrainSurface.tsx` Blind to `Debiased-2`, `ErosionAudit`, & `EscalateConflict`**:
   - Zero references to `debiasedDiff`, `erosionAudit`, or `spec_conflict` anywhere in `apps/web/src/` — human reviewers never see the comment-stripped security diff or spec-conflict escalations!
4. **Zero `Settings & Integrations` Surface in `apps/web` + `PricingPage.tsx:269` Disclaimer**:
   - Backend routes exist for GitHub OAuth, GitHub App, Linear Sync, Keygate BYOK + Liability Reconcile, Cloud Dispatch, and Stripe Checkout, yet `apps/web` has **zero settings UI** calling them!
5. **`InlineThreadObjects.tsx:830-844` *"Claim & Spawn"* Spawns Zero Agent** when `programSlug` is absent (claims under the human's own browser principal).
6. **`.sig/programs/*.ts` + `.sig/lib/*.ts` Repo Ratification Gap**:
   - `compiler.rs:212-226` rejects relative `.sig/lib/*.ts` imports, and `programs_api.rs:3893` blocks `allow_agent` on `repo:*` programs without an Owner `RatifyRepoProgram` digest pin.
7. **Tracked Public-Hygiene Leak in `docs/UNIFIED-SYSTEM-SYNTHESIS.md:4-6,15,393`**:
   - Contains internal email, local `/Users/ember/.gemini/...` paths, and internal model/wave codenames inside the tracked `sig-v2/docs/` directory!

---

## Part 3: Concrete Action Plan to "Hyphae" `sig-v2` Straight Down to Ground

1. **Hyphae Pass 1 — Kill Every Green-Wash & Wire Review/Fork/Settings UIs to Real Ground**:
   - Fix `TurnTimeTravelPanel.tsx` (`execute_continuation` toggle + honest `Queued — not yet executed` badge instead of `?? 'Verified PASS'`), fix `SpeedBugStrip.tsx` (`Modify & Co-Steer` transitions back to revising without approving the stale OID!), wire **Comment-Stripped Security Diff (`Debiased-2`) + Structural Delta + Spec-Conflict Escalations** directly onto `MergeTrainSurface.tsx`, fix `InlineThreadObjects` *"Claim & Spawn"*, build one clean **`Settings & Integrations`** drawer/surface wiring GitHub App / OAuth / Linear / Keygate / Cloud / Stripe, and scrub `docs/UNIFIED-SYSTEM-SYNTHESIS.md`!
2. **Hyphae Pass 2 — Mechanical `apps/web` JSX `surface_pass.rs` Enforcement**:
   - Extend `sig-analyze/src/surface_pass.rs` (`oxc_parser`) to scan `apps/web/src/**/*.tsx` so dead `SigClient` wrappers and ungrounded buttons fail `sig analyze` mechanically, and delete `main.rs:263, 396` disabled-route decoys.
3. **Hyphae Pass 3 — Curated `TranscriptPack` Artifacts (`sig session pack | adopt`) & Repo-Ratified `.sig/{programs,lib}/*.ts`**:
   - Add first-class `TranscriptPack` (`TurnCapsule` slice bundles) + `sig session {pack, adopt}` + inline `#channel > topic` transcript cards (`[WS-XRAY-030]`), and add relative `.sig/lib/*.ts` bundling + `RatifyRepoProgram` Git-digest pinning!
4. **Hyphae Pass 4 — Real `ChoiceTape` Fold Bijection (`sig-sim`), `sig login` Loopback Handoff, `packages/sdk-python`, Container/`deploy` Polish, & `sig worker` Hardware Guards!**
