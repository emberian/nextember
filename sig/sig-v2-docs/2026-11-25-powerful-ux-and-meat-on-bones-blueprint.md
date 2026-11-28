# Powerful Developer UX & "Meat on the Bones" Engineering Blueprint for `sig-v2`

> **Date:** 2026-11-25  
> **Scope:** Primary HCI/SE/Practitioner UX Research (`~/swarm/research.py` over `Scry` HN/Reddit/OpenAlex + `Kagi` + `~/paperbin/` `.pdf`/`.txt` Archival) × Cold-Eyed Read-Only Audit of `/Users/ember/sig/sig-v2` (`apps/web/src/**`, `crates/sig-programs/**`, `crates/sig-vcs/**`, `crates/sig-proto/**`, `crates/sigd/**`)  
> **Design Mandate:** Replace every "200-line Minimum Viable Checkbox" in `sig-v2` with high-throughput, defect-intolerant direct-manipulation instruments grounded in Google Critique, Gerrit, Reviewable, Jujutsu (`jj`), Sublime Merge, IntelliJ, Mergiraf, Symbolics Genera, Glamorous Toolkit, Zulip, Linear, Conductor, and Superset — extending canonical owners in place with zero `*V2` parallel twins.

---

## Executive Reality Check: The "Minimum Viable Checkbox" Trap

`sig-v2` has an extraordinary kernel foundation: content-addressed `WireFact` epistemic ranks (`Observed` / `Decided` / `Attested`), Ed25519-signed `MergeReceipt`s, comment-stripped `Debiased-2` security diffs, `imara-diff` + `tree-sitter` semi-structured module merges (`crates/sig-vcs/src/conflict_algebra/keyed.rs`), 6-stage edit-surviving `CodeAnchor`s (`crates/sig-vcs/src/anchor.rs`), a newly landed 22px virtualized diff workbench (`VirtualizedDiffViewer.tsx` + `DiffFileRail.tsx`), QuickJS-sandboxed `ViewSpec` projections (`crates/sig-programs/src/view_spec.rs`), and `TypeSwarm` budget-bounded workflows.

Yet when we trace what a seasoned engineer actually encounters across `apps/web/src/components/*.tsx`, a clear pattern emerges: **many flagship capabilities stop at a 200-line "feature exists" checkbox rather than carrying the workflow through the last 80% of daily engineering friction.** In three places, that thinness creates active data-loss or security/review footguns:

1. **`MergeConflictResolver.tsx` (`254L`) is a silent regression cannon:** Although `crates/sig-vcs/src/conflict_algebra.rs:85-163` and `keyed.rs:201-266` compute clean 3-way merges for non-overlapping regions, `plan()` (`conflict_algebra.rs:226-234`) **discards the partially merged buffer whenever `>= 1` hunk conflicts**, and `ConflictHunkWire` (`entities.rs:818-822`) omits `base_lines`. `MergeConflictResolver.tsx:48-52` fetches raw unmerged `ours` (`target`) and `theirs` (`change`) blobs, truncates display at `.slice(0, 6)` hunks with no expand toggle (`L193`), offers only **whole-file** buttons (`Keep target`, `Keep This Change`, `Edit by Hand`), and prefills its 12-row `<textarea>` with `change ?? target ?? ''`. **If `main` landed five non-conflicting bugfixes at lines 10–80 while a candidate conflicted at line 400, clicking `Keep This Change` or `Edit by Hand` silently reverts all five fixes on `main`.**
2. **`MergeTrainSurface.tsx` (`425L`) hides the diff and receipt table when trouble strikes — and lacks patchset evolution:** Unapproved entries render `<VerificationReceiptCard>` (`L391`). The instant an entry receives an approval (`verifying && approver_human_id`) or enters `conflict`, `interaction_failed`, `rejected`, or `landed`, `MergeTrainSurface.tsx:238-249, 398` demotes it to `<TrainEntryCard>` (`L17-155`) — **stripping both the candidate diff and the host-measured `Observed` facts table**. Furthermore, `MergeReceipt` (`entities.rs:678-705`) has zero patchset revision chain (`r1 -> r2 -> rN`), zero inter-patchset diff-of-diffs (*"what changed since my last review"*), zero per-file `Reviewed` checkboxes in `DiffFileRail.tsx`, and zero inline rendering of existing `CodeAnchor` threads inside `VirtualizedDiffViewer.tsx`.
3. **`AccountSecurityCard.tsx` (`L438-485`) asks humans to blind-sign raw 64-hex digests and shuttle bearer tokens by hand:** Discharging a passkey caveat requires navigating to `System Lab -> Settings -> Your Sign-in & Keys`, pasting a raw `Caveat id` and raw `64-hex Action digest` with **zero server-verified human-readable preimage** of what repo/branch/verb/spend that hash authorizes, signing via WebAuthn, and copy-pasting a raw `discharge_token` out of a `<textarea>` back to whoever asked.

### Master Audit Matrix: Every "Sparse Checkbox" Surface in `sig-v2`

| Surface / File | Lines | What Works Today | Cold-Eyed "Sparse Checkbox" Reality (Exact Citations) | Severity |
| :--- | ---: | :--- | :--- | :--- |
| **`MergeConflictResolver.tsx`** + `MergeConflictModels.ts` | 298 | In-memory ODB conflict tree, marker check | Drops `base_oid` ancestor; whole-file `target`/`change`/`edited` clobbers non-conflicting `main` edits (`L48-52`); hard `.slice(0, 6)` hunk cliff (`L193-211`); mints orphan `entry_id` (`L92`); zero pre-queue compile check. | **P0 Footgun** |
| **`MergeTrainSurface.tsx`** + `VerificationReceiptCard.tsx` + `VirtualizedDiffViewer.tsx` + `DiffFileRail.tsx` | 2,292 | Ed25519 verify, virtualized `Unified\|Split` + `Logic-Only` + `Expand 20L` | Zero patchset revisions (`r1..rN`) or rebase-clean interdiff; `TrainEntryCard` (`L48-154`) hides diff & facts table on `conflict`/`interaction_failed`; `DiffFileRail.tsx` lacks blob-pinned `Reviewed` checkboxes & topological file order; `DiffAnchorRequest` (`VirtualizedDiffViewer.tsx:27`) lacks `lineEnd` range, inline thread rendering, `suggestion` blocks, & batch draft publish. | **P0 Review** |
| **`AccountSecurityCard.tsx`** | 518 | Passkey enroll, recovery codes, SSH keys | Blind-signing raw `caveatId` + `64-hex actionDigest` with zero action preimage (`L438-472`); manual copy-paste `discharge_token` (`L473-485`); zero active session / CLI / agent token revocation table. | **P0 Security** |
| **`PlanAndSpikeCard.tsx`** + `SpikeCompareModels.ts` + `scout-fanout-arbiter.ts` | 936 | `<200L` budget badge, `@oracle` critique, `sig pair` copy | **Cannot launch parallel spikes from the plan** (`L262-268` tells user to dispatch elsewhere); `@oracle` `suggested_edits` is a static `<pre>` (`L235`); picker capped at `.slice(0, 8)` runs (`L57`); zero multi-spike code diff; `scout-fanout-arbiter.ts` hardcoded to 2 builders (`A\|B`, `L1205`); loser worktrees left unarchived. | **P1 Loop** |
| **`ContextInspector.tsx`** + `MoldableViewRenderer.tsx` + `MoldableProjection.tsx` + `InlineWorkspaceView.tsx` | 1,615 | QuickJS `50ms/16MiB` sandbox, 6 `ViewSpec`s, row action confirm | `ContextInspector` (`230L`) **only inspects `Run`s** (`L90-104`); `MoldableViewRenderer` exiled to `ProgramsStudioCard.tsx:910`; `evalView` never passes `{ subjectKind, subjectId }`; `renderDagProjection` (`L157-201`) alternates `idx % 2` with disconnected `x1=210..x2=310` lines; `InlineWorkspaceView.tsx:68` drops `rowAction`; all 3 stdlib views are global tables. | **P1 Cockpit** |
| **`InboxSurface.tsx`** + `InboxCoordinationCards.tsx` | 819 | `AskHuman` `1/2/3` keys, observer tattles | **No Critique "Attention Set"** ("whose turn?"); `approvalReceipts()` (`L111`) renders full `VerificationReceiptCard` for **already `landed` merges forever** + self-authored merges; zero `e` archive / `h` snooze triage. | **P1 Triage** |
| **`SwimlaneLoomSurface.tsx`** + `MultiModelCampaignCard.tsx` + `builder-reviewer-loop.ts` | 2,401 | 120fps canvas + ARIA treegrid, `until-found` tool traces | **Zero Stop / Cancel Run button** (`SwimlaneLoomSurface.tsx:870-896`) or Campaign cancel; zero `Propose for Merge` button on succeeded runs; `AGENT_PRESETS` (`L21-52`) omits Google/Gemini; `budget_exceeded` locks campaign with no `Top Up & Resume` (`L410-415`); no inter-round diff (`r1..r2`). | **P1 Fleet** |
| **`TurnTimeTravelPanel.tsx`** + `MultiverseWitnessCard.tsx` + `proving-reviewer.ts` | 2,968 | BLAKE3 capsule check, 6-cell witness matrix, blinded A/B | `TurnTimeTravelPanel` counts `added`/`mutated`/`compacted` blocks (`L684-702`) without rendering them; cannot prune poisoned blocks on fork; ephemeral `lastForkSummary` vanishes on reload (`L81`); `MultiverseWitnessCard` hides `output_excerpt` (`stdout/stderr`) on failures (`L1134-1260`); `proving-reviewer` discards synthesized probe instead of 1-click commit to candidate. | **P1 Debug** |
| **`WorkGraphSurface.tsx`** + `TerritoryCodeMap.tsx` | 1,497 | 4-hop provenance pills, live overlap warnings, footprint tiles | Zero `blocks`/`blocked_by` DAG edges (`L985` is a flat 3-col list); tasks **cannot be edited after creation** (`TaskCard` `L49-497`); no Linear `p`/`s`/`a`/`x` hotkeys; `TerritoryCodeMap` contested tiles only jump to `L1` with no Lane A vs B diff or park action. | **P2 Graph** |
| **`ThreadsSpecsSurface.tsx`** + `ThreadTopicList.tsx` + `SpecDocumentPane.tsx` + `RichMentionText.tsx` + `GateCalibratorCard.tsx` | 1,212 | Server narrow query, `@seq` cut scrubber, peer plan ratify | Single-column stack instead of Zulip 2-pane unread stream/topic rail; duplicate `<textarea>` doc editors (`PlanAndSpikeCard` + `SpecDocumentPane`); `RichMentionText.tsx` (`23L`) strips all Markdown formatting; `DocMergeConflictBanner` dumps raw `<<<<<<<` markers; `GateCalibratorCard` (`L27-40`) uses a 1-file string toy unwired from `MergeTrainSurface`. | **P2 Loom** |

---

## Part I: Primary Literature & Practitioner Synthesis — What Succeeds vs. Fails in the Wild

Using `~/swarm/research.py`, we mined practitioner postmortems across Hacker News (`hackernews.items`), Reddit (`reddit.posts`), Kagi search, and peer-reviewed SE/HCI literature (`openalex.works` + full texts in `~/paperbin/`, archiving three new open-access papers: `2024-girba-moldable-development-patterns-2409.18811`, `2026-breaking-the-alphabet-file-ordering-code-review-2609.04207`, and `2021-brito-hora-valente-raid-refactoring-aware-code-reviews-2103.11453`). Four battle-tested laws govern these experiences.

### 1. Code Review & Attention Systems (Critique, Gerrit, Reviewable, Phabricator)
- **The "Attention Set" (`Whose Turn Is It?`) Is Non-Negotiable:** Sadowski et al.'s study of 9M Google reviews (*Modern Code Review: A Case Study at Google*, ICSE-SEIP '18) documents `<4h` median review turnaround (`<1h` on small CLs). Practitioners credit Critique/Gerrit's explicit **Attention Set** (`abseil.io` SWE Book Ch. 19; `@aseipp` `hn:39484544`): every change explicitly tracks *which human(s) it is currently blocked on*. Publishing draft comments in one atomic batch flips the turn from reviewer to author; uploading a new patchset flips it back. Without an Attention Set, `InboxSurface` degenerates into a static pile where authors stare at their own unapprovable PRs alongside dead landed merges.
- **Rebase-Clean Inter-Patchset Diffs ("What Changed Since My Last Review?"):** `@mtlynch` (`hn:49447594`), `@nh2` (`hn:49446235`), and `@cabyambo` (`hn:49453614`) pinpoint GitHub's worst failure mode: when an author rebases a 350-LOC PR and changes 12 lines to address feedback, re-reviewing `main..HEAD` wastes 95% of reviewer effort, while raw `C1..C2` floods the diff with upstream `main` commits. Critique, Gerrit, and Reviewable compute a **virtual-rebased interdiff** (`merge_tree(prev_base, next_base, prev_cand) .. next_cand`) so pure upstream rebase churn vanishes (`0` lines!) and unchanged `blob_oid`s retain their per-file **`[✓] Reviewed`** checkmarks.
- **Alphabetical File Order Actively Causes Missed Bugs (ICSE '26):** Rahman, Codabux & Roy (*Breaking the Alphabet: Rethinking File Ordering in Code Review*, ICSE '26, $N = 1,355$ developers across 182 OSS projects) found **only 10.2% of reviewers consider alphabetical file ordering optimal**; **57.6%** report it fragments reasoning and induces fatigue, **63.9%** worry it causes missed bugs (corroborating Fregnan et al.'s controlled experiment where defects in the last file were **64% less likely to be caught** than in the first), and **66%** request dependency-aware ordering (core types/interfaces -> callers -> paired unit tests -> configs/docs).
- **Analyzer Signal Calibration (Tricorder in Critique):** Sadowski et al. (ICSE '18, §7.2) show static analyzers survive in code review only when reviewers have inline **`[Please Fix]`** (converts signal into blocking author comment) and **`[Not Useful]`** (logs false-positive telemetry; analyzers with high dismissal rates get tuned or disabled).

### 2. 3-Way Merge & Semistructured Conflict Resolution (`jj`, Sublime Merge, IntelliJ, Mergiraf)
- **Why 2-Pane Conflict UIs Cause Regressions (`diff3` Law):** Showing only `Ours` and `Theirs` hides `Base` (`hn:31075608`, `hn:47484272`), making it impossible to distinguish *"Ours added line X"* from *"Theirs deleted line X"*. Sublime Merge (`hn:40862144`) and IntelliJ (`hn:46879559`) succeed via a **3-column `Ours | Merged Result | Theirs` view** with toggleable `Base` ancestor lines, automatic application of all non-conflicting hunks ("Magic Wand"), and per-hunk / per-line arrows (`Take Left`, `Take Right`, `Take Both`).
- **Known Landmines to Guard Against:**
  1. *IntelliJ Duplicate-Line Pitfall (`hn:31105227`):* Clicking `Accept Both` when both sides edited different tokens on the *same* line duplicates the line; intra-line token diffing + a 1-click pre-commit compiler check catches this immediately.
  2. *Structured AST False Negatives (`MergirafSemi`, Lopes et al. `arXiv:2608.11345` & `weave` `hn:47242664`):* Full GumTree AST node merging increases silent semantic false negatives compared to **semistructured declaration-level merging** (matching functions/structs/imports via CST and using `diff3` inside bodies — exactly what `sig-vcs/src/conflict_algebra/keyed.rs` does!). Per `@csomar` (`hn:48524748`), auto-merged structural hunks should be surfaced in a collapsible `"🪄 N hunks auto-merged"` audit strip rather than hidden invisibly.
  3. *First-Class Conflict Trees & `Change-Id` (`Jujutsu jj`, `hn:49529831`, `hn:47484151`, `hn:49448541`):* Conflicts should never block committing or rebasing a stack, and every logical change needs a persistent ID across rewrites (`MergeReceipt.entry_id` across `revision = 1..N`).

### 3. Moldable Development & Presentation Types (Symbolics Genera, Glamorous Toolkit, Wildcard)
- **Views Belong on Objects, Never in an Admin Tab:** Chiş, Nierstrasz, Syrel & Gîrba (*The Moldable Inspector*, Onward! '15) and Nierstrasz & Gîrba (*Moldable Development Patterns*, EuroPLoP '24) show that Glamorous Toolkit's 3,600+ custom views (averaging **9.2–12 LOC** each) are used constantly because **selecting any live domain object automatically populates inspector tabs for every view matching that object's type and activation predicate**, navigated via a **Miller-column Object Pager** (preserving multi-hop exploration history `Object A -> Object B -> Object C` without losing context).
- **Presentation Types (Symbolics Genera / CLIM) & Bidirectional Lenses (*Wildcard*):** Every entity identifier rendered anywhere (`@run`, `mrg_*`, `tsk_*`, `sha`, `path:line`) must remain a live handle to its domain object (hover preview, click to inspect in next Miller pane, context menu of valid verbs), and transcluded views (`InlineWorkspaceView`) must keep their *Wildcard* (Litt et al. '20) local sort/filter formulas and confirmed row actions intact.

### 4. Multi-Agent Cockpits, Planning & Topic Looms (Zulip, Linear, Conductor, Superset, Horvitz '99)
- **Attention Push, Lifecycle Brakes & Play-Testing:** Heavy parallel-worktree users (`Superset` YC P26 `hn:48236770`, `Conductor.build`, `Aq` `hn:50452257`, Boris Cherny `r/ClaudeAI`, `@priyadarshy` `hn:48393055`) converge on four pain points once `>= 3` agents run concurrently:
  1. Cycling tabs to poll agents destroys flow — attention queues must push blocked/finished work to the human;
  2. Every autonomous run/campaign needs an instant **`Stop / Park`** brake and **`Top Up Budget & Resume`** recovery (Horvitz CHI '99 Principle 6 & 9);
  3. Plan Mode -> Cross-Family Critique -> 2–3 Parallel Worktree Spikes requires **1-click launch from the plan**, **side-by-side code + live preview play-testing**, and **automatic archival of losing spike worktrees**;
  4. Zulip's 2-pane `Streams -> Topics` unread rail (`n`/`c`/`r`/`S`/`t`) + Linear's optimistic single-key mutations (`e`/`h`/`p`/`s`/`a`/`x`, plus `↑`/`↓` and `Ctrl+N`/`Ctrl+P` alongside `j`/`k` per `hn:48439494`) set the bar for zero-lag keyboard speed.

---

## Part II: Ranked Top-10 "Meat on the Bones" Upgrades — Exact File-Level Designs for `sig-v2`

Every design below modifies **existing canonical files in place** (zero `*V2` wrappers, zero dead shims).

---

### Rank #1 (P0 — Data-Loss Fix + Flagship UX): Non-Clobbering 3-Way Hunk & Line Conflict Studio (`Ours | Merged | Theirs` + `Base` Ancestor + Pre-Queue Sandbox Check)

- **Why It's #1:** Fixes the silent data-loss bug in `MergeConflictResolver.tsx:48-52` (where `Keep This Change` / `Edit by Hand` overwrites non-conflicting `main` commits) and replaces the 6-hunk whole-file stub with a Sublime Merge / IntelliJ-caliber 3-way hunk & line studio.
- **Canonical Files Modified:**
  - `crates/sig-proto/src/entities.rs` (`ConflictHunkWire`, `FileConflictWire`, `MergeTemplateChunk`)
  - `crates/sig-vcs/src/conflict_algebra.rs` & `crates/sig-vcs/src/conflict_algebra/keyed.rs`
  - `apps/web/src/components/MergeConflictModels.ts` & `MergeConflictResolver.tsx`
  - `apps/web/src/components/DocMergeConflictBanner.tsx` (reuses the per-hunk segment reducer for Living Spec conflicts)
- **Exact Rust Wire & `sig-vcs` Changes (`entities.rs:817-833`, `conflict_algebra.rs:85-163`):**
  Extend `ConflictHunkWire` and `FileConflictWire` with `#[serde(default)]` fields so `merge_text()` and `keyed::merge()` preserve every non-conflicting region instead of discarding `out`:
  ```rust
  #[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
  #[serde(rename_all = "snake_case")]
  pub enum ConflictRegionKind {
      #[default]
      OverlappingConflict,
      AutoMergedOurs,
      AutoMergedTheirs,
      AutoMergedKeyedAst,
  }

  #[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
  pub struct ConflictHunkWire {
      #[serde(default)] pub hunk_index: u32,
      #[serde(default)] pub kind: ConflictRegionKind,
      pub base_start: u32,
      #[serde(default)] pub base_lines: Vec<String>,
      #[serde(default)] pub ours_start: u32,
      pub ours_lines: Vec<String>,
      #[serde(default)] pub theirs_start: u32,
      pub theirs_lines: Vec<String>,
      #[serde(default, skip_serializing_if = "Option::is_none")]
      pub enclosing_symbol: Option<String>,
  }

  #[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
  #[serde(tag = "kind", rename_all = "snake_case")]
  pub enum MergeTemplateChunk {
      Clean { text: String },
      Hunk { hunk_index: u32 },
  }

  // Added to FileConflictWire:
  #[serde(default)] pub template_chunks: Vec<MergeTemplateChunk>,
  #[serde(default, skip_serializing_if = "Option::is_none")] pub prefer_ours_merged: Option<String>,
  #[serde(default, skip_serializing_if = "Option::is_none")] pub prefer_theirs_merged: Option<String>,
  ```
- **Exact SolidJS & Keyboard UX (`MergeConflictModels.ts`, `MergeConflictResolver.tsx`):**
  1. **Per-Hunk Choice Algebra:** Replace file-only `ConflictChoice` with `HunkChoice = { kind: 'ours' | 'theirs' | 'both_ours_first' | 'both_theirs_first' | 'base' } | { kind: 'custom'; text: string }`. Reconstruct each resolved file strictly from `conflict.template_chunks` so non-conflicting `ours` and `theirs` edits are **100% preserved**. File-level quick buttons use `prefer_ours_merged` / `prefer_theirs_merged` (*"Prefer Target / Prefer Change on Remaining Conflicts — Keep Auto-Merged"*).
  2. **3-Pane Hunk Grid + Ancestor Strip + Zero Hunk Truncation:** Remove `.slice(0, 6)` (`L193`). Render a sticky header: **`2 / 5 conflicts settled in src/auth.rs · [ [c Prev ] [ ]c Next ] · [🪄 4 non-overlapping hunks auto-merged ▾]`**. Each conflict hunk renders `Target (ours)` | `Merged Hunk (editable)` | `Candidate (theirs)` with `tokenizeLine` syntax colors, intra-line word-diff spans against `base_lines`, a toggleable `||||||| Base (ancestor)` strip, and single-key hunk shortcuts (`1` Target, `2` Change, `3` Both Target->Change, `4` Both Change->Target, `e` inline hunk edit, `]c`/`[c` jump).
  3. **In-Place Entry Revision + Pre-Queue Check:** Add **`[⚡ Run Repo Check on Merged Tree]`** before saving, and update `props.receipt.entry_id` to `revision + 1` (Rank #2) instead of minting an orphan `mrg_*` ID.

---

### Rank #2 (P0 — Core Review Power): Patchset Revision Chains (`r1 → r2 → rN`), Rebase-Clean Interdiff ("Since My Last Review"), Blob-Pinned `Reviewed` Checkboxes & Cognitive File Ordering

- **Why It's #2:** Gives `sig-v2` the Critique / Gerrit / Reviewable workflow engineers miss most, builds directly onto the new `VirtualizedDiffViewer.tsx` + `DiffFileRail.tsx` without duplicating it, and fixes `MergeTrainSurface.tsx` hiding diffs/receipts on `conflict`/`interaction_failed`.
- **Canonical Files Modified:**
  - `crates/sig-proto/src/entities.rs` (`MergeReceipt`, `MergePatchsetRevision`)
  - `crates/sig-proto/src/commands.rs` & `crates/sig-store/src/decider.rs` (`EnqueueMerge` / `ReviseMergeCandidate` + `MarkFilesReviewed`)
  - `crates/sigd/src/repo_api.rs` (`GET /v1/w/{ws}/repos/{repo}/interdiff`)
  - `apps/web/src/components/MergeTrainSurface.tsx` & `VerificationReceiptCard.tsx`
  - `apps/web/src/components/diff/DiffFileRail.tsx` & `VirtualizedDiffViewer.tsx`
  - `apps/web/src/components/ReposPreviewsSurface.tsx` (arbitrary `Rev A .. Rev B` diff selector)
- **Exact Rust Kernel & Interdiff Design:**
  1. **Patchset History on `MergeReceipt` (`entities.rs:678`):** Add `#[serde(default = "default_rev_one")] pub revision: u32` and `#[serde(default)] pub revisions: Vec<MergePatchsetRevision>` (`{ rev: u32, base_oid: String, candidate_oid: String, created_at_ms: i64, author_id: String, note: Option<String> }`). Re-submitting for the same `(repo_id, entry_id)` (or active open merge for `(repo_id, run_id | task_id)`) appends `r{N+1}`, resets stale approval (`approver_human_id = None`), and preserves dissents/anchors/witnesses!
  2. **Virtual-Rebase Interdiff (`repo_api.rs`):** Add `GET /v1/w/{ws}/repos/{repo}/interdiff?prev_base=...&prev_cand=...&next_base=...&next_cand=...`:
     - When `prev_base == next_base`, return `diff_commits(prev_cand, next_cand)`.
     - When `prev_base != next_base` (rebased onto newer `main`), compute `virtual_prev = merge_trees_3way(&host, Some(&prev_base), &next_base, &prev_cand)` in-memory in `BareHost` and diff `virtual_prev` against `next_cand` (flagging any conflicted rebase paths explicitly). **Pure upstream `main` edits vanish (`0` diff lines)!**
- **Exact SolidJS Extensions (`MergeTrainSurface.tsx`, `DiffFileRail.tsx`, `VirtualizedDiffViewer.tsx`):**
  1. **Delete `TrainEntryCard` Split (`MergeTrainSurface.tsx:17-155, 398`):** Render `<VerificationReceiptCard>` for all merge states (`defaultCollapsed={entry.state === 'landed'}`), keeping `MergeConflictResolver` and `rebase-in-worktree` mounted inside `VerificationReceiptCard` so conflicted and `interaction_failed` entries never lose their diff or `Observed` receipt table!
  2. **Patchset Selector Bar:** Above `VirtualizedDiffViewer` on merge cards with `revision >= 2`, render **`[⚡ Since My Last Review (r1 → r3 · 2 files, +14/-3)]`** (default when viewer previously reviewed/commented on `r1`) | `[Full Change (base .. r3)]` | custom `From [base|r1|r2] -> To [r1|r2|r3]`.
  3. **Blob-Pinned `[✓] Reviewed` Checkboxes in `DiffFileRail.tsx:51-65`:** Add a checkbox per file row keyed to `(ws_id, principal_id, entry_id, path, candidate_blob_oid)` + header progress `6/8 reviewed` + `v` hotkey (*mark active file reviewed, fold it, jump to next unreviewed file*). Unchanged `candidate_blob_oid`s stay checked automatically across `r1 -> r2 -> r3`!
  4. **Cognitive File Ordering Toggle in `VirtualizedDiffViewer.tsx:117, 420` (`Breaking the Alphabet`):** Add sort pills **`Order: [Logical Flow] [Risk First] [A–Z]`**, where `Logical Flow` orders types/traits/schemas -> core module implementations (immediately followed by their paired `*_test.*` / `*.spec.*` file!) -> callers -> configs/docs.
  5. **Arbitrary `Rev A .. Rev B` Diff in `ReposPreviewsSurface.tsx`:** Replace the Run-only `<select>` (`ReposPreviewsSurface.tsx:973`) with `Base Rev` (`main`, branches, tags, run bases, patchsets) ↔ `Target Rev` (`HEAD`, run heads, merge candidates, arbitrary OID).

---

### Rank #3 (P0 — Collaborative Precision): Multi-Line Diff Thread Anchors, Inline `CodeAnchor` Rendering, 1-Click `suggestion` Patches, Batch Review Publish & Dissenter Sign-Off

- **Canonical Files Modified:**
  - `apps/web/src/components/diff/VirtualizedDiffViewer.tsx` & `runtime/diff-model.ts`
  - `apps/web/src/components/VerificationReceiptCard.tsx`
  - `apps/web/src/components/InlineThreadObjects.tsx`
  - `apps/web/src/components/DissentControls.tsx` & `crates/sig-store/src/decider.rs`
- **Exact File-Level Design:**
  1. **Multi-Line Range Selection & Inline Thread Rows in `VirtualizedDiffViewer.tsx`:**
     - Extend `DiffAnchorRequest` (`VirtualizedDiffViewer.tsx:27-33`) with `lineEnd: number` and `suggestedReplacement?: string`. Support `Shift+Click` and `Shift+j`/`Shift+k` (`Shift+↓`/`↑`) to select `lineStart..lineEnd`, and `c` hotkey to open an inline comment/suggestion box right at the selected span.
     - Feed projected `CodeAnchor`s (`Exact | Shifted | Edited | Symbol | Fuzzy | Orphaned` from `crates/sig-vcs/src/anchor.rs`) into `flattenDiff` (`runtime/diff-model.ts`) as expandable virtualized thread rows rendered directly beneath `current_line_end`, with `[ ]u / [u ]` *Next/Prev Unresolved Comment*, `[Reply]`, and `[✓ Resolve]`.
  2. **1-Click `suggestion` Blocks & Atomic Draft-Review Batching:**
     - Add **`[+ Suggest Edit]`** in the diff comment composer (prefills fenced `suggestion` with selected lines). On the review card, give the author / attached builder run **`[Apply Suggestion -> r{N+1}]`** (`BareHost::patch_candidate`).
     - Let reviewers stage multiple line comments as `Draft` (`localStorage` + draft state) and click **`[Publish Review (N comments) & Flip Turn to Author]`** in one shot (Critique batch turn).
  3. **Inline Hunk Excerpts on `InlineCommitDiffReviewCard` (`InlineThreadObjects.tsx:326-469`):** Render the first 12 syntax-highlighted diff lines inline in the thread stream instead of filename pills alone.
  4. **Tricorder Calibration & Dissenter Sign-Off (`VerificationReceiptCard.tsx:276-303`, `DissentControls.tsx:131-138`):** Add `[📌 Turn into Blocking Comment]` and `[🔇 Not Useful]` on `Debiased-2` / `ErosionAudit` alerts. In `decider.rs`, require `actor.principal_id == dissent.dissenter_id` (or explicit Owner override) to clear a blocking dissent; non-dissenters mark it `addressed_awaiting_dissenter`, placing the dissenter in the Attention Set.

---

### Rank #4 (P1 — Attention & Security): Critique "Attention Set" + Linear-Speed Keyboard Inbox + Preimage-Verified Passkey Sign-Off & Session Inventory

- **Canonical Files Modified:**
  - `apps/web/src/components/InboxSurface.tsx` & `BriefingDigestModels.ts`
  - `apps/web/src/components/AccountSecurityCard.tsx`
  - `crates/sigd/src/identity_api/` & `crates/sig-proto/src/entities.rs`
- **Exact File-Level Design:**
  1. **Attention Set Partitioning & `<50ms` Linear Triage (`InboxSurface.tsx:108-143`):**
     - **Remove `m.state === 'landed'` from `approvalReceipts()` (`L111`) immediately!**
     - Compute `attentionSet(entity)`: peer reviewers when `queued/verifying && !approver_human_id` (excluding `requester_human_id`); `requester_human_id` when `conflict | interaction_failed | hasOpenBlockingDissentOrAnchor`; `approver_human_id` when `ready_to_land`; target principal on `AskHuman` / `OpenTattle` / `PendingCaveatSignOff`.
     - Split `InboxSurface` into **`🔥 Your Turn (N)`** (compact 1-line triage rows expandable via `Enter`, with `j/k`/`↓/↑`/`Ctrl+N/P`, `a` approve, `1/2/3` answer ask, `s` steer, `e` archive/done, `h` snooze until next commit or +2h), **`⏳ Waiting on Peers / Agents (M)`**, and collapsed **`✓ Shipped & Handled`**.
  2. **Preimage-Verified Passkey Sign-Off (`AccountSecurityCard.tsx:438-485`):**
     - Add `/v1/w/{ws}/security/sign-off-requests` storing pending caveat requests alongside their canonical structured preimage (`verb`, `repo_id`, `target_branch`, `candidate_oid`, `max_spend_nd`, `requester_id`), verifying `blake3(canonical_preimage) == action_digest` on `POST`.
     - Render pending sign-offs **directly in `InboxSurface` (`Your Turn`) and on the requesting Run/Merge card** showing the verified human-readable action summary + **`[🔐 Sign Off with Passkey]`** — discharging the caveat server-side with **zero hex or bearer-token copy-pasting**!
     - Add an **Active Browser, CLI & Agent Token Sessions** table in `AccountSecurityCard.tsx` with last-used metadata and 1-click **`[Revoke]`**.

---

### Rank #5 (P1 — Plan-to-Code Multiplier): Unified Spec/Plan Studio + 1-Click 2–4 Parallel Spikes (`PlanAndSpikeCard` + N-Way `scout-fanout-arbiter.ts`) + Loser Archival

- **Canonical Files Modified:**
  - `apps/web/src/components/PlanAndSpikeCard.tsx` & `SpikeCompareModels.ts`
  - `apps/web/src/components/ThreadsSpecsSurface.tsx` & `SpecDocumentPane.tsx`
  - `crates/sig-programs/programs/scout-fanout-arbiter.ts`
- **Exact File-Level Design:**
  1. **Eliminate Competing Doc Editors (`ThreadsSpecsSurface.tsx:29-31`):** Unify `PlanAndSpikeCard` and `SpecDocumentPane` so one canonical spec/plan editor governs `activeDoc()`, ratification, `@oracle` critique, and spike fanout.
  2. **Interactive `@oracle` Critique (`PlanAndSpikeCard.tsx:210-240`):** Make `existing_symbols_to_reuse` clickable `jumpToCodeLocation` chips and add **`[⇄ Diff & Apply Suggested Edits]`** on `c().suggested_edits`.
  3. **1-Click Parallel Spike Dispatch (`scout-fanout-arbiter.ts:1193-1565` & `PlanAndSpikeCard.tsx`):**
     - Generalize `ScoutFanoutInput` from `{ builderA, builderB }` to `builders: AgentSpec[]` (`2..=4` seats across Claude, Codex, Gemini/AGY, GLM) with `autoEnqueue?: boolean` (`false` for interactive tournament mode).
     - Add a **Parallel Spike Seat Bar** right inside `PlanAndSpikeCard`: pick 2–4 cross-family models + per-seat USD cap -> click **`[⚡ Launch N Parallel Spikes in Worktrees]`** -> auto-links runs to `activeThread()` and streams live check/LOC/erosion metrics into Tab 2 (`Spike Compare`).
  4. **Inline Multi-Spike Diff & Clean Loser Archival (`PlanAndSpikeCard.tsx:272-325`):** Remove `.slice(0, 8)` on `pickableRuns()` (`L57`), add an expandable **File-by-File Spike A vs. Spike B vs. Spike C Code-Only Diff + Dual Preview** drawer below the matrix, and when `Queue Selected Winner` (`L137`) succeeds, mark non-winning linked spikes `Canceled` (`superseded`) and release their scope claims.

---

### Rank #6 (P1 — True Moldable Cockpit): Polymorphic Miller-Column `ContextInspector`, Real Topological `DAG`, `EntityCell` Presentation Types & Inline Row Actions

- **Canonical Files Modified:**
  - `crates/sig-programs/src/view_spec.rs` (add `Task`, `Thread`, `Doc`, `Conflict` to `ViewActivationTag`)
  - `crates/sig-programs/views/*.ts` (add `input.subjectId` filtering + `causal-provenance-dag.ts` & `turn-burn-sparklines.ts`)
  - `apps/web/src/components/ContextInspector.tsx`
  - `apps/web/src/components/MoldableProjection.tsx`, `MoldableViewRenderer.tsx` & `InlineWorkspaceView.tsx`
  - `apps/web/src/runtime/entity-cells.ts`
- **Exact File-Level Design:**
  1. **Polymorphic Miller-Column Object Pager (`ContextInspector.tsx:22, 88-229`):**
     - Replace `const run = createMemo(() => hq.selectedRun())` with `hq.inspectedFocalStack(): Array<{ kind: 'run' | 'merge' | 'task' | 'thread' | 'doc' | 'repo' | 'file'; id: string }>`.
     - Clicking any card/row focuses it in `ContextInspector`; clicking any linked entity inside the inspector pushes onto the Miller breadcrumb bar (`Task ENG-12 ▸ Run r_81 ▸ Merge mrg_9a`, with `← Back` and `2-Pane Split` expand).
     - Automatically render tabs for `[Overview]` + **every installed `WorkspaceView` whose `when` matches `focal.kind`**, calling `hq.client.evalView({ slug, context_tag: focal.kind, input: { subjectKind: focal.kind, subjectId: focal.id } })` (using `views_api.rs:687`'s existing `req.input`!) + a collapsible bottom **Contextual Playground** (`view(mirrors, input)` live `.ts` editor).
  2. **Topological Layered `DAG` Renderer (`MoldableProjection.tsx:134-216`):** Replace the broken `idx % 2` layout and hardcoded `x1="210"..x2="310"` lines with Kahn topological rank assignment (`col = depth`, `row = lane`), SVG `<marker id="sig-dag-arrow">`, cubic Bézier `<path>` edges anchored to exact node box ports, rendered `edge.label` pills, status-colored borders, and click-to-inspect on every node!
  3. **Presentation Types & Inline Row Actions:** Render `@run`, `mrg_*`, `tsk_*`, OIDs, and `path:line` inside `MoldableProjection.tsx` (`Table`, `KeyValue`, `CodeSpan` with `tokenizeLine` + click-to-jump) as interactive `<EntityCell>` pills, and pass `rowAction` + confirmation bar into `InlineWorkspaceView.tsx:68` so thread-embedded views retain full Wildcard actions!

---

### Rank #7 (P1 — Fleet Lifecycle & Recovery): `Stop / Park Run`, `Propose for Merge`, Campaign `Top Up & Resume`, Google Presets & Inter-Round Diffs

- **Canonical Files Modified:**
  - `apps/web/src/components/SwimlaneLoomSurface.tsx`
  - `apps/web/src/components/MultiModelCampaignCard.tsx`
  - `crates/sig-programs/programs/builder-reviewer-loop.ts`
- **Exact File-Level Design:**
  1. **`SwimlaneLoomSurface.tsx:870-896`:** Add **`[⏹ Stop Run]`** on active runs (wired to `stop_run` / `stop_own_run` in `governance_and_tattler_api.rs:124`, releasing scope claims cleanly), **`[⎇ Propose for Merge]`** on `succeeded` runs with `head_oid != base_oid`, and turn filter chips (`All | Edits | Failed Checks | Steers`) above the turn list (`L1001`).
  2. **`MultiModelCampaignCard.tsx` & `builder-reviewer-loop.ts`:**
     - Add Google presets (`agy|gemini-2.5-pro`, `agy|gemini-2.5-flash`) to `AGENT_PRESETS` (`L21-52`) and a `Max Rounds (1–5)` input (`L181`).
     - Add **`[⏹ Cancel Campaign]`** while active, and when `state === 'budget_exceeded' | 'failed'`, unlock **`[+$ Top Up Budget & Resume Round K]`** via durable step-journal replay (`resume_run_id`).
     - Make `builder_run_id` / `reviewer_run_id` clickable pills, add **`[Diff Round r-1 → Round r]`** on each round card (`L550`), and include `prevCandidateOid .. candidateOid` inter-round diff in `reviewerPrompt` (`builder-reviewer-loop.ts:484`) on rounds `>= 2`.

---

### Rank #8 (P1 — Context Surgery & Executable Proofs): Context-Block Pruning on Turn Fork, Per-Turn Git Diffs, Visible Witness `stdout/stderr` & 1-Click "Commit Synthesized Probe"

- **Canonical Files Modified:**
  - `crates/sigd/src/stream_api/` (`fork_run_from_turn` `omit_block_indices: Vec<usize>`)
  - `apps/web/src/components/TurnTimeTravelPanel.tsx`
  - `apps/web/src/components/MultiverseWitnessCard.tsx`
  - `apps/web/src/components/MergeWitnessAndPublishDrawer.tsx` & `crates/sig-programs/stdlib/proving-reviewer.ts`
- **Exact File-Level Design:**
  1. **`TurnTimeTravelPanel.tsx`:** Make `+added`, `~mutated`, and `⚡ compacted` pills (`L684-702`) expandable block lists; add role filter + search on `hydrated_blocks` (`L764`); add **`[✂ Omit Block on Fork]`** checkboxes (`omit_block_indices`) so branching from Turn `k` drops poisoned tool outputs; show inline Turn `k-1 -> k` Git tree diff; and read parent-fork lineage from persisted store links instead of ephemeral `lastForkSummary` (`L81`).
  2. **`MultiverseWitnessCard.tsx`:** Replace raw text inputs (`L843-878, L1280-1314`) with Repo/Merge `<select>` pickers, and render collapsible **`Base stdout/stderr`** and **`Candidate stdout/stderr`** (`output_excerpt`, scrubbed on blinded auditions until reveal!) on every witness result (`L1134`).
  3. **`MergeWitnessAndPublishDrawer.tsx` & `proving-reviewer.ts`:** Add an Owner UI toggle for `proving-reviewer:config` auto-runs, render synthesized `probeContent` (`L466`), and add **`[+ Commit Generated Repro Test to Candidate -> r{N+1}]`** (`BareHost::patch_candidate`).

---

### Rank #9 (P2 — Real DAG & Contention): Blocking Task DAG (`LinkRel::Blocks`), Inline Task Editing, Linear Hotkeys (`p`/`s`/`a`/`x`) & Contested-File Live Diff

- **Canonical Files Modified:**
  - `apps/web/src/components/WorkGraphSurface.tsx` & `WorkGraphModels.ts`
  - `apps/web/src/components/TerritoryCodeMap.tsx`
- **Exact File-Level Design:**
  1. **`WorkGraphSurface.tsx`:** Wire existing `LinkRel::Blocks` (`entities.rs:637`, `links_and_impact_api.rs`) onto `TaskCard` (`blocks` / `blocked_by` pills + `[Kanban | Dependency DAG]` toggle), gating `Claim Scope` / `Run Workflow` until blockers reach `Done`. Make title, body, priority, `scope_globs`, and `budget_limit_nd` inline-editable on `TaskCard`, and add Linear single-key shortcuts (`p` priority, `s` state, `a` claim, `d` dispatch, `x` multi-select batch bar).
  2. **`TerritoryCodeMap.tsx`:** Clicking a `⚡ CONTESTED` or `⚠ OUT-OF-SCOPE` tile (`L362-440`) opens an inline **Contention Action Drawer** showing Lane A vs. Lane B's live diff on that file plus 1-click **`[⏸ Park Lane B Until Lane A Lands]`** and **`[✂ Steer Out-of-Scope Revert]`**.

---

### Rank #10 (P2 — Zulip Split Loom, GFM & Live Gates): 2-Pane Unread Stream/Topic Rail (`n`/`c`/`r`), Safe GFM Spec Renderer & Live `GateCalibrator` Enforcement

- **Canonical Files Modified:**
  - `apps/web/src/components/ThreadsSpecsSurface.tsx`, `loom/ThreadTopicList.tsx` & `loom/RichMentionText.tsx`
  - `apps/web/src/components/GateCalibratorCard.tsx` & `crates/sig-programs/stdlib/merge-check-selector.ts`
- **Exact File-Level Design:**
  1. **Zulip 2-Pane Rail (`ThreadsSpecsSurface.tsx`, `ThreadTopicList.tsx`):** Move streams & topics into a persistent left rail with per-topic unread message counts (`high_water_msg_seq`), pinning `⛔ Blocking` topics to top, with Zulip single-key navigation (`n` next unread topic, `r` reply, `c` new topic, `S`/`t` narrow stream/topic).
  2. **Safe GFM Renderer (`RichMentionText.tsx`):** Replace the 23-line plain `<span>` splitter with a zero-`innerHTML` SolidJS GFM AST renderer (headings with anchors, syntax-highlighted code fences, tables, task lists, `@mention` `<EntityCell>` pills).
  3. **Wire `GateCalibratorCard.tsx` to Real Repo Files & `MergeTrainSurface`:** Add `Load Repo File` + multi-mutant rows in `GateCalibratorCard.tsx`, and execute ratified workspace gates (`GET /gates`) during `merge-check-selector.ts` / pre-land verification so calibrated mutation checks enforce real merge gates!

---

## Part III: Execution Sequencer & Refutation Teeth

```mermaid
flowchart LR
  W1["Phase 1 (P0 Safety & Review Core)<br/>#1 3-Way Hunk Conflict Studio<br/>#2 Patchset Interdiff & Reviewed Rail<br/>#4 Preimage Passkey Sign-Off"] --> W2["Phase 2 (P0/P1 Review & Triage Flow)<br/>#3 Multi-Line Diff Threads & Suggestions<br/>#4 Critique Attention Set & Linear Inbox<br/>#5 Plan -> 1-Click Parallel Spikes"]
  W2 --> W3["Phase 3 (P1 Cockpit & Fleet Control)<br/>#6 Miller ContextInspector + Topological DAG<br/>#7 Stop/Resume Runs & Campaigns<br/>#8 Context Pruning & Probe Commit"]
  W3 --> W4["Phase 4 (P2 Graph & Loom Polish)<br/>#9 Blocking Task DAG & Contention Diff<br/>#10 Zulip 2-Pane Unread Rail, GFM & Gates"]
```

### Mandatory Refutation Tests (Must Fail on Current `HEAD`, Pass After Build)
1. **Non-Clobbering 3-Way Merge Tooth (`sig-vcs` + Playwright):** `base` has `A\nB\n`; `ours` (`main`) has `A_main_fix\nB_ours\n`; `theirs` has `A\nB_theirs\n`. Resolving the hunk at `B` as `Take Change (theirs)` in `MergeConflictResolver` **must** output `A_main_fix\nB_theirs\n` (refuting today's silent revert of `A_main_fix`!).
2. **Virtual-Rebase Interdiff & Blob-Pinned `Reviewed` Tooth (`sigd` + Playwright):** Rebase `r1` (`2` changed files) onto a `main` commit that touched `15` unrelated files, adding a `3`-line edit to 1 file in `r2`. `Since My Last Review (r1 -> r2)` **must** show `1` file (`+3/-0`), `0` upstream files, and keep the untouched file's `[✓] Reviewed` checkbox checked in `DiffFileRail`.
3. **Passkey Preimage Verification Tooth (`sigd`):** `POST /security/sign-off-requests` with a tampered `action_digest != blake3(canonical_preimage)` **must** reject `400 Bad Request`.
4. **Contextual Moldable Inspector & Topological DAG Tooth (Playwright):** Selecting a `MergeReceipt` or `Task` opens `ContextInspector` on that entity, evaluates `when` views with `{ subjectKind, subjectId }`, renders connected Bézier `<path>` edges between topological ranks in `dag` views, and preserves `rowAction` confirmation buttons inside `InlineWorkspaceView`.

---

## Primary Literature & Practitioner Sources Index

- **Archived in `/Users/ember/paperbin/` (`.pdf` + `pdftotext` `.txt` pairs):**
  - Sadowski et al. (2018), *Modern Code Review: A Case Study at Google*, ICSE-SEIP '18 (`2018-sadowski-soderberg-church-sipko-bacchelli-modern-code-review-google.{pdf,txt}`).
  - Rahman, Codabux & Roy (2026), *Breaking the Alphabet: Rethinking File Ordering in Code Review*, ICSE '26 (`2026-breaking-the-alphabet-file-ordering-code-review-2609.04207.{pdf,txt}`).
  - Brito, Hora & Valente (2021), *RAID: Tool Support for Refactoring-Aware Code Reviews* (`2021-brito-hora-valente-raid-refactoring-aware-code-reviews-2103.11453.{pdf,txt}`).
  - Lopes, Borba, Accioly & Cavalcanti (2026), *MergirafSemi: A Language-Agnostic Semistructured Merge Tool*, `arXiv:2608.11345` (`mergirafsemi2026-language-agnostic-semistructured-merge-2608.11345.{pdf,txt}`).
  - Chiş, Nierstrasz, Syrel & Gîrba (2015), *The Moldable Inspector*, ACM Onward! '15 (`2015-chis-girba-nierstrasz-the-moldable-inspector.{pdf,txt}`).
  - Nierstrasz & Gîrba (2024), *Moldable Development Patterns*, EuroPLoP '24 / `arXiv:2409.18811` (`2024-girba-moldable-development-patterns-2409.18811.{pdf,txt}`).
  - Litt et al. (2020), *Wildcard: Spreadsheet-Driven Customization of Web Applications* (`2020-litt-jackson-millis-quaye-wildcard-spreadsheet-customization-web-apps.{pdf,txt}`).
  - Horvitz (1999), *Principles of Mixed-Initiative User Interfaces*, CHI '99 (`1999-horvitz-principles-mixed-initiative-user-interfaces-chi99.{pdf,txt}`); Hutchins (1995), *How a Cockpit Remembers Its Speeds* (`1995-hutchins-how-a-cockpit-remembers-its-speeds.{pdf,txt}`).
  - Linear Sync Engine study (`wzhudev2024-reverse-linear-sync-engine-README.md`) & Zulip architecture (`zulip2026-docs-subsystems-performance.txt`).
- **Practitioner Threads Excavated via `~/swarm/research.py` (`scry` + `kagi`):**
  - Critique / Gerrit / Reviewable: `hn:39484544` (`@aseipp` on Attention Set), `hn:49447594` (`@mtlynch` on interdiff), `hn:49446235` (`@nh2` on Reviewable), `hn:49453614` (`@cabyambo` on file reviewed marks), `hn:37570929` (Graphite), `hn:31841215` (Crocodile / CodeFlow), Abseil *SWE at Google* Ch. 19.
  - Jujutsu (`jj`) / Sublime Merge / IntelliJ / Mergiraf: `hn:49529831` (`@aseipp` on `jj` tx log), `hn:47484151` (`@computably`), `hn:49448541` (`@barrkel` on `Change-Id`), `hn:31075608` (`diff3` & IntelliJ Magic Wand), `hn:31105227` (duplicate-line pitfall), `hn:40862144` (Sublime Merge), `hn:48524748` (`@csomar`), `hn:47242664` (`weave`).
  - Moldable Development & Multi-Agent Worktrees: `hn:48849902` (`@klibertp`), `hn:49292241` (`@cess11`), `book.gtoolkit.com`, `hn:48236770` & `hn:46368739` (Superset YC P26), `conductor.build/docs/concepts/git-worktrees`, `hn:50452257` (`Aq` attention queue), `hn:48393055` (`@priyadarshy` on 1-click play-testing), `hn:48437609` & `hn:48439494` (Linear), `r/ClaudeAI` (`1qspcip`, `1s1ipep` Boris Cherny).
