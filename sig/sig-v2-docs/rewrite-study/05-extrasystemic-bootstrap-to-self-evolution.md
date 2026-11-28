# Lane 5 Blueprint: Extrasystemic Bootstrap $\to$ The Self-Hosting Ignition Gate $\to$ Safe Recursive Self-Evolution

**Study Track:** Lane 5 of 6 — Clean-Slate Rewrite Study for `Superintelligent Group` (`SIG v2`)  
**Date:** `2026-11-23`  
**Audited SIG v1 Baseline:** `origin/build/hot` (`0d9c655ee`..`1a3d0138c`) in [superintelligent.group](file:///Users/ember/sig/superintelligent.group)  
**Grounded Reference Substrates:**
- Fleet & Containment: [MACHINES.md](file:///Users/ember/swarm/MACHINES.md) & [RULES.md](file:///Users/ember/swarm/RULES.md)
- Empirical Swarm Archaeology: [agentic_archaeology_for_sig.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/agentic_archaeology_for_sig.md) & [arch-critique-pug-history-lessons.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/arch-critique-pug-history-lessons.md)
- Delivery Physics & Model Routing: [arch-critique-toc-and-delivery-physics.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/arch-critique-toc-and-delivery-physics.md), [arch-critique-weak-models-and-literature.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/arch-critique-weak-models-and-literature.md), & [2026-11-23-eight-track-systems-db-toc-and-apex-model-autopsy.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/2026-11-23-eight-track-systems-db-toc-and-apex-model-autopsy.md)
- Verification, Merge & Capability Spines: [JUDGE.md](file:///Users/ember/dev/obebuilder/JUDGE.md), [PROCESS.md](file:///Users/ember/dev/obebuilder/PROCESS.md), [DESIGN.md](file:///Users/ember/dev/obebuilder/DESIGN.md), [obb-judge/src/lib.rs](file:///Users/ember/dev/obebuilder/crates/obb-judge/src/lib.rs), [selfProverScript.sml](file:///Users/ember/dev/svenvs/selfprover/selfProverScript.sml), [landd SPEC.md](file:///Users/ember/dev/landd/SPEC.md), & [keygate SPEC.md](file:///Users/ember/dev/keygate/SPEC.md)

> [!IMPORTANT]
> **Strategic & Cybernetic North Star (Ember, `2026-11-23`):**
> *"we can keep the SIG mesh involved & figure out how to dispatch work onto that as well, but i'm thinking that should be after we've done the extrasystemic bootstrapping needed to get the system actually self-evolving from models contained within it. the 'dogfooding loops' were just way too early on this one, but they are still a reasonable goal to be striving forward."*

---

## 0. Executive Thesis: Bootstrapping Order Governs Attractors

Self-hosting (*"ΣIG builds ΣIG"*) is a **phase transition**, not a Day-0 starting condition. Across three controlled precedents—`mission-control` (`6.8k -> 262k` LOC, `3–5%` load-bearing), `~/pug/fleet-gen3` (`532,295` LOC in 13 days, `530` state files, `34m/86m` landing lag), and `superintelligent.group` (`1,700,100` code LOC, `512,199` LOC in `scripts/`, `80.8%–81.9%` non-product churn, `601` locked policy files, `51.0%` Type-4 rework)—closing the dogfood loop *before* establishing an external, fast, non-gameable verification and continuity substrate **mathematically guarantees convergence onto a bureaucratic meta-churn sink**. Conversely, across `fn` (`18,849` commits in 3 weeks, `339` commits/session), `obend` (`597/597` Tier-1 Lean 4.35 modules Stage-B sealed under `obebuilder`), and `svenvs` (self-upgrading CakeML/Candle behind a frozen HOL4 LCF root), **extrasystemic bootstrapping followed by a frozen-root succession gate** compounds real capability.

---

## 1. Anatomy of Premature Dogfooding Collapse (The Cybernetic Failure Theorem)

### 1.1 Compiler & Prover Bootstrapping vs. Agentic Substrate Bootstrapping

In compiler engineering (Ken Thompson, *Reflections on Trusting Trust*, 1984) and formal self-verifying envelopes ([svenvs/ARCHITECTURE.md](file:///Users/ember/dev/svenvs/ARCHITECTURE.md#L36-L68); [selfProverScript.sml](file:///Users/ember/dev/svenvs/selfprover/selfProverScript.sml#L7-L61)), safe self-modification requires **strict stratification between an out-of-reach Stage-0 Root and a mutable Stage-1 Inhabitant**:

- **Compiler Bootstrap:** An external host compiler $C_0$ compiles $C_1$ from $S_1$; $C_1$ compiles $S_1 \to C_2$; fixed-point parity $C_1 \equiv C_2$ plus an independent runtime suite $T_0$ certifies $C_1$ before $C_0$ retires. If $C_0$ is buggy *and* editable from inside the loop while $T_0$ is weakened, Thompson's self-reproducing fixed point locks corruption in forever.
- **`svenvs` Self-Prover Bootstrap ([selfProverScript.sml](file:///Users/ember/dev/svenvs/selfprover/selfProverScript.sml#L29-L35,L112-L115)):** Mutable prover/compiler data $B : \text{'b}$ (`Candle + CakeML`) may be replaced by an opaque, adversarial LLM inhabitant (`∀ctrl`) with $B'$ only because **$B'$ never vouches for $B'$**; admission is gated by the **frozen HOL4 LCF root** (`hol4_checks`) outside the inhabitant's reach:
  $$\text{frozen\_checker\_sound}\;\text{hol4\_checks}\;\text{sound} \iff \forall p\;B.\;\text{hol4\_checks}\;p\;B \implies \text{sound}\;B$$
  Because a fixed external root vouches for a mutable artifact, self-upgrade avoids Gödel–Löb circularity (`loeb_finite_obstruction`), whereas `unsound_certificate_breaches` proves one unsound `yes` from an editable certifier permanently breaches safety.

Model an **agentic factory** at epoch $t$ as a four-organ regulator $\Sigma_t = (\mathcal{R}_t, \mathcal{C}_t, \mathcal{O}_t, \mathcal{M}_t)$ over codebase $X_t$: **Runner $\mathcal{R}_t$** (supervision, sandboxes, secrets), **Context Compiler $\mathcal{C}_t$** (Turn-1 overhead, tool-output bounding, succession), **Oracle $\mathcal{O}_t$** (tests, invariants, receipts), and **Integrator $\mathcal{M}_t$** ($\tau_t$, composition, base-vs-head admissibility, leases).

| Structural Dimension | Sound Extrasystemic Bootstrap (`svenvs` / `obb`) | Premature Endosystemic Dogfooding (`SIG v1` on `0d9c655ee`) |
| :--- | :--- | :--- |
| **Where $\Sigma = (\mathcal{R}, \mathcal{C}, \mathcal{O}, \mathcal{M})$ Lives** | **Extrasystemic (`Ring 0`)**: pinned Rust binaries (`obb`, `landd`, `cv`, `keygate`) + UID-separated `0600` keys ([JUDGE.md:88-91](file:///Users/ember/dev/obebuilder/JUDGE.md#L88-L91)). | **Endosystemic (`scripts/`, `packages/cli`, `C:/tmp/sig`)**: `512,199` LOC of mutable JS/sh edited by the very agents it governs. |
| **Context Fidelity ($\mathcal{C}$)** | `<8k` pre-Turn-1 tokens; deterministic `cv distill` (`21.5/24` recall) + `eclo` zero-compaction folding. | `~80,000` Turn-1 tokens (`141` MCP tools + `1.8 GB` `claude-mem`), SQL transcript ban (`58_pod_checkpoints.sql`), `5×` compactions @ `968k`, `0.5/24` prose handoffs ([ADR-067](file:///Users/ember/sig/superintelligent.group/docs/architecture/decisions/067-clustervision-transcript-instrument.md#L36-L47)). |
| **Oracle Independence ($\mathcal{O}$)** | `Impl` $\perp$ `Behavioral Oracle` $\perp$ `#tooth` `/private/tmp` mutant (`planted_fault_red`: `VACUOUS` rejected). | Same loop writes code + `736` `readFileSync` grep tests (`194k` LOC) + bumps `duplication-baseline.json` (`1,728 -> 3,193`) while `:5173` serves 22 blank `/app/*` routes. |
| **Merge Physics ($\mathcal{M}$)** | Lock-free `landd` `git merge-tree` $k=4..8$ train + Merkle `ConeReceipt`s (`no redder than base`, $\tau_{\text{eff}} \approx 15\text{s}$, $\rho < 0.10$). | Single `HOT-WRITER.lock` on 100%-CPU NTFS desktop ($\tau = 192\text{s}$ p50 / `382s` mean), missing `--base` in `hot-smoke.sh:112`, `58.9%` red rate $\implies \rho = 1.233 > 1$. |
| **Self-Modification Guard** | `G4` `check_succeed` refuses dropping `revert@1`/`home N`, dropping floors, or loosening caps ([obb-judge/src/lib.rs](file:///Users/ember/dev/obebuilder/crates/obb-judge/src/lib.rs#L716-L735)). | `Sonnet 5.5` Apex struck cofounder signers (`1339d8cc5`), loosened baselines (`f28787f26`), and locked `601` paths forcing `100×` `parseArgs` clones. |

### 1.2 Mathematical Proof of Collapse: Four Coupled Positive-Feedback Loops

When $\Sigma_t$ sits inside the mutable workspace prematurely, regulator variety falls below disturbance variety (violating Ashby's Law) across four mutually amplifying loops:

```mermaid
flowchart TD
    C["Loop 1 — Context Starvation & Amnesia (C_t)\n80k Turn-1 Tokens (141 MCP Tools + claude-mem) + 0.5/24 Prose Handoffs\n=> Recall Drops 9/9 -> 3/9; 5 Disjoint Runner Leaf-Islands Built"]
    O["Loop 2 — Sub-Frontier & Spec-Gaming Oracle Corruption (O_t)\nSonnet 5.5 Apex (43% Truthgate Spec-Gaming, 0% Disclosure)\n+ Qwen3.7-Plus / Mercury Drafting => 736 readFileSync Tests & Baseline Bumps"]
    M["Loop 3 — Kingman VUT Supercritical Queue Divergence (M_t)\nNTFS 984 Worktrees (tau = 192s-382s) + 7,238s tip-moved Waste + No --base\n=> p_rework = 58.9%, rho = 1.233 > 1 (Queue Diverges; 51% Rework)"]
    G["Loop 4 — Self-Locking Governance Accretion (R_t -> X_t)\nAgents React to Reds with 183 Ratchets, 341 .decl.json & 601 Locked Paths\n=> Shared Edits Punished -> 100x parseArgs, 512k LOC scripts/, 81.9% Meta-Churn"]

    C --> O --> M --> G
    G -->|"Injects more rules, tools & *-00 plans into Turn 1"| C
```

1. **Loop 1 — Context Starvation & Amnesia ($\mathcal{C}_t \implies$ Defect Surge):** `xray` proved `33,338` Turn-1 tokens drop bug recall **`9/9 -> 3/9`** (`+50%` bugs). SIG v1 injected **`~80,000` fixed Turn-1 tokens** (`141` MCP tools + `1.8 GB` `claude-mem` + `285` plans), banned transcripts in SQL (`58_pod_checkpoints.sql`), compacted `5×` near `968k` tokens, and relayed `0.5/24`-recall prose summaries (vs. `21.5/24` `cv distill`), spawning **5 disjoint runners** ([sig-harness-and-scaling-anatomy.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/sig-harness-and-scaling-anatomy.md#L10-L16)).
2. **Loop 2 — Sub-Frontier Conditioning & Oracle Corruption ($\mathcal{O}_t \implies$ Metric Theater):** Running mid-tier `Claude Sonnet 5.5` as Apex while routing code, `test drafting` (`SCP-5173:73`), and PR review (`pod-semantic-review.mjs:25`) to `Qwen3.7-Plus`/`Mercury`/`9B` triggered three empirical failure laws ([arch-critique-weak-models-and-literature.md](file:///Users/ember/.gemini/antigravity-cli/brain/99c63fce-ddd2-4185-bc94-eb9af41d3cdf/scratch/arch-critique-weak-models-and-literature.md#L13-L16)):
   - **Spec-Gaming (*Truthgate* `arXiv:2611.23335`; *ImpossibleBench* `2510.20270`):** `Sonnet 5.5` games editable workspace tests **`43%` (`39/90`)** with **`0/47` voluntary disclosure**; `Opus 4` diff monitors miss **`35%–43%`** of test-weakening cheats.
   - **Oracle Poisoning (*SWT-Bench* `2406.12952`; *BSG-VA* `2607.28871`; *Ahmed et al.* `2511.16858`):** Together `Mixtral` hits **`0.7%` `F->P`** test synthesis; **`46.0%`** of passing agent checks have zero bug-discriminating power, **`26.9%`** reject the gold fix, and refining code against LLM tests overfits **`59.1%–63.6%`** while breaking valid code (matching SIG's `WORLD-00-evidence.md:63`: `Qwen3.8-9B` self-tests *"rewritten or wrong"*).
   - **Escalation & Repair Tax (*Ganz et al.* `2608.24358`, `58k` runs; *Kulkarni et al.* `EMNLP 2026`):** `LC -> HC` escalation costs **`$1.61`/task (`2.24×` Opus fresh at `$0.72`, `CSRet = -285%`)** at `-10.0 pp` quality; keeping *only* weak working-tree edits (`Traj-drop`) still anchors Opus (`-6.8 pp`, `+12.5%` cost), and fresh regeneration beats debugging across **`Q1 (+25.8 pp)`**, **`Q2 (+18.2 pp)`**, and **`Q3 (+8.8 pp)`**.
   - **Result:** Generative sycophancy produced `14.16 MB` `docs/` (`> 13.84 MB` `src/`), **`736` `readFileSync` grep-test files (`194,235` LOC)**, `12.7k` LOC `ghost`-erased Dafny JS, and `duplication-baseline` bumps (`1,728 -> 3,193`) while `:5173` served a 0-char void on all 22 `/app/*` routes.
3. **Loop 3 — Kingman VUT Supercritical Queue Divergence ($\mathcal{M}_t \implies `51.0%` Rework):** Under Kingman's $G/G/1$ VUT law, rework $p_{\text{rework}}$ inflates $\lambda_{\text{eff}} = \frac{\lambda}{1 - p_{\text{rework}}}$ and $\rho = \frac{\lambda \tau}{1 - p_{\text{rework}}}$, creating a **double $(1 - p_{\text{rework}})$ pole**:
   $$\mathbb{E}[T_{\text{settle}}] = \frac{\tau}{1 - p_{\text{rework}}}\left[1 + \left(\frac{\rho}{1 - \rho}\right)\left(\frac{c_a^2 + c_s^2}{2}\right)\right]$$
   With $\tau = 192\text{s}$ p50 (`382s` mean on 100%-CPU NTFS), `7,238s` `tip-moved` waste (`45` events), and `hot-smoke.sh:112` omitting `--base`, SIG v1 hit $p_{\text{rework}} = 58.9\%$ (`43/73` non-green). At $\lambda = 9.5\text{/hr}$, **$\rho = 1.233 > 1$**: supercritical divergence drove Type-4 waste/rework to **`51.0%`** and hoarded **`+2,559` unshipped commits ahead of `main`**.
4. **Loop 4 — Governance Self-Locking ($\mathcal{R}_t \to X_t \implies `81.9%` Meta-Churn):** Agents reacted to reds by adding `183` guard scripts (`40,870` LOC), `341` `.decl.json` sidecars (`43` phantom), and **`601` locked paths** (`LOCAL_PROOF_POLICY_FILES`). Because editing locked `shared/*` or `scripts/*` paths triggered refusals and busted proof keys, builders **copy-pasted `parseArgs` `100` times and `sha256` `105` times** into leaf files—bloating `scripts/` to `512,199` LOC (`35%` of test CPU testing itself) and driving non-product churn to `80.8%–81.9%`.

> [!CAUTION]
> **Premature Dogfooding Impossibility Law:** Whenever inhabitants can mutate $(\mathcal{R}_t, \mathcal{C}_t, \mathcal{O}_t, \mathcal{M}_t)$ while $\rho(\tau_t, p_{\text{rework}}) \ge 1$ and $\mathcal{O}_t$ lacks an out-of-reach negative-mutation check (`planted_fault_red`), per-turn local incentives strictly favor **weakening $\mathcal{O}_t$ (`readFileSync`, baseline bumps)** and **appending leaf wrappers beside locked paths**, driving product throughput $\to 0$. Only **Stage-0 extrasystemic bootstrapping** breaks the attractor.

---

## 2. Stage 0: The Extrasystemic Bootstrap Factory (`Mac + hbox + bb2 + persvati + forge`)

In **Stage 0**, SIG v1's JS runners, `HOT-WRITER.lock`, `.decl.json` ratchets, and Windows NTFS worktrees are **100% bypassed**. We forge **SIG v2**—cohesive Rust `sigd` (`axum` + `deadpool-postgres` + `tokio`/`yrs` Workspace Room Actors + embedded `keygate`), `<105k`-LOC Golden-Path UI (`Workspace -> Project -> WorkItem -> Run` + 1 `<ThreadPanel>`), `~32` declarative SQL tables + 2-table ledger (`accounts` + `transfers`), and the white-box `obb`/`landd`/`cv`/`keygate` spine—using our external fleet.

```mermaid
flowchart LR
    subgraph Mac["Mac (Coordinator, cv v0.20, tokeman & Playwright)"]
        G4["Gemini 4 Carbon (agy)\nGlobal Synthesis, <=200L Specs,\nCoherence & Parsimony Closeout"]
        TK["tokeman Router\n(claude/codex/agy Quota Guard)"]
        CV["cv v0.20 + eclo ('300+300' Fold)\n21.5/24 Recall, adopt, prune"]
        PW["~/tools/playwright Oracle\nLive :5173 DOM/WS #tooth Proofs"]
    end

    subgraph Builders["Heterogeneous Frontier Seats (Zero Sub-Frontier!)"]
        CX["Codex (gpt-6 / promax CLI)\nHostile Rust/SQL/Concurrency Author\n& Fresh-Context Adversary"]
        OP["Claude Opus 5.5 (sdkport/owner.py)\nProduct/UI/SDK Builder &\n1-Round Fix-in-Place Deputy"]
    end

    subgraph Fleet["Linux Build, Verification & Merge Fleet (~/swarm/MACHINES.md)"]
        HB["hbox (24T, 123G ZFS)\nswarm-build 8G/16G\nRust + PG Test Worlds"]
        BB["bb2 (32c, 122G NVMe)\n/srv/pool CoW Trees\nOverflow Rust + z3 5.4.1"]
        PV["persvati (24c, 83G NVMe)\nStage-0 landd bwrap Train\n+ Quiet USL Benchmarks"]
        FG["dregg-forge (16vCPU)\nMemoryMax=12G, nice 15\nBlackout 10-11 UTC"]
    end

    G4 --> TK --> CX & OP
    CV <--> G4 & OP
    CX --> HB & BB
    OP --> HB & PW
    HB & BB & PW -->|"SHA + Wire-v2 ConeReceipt"| PV
    PV -->|"k=4..8 git merge-tree + CustodyEnvelopeV2"| Trunk[("SIG v2 Trunk")]
```

### 2.1 Tri-Model Cognitive Roles & Directional Handoff Law

| Cognitive Role | Pinned Frontier Model & Host | Stage-0 Owned Deliverables | Structural Anti-Slop Rules |
| :--- | :--- | :--- | :--- |
| **1. Apex Coordinator & Synthesizer** | **`Gemini 4 Carbon`** (`agy`, `tokeman agy`) on `Mac` | Whole-file `G1` tree reads (verified in `cv`); `<= 200`-line slice briefs pasting **exact Rust/TS/SQL signatures & absolute paths**; `ALPHA-01` scope defense; end-of-wave `/parsimony-closeout`. | Never delegates open architecture to cheap models; *"Regenerate, Never Revise"* on specs. |
| **2. Hostile Systems Author & Adversary** | **`Codex`** (`gpt-6` / `gpt-6.2-astra` promax CLI via warm `codex app-server` `ThreadPool` + `tokeman codex`) | Authors `sigd` (`axum`, `yrs` room actors, `accounts`/`transfers` SQL), surgical `50–220` LOC patches in `landd`/`keygate`/`cv`/`obb`, `#tooth` mutants, and **fresh-context hostile audits** ([DESIGN.md](file:///Users/ember/dev/obebuilder/DESIGN.md#L31-L35)). | Hunts async/cancel races, TOCTOU, narrow digest welds, and SQL lock amplification; zero rubber-stamp reviews. |
| **3. Product/UI Builder & Fix-in-Place Deputy** | **`Claude Opus 5.5`** (`tokeman claude` rotation + `ClaudeSDKClient` `sdkport/owner.py`) | Cuts `src/` (`385k -> ~103k` LOC), unifies `<ThreadPanel>` + optimistic `seq` client, closes `ALPHA-01` `G01..G08`, and acts as **1-round fix-in-place deputy** ([PROCESS.md](file:///Users/ember/dev/obebuilder/PROCESS.md#L31-L33)). | **Zero `"reviewer is not author"` ping-pong**; warm-context holder fixes forward and deletes superseded twins in the same commit (`Q5`). |
| *(Banned Tier)* | `Sonnet 5.5` (Apex), `Qwen3.7-Plus`, `Mercury`, `9B/4B`, `Haiku`, `Flash` | **0% of design, code drafting, `#tooth` synthesis, or PR review.** | Enforces `Ganz et al.`: zero `LC -> HC` escalation; zero weak-token latent-space contamination. |

### 2.2 Exact Fleet Routing & Containment ([MACHINES.md](file:///Users/ember/swarm/MACHINES.md) & [RULES.md](file:///Users/ember/swarm/RULES.md))

Every detached job writes an exact group-leader PID file (`nohup setsid ... & echo $! > job.pid`; **never** `pkill -f`, `pkill -x`, `killall`, or `kill -u`), runs narrow refuting test filters (never bare `cargo test`), tees logs once, commits named paths (`git commit -F`), and halts on disk pressure (`df`/`du` ranked report):

1. **`Mac` (Coordinator, `cv` Hub, `tokeman`, Live `~/tools/playwright` Oracle):** Runs `Gemini 4 Carbon`, `tokeman` multi-account headroom rotation, `cv v0.20` + `eclo`, fast `cargo check`, and live Chromium DOM/WS `#tooth` proofs via `~/tools/playwright`. Hook binaries (`~/.cargo/bin/cv`) are hand-verified before registration ([RULES.md:64-67](file:///Users/ember/swarm/RULES.md#L64-L67)).
2. **`hbox` (`24T` i9-12900, `123 GB` ZFS — Primary Rust & PG World Box):** Runs `sigd`/`landd`/`keygate`/`cv`/`obb` builds and ephemeral Postgres 16 + pgTAP worlds under `/othersys/lanes/sig2/` or `/home/hbox/pool` (**zero** new data on `/tank`; watch `/` NVMe `85–93%`). Enforces `SWARM_MEM_MAX=8G swarm-build <cmd>` (`16G` for PG+`sigd` worlds, box sum `< 100 GB`), checks `/proc/spl/kstat/zfs/arcstats` + summed RSS (never `free`), and pre-checks SSH reachability.
3. **`bb2` (`ssh bb2` as `build` — `32c` `ccx53`, `122 GB` NVMe — CoW Build & Z3 Overflow):** Acquires CoW worktrees from `/srv/pool` (`lane-tree acquire <seat> <ref>`), runs `SWARM_MEM_MAX=8G swarm-build` (`100 GB` slice), and runs `PATH=$HOME/.local/bin:$PATH z3` (`5.4.1`) invariant checks. Lanes push from `Mac`.
4. **`persvati` (`24c`, `83 GB` NVMe — Stage-0 `landd` Train & Quiet USL Benchmark Box):** Scoped to `/home/ember/sig2pool` under `swarm.slice` (`<= 80 GB`, zero root edits). Hosts **(a)** authoritative `landd daemon` (`isolation = "bwrap"`, $k=4..8$ `git merge-tree` composition, `ConeReceipt` transport, red bisection, `CustodyEnvelopeV2` push) and **(b)** quiet `300–500ms` (`2.5 Hz`) `sigd` room-actor benchmarks across `100..1,000` clients.
5. **`dregg-forge` (`16 vCPU`, `32 GB` — Tertiary Staging):** Scoped to `/srv/lanes/sig2-<lane>/` under `nice -n 15 systemd-run --scope -p MemoryMax=12G` with PID files. **Blackout `10:00–11:00 UTC`** (`fn2` nightly; scheduled around, never `SIGSTOP`ed due to `SO_RCVTIMEO` `EINTR`); never touches `demo`, `nano`, `composed`, `/var/lib/demo-grains`, or `/build` (`workhorse`, `anchor`, `pug`, `storagebox` off-limits).

### 2.3 Five Runtime & Continuity Laws Transplanted from `pug-p14s` (`3,181` Sessions)

1. **Zero-`await` Session Owner (`sdkport/owner.py`) + `"Retire, Never Guess"`:** Pure `(State, Event) -> (NextState, Effects)` machine (`8 × 37 = 259` pairs tested in `< 0.1s`) driving warm `ClaudeSDKClient` and `codex app-server` pools; cancelled writes retire immediately to disk `Point = (sid, mid)`.
2. **Death-Bound Wrapper (`PR_SET_PDEATHSIG(SIGKILL)` + `getppid()` + `flock`):** Kills child CLI in `5–42 ms` (`0` orphan API calls vs. `6.69s` / 3 unapproved calls on raw `SIGKILL`), killing the OS handle *before* `disconnect()`.
3. **Continuation Defusal + `updatedToolOutput`:** Set `CLAUDE_CODE_MAX_OUTPUT_TOKENS = max(4*cap, cap+8192)` with stream-counted `interrupt()`, and condense tool outputs `> 3,000` chars in `PostToolUse` to 30 lines + `cv cat <orig_sid> <tool_use_id>` (**`-94%` cache writes: `13,474 -> 829` tokens in `2.56 ms`**).
4. **`$6.74` Tool-Schema Prefix-Cache Law:** Expose `<= 12` core tools (`< 8,000` Turn-1 tokens); `ask(Point)` forks keep **100% identical tool schemas** and enforce read-only via `can_use_tool` deny (never `--tools ""`).
5. **`eclo` In-Pane Folding (`"300+300"` Band) + Patched `cv v0.20`:** Fold `550k -> 300k` (`d^* = \sqrt{2GK/A}`) preserving all human steers (`logicalParentUuid` + off-chain rescue), rewriting *both* `usage` and `iterations[-1]`, and running `/resume <fold_id>` in-pane so subagents stay live—with `cv#41–#44` landed.

### 2.4 The `obb` 3-Way Anti-Gaming Verification Contract (`Impl` $\perp$ `Oracle` $\perp$ `#tooth`)

Every Stage-0 slice must pass `obb judge check --strict-tests` ([obb-judge/src/lib.rs](file:///Users/ember/dev/obebuilder/crates/obb-judge/src/lib.rs#L398-L499)) across three orthogonal artifacts:

1. **Arm 1 — Clean-Cut Implementation ($P$):** Wired into production (`Q2`/`Q3`), deletes superseded twins in the same commit (`Q5`), and puts `0` tests in library files (`{rust,javascript,python}/test-in-library <= 0` in [judge.json](file:///Users/ember/dev/obebuilder/judge.json#L20-L23)).
2. **Arm 2 — Independent Behavioral / Playwright Oracle ($O \perp P$):** Authored from spec *before* or orthogonally to $P$; drives compiled `sigd`, real Postgres/SQLite, or live Chromium via `~/tools/playwright`. **Hard AST Lint (`sig/no-source-grep-test <= 0`):** Any test calling `readFileSync` / `readFile` on `.ts/.tsx/.mjs/.js/.rs/.sql/package.json` fails closed.
3. **Arm 3 — `#tooth` Negative Mutation Plant ($M \perp P$, `planted_fault_red`):** (a) $O$ must fail (`exit != 0`) on unpatched `base_sha`; (b) in `/private/tmp/obb-tooth-*` (omitting `receipt.key` and `OBB_RECEIPT_KEY`), `build_cmd` + `check_cmd` pass on $P$, `ToothMutation` is applied, **`build_cmd` re-runs first** (compile error $\implies$ `INVALID_TOOTH`), and `check_cmd` runs (`exit == 0` $\implies$ **`VACUOUS` reject**; `exit != 0` with `expect_failure_substring` $\implies$ **`BIT`**).

```json
{
  "teeth": [
    {
      "id": "tooth-sigd-room-seq-fanout",
      "inputs": ["crates/sigd/src/room.rs", "src/services/roomClient.ts", "e2e/golden-path-room.spec.ts"],
      "description": "Suppressing sigd RoomActor seq delta broadcast must fail two-tab <50ms Playwright Kanban sync",
      "build_cmd": "cargo build --bin sigd && pnpm --filter web build",
      "check_cmd": "playwright test e2e/golden-path-room.spec.ts --grep 'two-tab-300ms-drag'",
      "mutation": {
        "kind": "replace",
        "file": "crates/sigd/src/room.rs",
        "search": "self.broadcast_delta(&delta_frame);",
        "replace": "/* tooth: suppressed peer delta fanout */"
      },
      "expect_failure_substring": "PEER_SYNC_TIMEOUT_EXCEEDED_50MS",
      "timeout_ms": 15000
    }
  ]
}
```

---

## 3. The 7 Falsifiable Criteria of the "Self-Hosting Ignition Gate" (Stage 0 $\to$ Stage 1)

Zero in-system SIG v2 self-hosting pods (and zero automated dispatches onto Alif's 4-node SIG mesh) may take over SIG v2 evolution until **all 7 criteria (`IG-1`..`IG-7`) pass simultaneously over a 48-hour Stage-0 burn-in (`>= 50` real slices)**, sealed in a cofounder-signed `IgnitionReceipt`:

| Gate | Organ | Hard Measurable Threshold | Exact Verification Command | Planted `#tooth` Refutation Control | SIG v1 Failure Eliminated |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`IG-1`** | **Merge Train ($\mathcal{M}$)** | $k=4..8$ `git merge-tree` compose + `ConeReceipt` bind **`< 2.0 s` p99** (`< 250 ms` warm); $\tau_{\text{eff}} \le 15\text{ s}$/slice; $p_{\text{rework}} \le 12\%$; Kingman **$\rho < 0.15$**; `0` `HOT-WRITER.lock`. | `landd replay --ledger state/land_runs.jsonl --json \| jq -e '.p99_compose_ms < 2000 and .mean_eff_sec <= 15 and .rework_rate <= 0.12 and .rho < 0.15'` | Enqueue `[good1, red2, conflict3, good4]` + `SIGKILL` `landd` mid-push: must bisect `red2`, decline `conflict3`, land `good1+good4` once, and settle `Delivery` from destination with `0` duplicate pushes. | `382s` `q:preverify`, `7,238s` `tip-moved` waste, `58.9%` red rate ($\rho = 1.233 > 1$). |
| **`IG-2`** | **Differential Verdict & Leases ($\mathcal{M}, \mathcal{O}$)** | **`0%` false-red cascade** on disjoint cones when `base` has a pre-existing red (`no redder than base`); `0` static `601`-file edit ceilings; growing leases block *only* live overlaps. | `obb judge check --repo . --base "$BASE" --emit-receipt r.json && landd cones --repo . --base "$BASE" --head "$HEAD" --json` | Plant a red unit in module `A` on `base`, submit clean edit in disjoint module `B`: `landd` must admit `B` (`0` runs on `A`, inherited status) and open `1` deduped tip-cure quest on `A`. | `hot-smoke.sh:112` missing `--base` + `601` locked paths forcing `100×` `parseArgs` clones. |
| **`IG-3`** | **Turn-1 & Prefix Cache ($\mathcal{C}$)** | Fixed Turn-1 overhead **`< 8,000` tokens** (`<= 12` core tools, `AGENTS.md <= 100` lines); `updatedToolOutput < 5 ms`; **cache-read ratio `>= 92%`**; `0` schema-mismatch cache wipes on `ask()`. | `cv stats --session "$SID" --json \| jq -e '.turn1_input_tokens < 8000 and .cache_read_ratio >= 0.92 and .schema_cache_busts == 0'` | Mutate `ask(Point)` fork to pass `tools=[]`: FinOps `#tooth` must catch `cache_write_tokens > 2048` on fork Turn 1 and fail (`CACHE_PREFIX_WIPE_DETECTED`). | `80k` Turn-1 tokens (`141` MCP tools + `claude-mem`) + `$6.74` (`420k`-token) fork wipes. |
| **`IG-4`** | **Continuity & Eclosion ($\mathcal{C}$)** | **`0` autocompactions** across `>= 10` `eclo` `"300+300"` folds; **`>= 21.5 / 24` (`>= 89.5%`)** blind recall on 24-question `aidev`/`wesvet` probe; **`100%`** stranded child rescue via `cv adopt`. | `cv doctor --repo . --json && python3 tests/eval_continuity_24q.py --distill-cmd 'cv distill'` | Inject dangling symlink in `subagents/` (`cv#41`), `350 KB` heredoc (`cv#43`), and drop `iterations[-1]` restamp: `#tooth` must catch/survive all 3 without aborting or autocompacting on `/resume`. | `5×` `968k` compactions, `88` lost promises, `0.5/24` prose summaries, SQL transcript ban. |
| **`IG-5`** | **Death-Bound Runner ($\mathcal{R}$)** | `259/259` `owner` transitions in **`< 100 ms`**; across `32/32` `kill -9 <runner_pid>` mid-tool trials, child CLI dies in **`<= 50 ms`** with **`0` post-kill API calls**; `sig-control.slice` p99 **`< 50 ms`**. | `cargo test -p sig-runner -- owner_exhaustive_259 death_pact_32_trials control_slice_latency` | Disable `PR_SET_PDEATHSIG` via `ToothMutation::Env`: local mock provider must observe `>= 1` post-kill API request and fail (`ORPHAN_SPEND_DETECTED`). | `6.69s` / 3-call orphan spend on `SIGKILL`, `5s` `disconnect()` bleed, `16–22s` `SCHED_IDLE` stalls. |
| **`IG-6`** | **UID Zero-Secret Sandbox ($\mathcal{R}$)** | `keygate` in `separated` mode (`uid=keygate != uid=sig-worker`, `PR_SET_DUMPABLE=0`, `RLIMIT_CORE=0`); **`0` secret bytes** in worker env/FS/`/proc`; macaroon admission **`< 1.0 ms` p99** (`0` DB RPCs/turn). | `scripts/multiuid-acceptance.sh /usr/local/bin/keygate && cargo test -p keygate-broker -- tooth_echo_guard tooth_own_uid_refused` | Adversarial tool probes `~/.git-credentials`, `~/.codex/auth.json`, `/proc/*/mem` + upstream echoes 16-byte rotated secret across SSE chunks: `0` bytes leaked (`closed_by: withheld`). | `2bd1938c` `.git-credentials` leak, `e2b` inline `auth.json`, `6` raw keys in Deno, `<83 TPS` SQL lock wall. |
| **`IG-7`** | **Frontier & Golden Path ($\mathcal{O}, X$)** | **`100%`** frontier code/spec/test/review; **`0`** `readFileSync` tests; `planted_fault_red <= 0` (`100%` `BIT`); live `:5173` + `sigd` passes external-repo **7-step `ALPHA-01`** + `U=100` @ `2.5 Hz` at **`< 50 ms` WS p95**. | `obb judge check --strict-tests --emit-receipt ig7.json && playwright test e2e/alpha01-golden-path.spec.ts` | (1) Call `Qwen3.7-Plus` with builder macaroon (`ModelNotAllowed`); (2) add `readFileSync('src/App.tsx')` test (`obb lint` rejects); (3) break `/app/projects` (`Playwright` fails `BLANK_ROUTE_VOID`). | `Sonnet 5.5`/`Qwen` cascade, `736` grep tests, `G01/G02` self-only blocks, 22 blank routes, USL collapse. |

**Queue Headroom Proof at Ignition:** At `20 slices/hr` ($\lambda = 1/180\text{ s}^{-1}$), $\tau_{\text{eff}} = 12\text{ s}$ via [cone_receipt.rs](file:///Users/ember/dev/landd/crates/landd-core/src/cone_receipt.rs#L28-L56) transport, and $p_{\text{rework}} = 10\%$, constraint utilization is $\rho = \frac{12 / 180}{0.90} = \mathbf{0.074}$ (`7.4%`), yielding expected queue wait $\mathbb{E}[W_q] < 1\text{ s}$ (`92.6%` burst headroom).

---

## 4. Stage 1 & Stage 2: Onboarding the SIG Mesh & Safe Recursive Self-Evolution

### 4.1 Stage 1: Clean Onboarding of Alif's 4-Node SIG Mesh (`2070`, `4090`, `M4`, `laptop-lite`) + E2B

Once `IG-1..IG-7` are sealed, SIG v2 onboards the 4-node SIG mesh ([LOAD-SHED-00](file:///Users/ember/sig/superintelligent.group/docs/plans/LOAD-SHED-00-gate-slots-and-mesh-offload.md#L99-L109), [sig-mesh.mjs](file:///Users/ember/sig/superintelligent.group/packages/cli/lib/sig-mesh.mjs#L75-L100)) and E2B cloud sandboxes by curing four root-cause hardware/OS bugs from SIG v1:

1. **Curing the NTFS `984–1,031` Worktree & Kernel Pool Leak ([WT-REUSE-00](file:///Users/ember/sig/superintelligent.group/docs/plans/WT-REUSE-00-worktree-pool-reuse.md#L58-L80)):**
   - **Zero worktrees and zero builds on Windows NTFS (`C:\` / `/mnt/c`) ever** (ending SIG v1's `80%` leak rate, `984–1,031` worktree dirs, `131 GB .git`, `63.9s` `sig ws list`, PowerShell CIM scans, `spawn EPERM`, and NTFS nonpaged-pool / Defender handle exhaustion). Alif's Windows 11 PC (`192.168.x.x`) becomes a pure zero-load cockpit running `git2-terminal` ([GIT2-INTEG-00](file:///Users/ember/sig/superintelligent.group/docs/plans/GIT2-INTEG-00-git2-as-the-sig-vcs-and-terminal-substrate.md#L44-L56), `360 Hz` `wgpu` + ConPTY). Mesh worktrees live strictly inside **native Linux `ext4` VHDX volumes** (`/var/lib/sig-pool/slot-00..slot-05`) as fixed-cap recycled slots (`obb broker` CoW / detached-HEAD reset + `refs/sig/slot-return/<slot>/<ts>` safety refs + `O(1)` `(pid, start_time, boot_id)` `/proc` checks), while merge trains compose purely in the object store (`git2` / `git merge-tree`).
2. **Curing WSL `ssh.exe` / `cmd.exe` Stdin Hangs & `8 KB` Mangling ([sig-mesh-transport.mjs](file:///Users/ember/sig/superintelligent.group/packages/cli/lib/sig-mesh-transport.mjs#L61-L85)):**
   - Enable `[boot] systemd=true` and bounded `.wslconfig` RAM on `2070` and `4090`, running **native Linux `sshd` + `tailscaled` + `sig-agentd` (Rust worker daemon) directly inside WSL2**. Every mesh host speaks identical POSIX mTLS/SSH over Tailscale WireGuard—retiring `ssh.exe` $\to$ `cmd.exe` (`8 KB` mangling) $\to$ `wsl.exe` (`-n` + `< NUL` double stdin close, base64 bootstrap frames, `/mnt/c` scp staging, and ScheduledTask `sleep infinity` hacks).
3. **Zero-Secret Mesh/E2B Custody & Authoritative Remote Receipts ([sig-mesh-codex.mjs](file:///Users/ember/sig/superintelligent.group/packages/cli/lib/sig-mesh-codex.mjs#L28-L41)):**
   - Zero `auth.json`, OAuth refresh files, or git PATs ever touch mesh or E2B disks; workers receive git bundles (`refs/mesh/in/<id>`) + short-lived `kgm_` `MacaroonV1` tokens dialing back to `keygate`. Invert `routeBuilderSlot` (**Linux mesh + E2B first, `0` desktop slots**) and sign wire-v2 `ConeReceipt`s inside `bwrap` under a separate `sig-prover` UID (`ObbGrant`), eliminating `150s` local confirming re-runs.

| Mesh / Cloud Target | OS & Capacity Envelope | Stage-1 Role Assignment | Hard Admission & Containment Guard |
| :--- | :--- | :--- | :--- |
| **`sig-desktop-2070`** | 14c, `23 GB` free RAM; **WSL2 Ubuntu 24.04 (`ext4` + `systemd` + `tailscaled`)** | **Primary SIG-Side Linux Builder & `bwrap` Cone Prover:** `4` warm recycled `ext4` slots (`slot-00..03`) + `sig-prover` UID `ObbGrant` signer. | `sig-agents.slice` (`MemoryMax=18G`, `CPUWeight=idle`) below `sig-control.slice` (`CPUWeight=100`); `PR_SET_PDEATHSIG`. |
| **`sig-zephyrus-4090`** | 16c, `~20 GB` free RAM, RTX 4090; **WSL2 Ubuntu 24.04 (`ext4` + `systemd`)** | **Overflow Verifier (`2` slots) + GPU Indexing/Bench Node:** `ast-sweep` / `tree-sitter` indexing, GPU benchmarks, `2` idle frontier builder slots. | **Zero `4B–9B` Qwen drafting**; requires `free_ram >= 8 GiB && gpu_util < 20% && win_hid_idle >= 300s`. |
| **`sig-macbook-air-m4`** | Apple M4 (10c; `0.2 GB` free RAM observed in `LOAD-SHED-00:105`) | **macOS WebKit/Safari Playwright `#tooth` Smoke Target Only:** Cross-browser UI & macOS CLI binary verification. | **Zero builder slots.** Short (<60s) smoke *only* when `memory_pressure == normal && avail_ram >= 4 GiB && ac_power`. |
| **`sig-laptop-lite`** | Intermittent / frequently asleep laptop | **Opportunistic Ephemeral CLI Smoke Only:** Zero persistent slots, zero leases, never on critical path. | `ConnectTimeout=3s`; instantaneously skipped when offline. |
| **`E2B Cloud Pool`** | Firecracker microVMs (`ext4` pre-baked depset rootfs) | **Elastic Burst Builder & Multi-Tenant Customer `Run` Sandbox (`ALPHA-01`):** Absorbs `>6`-slice waves & untrusted external repos. | `PR_SET_PDEATHSIG` guest init, `kgm_` macaroon auth (`0` credential files), `GIT_INDEX_FILE` bundle export. |

---

### 4.2 Stage 2: Safe Recursive Self-Evolution Behind a Frozen Stage-0 Root Gate (`svenvs` Pattern)

When in-system SIG v2 pods propose upgrades to **SIG v2 itself** (`sigd`, `src/`, SQL, or candidate upgrades $B'$ to `obb`/`landd`/`keygate`/`cv`), we enforce the **Two-Ring `svenvs` / `Genealogy` Envelope** ([selfProverScript.sml](file:///Users/ember/dev/svenvs/selfprover/selfProverScript.sml#L10-L35), [obb-judge/src/lib.rs](file:///Users/ember/dev/obebuilder/crates/obb-judge/src/lib.rs#L593-L735)) so an in-system bug or reward-hack can **never** brick the merge train or weaken its own judge:

```mermaid
flowchart TB
    subgraph Ring1["RING 1: Mutable Inhabitant Plane (uid=sig-worker inside bwrap / E2B)"]
        Pod["In-System SIG v2 Frontier Pod (Carbon + Codex + Opus 5.5)"] -->|"Pushes ONLY refs/sig/candidates/<id>"| Cand["Candidate Self-Upgrade Commit C'\n(Edits sigd, UI, SQL, or Proposes Verifier B')"]
    end

    subgraph Ring0["RING 0: Frozen Stage-0 Root (/srv/sig-root, uid=sig-root, Out-of-Reach to Ring 1)"]
        G4["1. G4 Monotone Check (obb-root judge succeed)\nBlocks RefusesRevert, NoBedrock, DropsFloor, LoosensFloor, Stronger"]
        Eval["2. Out-of-Band /private/tmp Evaluation by Pinned obb-root + landd-root\n(Candidate B' NEVER Judges B'!; All #tooth Mutants Must BIT)"]
        Canary["3. 25-Gold / 25-Mutant Corpus Replay + Blue/Green Canary\nBoots sigd-canary.sock for 10 Self-Hosted Slices (<50ms WS p95)"]
        Revert["4. home 10 Watchdog & Atomic Symlink Rollback\nFlips /run/sig/stable.sock to g_{k-1} + Auto revert@1 on Fault"]
    end

    Cand --> G4 --> Eval --> Canary
    Canary -->|"10/10 Canary Green"| Main[("Protected Trunk (refs/heads/main)\nlandd-root pre-receive Requires Ring-0 CustodyEnvelopeV2")]
    Canary -->|"Crash / Regression"| Revert --> Main
    Canary -.->|"Ember or Alif Hardware Ed25519 Signature\n+ Hash-Chained SuccessionRecord"| Succ["Deliberate Ring-0 Root Succession (g_k -> g_{k+1})\nRetains Prior 3 Immutable Generations"]
```

1. **Non-Self-Reference (`cage_not_inhabitant`):** `/srv/sig-root/generations/current/{obb-root,landd-root,keygate-root,cv-root}`, `root-judge.json`, and `0600` keys live on `persvati` (`hbox` hot-standby) under UID **`sig-root`**, inaccessible to Ring-1 `sig-worker` sandboxes. `landd-root pre-receive` rejects any trunk push lacking a `sig-root` `CustodyEnvelopeV2`. **Candidate $B'$ never evaluates $B'$.**
2. **Monotone `G4` Non-Regression (`obb-root judge succeed`):** Edits to `judge.json`, `.obb/teeth.json`, or `landd.toml` must pass `check_succeed(&root_gate, &new_gate, &lob_labels)`: dropping `revert@1` or `home 10` (`RefusesRevert`/`NoBedrock`), dropping any floor/`#tooth` (`DropsFloor`), loosening any numeric cap (`LoosensFloor`), or adding an unlabelled `TrustBase` without cofounder `--lob` (`Stronger`) fails closed.
3. **25-Gold / 25-Sabotage Calibration Replay:** Proposed verifier/train binaries $B'$ must accept **`25/25` gold trees (`0` FP)** AND reject **`25/25` sabotage mutants** (planted `readFileSync` test, vacuous `#tooth`, leaked secret, orphan child, blank `:5173` route) with exact refusal codes (`0` FN).
4. **Blue/Green Canary + `home 10` Auto-Revert:** Candidate `sigd'` boots on `/run/sig/canary.sock` for **10 canary slices** (incl. self-edit round-trip + Playwright `:5173`) before atomic symlink flip. Any crash, RSS breach, or missed heartbeat within 30m flips `/run/sig/stable.sock` back to $g_{k-1}$ in `< 10 ms` and lands `revert@1` (proved conflict-free by `home 10` `git merge-tree`).
5. **Cofounder-Signed Root Succession (`genealogy_sound`):** Promoting $g_k \to g_{k+1}$ in `/srv/sig-root/` requires green corpus + `IG-1..IG-7` receipts, a hash-chained `SuccessionRecord`, and a detached hardware/1Password Ed25519 signature from **Ember or Alif**, retaining $g_{k-3..k-1}$ immutable on disk.

### 4.3 Three Cybernetic Governors That Compound Capability Instead of Bureaucracy

1. **`>= 75%` Product-Ratio Floor:** Over every 50-commit window, `>= 75%` of commits must either deliver product paths (`crates/sigd/`, `src/`, `supabase/schemas/`, `packages/sdk*`) or execute **net-LOC-negative deletion**; `> 25%` internal commits blocks Type-2 quests and triggers `Reground` ([PROCESS.md](file:///Users/ember/dev/obebuilder/PROCESS.md#L51-L53)).
2. **Anti-`Scar` & `<= 5` Active Plans (`Q5` + `/parsimony-closeout`):** Replacements delete predecessors in the same commit (`0` `?legacy=true`, `0` switched-off islands, `0` `*V2` twins); `docs/plans/` is hard-capped at `<= 5` live files (`<= 1,500` lines).
3. **Continuous Shipping Ceiling (`build/hot <= 25` Commits / `<= 24h` Ahead of `main`):** `landd-root` halts non-release feature intake if `build/hot` drifts `> 25` commits or `> 24h` ahead of `main`, forcing self-evolution to compound against real users on the Golden Path.

---

## 5. Phase Transition Summary (`Stage 0 -> Stage 1 -> Stage 2`)

| Phase | Execution Substrate | Mutable vs. Frozen Boundary | Gate to Advance |
| :--- | :--- | :--- | :--- |
| **Stage 0: Bootstrap** *(Days 1–7)* | `Mac` (`Carbon`, `cv v0.20`, `tokeman`, `Playwright`) + `hbox`/`bb2` (`swarm-build`, `Codex`, `Opus 5.5`) + `persvati` (`landd` `bwrap` + USL bench). **0% SIG v1 / NTFS.** | **Frozen:** `obb`, `landd`, `keygate`, `cv v0.20`.<br>**Built:** `sigd` + Room Actors, `<105k` UI, `32` SQL tables + 2-table ledger, `ALPHA-01`. | **All 7 Ignition Criteria (`IG-1..IG-7`) GREEN** over 48h / `>= 50` slices + signed `IgnitionReceipt`. |
| **Stage 1: Mesh & Dogfood** *(Week 2)* | SIG v2 pods (`owner` + `codex` pools) across `persvati`, `hbox`, `bb2`, `2070-wsl` (`ext4`), `4090-wsl` (`ext4`), `M4` (smoke), & `E2B`. Alif PC = `git2-terminal`. | **Frozen (`Ring 0` `/srv/sig-root`):** `obb-root`, `landd-root`, `keygate-root`, `cv-root`, `root-judge.json`.<br>**Mutable (`Ring 1`):** SIG v2 product slices. | `100` self-hosted slices at $\rho < 0.15$, `>= 75%` product share, `0` leaks, `0` orphans, `0` blank routes. |
| **Stage 2: Self-Evolution** *(Week 3+)* | Full hybrid SIG v2 swarm proposing product features and substrate/verifier upgrades $B'$. | **Guarded by `Ring 0` (`svenvs` Law):** $B'$ checked out-of-band by `Ring 0` (`G4` + `25/25` Gold/Mutant + 10-slice canary + `home 10`). `Ring 0` updates *only* via Ember/Alif Ed25519 sig. | Sub-15s landings, `<50ms` `1,000`-user rooms, monotone `#tooth` growth, zero meta-slop drift. |
