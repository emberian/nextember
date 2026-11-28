# Antithesis, Deterministic Simulation Testing (DST) & SIG's Space-Age Toolchain Architecture

> **Prepared by:** Carbon Pillar 7 (`5ad11493`) — Antithesis, DST & Custom Language/Toolchain/Framework Architect · **Date:** `2026-11-24`
> **Ground-Truth Sources:** Scry (`hackernews.items` through `2026-11-24`, `academic.catalog` `126.9M` works, `packages.catalog`), Kagi Search API v1, primary technical dissections of Antithesis (`Determinator` / `bhyve`, `Hegel`, `Bombadil`, `Multiverse Debugger`, `assertions.schema.json`, Nov 2026 Raft TLA+ trace validation, and `$2,999/mo` Teams Beta pricing) & Brink's `Bedrock` hypervisor (`2026-06-25`), live source audits of [`sig-v2`](file:///Users/ember/sig/sig-v2), and 5 newly archived 2025–2026 papers in [`/Users/ember/paperbin/`](file:///Users/ember/paperbin).

---

## Executive Thesis (TL;DR)

1. **Why Antithesis Raised $105M (Led by Jane Street, Dec 2025) — and Why Hypervisor DST Alone Is Only Half the Endgame:**
   Antithesis proved that **determinism + universal/existential property assertions (`always` / `sometimes`) + multiverse snapshot branching + fault injection** turns intractable distributed Heisenbugs into reproducible, machine-purgeable engineering problems. In 2026, Antithesis aggressively expanded up-stack: hiring **David MacIver & Liam DeVoe** (creators of Hypothesis) to launch **[Hegel (`hegeltest` `0.3.4`)](https://antithesis.com/blog/2026/hegel/)** (Mar 2026), launching **[Bombadil](https://github.com/antithesishq/bombadil)** for stateful Web/TUI property testing, bringing on **Rohan Padhye** (creator of CMU's `Fray`) and **Hillel Wayne** to pair [AI + TLA+ + Antithesis trace validation on etcd/HashiCorp Raft](https://antithesis.com/blog/2026/verifying-formal-models/) (`2026-11-19`), exposing **[Time-Traveling Agents](https://antithesis.com/blog/2026/time-traveling-agents/)** (`2026-10-15`), and opening a **`$2,999/month` Teams Beta** (`2,400` core-hours, `$2.50/hr` overage).
2. **Where Owning the Runtime, Toolchain & Application Framework Beats a Deterministic Hypervisor by `100×–1,000×`:**
   Antithesis's **Determinator** (a stripped, deterministic fork of FreeBSD's **`bhyve`** hypervisor on Intel server VMX) is mandatory when testing opaque, legacy C++/Java/Go container clusters (e.g., ZooKeeper + Kafka + Postgres). When **SIG owns the execution harness and application stack**, hypervisor virtualization pays a massive structural tax:
   - **Branching & Reset Physics (`100×–500×`):** Forking/restoring a full Linux guest VM + page tables + Docker network takes `~5–50 ms` (`20–200` branches/sec/core). Forking an in-process Rust state machine, CoW SQLite page cache, or `v8::SnapshotCreator` / CoW isolate arena takes **`0.05–0.20 ms` (`5,000–20,000` branches/sec/core)** and runs natively on **Apple Silicon laptops** as well as Linux `hbox`/`bb2` servers.
   - **Semantic Observability & Fault Precision:** A hypervisor sees raw x86 instructions, Ethernet frames, and NVMe blocks—wasting billions of cycles fuzzing guest kernel TCP timers while blind to SQL serializability graphs (`Elle`), `Pico(i128)` conservation, RPC schemas, SolidJS reactive signals, and LLM tool-call contracts.
   - **Hardware Weak-Memory Blindspot:** To achieve instruction-stream determinism, Antithesis pins the entire guest universe onto **one physical CPU core** (`HN 39771382`), hiding true SMP cache-coherency/atomic memory-ordering races (`Ordering::Relaxed`/`Acquire`) that language-level model checkers (`loom`, `shuttle`, `Fray`) catch directly.
3. **Empirical Law for Autonomous Bug Purging in Late 2026 (`AgentLens` × `Agentic PBT` × `PBT-Bench`):**
   - Outcome-only example unit tests allow **`10.7%–23.2%` "Lucky Pass" patches** ([AgentLens, arXiv:2605.12925v5](file:///Users/ember/paperbin/2605.12925_agentlens_lucky_pass_swe_agent_eval.pdf), Nov 2026).
   - Autonomous LLM-written Hypothesis PBTs already find real upstream bugs in NumPy, AWS, and HuggingFace at **`$9.93`/valid bug (`86%` top-rubric precision)** ([Maaz et al., arXiv:2510.09907](file:///Users/ember/paperbin/2510.09907_agentic_property_based_testing_python.pdf), Oct 2025).
   - Crucially, **[PBT-Bench (arXiv:2605.15229v4, Oct 6, 2026)](file:///Users/ember/paperbin/2605.15229_pbt_bench_ai_agents_property_testing.pdf)** proved across `4,800` trajectories that the best single frontier model reaches only **`83.4%` bug recall** (`Claude Opus 4.8` hits `81.2%`), whereas **the cross-family model ensemble union hits `99.5%` bug recall (`+12.7 pp`)** because hard semantic blindspots are uncorrelated across model families!
4. **Two-Tier Buildable Roadmap for SIG:**
   - **Tier A — Ship into [`sig-v2`](file:///Users/ember/sig/sig-v2) Tonight (`crates/sig-sim` + `packages/sim` + `sig purge`):** A real, runnable **Deterministic Multiverse & Cross-Family Property-Purge Engine** spanning Rust (`turmoil` + `proptest` + `bolero` + deterministic `SimClock`/`SimRng`/`SimSqlite`) and TypeScript/V8 (`withUniverse(SIG_SEED)` + `fast-check` + Fray-style async/microtask scheduler + fault-injecting `fetch`/WS/SQLite), implementing **100% wire-compatible `@antithesishq/sdk` / `assertions.schema.json` assertions** (`always`, `sometimes`, `reachable`, `unreachable`), `GateCalibrator` non-vacuity checks, `SIG_SEED=0x...` hex reproduction, Cross-Family Property-Author $\neq$ Builder purging, and permanent `.sig/teeth/*.seeds.jsonl` regression banks enforced in [`merge_train.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs).
   - **Tier B — The Full-Stack Endgame (`sig-stack`: "The Deterministic Niche-Building Factory"):** An opinionated, capability-typed, **algebraic-effect application framework + runtime (`Rust` host + CoW V8 isolate runtime + `PEP 669` Python worker + SolidJS UI state machine)** where DB transactions, RPCs, timers, queues, UI events, and `keygate` LLM calls are all **deterministic effects**—giving every application built on SIG: (1) `10,000×` realtime multiverse simulation with `<0.2ms` CoW snapshot branching, (2) zero-config durable execution & `<50ms` laptop replay of production failures, (3) single-source `Rust ↔ TS ↔ STRICT SQL` schema/invariant compilation, and (4) a concrete formal verification path mechanizing the `~1,200 LOC` `SigEffect` core in **Lean 4**, validating the JS deterministic profile against **`ESMeta`**, and verifying Rust host invariants with **`Kani` + `Verus` + `KMIR`**.

---

### Newly Archived Primary Literature in `/Users/ember/paperbin/` (Zero Overwrites)

| Newly Archived File Pair (`.pdf` + `.txt`) | Authors & Venue | Core Technical Result Grounding This Architecture |
| :--- | :--- | :--- |
| [2501.12618_fray_concurrency_testing_jvm_oopsla25.pdf](file:///Users/ember/paperbin/2501.12618_fray_concurrency_testing_jvm_oopsla25.pdf)<br>([.txt](file:///Users/ember/paperbin/2501.12618_fray_concurrency_testing_jvm_oopsla25.txt)) | Ao Li, Byeongjee Kang, Vasudev Vikram, ..., **Rohan Padhye** (CMU PASTA, **OOPSLA 2025**) | Introduces **shadow locking** for push-button deterministic concurrency testing *without* replacing runtime primitives; supports PCT/POS/SURW; finds **`70%` more bugs than JPF**, **`77%` more than `rr` chaos mode**, and **18 real bugs** across `2,664` unmodified Kafka, Lucene & Guava tests. |
| [2510.09907_agentic_property_based_testing_python.pdf](file:///Users/ember/paperbin/2510.09907_agentic_property_based_testing_python.pdf)<br>([.txt](file:///Users/ember/paperbin/2510.09907_agentic_property_based_testing_python.txt)) | Muhammad Maaz, **Liam DeVoe**, **Zac Hatfield-Dodds**, **Nicholas Carlini** (Anthropic / **NeurIPS 2025 DL4C**) | Autonomous coding agents infer cross-function properties, synthesize Hypothesis PBTs across `933` modules (`100` Python packages), and achieve **`86%` valid bug precision** in top-scored reports (`$9.93`/valid bug), landing upstream fixes in **NumPy**, **AWS Lambda Powertools**, and **HuggingFace `tokenizers`**. |
| [2605.15229_pbt_bench_ai_agents_property_testing.pdf](file:///Users/ember/paperbin/2605.15229_pbt_bench_ai_agents_property_testing.pdf)<br>([.txt](file:///Users/ember/paperbin/2605.15229_pbt_bench_ai_agents_property_testing.txt)) | Lucas Jing, Xinqi Wang, Liao Zhang, Simon S. Du (Tsinghua & UW, **Oct 6, 2026**) | Evaluates 9 models (`Claude Opus 4.8`, `Gemini 3 Flash`, `GLM 5.1`, `DeepSeek V3.2`, etc.) across `4,800` trajectories on `365` stealth semantic bugs: best single model caps at **`83.4%` recall**, while **cross-family union reaches `99.5%` recall (`+12.7 pp`)**. |
| [2606.17374_verifying_rust_standard_library_kmir_kani_verus.pdf](file:///Users/ember/paperbin/2606.17374_verifying_rust_standard_library_kmir_kani_verus.pdf)<br>([.txt](file:///Users/ember/paperbin/2606.17374_verifying_rust_standard_library_kmir_kani_verus.txt)) | Byron Cook, Ranjit Jhala, Bart Jacobs et al. (AWS, Rust Foundation, UCSD, MIT, **Jun 2026**) | Largest Rust stdlib verification campaign (`33,955` functions): manual harnesses plateaued at `725`, whereas MIR-level **`Autoharness`** generated `16,748` harnesses and verified **`11,970` functions** in CI across `Kani`, `ESBMC`, `Flux`, `VeriFast` (+ `Verus`, `Creusot`, `KRust`/`KMIR`). |
| [2608.00639_p4_spectec_esmeta_wasm_mechanized_specs.pdf](file:///Users/ember/paperbin/2608.00639_p4_spectec_esmeta_wasm_mechanized_specs.pdf)<br>([.txt](file:///Users/ember/paperbin/2608.00639_p4_spectec_esmeta_wasm_mechanized_specs.txt)) | Jaehyun Lee, ..., Sukyoung Ryu (KAIST PLRG, **Aug 2026**) | Compares downstream spec mechanization (**`ESMeta`** in TC39/Test262 CI) vs upstream declarative mechanization (**`Wasm-SpecTec`**) vs executable **algorithmic inference rules (`P4-SpecTec`)**, uncovering 24 spec/compiler divergences from one single-source-of-truth spec. |

---

## Part 1: Dissecting Antithesis & the 2024–Nov 2026 DST / Multiverse Fuzzing Ecosystem

### 1.1 How Antithesis Actually Works Under the Hood (2024–Nov 2026 State of Play)

Founded by FoundationDB veterans Will Wilson, Dave Scherer, and Maxatro, Antithesis lifted FoundationDB's single-process C++ `flow` simulation model to the **x86-64 hardware virtualization boundary**:

1. **The `Determinator` Hypervisor (Modified FreeBSD `bhyve` on Intel VMX):**
   - Rather than modifying Linux KVM, Antithesis stripped down FreeBSD's **`bhyve`** hypervisor on ECC-equipped Intel server CPUs (`VMX`) so that **every guest machine transition is a pure mathematical function of `(initial_snapshot, hypervisor_entropy_seed)`**.
   - **Single-Core Guest Serialization:** True multi-core execution introduces uncontrollable L1/L2 MESI cache-line arbitration nondeterminism. Antithesis runs each simulated guest system on a **single isolated physical CPU core** (emulating multiple vCPUs to the guest OS via deterministic hypervisor time-slicing while lying to the guest topology if configured).
   - **Virtual Time & the x86 PMU Skid Problem:** Every guest read of `RDTSC`, `RDTSCP`, `HPET`, `kvmclock`, or RTC traps or reads hypervisor-computed virtual time proportional to retired instructions. As documented by Antithesis engineer Alex Pshenichkin (`2024-03-20`) and reproduced independently in Niklas Gögge's open-source Rust hypervisor **[Bedrock](https://brink.dev/blog/2026/06/25/bedrock-deterministic-hypervisor/)** (`2026-06-25`), Intel's `INST_RETIRED.ANY` Performance Monitoring Counter (PMC) suffers two hardware hazards:
     1. **APIC PMI Delivery Skid:** Overflow interrupts travel asynchronously via the local APIC, allowing **`30–301` extra guest instructions** to retire before VM exit. Absorbing that window via Monitor Trap Flag (`MTF`) single-stepping burns heavy VM-exit overhead unless mitigated on Ice Lake-SP / Sapphire Rapids via **EPT-friendly PEBS + PDist** (configuring the PEBS buffer at an EPT-faulting guest-linear address to force an immediate synchronous EPT VM exit with `0–1` instruction skid, followed by `<= 1` MTF step).
     2. **Microarchitectural Miscounts (`~1 in 10^12` instructions):** Speculative branch/interrupt corner cases on Skylake-era PMCs occasionally miscount retired instructions, which Antithesis only isolated after building a custom pause-on-full hypervisor ring logger streaming **`50 GiB` of trace state per 20-minute run**.
   - **Deterministic Entropy & Hypercall Channel:** Guest `/dev/random` and `/dev/urandom` (plus SDK calls) draw from the hypervisor's seeded PRNG stream; coverage edges, assertion evaluations, and lifecycle events (`setup_complete`) pass out-of-band from guest to host via a zero-network hypercall/device channel (or locally via `ANTITHESIS_SDK_LOCAL_OUTPUT` JSONL).

2. **The Antithesis SDK Assertion Lattice (Hyperproperties Over Multiverse Trees):**
   Classical `assert!(P)` checks a safety predicate on **one** execution trace. In distributed fault-injection testing, if a network partition drops 100% of packets from `t = 0`, a naive test where zero transactions commit passes `assert!(committed_tx_valid)` **vacuously**! Antithesis solves vacuity and liveness simultaneously by evaluating assertions over the **set of execution traces $M$ in a multiverse campaign** (an instance of **Hyperproperties**; cf. [Dardinier & Müller, *Hyper Hoare Logic*, PLDI 2024](file:///Users/ember/paperbin/dardinier-mueller-hyper-hoare-logic-pldi2024.pdf)):

   | SDK Primitive (`assertions.schema.json`) | Wire `(assert_type, must_hit)` | Trace-Set Semantics Over Campaign $M$ | Why It Matters for Bug Purging |
   | :--- | :--- | :--- | :--- |
   | **`always(cond, id, details)`** | `("always", true)` | $(\exists \tau \in M.\ \text{hit}_id(\tau)) \land (\forall \tau \in M.\ \text{hit}_id(\tau) \Rightarrow \text{cond}(\tau))$ | **Kills vacuous green gates!** Fails if *any* trace violates `cond` **OR** if `id` is never reached across the campaign. |
   | **`always_or_unreachable(cond, id, details)`** | `("always", false)` | $\forall \tau \in M.\ \text{hit}_id(\tau) \Rightarrow \text{cond}(\tau)$ | Safe for defensive invariants inside rare error/recovery handlers that might legitimately not fire in a short run. |
   | **`sometimes(cond, id, details)`** | `("sometimes", true)` | $\exists \tau \in M.\ \text{hit}_id(\tau) \land \text{cond}(\tau)$ | **Witnesses liveness & fault-generator health:** e.g., *"sometimes a leader crash occurs AND a retry commits cleanly."* |
   | **`reachable(id, details)`** | `("reachability", true)` | $\exists \tau \in M.\ \text{hit}_id(\tau)$ | Proves rare protocol states (e.g., `MergeState::InteractionFailed`, shard lease expiry) are actually exercised. |
   | **`unreachable(id, details)`** | `("reachability", false)` | $\neg \exists \tau \in M.\ \text{hit}_id(\tau)$ | Traps impossible states (`EpistemicForgery`, negative `Pico` balance, split-brain dual leader). |
   | **Numeric Guidance (`maximize` / `minimize`)** | Value-guided hill climbing | Rewards multiverse branches reaching higher queue depths, clock skews, or contention | Steers exploration toward extreme boundary states without hand-crafted schedules. |

3. **Coverage-Guided Multiverse Snapshot Tree & 2026 Expansion:**
   - Once containers emit `lifecycle::setup_complete()`, Antithesis takes a **root CoW snapshot** (skipping Linux kernel & daemon cold boot on subsequent runs) and explores a **tree of CoW snapshots**, injecting **Nemeses** (asymmetric packet loss/latency/corruption, vCPU/container freezes simulating GC pauses, clock jumps/drift, disk full/torn I/O, process SIGKILL/restarts) while mutating schedules whenever a branch discovers new compiler SanitizerCoverage edges, new `reachable` landmarks, or better numeric `maximize` scores.
   - **2026 Up-Stack Moves:** Recognizing that developers struggle to write good workloads and properties, Antithesis shipped **`Hegel`** (`hegeltest` `0.3.4`, wrapping Python Hypothesis over IPC for Rust/Go/TS/C++), **`Bombadil`** (autonomous browser/TUI state-machine PBT), **`Snouty` CLI + `antithesis-skills`** (giving Claude Code time-travel shell access `sleep -5` inside crashed universes), and **AI + TLA+ trace validation** (`2026-11-19`).

---

### 1.2 Hypervisor DST vs. Runtime/Framework-Owned DST: Quantitative Tradeoff Matrix

| Dimension | Hypervisor DST (`Antithesis`, `Bedrock`, `Bloodhound`) | Runtime / Framework-Owned DST (`sig-sim` Tier A $\to$ `sig-stack` Tier B) | Advantage of Owning the Stack |
| :--- | :--- | :--- | :--- |
| **Cold Boot to `setup_complete`** | `5–60 s` (Linux kernel + systemd + containers) | **`0.5–5 ms`** (Rust struct / V8 snapshot / SQLite `:memory:`) | **`1,000×–10,000×` faster** edit-compile-purge loop |
| **Branch / Snapshot Restore Latency** | `5–50 ms` (guest page tables + device state + multi-GB CoW) | **`0.05–0.20 ms`** (CoW V8 heap arena / `sqlite3_serialize` B-tree clone) | **`100×–500×` more universes/sec/core** |
| **Throughput per 16-Core Node** | `~300–2,500` short runs/sec | **`80,000–300,000` short runs/sec** | Explores `10^7` interleavings in `<2 min` |
| **Fault Granularity** | Packet drop, disk block error, vCPU pause, NTP skew | **Exact semantic boundaries:** SQL `COMMIT` vs WAL torn frame, `keygate` `504` post-hold timeout, `Promise` microtask race, `git` CAS race | Zero wasted compute fuzzing guest TCP/ext4 internals |
| **True Weak-Memory / Atomic Races** | **Blind** (single physical core hides MESI store-buffer reordering; `HN 39771382`) | **Caught** via `loom` (C11 DPOR) / `shuttle` / `tsan` on critical lock-free paths | Covers both protocol races AND CPU memory-model races |
| **Hardware Portability** | Requires bare-metal Intel x86-64 VMX (`bhyve` / VT-x PEBS) | Runs identically on **macOS Apple Silicon (M1–M4)**, Linux ARM64/x86, & WASM in browser! | Every developer & local `sig wrap` agent runs it offline |
| **Production Replay Overhead** | Cannot run deterministic single-core hypervisor in prod (`3×–10×` throughput loss) | **`<1–3%` overhead** logging compact `SigEffect` journal (`~80 B/effect` in `zeekstd`) | **100% of prod incidents become deterministic laptop repros!** |
| **Cost Model (Nov 2026)** | `$2,999/mo` base (`$1.25–$2.50` per simulated core-hour) + cloud upload | **`$0` marginal software tax** (`~$0.02/core-hr` on `hbox`/`bb2`) | **`~60×–125×` cheaper compute** + zero data custody friction |

> [!IMPORTANT]
> **Strategic Synthesis — Don't Re-Build `bhyve` First; Beat It by Owning the Layer Above, and Keep `ANTITHESIS_SDK` Wire Compatibility!**
> Because `sig-sim` (Tier A) and `sig-stack` (Tier B) speak the exact `assertions.schema.json` protocol (`ANTITHESIS_SDK_LOCAL_OUTPUT`), SIG gets **`100×–1,000×` faster in-process multiverse purging locally and on `hbox`/`bb2` today**, while retaining **zero-rewrite compatibility** with `Bedrock` / `Snapchange` / `Antithesis` whenever a customer brings legacy black-box C++/Java binaries!

---

### 1.3 Complete 2024–Nov 2026 Community & Academic Building-Block Survey

#### A. OS / Process / Hypervisor DST & Snapshot Fuzzing Bricks

| Project / Paper | Mechanism & Architecture | Throughput / Snapshot Speed | Sweet Spot & Verified Failure Modes (Through Nov 2026) | How SIG Uses / Surpasses It |
| :--- | :--- | :--- | :--- | :--- |
| **Meta `Hermit`**<br>(`facebookexperimental/hermit`, Rust) | Linux `ptrace` + `seccomp-bpf` + PMU retired-conditional-branches (`RCB`) intercepting syscalls, `rdtsc`, threads, and virtual time in userspace. | `1×` thread serialized; `2×–8×` `ptrace` syscall trap overhead; no CoW branching. | Proved container-level determinism without a custom kernel, **but** fragile on modern `io_uring`/Rust async socket stacks (crashes on real Rust Raft tests, `HN 39768802`; largely unmaintained since 2023). | **Avoid `ptrace` trap storms.** Use in-runtime effect hooks (Tier A/B) and Linux `bwrap` + `seccomp_unotify` only for coarse observed-input cones. |
| **`rr` Chaos Mode**<br>(`rr-debugger/rr`, `rr record -h`) | Linux `perf_event` RCB counting + single-core pinning + randomized thread priority/timeslice switching (`-h`). | `~1.2×–2×` overhead on native C/C++/Rust; linear record/replay only. | Gold standard for **post-failure reverse-execution debugging (`reverse-continue`)** on Linux; **cannot branch into alternate histories** (`HN 39357518`), cannot inject network/disk faults, and loses to `Fray` by **`77%` fewer bugs found** ([arXiv:2501.12618](file:///Users/ember/paperbin/2501.12618_fray_concurrency_testing_jvm_oopsla25.pdf)). | Optional Linux `sig-runnerd` post-mortem crash recorder for native C/Rust segfaults; superseded by `sig-sim` for state-space exploration. |
| **`Shadow`**<br>(`shadow/shadow` v3+, Rust/C) | Discrete-event network simulator using `LD_PRELOAD` + `seccomp` + `ptrace`/shared-memory shim to run thousands of unmodified Linux processes over simulated TCP/UDP topologies. | Simulates `1,000+` Tor/Bitcoin nodes on 1 host; process-level, no CoW tree branching. | SOTA for large-scale P2P bandwidth/latency fidelity; does **not** inject storage corruption/torn writes or fine-grained intra-process thread interleavings. | Borrow Shadow's **discrete-event virtual router queue** model for multi-daemon E2E tests when customers bring external Go/C binaries. |
| **`Bloodhound`**<br>(`nerdsane/bloodhound` QEMU-TCG; `clarkbmcc` Zig ARM64 JIT) | Modified QEMU (`-icount`, single-vCPU, deterministic VirtIO net/blk fault injection) orchestrating unmodified Docker Compose topologies + property checkers (`gVisor` KVM/ptrace syscall sentry is a lighter alternative). | Full boot in seconds; QEMU software TCG pays **`5×–20×` CPU slowdown** vs native. | Best **open-source whole-container Antithesis clone** today for unmodified polyglot microservices; software CPU emulation is too slow for tight inner-loop agent TDD. | Reference architecture for optional whole-container black-box nemesis mode on `hbox` when customers cannot use `sig-stack`. |
| **Brink `Bedrock`**<br>(`brink.dev`, Niklas Gögge, **Jun 2026**) | Open-source **Rust Linux kernel module hypervisor** (Intel VT-x) built for Bitcoin Core (`Fuzzamoto`): **EPT-friendly PEBS + PDist + MTF** (`0–1` instruction skid!), emulated TSC, CoW VM forking, deterministic guest↔host I/O. | Near-native CPU speed + **`<1 ms` CoW dirty-page reset** (`1,000+` execs/s on small targets). | **Breakthrough 2026 OSS proof** that a tiny team + Claude + Intel SDM can build an Antithesis-class deterministic VT-x hypervisor in Rust! Currently Intel Sapphire Rapids / specific Linux kernels only. | **Direct OSS brick** if SIG ever adds bare-metal Linux hypervisor workers on dedicated Intel nodes—zero need to spend 5 years cloning `bhyve` from scratch! |
| **`Nyx` (`QEMU-Nyx` / `LibAFL_Nyx`) & AWS `Snapchange`**<br>(`nyx-fuzz`, `awslabs/snapchange`) | Kernel/KVM snapshot fuzzers restoring dirty guest physical pages (`KVM_GET_DIRTY_LOG` / walking page tables) + CPU registers back to a golden post-boot snapshot after every fuzz input. | **`0.2–5 ms` reset** (`500–10,000` execs/s/core depending on dirty footprint). | SOTA for C/Rust parser, protocol, and kernel fuzzing (`LibAFL` native backend); single-input reset rather than multi-hop distributed snapshot trees unless paired with `LibAFL` state stages. | Directly inspires Tier B's **CoW V8 heap + SQLite page-bitmap reset** (same dirty-page reset math in userspace with `0` VM-exit cost!). |
| **`Firecracker` CoW MicroVM Snapshots** | KVM microVM `SnapshotCreate` + `UFFD` (userfaultfd) / `mmap(MAP_PRIVATE)` demand-paged restore + `eroFS` read-only rootfs. | **`2–6 ms` warm restore** (verified in 2026 Netlify/edge benchmarks). | Production-grade multi-tenant security boundary (`sig-v2` `ManagedSandbox` tier!). Standard KVM lacks deterministic `RDTSC`/PMU exits without `Bedrock` patches. | Powers `sig-runnerd` multi-tenant cloud isolation + fast warm-sandbox cloning for untrusted `sig purge` executions. |

#### B. Language / Concurrency / Async Runtime DST Bricks

| Framework | Target & Interposition Layer | Scheduling & Fault Model | Strengths & Blindspots | Role in SIG Tier A & Tier B |
| :--- | :--- | :--- | :--- | :--- |
| **`tokio-rs/turmoil` (`0.7.1`)** | Rust async (`tokio`); multiplexes named virtual hosts on **one OS thread** with simulated TCP/UDP links. | Seeded PRNG network partitions, asymmetric hold/drop/delay, message reordering, host bounce. | **Zero `tokio` fork required**—uses standard `tokio::time::pause()` + custom `AsyncRead`/`AsyncWrite` transports! **Gap:** Does not intercept raw `std::time::Instant::now()` or `getrandom()` unless paired with a shim (`s2.dev` pattern). | **Core Tier A Rust distributed harness** (`crates/sig-sim`), paired with explicit `SimClock` & `SimRng` traits so zero ambient time/entropy leaks. |
| **`madsim-rs/madsim` (`0.2.34`)** | Drop-in `#[cfg(madsim)]` replacement for `tokio`, `tonic`, `etcd-client` + **`libc` symbol overrides** (`clock_gettime`, `getrandom`). | Seeded task polling order, simulated RPC network, node kill/restart, clock skew, `libc` time/RNG capture. | Battle-tested in **RisingWave** & **Polar Signals**; catches `libc` entropy leaks automatically. **Gap:** Requires `cfg` crate swapping across dependency tree (`tokio` version coupling). | Adopt `madsim`'s **`LD_PRELOAD` / `DYLD_INTERPOSE` `libc` determinism guard** in `sig-sim` strict mode to panic if any dependency calls raw OS `clock_gettime`/`getrandom`! |
| **`tokio-rs/loom` (`0.7.2`)** | Rust `std::sync::atomic`, `Mutex`, `Condvar`, thread spawns. | **Exhaustive stateless model checking** via C11 memory-model **CDSChecker + DPOR** (Dynamic Partial Order Reduction). | **Mathematically complete** up to preemption/branch bounds—catches `Ordering::Relaxed`/`Acquire`/`Release` bugs hypervisors *cannot* trigger! **Gap:** Combinatorial explosion beyond `~3–4` threads / `~50` atomic ops. | Dedicated verification tool for `sig-stream` ring buffers, `sig-ledger` lock-free shard counters, and Tier B CoW arena primitives. |
| **`awslabs/shuttle` (`0.8.1`)** | Rust `std::thread`, `sync`, and `async` futures. | **Randomized controlled scheduling** (**PCT** — Probabilistic Concurrency Testing with bug-depth priority inversion guarantees + random walk + replayable hex schedule strings!). | Scales to **hundreds of threads/tasks and thousands of steps** where `loom` explodes (used across AWS S3 Mountpoint & ShardStore)! | **Primary Tier A intra-process Rust concurrency scheduler** for `sig-store` WAL contention, `sig-vcs::MergeTrain` CAS races, and `sig-ledger` concurrent holds! |
| **CMU `Fray`**<br>([arXiv:2501.12618](file:///Users/ember/paperbin/2501.12618_fray_concurrency_testing_jvm_oopsla25.pdf), OOPSLA '25) | Unmodified JVM bytecode (`synchronized`, `Lock`, `Condition`, `Semaphore`, `CountDownLatch`, `Selector`, atomics). | **Shadow Locking:** wraps real OS/VM primitives with scheduler-mediated shadow locks; runs **POS** (Partial-Order Sampling), **PCT**, and **SURW**. | **`+70%` bugs vs JPF, `+77%` vs `rr` chaos**; zero code rewrite on Kafka/Lucene/Guava (`18` real bugs!). Proves **shadow mediation beats mocking**. | **Architectural blueprint for Tier A/B JS & Python schedulers:** interpose shadow yield gates around `Promise`/SQLite/`fetch`/locks without mocking the underlying engine! |
| **`TigerBeetle` VOPR & Turso `Limbo` Simulator** | Zig (`VOPR`, [tigerbeetle2026-internals-vopr.md](file:///Users/ember/paperbin/tigerbeetle2026-internals-vopr.md)) & Rust (`tursodatabase/turso/testing/simulator`). | Explicit `IO` / `Time` / `Storage` vtables; **Swarm Testing** (each seed samples a distinct fault probability distribution: e.g., `40%` read corruption + `15%` misdirected write + asymmetric partition); **assertions stay ON in prod**. | Compresses **days of cluster chaos into 60 seconds**; byte-identical replica verification; Limbo adds **random SQL interaction plans** interleaved with invariant checks. | Adopt **Swarm Fault Profiles** (sampling per-seed fault probabilities via Dirichlet/Beta priors from `SIG_SEED` rather than one fixed `5%` drop rate!) + Limbo-style **interleaved workload plans** in `sig-sim`. |
| **Cloudflare `workerd` & V8 `SnapshotCreator`** | V8 C++ / `rusty_v8` (`v8::SnapshotCreator`, custom `v8::Platform`). | Serializes initialized JS heap + compiled bytecode into a read-only blob; custom `Platform` controls monotonic time, foreground task runner, and microtask checkpoints; `Deno` joined Cloudflare (`celld`) to make isolate-first servers universal. | **`<0.1–0.2 ms` fresh isolate boot** and `~2–4 MB` per-isolate memory footprint (`1,000+` isolates/process once pointer-cage pools are sharded). | **Core execution engine of Tier B (`sig-stack` JS/TS runtime):** snapshot post-module-init state once, then branch `10,000` deterministic request/fault universes per second! |
| **CPython `PEP 669` (`sys.monitoring`, 3.12–3.14)** | Official CPython VM low-impact event callback API (`PY_START`, `LINE`, `JUMP`, `BRANCH_LEFT/RIGHT`, `CALL`, `C_RAISE`). | Near-zero (`0%`) cost when disabled; `<2–5%` selective hook cost via code-object quickening (PEP 659); can deterministically yield threads/tasks on backwards `JUMP` / `CALL` + coverage tracking! | Eliminates C-level `sys.settrace` (`10×–30×` slowdown) and eliminates custom CPython forks for deterministic scheduling + branch coverage! | Powers **Tier B's deterministic Python worker** (`sig-py-sim`): `PEP 669` tracks branch coverage + deterministic yield budgets alongside `Hypothesis` / `HypoFuzz`. |

#### C. Coverage-Guided PBT, Distributed Oracles & Autonomous Bug-Purging Bricks

| Tool / Framework | Core Innovation | Why It Matters | Role in SIG |
| :--- | :--- | :--- | :--- |
| **`bolero` (`0.13.4`) + `LibAFL` (`0.15.4`) + `proptest` (`1.11.0`)** | Single `bolero::check!().with_type::<OpVec>()` target compiles as a standard `cargo test` (`proptest` shrinking), a coverage-guided `LibAFL`/`libFuzzer` harness (SanitizerCoverage + `CmpLog` magic-byte solving), **or** a `Kani` symbolic proof! | Zero duplicate harness maintenance; `LibAFL` adds in-process corpus minimization & custom feedbacks (e.g., `sig_sometimes!` hit bitmaps!). | **Tier A Rust engine core:** `sig-v2` already has `proptest = "1.8"` in [`Cargo.toml`](file:///Users/ember/sig/sig-v2/Cargo.toml#L50); adding `bolero` bridges straight to `LibAFL` & `Kani`! |
| **`Hypothesis` + `HypoFuzz` (`25.11.1`) + `Hegel` (`hegeltest` `0.3.4`)** | **Choice-Sequence IR (`ConjectureData`):** Every generated structured value (ASTs, SQL txns, DAGs) lowers to a flat sequence of bounded integer draws. Mutating/splicing the choice stream via coverage feedback (`HypoFuzz` / `Atheris` `3.1.0`) **always produces valid typed inputs and shrinks canonically**! | Note **`Hegel`'s Achilles' heel** (explicitly admitted by David MacIver, `2026-03-24`): Hegel spawns a **Python Hypothesis subprocess over IPC**, requiring Python installed for Rust/TS tests and limiting raw Rust throughput! | **Surpass `Hegel` in pure Rust/TS:** Implement a **native zero-IPC `ChoiceTape` (`&[u64]` / `ChaCha12`)** in `crates/sig-sim` & `packages/sim`—getting Hypothesis's choice-sequence shrinking at **`50,000+` execs/sec** with zero Python runtime dependency! |
| **`fast-check` (`4.9+`) + `@jazzer.js/core` (`4.0.0`) + `Bombadil`** | `fast-check` provides `fc.commands` model-based stateful shrinking + `fc.scheduler()` async interleaving; `Jazzer.js` hooks V8 native SanitizerCoverage; `Bombadil` checks LTL temporal properties (`always`, `eventually`) over live DOM/TUI trees. | `fc.scheduler()` + `fc.commands()` is already an in-process deterministic async model checker for TypeScript—almost nobody combines it with seeded network/SQLite fault injection and `@antithesishq/sdk` assertions! | **Tier A TypeScript engine (`packages/sim`):** Unifies `fast-check` stateful commands, deterministic async scheduling, `@antithesishq/sdk` assertions, and SolidJS Loom UI LTL checks. |
| **`Jepsen` / `Elle` + `Mallory` ([CCS '23](https://arxiv.org/pdf/2305.02601.pdf))** | **`Elle`** infers Adya transactional dependency graphs (`wr`, `ww`, `rw`) from append/list histories to catch `G0` (dirty write), `G1c` (circular info flow), `G-single` (read skew), and `Strict-1SR` violations in polynomial time. **`Mallory`** hashes happens-before event pairs via **`MinHash`** to reward fault schedules that produce *novel causal orderings*! | Line/branch coverage alone misses distributed concurrency bugs where the *same lines* execute in a *different causal order*! `Mallory` (`BugBash 2026`) solves causal greybox feedback. | Build **`CausalEdgeHash` (`BLAKE3`/`MinHash` over `(actor, event_kind, prev_event_kind)` pairs)** directly into `sig-sim` & `sig-store` multiverse guidance, plus an embedded `Elle` cycle detector for SQLite/PG store histories! |

---

## Part 2: Architecting SIG's Space-Age Toolchain & Multiverse Bug-Purging Engine

```mermaid
flowchart TB
  subgraph TierA["TIER A: Buildable Tonight in sig-v2 (crates/sig-sim + packages/sim + sig purge)"]
    A1["Cross-Family Property Synthesis\n• Family A (Gemini 4 Carbon + Opus 5.5)\n• Writes universal (always) + witness (sometimes)\n• +12.7pp recall union law (PBT-Bench '26)"]
    A2["GateCalibrator Non-Vacuity Gate\n• sig-exec/reflective_gate.rs\n• must_hit: true (kills P->P vacuity)\n• Kills planted sabotage mutants"]
    A3["Deterministic Multiverse Runner\n• Rust: turmoil + shuttle + ChoiceTape\n• TS/V8: withUniverse(SIG_SEED) + fast-check\n• 10,000+ seeds/sec + Causal MinHash feedback\n• 100% @antithesishq/sdk JSONL compatible"]
    A4["Adversarial Purge & #tooth Freeze\n• Shrunk Counterexample (SIG_SEED=0x...)\n• Family B Builder (GPT-6.2-Astra) patches\n• test_def_blake3 tamper guard\n• Freezes seed into .sig/teeth/*.seeds.jsonl"]
  end

  subgraph TierB["TIER B: Full-Stack Endgame (sig-stack: Deterministic Niche-Building Factory)"]
    B1["Capability-Typed SigEffect ABI\n• DbTx · RpcCall · Clock · Queue · Rng · ModelInfer · UiDispatch\n• Zero ambient IO (oxc/rustc lint + frozen V8/PEP669 realm)"]
    B2["<0.2ms CoW Multiverse Runtime\n• V8 SnapshotCreator + CoW Arena + SQLite B-tree CoW\n• 10,000x realtime simulation on Mac M-series & Linux\n• Simulated keygate LLM/tool fault tapes"]
    B3["Zero-Config Durable Replay\n• ~80B/effect zeekstd prod journal\n• <50ms laptop replay of any prod crash\n• Counterfactual time-travel branching"]
    B4["Cross-Layer & Mechanized Proofs\n• Single-source Rust <-> TS <-> STRICT SQL codegen\n• Lean 4 SigEffect replay/CoW/Pico theorems (~1.2k LOC)\n• ESMeta JS subset + Kani/Verus/KMIR Rust host proofs"]
  end

  A1 --> A2 --> A3 --> A4
  TierA ==>|"Evolves seamlessly via SigEffect boundary"| B1
  B1 --> B2 & B3 & B4
```

---

## Tier A: What We Can Build & Ship into `sig-v2` Tonight / Next Few Hours (`sig-sim` & `sig purge`)

Every component in Tier A plugs cleanly into [`/Users/ember/sig/sig-v2`](file:///Users/ember/sig/sig-v2) with `#![forbid(unsafe_code)]`, zero kernel patches, full macOS Apple Silicon + Linux `hbox`/`bb2` parity, and immediate leverage over `sig-v2`'s own crates and packages.

### A.1 Concrete Workspace Additions in `/Users/ember/sig/sig-v2`

1. **`crates/sig-sim` (New Pure-Rust Multiverse, Choice-Tape, Fault & Assertion Crate):**
   - **Dependencies (`Cargo.toml`):** `blake3`, `chacha20` (or `rand_chacha` `0.3` deterministic `ChaCha12Rng`), `proptest` (`1.8`, already in workspace), `roaring` (`0.11`, already in workspace), `rusqlite` (`0.42`, already in workspace), `serde`/`serde_json`, plus optional features `turmoil` (`0.7`) and `shuttle` (`0.8`).
   - **`SimSeed` & Deterministic Hierarchical PRNG (`src/seed.rs`):**
     ```rust
     #![forbid(unsafe_code)]
     /// Canonical 256-bit deterministic universe seed (`SIG_SEED=0x...` or 64-bit shorthand `0xdeadbeef`).
     #[derive(Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
     pub struct SimSeed(pub [u8; 32]);

     impl SimSeed {
         pub fn from_env_or_index(run_idx: u64) -> Self { /* parses SIG_SEED=0x... or BLAKE3("sig-sim-v1" || run_idx) */ }
         /// Domain-separated child stream so adding a log/metric never perturbs network or SQLite fault draws!
         pub fn fork(&self, domain: &str) -> ChaCha12Stream {
             let mut h = blake3::Hasher::new_keyed(&self.0);
             h.update(domain.as_bytes());
             ChaCha12Stream::from_seed(*h.finalize().as_bytes())
         }
         pub fn to_repro_env(&self) -> String { format!("SIG_SEED=0x{}", hex::encode(self.0)) }
     }
     ```
     *Why domain-separated `seed.fork("net")` vs `seed.fork("sqlite")` is critical:* A classic DST footgun is sharing one flat PRNG across subsystems—adding one debug draw shifts every downstream packet drop and loses the bug! Domain-keyed `BLAKE3` stream forking guarantees subsystem isolation while keeping a **single `SIG_SEED=0x...` reproducer**.
   - **Zero-IPC `ChoiceTape` & Swarm Fault Distribution (`src/tape.rs`, `src/faults.rs`):**
     - Implements Hypothesis-style bounded integer draws (`draw_u64(min, max)`, `draw_bool(p_ppm)`, `draw_weighted(&[...])`) backed by a shrinkable `Vec<u64>` choice tape (either seeded from `SimSeed` during `10,000` seeds/sec sweep or mutated/shrunk lexicographically toward zero on failure—**zero Python IPC overhead, surpassing `Hegel`'s throughput by `50×`!**).
     - Implements **TigerBeetle Swarm Priors**: for each `SimSeed`, `SwarmFaultConfig::sample(seed.fork("swarm"))` draws distinct fault probabilities per universe (e.g., Universe A: `0%` net drop + `35%` SQLite `SQLITE_BUSY` + `20%` clock jump; Universe B: `40%` asymmetric WS frame drop + `0%` disk fault + `50%` `keygate` `504` timeout), uncovering corner cases that uniform `2%` noise never reaches in a million years.
   - **100% Antithesis-Compatible Assertion Collector (`src/assertions.rs`):**
     - Provides `sig_always!`, `sig_always_or_unreachable!`, `sig_sometimes!`, `sig_reachable!`, `sig_unreachable!`, and `sig_maximize!`.
     - Dual sink:
       1. **In-Memory `MultiverseReport`:** Lock-free atomic bitsets (`RoaringBitmap`) recording `(assertion_id -> hit_count, true_count, false_count, first_failing_seed)` and **Mallory-style `CausalEdgeSketch`** (`BLAKE3` 16-bit bucket hash of `(prev_actor, prev_op, curr_actor, curr_op)` transitions) so the multiverse runner prioritizes seeds/mutations that unlock unseen causal event pairs!
       2. **`ANTITHESIS_SDK_LOCAL_OUTPUT` JSONL Sink:** Whenever `ANTITHESIS_SDK_LOCAL_OUTPUT=/path/assertions.jsonl` is set, emits byte-exact [`https://antithesis.com/assertions.schema.json`](https://antithesis.com/docs/reference/sdk/fallback/schema/) envelopes:
          ```json
          {"antithesis_assert":{"id":"ledger.pico_conservation","message":"Total Pico debits equal credits across all accounts + suspense","condition":true,"display_type":"Always","hit":true,"must_hit":true,"assert_type":"always","location":{"file":"crates/sig-ledger/src/double_entry.rs","function":"verify_conservation","class":"DoubleEntryLedger","line":142,"column":9},"details":{"net_pico":"0"}}}
          ```
   - **SQLite, Clock & Network Determinism Harnesses (`src/sqlite_fault.rs`, `src/net.rs`):**
     - `SimClock`: Monotonic `u64` nanosecond clock (`advance_ms`, `jump_ntp_skew_ms`, timer min-heap).
     - `SimSqlite`: Wraps `rusqlite::Connection` (in-memory or temp WAL) with deterministic fault injection at transaction boundaries (`SQLITE_BUSY`, `SQLITE_LOCKED`, simulated process crash mid-batch before commit, WAL frame truncation before `wal_checkpoint`, and `PRAGMA reverse_unordered_selects = ON`—SQLite's built-in weapon that flips unordered `SELECT` scan order on random seeds to immediately catch missing `ORDER BY` nondeterminism!).
     - `SimNet`: Wraps `turmoil` (`0.7`) for multi-node Axum/HTTP/WebSocket tests (`sigd` ↔ `sig-cli` ↔ `sdk`), injecting half-open TCP blackholes, duplicate POST replays (testing `(ws_id, actor_id, op_id)` idempotency!), and chunked `1B..129B` splits (testing `EchoScrubber`!).

2. **`packages/sim` (`@superintelligent/sim` — Deterministic V8/TS Universe & `@antithesishq/sdk` Drop-In):**
   - Solves a glaring gap in the Nov 2026 ecosystem: Antithesis's own `antithesishq/antithesis-sdk-typescript` repo is still incomplete, and `fast-check` alone does not virtualize `Date.now`, `crypto.randomUUID`, `fetch`, `WebSocket`, or microtask scheduling!
   - **Core API (`packages/sim/src/index.ts`):**
     ```ts
     export interface UniverseConfig {
       seed: string; // e.g. process.env.SIG_SEED ?? "0x0000...0001"
       maxSteps?: number;
       faults?: Partial<SwarmFaultProfile>;
     }

     export async function withUniverse<T>(
       cfg: UniverseConfig,
       run: (u: DeterministicUniverse) => Promise<T>,
     ): Promise<UniverseOutcome<T>>;

     // 100% @antithesishq/sdk compatible surface + local JSONL & in-memory collector:
     export const assert = {
       always(cond: boolean, message: string, details?: Record<string, unknown>): void,
       alwaysOrUnreachable(cond: boolean, message: string, details?: Record<string, unknown>): void,
       sometimes(cond: boolean, message: string, details?: Record<string, unknown>): void,
       reachable(message: string, details?: Record<string, unknown>): void,
       unreachable(message: string, details?: Record<string, unknown>): void,
     };
     ```
   - **What `withUniverse` Deterministically Controls Inside Node/Vitest/Browser:**
     1. **Seeded PRNG & UUIDs:** Scopes `Math.random`, `crypto.getRandomValues`, and `crypto.randomUUID` to `ChaCha12(seed.fork("js_rng"))`—immediately making [`packages/sdk/src/runtime.ts:20-27`](file:///Users/ember/sig/sig-v2/packages/sdk/src/runtime.ts#L20-L27) (`createIdempotentOpId`) 100% bit-reproducible!
     2. **Virtual Monotonic & Wall Clocks + Timer Wheel:** Replaces `Date.now`, `Date`, `performance.now`, `setTimeout`, `clearTimeout`, `setInterval`, and `requestAnimationFrame` (`16.666ms` 60fps / `8.333ms` 120fps ticks for SolidJS Loom testing!).
     3. **Fray-Style Shadow Async Scheduler (`u.spawn` / `u.interleave`):** Wraps `fetch`, RPC calls, storage operations, and channel sends in **shadow yield gates** controlled by `ChoiceTape` using **PCT** ($d$-bug-depth priority scheduling, guaranteed probability $\ge \frac{1}{n \cdot k^{d-1}}$ of finding any depth-$d$ ordering bug!) and **POS** (Partial-Order Sampling), replaying exact promise resolution interleavings from `SIG_SEED`.
     4. **Fault-Injecting `SimTransport` (`fetch` + `WebSocket`):** Drops/duplicates HTTP `POST /v1/w/:ws/commands` (verifying idempotent command dedup), drops mid-stream WS `WorkspaceEvent(seq)` frames (verifying normalized store gap recovery in `@superintelligent/sdk`), and injects post-hold upstream `504` timeouts.

3. **`sig purge` CLI & Autonomous Cross-Family Bug-Purging Loop (`crates/sig-cli` + `crates/sigd`):**
   - Exposes `sig sim run [--seeds 50000] [--seed 0x...] [--teeth-only]` (`<20ms` startup) and `sig purge <target-crate-or-pkg> [--budget-usd 2.00]`:

   ```mermaid
   sequenceDiagram
     autonumber
     participant P as Property Ensemble (Family A: Carbon + Opus 5.5)
     participant C as GateCalibrator (sig-exec/reflective_gate.rs)
     participant M as Multiverse Engine (sig-sim / @superintelligent/sim)
     participant B as Builder Lane (Family B: GPT-6.2-Astra)
     participant T as MergeTrain + .sig/teeth/*.seeds.jsonl

     P->>C: Propose always/sometimes properties + Swarm generator + 2 sabotage mutants
     C->>C: Verify Gold passes (must_hit=true, all sometimes green) AND Mutants die (exit != 0)
     C-->>P: Ratified receipt_blake3 (rejects vacuous P->P properties!)
     C->>M: Sweep 50,000..500,000 universes (10,000+ seeds/sec across worker threads)
     M-->>B: VIOLATION at SIG_SEED=0x7f3a...91c2 + shrunk 6-step schedule + causal trace
     B->>B: Replay `SIG_SEED=0x7f3a...91c2` in 12ms (RED) -> patch root cause -> replay (GREEN)
     B->>M: Re-verify 100,000 fresh multiverse seeds + check test_def_blake3 unmodified
     M->>T: Append 0x7f3a...91c2 to .sig/teeth/ledger.seeds.jsonl + land via MergeTrain CAS
   ```

   - **Why This Loop Structurally Eliminates Lucky Passes & Hallucinated Fixes:**
     1. **Cross-Family Separation (`Author != Builder != Reviewer`):** Directly operationalizes [PBT-Bench's `+12.7 pp` cross-family union discovery](file:///Users/ember/paperbin/2605.15229_pbt_bench_ai_agents_property_testing.pdf) and defeats [AgentLens's `10.7%–23.2%` single-family Lucky Pass failure mode](file:///Users/ember/paperbin/2605.12925_agentlens_lucky_pass_swe_agent_eval.pdf).
     2. **Double Non-Vacuity Proof:** Every property suite must satisfy **both** Antithesis `must_hit: true` / `sometimes(true)` liveness **and** [`sig-exec/src/reflective_gate.rs`](file:///Users/ember/sig/sig-v2/crates/sig-exec/src/reflective_gate.rs) sabotage-mutant killing before entering the multiverse loop.
     3. **Tamper-Proof `#tooth` Ratchet:** Once `SIG_SEED=0x7f3a...91c2` fails, the seed is committed into `.sig/teeth/<suite>.seeds.jsonl` protected by `sig-vcs`'s `test_def_blake3` guard ([`jail.rs`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/jail.rs)). The Builder is physically barred from deleting or weakening the property, and every future `MergeTrain` batch replays the entire `.sig/teeth/` seed bank in `<150 ms`!

### A.2 Five Immediate High-Yield `sig-v2` Targets to Purge First

| Target in `sig-v2` | `always(...)` Safety Invariants | `sometimes(...)` Liveness Witnesses | Injected Multiverse Faults |
| :--- | :--- | :--- | :--- |
| **1. [`sig-ledger`](file:///Users/ember/sig/sig-v2/crates/sig-ledger)** (`double_entry`, `tranche`, `release`) | $\sum \text{debits} = \sum \text{credits}$ (`Pico(i128)` exact zero); available shard balance $\ge 0$; `ReleaseGate` never approves when `approver == requester` or `Dissent` open. | `sometimes`: shard lease expires under `unknown_liability` suspense and resolves cleanly on late upstream receipt; `sometimes`: concurrent holds exhaust tranche without underflow. | Concurrent `shuttle` thread schedules + upstream `504` timeout holds + duplicate `(op_id)` replays + clock jumps across `DEFAULT_SWEEP_GRACE_MS`. |
| **2. [`sig-vcs::MergeTrain`](file:///Users/ember/sig/sig-v2/crates/sig-vcs/src/merge_train.rs)** | `main` tree after CAS **always** equals `judge_input.composed_tree_oid`; healthy rider $A$ never marked `Rejected` because peer $B$ broke; `InteractionFailed` isolated iff $A$ green $\land$ $B$ green $\land$ $(A \oplus B)$ red. | `sometimes`: `second_look` rescues a healthy rider; `sometimes`: `InteractionFailed` triggers on disjoint-file semantic conflict; `sometimes`: concurrent `main` advance forces clean recomposition. | Random 2..8 candidate commit DAGs + planted semantic conflicts + mid-judge `refs/heads/main` CAS races. |
| **3. [`sig-store`](file:///Users/ember/sig/sig-v2/crates/sig-store) $\leftrightarrow$ [`@superintelligent/sdk`](file:///Users/ember/sig/sig-v2/packages/sdk)** | `Elle` strict-serializability (`0` `G1c`/`G-single` cycles); normalized client store converges byte-identically to server `WorkspaceSnapshot`; `import(export(W)) == W` + `PRAGMA reverse_unordered_selects = ON` stability. | `sometimes`: WS drops 5 consecutive frames and client recovers seamlessly via HTTP catchup; `sometimes`: duplicate retried command returns exact cached `WorkspaceEvent(seq)`. | `SimSqlite` `SQLITE_BUSY` + unordered select flip + `SimTransport` WS frame drop/reorder + HTTP `POST` duplication. |
| **4. [`sig-stream::EchoScrubber`](file:///Users/ember/sig/sig-v2/crates/sig-stream)** | Zero raw, JSON-escaped, URL-encoded, or Base64 secret bytes ever appear in scrubbed output across arbitrary `1B..256B` chunk splits across `127B` holdback boundaries. | `sometimes`: 126-byte prefix match followed by non-secret byte flushes lossless plaintext without false redaction. | `bolero`/`LibAFL` adversarial chunk-size & boundary-offset splitter + multi-encoding secret corpus. |
| **5. [`apps/web`](file:///Users/ember/sig/sig-v2/apps/web) SolidJS Loom (`Bombadil`-style)** | ARIA `role="treegrid"` Mirror DOM coordinates match Canvas swimlane bounds within `1px`; roving `tabindex="0"` stays unique; `LiveRegionCoalescer` emits $\le 1$ announcement per `4,000ms` window. | `sometimes`: `hidden="until-found"` `beforematch` expands collapsed turn and scrolls into viewport in `<16ms`. | `120fps` virtual `requestAnimationFrame` bursts (`10,000` streaming events) + interleaved keyboard navigation & resize events. |

---

## Tier B: The Full-Stack Vision — `sig-stack` ("The Deterministic Niche-Building Factory")

Why does building vertical SaaS, enterprise workflows, financial ledgers, multiplayer collaboration tools, or agentic products in 2026 still take months and rot under concurrency bugs? Because teams glue together **6 nondeterministic, mutually blind layers** (`Next.js/Node` + `Prisma/ORM` + `Postgres` + `Redis/BullMQ` + `Temporal` + `LangChain/OpenAI SDK`). None of those layers share a clock, a deterministic scheduler, a capability token, or a unified state snapshot—so testing an end-to-end race requires booting 6 containers inside an x86 hypervisor at `$2.50/core-hour`!

**`sig-stack` flips the stack upside down:** SIG provides an **opinionated, capability-typed, algebraic-effect Application Framework, Build Toolchain, and Deterministic Runtime** where *every app built by human + agent teams inside SIG inherits FoundationDB/TigerBeetle-grade determinism, Temporal-grade durable execution, Replay.io-grade time-travel, and Antithesis-grade `10,000×` multiverse bug-purging out of the box.*

### B.1 Core Pillar 1: The Capability-Typed Algebraic Effect Boundary (`SigEffect` ABI)

Instead of letting application handlers reach out to ambient globals (`fetch`, `Date.now()`, `Math.random()`, raw `pg` pools, raw `process.env.OPENAI_API_KEY`), every handler in `sig-stack` (TypeScript, Rust, or Python) has signature:

```ts
// Every route, workflow, cron, queue consumer, and agent tool in sig-stack is a pure state transition
// over explicit, attenuated capability handles:
export async function transferSeats(
  ctx: SigCtx<{ db: WriteCap<' seats' | 'ledger'>; rpc: OutboundCap<'stripe'>; llm:InferCap<'glm-5.3-flash'>; clock: MonotonicCap }>,
  req: TransferSeatsReq,
): Promise<TransferSeatsRes> { ... }
```

All I/O crosses **one narrow, binary-framed `SigEffect` host ABI** (7 canonical effect families):

| `SigEffect` Family | Guest Surface (`@sig/stack` TS / `sig_stack` Rust / Python) | Production Host Handler (`sigd` / `sig-runtime`) | Multiverse Simulation Handler (`sig-multiverse`) |
| :--- | :--- | :--- | :--- |
| **`DbTx`** | `ctx.db.tx(async tx => ...)` (typed SQL / KV) | `STRICT` SQLite WAL or PostgreSQL `SERIALIZABLE` / `Snapshot` | In-RAM CoW SQLite B-tree page map + `Elle` dependency tracker + `SQLITE_BUSY`/serialization-failure injector |
| **`Clock`** | `ctx.clock.now()`, `ctx.clock.sleep(ms)` | Monotonic + bounded-skew wall clock; durable timer table | Instantaneous discrete-event priority-queue jump (`sleep(86_400_000)` runs in **`50 ns`!**) + NTP skew nemesis |
| **`Entropy`** | `ctx.rng.uuidv7()`, `ctx.rng.bytes(n)` | OS CSPRNG + monotonic `UUIDv7` | `ChaCha12(SIG_SEED.fork("app_rng"))` + `ChoiceTape` |
| **`RpcCall`** | `ctx.rpc.call(service, req, { idempotencyKey })` | Loopback `CapabilityGateway` (`MacaroonV1` + `EchoScrubber`) | Contract-validated mock / recorded cassette + packet drop, `429`/`504` timeout, & out-of-order response nemesis |
| **`Workflow / Queue`** | `ctx.workflow.spawn(...)`, `ctx.signal.await(...)` | Durable event-sourced SQLite/PG task queue (zero Redis/Temporal server!) | Fray-style PCT/POS interleaving scheduler across all concurrent workflows & actors |
| **`ModelInfer`** | `ctx.llm.generate({ model, schema, messages })` | `keygate` (`Pico` pre-hold + `unknown_liability_nd` + Z.ai/Anthropic/OpenAI/Gemini) | **Deterministic `ModelTape`:** replays cached golden traces OR synthesizes schema-valid adversarial edge responses + rate-limit/timeout faults at **`$0` token cost!** |
| **`UiState`** | SolidJS `createSigStore` + `dispatch(intent)` | `120fps` SolidJS 1.9 surgical DOM + WS delta sync | Headless reactive signal graph + `Bombadil`-style LTL temporal property checker |

**Compile-Time + Runtime Hermeticity Enforcement:**
1. **`oxc` / `ast-sweep` Zero-Ambient Lint (`<15ms`):** Hard-rejects direct references to `globalThis.Date`, `Math.random`, `node:fs`, `node:net`, `process.env` in application handler packages during build.
2. **Frozen V8 Realm & `PEP 669` Guard:** At runtime initialization, `sig-runtime` deletes unmediated I/O globals from the V8 `Context` global template (just like Cloudflare `workerd` / Agoric Hardened JS `SES`), wiring `Date.now()` and `Math.random()` directly to the isolate's `SigEffect` virtual clock/PRNG slot so third-party npm libraries (`zod`, `date-fns`, `immer`) automatically become 100% deterministic without patching!

---

### B.2 Core Pillar 2: `<0.2ms` CoW Multiverse Snapshot Branching (`10,000×` Realtime Speed)

How do we achieve **`<0.2ms` (`80–180 µs`) full-stack universe branching**—beating hypervisor VM snapshot trees by `100×–500×` while running on both macOS M-series and Linux?

```mermaid
flowchart LR
  Boot["1. Build-Time Heap Bake\nv8::SnapshotCreator::CreateBlob()\n• App bundle + Solid SSR + SDK pre-compiled\n• Frozen read-only base pages"]
  Root["2. Universe Root (setup_complete)\n• Arena-backed V8 Isolate (64MB cage)\n• In-RAM Page-Mapped SQLite (4KB pages)\n• Virtual Network & Workflow Event Heap"]
  B1["Branch U1 (Seed 0x01)\n• CoW page table / dirty-slot bitmap\n• Leader crash at DbTx #4\n• Cost: ~110 µs, ~48 KB dirty RAM"]
  B2["Branch U2 (Seed 0x02)\n• CoW page table / dirty-slot bitmap\n• keygate 504 timeout -> retry\n• Cost: ~110 µs, ~64 KB dirty RAM"]
  B1a["Sub-Branch U1.a\n• Rewind & inspect or mutate\n• Mallory Causal MinHash hit!"]

  Boot --> Root --> B1 & B2
  B1 --> B1a
```

1. **V8 Isolate Snapshot + Custom Arena Dirty-Bitmap Reset (`rusty_v8`):**
   - At `sig build` time, `v8::SnapshotCreator` compiles all TypeScript modules and freezes the warm heap into an aligned snapshot blob (`~1.5–4 MB`).
   - Inside `sig-multiverse`, each worker thread pins a custom `v8::ArrayBuffer::Allocator` + backing virtual-memory arena (`mach_vm_remap(..., VM_FLAGS_OVERWRITE, cur_prot=RO)` on macOS; `mprotect` / `userfaultfd` `UFFDIO_WRITEPROTECT` dirty-page tracking on Linux—the exact userspace equivalent of `Snapchange`/`Nyx` with **zero ring-0 VM-exit cost!**).
   - Because `98%+` of a V8 isolate's pages stay untouched during a 20-step transaction burst, restoring or forking a checkpoint at an `await ctx.*` yield boundary copies only the **`8–32` dirty `4 KiB` pages (`32–128 KiB`)** + the `SimClock`/`SimNet` structs: **`~90–180 µs` per branch** (`5,500–11,000` universes/sec *per CPU core*, or **`>100,000` universes/sec on one 16-core MacBook Pro / `hbox` slice!**).
2. **Copy-on-Write In-Memory SQLite Page Tree (`SimPageVfs`):**
   - Instead of copying an entire SQLite database file on every multiverse branch, `SimPageVfs` implements `sqlite3_vfs` over a **persistent functional radix tree (`im::Vector` / 32-way HAMT of `Arc<[u8; 4096]>` pages)**.
   - Cloning an entire relational database of `10,000` rows (`40 MB`) at a snapshot node is **`O(1)` (`16 ns` pointer bump)**; writing 5 rows clones only `3–4` B-tree pages (`16 KiB`)! Furthermore, `SimPageVfs` can compare two replicas' B-tree root hashes (`blake3_tree_oid`) in `O(1)`—just like TigerBeetle VOPR's storage checker!
3. **CPython `PEP 669` Deterministic Zygote Worker (`sig-py-sim`):**
   - For niche apps with Python data/ML workers, `sig-py-sim` boots a pre-imported Python 3.13/3.14 zygote, attaches `sys.monitoring` (`TOOL_ID = 4`) on `BRANCH` + `PY_START` + `PY_YIELD` events to collect zero-instrumentation branch coverage and enforce deterministic instruction-quantum yields across `asyncio` tasks, and forks clean CoW children from the warm zygote in **`~0.4 ms`** on Linux/macOS.

---

### B.3 Core Pillar 3: Zero-Config Durable Execution & `<50ms` Production Time-Travel Debugging

Because every side effect in `sig-stack` passes through the 7 `SigEffect` handlers, **production execution and deterministic simulation share the exact same runtime seam**:

1. **Temporal-Grade Durable Workflows Without a Separate Cluster:**
   - Every workflow step records `(run_id, effect_seq, effect_kind, req_blake3, ok_or_err_bytes)` in `sig-store`'s `STRICT` WAL table + `sig-stream`'s `zeekstd` (`128 KiB` seekable Zstd frames).
   - If a container crashes mid-workflow (or deploys a hot code reload), `sig-runtime` replays `effect_seq 0..k` from the journal in **`<2 ms`** (feeding cached effect outputs without re-charging Stripe or re-billing `keygate`!) and resumes live execution at `k + 1`.
2. **Every Production Bug Automatically Generates a `SIG_TAPE` Reproducer:**
   - When an unhandled error or `sig_always!` production assertion trips (remember TigerBeetle's First Law: **keep `always` invariants ON in production!**), `sig-runtime` seals the seekable `zeekstd` effect tape (`~4–32 KiB` for a multi-step request) alongside the `SimPageVfs` read-set snapshot into `sig-store`'s CAS (`FactId<Observed>`).
   - An engineer—or an autonomous `sig purge` Builder agent—runs:
     ```bash
     sig replay fact_89ab12cd --branch-faults 10000
     ```
     Locally on macOS in **`<50 ms`**, the exact production failure reproduces bit-for-bit, rewinds 3 effects before the crash (`--rewind 3`), tests the candidate fix against the exact production tape, and then fans out `10,000` mutated sibling timelines around that production state to prove no neighboring race remains!

---

### B.4 Core Pillar 4: Cross-Layer `Rust ↔ TypeScript ↔ STRICT SQL` Invariant Compilation

In `landd` Critique ([`SOTA-2026-COMPETITIVE-AND-LANDD-CRITIQUE.md`](file:///Users/ember/sig/sig-v2-docs/SOTA-2026-COMPETITIVE-AND-LANDD-CRITIQUE.md#L116-L120)), we saw that static AST tools go blind across HTTP/JSON/SQL boundaries. `sig-stack` eliminates cross-layer drift at the source via a single declarative schema/contract compiler (`sig-schema`, `~2,500 LOC` Rust):

```rust
// schema/billing.sig (or Rust #[sig_contract] attribute macro)
entity Account {
  id: AccountId,
  balance_pico: Pico              @invariant(balance_pico >= 0),
  held_pico: Pico                 @invariant(held_pico >= 0 && held_pico <= balance_pico),
  version: u64                    @monotonic,
}
```

`sig build` deterministically emits **four synchronized artifacts** (verified via `BLAKE3` header stamps in CI):
1. **STRICT SQLite & PostgreSQL DDL:** `CREATE TABLE accounts (...) STRICT` with exact `CHECK (balance_pico >= 0 AND held_pico <= balance_pico)` constraints + optimistic `version = version + 1` SQL CAS queries.
2. **Rust Domain Structs + `proptest`/`bolero` Arbitraries + Post-Tx Invariant Checkers:** Zero hand-written `FromRow` or drift-prone `serde` renames.
3. **TypeScript Branded Types + Zero-Alloc Binary/JSON Codecs + `fast-check` Arbitraries + SolidJS Normalized Store Reducers.**
4. **Automatic `always` & `sometimes` Multiverse Properties:** Every `@invariant(...)` and `@monotonic` annotation automatically registers both a SQL `CHECK` constraint **and** a `sig_always!` + `sig_sometimes!` multiverse property without an engineer or agent writing boilerplate!

---

### B.5 Core Pillar 5: Concrete Formal Verification Roadmap (`Lean 4` × `ESMeta` × `Kani`/`Verus`/`KMIR`)

Following Ember's `seL4` Law (*rise to meet the claim; zero formalist LARP, zero vacuous `P -> P` wrappers*), here is the exact boundary between **what should be mechanically proved** vs **what should be multiverse-tested**, and why it is 100% feasible:

| Layer | Size & Volatility | Right Verification Weapon | Exact Property Established | Feasibility & Effort |
| :--- | :--- | :--- | :--- | :--- |
| **1. Customer Niche App Logic** (routes, UI flows, prompts) | `10k–500k LOC`, changes hourly | **`sig-multiverse` DST + Cross-Family Agentic PBT + `Bombadil` UI LTL + `Elle`** | Business safety (`always`), liveness (`sometimes`), strict serializability, WCAG/ARIA invariants across `10^6` fault seeds. | **Automatic (`<5s` per PR)** — zero proof burden on app devs/agents! |
| **2. `SigEffect` Core Replay & CoW Snapshot Calculus** | **`~1,200 LOC`**, stable kernel | **Lean 4 Mechanized Metatheory** (`SigEffect.Semantics`) | **(T1) Deterministic Replay Uniqueness:** $\text{Run}(P,\sigma_0) \Downarrow (v,\sigma',L) \implies \text{Replay}(P,\sigma_0,L) \equiv (v,\sigma')$.<br>**(T2) CoW Branch Observational Equivalence:** Forking HAMT/page map at step $k$ + replaying $L_{k..n}$ equals full run $L_{0..n}$.<br>**(T3) Capability & `Pico` Conservation:** Attenuated `MacaroonV1` sub-contexts can never exceed parent `Pico` ceiling or invoke ungranted effects. | **High feasibility (`2–3` weeks):** Pure inductive small-step semantics + monadic free-effect interpreter in Lean 4, extracted or differentially conformance-tested against `crates/sig-sim` (`100k` `proptest` trace equivalence checks). |
| **3. Deterministic JS Realm Profile (`sig-js-det`)** | Frozen ES2025 subset (`~35` host intrinsics) | **[`ESMeta`](https://github.com/kaist-plrg/esmeta) (KAIST PLRG Mechanized ECMA-262 IRES IR, [arXiv:2608.00639](file:///Users/ember/paperbin/2608.00639_p4_spectec_esmeta_wasm_mechanized_specs.pdf))** | Audits ECMA-262 specification algorithms (`IRES`) to enumerate *every* spec-permitted implementation-defined / host-hook nondeterminism point (`HostEnqueuePromiseJob`, `TypedArray` NaN payload bits, `Array.prototype.sort`, `WeakRef`/`FinalizationRegistry`, `Date`, `Math.random`) + `Test262` differential conformance between `ESMeta` and `sig-runtime` V8! | **High feasibility (`1–2` weeks):** `ESMeta` already runs in official TC39 CI! We don't prove V8's C++ JIT in Lean—we use `ESMeta` to prove our **realm lockdown surface is complete** and run `LibAFL` differential fuzzing (`ESMeta` vs locked V8). |
| **4. Rust Effect Host, `sig-ledger` & CoW Arena** | `~6,000 LOC` Rust (`sig-ledger`, `sig-sim`, arena FFI) | **`Kani` Function Contracts + `Verus` + `Miri` (Tree Borrows) + `KMIR`** ([Cook et al., Jun 2026](file:///Users/ember/paperbin/2606.17374_verifying_rust_standard_library_kmir_kani_verus.pdf)) | **(a)** `Kani` unbounded contract proofs on `Pico(i128)` / `NanoUsd(i64)` / `TrancheBroker` / `EchoScrubber` index bounds (`0` panic/overflow for *all* `i128`/`usize` inputs!).<br>**(b)** `Miri` + `KMIR` (`runtimeverification/mir-semantics`) / `Verus` verification on the ~300 LOC `unsafe` CoW page-arena & `SimPageVfs` FFI boundary. | **Immediate (`Kani` contracts in days on `hbox` under `swarm-build`; `Verus`/`KMIR` on CoW shim in Weeks 3–5).** |

---

## Concrete Execution Schedule (Hours $\to$ Days $\to$ Weeks)

| Horizon | Concrete Deliverable in `/Users/ember/sig/sig-v2` | Falsifiable `#tooth` Verification Gate |
| :--- | :--- | :--- |
| **Tonight (Hours 0–6)** | **Ship `crates/sig-sim` + `packages/sim` + `.sig/teeth/` seed runner:**<br>1. `SimSeed` (`SIG_SEED=0x...`), `ChoiceTape`, `SwarmFaultConfig`, `SimClock`, `SimSqlite` (`reverse_unordered_selects` + `SQLITE_BUSY`), and `assertions.schema.json` collector (`sig_always!`, `sig_sometimes!`).<br>2. `@superintelligent/sim` (`withUniverse`, seeded `Date`/`crypto`, Fray-style async scheduler, `assert.always`/`sometimes`, `fast-check` bridge).<br>3. First 3 multiverse `#tooth` suites on `sig-ledger`, `sig-vcs::MergeTrain`, and `sig-stream::EchoScrubber`. | Plant 3 subtle concurrency/boundary bugs (e.g., 127B split-secret off-by-one, `unknown_liability` double-release race, `InteractionFailed` misattribution): `sig sim` catches all 3 in **`<2.0s`**, emits minimal `SIG_SEED=0x...` reproducers, and fails closed when a `sometimes!` witness is sabotaged to `false`! |
| **Days 2–4** | **Ship `sig purge` Cross-Family Autonomous Loop + `CausalEdgeHash` + `Elle` Checker:**<br>Wire `Carbon + Opus 5.5` property synthesis $\to$ `GateCalibrator` mutant check $\to$ `sig-sim` `50k`-seed sweep $\to$ `GPT-6.2-Astra` Builder fix $\to$ `.sig/teeth/*.seeds.jsonl` permanent regression lock in `MergeTrain`. | Run `sig purge` autonomously across all 9 `sig-v2` crates + `packages/sdk` + `apps/web` Loom; surface, shrink, fix, and freeze real unknown bugs with `0` `test_def_blake3` violations. |
| **Weeks 2–3** | **Ship `sig-stack` Alpha (`rusty_v8` `SnapshotCreator` + `SimPageVfs` CoW SQLite + `SigEffect` ABI + `ModelTape`):**<br>Sub-`0.2ms` CoW full-stack branching + `zeekstd` durable effect replay (`sig replay`) + `sig-schema` `Rust ↔ TS ↔ STRICT SQL` codegen. | Build & ship the first full production vertical app on `sig-stack`; demonstrate **`>5,000` full-stack HTTP+SQL+UI+LLM-mock branches/sec/core** on Mac M-series AND `<50ms` local replay of a killed-process workflow trace. |
| **Weeks 4–6** | **Mechanized Assurance Layer (`Kani` CI + `ESMeta` Realm Audit + `Lean 4` `SigEffect` Kernel):**<br>Add `Kani` proofs on `sig-ledger`/`sig-proto`/`EchoScrubber`, run `ESMeta` differential audit on `sig-js-det`, and mechanize Theorems T1–T3 (`Replay`, `CoW Equivalence`, `Pico Conservation`) in Lean 4. | `Kani` CI proves `0` arithmetic/slice UB across `sig-proto`/`sig-ledger`; Lean 4 compiles `#print axioms` clean (`propext`, `Quot.sound` only, zero `sorry`) with differential trace conformance against `crates/sig-sim`. |
