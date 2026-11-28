# Self-timed circuits after Varshavsky: what came after, and what is still open

Item 14 of `crawl/41-claude-soviet.md` says that Varshavsky's Leningrad group had, by 1976, a complete theory of hardware that is correct for every assignment of gate delays; that the West largely missed it; and that part of it remains unbuilt or unformalised. Verdict in one line: **the engineering was absorbed, mostly through the group's own émigrés, and the tools have been surpassed. "Complete" overstates 1976. The proofs were never mechanised, and neither was anyone else's proof in this field. A few specific Leningrad theorems sit unexamined beside problems the field still calls open.**

## What I read, and what I could not get

Full texts read (saved in `~/paperbin` with `.txt` beside each one):

- **Marakhovsky's course, in Russian.** V. B. Marakhovsky (a co-author of the 1976 book), «Теория логического проектирования. Часть 1: логическое проектирование асинхронных схем», SPbPU, 357 pp., 2010, `2010-marakhovsky-teoriya-…`. It lists the 1976 and 1986 books as its sources 1 and 2. Its chapters give the delay model, the Muller model, perfect implementation, the completeness theorems, change diagrams, self-checking, arbiters and the synchro-stratum. **This course is my main window into the Russian theory.**
- **The memorials.** The 2005 memorial by Varshavsky's students in Russian (PC Week/RE №7, 2005, computer-museum.ru/technlgy/warshaws.htm). Its English version (CompSysTech 2005, `2005-rozenblyum-…-pioneer…`).
- **Yakovlev's history slides.** Yakovlev's ALIOT 2018 history slides (Newcastle staff site; slides, not saved).
- **Signal graphs and causality.**
  - Rosenblum and Yakovlev 1985, "Signal Graphs: from self-timed to timed ones" (OCR).
  - Yakovlev, Kishinevsky, Kondratyev and Lavagno 1993, on OR causality.
- **Western theory.**
  - Martin 1990, "Limitations to delay-insensitivity" (OCR of the Caltech TR).
  - Manohar and Martin 1995, "QDI circuits are Turing-complete".
  - Manohar and Moses 2017, the eventual C-element theorem.
  - Manohar and Moses 2019, "Asynchronous Signalling Processes".
  - Srinivasan, Richter, Schmerge and Manohar, "Taking Timing Out of the Equation" (PDF dated 2026).
  - Brzozowski and Zhang 2000, "Delay-insensitivity and semi-modularity".
- **Mechanised and formal verification.**
  - Paykin, Huffman, Zimmerman and Beerel 2020 (Coq).
  - Verbeek and Schmaltz 2013 (ACL2).
  - Wu and Manohar 2023.
  - Függer, Lenzen and Schmid 2022.
- **Slides and tutorials** (read, not saved):
  - Chau's ACL2 thesis-defence and ASYNC'19 slides.
  - Mendler's FDL'23 Muller-logic slides.
  - The Workcraft technology-mapping tutorial.
  - The FORCAGE page at Manchester (apt.cs.manchester.ac.uk/async/tools/forcage.html).
  - selftiming.ru.

Abstracts only: the eleven chapter abstracts of the 1990 English book (Springer); Peng and Greenstreet 2019 (ACL2); Nagarajan 1992 (CCS in HOL); RTCSP-HOL 1995; Smith and Zwarico 1995.

**Not obtained.** I could not get the 1976 book, the 1986 book or the 1990 translation. The library mirror timed out (HTTP 504) on every attempt. Anna's Archive API answered "Not a member" (the key's membership seems lapsed). twirpx and Anna's web pages required a CAPTCHA, which I did not attempt. For a later try, the library-mirror md5 hashes are:

- 1976 RU djvu: `c968d0a627727a47a624c01469e18432`
- 1986 RU: `979c276fb210ba158a642a82b4e87a5e`
- 1990 EN: `2579527a02cd964549abe10f1fcd4f37`
- Cortadella et al. 2002, *Logic Synthesis for Asynchronous Controllers and Interfaces*: `e5952113312fc3a8fda4f327400abdcd`

Varshavsky's 1989 Helsinki report *Circuits insensitive to delays in transistors and wires* is not online anywhere I could find. HUT says "not available online". The async.bu.edu copy is dead, with no Wayback snapshot.

## 1. What the Leningrad theory actually was

**People and dates.** The core is in the memorial by Rosenblum, Kishinevsky, Kondratyev, Maevsky, Mamrukov, Marakhovsky, Starodoubtsev, Taubin and Yakovlev, plus Yakovlev 2018.

- **Early 1970s.** Varshavsky and a graduate student fail to synthesise a "Harvard" toggle formally. The group then had no knowledge of Muller.
  - Varshavsky invents the active/spacer two-phase discipline («расщепление входных последовательностей на две фазы – активную (рабочую) и неактивную (спейсер)»).
  - He also invents the "triggeroid", a flip-flop with completion indication.
- **By 1975** the group had searched the whole Western literature, Muller included, and folded it into "a general approach … integrating all known results".
- **1974** IFAC Riga paper on aperiodic automata with self-synchronisation.
- **1976** «Апериодические автоматы» (Nauka, 423 pp.). Authors: Astanovsky, Varshavsky, Marakhovsky and others.
- **1980** the group moves to LETI.
- **1985** Rosenblum and Yakovlev publish signal graphs.
- **1986** the second book is published; it was finished in 1984. **1990** its English translation appears.
- **1987 and 1989** Varshavsky's Helsinki reports.
- **1993** Varshavsky goes to Aizu with Marakhovsky, Kishinevsky, Kondratyev and Taubin. *Concurrent Hardware* (Wiley) appears that year; the memorial dates it 1994.

So the 1976 book was not independent of Muller. It was a synthesis that included Muller, plus a body of original circuit technique.

**Delay model.** It is stated exactly in Marakhovsky §4.1 (my translation):

> «а) величины задержек элементов являются произвольными, но конечными; б) задержки элементов могут быть как инерциальными, так и чистыми; в) задержка в проводе до разветвления приводится к задержке элемента, работающего на провод; задержки проводов после разветвления приводятся ко входам нагрузочных элементов и их разность не должна превосходить минимальной задержки элемента.»

> [(a) element delays are arbitrary but finite; (b) they may be inertial or pure; (c) wire delay before a fork is lumped into the driving element; wire delays after a fork are lumped into the load inputs, and **their difference must not exceed the minimum element delay**.]

So the model is speed-independence with isochronic forks. That is the same compromise Martin later called QDI. It is not delay-insensitivity.

Marakhovsky §5.3 dismisses full DI: «Практического значения не имеют» [of no practical significance]. He also says QDI circuits "can be designed within speed-independent circuits". Wires are bounded-skew, not unbounded. The "correct for every assignment of gate delays" in item 14 is accurate for gates only.

**Behavioural models.** Marakhovsky ch. 2 builds a meta-model, the *asynchronous process* (AP), and interprets it as several concrete models:
- Petri nets;
- signal graphs;
- Muller transition diagrams;
- parallel asynchronous flow-charts;
- asynchronous FSMs.

Each variable of a Muller transition diagram is 0, 1, 0\* or 1\*, where the asterisk marks an excited element. A diagram is *semi-modular* if it has no conflict states (an excitation withdrawn without firing) and no contradictory states.

Over *cumulative states* (switching counts), a diagram is semi-modular, distributive or sequential exactly when those states form a semimodular, distributive or totally ordered lattice. The inclusions are K ⊂ D ⊂ U ⊂ W.

This is Muller's 1955–59 theory, restated.

The Leningrad extension is the *excitation-region* vocabulary:
- A circuit is **distributive** if every excitation region has a single minimal state (a "нижняя грань", lower bound).
- A region without one is **detonant** («детонантная»). This is what the West later called OR-causality.
- The **detonance rank** of a region is its number of minimal states.

**Data path.**
- Data is coded in dual-rail ("парафазный код") with a zero or one spacer. The "spacer" is NCL's NULL and QDI's return-to-zero.
- Functions are put in *supermonotone* form: a direct and an inverse channel, with no inverters inside.
- An *indicator* does completion detection, and a *tester* checks that a dual-rail word is complete.

The central notion is *indicatability* (индицируемость): every internal transition must be visible at the outputs. Marakhovsky §4.3.1 gives necessary and sufficient conditions for a two-phase combinational circuit to be self-timed:
1. the function is realised as two supermonotone functions;
2. each tier's working outputs form a self-synchronising code word with a 0 or 1 spacer;
3. every element output that switches is indicatable.

This is the same idea as Martin's 1990 "Acknowledgment Theorem" ("each non-final transition has a successor transition"). The Leningrad version came earlier, from a different direction.

**Codes.** Self-synchronising codes (ССК) include dual-rail, identifier codes, and the optimal equal-weight (Sperner) code, with a proof of optimality (1981). The book also covers transmission "in changes", i.e. transition (NRZ) codes.

The 1981–88 self-timed ring used a 3-of-6 Sperner code (16 data values plus 4 ring tokens) on TTL-Schottky gate arrays of about 2K gates. It had spare lines for self-repair (Yakovlev 2018, slides 17–19).

Verhoeff's "Delay-insensitive codes — an overview" (1988) reaches the same antichain/Sperner characterisation in the West.

**Perfect implementation and completeness.** These are the real theorems (Marakhovsky §5.3–5.5, with proofs referred to the 1986 book):

- **Theorem 5.1.** In a semi-modular circuit each element's function is either isotone in its own output or independent of it. Hence every element has the form zᵢ = zᵢRᵢ ∨ Sᵢ with RᵢSᵢ = 0, which is an RS latch.
- **Perfect implementation ("совершенная реализация").** Each Muller element is built as a two-rail RS latch zᵢ = ¬(Rᵢ ∨ ẑᵢ), ẑᵢ = ¬(zᵢ ∨ Sᵢ). Rᵢ and Sᵢ are in minimal DNF when the element depends only on stable variables. Otherwise they are in the *abbreviated DNF* (all prime implicants), so that redundant terms hold the excitation while other excited variables switch. "Term takeover" (перехват термов) is the name for this.
  - This is, in substance, the Western *monotonic cover* / "standard C implementation" correctness condition for SI synthesis.
- **Theorem 5.2.** Any semi-modular circuit can be converted constructively into an equivalent "simple" one, without term takeovers, and distributivity is preserved. Any non-distributive circuit can be reduced to detonance rank ≤ 2.
- **Theorem 5.4.** 2-input NAND with fan-out 2 is functionally complete for distributive circuits.
- **Theorem 5.5.** {2NAND₂, 2NOR₂} is functionally complete for semi-modular circuits. The memorial dates this result to 1981–86: «конструктивное доказательство функциональной полноты двухвходовых элементов в классе полумодулярных схем» [constructive proof of the functional completeness of two-input gates in the class of semi-modular circuits]. Marakhovsky adds that the circuits obtained "are very complex and of no practical significance".

**Control.** The 1976 book showed direct translation of live, safe Petri nets and parallel asynchronous flow-charts into circuits, without state encoding. Both memorials list this as a 1976 priority. It is the ancestor of the later "direct mapping" line.

Signal graphs (Rosenblum and Yakovlev, July 1985) are interpreted marked graphs. They are the same object as Chu's STG of 1985–87, found independently at almost the same time.

*Change diagrams* (Kishinevsky, Kondratyev, Taubin, Varshavsky) add OR ("detonant") vertices. They use a negative-marking "token borrow" to express OR-causality without unsafe nets. Yakovlev et al. 1993 note two limits: some finite but unbounded change diagrams have no finite STG, and change diagrams "cannot directly represent processes with conflicts or choice".

**Tools.** FORCAGE (MS-DOS) was the main package, according to the Manchester page:

- **TRANAL** "analyzes a circuit for speed-independence (semi-modularity) by all states traversal".
- **TRASPEC** is a polynomial analysis for distributive circuits that builds a change diagram without enumerating states (Formal Methods in System Design 4(1), 1994).
- **TRASYN** checks that a change diagram is implementable and synthesises an SI circuit.

Before FORCAGE there were the 1988 tools and the early-1990s "Trassa" cooperative's MS-DOS tools.

**Arbitration and faults.** Chapter 9 of the 1990 book treats metastability as "anomalous behaviour", in the Marino framing. It gives a mutex with a threshold comparator and two-input and pyramidal arbiters, and argues that synchronisers can never be clean. Chapter 10 says the decisive advantage of aperiodic circuits is diagnosis: a stuck-at fault is an infinite delay, so the circuit stops. Marakhovsky's Statements 10.1–10.2 say that indicatable combinational circuits and self-timed automata are *totally self-checking for single and multiple stuck-at faults*. Self-repair by sliding spares, with fault location by aᵢ ⊕ bᵢ, was implemented in the airborne ring.

**What was proved and what was designed.**

Proved (constructively, on paper):
- the semi-modular element normal form;
- simple-circuit equivalence and rank-2 reduction;
- 2-input functional completeness for distributive and for semi-modular circuits;
- necessary and sufficient conditions for self-timed combinational logic;
- self-timed ⇒ totally self-checking for stuck-at faults;
- optimality of the Sperner code.

Designed and built:
- the triggeroid and counters;
- self-timed FIFOs fabricated in Voronezh (1985–88, Yatsenko's 1988 PhD thesis);
- the fault-tolerant self-timed ring for an airborne computer (1981–86), which Yakovlev calls "the first GALS system". Chapiro named GALS at Stanford in 1984.
- FORCAGE;
- more than 150 author's certificates (Soviet invention certificates) and patents.

Not in the theory:
- arbiters inside the SI model;
- choice in change diagrams;
- wires with unbounded skew.

**Assessment of the claim.** "A complete theory by 1976" is too strong.

- The 1976 book had the two-phase dual-rail discipline, indicators and Petri-net translation, integrated with Muller.
- The synthesis and completeness theorems are dated 1981–86 by the group's own memorial, and appeared in the 1986 book.
- The model is SI with isochronic forks, not DI.

"Unnoticed in the West" is fair for the books.
- None of Martin 1990, Manohar and Moses 2017 or 2019, Srinivasan et al. 2026, Brzozowski and Zhang 2000 or Paykin et al. 2020 cites any Varshavsky book; I searched each full text.
- Brzozowski and Zhang cite Yakovlev's STG work, and Manohar and Moses 2017 cite Starodoubtsev, Bystrov and Yakovlev.
- OpenAlex counts 192 citations (plus 51 in a duplicate record) for the 1990 translation, against 658 that Springer shows for Martin 1990.

The ideas reached the West through the people who carried them there, not through the books.

## 2. What the West did, in parallel and after

- **Muller and Bartky (1955–59): the source.** Semi-modularity and speed-independence were theirs. Miller's *Switching Theory* vol. 2 (1965) carried them on. Keller (1974) studied universal SI modules.
- **Seitz, Molnar, Clark (1960s–80).** Macromodules, and the 1980 "System Timing" chapter in Mead and Conway. This was practice-led and did not depend on Muller's formalism.
- **Martin (Caltech, 1985–90).** Martin built CHP → handshaking expansions → production rules (the CAST/ACT lineage), and the first asynchronous microprocessor (1989).
  - In 1990 he proved that "closed circuits inside the class [DI] may contain only C-elements as multiple-input operators". The argument runs from the Acknowledgment Theorem to the Unique-Successor-Set property, and is preserved by projection.
  - He named isochronic forks "the weakest compromise", that is, QDI. The Leningrad delay hypothesis (c) is the same compromise.
- **Manohar and Martin (1995):** QDI ⇔ stability and non-interference ⇔ strong confluence, so QDI computations are deterministic; there is also a QDI Turing machine.
- **Manohar and Moses.**
  - In 2017 they showed Martin's model was narrower than thought, and re-proved the limitation as the *Eventual C-element Theorem*.
  - In 2019 they showed the limitation comes *solely* from single-output modules: "any Boolean function can be implemented using four input/two-output processes where every process is either one gate … or a pair of gates."
  - In 2026 Srinivasan, Richter, Schmerge and Manohar fuse isochronic forks inside two-output cells for automated "DI-like" synthesis and P&R. They report 0.91× area, 0.94× throughput and 0.96× energy against QDI.
  - Varshavsky's 1989 idea, as his students record it: "avoid forks in wires, replacing them by forks inside transistors – 'by electric field'". That is the same move: put the fork where its timing is controlled. It is an independent rediscovery, 30 years apart, and uncited. I have not read the 1989 report, so I cannot say how formal his version was.
- **STGs.** Chu (MIT, 1985–87) and Rosenblum–Yakovlev (1985) arrived independently. Lavagno and Sangiovanni-Vincentelli developed the line at Berkeley; Yakovlev, Lavagno and Sangiovanni-Vincentelli 1996 unified it.
- **The Petrify line.** Petrify (Cortadella, Kishinevsky, Kondratyev, Lavagno, Yakovlev; DATE/IEICE 1996–97, 505 citations) brought in regions, CSC resolution, logic decomposition and technology mapping. The 2002 Springer book followed.
  - Where the people went, from the memorial and Yakovlev 2018:
    - Rosenblum: to the US, 1990.
    - Yakovlev: to Newcastle, 1991 (he had been there in 1984).
    - Varshavsky, Marakhovsky, Kishinevsky, Kondratyev and Taubin: to Aizu, 1993.
    - Kishinevsky: then Intel Strategic CAD Labs.
    - Kondratyev: then Theseus Logic, the NCL company, and Cadence Berkeley Labs.
    - Taubin: later Boston University (async.bu.edu).
    - Starodoubtsev: stayed in Russia.
  - Cortadella (UPC) and Lavagno (Turin) were never in the group.
  - Marakhovsky's own course teaches Petrify as the practical tool. **The school adopted the Western tool its members helped write.**
- **Desynchronisation.**
  - Varshavsky's 1994–98 synchro-stratum and GALA ("globally asynchronous, locally arbitrary") came first.
  - Cortadella, Kondratyev, Lavagno and Sotiriou took it up (2004–06), three of them group members.
  - Paykin et al. (2020), in Coq, found **a counterexample to the published hand proof** that the most concurrent protocol preserves flow equivalence. They mechanised the proof for two less concurrent controllers.
- **Sutherland's micropipelines (1989).** Two-phase transition signalling with bundled data; the paper is in `~/paperbin`.
  - Bundled data is the built-in-delay option, which Marakhovsky §1 sets against completion detection.
  - The Manchester AMULET processors (from 1994) used micropipelines.
- **NULL Convention Logic (Fant and Brandt, 1996; Theseus Logic).** Dual-rail with a NULL spacer and threshold gates with hysteresis. This is the 1974–76 spacer discipline under another name.
- **Burns, Ebergen, Udding, Dill, Josephs.** Burns developed CHP-based synthesis and decomposition of state-holding elements. Udding (1984) defined a formal DI model; Ebergen (1987) gave DI decomposition. Dill (1988) gave trace theory with automatic hierarchical SI verification. Josephs and Udding developed DI algebra.
  - This is the trace-semantic side, which Leningrad did not develop. Their analysis was state-based (TRANAL) or event-based (TRASPEC).
- **Self-checking.** David, Ginosar and Yoeli, "Self-timed is self-checking" (1995), and Beerel and Meng, "Semi-modularity and testability of SI circuits" (1992), restate Leningrad Statements 10.1–10.2. Hazewindus (Caltech, 1992) tested DI circuits.
- **Industry (background I did not re-check against primary sources).**
  - Philips Tangram / Handshake Solutions.
  - Intel's acquisition of Fulcrum. "A 72-port 10G Ethernet switch/router using QDI" (ASYNC 2014) is the shipped QDI product.
  - Achronix's early picoPIPE FPGAs.
  - IBM TrueNorth and Intel Loihi, whose cores and mesh are asynchronous.
  - Braindrop.
- **Tools now.**
  - Workcraft (Newcastle): STG editing, verification by unfoldings (MPSat) and synthesis via Petrify or MPSat.
  - Balsa (Manchester).
  - ACT (Yale): an open CHP-to-layout flow.
  - In Russia, Department 52 of FRC CSC RAS (Stepchenkov, Plekhanov, Dyachenko; selftiming.ru) maintains the Leningrad lineage. It publishes SI analysers САМАН (2007–14), ФАЗАН and АСПЕКТ (2011) and ЛИМАН (hierarchical, 2016), plus self-timed cell libraries for the 5503/5507/5508/5509 gate arrays and 2020s papers on synthesis and soft-error tolerance.

## 3. What has been formalised in proof assistants

| Work | System | What is proved | How far it reaches |
|---|---|---|---|
| Nagarajan 1992 (Calgary, title only) | HOL | async circuits in CCS | early, small |
| RTCSP-HOL, WESCANEX 1995 (abstract) | HOL | DI wire delay in real-time CSP | small examples |
| PVS asynchronous components (2001, title) | PVS | components, not circuits | — |
| Verbeek and Schmaltz 2013 | ACL2 | a verified checker deriving SAT/SMT deadlock conditions for Click DI primitives | deadlock only; primitives assumed DI |
| Chau, Hunt, Kaufmann, Roncken and Sutherland 2017–19 | ACL2 (DE) | functional correctness of self-timed systems in the link-joint model, hierarchically: FIFOs, GCD, arbitrated merge; non-determinism via "oracle" go signals | **explicitly "abstracting away circuit-level timing constraints"**; no gate-level SI |
| Peng and Greenstreet 2019 (abstract) | ACL2 with SMT | timed circuits as trace recognisers | timed, not SI |
| Paykin et al. 2020 | Coq | flow equivalence for desynchronised bundled-data controllers; counterexample to a published proof | marked-graph protocol level; gate level listed as future work |
| Wu and Manohar 2023 | SAT translation validation | CHP golden model to optimised CHP, for a superscalar async CPU | not a proof assistant; above the PRS level |
| Smith and Zwarico 1995; van Berkel's Tangram (1992) | paper proofs | compilation correctness | not mechanised |
| Mendler (FDL'23 slides) | logic on paper | Muller Logic: axiomatisation, constructive networks, an exact SI/DI separation | not mechanised as far as the slides show |

I found nothing in Isabelle, Coq or Lean that defines Muller semi-modularity or speed-independence at gate level and proves anything about it. That includes Martin's C-element theorem, the Manohar–Moses theorems, Brzozowski–Zhang, and any synthesis procedure (Petrify, MPSat, TRASYN, perfect implementation). I searched OpenAlex titles and web search.

## 4. Verdict

**Absorbed into later work** (mostly through the émigrés, usually without citing the books):
- the dual-rail spacer discipline: NCL, QDI return-to-zero;
- completion detection and indicatability: Martin's acknowledgement;
- the SI-with-isochronic-forks delay model: QDI;
- direct translation of Petri nets: direct mapping;
- signal graphs: STGs;
- semi-modularity as the implementability condition: output persistence in Petrify;
- perfect implementation: monotonic-cover / standard-C synthesis;
- synchro-stratum: desynchronisation;
- self-timed rings and FIFOs.

**Surpassed:**
- FORCAGE and Trassa, by Petrify, MPSat, Workcraft and ACT;
- change diagrams, by STGs with choice and unfolding-based verification;
- the analysis/synthesis level of the theory, by Martin's CHP compilation for anything datapath-sized.

**Rediscovered independently:**
- STGs (Chu);
- Sperner/m-of-n code optimality (Verhoeff 1988);
- self-timed ⇒ self-checking (1992–95);
- the spacer as NULL (NCL 1996);
- forks inside cells (Manohar and Moses 2019, against Varshavsky 1989);
- GALS (Chapiro 1984, against the 1986 ring).

**Still open, or never carried over:**

1. **The two-input completeness theorem.** Leningrad Theorem 5.5 says {2NAND₂, 2NOR₂} is functionally complete for semi-modular circuits, with a constructive proof in the 1986 book. Newcastle's Workcraft tutorial says:

   > "it is an open problem whether every complex-gates synthesisable STG can always be mapped to a fixed finite gate library (e.g. all gates with up to 2 inputs), and it is strongly suspected that the answer is negative."

   The two statements probably differ in setting. Leningrad works with closed (autonomous) Muller circuits, where the environment's implementation may change and internal signals may be added. Workcraft works with an open STG whose input/output interface is fixed. Nobody has written down which is which. A precise statement of both, and a proof or a counterexample, is a clean small result.
2. **The detonance/OR-causality theory.** Rank-2 reduction and change diagrams with token borrowing. Yakovlev et al. 1993 show that some behaviours expressible this way have no finite STG. I found no current tool built on change diagrams.
3. **Varshavsky's 1987 and 1989 Helsinki reports** (*Hardware Support of Parallel Asynchronous Processes*, 236 pp.; *Circuits insensitive to delays in transistors and wires*, 42 pp.). Both are practically unavailable. The second anticipates the 2019–26 Yale line.
4. **The Russian journal papers of 1977–90.** Avtomatika i Vychislitelnaya Tekhnika (Allerton Press translated only part of it) and Izvestiya LETI. The 1976 book itself was never translated, so I cannot list what in it is missing from the 1990 English edition.
5. **"Inertia".** I found no Aizu work by Varshavsky on "inertia" as a topic. What exists:
   - inertial delays in the delay hypothesis;
   - the selftiming.ru biography's remark that the Aizu group's designs never reached industry «в результате промышленной инерции» [because of industrial inertia];
   - Aizu-era work on "logical timing" (global synchronisation of asynchronous arrays, 1995–97), GALA, "SELF-TIMING tools for hardware support of parallel, concurrent and event-driven process control" (MPCS 1994), counterflow pipelines, one-two-one-track FIFOs, data-controlled delays, β-driven threshold elements and quantum devices.

   This is the "hardware support for discrete-event systems" thread. I read none of it in full.

**Mechanisation is open across the whole field, not only for the Leningrad half.**

## 5. What someone with a Lean-to-RTL flow, an FPGA flow and a tapeout could do

The honest answer is **a narrow, real niche in proof, and little in circuits.** Async silicon is a solved engineering problem (ACT, Workcraft, Fulcrum and the neuromorphic chips). What does not exist is a machine-checked bridge from a specification to a gate netlist that is SI under a stated delay model.

1. **A Lean kernel of Muller theory, a few thousand lines.**
   - Transition diagrams and semi-modularity, and cumulative states forming a semimodular lattice.
   - Semi-modular ⇒ SI.
   - Indicatability as necessary and sufficient for two-phase dual-rail combinational logic.
   - Martin's Acknowledgment and USS theorems, and Manohar and Moses's eventual-C theorem.

   None of these are mechanised. These are finite-state, combinatorial proofs that suit Lean well. Use them as a test that a definition is correct: the C-element theorem must fail on Manohar and Moses's two-output counterexamples.
2. **A proof-producing SI checker on the netlists the existing flow already emits.** This is TRANAL as a verified decision procedure, or a checker that emits certificates. The ACL2 work stops above the gate. This would be the first "this netlist is speed-independent" theorem attached to real RTL. Do it for control only: handshake controllers and FIFOs. Datapath is where QDI blows up the state space.
3. **Settle open item 4.1 (two-input completeness).**
   - Get the 1986 book or the 1990 translation. A university library, or the md5 hashes above once a mirror recovers.
   - Formalise Theorem 5.5 and the Workcraft open problem side by side.

   This is a bounded question with a publishable answer either way, and a natural ASYNC paper.
4. **Desynchronisation with a proof.**
   - Start from the synchronous RTL the Lean flow already produces.
   - Generate a Varshavsky/Cortadella controller network.
   - Prove flow equivalence in Lean, re-doing Paykin et al.'s Coq result and pushing it down to the gate level, which they list as future work.

   This is where an existing synchronous Lean-to-RTL toolchain plugs in most directly.
5. **Stuck-at self-checking as a theorem.** If item 2 proves a block SI, Statements 10.1–10.2 add a theorem: every single or multiple stuck-at fault halts the block observably. That is a radiation and edge-of-supply story with a proof behind it.

**What will not work, or proves little.**

- **FPGA.** LUT-based FPGA fabric does not satisfy the gate model. LUTs are not atomic hazard-free gates when several inputs change, and placement and routing leave fork skew uncontrolled. A self-timed core running across voltage and temperature on an FPGA without a timing-constraints file is a demonstration, not evidence of delay-insensitivity. This weakens the "crack" in item 14. Use the FPGA for functional testing of controllers (bundled data or constrained QDI) and nothing more.
- **Tapeout.**
  - C-elements are not in most standard-cell libraries. Building one from library cells with feedback reintroduces an internal timing assumption.
  - Isochronic forks need P&R constraints.

  A small proved SI controller on the chip, with the cell-level and fork assumptions stated as explicit hypotheses, is feasible. Leningrad's hypothesis (c) is the honest form of those hypotheses. A self-timed processor on the current tapeout is not a sensible add-on.

## Seams

- The two Varshavsky books and the 1990 translation were not read directly. Everything about the theorems comes from Marakhovsky's course and the chapter abstracts, so the exact statement and setting of Theorem 5.5 are unverified.
- The 1989 Helsinki report and the Aizu papers were not read. The industry facts in §2 are background, not re-checked against primary sources.
- The Russian Usenet groups (relcom.\*, fido7.\*) in Scry were not probed.
- The disk went from 132 GiB free to 109 GiB free during this session. My downloads were a few tens of MB, so another process is writing.
