# Literature Excavation Synthesis (`36` New `.pdf`/`.txt` Pairs Archived in `~/paperbin/`)

> [!NOTE]
> **Full Sector Reports (Zero Overwrites in `~/paperbin/`):**
> - **Sector R1 (`TDAG+`, Coordination-Tax Scaling, Speculative `TomasuLLM`, Compaction Laundering & `DoVer` Time-Travel):** [r1-tdag-speculative-agents-and-timetravel.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/literature/r1-tdag-speculative-agents-and-timetravel.md) (`78.7 KB`, 18 new `~/paperbin/` `.pdf`/`.txt` pairs + 9 pre-existing read in full)
> - **Sector R2 (Warth *Worlds*, *Grove* POPL '25, *MergirafSemi* '26, *Cambria* & *Salsa*):** [r2-live-images-worlds-and-semantic-patches.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/literature/r2-live-images-worlds-and-semantic-patches.md) (`79.5 KB`, 18 new `~/paperbin/` `.pdf`/`.txt` pairs + 12 pre-existing read in full)

---

## 1. Six Empirical Laws That Directly Govern `sig-v2` & `obend`

### Law 1: Why `Shapley-Coop` (`2506.07388`) Is Headwind Theater & Where Multi-Agent Coordination Actually Breaks Even
- **`Shapley-Coop` Forensic Autopsy (`2506.07388`):** Injects artificial conflicting selfish rewards (`Fireball +2` vs `Heal +0.5`), omits **every** cooperative shared-goal and single-agent baseline, hides token/latency/dollar cost despite `1.45–3` synchronous haggling barriers per turn + $2^N$ post-task Shapley coalition evaluation, and tests SWE on **two 45-line ChatDev toys (`BMI Calculator` 45 LOC, `ArtCanvas` 41 LOC)** using 1995 COCOMO II `WEV` weights where `CEO + CTO + CPO + Counselor` wrote **0 LOC** and captured **63% of the payoff**.
- **Hard Scaling Physics (`Kim et al. 2512.08296`, `Tran & Kiela 2604.02460`, `Pappu et al. 2602.01011`, `CAIRN 2609.32700`):**
  - Across 260 matched-budget configs (`2512.08296`), once single-agent accuracy exceeds **45%**, naive multi-agent fan-out has negative return ($\beta = -0.236$; `SWE-bench Verified` drops `-2%` to `-15%`), and peer debate loses **6.3%–41.1%** against its best team member (`2602.01011`, RLHF *integrative compromise*).
  - **`CAIRN` (`2609.32700`, Sep '26) 1.24M-Token Effort Threshold:** Persistent `FACT`–`INTENT` DAGs are **$2.38\times$ slower at $14.71\times$ tokens** on `<0.1M`-token tasks, **but win on 76.5% of `≥1M`-token tasks (`100%` of FrontierMath Tier 3–4, up to `3.08×` speedup)**.
  - **`GRADE` (`2606.22741`, Oct '26):** `Inferred` prose dependency edges carry zero signal over run size; `Observed` graphs fail degree-matched counterfeit controls ($\Delta\text{AUC} = -0.0003$) **unless exact resource version digests (`oid` / `blake3`) are pinned**.

### Law 2: Dynamic Suffix Rewriting (`TDAG`) *Requires* Markovian State Contraction (`AoT`)
- **`TDAG` (`2402.10178`):** Static upfront `Plan-and-Execute` suffers **34.78% Cascading Task Failure (`CTF`)** and loses to plain `ReAct`. Rewriting remaining subtasks $t'_k = \text{Update}(t_k, r_{1..i})$ after each prefix outcome slashes `CTF` **$8\times$ (`34.78% → 4.35%`)** (`TextCraft` `27.0% → 73.5%`), *but* carrying raw prefix histories inflates `External Information Misalignment`.
- **`Atom of Thoughts` (`2502.12018`, NeurIPS '25):** Decomposing a DAG *without* contracting completed subgraphs into a fresh Markovian state degrades accuracy below no decomposition at all; pairing DAG decomposition with **Markovian contraction** ($Q_i \to G_i \to Q_{i+1}$) cuts cost **74–82%** at **>99% equivalence** and gains **+10.9 to +12.8 pp** on `LongBench`.

### Law 3: Sound & Language-Agnostic Speculation Exists — And It Uses OS Syscall Read-Sets (`TomasuLLM`), *Not* Fake AST Merging (`MergirafSemi`)
- **Why homemade AST merge is never a soundness oracle (*MergirafSemi*, `2608.11345`):** Across `21,615` real merges (`4,253` in Rust), full CST structured merge (`Mergiraf`) **inflates silent false negatives (`aFNs` — "clean" merges that fail `rustc` or tests) by `3.1×` in Rust (`81` vs `26`)**.
- **How to actually speculate soundly across turns (*TomasuLLM*, `2609.38201`, Sep '26 & *CAID*, `2603.21489`):**
  - Intra-turn parallel tool calls save only **0.58%** (`54s / 9,315s`) on `SWE-Marathon`; real slack is **cross-turn**.
  - **TomasuLLM** (Tomasulo out-of-order execution for agents) runs speculative `Action + Observation Drafters` inside **private CoW filesystem overlays** using **`Riker`-style OS syscall-traced `Trace IR`** (recording exact inode/digest read-sets & write-sets of whatever `rustc`, `build.rs`, `python`, or `sh` *actually* touched!) and commits in-order via $V_{\text{act}} \wedge V_{\text{dep}} \wedge V_{\text{record}} \wedge V_{\text{effect}}$: **`1.31×–2.07×` walltime speedup** with **`0` false accepts across `4,010` audited commits** (and `20/20` planted faults caught).
  - *CAID* (`2603.21489`) independently confirms: barrier-free CoW `git worktree` coroutines + test-gated merge gain **+25.6 pp** (`PaperBench`) and **+14.7 pp** (`Commit0`), whereas shared-checkout "soft prompt isolation" regresses *below* single-agent (`55.5%` vs `57.2%`).

### Law 4: Sliding Observation Masking + Role-Typed Blocks Beat `LLM-Summary` (and Defeat `Compaction Laundering`)
- **84% of SWE-agent tokens are tool observations (`Lindenbauer 2508.21433`):** Keeping reasoning + actions intact while masking tool outputs older than $M=10$ turns to CAS retrieval pointers (`HiAgent 2408.09559`, `AgentDiet 2509.23586`) cuts cost **51%–60%**, preserves $10\times$ prefix KV-cache hits, **doubles `HiAgent` success (`21% → 42%`)**, and beats `LLM-Summary` (`LLM-Summary` elongates runs `+13%–15%` by smoothing away sharp error traces).
- **`Compaction Laundering` (`Dabirsiaghi 2610.29869`, Oct '26):** Flattening transcripts to plaintext before summarizing launders `\n[User]:` prompt injections inside tool outputs **87%–100%** of the time out to `908k` tokens (`~50%` live `curl | sh` RCE!), whereas **strictly role-typed context blocks (`system | user | assistant | tool | steer`) launder `0%` (`0/15`)**.

### Law 5: Mid-Trajectory Checkpoint Forking (`AGDebugger` + `DoVer`) Flips `18%–49%` of Failed Runs Where End-of-Run Retry Flips `0%`
- **`AGDebugger` (`2503.02068`, CHI '25) + `DoVer` (`2512.06749`):** Post-hoc log reading (`Who&When`) leaves **48% ground-truth root-cause uncertainty**; rewinding to a mid-run turn capsule, injecting a targeted counterfactual edit/steer, and running a short differential check flips **18%–28%** (GAIA/AgentBench) and **49%** (GSMPlus) of failed runs, whereas end-of-trace `Self-Refine` flips **0% (`0/26`)**.

### Law 6: Closed-World Gems Reserved Specifically for `~/dev/obend`
- ***Grove* (POPL '25):** 2P-Set AST multigraphs internalizing merge conflicts as **first-class typed conflict holes** inside a total evaluator (paired with Mergiraf's delete/modify covering check to avoid Grove's disconnected-`NP` subtree trap).
- ***Warth's Worlds* + *Cambria*:** Read-set signature pinning (`reads_w[id] -> digest`) for zero-surprise parent shine-through, and **lazy read-time lens composition** on schema-tagged logs to close `Obend/Vault/Replay.lean:82` without eager history rewrites.

---

## 2. High-Longevity Takeaways Worth Keeping in `sig-v2` (Zero Psychosis)
1. **Already just landed in `S7` (`TurnCapsule`):** Role-typed (`system | user | assistant | tool | steer`) CAS-deduplicated turn capsules (`0%` compaction laundering) + mid-run counterfactual fork (`AGDebugger`/`DoVer`).
2. **Next genuine low-LOC, high-longevity upgrades for `sig-v2` (`sig-cv` / `sig-exec`):**
   - **KV-Cache-Preserving Observation Masking (`sig-cv`):** Replace older tool outputs (`turn < current - M`) with `1`-line `[cas://<blake3> · <bytes>B · sig blob get]` pointers instead of lossy LLM summaries — cuts resident agent spend ~50% while keeping prefix KV caches hot and raw logs 1-call retrievable.
   - **Effort-Gated Governance (`CAIRN` rule):** Keep `<100k`-token quick tasks lightweight (zero mandatory plan/DAG ceremony), engaging `SupportPin` + `TDAG`/`AoT` suffix contraction only on multi-run campaigns.
   - **OS-Level CoW + Read/Write Digest Tracing (`TomasuLLM` rule, `sig-exec`):** When we want true speculative execution in `sig`, do it at the **filesystem/syscall boundary** (`APFS clonefile` / Linux `overlayfs` + `fanotify`/`fs_usage` exact `(path, blake3)` read-set verification), never via unsound regex/AST guessing.
